# TGA: estudo de simulação de um service desk

Trabalho de Grau A de Simulação e Modelagem de Sistemas. Sistema estudado: central de suporte de TI com dois níveis de atendimento, modelada em SimPy a partir da base pública de incidentes da UCI (ServiceNow, 2016).

## Estrutura

| Pasta | Conteúdo |
| --- | --- |
| `decisao/` | Escolha do tema e da base de dados. Material anterior à definição do estudo. |
| `projeto/` | O estudo em si: modelo conceitual, preparação dos dados, modelo, calibração, validação e experimentos. |
| `dados/` | Bases brutas e arquivos processados, usados pelas duas pastas. |
| `trabalho-ga.md` | Enunciado da disciplina. |

### `decisao/`

| Arquivo | Conteúdo |
| --- | --- |
| `propostas-tga.md` | As duas propostas finalistas (praça de pedágio e suporte de TI), com perguntas, fontes e riscos de cada uma. |
| `tarefas-tga.md` | Lista de tarefas das duas propostas, feita antes da escolha final. |
| `exploracao_bases_service_desk.ipynb` | Comparação entre as bases UCI e BPI Challenge 2013, que levou à escolha da UCI. |

### `projeto/`

| Arquivo | Conteúdo |
| --- | --- |
| `tarefas-suporte-ti.md` | Lista de tarefas ativa: o que já foi feito e o que falta. |
| `modelo-conceitual.md` | ACD, fluxograma, elementos, classificação do sistema e hipóteses. |
| `preparacao_dados.ipynb` | Transforma o log de incidentes nos parâmetros do modelo. |
| `modelo_service_desk.py` | Código do modelo em SimPy, usado pelos dois notebooks abaixo. |
| `modelo_simpy.ipynb` | Verificação, aquecimento, calibração das capacidades e validação. |
| `experimentos.ipynb` | Cenários das três perguntas, com replicações e intervalos de confiança. |

### `dados/`

Fontes, licenças e MD5 estão em `dados/README.md`. Em `brutos/` ficam as bases originais, sem alteração; em `processados/`, os arquivos gerados por `projeto/preparacao_dados.ipynb` e pelos notebooks do modelo.

## Como executar

Os notebooks encontram a pasta `dados/` a partir do diretório em que são abertos, então basta executá-los de dentro da própria pasta (`decisao/` ou `projeto/`). A ordem é:

1. `decisao/exploracao_bases_service_desk.ipynb` (baixa as bases, se faltarem)
2. `projeto/preparacao_dados.ipynb`
3. `projeto/modelo_simpy.ipynb`
4. `projeto/experimentos.ipynb`

Bibliotecas necessárias: `pandas`, `numpy`, `scipy`, `matplotlib` e `simpy`.

## Estado atual

Modelo conceitual, preparação dos dados, modelo, calibração, validação e experimentos concluídos. Faltam a análise de sensibilidade, o relatório no template da disciplina e os slides. O detalhamento está em `projeto/tarefas-suporte-ti.md`.
