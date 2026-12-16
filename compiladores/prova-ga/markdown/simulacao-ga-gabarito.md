# Exercícios de Revisão para Prova do Grau A — Gabarito

> Universidade do Vale do Rio dos Sinos — Unisinos
>
> Disciplina de Compiladores
>
> Enunciados completos: [simulacao-ga.md](simulacao-ga.md). Este arquivo traz só as respostas, os itens já preenchidos e os comentários.

## Gabarito rápido

| Questão | Aula | Resposta |
| --- | --- | --- |
| [01](#questão-01) | 01 — Introdução | C |
| [02](#questão-02) | 01 — Introdução | V – F – V – V – V |
| [03](#questão-03) | 02 — Fundamentos | B |
| [04](#questão-04) | 02 — Fundamentos | E |
| [05](#questão-05) | 02 — Fundamentos | C |
| [06](#questão-06) | 02 — Fundamentos | C (2 – 4 – 1 – 3) |
| [07](#questão-07) | 03 — Léxica manual | D (3 – 4 – 2 – 5 – 1) |
| [08](#questão-08) | 03 — Léxica manual | E |
| [09](#questão-09) | 03 — Léxica manual | D (3 – 2 – 1 – 4 – 1 – 3 – 2) |
| [10](#questão-10) | 03 — Léxica manual | A |
| [11](#questão-11) | 04 — Flex | B (I, II e III) |
| [12](#questão-12) | 05 — Sintática descendente | B |
| [13](#questão-13) | 05 — Sintática descendente | V – F – V – V |
| [14](#questão-14) | 05 — Sintática descendente | E |
| [15](#questão-15) | 05 — Sintática descendente | A |
| [16](#questão-16) | 05 — Sintática descendente | B |
| [17](#questão-17) | 06 — First, Follow e LL(1) | D |
| [18](#questão-18) | 06 — First, Follow e LL(1) | V – V – F – V |
| [19](#questão-19) | 06 — First, Follow e LL(1) | A |
| [20](#questão-20) | 06 — First, Follow e LL(1) | C |

## Aula 01 — Apresentação e introdução a compiladores

### Questão 01

Java: compilado ou interpretado?

**Resposta: alternativa C** — Java combina os dois processos: a tradução do código fonte para bytecode é feita uma única vez, durante a construção do projeto, e a execução desse bytecode cabe à máquina virtual, que o interpreta e, nos trechos mais executados, o traduz para código nativo durante a própria execução.

#### Comentário — Questão 01

A tradução do código fonte para bytecode é feita uma única vez, durante a construção do projeto, e é uma compilação legítima, com todas as fases de análise e de síntese. A execução cabe à máquina virtual, que interpreta o bytecode e, nos trechos mais executados, o traduz para código nativo durante a própria execução, o que constitui uma segunda compilação. É por isso que Java não cabe em uma única categoria, e é a independência do bytecode em relação à plataforma que permite ao mesmo artefato rodar nas estações de desenvolvimento, na integração contínua e nos contêineres de produção.

- **Alternativa A:** ignora o arquivo empacotado, que reúne bytecode resultante de uma tradução prévia, e não código fonte.
- **Alternativa B:** a construção do projeto não gera código nativo: o alvo do compilador é a máquina virtual.
- **Alternativa D:** o bytecode não depende da arquitetura do processador, e é por isso que um único artefato serve a todas.
- **Alternativa E:** inverte os papéis do compilador e do ambiente de execução.

### Questão 02

Fases do compilador, tabela de símbolos e parte inicial/parte final.

**Resposta:** V – F – V – V – V

| Item | Afirmação | Comentário |
| --- | --- | --- |
| **V** | Na linha `preco = 10 # 2;` o caractere `#` não inicia nenhum padrão previsto, e a situação é acusada pelo analisador léxico. | O analisador léxico trabalha sobre o alfabeto da linguagem e falha diante de um caractere que não inicia nenhum padrão previsto, como a cerquilha. |
| **F** | Na linha `total = preco + nome;`, com `preco` inteiro e `nome` cadeia de caracteres, a soma é acusada pelo analisador léxico. | Todos os lexemas são válidos e a forma do comando está correta, de modo que nada há para o analisador léxico acusar; o problema só aparece ao confrontar os tipos declarados com a definição do sinal de mais, verificação de significado que vem depois da análise sintática. |
| **V** | Na linha `total = preco` a ausência do ponto e vírgula é acusada pelo analisador sintático. | Os tokens são individualmente válidos, mas a sequência não corresponde a nenhuma produção da gramática, e é isso que o analisador sintático acusa. |
| **V** | O identificador `total`, inserido na tabela de símbolos pela análise léxica, é consultado nessa mesma entrada pelas fases seguintes. | A tabela de símbolos é estrutura compartilhada: a análise léxica insere o identificador e as fases seguintes consultam e completam a mesma entrada, com tipo, escopo e endereço. |
| **V** | Ao portar o compilador para outro processador, apenas a parte final precisa ser refeita. | É essa separação que permite reaproveitar a parte inicial ao mudar a máquina de destino, e reaproveitar a parte final ao acrescentar uma nova linguagem de origem. |

## Aula 02 — Fundamentos e linguagens formais

### Questão 03

Alfabeto {0, 1}, cadeia e linguagem.

**Resposta: alternativa B** — O conjunto de todas as cadeias sobre o alfabeto é infinito e inclui a cadeia vazia, cujo comprimento é zero.

#### Comentário — Questão 03

O fecho do alfabeto reúne todas as cadeias finitas formadas com seus símbolos e inclui a cadeia de comprimento zero; sempre que o alfabeto tem ao menos um símbolo, esse fecho é infinito, pois não há limite para o comprimento das cadeias. Uma linguagem é qualquer subconjunto desse fecho, e por isso pode ser vazia, finita ou infinita. O comprimento de uma cadeia conta ocorrências, e não símbolos distintos: a cadeia `000` tem comprimento três, e não comprimento um.

### Questão 04

Expressão regular para identificador no estilo C.

**Resposta: alternativa E** — `[A-Za-z_][A-Za-z0-9_]*`

#### Comentário — Questão 04

A expressão traduz a especificação: o primeiro colchete restringe o caractere inicial a letra ou sublinhado, e o fecho de Kleene (o asterisco, que admite zero ou mais repetições) sobre o segundo colchete aceita zero ou mais letras, dígitos ou sublinhados, o que permite o identificador de um único caractere. As cinco expressões foram conferidas por programa contra as listas de exemplos válidos e inválidos.

- **Alternativa A** (`[A-Za-z0-9_]+`): aceita `9abc` e `2x`, pois não restringe o primeiro caractere.
- **Alternativa B** (`[A-Za-z_]+[0-9]*`): recusa `a1b`, em que um dígito é seguido de letra.
- **Alternativa C** (`[A-Za-z_][A-Za-z0-9_]+`): exige no mínimo dois caracteres e recusa `x`.
- **Alternativa D** (`[A-Za-z][A-Za-z0-9]*`): recusa `_temp` e `Porta_2`, por omitir o sublinhado.

### Questão 05

Expressão regular para número real com parte inteira e fracionária obrigatórias.

**Resposta: alternativa C** — `[0-9]+\.[0-9]+`

#### Comentário — Questão 05

A especificação impõe três exigências: ao menos um dígito antes do ponto, o ponto obrigatório e ao menos um dígito depois. O operador de uma ou mais repetições (o sinal de mais), aplicado aos dois grupos de dígitos, atende às três. O ponto precisa ser escapado, escrito `\.`, porque sem a barra invertida ele é um metacaractere que representa qualquer caractere. As cinco expressões foram conferidas por programa contra as duas listas.

- **Alternativa A** (`[0-9]*\.[0-9]*`): aceita `3.`, `.5` e até o ponto isolado.
- **Alternativa B** (`[0-9]+\.[0-9]*`): aceita `3.`, sem dígito depois do ponto.
- **Alternativa D** (`[0-9]+(\.[0-9]+)?`): aceita `3`, sem parte fracionária.
- **Alternativa E** (`[0-9]*\.[0-9]+`): aceita `.5`, sem dígito antes do ponto.

### Questão 06

Hierarquia de Chomsky: tipo de gramática × caracterização.

**Resposta: alternativa C** — 2 – 4 – 1 – 3

| Nº | Caracterização | Comentário |
| --- | --- | --- |
| **2** (Tipo 2, livres de contexto) | Autômato de pilha, gramática livre de contexto, análise sintática; parênteses balanceados e expressões com precedência. | A pilha é memória de profundidade ilimitada, exatamente o recurso necessário para acompanhar o aninhamento dos parênteses, e por isso o tipo 2 é o formalismo da análise sintática. |
| **4** (Tipo 0, irrestritas) | Máquina de Turing, todo o poder computacional, fora do escopo prático; pares programa e entrada em que a execução termina. | Sem restrição sobre a forma das produções, o tipo 0 alcança tudo o que a máquina de Turing reconhece, poder de que nenhuma fase do compilador precisa. |
| **1** (Tipo 3, regulares) | Autômato finito, expressão regular, análise léxica; identificadores de C e números com sinal e expoente. | O autômato finito dispõe apenas do estado corrente como memória, o que basta para descrever a forma dos lexemas e explica por que o tipo 3 sustenta a análise léxica. |
| **3** (Tipo 1, sensíveis ao contexto) | Contexto distante, tratado com apoio da tabela de símbolos; declarar antes de usar. | Declarar antes de usar depende de um contexto distante, que a gramática não expressa; por isso essa exigência é verificada com o apoio da tabela de símbolos, e não pelo analisador sintático. |

## Aula 03 — Análise léxica manual

### Questão 07

Terminologia: token, lexema, padrão, atributo e descarte.

**Resposta: alternativa D** — 3 – 4 – 2 – 5 – 1

| Nº | Descrição | Comentário |
| --- | --- | --- |
| **3** (Padrão) | A regra que descreve a forma de todos os lexemas de uma mesma categoria. | O padrão é a regra, isto é, a descrição da forma, escrita em geral como expressão regular. |
| **4** (Atributo do token) | A informação adicional que acompanha a categoria, como o índice na tabela de símbolos. | O atributo é o complemento do token, necessário porque a categoria sozinha não distingue um identificador de outro. |
| **2** (Lexema) | A sequência concreta de caracteres encontrada no texto fonte, por exemplo `total`. | O lexema é a ocorrência concreta encontrada no arquivo, a cadeia que de fato foi lida, como `total` no trecho apresentado. |
| **5** (Descarte) | O tratamento dado aos espaços e ao comentário `/* acumulador */`. | O descarte é o elemento que costuma ser esquecido: espaços e comentários precisam ser reconhecidos, sob pena de erro léxico, mas não geram token. |
| **1** (Token) | A categoria entregue pelo analisador léxico ao sintático, por exemplo `id`. | O token é a categoria com que essa ocorrência é comunicada ao analisador sintático. |

### Questão 08

Tokens de `limite=20;taxa=limite;`.

**Resposta: alternativa E** — id, igual, num, ponto e vírgula, id, igual, id, ponto e vírgula, totalizando oito tokens.

#### Comentário — Questão 08

São oito tokens, resultado conferido por programa, com os lexemas `limite`, `=`, `20`, `;`, `taxa`, `=`, `limite` e `;`. Dois cuidados:

- O segundo valor é um identificador, e não um número, porque a especificação admite as duas formas.
- Os delimitadores são tokens de pleno direito, pois carregam estrutura; descartam-se apenas os espaços, cuja ausência no arquivo é irrelevante, já que a separação vem do reconhecimento dos padrões.

### Questão 09

Classificação de erros: léxico, sintático, semântico ou de especificação da gramática.

**Resposta: alternativa D** — 3 – 2 – 1 – 4 – 1 – 3 – 2

| Categoria | Situação | Comentário |
| --- | --- | --- |
| **3** (semântico) | `destino = origem;` usa `origem`, que não está no cabeçalho. | Parâmetro nunca declarado: a forma da linha está correta, e a falta só aparece na tabela de símbolos. |
| **2** (sintático) | `= 8080;` sem o parâmetro do lado esquerdo. | Os lexemas são válidos, mas nenhuma produção começa pelo sinal de atribuição, e a sequência não fecha. |
| **1** (léxico) | Comentário aberto com `/*` sem `*/` até o fim do arquivo. | Padrão não encerrado: o arquivo termina enquanto o reconhecedor ainda tenta completar um lexema. |
| **4** (especificação da gramática) | Uma sentença passou a admitir duas árvores de derivação. | Não é erro do arquivo, e sim da gramática, que se corrige por reescrita, não por correção do texto. |
| **1** (léxico) | `versao = 1.2.3;` com o ponto fora de qualquer padrão. | O ponto não pertence a nenhum padrão previsto, e o reconhecedor não forma um lexema válido. |
| **3** (semântico) | `porta` (inteiro) recebe valor de parâmetro cadeia de caracteres. | A forma está correta; o problema de tipo só aparece com a informação da tabela de símbolos. |
| **2** (sintático) | `tentativas = 3` sem o ponto e vírgula final. | Lexemas válidos, mas falta o delimitador da regra da linha, e a sequência não forma produção alguma. |

### Questão 10

Tabela de transição com as cadeias `a1b2`, `1a` e `999`.

**Resposta: alternativa A** — `a1b2`: 0, 1, 1, 1, 1 — identificador. `1a`: 0, 2, 3 — erro léxico. `999`: 0, 2, 2, 2 — número.

| Cadeia | Passos (caractere: estado) | Estado final | Conclusão |
| --- | --- | --- | --- |
| `a1b2` | 0 → a: 1 → 1: 1 → b: 1 → 2: 1 | 1 (final) | identificador |
| `1a` | 0 → 1: 2 → a: 3 | 3 (erro) | erro léxico |
| `999` | 0 → 9: 2 → 9: 2 → 9: 2 | 2 (final) | número |

#### Comentário — Questão 10

- `a1b2` permanece no estado 1, que aceita letras e dígitos, e termina em estado final de identificador.
- `999` permanece no estado 2 a cada novo dígito e termina em estado final de número: esse laço é o que permite numerais de mais de um algarismo, e substituí-lo por uma transição de erro limitaria a linguagem a números de um único dígito.
- `1a` chega ao estado 3 com a letra que segue o dígito, e esse estado não é final, de modo que a cadeia inteira é recusada.

Convém notar que a recusa decorre da condição do teste, que submete a cadeia por inteiro sem reiniciar o reconhecimento: um analisador léxico real reiniciaria após o dígito e devolveria dois tokens válidos, um número e um identificador, cuja ordem seria recusada pelo analisador sintático, e não pelo léxico.

> No PDF original, cada cadeia vem com a tabela de transição com as células consultadas sombreadas (imagens não convertidas); a tabela de passos acima traz a mesma informação.

## Aula 04 — Flex e o analisador léxico

### Questão 11

Regras `"else"` e `[a-z][a-z0-9]*` com as entradas `elseif` e `else`.

**Resposta: alternativa B** — I, II e III.

| Afirmação | Julgamento |
| --- | --- |
| I. `elseif` vira identificador pelo maior casamento (6 caracteres contra 4). | verdadeira |
| II. `else` empata em comprimento e vira palavra reservada pela regra escrita primeiro. | verdadeira |
| III. Invertendo as regras, `else` passaria a ser identificador. | verdadeira |
| IV. A ordem é irrelevante, o gerador sempre prefere palavras reservadas. | falsa |

#### Comentário — Questão 11

O gerador aplica dois critérios, nesta ordem: o **maior casamento** e, somente em caso de empate, a **prioridade textual**, isto é, a regra escrita antes no arquivo. As afirmações I e II aplicam um critério cada, e a III é a consequência direta do segundo: a prioridade é textual, e não semântica. A IV é falsa porque o gerador não conhece a noção de palavra reservada, e é justamente por isso que essas regras são sempre declaradas antes do padrão de identificador.

Vale observar que uma linguagem que adote `elseif` como palavra reservada própria, como ocorre em vários dialetos, precisa declarar uma regra específica para ela antes da regra do identificador; sem essa regra, o maior casamento a transforma em identificador.

## Aula 05 — Análise sintática descendente

### Questão 12

Derivação mais à esquerda de `id + id`.

**Resposta:** alternativa B

```text
E => T El => id El => id + T El => id + id El => id + id
```

#### Comentário — Questão 12

Na derivação mais à esquerda substitui-se, a cada passo, o não terminal mais à esquerda: `E` dá `T El`; `T` dá `id`; `El` dá `+ T El`; `T` dá `id`; e `El` dá `vazio`. Essa é exatamente a ordem em que o analisador preditivo expande a pilha, razão pela qual é a derivação que interessa à análise descendente.

- **Alternativa A:** é a derivação mais à direita, e não a solicitada.
- **Alternativa C:** esquece o `El` final exigido pela produção.
- **Alternativa D:** usa uma produção que não pertence a esta gramática.
- **Alternativa E:** substitui `El` com um `T` ainda pendente à sua esquerda.

### Questão 13

Ambiguidade da gramática `E -> E + E | E * E | id`.

**Resposta:** V – F – V – V

| Item | Afirmação | Comentário |
| --- | --- | --- |
| **V** | Uma gramática é ambígua quando existe ao menos uma sentença com mais de uma árvore de derivação. | Basta uma sentença para que a gramática seja ambígua: não é preciso que o problema apareça em todas as sentenças que ela gera. |
| **F** | A ambiguidade é detectada pelo analisador léxico. | A sequência de tokens é uma só e não depende de árvore alguma; a ambiguidade é propriedade da gramática e se manifesta na análise sintática, não na léxica. |
| **V** | A ambiguidade pode ser eliminada pela reescrita da gramática em níveis (expressão e termo). | Separar a expressão em níveis faz a estrutura da árvore codificar a precedência, e a multiplicação, colocada no nível mais interno, liga-se mais fortemente aos operandos. |
| **V** | Um analisador descendente preditivo não opera sobre uma gramática ambígua sem reescrita prévia. | A gramática ambígua registra mais de uma produção na mesma célula da tabela LL(1), situação que o método não sabe resolver. |

### Questão 14

Eliminação da recursão à esquerda em `Lista -> Lista , id | id`.

**Resposta:** alternativa E

```text
Lista -> id Resto
Resto -> , id Resto
Resto -> vazio
```

#### Comentário — Questão 14

A eliminação segue procedimento mecânico: a parte não recursiva passa a ser o início, e a repetição é transferida a um novo não terminal, recursivo à direita, que recebe a produção vazia como saída do laço. Aqui o início é o identificador e a repetição é a vírgula seguida de identificador. Com essa forma, o procedimento consome o primeiro identificador antes de qualquer chamada, o que elimina o laço infinito, e o novo não terminal decide entre repetir e encerrar com um único token à frente.

- **Alternativa A:** inverte a ordem na repetição e passa a gerar cadeias como `id id ,` (terminada em vírgula), em vez de listas como `id , id`.
- **Alternativa B:** mantém a recursão à esquerda, apenas deslocada para o novo não terminal.
- **Alternativa C:** elimina a recursão à esquerda, mas as duas produções começam com o mesmo token e ainda exigem fatoração.
- **Alternativa D:** conserva a recursão à esquerda e não gera o identificador inicial.

### Questão 15

Asserção e razão sobre recursão à esquerda na descida recursiva.

**Resposta: alternativa A** — As duas asserções são verdadeiras, e a segunda justifica a primeira.

#### Comentário — Questão 15

Na descida recursiva cada não terminal vira um procedimento, e a produção recursiva à esquerda faz com que a primeira instrução seja a chamada a si mesmo. Como essa chamada ocorre antes de qualquer consumo da entrada, o estado do analisador é idêntico e a mesma decisão se repete até a pilha de chamadas se esgotar. Por isso a eliminação da recursão à esquerda é etapa obrigatória de preparação da gramática.

### Questão 16

Interpretação da gramática de regras de preço.

**Resposta: alternativa B** — A regra é formada por uma ou mais linhas; cada linha atribui a um parâmetro um valor, que pode ser tanto um número quanto o nome de um parâmetro; e toda linha termina em ponto e vírgula.

#### Comentário — Questão 16

- `Regra` é formada por `Linha` seguida de `Resto`, e `Linha` não é opcional: por isso toda regra tem pelo menos uma linha.
- `Resto` se repete chamando a si mesmo e só encerra pela produção vazia, o que permite qualquer número de linhas adicionais, sem limite.
- O ponto e vírgula pertence à produção de `Linha`, e não à de `Resto`, de modo que encerra cada linha, e não apenas a última.
- `Valor` tem duas produções alternativas, uma com `num` e outra com `id`, e é isso que permite atribuir tanto um número quanto o nome de um parâmetro.

Erros das demais:

- **Alternativa A:** confunde a produção vazia de `Resto` com a possibilidade de a regra inteira ser vazia.
- **Alternativa C:** ignora a segunda produção de `Valor`, que admite `id`.
- **Alternativa D:** trata `Resto` como se não fosse recursivo.
- **Alternativa E:** desloca o ponto e vírgula da produção de `Linha` para o fim da regra.

## Aula 06 — First, Follow e tabela LL(1)

### Questão 17

Papel de First, Follow e da tabela LL(1).

**Resposta: alternativa D** — First reúne os tokens com que um símbolo pode começar; Follow reúne os tokens que podem aparecer logo depois de um não terminal; e a tabela LL(1) indica, a partir do símbolo no topo da pilha e do token da entrada, qual produção aplicar.

#### Comentário — Questão 17

- **First** olha para o começo: reúne os tokens com que o símbolo pode iniciar a cadeia que ele deriva.
- **Follow** olha para a vizinhança imediata à direita: reúne os tokens que podem vir logo depois de um não terminal.
- **A tabela LL(1)** combina os dois em uma única decisão: a linha vem do símbolo no topo da pilha, a coluna vem do token da entrada, e a célula diz qual produção aplicar.

Erros das demais:

- **Alternativa A:** troca as definições de First e Follow.
- **Alternativa B:** atribui à tabela um papel do analisador léxico, que não decide produção alguma.
- **Alternativa C:** define First como tudo o que o símbolo pode gerar, e não apenas o que pode iniciar a cadeia.
- **Alternativa E:** estende o Follow a qualquer posição posterior, quando ele reúne apenas o que pode vir imediatamente depois do não terminal.

### Questão 18

Propriedades dos conjuntos First e Follow.

**Resposta:** V – V – F – V

| Item | Afirmação | Comentário |
| --- | --- | --- |
| **V** | A cadeia vazia pode pertencer a um First, mas nunca a um Follow. | Gerar nada é possibilidade legítima, registrada pela cadeia vazia no conjunto First; a ausência de símbolo na entrada, por sua vez, é representada pelo marcador de fim. |
| **V** | O marcador de fim pertence, por definição, ao Follow do símbolo inicial. | O marcador é acrescentado ao conjunto Follow do símbolo inicial como passo inicial do algoritmo, porque a análise termina quando toda a entrada foi consumida. |
| **F** | Um não terminal sempre no fim das produções tem Follow vazio. | É o contrário: por estar sempre no fim, ele herda o conjunto Follow do não terminal do lado esquerdo dessas produções, em vez de ficar sem nenhum terminal. |
| **V** | First e Follow são recalculados até nenhum deles mudar. | Como o que se descobre em uma produção alimenta as demais, o cálculo é repetido até atingir um ponto em que nada mais muda. |

### Questão 19

Consultas à tabela LL(1): `M[Resto, $]` e `M[Arg, )]`.

**Resposta: alternativa A** — A consulta de `Resto` com o cifrão aplica `Resto -> vazio`; a de `Arg` com o parêntese que fecha encontra célula vazia, o que caracteriza erro sintático.

#### Comentário — Questão 19

O cifrão entra na linha de `Resto` pela segunda regra de preenchimento: quando o lado direito da produção é anulável, ela é registrada nas colunas do conjunto Follow do lado esquerdo, e o cifrão pertence ao Follow de `Resto`. A célula de `Arg` com o parêntese que fecha está vazia porque nenhuma produção de `Arg` começa por esse símbolo, e célula vazia não é liberdade de escolha nem convite ao retrocesso: é exatamente onde o erro sintático é detectado, no instante da consulta.

- **Alternativa B:** registra na coluna do cifrão a produção que só cabe nas colunas do conjunto First de `Resto`.
- **Alternativa C:** trata a célula vazia como escolha livre entre as produções.
- **Alternativa D:** inverte o resultado das duas consultas.
- **Alternativa E:** atribui à análise preditiva o retrocesso, que é justamente o que o método dispensa.

### Questão 20

Significado das três partes do nome LL(1).

**Resposta: alternativa C** — O primeiro L indica a leitura da entrada da esquerda para a direita; o segundo L indica que a derivação produzida é a mais à esquerda; e o número 1 indica que a decisão é tomada com um único token da entrada à frente.

#### Comentário — Questão 20

O nome descreve três decisões do método:

- **Primeiro L — *left to right*:** a entrada é lida da esquerda para a direita, como um texto.
- **Segundo L — *leftmost derivation*:** a cada passo expande-se o não terminal mais à esquerda, razão pela qual é a derivação mais à esquerda que interessa à análise descendente.
- **(1):** o número entre parênteses é a quantidade de tokens de antecipação, e com 1 o analisador decide olhando um único token da entrada, sem espiar adiante.

Erros das demais:

- **Alternativa A:** troca o significado dos dois L.
- **Alternativa B:** o método de fato percorre a entrada uma só vez e sem retrocesso, mas isso é consequência da tabela de decisão, e não o que o número 1 denota.
- **Alternativa D:** descreve a análise ascendente, que é a da família LR.
- **Alternativa E:** confunde antecipação com quantidade de produções, sendo que qualquer gramática útil tem não terminais com mais de uma produção.
