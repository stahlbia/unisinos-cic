# Tarefas do TGA

O que precisa ser feito para concluir cada projeto. O detalhamento das propostas está em `propostas-tga.md`.

Entrega final de qualquer um dos projetos:

- modelo (`.cfg` do JaamSim ou `.ipynb` do SimPy) executando sem erros;
- relatório no template da disciplina;
- slides em PDF ou PPTX;
- apresentação de cerca de 10 min com demonstração do modelo.

## 1. Projeto pedágio (P3-Gravatai)

### 1.1 Definições

- [ ] Escolher a ferramenta: JaamSim ou SimPy.
- [ ] Definir o segundo processo em sequência (ex.: afunilamento na saída da praça) e confirmar com o professor.
- [ ] Confirmar com o professor o uso de Araújo e Setti (2006) como fonte dos tempos de atendimento.
- [ ] Fechar as três perguntas (cenário + indicador + critério).

### 1.2 Dados de entrada

- [ ] Filtrar o CSV da ANTT para P3-Gravatai e um sentido.
- [ ] Calcular o fluxo médio por hora e a proporção Automática e Manual de cada mês.
- [ ] Extrair do artigo os tempos de atendimento (Tabela 6), os tempos por classe de veículo (Tabela 1), os níveis de serviço (Tabela 7), o teste das chegadas (seção 6.1) e a escolha de cabine (seção 6.3).
- [ ] Registrar a configuração das cabines pelo Street View, com imagem e data da captura.
- [ ] Obter os dados do segundo processo.
- [ ] Definir as distribuições e os parâmetros, com unidades.
- [ ] Montar a tabela de parâmetros com a fonte de cada valor.

### 1.3 Modelo conceitual

- [ ] Desenhar o ACD ou fluxograma do sistema.
- [ ] Listar entidades, atributos, recursos, filas e eventos.
- [ ] Classificar o sistema (terminal ou não terminal) e justificar.
- [ ] Definir a regra de fila: fila única por tipo de cabine ou escolha da menor fila.
- [ ] Listar as hipóteses do modelo.

### 1.4 Modelo computacional

- [ ] Montar um sentido da praça: chegada de veículos, decisão de tipo de pagamento, filas e cabines (TAG, cartão, gerais), segundo processo e saída.
- [ ] Usar nomes significativos nos objetos (ex.: `ChegadaVeiculos`, `DecisaoPagamento`, `FilaGeral`, `CabineGeral1`).
- [ ] Configurar as distribuições e a `ProbabilityList` da decisão de pagamento.
- [ ] Implementar a escolha da menor fila, se adotada.
- [ ] Definir o tempo de simulação e o aquecimento, com justificativa.
- [ ] Configurar no mínimo 10 replicações e a geração do relatório de resultados.
- [ ] Criar os cenários das três perguntas:
  - [ ] P1: fluxo de 800 a 3.000 veículos/h por sentido.
  - [ ] P2: de 5 a 1 cabine geral no fluxo médio de abril a julho.
  - [ ] P3: cobrança manual de 37% para 25% no fluxo limite da P1.
- [ ] Versionar os arquivos (ex.: `tga_pedagio_v1.cfg`) em repositório Git.

### 1.5 Verificação e validação

- [ ] Rodar com valores fixos no lugar das distribuições e comparar com o cálculo manual.
- [ ] Conferir as ligações de cada objeto contra o ACD.
- [ ] Conferir o balanço de entidades (geradas = concluídas + em processo).
- [ ] Comparar o cenário com 1 cabine geral com a fórmula da fila M/G/1.
- [ ] Comparar a vazão simulada com o volume da ANTT e os tempos simulados com os do artigo.
- [ ] Fazer análise de sensibilidade da divisão entre cartão e dinheiro.
- [ ] Registrar verificações e validação em tabela (o que, como e resultado).

### 1.6 Experimentos e análise

- [ ] Executar os cenários com no mínimo 10 replicações cada.
- [ ] Extrair utilização das cabines, fila média, tempo médio de espera e veículos atendidos.
- [ ] Calcular as médias entre replicações e o IC de 95% do indicador principal (fila média por cabine geral).
- [ ] Aumentar as replicações se o IC ficar largo demais para responder às perguntas.
- [ ] Montar tabelas e gráficos por cenário.
- [ ] Responder P1, P2 e P3 com número, unidade, IC e origem.

### 1.7 Relatório, apresentação e entrega

- [ ] Escrever o relatório no template: sistema e perguntas, modelo conceitual, hipóteses, dados com fontes, tempo de simulação e replicações, verificação e validação, experimentos, resultados com IC, conclusões respondendo às três perguntas, limitações e referências.
- [ ] Montar os slides e exportar em PDF ou PPTX.
- [ ] Gravar vídeo de reserva da demonstração.
- [ ] Ensaiar a apresentação em até 10 min, incluindo resposta para "por que tempos de 2006 em São Paulo valem para Gravataí hoje?".
- [ ] Conferir se o modelo executa sem erros e se todos os requisitos mínimos foram atendidos.
- [ ] Enviar modelo, relatório e slides no Moodle até as 19h30 do dia da apresentação.

## 2. Projeto suporte de TI

### 2.1 Definições

- [ ] Escolher a ferramenta: JaamSim ou SimPy (SimPy é mais prático, já que os dados serão tratados em Python).
- [ ] Escolher a base: UCI (CSV, ServiceNow) ou BPI Challenge 2013 (XES, Volvo IT).
- [ ] Confirmar com o professor o uso de base histórica pública como fonte principal.
- [ ] Fechar as três perguntas com os valores reais da base (taxa de escalonamento, número de analistas).

### 2.2 Dados de entrada

- [ ] Baixar a base e registrar versão, licença e forma de citação.
- [ ] Converter para tabela (biblioteca `pm4py`, no caso do XES).
- [ ] Filtrar um período e um grupo de suporte coerentes.
- [ ] Mapear os status para estados do modelo (em fila, em atendimento, em espera externa, concluído) e os grupos para 1º e 2º nível.
- [ ] Tratar chamados reabertos e valores extremos.
- [ ] Calcular os intervalos entre aberturas, em horas úteis.
- [ ] Calcular os tempos de atendimento por nível, somando só os períodos em atendimento.
- [ ] Calcular a taxa de escalonamento do 1º para o 2º nível.
- [ ] Contar os analistas ativos por nível.
- [ ] Montar histogramas, aplicar teste de aderência e escolher as distribuições, com unidades.
- [ ] Montar a tabela de parâmetros com fonte e tamanho da amostra de cada valor.
- [ ] Separar indicadores reais para a validação (vazão semanal, tempo médio em fila, tempo total até a resolução).

### 2.3 Modelo conceitual

- [ ] Desenhar o ACD ou fluxograma do sistema.
- [ ] Listar entidades, atributos, recursos, filas e eventos.
- [ ] Classificar o sistema como não terminal e justificar.
- [ ] Definir o tratamento do horário comercial.
- [ ] Listar as hipóteses do modelo (ex.: analista atende um chamado por vez).

### 2.4 Modelo computacional

- [ ] Montar o fluxo: abertura de chamados, fila e analistas do 1º nível, decisão de escalonamento, fila e analistas do 2º nível e fechamento.
- [ ] Usar nomes significativos nos objetos (ex.: `AberturaChamados`, `FilaNivel1`, `DecisaoEscalonamento`, `FilaNivel2`).
- [ ] Configurar as distribuições e a probabilidade de escalonamento.
- [ ] Definir o tempo de simulação (semanas úteis) e o aquecimento, com justificativa.
- [ ] Configurar no mínimo 10 replicações e a geração do relatório de resultados.
- [ ] Criar os cenários das três perguntas:
  - [ ] P1: configuração atual, medindo o tempo médio em fila no 1º nível.
  - [ ] P2: número atual de analistas do 2º nível, com um a menos, um a mais e dois a mais.
  - [ ] P3: taxa de escalonamento reduzida em 10 pontos percentuais.
- [ ] Versionar os arquivos (ex.: `tga_suporte_v1.ipynb`) em repositório Git.

### 2.5 Verificação e validação

- [ ] Rodar com valores fixos no lugar das distribuições e comparar com o cálculo manual.
- [ ] Conferir as ligações do modelo contra o ACD.
- [ ] Conferir o balanço de entidades (gerados = concluídos + em processo).
- [ ] Comparar o cenário atual com os indicadores reais separados da base.
- [ ] Registrar verificações e validação em tabela (o que, como e resultado).

### 2.6 Experimentos e análise

- [ ] Executar os cenários com no mínimo 10 replicações cada.
- [ ] Extrair utilização dos analistas, fila média por nível, tempo médio em fila, tempo total até a resolução e chamados concluídos.
- [ ] Calcular as médias entre replicações e o IC de 95% do indicador principal (tempo médio em fila no 1º nível).
- [ ] Aumentar as replicações se o IC ficar largo demais para responder às perguntas.
- [ ] Montar tabelas e gráficos por cenário.
- [ ] Responder P1, P2 e P3 com número, unidade, IC e origem.

### 2.7 Relatório, apresentação e entrega

- [ ] Escrever o relatório no template: sistema e perguntas, modelo conceitual, hipóteses, dados com fontes e tratamento aplicado, tempo de simulação e replicações, verificação e validação, experimentos, resultados com IC, conclusões respondendo às três perguntas, limitações e referências.
- [ ] Montar os slides e exportar em PDF ou PPTX.
- [ ] Gravar vídeo de reserva da demonstração.
- [ ] Ensaiar a apresentação em até 10 min, incluindo resposta para "como o tempo de atendimento foi separado do tempo de espera?".
- [ ] Conferir se o modelo executa sem erros e se todos os requisitos mínimos foram atendidos.
- [ ] Enviar modelo, relatório e slides no Moodle até as 19h30 do dia da apresentação.
