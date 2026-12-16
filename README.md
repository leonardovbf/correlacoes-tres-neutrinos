# Além do campo médio: a aproximação de espaço de fase captura as correlações de três corpos entre neutrinos?

Giovanna Fátima de Britto Vieira, Marco Ruas Sales Peixoto e Leonardo Villas Boas Fischel
Instituto de Tecnologia e Liderança – Inteli, São Paulo – SP – Brasil

Este repositório acompanha o artigo e reúne o código, os protocolos e os dados que sustentam seus resultados. O estudo compara a aproximação de espaço de fase (PSA) com a evolução exata nas probabilidades de sabor e nos cumulantes conectados de cada par e de cada trio de neutrinos, em um modelo de dois sabores com 4 a 16 neutrinos. Também testa se circuitos quânticos, no simulador Qiskit Aer e no processador `ibm_kingston`, resolvem esses cumulantes.

- [ARTIGO.md](ARTIGO.md): texto em português.
- [ARTIGO.eng.md](ARTIGO.eng.md): versão em inglês, com as mesmas seções e os mesmos números.
- [GLOSSARY.md](GLOSSARY.md): termos usados no artigo, em português e inglês.

**English summary.** This repository accompanies the article "Beyond Mean Field: Does the Phase-Space Approximation Capture Three-Body Neutrino Correlations?" ([ARTIGO.eng.md](ARTIGO.eng.md)). It contains the numerical engine, the pre-registered protocols, the campaign data packages with SHA-256 hashes, and offline verifiers that recompute the IBM hardware results from the raw counts. The commands below reproduce the results in the order of the article.

## Conteúdo do repositório

| Caminho | Conteúdo |
| --- | --- |
| [src/neutrinos/](src/neutrinos/) | Motor numérico: evolução exata, campo médio, PSA, circuitos e análise estatística. |
| [scripts/](scripts/) | Execução da grade clássica, da varredura de ruído, da coleta completa e das campanhas em hardware. |
| [configs/protocols/](configs/protocols/) | Protocolos de cada fase, fixados antes da coleta. |
| [PROTOCOLO_EXPERIMENTOS.md](PROTOCOLO_EXPERIMENTOS.md) | Protocolo pré-registrado dos experimentos. |
| [EXECUTAR_EXPERIMENTOS.md](EXECUTAR_EXPERIMENTOS.md) | Manual da coleta completa, com retomada, análises e extensão IBM. |
| [analysis/campaigns/](analysis/campaigns/) | Pacotes de dados das campanhas: contagens, circuitos compilados, calibrações e hashes SHA-256. |
| [analysis/article_packages/](analysis/article_packages/) | Pacote de resultados da coleta local e dos 80 trabalhos IBM da primeira execução. |
| [dados/ibm/](dados/ibm/) | Contagens do circuito curto com quatro qubits. |
| [data/benchmarks/lacroix2024/](data/benchmarks/lacroix2024/) | Coordenadas extraídas da Figura 2(c) de Lacroix et al. (2024), usadas no controle de reprodução. |
| [figuras/](figuras/) | Dados e scripts das figuras e tabelas. As figuras em inglês ficam em [figuras/en/](figuras/en/). |
| [tests/](tests/) | Testes do motor, das campanhas e da conferência do artigo. |
| [app/](app/) | Plataforma local de simulação (FastAPI e Next.js), cujo backend também é usado pela coleta. |
| [referencias.bib](referencias.bib) | Base BibTeX das referências. |
| [requirements-research.lock](requirements-research.lock) | Versões fixadas do ambiente científico de referência. |

## Ambiente

Requer Python 3.11 ou superior. O ambiente de referência do artigo usa CPython 3.14.3 e as versões fixadas em `requirements-research.lock`:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-research.lock
.venv/bin/python -m pip install -e . --no-deps
```

## Reprodução dos resultados do artigo

Os comandos rodam na raiz do repositório, na ordem em que os resultados aparecem no artigo. Todas as sementes são fixas. Os resultados intermediários vão para `results/`, que o Git ignora.

**1. Grade clássica e hipótese H1 (Seções 5.1 e 5.2, Tabela 6).**

```sh
PYTHONPATH=src .venv/bin/python scripts/grade_psa.py gerar
PYTHONPATH=src .venv/bin/python scripts/grade_psa.py analisar
PYTHONPATH=src .venv/bin/python scripts/grade_psa.py ordens
PYTHONPATH=src .venv/bin/python scripts/grade_psa.py coletivo
```

`gerar` calcula a evolução exata e os vinte blocos de PSA de cada configuração e pode ser retomado. `analisar` aplica a correção do ruído amostral e calcula $D=R_3-R_2$. `ordens` compara os trios com as probabilidades de sabor e calcula as inclinações de $R_3$. `coletivo` compara o erro na correlação coletiva de pares com o erro par a par (Seção 6.1).

**2. Orçamento de medições (Seção 5.3, Figura 1).**

```sh
PYTHONPATH=src .venv/bin/python figuras/dados_orcamento.py
```

**3. Varredura de ruído e hipótese H2 (Seção 5.4, Figura 2).**

```sh
PYTHONPATH=src .venv/bin/python scripts/varredura_ruido.py
```

**4. Tabelas e figuras.** Os scripts das figuras gravam as versões em português e em inglês.

```sh
PYTHONPATH=src .venv/bin/python figuras/gerar_tabelas.py
.venv/bin/python figuras/figura_orcamento.py
.venv/bin/python figuras/figura_ruido.py
```

**5. Resultados em hardware (Seção 5.4, Tabelas 7 e 8).** Os verificadores recalculam os resultados a partir das contagens arquivadas, sem acesso à IBM. O [índice dos pacotes](analysis/campaigns/README.md) lista os hashes de cada arquivo.

- Confirmação com seis e oito qubits: extraia o pacote conforme o [README da confirmação](analysis/campaigns/20261110-hardware-confirmation/README.md) e rode `PYTHONPATH=src .venv/bin/python scripts/run_feedback_hardware.py verify`.
- Grade de controle com $\tau\leq3$, varredura de ruído no circuito executado e contagens dos 130 trabalhos históricos: extraia o pacote conforme o [README da reanálise](analysis/campaigns/20261109-feedback-v4/README.md) e rode `PYTHONPATH=src .venv/bin/python analysis/feedback_delivery.py verify`.
- Primeira execução, confirmação com quatro qubits, pilotos e simulação com ruído calibrado: pacotes `analysis/campaigns/20261108-resultados-ibm.zip` e `analysis/campaigns/20261108-aer-ibm-pareado.zip`. As contagens do circuito curto também estão em `dados/ibm/circuito_curto_n4.json`.

**6. Coleta completa.** O estudo inteiro, com as onze fases, controles e retomada, é executado por `scripts/run_study.py`, conforme o [manual de execução](EXECUTAR_EXPERIMENTOS.md):

```sh
.venv/bin/python scripts/run_study.py plan
.venv/bin/python scripts/run_study.py smoke --output results/validacao-software
.venv/bin/python scripts/run_study.py run
```

O `smoke` valida o software e grava seus resultados separados da coleta oficial. Nenhum comando envia trabalhos à IBM sem autorização explícita.

## Testes

```sh
PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v
```

Dois testes de `tests/test_feedback_hardware.py` leem os dados da reanálise e exigem que o pacote `20261109-feedback-v4` tenha sido extraído antes, como descrito no passo 5.

O teste `tests/test_artigo.py` confere o artigo. Ele verifica se as duas versões têm as mesmas seções e os mesmos números em cada parágrafo, se os caminhos citados existem, se as citações coincidem com a lista de referências e se o texto evita as expressões ambíguas que o glossário descarta. Ao editar o artigo, altere primeiro o português, espelhe a mudança no inglês e rode esse teste.

## Plataforma local de simulação

A plataforma permite montar cenários, executar a evolução clássica e os circuitos e enviar circuitos ao hardware IBM. Ela é dividida em [app/frontend/](app/frontend/) (Next.js) e [app/backend/](app/backend/) (FastAPI) e usa o motor de [src/neutrinos/](src/neutrinos/). Cada execução é gravada em `results/`, com configuração, versões das dependências, hashes do código e amostras brutas.

Requer Node.js 20.9 ou superior. Na raiz do repositório:

```sh
.venv/bin/python -m pip install -e '.[qiskit,test]'
npm ci --prefix app/frontend
bash scripts/dev.sh
```

Abra `http://127.0.0.1:3000`. A API fica em `http://127.0.0.1:8000`, com documentação interativa em `http://127.0.0.1:8000/docs`. Para usar o hardware IBM Quantum, copie `.env.example` para `.env` e preencha `IBM_QUANTUM_API_KEY`. O arquivo `.env` é ignorado pelo Git, e a chave é lida apenas pelo backend. Cada envio cria um trabalho real na IBM e pode consumir créditos. A [documentação da IBM](https://quantum.cloud.ibm.com/docs/en/guides/initialize-account) explica como criar a chave.

Para conferir o frontend:

```sh
npm run typecheck --prefix app/frontend
npm run build --prefix app/frontend
```
