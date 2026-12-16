"""Conferência do artigo: as duas versões e o README, lidos como documentos.

Verifica o que o leitor e o revisor encontram no texto, e não como o texto foi
produzido. Os termos seguem o GLOSSARY.md.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ARTIGO_PT = RAIZ / "ARTIGO.md"
ARTIGO_EN = RAIZ / "ARTIGO.eng.md"
README = RAIZ / "README.md"
DOCUMENTOS = (ARTIGO_PT, ARTIGO_EN, README)

EXTENSOES = (".py", ".md", ".json", ".csv", ".zip", ".svg", ".png", ".pdf", ".lock", ".toml", ".sh", ".bib")
# Diretórios gerados localmente e ignorados pelo Git, citados como destino de saída.
GERADOS = ("results/", ".venv/", "output/", "node_modules/")

# Marcas do formato da disciplina, que não pertencem a um artigo de revista.
MARCAS_DA_DISCIPLINA = (
    "entrega",
    "disciplina",
    "sprint",
    "professores",
    "orientadores:",
    "advisors:",
    "elaboração própria",
    "prepared by the authors",
    "a revisão não substitui",
    "objetivos de comparar",
    "objectives of comparing",
)

# No sentido dos critérios, "distinguir" é ambíguo: o glossário usa "resolver",
# "excluir a PSA" e "detectar". Só o uso genérico abaixo continua permitido.
DISTINGUIR_PERMITIDO = ("distingue os dois sabores", "distinguishes the two flavors")
RESOLVER_COMO_DETECTAR = (
    r"resolv\w*\s+(?:um\s+|uns\s+)?cumulantes?\s+não\s+nulos?",
    r"resolv\w*\s+(?:a\s+)?nonzero\s+cumulants?",
)


def texto(caminho: Path) -> str:
    return caminho.read_text(encoding="utf-8")


def titulos(caminho: Path) -> list[int]:
    """Nível de cada título de seção, na ordem em que aparecem."""
    return [len(m.group(1)) for m in re.finditer(r"^(#{1,6}) ", texto(caminho), re.M)]


def paragrafos(caminho: Path) -> list[str]:
    return [p for p in re.split(r"\n\s*\n", texto(caminho).strip()) if p.strip()]


def numeros(paragrafo: str) -> list[str]:
    """Números do parágrafo, com vírgula decimal e separador de milhar unificados."""
    normalizado = paragrafo.replace("{,}", ".").replace(",", ".")
    return sorted(re.findall(r"\d+(?:\.\d+)?", normalizado))


class MarcasDaDisciplinaTest(unittest.TestCase):
    def test_documentos_nao_tem_marcas_da_disciplina(self) -> None:
        for caminho in DOCUMENTOS:
            conteudo = texto(caminho).lower()
            for marca in MARCAS_DA_DISCIPLINA:
                with self.subTest(arquivo=caminho.name, marca=marca):
                    self.assertNotIn(marca, conteudo)


def caminhos_citados(caminho: Path) -> set[str]:
    """Caminhos do repositório citados em links, código inline e blocos de código."""
    conteudo = texto(caminho)
    candidatos = re.findall(r"\]\(([^)\s]+)\)", conteudo)
    trechos = re.findall(r"```.*?```", conteudo, re.S) + re.findall(r"`([^`\n]+)`", conteudo)
    for trecho in trechos:
        candidatos += trecho.split()
    citados = set()
    for item in candidatos:
        item = item.strip("`'\"()[],;:").removeprefix("./")
        if re.match(r"^[a-z]+:", item) or item.startswith(("#", "-", "$")) or "=" in item:
            continue
        if ("/" in item or item.endswith(EXTENSOES)) and not item.startswith(GERADOS):
            citados.add(item.split("#")[0])
    return citados


def referencias(caminho: Path) -> tuple[str, set[tuple[str, str]]]:
    """Separa o corpo da lista de referências e devolve (sobrenome, ano) de cada entrada."""
    corpo, _, lista = re.split(r"^## (Referências|References)\s*$", texto(caminho), flags=re.M)
    entradas = set()
    for linha in lista.strip().splitlines():
        if linha.strip():
            sobrenome = linha.split(",")[0].strip()
            ano = re.search(r"\((\d{4})\)", linha).group(1)
            entradas.add((sobrenome, ano))
    return corpo, entradas


def citacoes(corpo: str) -> set[tuple[str, str]]:
    """(sobrenome do primeiro autor, ano) de cada citação no texto."""
    # Sobrenomes com partícula entram por extenso; "de" sozinho é preposição.
    autor = r"(de Correc|[A-ZÀ-Ý][\w'\-]+)(?: et al\.| (?:e|and) [A-ZÀ-Ý][\w'\-]+)?"
    encontradas = set(re.findall(autor + r" \((\d{4})\)", corpo))
    for grupo in re.findall(r"\[([^\]]+)\]", corpo):
        for item in grupo.split(","):
            achado = re.fullmatch(autor + r" (\d{4})", item.strip())
            if achado:
                encontradas.add(achado.groups())
    return encontradas


class ReferenciasECaminhosTest(unittest.TestCase):
    def test_caminhos_citados_existem_no_repositorio(self) -> None:
        for caminho in DOCUMENTOS:
            for citado in sorted(caminhos_citados(caminho)):
                with self.subTest(arquivo=caminho.name, caminho=citado):
                    self.assertTrue((RAIZ / citado).exists())

    def test_citacoes_e_lista_de_referencias_coincidem(self) -> None:
        for caminho in (ARTIGO_PT, ARTIGO_EN):
            corpo, entradas = referencias(caminho)
            with self.subTest(arquivo=caminho.name):
                self.assertEqual(citacoes(corpo), entradas)


class CorrespondenciaEntreVersoesTest(unittest.TestCase):
    def test_versoes_tem_as_mesmas_secoes_na_mesma_ordem(self) -> None:
        self.assertEqual(titulos(ARTIGO_PT), titulos(ARTIGO_EN))

    def test_resumo_e_abstract_sao_os_mesmos_nas_duas_versoes(self) -> None:
        def resumos(caminho: Path) -> str:
            return re.search(r"^## Resumo$.*?(?=^## Introdu)", texto(caminho), re.S | re.M).group(0)

        self.assertEqual(resumos(ARTIGO_PT), resumos(ARTIGO_EN))

    def test_paragrafos_correspondentes_tem_os_mesmos_numeros(self) -> None:
        pt, en = paragrafos(ARTIGO_PT), paragrafos(ARTIGO_EN)
        self.assertEqual(len(pt), len(en))
        for indice, (a, b) in enumerate(zip(pt, en)):
            with self.subTest(paragrafo=indice, inicio=a[:60]):
                self.assertEqual(numeros(a), numeros(b))


class VocabularioDoGlossarioTest(unittest.TestCase):
    def test_distinguir_so_aparece_no_sentido_generico(self) -> None:
        for caminho in DOCUMENTOS:
            conteudo = texto(caminho).lower()
            for permitido in DISTINGUIR_PERMITIDO:
                conteudo = conteudo.replace(permitido, "")
            usos = re.findall(r"[^.\n]*distingu[^.\n]*", conteudo)
            with self.subTest(arquivo=caminho.name):
                self.assertEqual(usos, [])

    def test_detectar_nao_e_chamado_de_resolver(self) -> None:
        for caminho in DOCUMENTOS:
            conteudo = texto(caminho).lower()
            for padrao in RESOLVER_COMO_DETECTAR:
                with self.subTest(arquivo=caminho.name, padrao=padrao):
                    self.assertIsNone(re.search(padrao, conteudo))


if __name__ == "__main__":
    unittest.main()
