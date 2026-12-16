# Aula 05 — Análise sintática descendente

> Ciência da Computação · Compiladores
>
> Análise sintática: dos tokens à árvore — como o analisador descobre a estrutura
>
> Da sequência plana de tokens à árvore de derivação

Tópicos: derivações · árvores · ambiguidade · preditivo.

## Conhecimentos prévios

### O que a análise léxica estabeleceu

Três resultados da etapa anterior sustentam o que segue.

- 🧱 **Tokens prontos:** o analisador léxico já funciona e produz tokens com a linha de origem. Cada token é uma peça válida, como `TIPO(int)` ou `ID(a)`.
- 📐 **Gramáticas:** as gramáticas livres de contexto descrevem a estrutura da linguagem. Cada produção `A → corpo` diz como um símbolo se expande.
- 🔍 **Limite do léxico:** o léxico valida cada peça, mas não verifica a ordem delas. Ele não sabe conferir parênteses balanceados nem blocos aninhados.

---

- Os tokens estão prontos, mas falta verificar se a ordem deles faz sentido.
- Este estudo trata da estrutura: derivar, montar a árvore e preparar a gramática. É aqui que o parser entra!

❓ **A pergunta central:** como provar que uma cadeia de tokens pertence à linguagem?

### Agenda: o percurso deste estudo

1. 🎯 **O papel do analisador sintático** — de sequência plana a árvore, com erros de estrutura.
2. 🌳 **Derivações e árvores** — o que é derivar, para que serve e como desenhar a árvore.
3. ⚠ **Ambiguidade** — quando a gramática deixa dúvida, e por que isso é grave.
4. 🔀 **Análise descendente** — como um programa encontra a derivação sozinho.
5. 🔧 **Preparando a gramática** — dois ajustes para a gramática virar programa.

O percurso vai da prova no papel ao analisador executável.

## 01 — O papel do analisador sintático

O segundo filtro do compilador: agora a ordem dos tokens importa. Entrada e saída · gramática · erros sintáticos.

### Segunda fase: quem verifica a estrutura

```text
📄 fonte -> 🔤 léxica -> 🌳 sintática -> 🧠 semântica -> ⚙ geração -> 🎯 alvo
            ✓ já visto    ● hoje         a seguir        a seguir     a seguir
```

O percurso até aqui: o panorama do compilador, as gramáticas e a análise léxica, manual e com o gerador; agora, a estrutura.

#### 📥 O que entra

- Da instrução `int a, b;` o léxico produziu: `TIPO(int) ID(a) VIRG ID(b) PV`.
- Uma sequência plana de tokens, sem hierarquia alguma.
- Cada peça é válida; falta saber se elas se encaixam.

#### 📤 O que sai

- Uma árvore: a entrada `int a, b;` vira o desenho abaixo — a Decl (declaração) contém o Tipo (int), a Lista de nomes (a , b) e o `;` final.
- Ou um erro sintático com a linha de origem.

```text
          Decl
       /   |    \
   Tipo  Lista   ;
         / | \
       id  ,  id
```

---

- O analisador sintático, também chamado *parser*, é quem responde se a montagem está correta.
- A árvore produzida é a entrada da próxima fase, a análise semântica.

### Tokens válidos, montagem inválida

| Entrada | Problema | Tipo |
| --- | --- | --- |
| `int a b;` | faltou a vírgula entre os identificadores | erro SINTÁTICO |
| `int , a;` | vírgula antes do primeiro identificador | erro SINTÁTICO |
| `a int;` | identificador onde deveria vir o tipo | erro SINTÁTICO |
| `int a` | faltou o ponto e vírgula do fim | erro SINTÁTICO |

#### 🔎 O que há de comum nos quatro casos

- Em todos, os tokens individuais são perfeitos: o léxico os aceita sem reclamar.
- O que está errado é a sequência, e somente a gramática detecta esse tipo de falha.

---

- Como em português: em "gato o subiu telhado no", todas as palavras existem, mas a frase não faz sentido.
- Erro léxico é peça inválida; erro sintático é peça válida no lugar errado.

## 02 — Derivações e árvores

O que é derivar, para que serve e como a árvore nasce disso. A gramática · derivação · árvore · vocabulário.

### Um exemplo único acompanha toda a apresentação

Daqui em diante, quase tudo gira em torno de um só exemplo: as expressões aritméticas, como `2 + 3 * 4`.

#### 🎯 O exemplo de trabalho

- `id + id * id`
- `id` é o token que o léxico entrega para qualquer nome ou número: `a + b * c` e `2 + 3 * 4` têm essa mesma forma.
- A frase foi escolhida por ter soma e multiplicação juntas: obriga a decidir quem calcula primeiro.

#### 🤔 Por que expressões?

- Cabem em três regras, pequenas o bastante para o quadro.
- E são ricas o bastante para mostrar precedência, recursividade e ambiguidade.
- É o exemplo clássico de todos os livros de compiladores.

O caminho do exemplo nesta apresentação:

```text
1 · gramática -> 2 · derivação -> 3 · árvore -> 4 · ambiguidade -> 5 · parser
```

A ordem importa: a gramática vem primeiro e define todas as frases válidas; `id + id * id` é uma delas, tomada como exemplo.

### A gramática de expressões, presente em todo o percurso

A seta `->` significa "é formado por": `E -> E + T | T` lê-se "um E é formado por E + T, ou por um T".

Gramática de expressões (convém memorizá-la!):

```text
E -> E + T  |  T
T -> T * F  |  F
F -> ( E )  |  id
```

#### 🗣 A mesma gramática, lida em português

- **E:** uma expressão é uma soma de partes, ou um termo sozinho.
- **T:** um termo é um produto de partes, ou um fator sozinho.
- **F:** um fator é um nome, ou uma expressão entre parênteses.

#### 💡 Por que três níveis?

- E cuida da soma, T da multiplicação e F dos átomos.
- O que está mais fundo é calculado primeiro: a precedência já vem embutida.

#### 🗺 Onde ela reaparece

- Hoje: é a base de todos os exemplos de derivação e árvore.
- No próximo estudo: dela sai a tabela LL(1), que guia o parser sem chutes.
- Mais adiante: ela é escrita no Bison (gerador de analisadores do projeto GNU), que produz o parser.

---

- Uma única gramática serve de exemplo em todos os métodos de análise.
- LL significa *Left to right + Leftmost derivation*: lê da esquerda para a direita, derivando sempre o mais à esquerda; o 1 é olhar um token à frente.

### Recursividade: a regra que menciona a si mesma

Repare: a produção `E -> E + T` define E usando o próprio E. Isso é proposital.

```text
E
└─ E + id
   └─ E + id
      └─ id + id
```

Uma expressão pode conter outra expressão, que contém outra... caixas dentro de caixas!

- 🎁 **Para que serve:** com três regras, descrevem-se infinitas expressões: `id`, `id + id`, `id + id + id`... Sem recursividade, seria preciso uma regra para cada tamanho, o que é impossível.
- 🛑 **Como a recursão para:** toda regra recursiva tem uma saída sem recursão: `E -> T`, e `F -> id`. É o caso base, o mesmo conceito das funções recursivas em programação.

---

- A recursividade é o que dá poder à gramática: poucas regras, infinitas frases.
- Ela reaparece no parser: funções que chamam funções, espelhando as regras.

### O que é uma derivação, e para que serve

Derivação é o passo a passo que parte do símbolo inicial E e, trocando um símbolo por vez, chega até a frase final.

- 🧾 **É uma prova:** se existe derivação, a frase pertence à linguagem. É como o passo a passo de uma conta: cada passo válido garante o resultado.
- 🌳 **Origem da árvore:** cada troca feita na derivação vira um galho da árvore. A árvore é a derivação desenhada.
- 🤖 **O trabalho do parser:** o parser é o programa que encontra a derivação sozinho. Entender a derivação no papel é entender o que o parser faz por dentro.

Derivar no papel = parser na prática.

- Duas setas diferentes: `->` define uma regra da gramática; `=>` registra um passo da derivação.
- Exemplo: a regra é `E -> E + T`; o passo é `E => E + T`, lido como "E deriva E + T".

### Derivar é substituir, um passo de cada vez

Objetivo: provar que a frase `id + id * id` pertence à linguagem, usando as regras da gramática de expressões.

| Passo | Cadeia | O que acontece |
| --- | --- | --- |
| 1 | `E` | começamos no símbolo inicial; vamos trocá-lo usando a regra `E -> E + T` |
| 2 | `E + T` | usamos `E -> E + T`; agora trocamos o E usando a outra opção, `E -> T` |
| 3 | `T + T` | o T da esquerda vira F (regra `T -> F`) e, em seguida, F vira id (regra `F -> id`) |
| 4 | `id + T` | restou o T da direita: usamos `T -> T * F` e, com `F -> id`, cada F vira um id |
| 5 | `id + id * id` | não sobrou nenhuma letra (E, T ou F) para trocar: chegamos à frase, e a prova está completa |

Trocamos UM símbolo por passo!

Para que serve: é esta prova que o parser fará sozinho, mais adiante, para aceitar ou recusar cada programa.

### Derivação à esquerda e à direita

Lembrete: `->` é a seta de regra, escrita com hífen e sinal de maior (leia →).

**À esquerda:** troca sempre o não terminal MAIS À ESQUERDA.

| # | Cadeia | Regra a aplicar |
| --- | --- | --- |
| 1 | E | E -> E + T |
| 2 | E + T | E -> T |
| 3 | T + T | T -> F |
| 4 | F + T | F -> id |
| 5 | id + T | T -> T \* F |
| 6 | id + T \* F | T -> F |
| 7 | id + F \* F | F -> id |
| 8 | id + id \* F | F -> id |
| ✓ | id + id \* id | fim: só terminais |

**À direita:** troca sempre o não terminal MAIS À DIREITA.

| # | Cadeia | Regra a aplicar |
| --- | --- | --- |
| 1 | E | E -> E + T |
| 2 | E + T | T -> T \* F |
| 3 | E + T \* F | F -> id |
| 4 | E + T \* id | T -> F |
| 5 | E + F \* id | F -> id |
| 6 | E + id \* id | E -> T |
| 7 | T + id \* id | T -> F |
| 8 | F + id \* id | F -> id |
| ✓ | id + id \* id | fim: só terminais |

As duas terminam na mesma frase!

- Quando a frase tem dois ou mais não terminais (E, T, F), é preciso combinar qual trocar primeiro.
- A análise descendente sempre troca o da esquerda; por isso basta dominar a derivação à esquerda, e a da direita fica como cultura.

### A árvore de derivação de id + id * id

Legenda: nós internos são não terminais (E expressão, T termo, F fator); as folhas são os terminais, que formam a frase.

```text
              E
           /  |  \
          E   +   T
          |     / | \
          T    T  *  F
          |    |     |
          F    F     id
          |    |
          id   id
```

O `*` está mais fundo: é avaliado primeiro.

- 🌱 **A raiz é o símbolo inicial:** toda árvore de derivação começa em E.
- 🔵 **Nós internos são não terminais:** cada um foi expandido por uma produção.
- 🍃 **Folhas são terminais:** lidas em ordem, formam a cadeia analisada.
- ⭐ **A forma carrega a precedência:** a multiplicação fica mais funda e é avaliada primeiro.

➡ Leia as folhas da esquerda para a direita: `id + id * id`.

Esta árvore é a entrada da próxima fase: a análise semântica caminha sobre ela.

### Vocabulário formal: quatro termos para usar com precisão

Lembrete das setas: `->` define uma regra; `=>` registra um passo de derivação, e lê-se "deriva".

| Termo | Definição | Exemplo |
| --- | --- | --- |
| 📄 Forma sentencial | uma frase ainda em construção: pode ter não terminais no meio | `E + T * F` |
| ✅ Sentença | a frase pronta: só terminais, nada mais a trocar | `id + id * id` |
| 📚 Linguagem gerada L(G) | todas as frases prontas que a gramática consegue gerar | `{ id, id+id, id*id, (id), ... }` |
| 🧭 Derivação | o passo a passo que leva do início até a frase pronta | `E => E+T => T+T => ...` |

Analisar é responder: a cadeia é uma sentença de L(G), e qual derivação a produziu?

## 03 — Ambiguidade

Quando a gramática admite duas árvores para a mesma cadeia. Duas árvores · else pendente · a cirurgia.

### Ambiguidade: duas árvores, dois resultados

⚠ Exemplo do que NÃO fazer: a conta `2 + 3 * 4` em uma gramática mal escrita, de um nível só.

Gramática ambígua, de um nível só:

```text
E -> E + E | E * E | num
```

```text
árvore A                         árvore B

    +                                *
   / \                              / \
  2   *                            +   4
     / \                          / \
    3   4                        2   3

2 + (3 * 4) = 14                 (2 + 3) * 4 = 20
✔ correto pela matemática        ✘ resposta diferente
```

#### 📖 Definição

- Uma gramática é ambígua quando alguma sentença tem duas árvores distintas.
- A prova é exibir as duas árvores, como acima.

#### ⚠ Por que o defeito é grave

- O mesmo programa daria 14 em um compilador e 20 em outro.
- O compilador precisa de um único resultado, sempre o mesmo.

### O else pendente: ambiguidade na vida real

A quem pertence este else? (A indentação engana o leitor!)

```c
if (a > 0)
    if (b > 0)
        x = 1;
else
    x = 2;
```

- ✅ **Interpretação 1: o else é do if de dentro.** É a regra do C, C++, Java, JavaScript e C#: vale o if mais próximo.
- ❌ **Interpretação 2: o else é do if de fora.** Nenhuma dessas linguagens adota: é o que a indentação sugere, e por isso induz ao erro.

#### Como as linguagens resolvem

- 📏 **Regra de desempate:** o else pertence ao if mais próximo ainda sem else.
- 🔧 **Reescrever a gramática:** separar comandos completos de comandos incompletos.
- 🧱 **Exigir delimitador:** Ada e Ruby exigem `end`, o shell exige `fi`, e no Python a indentação decide.

---

- Toda linguagem com if e else opcional enfrenta esse conflito.
- O próximo slide mostra a solução pela gramática.

### Desambiguando o if, com camadas

Legenda: `Cmd` abrevia comando; `CmdCompl` é o comando completo, que sempre tem else; `CmdIncompl` é o incompleto, sem algum else.

Gramática ambígua: o else pode ficar com qualquer um dos if, como no slide anterior.

```text
Cmd -> if E then Cmd  |  if E then Cmd else Cmd  |  outro
```

Gramática desambiguada, com comentários:

```text
Cmd -> CmdCompl | CmdIncompl

CmdCompl   -> if E then CmdCompl else CmdCompl
           |  outro    /* atribuicao, while etc.  */

CmdIncompl -> if E then Cmd   /* if sem o else    */
           |  if E then CmdCompl else CmdIncompl
              /* o else de fora existe, mas dentro */
              /* dele ha um if sem else: o comando */
              /* inteiro termina em aberto, ex.:   */
              /* if A then x=1 else if B then y=2  */
```

- 🏷 **"Completo" é só um rótulo:** não é regra da linguagem: if sem else continua válido, classificado como `CmdIncompl`.
- 🔒 **Entre then e else só cabe `CmdCompl`:** um if sem else nunca aparece ali, que é onde a dúvida nascia.
- ♻ **A linguagem gerada é a mesma:** nenhum programa deixou de ser aceito, e só uma árvore sobrou para cada um.

---

- A ideia: separar o comando em dois tipos, `CmdCompl` e `CmdIncompl`, e proibir o `CmdIncompl` entre then e else.
- É assim que as gramáticas de referência do C e do Java escrevem o if; no Bison, resolve-se com uma declaração de precedência.

### O exemplo do else, agora com uma interpretação só

Atenção: o programa é um só e compila normalmente (a indentação não muda nada); o que a gramática decide é a interpretação.

✔ Interpretação adotada · o else é do if de dentro:

```c
if (a > 0)
    if (b > 0)
        x = 1;
    else          /* par do if de dentro */
        x = 2;
```

✘ Interpretação descartada · o else é do if de fora:

```c
if (a > 0)
    if (b > 0)    /* if sem else:        */
        x = 1;    /* CmdIncompl!         */
else              /* nao existe arvore   */
    x = 2;        /* com esta leitura    */
```

#### 🔍 Por que a interpretação 2 não tem árvore

- Para o else pertencer ao if de fora, o if de dentro teria de ficar entre o then e o else.
- A gramática só aceita `CmdCompl` naquela posição, e um if sem else é `CmdIncompl`: esta interpretação não tem derivação.

---

- Sem regra externa e sem ajuste no parser: a forma da gramática resolve sozinha.
- Em C, C++, Java e C#, este código compila, mas sempre com a interpretação 1, ainda que a indentação sugira a outra.

A gramática força a interpretação certa!

## 04 — Análise descendente

Até aqui, derivamos no papel; agora, um programa precisa achar a derivação sozinho. A pergunta-chave · preditivo · em execução.

### Como um programa encontra a derivação

Nós derivamos olhando a cadeia inteira; o parser lê um token por vez e, a cada passo, precisa decidir qual produção aplicar.

```text
    E
   / \
  T   ?      a cada passo, qual produção escolher?
  |          (E expressão · T termo · ? por decidir)
  ?
```

- 🎲 **Opção 1 · Tentativa e erro:** tenta uma produção; se falhar, desmonta tudo e tenta outra. Como montar um quebra-cabeça no chute, peça por peça. Funciona, mas pode ficar muito lento.
- 🎯 **Opção 2 · Predição:** olha o próximo token e escolhe a produção certa, sem voltar atrás. Como montar o quebra-cabeça olhando a foto da caixa. É o caminho adotado pelos compiladores.

Prever é melhor que chutar! O método com predição chama-se **análise descendente preditiva**: desce da raiz para as folhas, prevendo cada passo.

### Por que a predição vence a tentativa e erro

Os dois métodos chegam à mesma árvore; a diferença está no custo e na qualidade do erro.

| Aspecto | 🎲 Tentativa e erro | 🎯 Predição |
| --- | --- | --- |
| ⏱ velocidade | pode ficar muito lenta | sempre rápida: um passo por token |
| 🎟 leitura | relê o mesmo token muitas vezes | lê cada token uma única vez |
| ✉ mensagem de erro | não sabe dizer o que era esperado | sabe exatamente o que esperava |

#### 💰 O preço da predição

- A gramática precisa colaborar: sem ambiguidade e sem duas armadilhas que veremos adiante.
- Preparar a gramática é o assunto da última parte deste estudo.

Nenhum compilador profissional usa tentativa e erro: todos preveem, de uma forma ou de outra.

### A receita: uma função para cada letra da gramática

A boa notícia: a gramática já é quase um programa. A tradução segue as quatro regras numeradas abaixo.

A gramática (exemplo com declarações):

```text
Decl -> Tipo Lista ';'
Tipo -> 'int' | 'float' | 'char'
```

Vira este código, quase palavra por palavra:

```c
/* tokenAtual: o token corrente, do lexico     */
/* assumeTipo(x): confere se tokenAtual e do   */
/*   tipo x e avanca para o proximo token      */
void Decl() {
    Tipo();          /* nao terminal: funcao   */
    Lista();         /* nao terminal: funcao   */
    assumeTipo(PV);  /* terminal: confere ';'  */
}
void Tipo() {  /* escolhe olhando tokenAtual   */
  if      (tokenAtual == INT)   assumeTipo(INT);
  else if (tokenAtual == FLOAT) assumeTipo(FLOAT);
  else if (tokenAtual == CHAR)  assumeTipo(CHAR);
  else erro("esperava um tipo");
}
```

1. **Cada letra vira uma função:** `Decl()`, `Tipo()`, `Lista()`: uma por não terminal.
2. **Cada terminal vira uma conferência:** `assumeTipo()` confere o token atual e avança.
3. **Cada `|` vira um `if`:** decidido pelo próximo token: é a predição.
4. **A recursão da gramática vira recursão de funções:** por isso o método se chama *descendente recursivo*.

🏭 **Quem trabalha assim:** o GCC (GNU Compiler Collection) e o Clang (compilador de C e C++ do projeto LLVM) usam parsers assim.

Ler o código é ler a gramática: a correspondência é um para um.

### O parser inteiro em execução: a gramática de trabalho virou programa, e ele roda

`rd.py` · uma função por letra da gramática (cada função espelha uma regra!):

```python
def E(self):                # regra E -> T E'
    self.T()                # analisa um T
    self.El()               # depois, o resto E'

def El(self):               # E' -> + T E' | vazio
    if self.olha() == '+':  # espia o proximo token
        self.consome('+')   # confere o + e avanca
        self.T()            # analisa outro T
        self.El()           # e o resto, de novo

def F(self):                # F -> ( E ) | id
    if self.olha() == '(':  # abre parenteses?
        self.consome('(')   # confere o (
        self.E()            # expressao interna
        self.consome(')')   # confere o )
    elif self.olha() == 'id':
        self.consome('id')  # um nome: confere e sai
```

Saída real, verificada (o rastro indentado É a derivação!):

```text
### id + id * id
E -> T E'
  T -> F T'
    F -> id
    T' -> vazio  (proximo e '+')
  E' -> + T E'
    T -> F T'
      F -> id
      T' -> * F T'
        F -> id
        T' -> vazio
    E' -> vazio
ACEITA
```

- As letras E' e T' são auxiliares, criadas pelo ajuste explicado nos próximos slides.
- O código completo acompanha o material da unidade, pronto para executar.

## 05 — Preparando a gramática

A gramática de trabalho ainda não pode virar programa: faltam dois ajustes.

### Ajuste 1 — Recursão à esquerda: o laço infinito

O problema: `E -> E + T` é recursiva pela esquerda; escrita como função, E chamaria E imediatamente.

```c
E -> E + T | T   /* a opcao E + T e o problema */

void E() {
    E();      /* chama a si mesma  */
    ...       /* SEM consumir token */
}
```

🌀 **Recursão infinita:**

- A função empurra o problema para ela mesma, sem nunca ler a entrada.
- E chama E, que chama E: para sempre; o programa trava.

#### A solução: girar a recursão para a direita

Antes:

```text
E -> E + T | T
```

Depois:

```text
E  -> T E'
E' -> + T E' | vazio
```

🔍 **Como ler o depois:**

- E é um T seguido do resto, chamado E'.
- E' é o resto: um `+ T` e mais resto, ou vazio.
- O antigo `E -> T` não sumiu: é o caso em que E' escolhe vazio.
- E o `+` mora dentro de E': por isso E não é `T + E'`.

Conferindo com `id + id`: `E => T E' => id E' => id + T E' => id + id E' => id + id`. A linguagem aceita é a mesma.

### Ajuste 2 — Fatoração: quando duas regras começam iguais

Legenda: `Cmd` comando · `Cond` condição entre parênteses · `if Cond then Cmd` é o começo comum · `Resto` é o que difere.

O problema: duas alternativas com o mesmo início impedem a predição: o parser não sabe qual escolher.

```text
Cmd -> if Cond then Cmd
     | if Cond then Cmd else Cmd

/* vendo apenas 'if', qual usar? */
```

❓ **Predição impossível:**

- As duas produções começam de modo idêntico.
- Com um token à frente, não há como decidir: seria preciso chutar.

#### A solução: fatorar o começo comum

```text
Cmd   -> if Cond then Cmd Resto  /* comeco comum */
Resto -> else Cmd  /* veio o else...    */
      |  vazio     /* ...ou nao veio    */
```

A escolha é adiada até ver o else, ou não ver.

- Como na álgebra, o começo comum fica em evidência, e o que difere vai para `Resto`.
- `Cmd` é o mesmo comando dos slides do if, e `Cond` é a condição entre parênteses.

### Checklist antes de considerar a gramática pronta

1. **Todo não terminal deriva alguma cadeia** — um não terminal sem produção trava o parser.
2. **Não há recursão à esquerda** — o primeiro ajuste foi aplicado.
3. **Não há começo comum entre alternativas** — o segundo ajuste foi aplicado.
4. **A ambiguidade foi tratada** — cada sentença tem uma única árvore.
5. **Existe um símbolo inicial declarado** — e ele deriva o programa inteiro.

Os itens 2 e 3 são exigência do método descendente preditivo; os demais valem para qualquer método.

## 06 — Na prática e na sequência

Quem usa a análise descendente hoje, e o que vem no próximo estudo. Ferramentas · prévia.

### As ferramentas descendentes em uso na indústria

- 🧰 **ANTLR:** gera parser descendente recursivo em Java, C#, Python e Go, entre outras. 🌐 [antlr.org](https://www.antlr.org) · [lab.antlr.org](http://lab.antlr.org)
- ✍ **Parsers escritos à mão:** o Clang (compilador de C e C++ do projeto LLVM), o GCC (GNU Compiler Collection), o Roslyn (compilador de C# da Microsoft) e o compilador da linguagem Go usam descendente recursivo manual. A razão comum: qualidade das mensagens de erro.
- 🧩 **Combinadores de parser:** cada função representa um trecho de gramática, e as funções se compõem. Comuns em Haskell, Rust e Python.
- 📜 **PEG (parsing expression grammar):** gramáticas com escolha ordenada, sem ambiguidade por construção. Adotadas pelo próprio Python a partir da versão 3.9.

O descendente recursivo é a técnica mais antiga e continua a mais usada em compiladores profissionais.

### Prévia da próxima etapa: a mesma análise, com uma tabela de decisão

| ♻ O parser deste estudo | 🗂 O parser do próximo estudo |
| --- | --- |
| Uma função por não terminal, escrita à mão. | Uma tabela concentra todas as decisões: linha do não terminal, coluna do token. |
| A decisão de cada passo está espalhada pelos `if` de cada função. | A tabela é construída com dois conjuntos, First e Follow. |

Mesma análise, decisão organizada.

- A pergunta que fica: como saber qual produção escolher olhando um único token?
- A resposta é a tabela LL(1), construída passo a passo no próximo estudo.

### Verificação rápida: três perguntas de encerramento

1. **Uma derivação à esquerda e uma à direita produzem árvores diferentes?**
   → Não, se a gramática não for ambígua: muda a ordem das trocas, não o resultado.
   💡 Exemplo: as duas colunas do slide de derivações terminam em `id + id * id`, com a mesma árvore.
2. **Por que a recursão à esquerda quebra o analisador descendente recursivo?**
   → A função chama a si mesma sem consumir token: recursão infinita e estouro de pilha.
   💡 Exemplo: `E -> E + T` vira `E() { E(); ... }`: a primeira coisa que `E()` faz é chamar `E()` de novo.
3. **Duas produções começam com o mesmo símbolo. Qual ajuste aplicar?**
   → Fatoração: põe o começo comum em evidência e adia a decisão.
   💡 Exemplo: o if com e sem else vira `Cmd -> if Cond then Cmd Resto`, com `Resto -> else Cmd | vazio`.

As três perguntas cobrem o núcleo do estudo: derivação, obstáculo e ajuste.

### Síntese: o que fica deste estudo

1. O parser recebe tokens e devolve uma árvore, ou um erro sintático com a linha.
2. Derivar é substituir: um símbolo por passo, até chegar à frase.
3. Ambiguidade é defeito grave: duas árvores significam dois resultados.
4. O parser encontra a derivação por predição: olha o próximo token e escolhe sem voltar atrás.
5. Antes de virar programa, a gramática recebe dois ajustes: girar a recursão à esquerda e fatorar os começos comuns.

Com a gramática preparada, o próximo passo é decidir sem retroceder: First, Follow e a tabela LL(1).

### Encerramento: atividades de fixação e continuidade

#### 📝 Para consolidar este estudo

- Refazer as derivações com outras cadeias da gramática de trabalho.
- Resolver o estudo de caso do material de exercício da unidade.
- Aplicar os dois ajustes até o procedimento tornar-se mecânico.

#### 📅 Para preparar a sequência

- Revisar operações sobre conjuntos: união, pertinência e vazio.
- O próximo estudo constrói First e Follow, que são conjuntos, e a tabela LL(1) sobre eles.
- Manter a gramática de trabalho memorizada.

---

- A sequência natural: com a gramática preparada, a tabela LL(1) decide cada passo sem retroceder.
- O critério de domínio: executar ajustes e derivações sem consulta.

## Referências

### 📚 Livros

- AHO, A. V.; LAM, M. S.; SETHI, R.; ULLMAN, J. D. *Compiladores: princípios, técnicas e ferramentas*. 2. edição. Pearson, 2008. Capítulos 4.1 a 4.4. [Biblioteca](https://biblioteca.asav.org.br/acervo/5086254)
- LOUDEN, K. C. *Compiladores: princípios e práticas*. Cengage, 2004. Capítulos 3 e 4. [Biblioteca](https://biblioteca.asav.org.br/acervo/5105260)
- PRICE, A. M. A.; TOSCANI, S. S. *Implementação de linguagens de programação*. 3. edição. Bookman, 2008. [Biblioteca](https://biblioteca.asav.org.br/acervo/480632)
- COOPER, K. D.; TORCZON, L. *Engineering a compiler*. Morgan Kaufmann, 2004. Capítulo 3. [EBSCO](https://research.ebsco.com/linkprocessor/plink?id=57780613-0fa5-32f1-a1fa097e0e20e37f)

### 🌐 Ferramentas, com endereço oficial

- AST EXPLORER. Visualiza a árvore sintática (AST, abstract syntax tree) de linguagens reais no navegador. [astexplorer.net](https://astexplorer.net)
- ANTLR LAB. Experimentação de gramáticas online, com a árvore desenhada. [lab.antlr.org](http://lab.antlr.org)
- ANTLR. Gerador descendente multilinguagem. [antlr.org](https://www.antlr.org)
- BISON. Manual oficial do projeto GNU. [gnu.org/software/bison](https://www.gnu.org/software/bison)
- GOOGLE COLAB. Ambiente de execução no navegador. [colab.research.google.com](https://colab.research.google.com)
- Códigos de apoio, com o analisador descendente em Python e materiais complementares, acompanham o material da unidade.
