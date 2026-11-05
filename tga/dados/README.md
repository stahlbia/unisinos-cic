# Dados do TGA

Bases públicas usadas no projeto de suporte de TI. A exploração está em `../decisao/exploracao_bases_service_desk.ipynb` e a preparação dos parâmetros em `../projeto/preparacao_dados.ipynb`.

## Arquivos brutos

Os arquivos em `brutos/` são cópias sem alteração das fontes oficiais. Não editar: qualquer tratamento deve ser feito nos notebooks.

| Arquivo | Base | Origem | Licença | MD5 |
| --- | --- | --- | --- | --- |
| `brutos/incident_event_log.csv` | Incident management process enriched event log (ServiceNow, 2016), extraído do zip oficial | [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/498/incident+management+process+enriched+event+log) | CC BY 4.0 | `f5aa012e580bab2abdf21cdb3556ab06` |
| `brutos/BPI_Challenge_2013_incidents.xes.gz` | BPI Challenge 2013, incidents (Volvo IT, 2012) | [4TU.ResearchData](https://data.4tu.nl/articles/dataset/BPI_Challenge_2013_incidents/12693914/1) | 4TU General Terms of Use | `d4809bd55e3e1c15b017ab4e58228297` |

Se a pasta `brutos/` estiver vazia (por exemplo, no Google Colab), o notebook de exploração baixa os arquivos automaticamente e confere o MD5.

## Arquivos processados

Gerados por `../projeto/preparacao_dados.ipynb` a partir da base UCI. Não editar à mão: rodar o notebook de novo.

| Arquivo | Conteúdo |
| --- | --- |
| `processados/incidentes_janela.csv` | Um incidente por linha: entrada no relógio do modelo, rota e tempos por nível em horas úteis |
| `processados/taxas_chegada.csv` | Taxa de chegada (incidentes por hora) por dia da semana e hora do expediente |
| `processados/tempos_atendimento.csv` | Quantis das distribuições empíricas de atendimento do 1º e do 2º nível |
| `processados/parametros.json` | Parâmetros do modelo, hipóteses de capacidade e indicadores de validação |

## Citação

- AMARAL, C.; FANTINATO, M.; PERES, S. Incident management process enriched event log. UCI Machine Learning Repository, 2018. DOI: [10.24432/C57S4H](https://doi.org/10.24432/C57S4H).
- STEEMAN, W. BPI Challenge 2013, incidents. 4TU.ResearchData, 2014. DOI: [10.4121/uuid:500573e6-accc-4b0c-9576-aa5468b10cee](https://doi.org/10.4121/uuid:500573e6-accc-4b0c-9576-aa5468b10cee).
