# Propostas de sistema para o TGA

Duas alternativas de sistema para o Trabalho de Grau A, com modelo conceitual, fontes de dados, perguntas no padrão cenário + indicador + critério, hipóteses e riscos de cada uma.

Requisitos do enunciado (`../trabalho-ga.md`) usados como referência:

- dois ou mais processos em sequência e ao menos uma decisão de rota;
- distribuições justificadas, com fonte declarada (observação direta, registros históricos ou estimativa de especialista) e unidades explícitas;
- tempo de simulação justificado e no mínimo dez replicações;
- três perguntas mensuráveis, com intervalo de confiança (IC) do indicador principal.

## Resumo comparativo

| Critério | 1. Pedágio | 2. Suporte de TI |
| --- | --- | --- |
| Coleta presencial | Não | Não |
| Fonte dos tempos | Artigo publicado (registro histórico) | Base pública de chamados (registro histórico) |
| Processos em sequência | Pendente de definição | Atendimento no 1º nível e no 2º nível |
| Decisão de rota | Tipo de pagamento (TAG, cartão, dinheiro) | Resolvido no 1º nível ou escalonado |
| Esforço principal | Montar cenários e hipóteses | Limpeza e preparação dos dados em Python |
| Principal risco | Segundo processo em sequência | Separar tempo de atendimento de tempo de espera |

## 1. Praça de pedágio (P3-Gravatai, VIA SUL)

### 1.1 Descrição do sistema

Praça de pedágio da concessionária VIA SUL em Gravataí, com cobrança nos dois sentidos. Segundo o Street View, cada sentido tem 11 cabines:

- 3 cabines exclusivas para TAG;
- 3 cabines exclusivas para pagamento por aproximação com cartão;
- 5 cabines gerais.

O estudo modela um sentido da praça. Todos os dados vêm de fontes online, sem coleta presencial.

### 1.2 Modelo conceitual do pedágio

```mermaid
flowchart LR
    A[Chegada de veículos<br/>Exponential] --> B{Tipo de pagamento}
    B -->|TAG| C[Fila e cabines TAG<br/>3 cabines]
    B -->|Cartão| D[Fila e cabines de cartão<br/>3 cabines]
    B -->|Dinheiro| E[Fila e cabines gerais<br/>5 cabines]
    C --> F[Segundo processo<br/>a definir]
    D --> F
    E --> F
    F --> G[Saída]
```

- Entidade: veículo.
- Recursos: cabines TAG, cabines de cartão e cabines gerais.
- Filas: uma por cabine, com escolha da menor fila dentro do tipo permitido.
- Decisões de rota: tipo de pagamento (probabilística) e escolha da cabine com menor fila (condicional).

### 1.3 Fontes de dados do pedágio

| Dado | Fonte | Valor |
| --- | --- | --- |
| Volume diário (dois sentidos) | ANTT, CSV mensal consolidado 2026 | 30 a 38 mil veículos/dia de março a julho; 65 mil veículos/dia em janeiro |
| Fluxo médio por sentido | ANTT (volume diário ÷ 2 ÷ 24 h) | cerca de 780 veículos/h em abril; cerca de 1.350 veículos/h em janeiro |
| Tipo de cobrança | ANTT, jan. a jul. 2026 | Automática 63,0% e Manual 37,0% |
| Tendência da cobrança manual | ANTT | 41,7% em janeiro e 32,1% em junho |
| Tipo de veículo | ANTT | Passeio 82,0%, Comercial 16,8%, Moto 1,2% |
| Distribuição das chegadas | Araújo e Setti (2006), seção 6.1 | Exponential aceita pelo teste de Kolmogorov-Smirnov em janelas de 1 h |
| Tempo de cobrança em dinheiro | Araújo e Setti (2006), Tabela 6 | média 24,28 s, desvio padrão 11,38 s, mediana 21 s, moda 13 s, n = 521 |
| Tempo em dinheiro sem troco | Araújo e Setti (2006), Tabela 6 | média 15,17 s, desvio padrão 7,75 s, n = 804 |
| Tempo com cartão sem contato | Araújo e Setti (2006), Tabela 6 | média 9,88 s, desvio padrão 4,94 s, n = 121 |
| Tempo na TAG (AVI) | Araújo e Setti (2006), Tabela 6 | média 3,19 s, desvio padrão 0,87 s, n = 3.945 |
| Tempo por classe de veículo | Araújo e Setti (2006), Tabela 1 | automóveis 18,92 s; caminhões 30,79 s; ônibus 23,96 s |
| Escolha da cabine | Araújo e Setti (2006), seção 6.3 | 72,78% escolhem o lado em que chegam; 88,70% escolhem a menor fila |
| Nível de serviço | Araújo e Setti (2006), Tabela 7 | fila média por cabine: A ≤ 1, B ≤ 2, C ≤ 3, D ≤ 5, E ≤ 30, F > 30 |
| Número de cabines | Google Street View | 3 TAG, 3 cartão, 5 gerais por sentido |

### 1.4 Distribuições propostas para o pedágio

| Atividade | Distribuição (JaamSim) | Parâmetros | Justificativa |
| --- | --- | --- | --- |
| Chegada de veículos | `ExponentialDistribution` | média = 3.600 s ÷ fluxo horário (ex.: 780 veículos/h dá 4,6 s) | Teste K-S do artigo e volume ANTT |
| Passagem na TAG | `NormalDistribution` | média 3,19 s, desvio padrão 0,87 s, `MinValue` 0 s | Tabela 6, distribuição simétrica e estreita |
| Cobrança por cartão | `GammaDistribution` | média 9,88 s, shape 4,0 | Tabela 6; shape = (média ÷ desvio padrão)² |
| Cobrança em dinheiro | `GammaDistribution` | média 24,28 s, shape 4,6 | Tabela 6; histograma assimétrico à direita (moda < mediana < média) |

A `NormalDistribution` representaria mal os tempos de cobrança manual, porque a Figura 1 do artigo mostra cauda longa à direita.

### 1.5 Perguntas do pedágio

Cálculo preliminar indica utilização baixa das cabines no fluxo médio de 24 h (cerca de 40% nas cabines gerais em janeiro). Por isso, as perguntas usam varredura de fluxo horário, como no artigo de referência, em vez de depender só da média diária.

1. **Capacidade**: com a configuração atual (3 TAG, 3 cartão, 5 gerais), variando o fluxo de 800 a 3.000 veículos/h por sentido, a partir de qual fluxo a fila média nas cabines gerais ultrapassa 3 veículos por cabine (sai do nível de serviço C)?
   - Indicador principal: fila média por cabine geral, com IC de 95%.
   - Leitura: comparar o fluxo limite com a média de janeiro (cerca de 1.350 veículos/h) e obter a margem para picos.
2. **Dimensionamento**: no fluxo médio de abril a julho (cerca de 780 veículos/h por sentido), quantas das 5 cabines gerais podem ser fechadas mantendo o tempo médio de espera nas cabines gerais abaixo de 30 s?
   - Cenários: 5, 4, 3, 2 e 1 cabine geral.
3. **Adesão à TAG**: no fluxo limite encontrado na pergunta 1, se a cobrança manual cair de 37% para 25%, seguindo a tendência observada em 2026, a praça passa a operar em nível de serviço B ou melhor (fila média ≤ 2 veículos por cabine)?
   - Cenário: alteração da `ProbabilityList` do `Branch` de tipo de pagamento.

### 1.6 Hipóteses do pedágio

- Os tempos medidos em praças de São Paulo em 2006 representam a praça de Gravataí em 2026.
- O pagamento por aproximação com cartão tem o mesmo tempo do "cartão inteligente sem contato" do artigo.
- A cobrança "Manual" da ANTT inclui dinheiro e cartão. A divisão entre as duas formas não consta na base e é tratada como parâmetro de cenário (ex.: 50% e 50%), com análise de sensibilidade.
- As cabines gerais recebem apenas pagamento em dinheiro; veículos com TAG e cartão usam as cabines exclusivas.
- Tempos de atendimento acima de 60 s foram descartados pelos autores do artigo (cerca de 1% da amostra).
- Chegadas seguem processo de Poisson dentro de cada hora simulada.

### 1.7 Pendências e riscos do pedágio

- **Segundo processo em sequência**: o pedágio tem apenas o processo de cobrança. Uma opção é modelar o afunilamento na saída da praça, onde as 11 cabines convergem para 2 ou 3 faixas da rodovia. Validar com o professor no checkpoint 1.
- **Fonte secundária**: confirmar com o professor que o uso do artigo como fonte dos tempos atende ao critério de dados justificados.
- **Idade dos dados**: artigo de 2006, antes de pix e pagamento por aproximação. Declarar como limitação.

## 2. Suporte de TI

### 2.1 Descrição do sistema

Central de suporte de TI (service desk) que recebe chamados, atende no 1º nível e escalona para o 2º nível os chamados que o 1º nível não resolve. Todos os dados vêm de bases públicas com o histórico real de chamados, sem coleta presencial. "Suporte de tecnologia da informação" consta entre os exemplos adequados do enunciado.

### 2.2 Modelo conceitual do suporte

```mermaid
flowchart LR
    A[Abertura de chamados] --> B[Fila do 1º nível]
    B --> C[Atendimento no 1º nível]
    C --> D{Resolvido?}
    D -->|Sim| G[Fechamento]
    D -->|Não| E[Fila do 2º nível]
    E --> F[Atendimento no 2º nível]
    F --> G
```

- Entidade: chamado.
- Recursos: analistas do 1º nível e analistas do 2º nível.
- Filas: fila de cada nível.
- Processos em sequência: atendimento no 1º nível e no 2º nível.
- Decisão de rota: resolução no 1º nível ou escalonamento (probabilística, pela proporção observada na base).

### 2.3 Bases de dados do suporte

| Base | Conteúdo | Formato | Campos úteis |
| --- | --- | --- | --- |
| [Incident management process enriched event log (UCI)](https://archive.ics.uci.edu/dataset/498/incident+management+process+enriched+event+log) | ServiceNow de uma empresa de TI, anonimizado; 24.918 chamados e 141.712 eventos; licença CC BY 4.0 | CSV | `opened_at`, `sys_updated_at`, `resolved_at`, `closed_at`, `incident_state`, `assignment_group`, `assigned_to`, `reassignment_count`, `priority`, `category` |
| [BPI Challenge 2013, incidents (4TU)](https://data.4tu.nl/articles/dataset/BPI_Challenge_2013_incidents/12693914/1) | Volvo IT Bélgica; 7.554 chamados e 65.533 eventos | XES (XML), convertível com a biblioteca `pm4py` | status `Queued/Awaiting Assignment` (em fila), `Accepted/In Progress` (em atendimento), `Completed`; time de suporte; nível; responsável |

Evitar bases de chamados sintéticas (geradas artificialmente), comuns no Kaggle: não são registros reais.

### 2.4 Preparação dos dados do suporte

1. Carregar a base e filtrar um período e um grupo de suporte coerentes.
2. Calcular os intervalos entre aberturas de chamados, em horário comercial.
3. Calcular o tempo de atendimento a partir das transições de status (tempo em "em atendimento"), descontando estados de espera (fila, aguardando usuário).
4. Calcular a proporção de chamados escalonados do 1º para o 2º nível.
5. Contar analistas distintos por nível e período, para definir a capacidade dos recursos.
6. Montar histogramas e escolher as distribuições, com unidades explícitas.

### 2.5 Perguntas do suporte

1. **Espera no 1º nível**: com o número atual de analistas no 1º nível, o tempo médio em fila até o início do atendimento fica abaixo de 4 h úteis?
   - Indicador principal: tempo médio em fila no 1º nível, com IC de 95%.
2. **Dimensionamento do 2º nível**: quantos analistas de 2º nível são necessários para manter a utilização abaixo de 85% e a fila média abaixo de 10 chamados?
   - Cenários: número atual de analistas, com um a menos e um a dois a mais.
3. **Escalonamento**: se a taxa de escalonamento cair 10 pontos percentuais em relação à observada (por exemplo, com uma base de conhecimento no 1º nível), o tempo médio total até a resolução cai pelo menos 20%?
   - Cenário: alteração da `ProbabilityList` do `Branch` de escalonamento.

### 2.6 Hipóteses e riscos do suporte

- **Tempo de resolução não é tempo de atendimento**: o intervalo entre abertura e fechamento inclui fila, espera pelo usuário, noites e fins de semana. Separar os estados é a parte mais trabalhosa.
- **Analistas atendem vários chamados ao mesmo tempo**: representar cada nível como recurso com capacidade igual ao número de analistas é simplificação a declarar.
- **Sistema não terminal**: o backlog passa de um dia para o outro, o que exige período de aquecimento (aula 06).
- **Observabilidade**: o enunciado lista como inadequados os sistemas que a dupla não tem como observar. Confirmar com o professor que uma base histórica pública atende ao critério.

## Próximos passos (checkpoint 1)

1. Escolher uma das duas propostas.
2. Formar a dupla e registrar o sistema escolhido.
3. Levar as três perguntas da proposta escolhida para validação.
4. Confirmar com o professor os pontos em aberto:
   - pedágio: segundo processo em sequência e uso do artigo como fonte dos tempos;
   - suporte de TI: uso de base histórica pública como fonte principal.

## Referências

- AGÊNCIA NACIONAL DE TRANSPORTES TERRESTRES (ANTT). [Volume de Tráfego nas Praças de Pedágio](https://dados.antt.gov.br/dataset/volume-trafego-praca-pedagio). Portal de Dados Abertos da ANTT.
- ARAÚJO, J. J.; SETTI, J. R. A. [Caracterização operacional de praças de pedágio do estado de São Paulo](https://transportes.anpet.org.br/anpet/article/download/58/47/183). TRANSPORTES, v. 14, n. 1, p. 33-44, 2006.
- AMARAL, C.; FANTINATO, M.; PERES, S. [Incident management process enriched event log](https://archive.ics.uci.edu/dataset/498/incident+management+process+enriched+event+log). UCI Machine Learning Repository, 2018.
- STEEMAN, W. [BPI Challenge 2013, incidents](https://data.4tu.nl/articles/dataset/BPI_Challenge_2013_incidents/12693914/1). 4TU.ResearchData, 2014.
- [BPI Challenge 2013](https://ais.win.tue.nl/bpi/2013/challenge.html). Eindhoven University of Technology.
