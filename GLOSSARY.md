# Correlações de três corpos entre neutrinos

Vocabulário do artigo e do repositório, com o termo em português e o equivalente em inglês usado em `ARTIGO.eng.md`. Serve para manter as duas versões do artigo consistentes.

## Sistema e observáveis

**Par** (_pair_):
Dois neutrinos distintos, unidade de comparação dos cumulantes de dois corpos.
_Evitar_: dupla

**Trio** (_triple_):
Três neutrinos distintos, unidade de comparação dos cumulantes de três corpos.
_Evitar_: tripla, tripleto, _triplet_

**Cumulante conectado** (_connected cumulant_):
Parte do momento de um par ou de um trio que não se explica pelas médias individuais nem, no trio, pelas contribuições dos pares. É $C^{(2)}$ nos pares e $C^{(3)}$ nos trios.
_Evitar_: correlação (sozinho), momento

**Caso principal** (_primary case_):
Configuração com quatro neutrinos, $\lambda=3$, $\tau=2$ e o trio $(0,1,2)$, em que o cumulante exato é grande e a PSA se afasta dele.
_Evitar_: caso base, caso de referência

**Recuperação** (_recovery_):
Fração do cumulante exato reproduzida por um método, como em "a PSA recupera 48%".

## Critérios de comparação

**Margem de resolução** (_resolution margin_):
Faixa de $\pm0{,}01$ em torno do valor exato que deve conter o intervalo da diferença entre circuito e exato.
_Evitar_: tolerância, margem de erro

**Resolver** (_resolve_):
Um circuito resolve um cumulante quando exclui a PSA e o intervalo da diferença entre circuito e exato cabe na margem de resolução (critério da Equação 9).
_Evitar_: distinguir a PSA do exato, distinguir o desvio, precisão do hardware, _distinguish_

**Excluir a PSA** (_exclude the PSA_):
Situação em que o intervalo da diferença entre circuito e PSA não contém zero. É condição necessária, mas não suficiente, para resolver.
_Evitar_: distinguir a previsão da PSA

**Detectar** (_detect_):
Medir um cumulante cujo intervalo exclui zero, sem exigência de proximidade ao exato.
_Evitar_: resolver um cumulante não nulo

**Critério complementar** (_complementary criterion_):
Comparação entre os erros absolutos do circuito e da PSA em relação ao exato, pela diferença $\Delta$. Com $\Delta<0$, o circuito fica mais perto do exato do que a PSA.

**Tendência** (_trend_):
O que um circuito demonstra quando exclui a PSA e fica mais perto do exato do que ela ($\Delta<0$), sem resolver o cumulante. Contrapõe-se a resolver.
_Evitar_: concordância qualitativa, e "tendência" para a variação de um erro com $\lambda$, que é a **dependência com a interação**

## Ruído e mitigação

**Atenuação** (_attenuation_):
Redução da magnitude de um cumulante medido, causada por ruído de leitura ou de porta, que o aproxima de zero.

**Concordância aparente por atenuação** (_attenuation-induced apparent agreement_):
Valor de um circuito ruidoso próximo ao da PSA porque o ruído atenuou o sinal, e não porque o circuito resolveu a dinâmica. Pode ocorrer sempre que a aproximação também subestima a magnitude do cumulante.
_Evitar_: concordância com a PSA, falsa concordância

**Método bruto** (_raw method_):
Estimativa que usa todas as medições no circuito do sinal, sem correção do erro de leitura.

**Método mitigado** (_mitigated method_):
Estimativa com correção do erro de leitura, cujas medições de calibração saem do mesmo orçamento de medições do método bruto.

**Orçamento de medições** (_measurement budget_):
Total de medições atribuído a um método, incluindo as calibrações no método mitigado.

## Execuções em hardware

**Piloto** (_pilot_):
Execução curta em hardware que antecede a confirmação e não tem valor confirmatório.

**Confirmação** (_confirmation_):
Execução em hardware com circuitos, orçamento e análise fixados antes de rodar. É o resultado reportado.
