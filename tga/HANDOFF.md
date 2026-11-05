# Handoff: TGA de Simulação — estudo de service desk com dois níveis

**Date:** 15 de setembro de 2026
**Status:** in progress (modelo e experimentos concluídos; faltam sensibilidade, relatório e slides)

## 1. Objective

Desenvolver o Trabalho de Grau A (TGA) da disciplina Simulação e Modelagem de Sistemas (Unisinos): um estudo de simulação completo de um sistema de filas e atendimento, valendo 50% da nota do grau. O sistema escolhido é uma central de suporte de TI (service desk) com dois níveis de atendimento, modelada em SimPy a partir de uma base pública real de incidentes. O produto final não é o modelo, e sim a resposta fundamentada a três perguntas formuladas no início, com replicações e intervalo de confiança.

## 2. Essential context

**Ferramentas e bibliotecas:** Python com SimPy, pandas, numpy, scipy e matplotlib. Notebooks Jupyter executados com `jupyter nbconvert`. A disciplina aceita JaamSim ou SimPy com a mesma rubrica.

**Exigências do enunciado** (`trabalho-ga.md`): modelo conceitual documentado (ACD ou fluxograma) com classificação do sistema; pelo menos dois processos em sequência e uma decisão de rota; distribuições justificadas com fonte declarada e unidades explícitas; tempo de simulação justificado e no mínimo dez replicações; análise com utilização, filas, contagens e intervalo de confiança do indicador principal, respondendo às três perguntas. Entrega no Moodle (modelo, relatório no template da disciplina e slides em PDF ou PPTX) até as 19h30 do dia da apresentação, que dura cerca de 10 minutos e inclui demonstração ao vivo.

**Decisões já tomadas, com o motivo:**

| Decisão | Motivo |
| --- | --- |
| Tema: suporte de TI, não pedágio nem caixa de mercado | O usuário quis um tema sem coleta presencial de dados. Caixa de mercado foi descartado por exigir cronometragem no local. |
| Base: UCI *Incident management process enriched event log* (ServiceNow, 2016) | Fluxo contínuo e estável de março a maio de 2016, 1º nível identificável e escalonamento mensurável. |
| Base BPI Challenge 2013 (Volvo IT) descartada | Todos os 7.554 casos têm o último evento em maio de 2012: a base só traz chamados encerrados naquele mês. As chegadas (15 por dia em abril, 1.809 em 2 de maio) são artefato da extração, e os tempos ficam enviesados para chamados curtos. |
| Ferramenta: SimPy | Chegadas por hora do dia, relógio de horas úteis e laço de calibração ficam simples em Python, e a preparação dos dados já é em Python. |
| Janela: dias úteis de 4/4 a 31/5/2016 (38 dias) | Março é período de transição (escalonamento cai de 57% para 25%, mediana de resolução de 89 h para 0,4 h). Feriados e pontes excluídos: 21/04, 22/04, 26/05 e 27/05 (25/03 entra só no cálculo de horas úteis). |
| Relógio de horas úteis: dias de 10 h (8h às 18h) encadeados | 85% das aberturas ocorrem nesse intervalo. Incidentes abertos fora do expediente entram às 8h do dia útil seguinte, em lote. |
| 1º nível = `Group 70` (hipótese declarada) | Primeiro grupo de 52,5% dos incidentes, resolve cerca de 75% sem repassar, 172 analistas e tempos medianos muito menores que os dos outros grupos. |
| 2º nível = todos os grupos de destino, agregados | O maior destino isolado (`Group 39`) recebe só 19% dos escalonamentos. |
| Distribuições empíricas para os tempos de atendimento | Com milhares de observações, o KS rejeita Exponential, Lognormal, Gamma e Weibull no 1º nível; no 2º a Lognormal passa, mas subestima a média em 14%. A empírica preserva a massa abaixo de 1 minuto e a cauda longa. Teóricas ficam para a análise de sensibilidade. |
| Capacidades calibradas, medidas em atendimentos simultâneos | A base registra quem atualizou o incidente, não quanto do tempo do analista foi dedicado a ele. Com os 46 analistas registrados, a fila do 1º nível dava quase zero e o tempo até resolver ficava 28% abaixo do real. |
| Tempo do 1º nível = `New` + `Active` | Só 34% dos incidentes passam por `Active` no 1º nível; muitos vão de `New` direto para `Resolved`, e 40% dos registros em `New` já têm analista atribuído. |
| `Awaiting ...` fora do modelo | São esperas externas (usuário, fornecedor) que não consomem analista. Os indicadores de validação usam tempo líquido dessas esperas. |
| Números aleatórios comuns entre cenários | A demanda (chegadas, rota e tempos de atendimento) é sorteada na chegada, antes de a capacidade influir, o que permite comparar cenários replicação a replicação e estreita muito os intervalos de confiança. |

## 3. What has been done

1. **Exploração inicial do tema pedágio** (descartado como tema, mas documentado): dados da ANTT por praça de pedágio, artigo de Araújo e Setti (2006) com tempos de atendimento medidos em praças de São Paulo. Fica em `decisao/propostas-tga.md` como proposta alternativa.
2. **Proposta de caixa de mercado**: descartada pelo usuário por exigir coleta presencial.
3. **Comparação das duas bases de service desk** (`decisao/exploracao_bases_service_desk.ipynb`): levou à escolha da UCI e ao descarte da base da Volvo.
4. **Preparação dos dados** (`projeto/preparacao_dados.ipynb`): amostra de 7.962 incidentes, durações em horas úteis, taxas de chegada por dia da semana e hora, testes de aderência, distribuições empíricas, capacidade e indicadores de validação. Gera quatro arquivos em `dados/processados/`.
5. **Modelo conceitual** (`projeto/modelo-conceitual.md`): ACD, fluxograma, elementos, classificação e nove hipóteses.
6. **Modelo em SimPy** (`projeto/modelo_service_desk.py` e `projeto/modelo_simpy.ipynb`): verificação, curva de Welch, calibração das duas capacidades e validação.
7. **Experimentos** (`projeto/experimentos.ipynb`): oito cenários com 20 replicações de 250 dias úteis, comparação em pares e respostas às três perguntas.
8. **Reorganização das pastas**: `decisao/` (escolha do tema), `projeto/` (o estudo) e `dados/` (compartilhado), com `README.md` de índice.

**Tentativas descartadas no caminho:**

- Primeira calibração usava só a capacidade do 2º nível, com o 1º fixo em 46 analistas: a validação do tempo até resolver ficava 28% abaixo do real. Passou-se a calibrar os dois níveis.
- Primeira grade de calibração do 2º nível começava em 90 posições (mínimo teórico) e parava no primeiro valor abaixo do alvo, o que dava resultado degenerado. A grade agora vai de 89 a 104.
- Registros da simulação saíam em ordem de conclusão, o que quebrava a comparação em pares (empates de horário no lote das 8h). Cada incidente ganhou um identificador e os registros são ordenados por ele.

## 4. Current state

**Funciona:** os quatro notebooks executam do começo ao fim sem erros, nas pastas novas.

**Verificações aprovadas:** caso determinístico exato (fila 0, utilização 50%, 10 incidentes por dia); fila do 1º nível a 5,0% da fórmula M/M/5; balanço de entidades fecha em zero; números aleatórios comuns confirmados.

**Calibração:** 24 posições no 1º nível (fila simulada 0,33 h contra 0,28 h reais) e 90 no 2º (6,08 h contra 6,30 h reais). Aquecimento de 30 dias úteis, rodadas de 150 dias na calibração.

**Validação** (indicadores que não entraram na calibração): tempo até resolver sem escalonamento −0,4%; com escalonamento +10,7%; incidentes por dia útil −1,7%; escalonados por dia útil −2,6%.

**Respostas obtidas** (20 replicações de 250 dias úteis, IC 95%):

| Pergunta | Resposta |
| --- | --- |
| P1: posições no 2º nível para fila média abaixo de 2 h úteis | 96 posições (fila 1,34 ± 0,39 h, utilização 91,6%). Com as 90 atuais, a fila é de 9,63 ± 4,11 h. |
| P2: escalonamento de 25,3% para 15,3% derruba o tempo médio em 20%? | Sim: queda de 51,3% (IC 95%: 46,8% a 55,7%). |
| P3: transferir 3 posições do 1º para o 2º nível | Sim: tempo médio cai 1,22 h (IC 95%: 0,40 a 2,03 h) e a fila do 1º nível fica em 0,71 ± 0,04 h, abaixo do limite de 2 h. |

**Limitação conhecida:** o 2º nível opera a 97% de utilização na configuração calibrada. A curva de Welch não atinge patamar em 200 dias e o tempo em fila é muito sensível à capacidade (89 posições dão 8,5 h; 90 dão 6,1 h; 91 dão 4,4 h). Isso é comportamento real do sistema, não defeito do modelo, mas exige rodadas longas e precisa ser declarado no relatório.

**Não existe ainda:** análise de sensibilidade, tabela de V&V formatada para o relatório, relatório no template da disciplina, slides, repositório Git inicializado.

## 5. Next steps

1. **Análise de sensibilidade** (`projeto/experimentos.ipynb` ou notebook novo): repetir o cenário base com as distribuições teóricas de menor AIC no lugar das empíricas, e com o lote das 8h mais disperso (a variância observada é muito maior que a média, sobretudo às segundas). Comparar os indicadores e registrar o efeito.
2. **Tabela de verificação e validação**: consolidar as quatro verificações e a validação numa tabela com três colunas (o que, como, resultado), pronta para colar no relatório.
3. **Confirmar com o professor** os critérios das três perguntas (2 h de fila no 2º nível, queda de 20%, 2 h de fila no 1º nível). Foram definidos pelo assistente como ponto de partida, e a resposta da P1 depende diretamente do valor escolhido.
4. **Obter o template do relatório no Moodle** e escrever o relatório, seguindo a lista da seção 8 de `projeto/tarefas-suporte-ti.md`.
5. **Montar os slides** (cerca de 10 minutos) e gravar o vídeo de reserva da demonstração.
6. **Inicializar o repositório Git** e versionar notebooks, módulo e dados processados (o `.gitignore` já existe na raiz do repositório da disciplina).
7. **Ensaiar a apresentação** cronometrando, com respostas preparadas para as perguntas prováveis listadas em `projeto/tarefas-suporte-ti.md`.

## 6. Open questions

- Os três critérios das perguntas estão confirmados com o professor? (Ver passo 3 acima.)
- Qual é a data da apresentação? Consta na tarefa do Moodle e ainda não foi informada.
- O professor aceita distribuições empíricas em vez das teóricas do repertório da disciplina (Exponential, Normal, Triangular, Uniform)? A justificativa está pronta (testes de aderência rejeitam as teóricas), mas vale confirmar.
- A dupla está formada ou o trabalho é individual? Não foi definido na conversa.
- Vale mostrar a base da Volvo na apresentação como parte da justificativa da escolha, ou isso consome tempo demais nos 10 minutos?

## 7. Relevant artifacts

**Estrutura de pastas:**

```text
tga/
├── README.md                 índice e ordem de execução
├── HANDOFF.md                este documento
├── trabalho-ga.md            enunciado da disciplina
├── decisao/
│   ├── propostas-tga.md      propostas de pedágio e suporte de TI
│   ├── tarefas-tga.md        tarefas das duas propostas (histórico)
│   └── exploracao_bases_service_desk.ipynb
├── projeto/
│   ├── tarefas-suporte-ti.md  lista de tarefas ativa (54 feitas, 31 abertas)
│   ├── modelo-conceitual.md
│   ├── modelo_service_desk.py
│   ├── modelo_simpy.ipynb
│   ├── preparacao_dados.ipynb
│   └── experimentos.ipynb
└── dados/
    ├── README.md             fontes, licenças e MD5
    ├── brutos/               incident_event_log.csv (46 MB), BPI_Challenge_2013_incidents.xes.gz
    └── processados/          parametros.json, taxas_chegada.csv, tempos_atendimento.csv,
                              incidentes_janela.csv, modelo_calibrado.json, resultados_cenarios.csv
```

**Parâmetros principais** (todos em `dados/processados/parametros.json`):

- 209,5 incidentes por dia útil no 1º nível; 21,5% abertos fora do expediente, que entram em lote às 8h (média 97,7 na segunda, 26 a 32 nos outros dias).
- Escalonamento: 25,3%.
- Atendimento, em horas úteis (média): 0,74 no 1º nível quando resolvido ali, 0,98 no 1º nível quando escalonado, 16,9 no 2º nível.
- Alvos de calibração: fila de 0,276 h no 1º nível e 6,3 h no 2º.
- Validação: tempo líquido de 1,04 h sem escalonamento e 22,8 h com escalonamento; 53,1 escalonados por dia útil.

**Ambiente de execução.** Os notebooks foram executados num ambiente virtual criado no diretório temporário da sessão, que **não existe mais**. Para recriar:

```bash
python3 -m venv .venv
.venv/bin/pip install pandas numpy scipy matplotlib simpy jupyter nbformat nbconvert
cd tga/projeto
../../.venv/bin/jupyter nbconvert --to notebook --execute --inplace modelo_simpy.ipynb
```

O Python do sistema já tem pandas, mas não matplotlib, scipy, simpy nem Jupyter. No Google Colab só falta `simpy`, e o próprio notebook instala.

**Atenção:** os notebooks foram criados por scripts geradores que ficavam no diretório temporário da sessão e **foram perdidos**. Os notebooks no repositório passam a ser a fonte única: edite as células diretamente.

**Fontes citáveis:**

- AMARAL, C.; FANTINATO, M.; PERES, S. *Incident management process enriched event log*. UCI Machine Learning Repository, 2018. DOI 10.24432/C57S4H.
- STEEMAN, W. *BPI Challenge 2013, incidents*. 4TU.ResearchData, 2014.
- ARAÚJO, J. J.; SETTI, J. R. A. Caracterização operacional de praças de pedágio do estado de São Paulo. TRANSPORTES, v. 14, n. 1, 2006 (só para a proposta alternativa de pedágio).

## 8. Instructions for the next session

**Idioma e tom:** o usuário escreve em português; responda em português. O `CLAUDE.md` global pede estilo compacto: sem artigos, sem preenchimento, fragmentos aceitos, sem narrar chamadas de ferramenta, sem tabelas decorativas. Em compensação, arquivos entregáveis (markdown, notebooks, código) são escritos em português normal e completo.

**Markdown:** todo arquivo `.md` segue `~/.markdownlint.json` (todas as regras padrão, sem limite de linha, HTML permitido, estilo de tabela consistente). Na prática: títulos ATX, linha em branco antes e depois de títulos, listas e blocos de código, blocos de código sempre com linguagem, sem espaços no fim de linha, sem linhas em branco duplas, sem títulos repetidos, sem URL nua.

**Nível de detalhe:** o usuário acompanha as decisões técnicas e gosta de saber o porquê, mas não pediu explicações longas de conceitos básicos. Avise sempre quando um número mudar em relação ao que foi dito antes.

**Armadilhas a evitar:**

- Não trate `Active` como tempo de trabalho puro: ele inclui tempo parado. Foi por isso que a capacidade virou parâmetro calibrado.
- Não use o tempo em `New` como entrada do modelo: é fila, que o modelo precisa produzir.
- Ao mexer nas capacidades, lembre que o 2º nível está perto da saturação: diferenças de uma posição mudam muito a fila, e estimativas precisam de rodadas longas (250 dias) e 20 replicações.
- Ao comparar cenários, use a comparação em pares já implementada (mesmas sementes), não compare médias independentes.
- Depois de rodar notebooks, apague o `__pycache__` que o Python cria em `projeto/`.
- Confira os gráficos gerados antes de dar o trabalho por pronto: já houve rótulo colidindo com barra de erro.
- Ao editar um notebook, reexecute-o inteiro e confira que nenhuma célula saiu com erro.
