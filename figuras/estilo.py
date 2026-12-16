"""Estilo único das figuras do artigo (formato SBC).

- Fonte com serifa no padrão Times, como o template SBC, inclusive na matemática.
- Números no padrão de cada versão do artigo: em português, vírgula decimal e
  ponto de milhar (0,5 e 1.024); em inglês, ponto decimal e vírgula de milhar
  (0.5 e 1,024). As funções de formatação recebem o idioma ("pt" ou "en").
- Uma cor fixa por intensidade de interação λ, numa rampa sequencial de vários
  tons (ocre, verde, azul, violeta e vinho, de λ = 0,1 a λ = 10). A
  luminosidade cai em passos quase iguais, então a ordem de λ continua legível
  em tons de cinza e com deficiência de visão de cores. O tom muda entre
  vizinhos para que curvas próximas se separem também pela cor. O extremo claro
  tem contraste de 3:1 com o fundo branco, e não há tom quase branco.
  A identidade também vem da legenda, não só da cor. Figuras novas com λ devem
  usar COR_LAMBDA.
- Exportação vetorial (PDF) na largura final da coluna.
"""
from __future__ import annotations

from math import floor, log10
from pathlib import Path

import matplotlib as mpl
from matplotlib.ticker import FuncFormatter

RAIZ = Path(__file__).resolve().parents[1]

LARGURA_TEXTO_CM = 16.0  # largura útil da página A4 no template SBC
CM = 1 / 2.54

IDIOMAS = ("pt", "en")

LAMBDAS = (0.1, 0.3, 1.0, 3.0, 10.0)
# Conferida em OKLab, com simulação de Machado et al. (2009), sobre fundo branco:
# - luminosidade L: 0,67, 0,60, 0,48, 0,37 e 0,24;
# - entre vizinhos: ΔE ≥ 17 na visão comum e ≥ 9,9 em protanopia, deuteranopia e
#   tritanopia;
# - luma em tons de cinza: 142, 115, 86, 55 e 24 (de 255);
# - contraste do extremo claro: 3,0:1.
COR_LAMBDA = {0.1: "#bc8d1f", 0.3: "#2e9575", 1.0: "#256393", 3.0: "#50198c", 10.0: "#3b022e"}


def aplicar() -> None:
    mpl.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Times", "STIXGeneral"],
        "mathtext.fontset": "stix",
        "font.size": 9,
        "axes.labelsize": 9,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.6,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.minor.width": 0.4,
        "ytick.minor.width": 0.4,
        "xtick.direction": "out",
        "ytick.direction": "out",
        "axes.grid": False,
        "lines.linewidth": 1.0,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.02,
        "pdf.fonttype": 42,  # fontes embutidas como TrueType, texto selecionável
    })


def numero(valor: float, casas: int | None = None, idioma: str = "pt") -> str:
    """Formata no padrão do idioma: 1.024 e 0,5 em "pt"; 1,024 e 0.5 em "en"."""
    if idioma not in IDIOMAS:
        raise ValueError(f"idioma desconhecido: {idioma!r}")
    if casas is None:
        texto = f"{valor:,.10g}" if abs(valor) >= 1000 else f"{valor:.10g}"
    else:
        texto = f"{valor:,.{casas}f}"
    if idioma == "pt":
        texto = texto.replace(",", "\0").replace(".", ",").replace("\0", ".")
    return texto.replace("-", "−")  # sinal de menos tipográfico


def _numero_matematico(valor: float, idioma: str) -> str:
    """Número para uso dentro de $...$: a vírgula entre chaves não ganha espaço."""
    return numero(valor, idioma=idioma).replace(",", "{,}")


def potencia(valor: float, idioma: str = "pt") -> str:
    """Rótulo de eixo logarítmico: 2×10⁻⁴ em notação matemática, mantissa no padrão do idioma."""
    expoente = floor(log10(valor))
    mantissa = round(valor / 10**expoente, 6)
    base = rf"10^{{{expoente}}}"
    if mantissa == 1:
        return rf"${base}$"
    return rf"${_numero_matematico(mantissa, idioma)}\times{base}$"


def formatador_decimal(idioma: str = "pt") -> FuncFormatter:
    return FuncFormatter(lambda v, _: numero(v, idioma=idioma))


def formatador_potencia(idioma: str = "pt") -> FuncFormatter:
    return FuncFormatter(lambda v, _: potencia(v, idioma) if v > 0 else "")


def rotulo_lambda(mu: float, idioma: str = "pt") -> str:
    return rf"$\lambda={_numero_matematico(mu, idioma)}$"


def gravar(fig, saida: Path) -> None:
    """Grava a figura em PDF, em SVG (exibido no Markdown) e em PNG (pré-visualização)."""
    import matplotlib.pyplot as plt

    saida.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(saida)
    fig.savefig(saida.with_suffix(".svg"))
    fig.savefig(saida.with_suffix(".png"), dpi=300)
    plt.close(fig)
    print(f"Gravado: {saida.relative_to(RAIZ)}")
