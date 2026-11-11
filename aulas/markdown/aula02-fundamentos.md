# Aula 02 — Fundamentos e linguagens formais

> Ciência da Computação · Unisinos · Compiladores
>
> Da teoria das linguagens formais ao projeto de um tradutor
>
> Prof. Alex Roehrs — <alexr@unisinos.br>

Tópicos: expressões regulares e autômatos · gramáticas · Chomsky · projeto de tradutores.

## Conhecimentos prévios

### Pressupostos desta unidade

- Tradutores em toda parte: IDE (ambiente integrado de desenvolvimento), navegador e banco de dados.
- Cinco fases: léxica, sintática, semântica, geração, otimização.
- Front-end depende da linguagem, back-end da máquina.

Esta unidade trata das duas ferramentas matemáticas que sustentam as duas primeiras fases do compilador: as **expressões regulares (ER)**, empregadas na análise léxica, e as **gramáticas livres de contexto (GLC)**, empregadas na análise sintática.

### Plano de estudo

1. **Alfabetos, cadeias e linguagens** — o vocabulário fundamental, apresentado de forma objetiva.
2. **Expressões regulares e autômatos** — a ferramenta da análise léxica.
3. **Gramáticas livres de contexto** — a ferramenta da análise sintática.
4. **Hierarquia de Chomsky** — por que cada fase usa uma ferramenta diferente.
5. **Do projeto ao analisador** — o fluxo de trabalho e os equívocos mais frequentes.

## 01 — O vocabulário fundamental

Alfabeto, cadeia, linguagem: três definições que sustentam toda a disciplina.

### Alfabeto, cadeia e linguagem

| Conceito | Definição | Exemplos |
| --- | --- | --- |
| Alfabeto (Σ) | conjunto finito de símbolos | `Σ = { a, b }` · `Σ = { 0, 1 }` · Σ = todos os caracteres ASCII (American Standard Code for Information Interchange) |
| Cadeia | sequência finita de símbolos do alfabeto; o símbolo ε (épsilon) denota a cadeia vazia: a cadeia com zero símbolos, de comprimento zero | `abba` · `0110` · `int x;` · `ε` |
| Linguagem | conjunto de cadeias sobre um alfabeto | L = { cadeias com número par de a } · L = programas C válidos |

Toda a disciplina se organiza em torno de uma questão: **esta cadeia pertence a esta linguagem? Em caso afirmativo, qual é a sua estrutura?**

Símbolos: Σ (sigma maiúsculo) = alfabeto; ε (épsilon) = cadeia vazia.

### Todo programa válido é elemento de um conjunto

Conjuntos aninhados, do maior ao menor:

1. Todas as cadeias possíveis de caracteres — ex.: `x@#$ %`
2. Cadeias lexicamente válidas — ex.: `int ; ; ;`
3. Estruturas sintaticamente válidas — ex.: `x = y + 1;` (y não declarada)
4. Programas válidos — ex.: `int y; y = 2;`

- **Erro léxico: símbolo fora do alfabeto.** A cadeia `x@#$` contém caracteres que o alfabeto da linguagem não prevê: a análise léxica rejeita a cadeia.
- **Erro sintático: estrutura inexistente.** A cadeia `int ; ; ;` contém apenas tokens válidos, porém sem estrutura de comando: a análise sintática rejeita a cadeia.
- **Erro semântico: significado incorreto.** O comando `x = y + 1;` usa a variável `y` sem declaração prévia: a análise semântica rejeita o programa.
- **Programa válido: aprovado nas três fases.** O programa `int y; y = 2;` atravessa as três verificações e alcança a geração de código.

Cada fase do compilador funciona como uma peneira mais fina: o conjunto de cadeias aceitas encolhe até restarem apenas os programas válidos.

### Três operações constroem qualquer linguagem

- Linguagem é conjunto; portanto, as operações de conjunto se aplicam.
- Duas operações são específicas de cadeias e aparecem em toda expressão regular.

| Operação | Notação | Significado | Exemplo | Na ER |
| --- | --- | --- | --- | --- |
| União | L1 ∪ L2 | toda cadeia que está em uma ou na outra | {a, b} ∪ {c} = {a, b, c} | operador `\|` |
| Concatenação | L1 · L2 | toda cadeia de L1 seguida de toda cadeia de L2 | {ca, do} · {sa, la} = {casa, cala, dosa, dola} | justaposição: `ab` denota a seguido de b |
| Fecho de Kleene | L\* | zero ou mais repetições, concatenadas | {a}\* = {ε, a, aa, aaa, ...} | operador `*`; alguns autores adotam a denominação Fechamento de Kleene |

A cadeia vazia ε é o elemento neutro da concatenação, assim como o zero é da soma. Ela sempre pertence a L\*, mesmo quando L é vazia.

Ao escrever `[a-z][a-z0-9]*` para um identificador, aplicam-se concatenação, união e fecho, nessa ordem.

Símbolos: ∪ = união de conjuntos; · (ponto central) = concatenação; \* = fecho; ε (épsilon) = cadeia vazia.

## 02 — Expressões regulares

A ferramenta com que se descreve um token e que o Flex (Fast Lexical Analyzer Generator, gerador rápido de analisadores léxicos) converte em código. Operadores · padrões de token · autômatos.

### Três operadores descrevem qualquer token

| Operador | Forma | Significado | Exemplo |
| --- | --- | --- | --- |
| Concatenação | `ab` | a seguido de b | `if` reconhece exatamente 'if' |
| União (ou) | `a \| b` | a ou b | `int\|float\|char` reconhece qualquer um dos tipos |
| Fecho (repetição) | `a*` | zero ou mais a | `[0-9]*` reconhece nenhum ou vários dígitos |

#### Abreviações de uso corrente (açúcar sintático), reconhecidas pelo Flex

| Forma | Significado |
| --- | --- |
| `a+` | um ou mais a |
| `a?` | zero ou um a |
| `a{2,4}` | de 2 a 4 repetições |
| `[a-z]` | qualquer letra minúscula |
| `[^0-9]` | qualquer caractere que não seja dígito |
| `.` | qualquer caractere |

Esses padrões já são usados em busca de editor e em validação de formulário. Aqui, tornam-se a especificação formal dos tokens.

Símbolos: `|` = ou; `*` = zero ou mais; `+` = um ou mais; `?` = opcional; `[ ]` = classe de caracteres; `^` em `[ ]` = negação; `.` = qualquer caractere; `{ }` = repetições.

### Os tokens de uma linguagem de exemplo

| Token | Expressão regular | Observação |
| --- | --- | --- |
| Palavras reservadas | `int\|float\|char` | as três da linguagem de exemplo |
| Identificador | `[a-zA-Z_][a-zA-Z0-9_]*` | regra do C: começa com letra ou sublinhado |
| Número inteiro | `[0-9]+` | um ou mais dígitos |
| Número real | `[0-9]+\.[0-9]+` | o ponto precisa ser escapado |
| Pontuação | `[,;(){}]` | vírgula, ponto e vírgula, chaves, parênteses |
| Espaço em branco | `[ \t\n]+` | reconhecido para ser descartado |

Símbolos: `[ ]` = classe de caracteres; `+` = um ou mais; `*` = zero ou mais; `\` = escape (`\.` é o ponto literal).

### O autômato que reconhece um identificador

```text
            letra ou _              outro caractere (ex.: hífen)
início -> (q0) ----------> ((q1)) ---------------------------> erro
            |              ^    |
            |              |____| letra, dígito ou _
            | dígito no início
            v
           erro
```

- Estado duplo `((q1))` = aceitação: se a cadeia terminar aqui, é um identificador válido.
- Não há símbolo de fim: ao terminar a entrada, vale o estado em que o autômato parou; no léxico, o primeiro caractere estranho ao padrão encerra o token: maior casamento.

| Entrada | Resultado |
| --- | --- |
| `contador` | aceita |
| `_x2` | aceita |
| `2contador` | rejeita: começa com dígito |
| `conta-dor` | rejeita: hífen não pertence |

O que o Flex automatiza: a partir da expressão regular escrita, ele constrói este autômato e gera o código C que o executa, tema do estudo do gerador de analisadores léxicos.

### Determinístico e não determinístico

#### AFD (autômato finito determinístico)

- Determinístico significa sem escolha: a cada passo existe um único caminho possível.
- De cada estado, cada símbolo leva a exatamente um estado.
- Rápido: um passo por caractere lido.
- É o que efetivamente executa dentro do analisador léxico.

#### AFN (autômato finito não determinístico)

- Não determinístico significa com escolha: o mesmo símbolo admite vários caminhos, explorados em paralelo.
- Um símbolo pode levar a vários estados, e existem transições vazias.
- Mais fácil de construir a partir de uma ER.
- Todo AFN pode ser convertido em AFD equivalente.

O caminho que o Flex percorre automaticamente:

```text
ER -> AFN -> AFD -> AFD mínimo -> código C
```

### Expressões regulares fora da disciplina

- **Busca no editor:** o recurso localizar e substituir opera por padrão, e não por texto exato: é o mesmo motor de ER com outra interface. Ex.: `colou?r` — o operador `?` torna o u opcional: encontra color e colour.
- **Validação de formulário:** endereço eletrônico, CPF (Cadastro de Pessoas Físicas) e telefone são validados por ER em praticamente todo sistema web. Ex.: `[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}` aceita 123.456.789-01 e rejeita 12345.
- **Busca em registros de execução:** o comando grep filtra gigabytes de registros (logs) por padrão: é a ER trabalhando em escala. Ex.: `grep -E 'ERRO|FALHA' servidor.log` lista somente as linhas que contêm ERRO ou FALHA.
- **Realce de sintaxe:** as cores do editor resultam de padrões: cada trecho do texto recebe a cor da ER que o reconhece. Ex.: `//.*` reconhece o comentário de linha e aplica a cor correspondente.

Nesta disciplina a ER muda de papel: deixa de ser conveniência e torna-se a especificação formal do conjunto de lexemas de cada token.

### A tabela de transição em funcionamento

Identificador: `[a-zA-Z_][a-zA-Z0-9_]*`

- **Linha:** o estado atual do autômato.
- **Coluna:** a categoria do caractere lido.
- **Célula:** o próximo estado a assumir.

| estado | letra | dígito | `_` | outro |
| --- | --- | --- | --- | --- |
| q0 | q1 | erro | q1 ① | erro |
| q1 \* | q1 ② | q1 ③ | q1 | fim ④ |

\* estado de aceitação · a célula *fim* devolve o token e recomeça em q0.

Execução passo a passo com a entrada `_x2`:

1. ① estado q0, lê o caractere `_` — linha q0, coluna `_`: vai para q1.
2. ② estado q1, lê o caractere `x` — linha q1, coluna letra: permanece em q1.
3. ③ estado q1, lê o caractere `2` — linha q1, coluna dígito: permanece em q1.
4. ④ fim da entrada, parado em q1 — q1 é estado de aceitação: cadeia aceita.

Resultado: **ACEITA** · devolve o token `ID(_x2)`.

- Executar o autômato é apenas consultar a matriz: ler o caractere, cruzar linha e coluna e assumir o novo estado.
- Na simulação manual a tabela é preenchida à mão; com o gerador, o Flex a produz automaticamente.

Toda análise léxica, em qualquer compilador, reduz-se a uma tabela e um laço que lê um caractere por vez.

### Comentários, strings e o maior casamento possível

- **Comentários:** onde termina `/* ... */` quando há outro `/*` em seu interior? Regra: o primeiro `*/` encerra o comentário. Comentário aninhado exige contador, e a maioria das linguagens o proíbe.
- **Strings:** como tratar as aspas escapadas no interior da cadeia, como em `\"`? O padrão precisa tratar o escape, e string sem fechar até o fim do arquivo é erro léxico com linha.
- **Maior casamento:** diante de `intx`, o léxico devolve `int` seguido de `x`? Não: a regra é sempre o maior casamento possível; portanto, `intx` constitui um único identificador.

Regra do maior casamento e ordem das regras: as duas convenções adotadas por todo gerador de analisador léxico.

### Três notações equivalentes para a mesma linguagem

- Qualquer linguagem regular descrita em uma das três notações pode ser descrita nas outras duas: a conversão é automática, por algoritmo.
- Analogia: a mesma ideia expressa em três idiomas, com tradução mecânica entre eles. Abaixo, o mesmo identificador nas três notações.

**Expressão regular** — adequada à escrita e à leitura por humanos:

```text
[a-z][a-z0-9]*
```

**Autômato finito** — adequado à execução pela máquina, em tempo linear:

```text
q0 --letra--> q1
q1 --letra,dígito--> q1
```

**Gramática regular** — adequada a provar propriedades e a conectar com a hierarquia de Chomsky:

```text
I -> letra R | letra
R -> letra R | dígito R
     | letra | dígito
```

#### Relevância prática

- Escreve-se apenas a expressão regular, a notação mais acessível: o Flex executa todas as conversões.
- Cadeia de conversão: ER → AFN → AFD → tabela em C; somente a primeira e a última ficam visíveis para quem programa.

Gramática regular é o caso particular de GLC em que toda produção tem no máximo um não terminal, sempre na mesma extremidade.

Símbolos: ≡ = mesmo poder expressivo; `->` = produz (reescreve-se como); `|` = alternativa (ou).

## 03 — Gramáticas livres de contexto

O que as expressões regulares não descrevem e a razão de ser da análise sintática. Limite das ER · GLC · derivação · árvore.

### Por que expressão regular não basta

O desafio: aceitar somente parênteses balanceados.

| Entrada | Resultado esperado |
| --- | --- |
| `( )` | aceitar |
| `( ( ) )` | aceitar |
| `( ( ( ) ) )` | aceitar |
| `( (` | rejeitar |
| `) (` | rejeitar |

#### Impossível para expressão regular

- Aceitar n aberturas e exigir n fechamentos obriga a contar até um n sem limite.
- O autômato finito tem memória finita: para profundidade suficientemente grande, os estados se esgotam.
- Analogia: conferir se todas as portas abertas foram fechadas sem poder anotar quantas se abriram.

#### A solução: a recursão da gramática livre de contexto

- A GLC pode referir-se a si mesma: a regra `E -> ( E ) | ε` descreve aninhamento de qualquer profundidade.
- Derivação de `( ( ) )`: `E ⇒ ( E ) ⇒ ( ( E ) ) ⇒ ( ( ) )`, com a última regra trocando E por ε.
- A recursão desempenha o papel de memória: exatamente o recurso de que a expressão regular não dispõe.

Critério prático: sempre que for preciso contar ou aninhar, a tarefa pertence à análise sintática, e não à léxica.

Símbolos: ε (épsilon) = cadeia vazia; ⇒ = passo de derivação; `->` = produz; `|` = alternativa (ou).

### A expressão regular que aparenta funcionar

As duas abordagens:

```python
import re
er = re.compile(r'^\(*\)*$')   # abre várias, fecha várias

def balanceado(s):              # a versão com pilha
    p = 0                       # p conta o que está aberto
    for ch in s:
        if ch == '(': p += 1    # abriu: soma
        elif ch == ')':
            p -= 1              # fechou: subtrai
            if p < 0: return False
    return p == 0               # fecha tudo que abriu?
```

Saída obtida em execução:

| Entrada | Com ER | Com pilha |
| --- | --- | --- |
| `()` | aceita | aceita |
| `(())` | aceita | aceita |
| `((()))` | aceita | aceita |
| `(()` | **aceita ←** | rejeita |
| `)(` | rejeita | rejeita |

#### A linha que evidencia a limitação

- A expressão `\(*\)*` significa: qualquer quantidade de `(` seguida de qualquer quantidade de `)`.
- A entrada `(()` tem aberturas antes de fechamentos e é aceita: a ER confere a ordem, mas jamais compara as quantidades.
- Não é defeito desta expressão: nenhuma ER resolve, pois o modelo de máquina não dispõe de memória para contar.

O contador `p` do código é uma pilha em miniatura: exatamente o recurso que o autômato de pilha acrescenta ao autômato finito.

Símbolos: `\(` e `\)` = parênteses literais (escapados); `*` = zero ou mais; `^` e `$` = início e fim da cadeia.

### Autômato de pilha: o autômato finito com memória

#### Autômato finito

- Lê um símbolo e muda de estado: toda a memória é o estado atual, e os estados são em número finito.
- Reconhece as linguagens regulares: identificadores, números, palavras reservadas, operadores.
- Não consegue: contar aninhamento.

#### Autômato de pilha

- É o autômato finito acrescido de uma pilha ilimitada: a cada transição, empilha, desempilha ou consulta o topo.
- Reconhece as linguagens livres de contexto: expressões, blocos aninhados, a linguagem inteira.
- Analogia: uma pilha de pratos em que apenas o prato do topo está acessível.
- Não consegue: exigir declaração prévia.

#### Reconhecimento de `( ( a ) )` com o uso da pilha

| Passo | Lê | Ação | Pilha |
| --- | --- | --- | --- |
| 1 | `(` | empilha | `(` |
| 2 | `(` | empilha | `( (` |
| 3 | `a` | apenas lê | `( (` |
| 4 | `)` | desempilha | `(` |
| 5 | `)` | desempilha | vazia |

Pilha vazia e entrada consumida: cadeia aceita. Este é o mecanismo do analisador sintático ascendente, razão pela qual ele dispõe de uma pilha.

### Anatomia de uma GLC: G = (V, T, P, S)

| Peça | Nome | Descrição |
| --- | --- | --- |
| V | Não terminais | V, de variáveis: outro nome dos não terminais, os símbolos que se expandem (E, T, F) |
| T | Terminais | T, de terminais: os tokens fornecidos pelo analisador léxico (id, num, +, ;) |
| P | Produções | P, de produções: as regras de reescrita dos símbolos, como `E -> E + T` |
| S | Símbolo inicial | S, de start (início, em inglês): o ponto de partida de toda derivação (Programa) |

A gramática clássica de expressões:

```text
E -> E + T | T     E, de expressão
T -> T * F | F     T, de termo
F -> ( E ) | id    F, de fator
```

#### Leitura das produções

- Uma expressão é uma expressão mais um termo, ou um termo.
- Um termo é um termo vezes um fator, ou um fator.
- Um fator é uma expressão entre parênteses, ou um identificador.

#### As quatro peças nesta gramática

- V = { E, T, F }: expressão, termo e fator.
- T = { +, \*, (, ), id }.
- P = as seis produções acima.
- S = E, por onde a derivação inicia.

Esta gramática retorna em todo o estudo da análise sintática, descendente e ascendente: convém memorizá-la.

### Derivação passo a passo: de E até `id + id * id`

Gramática: `E -> E + T | T`  ·  `T -> T * F | F`  ·  `F -> ( E ) | id`

Objetivo: partir de E e chegar a `id + id * id`, reescrevendo sempre o não terminal mais à esquerda.

Legenda: E = expressão; T = termo; F = fator; id = identificador (token vindo do léxico).

| Passo | Cadeia atual | Regra aplicada | O que aconteceu |
| --- | --- | --- | --- |
| 1 | E | (início) | começa no símbolo inicial E |
| 2 | E + T | E -> E + T | o E foi trocado por E + T |
| 3 | T + T | E -> T | o E mais à esquerda virou T |
| 4 | F + T | T -> F | o T virou F |
| 5 | id + T | F -> id | o F virou id: primeiro id pronto |
| 6 | id + T \* F | T -> T \* F | o T restante virou T \* F |
| 7 | id + F \* F | T -> F | o T mais à esquerda virou F |
| 8 | id + id \* F | F -> id | o F virou id: segundo id pronto |
| 9 | id + id \* id | F -> id | o F virou id: só restam tokens, fim |

A mesma derivação, em árvore (o número indica o passo da tabela em que o nó foi escrito):

```text
               E(1)
             /  |   \
         E(2)  +(2)  T(2)
          |         / |   \
         T(3)    T(6) *(6) F(6)
          |       |         |
         F(4)    F(7)      id(9)
          |       |
        id(5)   id(8)
```

As folhas, lidas da esquerda para a direita: `id + id * id`.

A derivação é a prova de que a cadeia pertence à linguagem; a árvore é a representação gráfica dessa prova.

### BNF e EBNF: a notação padrão para gramáticas

**BNF (forma de Backus-Naur)**, a notação clássica:

```text
<decl>  ::= <tipo> <lista> ;
<tipo>  ::= int | float | char
<lista> ::= id | <lista> , id
```

- Os nomes dos não terminais são escolha do autor: decl abrevia declaração; tipo e lista descrevem o que produzem.
- A repetição de `, id` é expressa por recursão em `<lista>`.

**EBNF (forma de Backus-Naur estendida)**, com repetição e opcional:

```text
decl  = tipo lista ';' ;
tipo  = 'int' | 'float' | 'char' ;
lista = id { ',' id } ;
```

- A repetição é expressa por `{ ',' id }`, sem recursão: as duas notações descrevem a mesma linguagem.

#### O vocabulário das duas notações

| Símbolo | Significado |
| --- | --- |
| `::=` ou `->` ou `=` | define uma produção |
| `\|` | alternativa (ou) |
| `{ x }` | zero ou mais x (só EBNF) |
| `[ x ]` | x é opcional (só EBNF) |
| `'texto'` | terminal literal |
| `<nome>` ou `Nome` | não terminal |

Na documentação de uma gramática admite-se qualquer uma das duas notações, desde que o uso seja consistente e legível.

### A gramática de declarações da linguagem de exemplo

Uma versão possível (outras são admissíveis, desde que justificadas):

```text
Programa -> Programa Decl | Decl     várias declarações (recursão) ou uma só
Decl     -> Tipo Lista ';'           Decl, de declaração: tipo + lista + ;
Tipo     -> 'int' | 'float' | 'char' um dos três tipos
Lista    -> Lista ',' id | id        vários id com vírgula, ou um só
```

- **Programa é recursivo:** um programa é uma sequência de uma ou mais declarações.
- **Lista também:** contempla `int a, b, c` com qualquer quantidade de identificadores.
- **id vem do léxico:** id é um token, não um não terminal: quem o reconhece é a ER.
- **Teste a gramática derivando:** `int a, b;` e `float x;`. Se a derivação não for possível, a gramática está incompleta.
- **Recursão à esquerda:** `Lista -> Lista , id` é recursiva à esquerda; registre a observação, pois o tema retorna na análise sintática descendente.

Especificar a gramática por escrito antes de implementar reduz o retrabalho: a estrutura registrada orienta todas as etapas seguintes.

Símbolos: `->` = produz (reescreve-se como); `|` = alternativa (ou); aspas simples = terminal literal.

### Como o léxico e o analisador sintático interagem

```text
texto           ANALISADOR LÉXICO  <---- pede próximo token ----  ANALISADOR SINTÁTICO      árvore
int a, b;  -->  (gerado pelo Flex) ---- devolve um token ------>  (gerado pelo Bison)  -->  ou erro com linha
```

O analisador sintático solicita o próximo token, um de cada vez, conforme necessita.

- **O controle cabe ao analisador sintático:** ele invoca a função do léxico quando necessita do próximo token: o analisador léxico não processa toda a entrada de uma só vez.
- **O token é a unidade de troca:** o analisador léxico devolve o tipo (para a decisão do analisador sintático) e o lexema (para a tabela de símbolos).
- **Erros diferentes, fases diferentes:** caractere inválido é detectado no analisador léxico; estrutura incorreta, no analisador sintático. Cada fase reporta o próprio erro.

No estudo do gerador de analisadores sintáticos essa interação aparece no código: o Bison, gerador de analisadores sintáticos do projeto GNU (GNU's Not Unix), chama `yylex()`, a função gerada pelo Flex.

## 04 — Hierarquia de Chomsky

### Hierarquia de Chomsky: cada fase no seu lugar

Cada nível contém o anterior (Tipo 3 ⊂ Tipo 2 ⊂ Tipo 1 ⊂ Tipo 0).

| Tipo | Classe | Formalismo | No compilador |
| --- | --- | --- | --- |
| 3 | Regulares | ER e autômato finito | a análise léxica reconhece os tokens |
| 2 | Livres de contexto | GLC e autômato de pilha | a análise sintática valida a estrutura do programa |
| 1 | Sensíveis ao contexto | gramáticas sensíveis ao contexto | na prática, o requisito é resolvido com a tabela de símbolos na análise semântica |
| 0 | Irrestritas | máquina de Turing | poder computacional total, fora do escopo prático |

Em cada fase emprega-se a ferramenta mais simples que resolve o problema: é mais rápida e mais fácil de manter.

### Por que não usar a mais poderosa em tudo

- **GLC na análise léxica:** funciona, mas resulta desnecessariamente lento: reconhecer identificador não requer pilha nem árvore.
- **ER na análise sintática:** não funciona: aninhamento de parênteses e blocos está fora do alcance das linguagens regulares.
- **GLC na análise semântica:** declarar antes de usar não é expressável em GLC. Por isso a semântica usa tabela de símbolos, e não gramática.

A divisão de trabalho no compilador não é uma formalidade: decorre da adequação da ferramenta à natureza do problema.

### Em que nível se situa cada uma destas linguagens?

- Cada linha abaixo é uma linguagem distinta: um conjunto de cadeias que aparece dentro de uma linguagem de programação, classificado isoladamente.
- O exercício: encontrar o nível mais simples da hierarquia de Chomsky capaz de descrever cada conjunto.

| Linguagem | Exemplos | Classificação | Justificativa |
| --- | --- | --- | --- |
| Identificadores de C | contador, \_x2, a1 | Regular · Tipo 3 | descrita pela ER `[A-Za-z_][A-Za-z0-9_]*`: reconhecer não exige contar |
| Números com sinal e expoente | -3.14e-7 e variações | Regular · Tipo 3 | a ER é longa, mas existe: também não há nada para contar |
| Parênteses balanceados | (()), ((())), aninhados | Livre de contexto · Tipo 2 | exige contar n aberturas e n fechamentos: a recursão da GLC resolve |
| Expressões aritméticas | com parênteses e precedência | Livre de contexto · Tipo 2 | aninhamento novamente, além da estrutura de árvore da expressão |
| Toda variável declarada antes do uso | o programa referencia apenas o que existe | Além do Tipo 2 | depende de contexto distante: nem ER nem GLC expressam; resolve-se na análise semântica com tabela de símbolos |

A última linha é a mais importante: nem tudo o que uma linguagem exige cabe em uma gramática, e é isso que cria a fase semântica.

### Ambiguidade: quando a gramática deixa dúvida

Uma gramática mais simples e mais problemática:

```text
E -> E + E | E * E | id
```

Uma expressão pode virar soma, produto ou um identificador; soma e produto concorrem no mesmo nível: é daí que nasce a ambiguidade.

```text
multiplica primeiro: id + (id * id)      soma primeiro: (id + id) * id

        +                                        *
       / \                                      / \
     id   *                                    +   id
         / \                                  / \
       id   id                              id   id
```

Duas árvores para `id + id * id` significam dois resultados diferentes na execução. Um compilador não pode decidir de forma arbitrária.

A gramática com E, T e F resolve isso pela estrutura: como F se situa abaixo de T, que se situa abaixo de E, a multiplicação sempre fica mais profunda na árvore e, portanto, é avaliada primeiro.

Registre a observação: gramática ambígua não constitui uma aproximação aceitável: é inutilizável por um gerador. A detecção e a correção são tratadas na análise sintática descendente; a declaração de precedência, no uso do gerador de analisadores sintáticos.

## 05 — Do projeto ao analisador

### Como se projeta um tradutor, na prática

1. **Especifique a linguagem** — o que é um programa válido? Formule a especificação em linguagem natural antes de formalizá-la em símbolos.
2. **Defina os tokens** — uma ER por token, com a definição do que deve ser descartado (espaço, comentário).
3. **Escreva a gramática** — regras de estrutura, com precedência e aninhamento pensados.
4. **Gere os analisadores** — a ER origina o analisador léxico e a gramática, o analisador sintático: o gerador encarrega-se da implementação.
5. **Teste com programas reais** — válidos e inválidos: um analisador que aceita qualquer entrada não realiza análise alguma.

As etapas 1 a 3 constituem a especificação formal, objeto desta unidade; as etapas 4 e 5, o estudo dos geradores de analisadores.

### Três erros frequentes na especificação dos tokens

1. **Identificador que aceita dígito no início:** `[a-zA-Z0-9_]+` está errado: aceita `2contador`. O correto separa o primeiro caractere: `[a-zA-Z_][a-zA-Z0-9_]*`.
2. **Esquecer de escapar o ponto:** em `[0-9]+.[0-9]+` o ponto significa "qualquer caractere". Para o ponto literal, escreva `\.`.
3. **Palavra reservada absorvida pelo identificador:** `int` corresponde ao padrão de identificador. A ordem das regras resolve: reservadas antes do identificador.

O terceiro caso retorna no uso do Flex: a ordem das regras é o critério de desempate.

### Verificação de aprendizagem: três questões de fechamento

1. **Por que não é possível descrever parênteses balanceados com expressão regular?**
   Linguagens regulares não contam: falta memória para exigir n fechamentos.
2. **Em que nível de Chomsky vive a análise sintática, e com que ferramenta?**
   Tipo 2, livres de contexto, com GLC e autômato de pilha.
3. **A ER `[a-zA-Z0-9_]+` serve para identificador em C?**
   Não: aceita `2contador`. O primeiro caractere precisa de padrão próprio.

### Síntese: principais conclusões da unidade

1. Alfabeto, cadeia e linguagem: a pergunta do curso é se uma cadeia pertence à linguagem e qual é a sua estrutura.
2. Expressões regulares descrevem tokens. Três operadores bastam: concatenação, união e fecho.
3. As ER convertem-se em autômatos, e é isso que o Flex gera a partir da especificação fornecida.
4. Gramáticas livres de contexto descrevem aninhamento, que ER não alcança: por isso existe a análise sintática.
5. A hierarquia de Chomsky organiza a divisão de fases: em cada uma emprega-se a ferramenta mais simples capaz de resolver o problema.

### Preparação: atividades preparatórias

#### Preparação individual

- Finalize as expressões regulares de todos os tokens da linguagem de exemplo.
- Submeta manualmente os exemplos válidos e inválidos às expressões regulares escritas.
- Providencie material de anotação: a simulação manual reproduz a execução do analisador léxico passo a passo.

#### Desdobramentos: análise léxica manual

- Token, lexema e padrão na prática.
- Autômato e tabela de transição preenchidos passo a passo.
- Tabela de símbolos e erros léxicos.

Apresente o material escrito. O Flex realiza em milissegundos o que a simulação manual executa passo a passo.

## Referências

### Livros da disciplina

- AHO, A. V.; LAM, M. S.; SETHI, R.; ULLMAN, J. D. *Compiladores: princípios, técnicas e ferramentas*. 2. ed. São Paulo: Pearson, 2008. ISBN (número internacional normalizado do livro) 978-85-88639-24-9. Cap. 3: análise léxica. [E-book na Biblioteca Unisinos](https://biblioteca.asav.org.br/acervo/5086254)
- MENEZES, P. B. *Linguagens formais e autômatos*. 6. ed. Porto Alegre: Bookman, 2011. (Série Livros Didáticos do Instituto de Informática da UFRGS, Universidade Federal do Rio Grande do Sul, v. 3). ISBN 978-85-7780-765-9. [E-book na Biblioteca Unisinos](https://biblioteca.asav.org.br/acervo/5002214)
- PRICE, A. M. A.; TOSCANI, S. S. *Implementação de linguagens de programação: compiladores*. 3. ed. Porto Alegre: Bookman, 2008. (Série Livros Didáticos do Instituto de Informática da UFRGS, v. 9). [Disponível online](https://www.inf.ufrgs.br/site/publicacoes/livros-didaticos/livros09)
- LOUDEN, K. C. *Compiladores: princípios e práticas*. São Paulo: Cengage Learning, 2004. ISBN 978-85-221-0422-2. Cap. 2: varredura. [E-book na Biblioteca Unisinos](https://biblioteca.asav.org.br/acervo/5105260)

### Artigos fundadores e ferramentas

- KLEENE, S. C. Representation of events in nerve nets and finite automata. In: SHANNON, C. E.; McCARTHY, J. (org.). *Automata studies*. Princeton: Princeton University Press, 1956. p. 3-42. DOI (identificador digital de objeto): [10.1515/9781400882618-002](https://doi.org/10.1515/9781400882618-002)
- CHOMSKY, N. Three models for the description of language. *IRE Transactions on Information Theory* (Institute of Radio Engineers), v. 2, n. 3, p. 113-124, 1956. DOI: [10.1109/TIT.1956.1056813](https://doi.org/10.1109/TIT.1956.1056813)
- RABIN, M. O.; SCOTT, D. Finite automata and their decision problems. *IBM (International Business Machines) Journal of Research and Development*, v. 3, n. 2, p. 114-125, 1959. DOI: [10.1147/rd.32.0114](https://doi.org/10.1147/rd.32.0114)
- NAUR, P. (ed.). Report on the algorithmic language ALGOL 60. *Communications of the ACM* (Association for Computing Machinery), v. 3, n. 5, p. 299-311, 1960. DOI: [10.1145/367236.367262](https://doi.org/10.1145/367236.367262)
- THOMPSON, K. Programming techniques: regular expression search algorithm. *Communications of the ACM*, v. 11, n. 6, p. 419-422, 1968. DOI: [10.1145/363347.363387](https://doi.org/10.1145/363347.363387)
- Ferramentas: [manual do Flex](https://westes.github.io/flex/manual) · [PLY (Python Lex-Yacc)](https://ply.readthedocs.io) · [Lark](https://lark-parser.readthedocs.io) · [teste de expressões regulares (regex101)](https://regex101.com)
- Dúvidas: <alexr@unisinos.br> · materiais no Moodle.
