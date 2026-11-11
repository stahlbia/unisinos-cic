# Exercícios de Revisão para Prova do Grau A

> Universidade do Vale do Rio dos Sinos — Unisinos
>
> Disciplina de Compiladores
>
> Gabarito comentado: [simulacao-ga-gabarito.md](simulacao-ga-gabarito.md)

| Questão | Aula | Formato |
| --- | --- | --- |
| [01](#questão-01) | Aula 01 — Apresentação e introdução a compiladores | múltipla escolha |
| [02](#questão-02) | Aula 01 — Apresentação e introdução a compiladores | verdadeiro ou falso |
| [03](#questão-03) | Aula 02 — Fundamentos e linguagens formais | múltipla escolha |
| [04](#questão-04) | Aula 02 — Fundamentos e linguagens formais | múltipla escolha |
| [05](#questão-05) | Aula 02 — Fundamentos e linguagens formais | múltipla escolha |
| [06](#questão-06) | Aula 02 — Fundamentos e linguagens formais | associação de colunas |
| [07](#questão-07) | Aula 03 — Análise léxica manual | associação de colunas |
| [08](#questão-08) | Aula 03 — Análise léxica manual | múltipla escolha |
| [09](#questão-09) | Aula 03 — Análise léxica manual | classificação |
| [10](#questão-10) | Aula 03 — Análise léxica manual | múltipla escolha |
| [11](#questão-11) | Aula 04 — Flex e o analisador léxico | afirmações combinadas |
| [12](#questão-12) | Aula 05 — Análise sintática descendente | múltipla escolha |
| [13](#questão-13) | Aula 05 — Análise sintática descendente | verdadeiro ou falso |
| [14](#questão-14) | Aula 05 — Análise sintática descendente | múltipla escolha |
| [15](#questão-15) | Aula 05 — Análise sintática descendente | asserção e razão |
| [16](#questão-16) | Aula 05 — Análise sintática descendente | múltipla escolha |
| [17](#questão-17) | Aula 06 — First, Follow e tabela LL(1) | múltipla escolha |
| [18](#questão-18) | Aula 06 — First, Follow e tabela LL(1) | verdadeiro ou falso |
| [19](#questão-19) | Aula 06 — First, Follow e tabela LL(1) | múltipla escolha |
| [20](#questão-20) | Aula 06 — First, Follow e tabela LL(1) | múltipla escolha |

## Aula 01 — Apresentação e introdução a compiladores

### Questão 01

Uma equipe mantém um serviço de rede escrito em Java com o framework Spring Boot. A construção do projeto produz um único arquivo empacotado, que reúne o bytecode gerado pelo compilador javac (o tradutor de Java para bytecode). Esse mesmo arquivo é executado nas estações de desenvolvimento, que usam três sistemas operacionais diferentes, no servidor de integração contínua, que usa Linux, e nos contêineres de produção, hospedados em máquinas com processadores de arquiteturas distintas. Durante a revisão técnica, um integrante afirma que Java é uma linguagem interpretada, enquanto outro sustenta que é uma linguagem compilada.

Considerando o percurso descrito, assinale a alternativa que caracteriza corretamente a natureza do processo de tradução e execução em Java.

- **A)** Java é puramente interpretado, pois a máquina virtual lê os arquivos de código fonte do projeto linha a linha e executa cada comando imediatamente; nenhum arquivo intermediário é produzido, e o arquivo empacotado serve apenas para reunir esses arquivos de código fonte em um só lugar.
- **B)** Java é puramente compilado, pois a construção do projeto produz diretamente o código de máquina do processador das máquinas de produção; nenhum programa hospedeiro participa da execução, e a máquina virtual é necessária apenas durante o desenvolvimento, para depurar o serviço.
- **C)** Java combina os dois processos: a tradução do código fonte para bytecode é feita uma única vez, durante a construção do projeto, e a execução desse bytecode cabe à máquina virtual, que o interpreta e, nos trechos mais executados, o traduz para código nativo durante a própria execução.
- **D)** O bytecode reunido no arquivo empacotado é específico da arquitetura do processador, razão pela qual a equipe precisa construir um artefato para cada arquitetura usada em produção; o artefato gerado nas estações de desenvolvimento, por sua vez, não serve para os contêineres.
- **E)** A máquina virtual é um compilador de código fonte: ela recebe os arquivos com extensão `.java`, ignora o bytecode do arquivo empacotado e produz o executável final a cada requisição atendida pelo serviço, de modo que o compilador javac serve apenas para conferir a sintaxe do projeto.

### Questão 02

Uma equipe desenvolve o compilador de uma linguagem imperativa de propósito geral, de tipagem estática, isto é, com os tipos declarados no código e verificados durante a compilação. Nessa linguagem o sinal de mais está definido apenas entre operandos numéricos, e o caractere cerquilha não pertence ao alfabeto. Para orientar a revisão do projeto, a equipe elaborou um quadro com afirmações sobre as fases do compilador, sobre a tabela de símbolos e sobre a organização em parte inicial e parte final, resumida na figura abaixo.

> A figura do PDF original é uma imagem e não foi convertida.

Julgue as afirmações a seguir como verdadeiras (V) ou falsas (F):

1. ( ) Na linha `preco = 10 # 2;` o caractere `#` (cerquilha) não inicia nenhum padrão previsto, e a situação é acusada pelo analisador léxico.
2. ( ) Na linha `total = preco + nome;`, com `preco` declarado como inteiro e `nome` declarado como cadeia de caracteres, a soma entre os dois é acusada pelo analisador léxico.
3. ( ) Na linha `total = preco` a ausência do ponto e vírgula ao final do comando é acusada pelo analisador sintático.
4. ( ) O identificador `total`, inserido na tabela de símbolos pela análise léxica, é consultado nessa mesma entrada pelas fases seguintes do compilador, o que mostra que a estrutura é usada por mais de uma fase.
5. ( ) Ao portar o compilador para outro processador, apenas a parte final precisa ser refeita, pois a parte inicial depende da linguagem de origem e a parte final depende da máquina de destino.

## Aula 02 — Fundamentos e linguagens formais

### Questão 03

Ao formalizar a especificação de uma linguagem, uma equipe fixou o alfabeto como o conjunto {0, 1}, formado por dois símbolos, o zero e o um, e passou a discutir as propriedades do conjunto de todas as cadeias que podem ser formadas sobre esse alfabeto.

Assinale a alternativa correta a respeito de alfabeto, cadeia e linguagem.

- **A)** O conjunto de todas as cadeias sobre o alfabeto é finito, porque o alfabeto possui apenas os dois símbolos listados.
- **B)** O conjunto de todas as cadeias sobre o alfabeto é infinito e inclui a cadeia vazia, cujo comprimento é zero.
- **C)** Toda linguagem definida sobre esse alfabeto é necessariamente infinita, pois o conjunto de partida é infinito.
- **D)** A cadeia vazia não pertence ao conjunto de todas as cadeias sobre o alfabeto, por não conter símbolo algum.
- **E)** O comprimento de uma cadeia corresponde à quantidade de símbolos distintos que nela ocorrem.

### Questão 04

Arquivos de configuração guardam os parâmetros de um sistema no formato de pares de chave e valor, e costumam ter extensões como `.ini`, `.env`, `.cfg` ou `.properties`. Em uma pequena linguagem desse tipo, cada linha atribui um valor a uma chave e termina em ponto e vírgula, como no trecho abaixo.

```text
timeout  = 30;
servidor = local;
portas   = 8080;
```

A especificação estabelece que os identificadores seguem a convenção da linguagem C: começam por letra ou por sublinhado e prosseguem com letras, dígitos ou sublinhados, admitindo-se identificadores de um único caractere. São exemplos válidos `x`, `_temp`, `a1b`, `limite` e `Porta_2`; são exemplos inválidos `9abc` e `2x`.

Assinale a alternativa que apresenta a expressão regular que descreve exatamente esse padrão.

- **A)** `[A-Za-z0-9_]+`
- **B)** `[A-Za-z_]+[0-9]*`
- **C)** `[A-Za-z_][A-Za-z0-9_]+`
- **D)** `[A-Za-z][A-Za-z0-9]*`
- **E)** `[A-Za-z_][A-Za-z0-9_]*`

### Questão 05

Uma pequena linguagem de registro de medições de laboratório, na qual cada linha associa um valor a uma grandeza, passará a aceitar valores fracionários em uma nova versão. A especificação exige que o número real tenha obrigatoriamente parte inteira e parte fracionária, ambas com pelo menos um dígito. Devem ser aceitas as cadeias `3.5`, `0.75` e `12.100`. Devem ser recusadas a cadeia `3`, por não ter parte fracionária, a cadeia `3.`, por ter o ponto sem dígito depois, e a cadeia `.5`, por ter o ponto sem dígito antes.

Assinale a alternativa que apresenta a expressão regular que atende exatamente a essa especificação.

- **A)** `[0-9]*\.[0-9]*`
- **B)** `[0-9]+\.[0-9]*`
- **C)** `[0-9]+\.[0-9]+`
- **D)** `[0-9]+(\.[0-9]+)?`
- **E)** `[0-9]*\.[0-9]+`

### Questão 06

Ao justificar tecnicamente por que a análise léxica e a análise sintática empregam formalismos distintos, uma equipe recorreu à classificação das gramáticas em quatro tipos, cada um com a sua ferramenta de descrição e com exemplos típicos dentro de uma linguagem de programação.

Relacione cada tipo de gramática da primeira coluna à caracterização correspondente da segunda coluna e, em seguida, assinale a alternativa que apresenta a sequência correta, de cima para baixo.

#### Coluna I — Questão 06

1. Tipo 3, linguagens regulares
2. Tipo 2, linguagens livres de contexto
3. Tipo 1, linguagens sensíveis ao contexto
4. Tipo 0, linguagens irrestritas

#### Coluna II — Questão 06

| Nº | Caracterização |
| --- | --- |
| ( ) | Reconhecidas por autômato de pilha, são descritas por gramática livre de contexto e sustentam a análise sintática. Exemplos: os parênteses balanceados, como `(())` e `((()))`, e as expressões aritméticas com precedência. |
| ( ) | Reconhecidas pela máquina de Turing, reúnem todo o poder computacional e ficam fora do escopo prático do compilador. Exemplo: o conjunto dos pares formados por um programa e uma entrada em que a execução termina. |
| ( ) | Reconhecidas por autômato finito, são descritas por expressão regular e sustentam a análise léxica. Exemplos: os identificadores de C, como `contador` e `_x2`, e os números com sinal e expoente, como `-3.14e-7`. |
| ( ) | Dependem de contexto distante, que nem a expressão regular nem a gramática livre de contexto expressam, e na prática são tratadas com o apoio da tabela de símbolos. Exemplo: a exigência de que toda variável seja declarada antes de ser usada. |

Assinale a alternativa que apresenta a sequência correta, de cima para baixo:

- **A)** 1 – 2 – 3 – 4
- **B)** 2 – 3 – 1 – 4
- **C)** 2 – 4 – 1 – 3
- **D)** 1 – 4 – 2 – 3
- **E)** 3 – 4 – 1 – 2

## Aula 03 — Análise léxica manual

### Questão 07

Ao documentar o analisador léxico de uma linguagem de programação com sintaxe semelhante à da linguagem C, uma equipe precisou padronizar a terminologia empregada no relatório técnico, porque termos distintos vinham sendo usados como se fossem sinônimos. O trecho abaixo serve de referência.

```c
int total = 0;            /* acumulador */
while (total < limite)
    total = total + 1;
```

Relacione cada conceito da primeira coluna à descrição correspondente da segunda coluna e, em seguida, assinale a alternativa que apresenta a sequência correta, de cima para baixo.

#### Coluna I — Questão 07

1. Token
2. Lexema
3. Padrão
4. Atributo do token
5. Descarte

#### Coluna II — Questão 07

| Nº | Descrição |
| --- | --- |
| ( ) | A regra que descreve a forma de todos os lexemas de uma mesma categoria, escrita em geral como expressão regular. |
| ( ) | A informação adicional que acompanha a categoria, como o índice da entrada correspondente na tabela de símbolos. |
| ( ) | A sequência concreta de caracteres encontrada no texto fonte, por exemplo `total`. |
| ( ) | O tratamento dado aos espaços em branco e ao comentário `/* acumulador */`, que são reconhecidos mas não produzem saída para a fase seguinte. |
| ( ) | A categoria entregue pelo analisador léxico ao analisador sintático, por exemplo `id`. |

Assinale a alternativa que apresenta a sequência correta, de cima para baixo:

- **A)** 1 – 2 – 3 – 4 – 5
- **B)** 3 – 2 – 4 – 1 – 5
- **C)** 2 – 4 – 3 – 5 – 1
- **D)** 3 – 4 – 2 – 5 – 1
- **E)** 3 – 4 – 5 – 2 – 1

### Questão 08

Uma pequena linguagem de comandos de um robô de linha de montagem admite uma sequência de atribuições, cada uma na forma de um identificador, seguido do sinal de igual, seguido de um valor, que pode ser um número inteiro ou outro identificador, e encerrada por ponto e vírgula. Espaços em branco são descartados. Um operador submeteu o arquivo abaixo, escrito sem nenhum espaço, para verificar se o analisador léxico lida com essa formatação.

```text
limite=20;taxa=limite;
```

Assinale a alternativa que apresenta a sequência de tokens produzida pelo analisador léxico e a quantidade total de tokens.

- **A)** id, igual, num, ponto e vírgula, id, igual, num, ponto e vírgula, totalizando oito tokens.
- **B)** id, igual, num, ponto e vírgula, id, igual, id, totalizando sete tokens.
- **C)** id, num, id, id, totalizando quatro tokens, pois o sinal de igual e o ponto e vírgula são descartados junto com os espaços.
- **D)** id, igual, num, ponto e vírgula, id, igual, id, ponto e vírgula, totalizando vinte e dois tokens, um para cada caractere do arquivo.
- **E)** id, igual, num, ponto e vírgula, id, igual, id, ponto e vírgula, totalizando oito tokens.

### Questão 09

A equipe responsável por uma pequena linguagem de script para automação de tarefas reuniu sete situações relatadas por usuários. Nessa linguagem cada linha atribui um valor a um parâmetro e termina em ponto e vírgula, cada parâmetro é declarado em um cabeçalho do arquivo com o tipo inteiro ou cadeia de caracteres, e são admitidos comentários delimitados por `/*` e `*/`.

Classifique cada situação segundo a natureza do erro, atribuindo-lhe uma das categorias. Trata-se de uma classificação, e não de uma correspondência um a um: a mesma categoria pode ser atribuída a mais de uma situação, e pode haver categoria não utilizada.

#### Categorias — Questão 09

1. Erro léxico
2. Erro sintático
3. Erro semântico
4. Erro de especificação da gramática

#### Situações — Questão 09

| Nº | Situação |
| --- | --- |
| ( ) | A linha `destino = origem;` usa o parâmetro `origem`, que não aparece no cabeçalho do arquivo. |
| ( ) | A linha `= 8080;` foi escrita sem o parâmetro do lado esquerdo. |
| ( ) | Um comentário é aberto com `/*` e o arquivo termina sem que o `*/` apareça. |
| ( ) | Após uma alteração proposta na gramática, uma mesma sentença passou a admitir duas árvores de derivação distintas. |
| ( ) | A linha `versao = 1.2.3;` traz um valor com dois pontos, e o caractere ponto não pertence a nenhum padrão previsto. |
| ( ) | O parâmetro `porta`, declarado para receber valor inteiro, recebe o valor de um parâmetro declarado como cadeia de caracteres. |
| ( ) | A linha `tentativas = 3` foi escrita sem o ponto e vírgula final. |

Assinale a alternativa que apresenta a sequência correta, de cima para baixo:

- **A)** 1 – 2 – 3 – 4 – 1 – 2 – 3
- **B)** 3 – 1 – 2 – 4 – 1 – 3 – 2
- **C)** 2 – 3 – 1 – 4 – 1 – 2 – 3
- **D)** 3 – 2 – 1 – 4 – 1 – 3 – 2
- **E)** 3 – 2 – 1 – 4 – 2 – 3 – 1

### Questão 10

Uma equipe converteu o autômato finito determinístico de um analisador léxico em uma tabela de transição, para implementá-lo como laço de repetição sobre uma matriz. O estado 0 é o estado inicial, o estado 1 é final e indica identificador, o estado 2 é final e indica número, e o estado 3 é um estado de erro do qual não se sai. A tabela e o diagrama abaixo representam o mesmo autômato; no diagrama, o círculo duplo marca estado final.

Para o teste, decidiu-se submeter cada cadeia por inteiro ao autômato, sem reiniciar o reconhecimento em nenhum ponto. Foram usadas as cadeias `a1b2`, `1a` e `999`.

| Estado | letra ou sublinhado | dígito | outro |
| --- | --- | --- | --- |
| 0 (inicial) | 1 | 2 | 3 |
| 1 (final, identificador) | 1 | 1 | 3 |
| 2 (final, número) | 3 | 2 | 3 |
| 3 (erro) | 3 | 3 | 3 |

> O diagrama do autômato no PDF original é uma imagem e não foi convertido; a tabela acima traz a mesma informação.

Assinale a alternativa que apresenta corretamente a sequência de estados percorrida por cada cadeia e a conclusão do reconhecedor, na forma *cadeia: sequência de estados — conclusão*.

- **A)** `a1b2`: 0, 1, 1, 1, 1 — identificador. `1a`: 0, 2, 3 — erro léxico. `999`: 0, 2, 2, 2 — número.
- **B)** `a1b2`: 0, 1, 1, 1, 1 — identificador. `1a`: 0, 2, 2 — número. `999`: 0, 2, 2, 2 — número.
- **C)** `a1b2`: 0, 1, 2, 1, 2 — recusada por alternar entre dois estados finais. `1a`: 0, 2, 3 — erro léxico. `999`: 0, 2, 2, 2 — número.
- **D)** `a1b2`: 0, 1, 1, 1, 1 — identificador. `1a`: 0, 2, 3 — erro léxico. `999`: 0, 2, 3, 3 — erro léxico ao receber o segundo dígito.
- **E)** `a1b2`: 0, 1, 3, 3, 3 — erro léxico ao encontrar o dígito. `1a`: 0, 2, 3 — dois tokens, um número e um identificador. `999`: 0, 2, 2, 2 — número.

## Aula 04 — Flex e o analisador léxico

### Questão 11

Ao escrever a especificação do analisador léxico em um gerador de analisadores léxicos do tipo Flex, uma equipe declarou, nesta ordem, as duas regras abaixo. Os nomes `ELSE` e `ID` são as constantes devolvidas pelo reconhecedor, a primeira para a palavra reservada e a segunda para o identificador.

```lex
"else"            { return ELSE; }
[a-z][a-z0-9]*    { return ID; }
```

Durante os testes, foram submetidas ao reconhecedor as entradas `elseif` e `else`, e os resultados geraram divergência na equipe.

Considere as afirmações a seguir.

1. **I.** Para a entrada `elseif`, o reconhecedor devolve a categoria de identificador, porque a regra do maior casamento prefere sempre o casamento mais longo, e o segundo padrão casa com seis caracteres, ao passo que o primeiro casa com apenas quatro.
2. **II.** Para a entrada `else`, os dois padrões casam com o mesmo comprimento, e o reconhecedor devolve a categoria de palavra reservada porque, em caso de empate, prevalece a regra que aparece primeiro no arquivo de especificação.
3. **III.** Se a ordem das duas regras fosse invertida no arquivo, a entrada `else` passaria a ser reconhecida como identificador.
4. **IV.** A ordem em que as regras aparecem no arquivo é irrelevante, pois o gerador sempre dá preferência às palavras reservadas sobre os identificadores.

- **A)** I e IV.
- **B)** I, II e III.
- **C)** II e IV.
- **D)** I, III e IV.
- **E)** II, III e IV.

## Aula 05 — Análise sintática descendente

### Questão 12

Para estudar o comportamento do analisador descendente, uma equipe adotou a gramática de trabalho abaixo, na qual `E` representa a expressão, `El` representa o resto da expressão, `T` representa o termo e `vazio` representa a cadeia vazia.

```text
E  -> T El
El -> + T El
El -> vazio
T  -> ( E )
T  -> id
```

A sentença analisada é `id + id`.

Assinale a alternativa que apresenta a derivação mais à esquerda dessa sentença.

Alternativa **A**:

```text
E => T El => T + T El => T + T => T + id => id + id
```

Alternativa **B**:

```text
E => T El => id El => id + T El => id + id El => id + id
```

Alternativa **C**:

```text
E => T El => id El => id + T => id + id
```

Alternativa **D**:

```text
E => E + E => id + E => id + id
```

Alternativa **E**:

```text
E => T El => id El => id + T El => id + T => id + id
```

### Questão 13

Ao especificar as expressões aritméticas de uma linguagem, um integrante da equipe de desenvolvimento propôs a gramática abaixo, em que `E` representa a expressão.

```text
E -> E + E
E -> E * E
E -> id
```

Ao revisar a proposta, a equipe observou que a sentença `id + id * id` admite as duas árvores de derivação distintas da figura abaixo. Na árvore (a), a soma ocupa a raiz, e a multiplicação, situada em um nível mais interno, é avaliada primeiro; na árvore (b), a multiplicação ocupa a raiz, e a soma é que é avaliada primeiro. Como é a árvore que fixa essa ordem, a mesma sentença admite duas leituras, com resultados diferentes.

```text
(a)        E                    (b)        E
         / | \                           / | \
        E  +  E                         E  *  E
        |    /|\                       /|\    |
        id  E * E                     E + E   id
            |   |                     |   |
            id  id                    id  id
```

> Árvores redesenhadas a partir da descrição do enunciado; no PDF original a figura é uma imagem.

Julgue as afirmações a seguir como verdadeiras (V) ou falsas (F):

1. ( ) Uma gramática é ambígua quando existe ao menos uma sentença com mais de uma árvore de derivação, ainda que todas as demais sentenças tenham árvore única.
2. ( ) A ambiguidade é detectada pelo analisador léxico, que devolve sequências de tokens diferentes conforme a árvore pretendida.
3. ( ) A ambiguidade pode ser eliminada pela reescrita da gramática em níveis, com um não terminal para expressão e outro para termo, o que fixa a precedência e a associatividade dos operadores.
4. ( ) Um analisador descendente preditivo não opera sobre uma gramática ambígua sem que ela seja previamente reescrita.

### Questão 14

A especificação da lista de parâmetros de uma função foi escrita, em um primeiro momento, da forma abaixo, em que `Lista` representa a lista de parâmetros.

```text
Lista -> Lista , id
Lista -> id
```

Nessa forma, a lista `id , id , id` tem a árvore de derivação mostrada abaixo.

```text
              Lista
            /   |   \
        Lista   ,    id
       /  |  \
   Lista  ,   id
     |
     id
```

> Árvore redesenhada a partir da gramática; no PDF original a figura é uma imagem.

Ao implementar o analisador por descida recursiva, uma equipe constatou que essa forma da gramática não podia ser usada diretamente e precisava ser ajustada antes.

Assinale a alternativa que apresenta a gramática equivalente, livre de recursão à esquerda e adequada à análise preditiva.

Alternativa **A**:

```text
Lista -> id Resto
Resto -> id , Resto
Resto -> vazio
```

Alternativa **B**:

```text
Lista -> Resto id
Resto -> Lista ,
Resto -> vazio
```

Alternativa **C**:

```text
Lista -> id
Lista -> id , Lista
```

Alternativa **D**:

```text
Lista -> Lista Resto
Resto -> , id
Resto -> vazio
```

Alternativa **E**:

```text
Lista -> id Resto
Resto -> , id Resto
Resto -> vazio
```

### Questão 15

Durante a revisão de um analisador implementado por descida recursiva, uma equipe registrou no relatório técnico duas asserções.

> **I.** Uma gramática que apresenta recursão à esquerda não pode ser utilizada diretamente por um analisador por descida recursiva.
>
> **PORQUE**
>
> **II.** O procedimento correspondente ao não terminal recursivo chamaria a si mesmo como primeira ação, sem consumir nenhum token da entrada, o que produz uma cadeia infinita de chamadas.

A respeito dessas asserções, assinale a alternativa correta.

- **A)** As duas asserções são verdadeiras, e a segunda justifica a primeira.
- **B)** As duas asserções são verdadeiras, mas a segunda não justifica a primeira.
- **C)** A primeira asserção é verdadeira, e a segunda é falsa.
- **D)** A primeira asserção é falsa, e a segunda é verdadeira.
- **E)** As duas asserções são falsas.

### Questão 16

Uma loja virtual permite que a própria equipe comercial escreva as regras de preço em uma pequena linguagem criada para isso, sem alterar o código do sistema. A gramática dessa linguagem é a que segue, em que `Regra` representa a regra inteira, `Resto` representa as demais linhas, `Linha` representa uma atribuição, `Valor` representa o valor atribuído, `id` representa um nome de parâmetro, `num` representa um número e `vazio` representa a cadeia vazia. Antes de construir o analisador, a equipe precisa chegar a um acordo sobre o que a gramática permite escrever.

```text
Regra -> Linha Resto
Resto -> Linha Resto
Resto -> vazio
Linha -> id = Valor ;
Valor -> num
Valor -> id
```

Assinale a alternativa que interpreta corretamente a linguagem descrita por essa gramática.

- **A)** A regra pode não ter nenhuma linha, já que `Resto` admite a produção vazia; havendo linhas, cada uma atribui a um parâmetro um número ou o nome de um parâmetro; e toda linha termina em ponto e vírgula.
- **B)** A regra é formada por uma ou mais linhas; cada linha atribui a um parâmetro um valor, que pode ser tanto um número quanto o nome de um parâmetro; e toda linha termina em ponto e vírgula.
- **C)** A regra é formada por uma ou mais linhas e toda linha termina em ponto e vírgula; o valor atribuído, porém, é sempre um número, pois `id` só pode aparecer à esquerda do sinal de igual.
- **D)** A regra é formada por no máximo duas linhas, uma vinda de `Regra` e outra de `Resto`; cada uma atribui a um parâmetro um número ou o nome de um parâmetro; e toda linha termina em ponto e vírgula.
- **E)** A regra é formada por uma ou mais linhas e o valor atribuído é um número ou o nome de um parâmetro; o ponto e vírgula, porém, encerra apenas a última linha, e não cada uma delas.

## Aula 06 — First, Follow e tabela LL(1)

### Questão 17

Uma equipe que mantém o analisador sintático de uma linguagem própria preparou um texto curto de integração para os desenvolvedores recém-chegados, com uma frase sobre o papel do conjunto First, do conjunto Follow e da tabela LL(1) na análise preditiva.

Assinale a alternativa em que os três estão descritos corretamente.

- **A)** First reúne os tokens que podem aparecer logo depois de um não terminal; Follow reúne os tokens com que um símbolo pode começar; e a tabela LL(1) indica, a partir do símbolo no topo da pilha e do token da entrada, qual produção aplicar.
- **B)** First reúne os tokens com que um símbolo pode começar; Follow reúne os tokens que podem aparecer logo depois de um não terminal; e a tabela LL(1) indica em que ordem o analisador léxico deve entregar os tokens ao analisador sintático.
- **C)** First reúne todos os tokens que um símbolo pode gerar, em qualquer posição; Follow reúne os tokens que podem aparecer logo depois de um não terminal; e a tabela LL(1) indica, a partir do símbolo no topo da pilha e do token da entrada, qual produção aplicar.
- **D)** First reúne os tokens com que um símbolo pode começar; Follow reúne os tokens que podem aparecer logo depois de um não terminal; e a tabela LL(1) indica, a partir do símbolo no topo da pilha e do token da entrada, qual produção aplicar.
- **E)** First reúne os tokens com que um símbolo pode começar; Follow reúne os tokens que podem aparecer em qualquer ponto depois de um não terminal, e não apenas imediatamente depois dele; e a tabela LL(1) indica, a partir do símbolo no topo da pilha e do token da entrada, qual produção aplicar.

### Questão 18

Antes de construir a tabela LL(1), uma equipe elaborou um quadro com as propriedades dos conjuntos First e Follow, a fim de orientar a revisão do código.

Julgue as afirmações a seguir como verdadeiras (V) ou falsas (F):

1. ( ) O símbolo que representa a cadeia vazia pode pertencer a um conjunto First, mas nunca a um conjunto Follow.
2. ( ) O marcador de fim da entrada pertence, por definição, ao conjunto Follow do símbolo inicial da gramática.
3. ( ) Um não terminal que aparece sempre no fim das produções em que ocorre tem conjunto Follow vazio.
4. ( ) Os conjuntos First e Follow precisam ser recalculados até que nenhum deles mude, porque a informação obtida em uma produção se propaga para as demais.

### Questão 19

Uma pequena linguagem de definição de cenários de teste é formada por uma sequência de chamadas, cada uma com um argumento entre parênteses. A gramática dessa linguagem é a que segue, em que `Prog` representa o cenário inteiro, `Resto` representa as demais chamadas, `Cmd` representa uma chamada, `Arg` representa o argumento, `id` representa um nome, `num` representa um número e `vazio` representa a cadeia vazia.

```text
Prog  -> Cmd Resto
Resto -> Cmd Resto
Resto -> vazio
Cmd   -> id ( Arg )
Arg   -> num
Arg   -> id
```

Um programa calculou os conjuntos First e Follow e construiu a tabela LL(1) reproduzida abaixo. O traço indica célula vazia e o cifrão, escrito `$`, é o marcador de fim da entrada.

| M | id | ( | ) | num | $ |
| --- | --- | --- | --- | --- | --- |
| Prog | Cmd Resto | - | - | - | - |
| Resto | Cmd Resto | - | - | - | vazio |
| Cmd | id ( Arg ) | - | - | - | - |
| Arg | id | - | - | num | - |

Assinale a alternativa correta a respeito de duas consultas a essa tabela: a de `Resto` com o cifrão e a de `Arg` com o parêntese que fecha.

- **A)** A consulta de `Resto` com o cifrão aplica `Resto -> vazio`; a de `Arg` com o parêntese que fecha encontra célula vazia, o que caracteriza erro sintático.
- **B)** A consulta de `Resto` com o cifrão aplica `Resto -> Cmd Resto`; a de `Arg` com o parêntese que fecha encontra célula vazia, o que caracteriza erro sintático.
- **C)** A consulta de `Resto` com o cifrão aplica `Resto -> vazio`; a de `Arg` com o parêntese que fecha permite ao analisador escolher qualquer uma das produções de `Arg`.
- **D)** A consulta de `Resto` com o cifrão encontra célula vazia, o que caracteriza erro sintático; a de `Arg` com o parêntese que fecha aplica `Arg -> id`.
- **E)** A consulta de `Resto` com o cifrão aplica `Resto -> vazio`; a de `Arg` com o parêntese que fecha faz o analisador retroceder e experimentar outra produção.

### Questão 20

Ao documentar o analisador sintático de uma linguagem interna, uma equipe precisou registrar o significado do nome do método adotado, LL(1). As três partes do nome descrevem decisões distintas do reconhecedor.

Assinale a alternativa que explica corretamente as três partes do nome LL(1).

- **A)** O primeiro L indica que a derivação produzida é a mais à esquerda; o segundo L indica que a entrada é lida da esquerda para a direita; e o número 1 indica que a decisão é tomada com um único token à frente.
- **B)** O primeiro L indica a leitura da entrada da esquerda para a direita; o segundo L indica que a derivação produzida é a mais à esquerda; e o número 1 indica que a análise percorre a entrada uma única vez, sem nunca voltar atrás.
- **C)** O primeiro L indica a leitura da entrada da esquerda para a direita; o segundo L indica que a derivação produzida é a mais à esquerda; e o número 1 indica que a decisão é tomada com um único token da entrada à frente.
- **D)** O primeiro L indica a leitura da entrada da esquerda para a direita; o segundo L indica que a análise é ascendente, das folhas para a raiz; e o número 1 indica que a decisão é tomada com um único token à frente.
- **E)** O primeiro L indica a leitura da entrada da esquerda para a direita; o segundo L indica que a derivação produzida é a mais à esquerda; e o número 1 indica que cada não terminal pode ter no máximo uma produção.
