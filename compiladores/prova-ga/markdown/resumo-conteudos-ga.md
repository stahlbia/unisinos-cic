# Resumo dos Conteúdos do Simulado do Grau A

## Aula 01 — Introdução a compiladores

### O que é um tradutor

Tradutor é um programa que recebe um programa escrito na **linguagem fonte** e produz um programa **equivalente** na **linguagem alvo**, junto com mensagens de erro. A palavra-chave é *equivalente*: traduzir sem preservar o significado é corromper o programa.

| Categoria | Entrada | Saída | Exemplos | Característica |
| --- | --- | --- | --- | --- |
| Compilador | alto nível | código de máquina | gcc, clang, javac | traduz tudo antes de executar |
| Interpretador | alto nível | execução direta | Python, Ruby | analisa e executa comando a comando |
| Transpilador | alto nível | outro alto nível | TypeScript, Babel | saída ainda legível por humanos |
| Montador | assembly | código objeto | as, nasm | quase um para um com a máquina |

As quatro famílias fazem as mesmas análises; muda apenas o que sai no fim.

### Java: compilado e interpretado ao mesmo tempo (Questão 01)

```text
Programa.java -> javac -> bytecode .class -> JVM -> JIT
(fonte)         (compila)  (portável)       (interpreta) (compila em tempo real)
```

1. **Compila uma vez:** o `javac` traduz `.java` para bytecode durante o build. As análises léxica, sintática e semântica acontecem aqui.
2. **Interpreta em qualquer lugar:** a JVM executa o *mesmo* bytecode em Windows, Linux ou Mac, em qualquer arquitetura de processador. O bytecode **não** é específico da arquitetura; quem é específica é a JVM instalada em cada máquina.
3. **Compila de novo, durante a execução:** o JIT (*just-in-time*) observa os trechos executados com frequência e os traduz para código nativo.

Conclusão: compilar e interpretar não são opostos; sistemas reais combinam as duas estratégias. Afirmações como "Java é puramente interpretado" (a JVM não lê o `.java`) ou "puramente compilado" (o build não gera código de máquina do processador) estão erradas.

### As fases do compilador

```text
fonte -> léxica -> sintática -> semântica -> geração -> (otimização) -> alvo
```

| Fase | O que faz | Erros típicos que detecta |
| --- | --- | --- |
| Léxica | agrupa caracteres em tokens, descarta espaços e comentários | caractere fora do alfabeto, string ou comentário não fechado, número mal formado |
| Sintática | monta a árvore conforme a gramática | `;` faltando, parêntese não fechado, token no lugar errado |
| Semântica | confere sentido: tipos e escopos | variável não declarada, declaração duplicada, tipos incompatíveis, número errado de argumentos |
| Geração e otimização | produz código intermediário, otimiza, gera código alvo | — |

Exemplo do que cada fase enxerga em `soma = a + b * 2;`:

```text
léxica:     ID(soma) ATRIB ID(a) MAIS ID(b) MULT NUM(2) PV
sintática:  atribuicao( soma , soma( a , produto( b , 2 ) ) )
semântica:  soma, a, b declaradas? tipos compatíveis? int × int = int
geração:    t1 = b * 2 ; t2 = a + t1 ; soma = t2
```

Aplicação na Questão 02:

- `preco = 10 # 2;` com `#` fora do alfabeto: **erro léxico**.
- `preco + nome` com `int` e `string`, numa linguagem em que `+` só vale entre números: **erro semântico** (tipo), não léxico. Todos os tokens são válidos.
- `total = preco` sem `;`: **erro sintático**.

### Tabela de símbolos

Estrutura compartilhada por todas as fases, a "memória do compilador":

- a **léxica** insere cada identificador novo;
- a **sintática** consulta enquanto monta a árvore;
- a **semântica** acrescenta tipo, escopo e categoria;
- a **geração** usa para saber onde a variável vive na memória.

Operações típicas: `inserir(nome)`, `buscar(nome)`, `atualizar(nome, info)`. Implementação usual: tabela hash.

### Front-end e back-end

Em português, aparecem também como **parte inicial** (front-end, ou análise) e **parte final** (back-end, ou síntese).

| Front-end | Back-end |
| --- | --- |
| Depende da **linguagem fonte** | Depende da **máquina alvo** |
| Análise léxica, sintática e semântica | Otimização e geração de código |
| Produz a representação intermediária | Consome a representação intermediária |
| Trocar de linguagem = trocar o front-end | Trocar de processador = trocar o back-end |

Com M linguagens e N máquinas: sem a divisão, M × N compiladores; com ela, M + N peças. É a arquitetura do LLVM. Portar o compilador para outro processador exige refazer apenas o back-end.

## Aula 02 — Fundamentos e linguagens formais

### Alfabeto, cadeia e linguagem (Questão 03)

| Conceito | Definição | Exemplo |
| --- | --- | --- |
| Alfabeto (Σ) | conjunto **finito** de símbolos | `Σ = {0, 1}` |
| Cadeia | sequência **finita** de símbolos do alfabeto | `0110`, `ε` |
| Cadeia vazia (ε) | cadeia com zero símbolos; comprimento 0 | `ε` |
| Linguagem | **conjunto** de cadeias sobre um alfabeto | `{ cadeias com número par de 0 }` |

Propriedades importantes:

- **Σ\*** (todas as cadeias sobre Σ) é **infinito**, mesmo com alfabeto de dois símbolos, porque não há limite de comprimento.
- **ε sempre pertence a Σ\***.
- Uma linguagem é um **subconjunto** de Σ\* e pode ser finita (ex.: `{0, 1, 01}`) ou infinita.
- **Comprimento** de uma cadeia = número total de símbolos, contando repetições. `|0110| = 4`, não 2.

### Operações sobre linguagens

| Operação | Notação | Significado | Na expressão regular |
| --- | --- | --- | --- |
| União | L1 ∪ L2 | cadeia está em uma ou na outra | `a\|b` |
| Concatenação | L1 · L2 | cadeia de L1 seguida de cadeia de L2 | `ab` |
| Fecho de Kleene | L\* | zero ou mais repetições | `a*` |

ε é o elemento neutro da concatenação e sempre pertence a L\*.

### Expressões regulares (Questões 04 e 05)

| Forma | Significado |
| --- | --- |
| `ab` | a seguido de b |
| `a\|b` | a ou b |
| `a*` | **zero** ou mais a |
| `a+` | **um** ou mais a |
| `a?` | zero ou um a (opcional) |
| `[a-z]` | qualquer caractere do intervalo |
| `[^0-9]` | qualquer caractere que não seja dígito |
| `.` | qualquer caractere |
| `\.` | o ponto literal (escapado) |

Padrões de token que caem na prova:

| Token | Expressão regular | Por quê |
| --- | --- | --- |
| Identificador estilo C | `[A-Za-z_][A-Za-z0-9_]*` | 1º caractere: letra ou `_`; depois **zero ou mais** letras, dígitos ou `_` |
| Número inteiro | `[0-9]+` | um ou mais dígitos |
| Número real | `[0-9]+\.[0-9]+` | parte inteira e fracionária obrigatórias; ponto escapado |
| Espaço em branco | `[ \t\n]+` | reconhecido para ser descartado |

Erros frequentes ao escrever esses padrões:

- `[A-Za-z0-9_]+` aceita dígito no início (`9abc`, `2x`). O primeiro caractere precisa de classe própria.
- `[A-Za-z_][A-Za-z0-9_]+` exige pelo menos **dois** caracteres e rejeita `x`. Para aceitar identificador de um caractere, o segundo trecho usa `*`.
- `[A-Za-z][A-Za-z0-9]*` esquece o sublinhado e rejeita `_temp`.
- `[A-Za-z_]+[0-9]*` só aceita dígitos no fim, rejeitando `a1b`.
- Para o real, troque `*` por `+` onde o dígito é obrigatório: `[0-9]*\.[0-9]+` aceita `.5`; `[0-9]+\.[0-9]*` aceita `3.`; `[0-9]+(\.[0-9]+)?` aceita `3` (parte fracionária opcional).
- `[0-9]+.[0-9]+` sem escape: o ponto vira "qualquer caractere" e aceita `3x5`.

Dica para questões de ER: teste cada alternativa contra **todos** os exemplos válidos e inválidos do enunciado. Basta um exemplo falhar para descartar.

### Autômatos finitos

- **AFD (determinístico):** de cada estado, cada símbolo leva a exatamente um estado. É o que executa dentro do analisador léxico.
- **AFN (não determinístico):** um símbolo pode levar a vários estados e há transições vazias. Mais fácil de construir a partir da ER.
- Todo AFN pode ser convertido em AFD equivalente. O Flex percorre: `ER -> AFN -> AFD -> AFD mínimo -> código C`.
- Expressão regular, autômato finito e gramática regular são três notações **equivalentes** para as linguagens regulares.

### Gramáticas livres de contexto

Uma GLC é a quádrupla G = (V, T, P, S):

| Peça | Nome | Exemplo |
| --- | --- | --- |
| V | não terminais (variáveis) | E, T, F |
| T | terminais (tokens do léxico) | id, +, \*, (, ) |
| P | produções | `E -> E + T` |
| S | símbolo inicial | E |

Gramática clássica de expressões (memorizar):

```text
E -> E + T | T
T -> T * F | F
F -> ( E ) | id
```

Por que ER não basta: parênteses balanceados exigem contar n aberturas e n fechamentos sem limite. Autômato finito tem memória finita; a recursão da GLC (`E -> ( E ) | ε`) desempenha o papel de memória. Critério prático: **se for preciso contar ou aninhar, é tarefa da análise sintática**.

### Hierarquia de Chomsky (Questão 06)

Cada nível contém o anterior: Tipo 3 ⊂ Tipo 2 ⊂ Tipo 1 ⊂ Tipo 0.

| Tipo | Classe | Reconhecedor | Descrição | No compilador | Exemplos |
| --- | --- | --- | --- | --- | --- |
| 3 | Regulares | autômato finito | expressão regular | análise léxica | identificadores de C (`contador`, `_x2`), números como `-3.14e-7` |
| 2 | Livres de contexto | autômato de pilha | gramática livre de contexto | análise sintática | parênteses balanceados `(())`, expressões com precedência |
| 1 | Sensíveis ao contexto | autômato linearmente limitado | gramática sensível ao contexto | na prática, tabela de símbolos na análise semântica | "toda variável declarada antes do uso" |
| 0 | Irrestritas | máquina de Turing | gramática irrestrita | fora do escopo prático | pares (programa, entrada) em que a execução termina |

Regra de ouro: em cada fase usa-se a ferramenta **mais simples** que resolve o problema. GLC no léxico funciona mas é lenta; ER no sintático não funciona (não conta); declaração antes do uso não cabe em GLC, por isso existe a fase semântica.

## Aula 03 — Análise léxica manual

### O que o analisador léxico faz

- Agrupa caracteres contíguos em lexemas.
- Classifica cada lexema segundo o padrão que ele satisfaz.
- Descarta espaços, tabulações, quebras de linha e comentários.
- Registra identificadores na tabela de símbolos.
- Mantém o contador de linhas para as mensagens de erro.

O léxico **não** verifica se o programa faz sentido nem se a ordem dos tokens está correta.

### Token, lexema, padrão, atributo e descarte (Questão 07)

| Conceito | O que é | Exemplo |
| --- | --- | --- |
| Padrão | a **regra** que descreve a forma de todos os lexemas de uma categoria, em geral uma ER | `[a-zA-Z_][a-zA-Z0-9_]*` |
| Lexema | o **texto concreto** encontrado no fonte | `total` |
| Token | a **categoria** entregue ao analisador sintático | `id` |
| Atributo do token | **informação adicional** que acompanha a categoria | índice de `total` na tabela de símbolos |
| Descarte | tratamento de espaços e comentários: reconhecidos, mas sem saída para a fase seguinte | `/* acumulador */` |

Um padrão reconhece muitos lexemas: `soma`, `total` e `_x2` viram todos tokens `id`.

### Tokenizar uma entrada (Questão 08)

O léxico separa tokens **sem depender de espaços**: o fim de um lexema é o primeiro caractere que não cabe no padrão (maior casamento). Cada símbolo de pontuação é um token próprio.

Exemplo análogo ao do simulado:

```text
entrada:  x=5;y=x;
tokens:   id  igual  num  pv  id  igual  id  pv     (8 tokens)
```

Pontos de atenção:

- `=` e `;` **não** são descartados: são tokens. Só espaços e comentários são descartados.
- Um token por lexema, não um por caractere: `limite` é um só token `id`.
- Identificador do lado direito continua sendo `id`, não `num`.

### Classificação de erros por fase (Questões 02 e 09)

| Tipo | Natureza | Exemplos |
| --- | --- | --- |
| Léxico | caractere ou lexema mal formado | `@` ou `#` fora do alfabeto; `3.5.7` ou `1.2.3`; string sem aspa final; comentário `/*` sem `*/` |
| Sintático | tokens válidos em ordem inválida | `;` faltando; `= 8080;` sem o lado esquerdo; `int a b;`; parêntese não fechado |
| Semântico | estrutura correta, sentido errado | variável não declarada; declaração duplicada; tipo incompatível (`int` recebendo `string`) |
| Especificação da gramática | defeito na própria gramática, não no programa | gramática ambígua (duas árvores para a mesma sentença) |

Caso clássico: `int 2contador;` **não** é erro léxico. O léxico devolve `TIPO(int) NUM(2) ID(contador) PV`, todos tokens válidos; quem rejeita é o sintático, porque depois do tipo deveria vir um identificador.

Na Questão 09, uma mesma categoria pode aparecer várias vezes e alguma pode ficar sem uso.

### Do padrão à tabela de transição

Os quatro passos:

1. Escrever a expressão regular.
2. Agrupar caracteres em classes (letra, dígito, `_`, outro): uma coluna por classe.
3. Desenhar o autômato.
4. Transcrever para a tabela: cada aresta vira uma célula.

O analisador léxico é um **laço**: lê um caractere, consulta `tabela[estado][classe]`, muda de estado e repete.

### Simular um AFD (Questão 10)

Procedimento:

1. Comece no estado inicial e **anote-o** como primeiro estado da sequência.
2. Para cada caractere, cruze linha (estado atual) com coluna (classe do caractere) e anote o novo estado.
3. Ao final da cadeia, olhe o estado em que parou: final aceita (com a categoria daquele estado); não final ou estado de erro rejeita.

Uma cadeia de n caracteres gera uma sequência de **n + 1 estados** (o inicial mais um por caractere).

Exemplo com a tabela do simulado e a cadeia `x9`:

| Passo | Estado | Lê | Classe | Vai para |
| --- | --- | --- | --- | --- |
| 1 | 0 | `x` | letra | 1 |
| 2 | 1 | `9` | dígito | 1 |
| fim | 1 | — | — | final: identificador |

Sequência: `0, 1, 1` — identificador.

Observações:

- Dígito no **interior** de identificador é permitido (estado 1 com dígito permanece em 1).
- Letra depois de número (estado 2 com letra) vai para o estado de erro.
- Estado de erro "do qual não se sai" absorve todo o resto da cadeia.
- Se o enunciado diz que a cadeia é submetida por inteiro, **sem reiniciar**, não se separa a cadeia em dois tokens.

Duas causas de rejeição em autômatos: parar em estado não final (ex.: `3.` parado no estado após o ponto) ou não haver transição para o caractere lido.

Autômato de números inteiros e reais visto em aula:

```text
           dígito            ponto           dígito
início -> (q0) ----> ((q1)) ------> (q2) ------> ((q3))
                     ^    |                      ^    |
                     |____| dígito               |____| dígito
```

q1 aceita inteiro, q3 aceita real, q2 não aceita (`3.` é rejeitado).

### Regras de desempate do léxico

1. **Maior casamento:** entre lexemas de tamanhos diferentes, vence o mais longo. `intx` é um único identificador, não `int` + `x`.
2. **Ordem das regras:** se dois padrões casam com o mesmo tamanho, vence o que aparece primeiro na especificação. Por isso palavras reservadas vêm antes do identificador.

## Aula 04 — Flex

### Estrutura do arquivo `.l`

```lex
%{
#include <stdio.h>      /* código C copiado para o início */
%}
%option noyywrap yylineno
%%
"int"|"float"           { printf("TIPO"); }
[a-zA-Z_][a-zA-Z0-9_]*  { printf("ID"); }
[ \t\n]                 ;
.                       { printf("ERRO"); }
%%
int main(void) { yylex(); return 0; }
```

1. **Definições** (antes do primeiro `%%`): código C entre `%{ %}`, `%option` e definições nomeadas.
2. **Regras** (entre os `%%`): padrão (ER) à esquerda, ação em C à direita.
3. **Código do usuário** (depois do segundo `%%`): normalmente o `main`, que chama `yylex()`.

| Nome | Significado |
| --- | --- |
| `yytext` | texto do lexema casado |
| `yyleng` | comprimento do lexema |
| `yylineno` | número da linha atual (exige `%option yylineno`) |
| `yylex()` | função gerada que executa a análise |

Pipeline: `lexico.l -> flex -> lexico.c -> gcc -> lexico`.

### Maior casamento e ordem das regras no Flex (Questão 11)

Com as regras abaixo, nesta ordem:

```lex
"else"            { return ELSE; }
[a-z][a-z0-9]*    { return ID; }
```

| Entrada | O que casa | Resultado | Regra decisiva |
| --- | --- | --- | --- |
| `elseif` | `"else"` casa 4 caracteres; o padrão de ID casa 6 | `ID` | maior casamento |
| `else` | os dois casam 4 caracteres | `ELSE` | empate: vence a primeira regra do arquivo |
| `else`, regras invertidas | os dois casam 4 caracteres | `ID` | empate: agora a primeira é a de ID |

Pontos que a prova explora:

- A ordem das regras **importa**. O Flex não tem preferência automática por palavras reservadas; a prioridade é a posição no arquivo.
- Com o identificador antes da palavra reservada, o Flex avisa `warning, rule cannot be matched`: a regra da reservada nunca será usada.
- O curinga `.` (erro) vem **sempre por último**.

### Outros pontos do Flex

- `%option noyywrap`: sem ela, o gcc acusa `undefined reference to yywrap`.
- `%option yylineno`: mantém o número da linha para reportar erros.
- Start conditions (`%x COMENTARIO`, `BEGIN`): modos do léxico, usados para comentários e strings. Comentário aninhado exige contador, porque ER não conta.
- Na integração com o Bison, `printf` vira `return TOKEN` e quem chama `yylex()` é o analisador sintático, um token por vez.

## Aula 05 — Análise sintática descendente

### Papel do analisador sintático

Recebe a sequência plana de tokens e devolve uma **árvore de derivação** ou um **erro sintático** com a linha. Erro léxico é peça inválida; erro sintático é peça válida no lugar errado.

### Vocabulário

| Termo | Definição | Exemplo |
| --- | --- | --- |
| Forma sentencial | frase em construção, ainda com não terminais | `E + T * F` |
| Sentença | frase só com terminais | `id + id * id` |
| Linguagem gerada L(G) | todas as sentenças que a gramática gera | `{ id, id+id, ... }` |
| Derivação | sequência de passos do símbolo inicial até a sentença | `E => E + T => ...` |

Setas: `->` define uma regra; `=>` registra um passo de derivação.

### Derivação mais à esquerda (Questão 12)

Em cada passo, troca-se **um único** símbolo: sempre o **não terminal mais à esquerda** da forma sentencial. A análise descendente constrói exatamente essa derivação.

Exemplo com a gramática de trabalho do simulado e a sentença `id + id + id`:

```text
E  -> T El
El -> + T El | vazio
T  -> ( E ) | id
```

```text
E => T El
  => id El                (T, o mais à esquerda, vira id)
  => id + T El            (agora El é o único não terminal)
  => id + id El           (T está à esquerda de El: expande T primeiro)
  => id + id + T El
  => id + id + id El
  => id + id + id         (El -> vazio)
```

Como conferir uma alternativa:

- Em cada passo, o não terminal trocado é o mais à esquerda? Se `T` e `El` coexistem e `El` foi expandido antes de `T`, não é derivação mais à esquerda.
- Cada passo aplica uma produção que **existe** na gramática? `E => E + E` é inválido se não houver `E -> E + E`.
- Cada passo troca **um** símbolo só.
- A última forma contém apenas terminais?

### Árvore de derivação

- Raiz: símbolo inicial.
- Nós internos: não terminais.
- Folhas: terminais; lidas da esquerda para a direita formam a sentença.
- A forma da árvore carrega a precedência: o que está mais fundo é avaliado primeiro.

### Ambiguidade (Questão 13)

Uma gramática é **ambígua** quando **existe ao menos uma** sentença com duas ou mais árvores de derivação distintas (equivalentemente, duas derivações mais à esquerda distintas). Basta uma sentença; as demais podem ter árvore única.

```text
E -> E + E | E * E | id
```

Para `id + id * id` há duas árvores: uma com `+` na raiz (multiplica primeiro) e outra com `*` na raiz (soma primeiro). Em números, `2 + 3 * 4` daria 14 numa e 20 na outra.

Fatos importantes:

- A ambiguidade é propriedade da **gramática**, não da entrada. O analisador léxico não tem relação com ela; ele devolve a mesma sequência de tokens qualquer que seja a árvore.
- Correção: **reescrever em níveis** (E para soma, T para multiplicação, F para átomos). O nível mais fundo é avaliado primeiro, fixando precedência; a direção da recursão fixa a associatividade.
- Um analisador preditivo **não opera** sobre gramática ambígua: ela sempre gera conflito na tabela LL(1). É preciso reescrevê-la antes.
- Exemplo real: o *else* pendente (`if a if b x=1; else x=2;`). Resolve-se pela regra "else pertence ao if mais próximo", separando comandos completos e incompletos na gramática, ou com delimitadores (`end`, `fi`).

### Análise descendente preditiva e descida recursiva

- **Tentativa e erro (retrocesso):** tenta uma produção e desfaz se falhar. Lento e com mensagens de erro ruins.
- **Preditiva:** olha o próximo token e escolhe a produção certa, **sem voltar atrás**. Lê cada token uma vez.

Descida recursiva, a receita:

1. Cada não terminal vira uma função.
2. Cada terminal vira uma conferência (`consome(token)`).
3. Cada `|` vira um `if` decidido pelo próximo token.
4. A recursão da gramática vira recursão de funções.

```python
def El(self):               # El -> + T El | vazio
    if self.olha() == '+':
        self.consome('+')
        self.T()
        self.El()
    # senão: vazio, apenas retorna
```

### Recursão à esquerda (Questões 14 e 15)

Uma produção é recursiva à esquerda quando o não terminal aparece como **primeiro** símbolo do próprio corpo: `A -> A α`.

Por que quebra a descida recursiva: a função de `A` chamaria a si mesma como **primeira ação**, **sem consumir nenhum token**. A entrada nunca avança e a recursão é infinita (estouro de pilha).

```c
/* E -> E + T | T */
void E() {
    E();      /* chama a si mesma sem consumir token */
    ...
}
```

Transformação padrão:

```text
Antes:   A -> A α | β
Depois:  A  -> β A'
         A' -> α A' | vazio
```

β é a alternativa que não começa com A; α é o que vem depois de A na alternativa recursiva.

Exemplo com expressões:

```text
Antes:   E  -> E + T | T
Depois:  E  -> T E'
         E' -> + T E' | vazio
```

Exemplo com lista de parâmetros (`Lista -> Lista , id | id`), em que α = `, id` e β = `id`:

```text
Lista -> id Resto
Resto -> , id Resto | vazio
```

Armadilhas nas alternativas:

- O separador (`,` ou `+`) deve ficar **dentro** do resto, antes do elemento: `Resto -> , id Resto`, não `Resto -> id , Resto` (geraria `id id ,`).
- `Lista -> Lista Resto` continua recursiva à esquerda.
- `Lista -> id | id , Lista` não tem recursão à esquerda, mas as duas alternativas começam com `id`: ainda exige **fatoração** para a predição.
- A linguagem gerada deve ser a **mesma** da gramática original.

Na Questão 15 (asserção e razão): avalie cada asserção isoladamente e depois verifique se a segunda **explica** a primeira.

### Fatoração à esquerda

Quando duas alternativas começam iguais, o preditivo não sabe qual escolher com um token à frente. Solução: pôr o começo comum em evidência.

```text
Antes:   Cmd -> if Cond then Cmd | if Cond then Cmd else Cmd
Depois:  Cmd   -> if Cond then Cmd Resto
         Resto -> else Cmd | vazio
```

Checklist da gramática pronta para o preditivo: todo não terminal deriva alguma cadeia; sem recursão à esquerda; sem começos comuns; sem ambiguidade; símbolo inicial declarado.

### Interpretar a linguagem gerada (Questão 16)

Padrões de leitura de gramáticas:

| Forma | Linguagem gerada |
| --- | --- |
| `A -> X Resto` com `Resto -> X Resto \| vazio` | **um ou mais** X (o primeiro X é obrigatório) |
| `A -> X A \| vazio` | **zero ou mais** X |
| `A -> X , A \| X` ou `A -> X Resto` com `Resto -> , X Resto \| vazio` | lista de X separados por vírgula |
| `V -> num \| id` | V pode ser número **ou** identificador |

Para interpretar:

- Veja se o símbolo inicial obriga um primeiro elemento antes do não terminal anulável. Se sim, não pode ser vazio.
- Um não terminal recursivo à direita com alternativa vazia repete **quantas vezes quiser**, sem limite.
- Um terminal dentro da produção de cada item (ex.: `Linha -> id = Valor ;`) aparece **em todo item**, não só no último.
- Um terminal pode aparecer em várias posições se estiver em várias produções (ex.: `id` à esquerda do `=` e também como `Valor`).

## Aula 06 — First, Follow e tabela LL(1)

### Definições (Questão 17)

| Conjunto | Definição |
| --- | --- |
| First(X) | terminais com que o que X gera **pode começar**; inclui vazio se X pode gerar vazio |
| Follow(A) | terminais que podem aparecer **imediatamente depois** de A em alguma forma sentencial; inclui `$` para o símbolo inicial |
| Tabela M[A, a] | dado o não terminal A no topo da pilha e o token a da entrada, indica a produção a aplicar |

Erros comuns de definição: First não é "todos os tokens que o símbolo gera em qualquer posição"; Follow é **logo depois**, não "em qualquer ponto depois"; a tabela não ordena tokens do léxico.

### Regras para calcular First

1. Se X é terminal, `First(X) = { X }`.
2. Se `X -> vazio`, acrescente vazio a First(X).
3. Se `X -> Y1 Y2 ...`, acrescente First(Y1) sem vazio; se Y1 pode gerar vazio, olhe também Y2, e assim por diante. Se todos podem gerar vazio, acrescente vazio.

### Regras para calcular Follow

1. O símbolo inicial recebe `$` (fim da entrada).
2. Em `A -> α B β`, acrescente First(β) sem vazio a Follow(B).
3. Em `A -> α B`, ou `A -> α B β` com β anulável, acrescente Follow(A) a Follow(B).

### Propriedades (Questão 18)

- **Vazio pode estar em First, nunca em Follow.** Follow só tem terminais reais e `$`.
- **`$` pertence a Follow do símbolo inicial** por definição.
- Não terminal que aparece sempre no fim das produções **não** tem Follow vazio: pela regra 3, ele **herda** o Follow do lado esquerdo.
- O cálculo é **iterativo até o ponto fixo**: como os conjuntos dependem uns dos outros, repete-se até nenhum mudar. Uma passada extra confirma.

### Exemplo completo com a gramática de trabalho

```text
E  -> T E'
E' -> + T E' | vazio
T  -> ( E ) | id
```

| Símbolo | First | Follow |
| --- | --- | --- |
| E | { (, id } | { $, ) } |
| E' | { +, vazio } | { $, ) } |
| T | { (, id } | { +, $, ) } |

Justificativas do Follow:

- Follow(E): `$` por ser inicial; `)` por `T -> ( E )`.
- Follow(E'): está no fim de `E -> T E'`, herda Follow(E).
- Follow(T): em `E -> T E'` vem First(E') sem vazio = `{ + }`; como E' é anulável, herda também Follow(E).

### Montar a tabela LL(1)

Para cada produção `A -> α`:

1. Para cada terminal `a` em First(α), coloque `A -> α` em M[A, a].
2. Se α pode gerar vazio, para cada terminal `b` em Follow(A) (incluindo `$`), coloque `A -> α` em M[A, b].

| M | id | + | ( | ) | $ |
| --- | --- | --- | --- | --- | --- |
| E | T E' | — | T E' | — | — |
| E' | — | + T E' | — | vazio | vazio |
| T | id | — | ( E ) | — | — |

- **Célula vazia** = erro sintático: aquele token não pode aparecer ali.
- **Célula com duas produções** = conflito: a gramática **não é LL(1)**. Gramáticas ambíguas, recursivas à esquerda ou com começos comuns sempre geram conflito.
- O analisador LL(1) **nunca retrocede** nem escolhe livremente: ou a célula indica uma produção, ou é erro.

### Consultar a tabela (Questão 19)

1. Topo da pilha escolhe a **linha**.
2. Token da entrada escolhe a **coluna**.
3. A célula é a produção a aplicar.

Exemplos com a tabela acima:

- M[E', $] = `E' -> vazio`: E' sai da pilha sem consumir token, porque `$` está em Follow(E').
- M[T, +] vazia: erro sintático. A mensagem decorre da própria tabela: "esperava `(` ou `id`", que são as colunas preenchidas da linha T.

Simulação de `id + id`:

| # | Pilha | Entrada | Ação |
| --- | --- | --- | --- |
| 1 | E $ | id + id $ | E -> T E' |
| 2 | T E' $ | id + id $ | T -> id |
| 3 | id E' $ | id + id $ | casa id |
| 4 | E' $ | + id $ | E' -> + T E' |
| 5 | + T E' $ | + id $ | casa + |
| 6 | T E' $ | id $ | T -> id |
| 7 | id E' $ | id $ | casa id |
| 8 | E' $ | $ | E' -> vazio |
| 9 | $ | $ | aceita |

### Conflito do else opcional

```text
Cmd   -> if Cond then Cmd Resto | outro
Resto -> else Cmd | vazio
```

`else` está em First(Resto) e também em Follow(Resto). A célula M[Resto, else] recebe `else Cmd` (pelo First) e `vazio` (pelo Follow): conflito, a gramática não é LL(1). Resolve-se pela convenção do else mais próximo ou reescrevendo a gramática.

### O nome LL(1) (Questão 20)

| Parte | Significado |
| --- | --- |
| 1º L | *Left to right*: a entrada é lida da esquerda para a direita |
| 2º L | *Leftmost derivation*: constrói a derivação mais à esquerda |
| (1) | um token de antecipação (*lookahead*) para decidir |

Cuidados: a ordem das letras é leitura primeiro, derivação depois; o 1 **não** significa "uma passada" nem "uma produção por não terminal"; LL é descendente (da raiz para as folhas), enquanto LR é ascendente e constrói a derivação mais à direita.

## Revisão rápida

1. Java combina compilação (`javac` para bytecode) e interpretação mais JIT (JVM). Bytecode é portável.
2. Erro de caractere é léxico, de ordem é sintático, de tipo ou declaração é semântico, de ambiguidade é da gramática.
3. A tabela de símbolos nasce no léxico e é usada por todas as fases.
4. Front-end depende da linguagem; back-end depende da máquina.
5. Σ\* é infinito e contém ε; comprimento conta todos os símbolos.
6. Identificador C: `[A-Za-z_][A-Za-z0-9_]*`. Real: `[0-9]+\.[0-9]+`.
7. Chomsky: 3 regular / léxico; 2 livre de contexto / sintático; 1 sensível ao contexto / semântica via tabela de símbolos; 0 irrestrita / Turing.
8. Padrão é a regra, lexema é o texto, token é a categoria, atributo é a informação extra.
9. Simular AFD: n caracteres, n + 1 estados; olhe o estado final.
10. Flex: maior casamento primeiro; em empate, a regra que vem antes no arquivo.
11. Derivação mais à esquerda: sempre o não terminal mais à esquerda, um por passo.
12. Ambígua: existe uma sentença com duas árvores. Corrige-se com níveis. Preditivo não aceita.
13. Recursão à esquerda: `A -> A α | β` vira `A -> β A'` e `A' -> α A' | vazio`. Sem isso, a descida recursiva entra em laço infinito sem consumir token.
14. First: com que começa. Follow: o que vem logo depois. Vazio nunca no Follow; `$` no Follow do inicial.
15. Tabela LL(1): First decide o caso comum, Follow decide o vazio. Célula vazia é erro; célula dupla é conflito.
16. LL(1): Left to right, Leftmost derivation, 1 token de lookahead.
