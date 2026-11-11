# Aula 06 — First, Follow e a tabela LL(1)

> Ciência da Computação · Compiladores
>
> Análise sintática: a tabela que decide qual produção aplicar, sem tentativa e erro
>
> Análise preditiva: dois conjuntos, uma tabela e nenhuma adivinhação

Tópicos: First · Follow · tabela · simulação.

## Introdução

### First, Follow e LL(1): o que são e para que servem

Um analisador sintático precisa escolher uma regra a cada passo; esta técnica escolhe olhando um único token (a unidade que o analisador léxico entrega) à frente.

#### 🧩 O que é: dois conjuntos e uma tabela

- **First(X):** os tokens com que o símbolo X pode começar.
- **Follow(A):** os tokens que podem vir logo depois do não terminal A.
- Cruzando os dois, nasce a tabela LL(1): símbolo e token levam à regra.

#### ❓ Que problema resolve: a escolha entre alternativas

- Uma regra com mais de uma alternativa exige decidir sem voltar atrás.
- Sem os conjuntos, resta tentar e desfazer: lento e ruim para apontar erros.
- Com a tabela, cada decisão é uma consulta, e o erro surge no primeiro token errado.

#### 👤 Quem criou: uma linha de pesquisa dos anos 1960 e 1970

- Lewis e Stearns (1968) definiram as gramáticas LL(k), com k tokens de antecipação.
- Rosenkrantz e Stearns (1970) estudaram o caso k = 1, o mais usado.
- Aho e Ullman, nos anos 1970, fixaram o cálculo de First e Follow.

#### 🛠 Para que serve hoje: construir e conferir analisadores

- Escrever um analisador descendente que nunca hesita.
- Verificar se a gramática serve ao método, antes de codificar.
- Gerar mensagens de erro precisas: a tabela diz os tokens esperados.

Em resumo: a adivinhação vira consulta a uma tabela, calculada uma única vez a partir da gramática.

LL(1): *Left to right, Leftmost derivation, 1 token*.

### Do que se trata, e onde isso é usado

A sigla LL(1) significa *Left to right, Leftmost derivation, 1 token*: lê da esquerda para a direita, deriva à esquerda, decide com um token.

- 🎯 **Do que se trata — uma tabela de decisão:** a tabela diz qual produção aplicar a cada passo. Ela nasce de First e Follow.
- 💡 **Por que importa — consulta, não palpite:** sem tabela, o analisador tenta e desfaz. Com tabela, cada decisão é uma consulta imediata.
- 💼 **O que o mercado pede — julgar, não digitar:** ferramentas e IA (inteligência artificial) geram o analisador; o profissional julga se está certo. Ler uma gramática e diagnosticar uma rejeição.
- 🌍 **Onde é usado hoje — compiladores e geradores:** Clang, Go, Rust e TypeScript usam analisadores descendentes. ANTLR (ANother Tool for Language Recognition, lê-se "ântler") calcula First e Follow sozinho. Leitores de JSON (JavaScript Object Notation) seguem o mesmo princípio.

Quem domina First e Follow lê qualquer gramática e julga qualquer analisador, gerado ou escrito. First e Follow estão dentro de todo gerador!

### De onde vêm as técnicas deste estudo

As ideias têm seis décadas, e chegam aos compiladores e editores de hoje.

| Ano | Marco | Descrição |
| --- | --- | --- |
| 1961 | Descida recursiva | Lucas: analisador descendente para ALGOL 60 (ALGOrithmic Language) |
| 1965 | Análise LR | Knuth: análise ascendente LR (Left to right, Rightmost derivation) |
| 1968 | Gramáticas LL(k) | Lewis e Stearns: gramáticas LL(k) |
| 1970 | Teoria LL(1) | Rosenkrantz e Stearns: propriedades das gramáticas LL(1) |
| 1975 | Gerador yacc | Johnson: yacc (Yet Another Compiler Compiler), avô do Bison |
| 1986 | Livro do Dragão | Aho, Sethi e Ullman: First, Follow e a tabela como se ensina hoje |
| 1992 | Gerador ANTLR | Parr: ANTLR, gerador descendente |
| 2014 | ANTLR 4 | Parr e Fisher: antecipação adaptativa, além do LL(1) |
| 2018 | Tree-sitter | Brunsfeld: analisador incremental para editores |
| hoje | Compiladores e IA | Go, Rust e TypeScript usam descida recursiva; a IA (inteligência artificial) gera analisadores, e First e Follow os conferem |

#### 🔤 O que os nomes significam

Termos em inglês, ideias simples:

- **First** = "primeiro": o primeiro token possível de um símbolo.
- **Follow** = "seguinte": o token que pode vir logo depois.
- **Preditivo** = prevê a produção pelo próximo token.
- **Tabela M** = matriz: não terminais nas linhas, tokens nas colunas.

Um analisador gerado por IA se confere com os mesmos conjuntos deste estudo.

- LL(1) é o método mais simples da família, por isso vem primeiro.
- First e Follow são reaproveitados nos métodos ascendentes, como o do Bison.

### Glossário: os termos que aparecem neste estudo

Esta página serve de consulta rápida ao longo do estudo.

| Termo | Significado |
| --- | --- |
| terminal | o token vindo do analisador léxico, como `id`, `+` ou o parêntese |
| não terminal | o nome de uma regra, como E, E' ou T |
| produção | uma regra `A -> corpo`: "A é formado por" o corpo |
| vazio | a produção que não gera nada: é o épsilon (ε) dos livros |
| E, T | expressão e termo: os dois não terminais principais da gramática de trabalho |
| E' | resto da soma: o símbolo criado ao eliminar a recursão à esquerda |
| símbolo inicial | o não terminal de onde tudo começa, aqui o E |
| anulável | símbolo que pode gerar vazio, como o E' |
| First(X) | os terminais que podem iniciar o que X gera |
| Follow(A) | os terminais que podem vir logo depois de A |
| `$` | o marcador de fim da entrada (lê-se "cifrão" ou "fim"); é o último token, e não vem do programa |
| tabela M | a tabela de decisão: M[não terminal, token] = produção |
| conflito | duas produções na mesma célula |
| pilha | onde o analisador guarda o que falta reconhecer |

Os sete primeiros termos vêm dos estudos anteriores; os demais são apresentados aqui.

### Conhecimentos prévios: o que a etapa anterior estabeleceu

- 🌳 **Do token à árvore — o papel do analisador:** ele recebe tokens e devolve uma árvore, ou um erro.
- 🎯 **Predição, não tentativa — o método adotado:** olha o próximo token e escolhe a produção, sem voltar atrás.
- 🔧 **Gramática preparada — os dois ajustes feitos:** sem recursão à esquerda e sem começos comuns: pronta para a predição.

---

- A gramática está pronta, mas ninguém disse ao analisador qual produção usar em cada situação.
- Este estudo constrói a tabela de decisão que responde a isso. Resta, porém, uma etapa!

❓ **A pergunta central:** olhando um único token à frente, como saber qual produção aplicar?

### A mesma gramática de sempre, linha a linha

Lembrete: `->` significa "é formado por"; `|` separa alternativas; vazio não gera nada. É a gramática já preparada no estudo anterior.

```text
1   E  -> T E'                 expressão
2   E' -> + T E'  |  vazio     resto da soma
3   T  -> ( E )   |  id        termo
```

1. **E (expressão)** → um termo seguido do resto da soma.
2. **E' (resto da soma)** → ou um sinal `+` seguido de um termo e de outro resto, ou nada (vazio): E' é anulável.
3. **T (termo)** → uma expressão entre parênteses, ou um nome.

Ela reconhece somas como `id + id` e `( id + id ) + id`; o produto ficou de fora de propósito, para a tabela caber em uma página.

#### O caminho deste estudo: cinco etapas

| Etapa | Pergunta | Produz |
| --- | --- | --- |
| 🌱 1 · First | com que um símbolo começa | First(X) |
| ➡ 2 · Follow | o que vem depois de um símbolo | Follow(A) |
| 🗂 3 · Tabela | cruzar os dois conjuntos | M[não terminal, token] |
| ▶ 4 · Simulação | pilha e tabela em ação | aceita ou erro |
| ⚠ 5 · Limites | quando há conflito | o diagnóstico |

- De onde veio: o E' nasceu da eliminação da recursão à esquerda, feita no estudo anterior.
- As etapas 1 e 2 produzem conjuntos de terminais; a 3 os cruza em uma tabela; a 4 a usa; a 5 mostra quando ela falha.

### Um exemplo de uso: do código à árvore

Para que serve a gramática: ela decide se uma sequência de tokens é uma expressão válida, e mostra como ela é formada.

Linha de um programa, e o que o analisador léxico entrega:

```text
total = a + (b + c)
        id + ( id + id )
```

A parte à direita do `=` é a expressão: os nomes viram `id`, e os sinais viram tokens próprios.

Derivação mais à esquerda: a regra aplicada em cada passo.

| # | Forma sentencial | Regra |
| --- | --- | --- |
| 0 | E | início |
| 1 | T E' | E -> T E' |
| 2 | id E' | T -> id |
| 3 | id + T E' | E' -> + T E' |
| 4 | id + ( E ) E' | T -> ( E ) |
| 5 | id + ( T E' ) E' | E -> T E' |
| 6 | id + ( id E' ) E' | T -> id |
| 7 | id + ( id + T E' ) E' | E' -> + T E' |
| 8 | id + ( id + id E' ) E' | T -> id |
| 9 | id + ( id + id ) E' | E' -> vazio |
| 10 | id + ( id + id ) | E' -> vazio |

A mesma derivação vista como árvore:

```text
        E
       / \
      T   E'
      |   / | \
     id  +  T  E'
           /|\   \
          ( E )  vazio
           / \
          T   E'
          |  / | \
         id +  T  E'
               |   |
               id vazio
```

As folhas, lidas da esquerda para a direita, formam `id + ( id + id )`: a árvore é a prova de que a expressão pertence à linguagem.

Cada passo da derivação aplica uma linha da gramática; o analisador precisa escolher a linha certa a cada passo, e é isso que a tabela fará.

### Por que esta gramática: uma escolha didática

Escolha didática: a gramática de trabalho, apenas com soma e parênteses, é a menor que exercita First, Follow e as duas regras da tabela.

```text
E  -> T E'
E' -> + T E'  |  vazio
T  -> ( E )  |  id
```

📚 **A versão completa dos livros** fica como extensão, no encerramento: os livros acrescentam o produto, com `*` e um T': as mesmas ideias, com uma tabela maior.

O E' com alternativa vazia é o que faz o Follow entrar na tabela; os parênteses fazem o `)` entrar no Follow. Simples o bastante, completa o bastante.

### Agenda: o percurso deste estudo

1. ❓ **O problema** — uma decisão, um token à frente.
2. 🌱 **O conjunto First** — com que uma produção pode começar.
3. ➡ **O conjunto Follow** — o que pode vir logo depois de um símbolo.
4. 🗂 **A tabela LL(1)** — cruzar os dois conjuntos e decidir por consulta (LL(1): Left to right, Leftmost derivation, 1 token).
5. ⚠ **Limites e prática** — quando há conflito, e o programa de conferência.

O percurso vai da dúvida à tabela pronta, conferida por um programa.

## 01 — O problema

Uma decisão a cada passo, com um único token à frente e sem voltar atrás. A notação · a pergunta.

### As letras são apenas nomes: o que cada parte significa

Toda regra e todo conjunto deste estudo usam a mesma forma de escrever; esta página a explica uma única vez.

#### Anatomia de uma produção

A segunda linha da gramática de trabalho, peça por peça (é a que tem a alternativa vazia, a origem da dúvida):

```text
E'   ->   + T E'   |   vazio
①    ②    ③        ④   ⑤
```

1. **Lado esquerdo:** o não terminal que está sendo definido.
2. **Seta:** lê-se "é formado por".
3. **Corpo:** a sequência de símbolos que forma E'.
4. **Barra:** separa outra alternativa.
5. **Vazio:** a alternativa que não gera nada: o épsilon (ε).

- Os nomes E e T vêm de expressão e termo, como em `a + b`.
- O apóstrofo em E' indica um símbolo auxiliar: "o resto" da soma.
- Os terminais `+`, `(`, `)` e `id` são os tokens que o analisador léxico entrega.
- Letras maiúsculas nomeiam não terminais; sinais e minúsculas são terminais.

| Notação | Parâmetro | Leitura |
| --- | --- | --- |
| First(X) | X é qualquer símbolo | terminal ou não terminal: pergunta-se com que X começa |
| Follow(A) | A é um não terminal | só faz sentido para regras: pergunta-se o que vem depois de A |
| M[A, a] | A maiúsculo: linha; a minúsculo: coluna | A é um não terminal (o topo da pilha); a é um terminal (o token da vez) |

Ler uma produção é ler uma frase: "E' é formado por `+ T E'`, ou por nada". `$` (cifrão) é o token de fim de entrada, sempre o último.

### Duas produções possíveis, uma escolha a fazer

A entrada, já em tokens: `( id )`

```text
(   id   )   $
\_____/  ^   ^
já       |   fim
reconhecidos
         token da vez — o analisador só vê este token
```

🔎 **Onde o analisador está — decidindo o E' com o `)` à frente:**

- O `id` já virou um termo; falta decidir o resto da soma, o E'.
- Há duas produções para E', e só o `)` para escolher.

#### Qual das duas produções de E' aplicar?

O First responde à opção A; o Follow, à opção B.

- 🅰 **`E' -> + T E'`** — começa com o token `+`. Só serve se o próximo token for um `+`. O token é `)`, então esta produção falharia.
- 🅱 **`E' -> vazio`** — não consome token algum. Deixa o `)` para quem vem depois de E'. Parece correta, mas é preciso provar que `)` pode vir depois de E'.

🧭 **O que falta saber — duas perguntas, dois conjuntos:**

- Com que terminais uma produção pode começar: **First**.
- Que terminais podem vir logo depois de um símbolo: **Follow**.

Faltam dados para decidir com segurança!

## 02 — O conjunto First

Com que terminais uma produção pode começar. A ideia · as regras · o cálculo.

### First: com que o texto pode começar

First de um símbolo é a lista dos terminais que podem aparecer na primeira posição do que ele gera; é o que decide se a opção A do problema serve.

#### O caso direto: as produções de T

Basta olhar o primeiro símbolo de cada alternativa:

```text
T -> ( E )
T -> id
```

`First(T) = { (, id }` — cada alternativa começa com um terminal, e esse terminal entra no conjunto.

#### O caso em cadeia: o First de E

E começa com T, e T começa com um token:

```text
E -> T E'
T -> ( E ) | id
E  →  T  →  { (, id }
```

Prova (`=>` é um passo de derivação): `E => T E' => id E'` ou `E => T E' => ( E ) E'`. O conjunto viaja pela cadeia: `First(E) = First(T)`.

Por que em cadeia? Porque E não começa com um token. First = por onde a frase começa.

- 🔤 **É sempre terminal — só tokens:** guarda tokens, nunca nomes de regras.
- 🚪 **Pode conter vazio — símbolos anuláveis:** se o símbolo pode gerar nada, o vazio entra: é o caso do E'.
- 🎯 **Para que serve — metade da resposta:** o token está no First? Então a produção é candidata.

Exemplo com vazio: `First(E') = { +, vazio }`, porque uma alternativa começa com `+` e a outra não gera nada.

### As três regras para calcular o First

Notação: X é o símbolo cujo First se calcula; as regras saem direto da definição: o que pode vir primeiro? Por que três? Um caso para cada tipo de começo.

1. **Terminal — o First dele é ele mesmo.** Um token só pode começar consigo próprio.
   Exemplo: `First(id) = { id }`.
2. **Produção vazia — acrescente vazio.** O não terminal da esquerda pode gerar nada.
   Exemplo: `E' -> vazio` produz vazio em First(E').
3. **Produção que começa com um símbolo — copie o First desse símbolo, sem o vazio.** Se esse símbolo puder gerar nada, olhe também o próximo.
   Exemplo: `E -> T E'` produz `First(E) = First(T)`.

Como um conjunto pode depender de outro, as regras são repetidas até que nenhum conjunto cresça mais; uma segunda passada confirma o resultado.

Se todos os símbolos de um corpo puderem gerar nada, o vazio também entra no conjunto.

### First da gramática de trabalho

Ordem: comece pelos símbolos que só dependem de terminais; E depende de T. T primeiro: não depende de ninguém.

| # | Produção | Resultado | Justificativa |
| --- | --- | --- | --- |
| 1 | `T -> ( E ) \| id` | First(T) = { (, id } | As duas produções começam com terminais: basta copiá-los (regra 1). |
| 2 | `E' -> + T E' \| vazio` | First(E') = { +, vazio } | Uma alternativa começa com `+` (regra 1) e a outra é a produção vazia (regra 2). |
| 3 | `E -> T E'` | First(E) = { (, id } | Começa com T, então copia First(T) (regra 3); T nunca gera vazio, e o exame para ali. |

🔁 **Segunda passada — a conferência de que nada mudou:** repetindo as regras com os conjuntos já preenchidos, nenhum conjunto cresce: o cálculo terminou.

Repare: E e T têm o mesmo First, porque E começa com T. Conferido pelo programa da unidade.

## 03 — O conjunto Follow

Que terminais podem aparecer logo depois de um símbolo. A ideia · as regras · o cálculo.

### Follow: o que pode vir logo depois

Follow de um símbolo é a lista dos terminais que podem aparecer imediatamente à direita dele; é o que decide se a opção B do problema serve.

#### O caso visível: o vizinho está na regra

Em `T -> ( E )`, o `)` aparece logo depois do E: **`)` entra em Follow(E)**.

Basta olhar para a direita do símbolo dentro da produção em que ele aparece.

#### O caso escondido: o vizinho pode sumir

Em `E -> T E'`, o E' pode gerar vazio (✕ some): T vira o último e herda o que vem depois de E — **Follow(E) entra em Follow(T)**.

Quando o vizinho é anulável, T herda o Follow do lado esquerdo, o E.

Follow = o que vem na sequência.

- 🏁 **O símbolo inicial ganha `$` — a semente do cálculo:** o `$` marca o fim: nada vem depois do programa inteiro.
- 🚫 **Vazio nunca entra — a diferença para o First:** Follow reúne só o que aparece de fato depois do símbolo.
- 🎯 **Para que serve — a outra metade da resposta:** se a produção pode gerar nada, quem decide é o que vem depois.

First olha para dentro do símbolo; Follow olha para fora, para o contexto em que ele é usado.

### As três regras para calcular o Follow

Notação: B é o símbolo cujo Follow se calcula; A é o lado esquerdo da produção em que B aparece. As três regras são os dois casos da página anterior, mais o `$`.

1. **Símbolo inicial — recebe o `$` (cifrão), o marcador de fim da entrada.** Nada vem depois do programa inteiro; o `$` é o token que marca esse fim, e lê-se "fim".
   Exemplo: `$` entra em Follow(E).
2. **Há algo depois do símbolo — acrescente o First desse algo, sem o vazio.** É o que pode começar logo em seguida.
   Exemplo: `T -> ( E )` produz `)` em Follow(E).
3. **O símbolo está no fim, ou o que vem depois pode gerar nada — herde o Follow do lado esquerdo.** Quem vem depois da regra inteira vem depois do símbolo.
   Exemplo: `E -> T E'` produz Follow(E) em Follow(E').

⚠ **O engano mais comum — vazio nunca entra em um Follow:** o Follow reúne apenas terminais de verdade, mais o `$`.

### Follow da gramática de trabalho

Ordem: comece pelo símbolo inicial e siga onde cada símbolo aparece nas produções. E' pode sumir: por isso T herda de E.

| # | Resultado | Justificativa |
| --- | --- | --- |
| 1 | Follow(E) = { $, ) } | É o inicial: recebe `$` (regra 1). Aparece em `T -> ( E )`, seguido de `)` (regra 2). |
| 2 | Follow(E') = { $, ) } | Está no fim de `E -> T E'`: herda Follow(E) inteiro (regra 3). |
| 3 | Follow(T) = { +, $, ) } | Em `E -> T E'`, depois de T vem E': entra First(E') = { + } (regra 2); como E' pode sumir, herda também Follow(E) (regra 3). |

🔁 **Segunda passada — a conferência de que nada mudou:** o E' também aparece no fim de `E' -> + T E'`, e herda o próprio Follow(E'): nada de novo entra, e o cálculo terminou.

Linha 3: o símbolo seguinte pode sumir, então valem as duas contribuições ao mesmo tempo. Conferido pelo programa da unidade.

## 04 — A tabela LL(1)

Cruzar os dois conjuntos e transformar a decisão em consulta. O nome · a montagem · em uso.

### As três partes da sigla LL(1)

| Parte | Significado | Descrição |
| --- | --- | --- |
| L | Left to right — a direção da leitura | Lê a entrada da esquerda para a direita, como um texto. |
| L | Leftmost derivation — a ordem de expansão | Constrói a derivação mais à esquerda, a do estudo anterior. |
| (1) | 1 token à frente — a antecipação | Decide olhando um único token, sem espiar adiante. |

#### 🎓 Por que estudar LL(1): o método mais simples da família

- É o método mais simples que decide sem tentativa e erro.
- O 1 entre parênteses é o k de LL(k): quantos tokens de antecipação; com k = 1, a tabela fica pequena.
- O raciocínio de First e Follow continua valendo nos métodos mais avançados, como o LR (Left to right, Rightmost derivation) do Bison.

A sigla descreve o que o analisador faz: lê à esquerda, deriva à esquerda, decide com um token.

### Duas regras para preencher cada célula

Notação dos livros: em M[A, a], o A maiúsculo é um não terminal (a linha, o topo da pilha) e o a minúsculo é um terminal (a coluna, o token da vez); a célula guarda a produção a aplicar.

1. **O caso normal — decidido pelo First.** Para cada terminal do First da produção, escreva a produção naquela coluna.
   `First(+ T E') = { + }` logo `M[E', +] = + T E'`.
2. **O caso da produção vazia — decidido pelo Follow.** Escreva a produção vazia nas colunas de todos os terminais do Follow.
   `Follow(E') = { $, ) }` logo `M[E', $]` e `M[E', )] = vazio`.

A regra 2 é a razão de existir do Follow!

🧩 **E as células que sobram? Ficam vazias:** célula vazia significa erro sintático: aquele token não cabe ali.

Regra prática: First decide o caso comum; Follow decide o caso vazio.

### A tabela LL(1) da gramática de trabalho, e como lê-la

Linha = topo da pilha; coluna = token da vez. Células marcadas com † vieram do Follow; a célula em **negrito** é a lida no exemplo.

| M | id | + | ( | ) | $ |
| --- | --- | --- | --- | --- | --- |
| E | T E' | erro | T E' | erro | erro |
| E' | erro | **+ T E'** | erro | vazio † | vazio † |
| T | id | erro | ( E ) | erro | erro |

Como ler a tabela, passo a passo: o exemplo é o passo 4 da simulação, com E' no topo e `+` na entrada.

1. **Olhe o topo da pilha — ele escolhe a linha:** o topo é E': vá à linha de E'.
2. **Olhe o token da vez — ele escolhe a coluna:** o token é `+`: vá à coluna do `+`.
3. **Cruze linha e coluna — a célula é a resposta:** a célula guarda `+ T E'`: esta é a produção a aplicar.
4. **Traduza a leitura — de tabela para frase:** "Estou em E' e vejo um `+`: E' é formado por `+ T E'`".

---

- 7 células preenchidas de 15; as demais são erro sintático. Nenhuma célula dupla: a gramática é LL(1).
- As duas células † vieram do Follow, pela regra 2; todos os valores foram conferidos pelo programa.

### Reconhecendo id + id, passo a passo comentado

Saída real do programa, verificada; a coluna "reconhecido" mostra o que já foi consumido. A pilha é lida do topo, à esquerda, para a base.

| # | Pilha | Entrada | Reconhecido | Ação | O que aconteceu |
| --- | --- | --- | --- | --- | --- |
| 1 | E$ | id + id $ | (nada ainda) | E -> T E' | Começo: pilha só com E e $; M[E, id] manda expandir E. |
| 2 | TE'$ | id + id $ | (nada ainda) | T -> id | Topo T, token id: M[T, id] escolhe id. |
| 3 | idE'$ | id + id $ | (nada ainda) | casa 'id' | id contra id: casam; o primeiro termo está pronto. ✓ id reconhecido. |
| 4 | E'$ | + id $ | id | E' -> + T E' | Topo E', token +: M[E', +] expande com + T E'. |
| 5 | +TE'$ | + id $ | id | casa '+' | + contra +: casam; falta o segundo termo. ✓ + reconhecido. |
| 6 | TE'$ | id $ | id + | T -> id | Topo T, token id: M[T, id] de novo. |
| 7 | idE'$ | id $ | id + | casa 'id' | id contra id: casam; sobra só o $. ✓ id reconhecido. |
| 8 | E'$ | $ | id + id | E' -> vazio | Topo E', token $: M[E', $] = vazio; E' sai sem consumir. |
| 9 | $ | $ | id + id | ACEITA | Só resta $ nos dois lados: aceita. |

Nove passos e nenhuma tentativa e erro!

### A célula vazia detecta o erro na hora

Agora a entrada é `id + + id`, com dois sinais de mais seguidos, onde deveria haver um nome.

| # | Pilha | Entrada | Reconhecido | Ação | O que aconteceu |
| --- | --- | --- | --- | --- | --- |
| 1 | E$ | id + + id $ | (nada ainda) | E -> T E' | Começo igual: M[E, id] expande E. |
| 2 | TE'$ | id + + id $ | (nada ainda) | T -> id | Topo T, token id: M[T, id] escolhe id. |
| 3 | idE'$ | id + + id $ | (nada ainda) | casa 'id' | id contra id: casam; até aqui, igual a id + id. ✓ id reconhecido. |
| 4 | E'$ | + + id $ | id | E' -> + T E' | Topo E', token +: M[E', +] expande com + T E'. |
| 5 | +TE'$ | + + id $ | id | casa '+' | + contra +: casam; o token da vez vira o segundo +. ✓ + reconhecido. |
| 6 | TE'$ | + id $ | id + | **ERRO: M[T,+] vazia** | Topo T, token +: M[T, +] está vazia: nenhum termo começa com +. |

A mensagem que a tabela permite gerar (a tabela também explica o erro!):

```text
erro sintatico: encontrado '+'
esperava um de: ( id
```

- ⏱ **O erro aparece cedo — no passo 6, no primeiro token impossível:** não é preciso ler o resto do arquivo.
- 🔍 **A célula diz o que faltava — M[T, +] está vazia:** nenhum termo começa com o sinal de mais.
- ✉ **A mensagem decorre da tabela — as colunas preenchidas de T:** são exatamente o que era esperado: `(` ou `id`.

Tudo o que foi lido até o passo 5 é começo de um programa válido; a mensagem de erro sai da própria tabela.

## 05 — Limites e prática

Quando a tabela entra em conflito, e o que a ferramenta faz por nós. O else opcional · ferramenta.

### O else opcional: um problema real das linguagens

Em Java, C e JavaScript, o else é opcional; quando há dois if e um só else, a gramática admite duas leituras.

Trecho de um programa em Java, exatamente como o compilador o lê:

```java
if (a) if (b) x = 1; else x = 2;
```

O compilador só vê os tokens; a indentação não existe para ele.

Leitura 1: else do if de dentro (✓ é o que Java faz):

```java
if (a)
    if (b) x = 1;
    else   x = 2;
```

Leitura 2: else do if de fora (✗ o que muitos esperam ao ler):

```java
if (a)
    if (b) x = 1;
else x = 2;
```

#### ⚠ O problema real: o programa compila, mas faz outra coisa

- Com a = verdadeiro e b = falso, a leitura 1 dá x = 2; a leitura 2 não altera x.
- O programador que indentou como a leitura 2 recebe um comportamento inesperado, sem erro de compilação.

#### 📜 O que as linguagens decidem: a regra do else mais próximo

- Java, C, C++ e JavaScript associam o else ao if mais próximo ainda sem else: a leitura 1.
- É uma convenção da linguagem, escrita na especificação, e não algo que a gramática decida sozinha.

---

- Como evitar na prática: chaves em torno do if interno tornam a intenção explícita.
- O que a próxima página mostra: a tabela LL(1) detecta essa ambiguidade antes de qualquer teste.

O gcc (GNU Compiler Collection) emite o aviso "dangling else", else pendente.

### O diagnóstico do else opcional na tabela

A gramática do else opcional, medida pela tabela: o mesmo token else aparece no First e no Follow de Resto, e cai na mesma célula.

Gramática do comando, e onde nascem os dois conjuntos:

```text
Cmd   -> if Cond then Cmd Resto  |  outro
Resto -> else Cmd  |  vazio
```

- else começa o corpo de Resto: else está em First(Resto).
- Cmd é seguido de Resto, e Resto fecha o corpo: por aí o else chega a Follow(Resto).

O caminho do else até o Follow(Resto), regra a regra:

1. `Resto -> else Cmd`: else ∈ First(Resto) (regra 1 do First).
2. Em `if Cond then Cmd Resto`, o Cmd interno é seguido de Resto: First(Resto) entra em Follow(Cmd), logo else ∈ Follow(Cmd) (regra 2).
3. Resto está no fim desse corpo: herda Follow(Cmd), logo else ∈ Follow(Resto) (regra 3).

Resultado: `First(Resto) = { else, vazio }` e `Follow(Resto) = { else, $ }`: o else está nos dois.

A linha de Resto na tabela:

| M | else | $ |
| --- | --- | --- |
| Resto | else Cmd **e** vazio (conflito) | vazio |

A dúvida está aqui: com else na entrada, aplicar `else Cmd` ou `vazio`? Um token à frente não basta.

A leitura, nos mesmos passos de antes:

1. Topo da pilha Resto: vá à linha de Resto.
2. Token da vez else: vá à coluna do else.
3. Cruzamento: duas produções na mesma célula, `else Cmd` (regra 1 da montagem, pelo First) e `vazio` (regra 2, pelo Follow).
4. Conclusão: é o conflito; a gramática não é LL(1), e o programa acusa `conflitos: [('Resto', 'else')]`.

Saídas: a convenção do else mais próximo (Java e C), reescrever a gramática separando comandos fechados e abertos, ou a análise ascendente, que tem o mesmo conflito e a mesma convenção.

### Um programa curto calcula tudo o que foi feito à mão

`firstfollow.py` · altere apenas a gramática:

```python
# G descreve a gramatica: a chave e o nao terminal,
# o valor e a lista de corpos (cada corpo, uma lista)
# El e o nome de E': o apostrofo nao cabe no nome
G = {
  'E':  [['T', 'El']],                 # E  -> T E'
  'El': [['+', 'T', 'El'], ['vazio']], # E' -> + T E' | vazio
  'T':  [['(', 'E', ')'], ['id']],     # T  -> ( E ) | id
}

# para a versao completa, acrescente T' e F:
#   'T': [['F','Tl']], 'Tl': [['*','F','Tl'],['vazio']],
#   'F': [['(','E',')'],['id']]

# 'E' e o simbolo inicial; a lista e a entrada a simular
# (cada token entre aspas, na ordem em que o lexico entrega)
relatorio(G, 'E', [['id', '+', 'id']])
```

- ✅ **Confira o cálculo manual — o uso principal:** faça no papel e depois execute: se divergir, localize onde.
- 🧪 **Teste outras gramáticas — o uso exploratório:** troque G e veja se a lista de conflitos fica vazia.
- 💥 **Provoque um conflito — o uso didático:** acrescente um começo comum e veja o conflito surgir.
- 📦 **O que ele imprime — a saída completa:** conjuntos, tabela, lista de conflitos e simulação passo a passo.

---

- Cerca de cem linhas de Python fazem o que um gerador profissional faz.
- A ferramenta serve para conferir, não para substituir o cálculo manual.

### A produção vazia na prática

A mesma ideia em dois lugares: a alternativa que não consome token; muda só a forma de escrever.

📐 **No papel e nos livros — o épsilon (ε):**

```text
E' -> + T E'  |  ε
```

- O símbolo ε (épsilon) é o vazio: a alternativa que não gera nada.
- Este material escreve vazio por extenso, só por legibilidade.

🗂 **Como dados, em `firstfollow.py` — um corpo com o marcador 'vazio':**

```python
'El': [['+', 'T', 'El'], ['vazio']],
# a lista [] tambem serviria: corpo sem simbolos
# 'vazio' foi escolhido para aparecer na saida
```

- A produção vazia é um corpo sem símbolos; a lista vazia `[]` representaria isso.
- O marcador `'vazio'` existe para a tabela impressa não ficar em branco, e o programa o trata como símbolo especial: nunca vai para a pilha.

---

- Em um analisador escrito à mão, o vazio é o ramo que apenas retorna, sem consumir token.
- Nos geradores, é a alternativa em branco (ANTLR) ou a palavra `%empty` (Bison).

Nas duas formas, o Follow diz quando escolher o vazio.

## Fechamento

### Síntese: o que fica deste estudo

1. First(X), para um símbolo X qualquer: os terminais que podem iniciar o que X gera, mais o vazio se X pode sumir.
2. Follow(A), para um não terminal A: os terminais que podem vir logo depois de A, mais o `$` (fim da entrada) para o inicial.
3. A tabela cruza os dois: First decide o caso comum, Follow decide o caso vazio.
4. Célula vazia é erro sintático; célula dupla é conflito: a gramática não é LL(1).

Com a tabela pronta, o analisador decide por consulta, e não por adivinhação.

### Encerramento: atividades de fixação e continuidade

#### 📝 Para consolidar este estudo

- Estender a gramática com o produto (o `*` e um T'), refazendo os conjuntos e a tabela: é a versão dos livros.
- Resolver o estudo de caso do material de exercício.
- Conferir cada resultado com o programa.

#### 📅 Para preparar a sequência

- Rever a simulação com pilha, base da análise ascendente.
- O próximo estudo trata da família LR (Left to right, Rightmost derivation), que decide depois de ler o corpo inteiro.
- Manter a gramática e a tabela à mão: elas voltam a ser usadas.

---

- Critério de domínio: calcular First e Follow sem consulta, explicando cada regra aplicada.
- A tabela é o ponto de chegada da análise descendente, e o ponto de partida da ascendente.

## Referências

### 📚 Livros e artigos

- AHO, A. V.; LAM, M. S.; SETHI, R.; ULLMAN, J. D. *Compiladores: princípios, técnicas e ferramentas*. 2. edição. Pearson, 2008. Capítulo 4.4, análise preditiva. [Biblioteca](https://biblioteca.asav.org.br/acervo/5086254)
- LOUDEN, K. C. *Compiladores: princípios e práticas*. Cengage, 2004. Capítulo 4, análise sintática LL(1). [Biblioteca](https://biblioteca.asav.org.br/acervo/5105260)
- PRICE, A. M. A.; TOSCANI, S. S. *Implementação de linguagens de programação*. 3. edição. Bookman, 2008. [Biblioteca](https://biblioteca.asav.org.br/acervo/480632)
- ROSENKRANTZ, D. J.; STEARNS, R. E. Properties of deterministic top-down grammars. *Information and Control*, v. 17, 1970. [doi.org/10.1016/S0019-9958(70)90446-8](https://doi.org/10.1016/S0019-9958(70)90446-8)

### 🌐 Ferramentas, com endereço oficial

- ANTLR LAB. Experimentação de gramáticas no navegador, com a árvore desenhada. [lab.antlr.org](http://lab.antlr.org)
- ANTLR (ANother Tool for Language Recognition). Gerador descendente multilinguagem, com antecipação adaptativa. [antlr.org](https://www.antlr.org)
- BISON. Manual do projeto GNU (GNU's Not Unix), com a análise ascendente e os conflitos. [gnu.org/software/bison](https://www.gnu.org/software/bison)
- GOOGLE COLAB. Ambiente de execução no navegador, para rodar o programa da unidade. [colab.research.google.com](https://colab.research.google.com)
- Programa de apoio, que calcula First, Follow, a tabela e a simulação com pilha, acompanha o material da unidade.
