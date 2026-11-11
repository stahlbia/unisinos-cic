# Aula 01 — Introdução

> Ciência da Computação · Unisinos · Compiladores
>
> Apresentação da disciplina e o mundo dos tradutores
>
> Prof. Alex Roehrs — <alexr@unisinos.br>

Tópicos: tradutores no dia a dia · fases da tradução · como vamos trabalhar.

## Para começar

### Dezenas de tradutores usados hoje, sem perceber

- **Abriu o navegador:** o JavaScript da página foi analisado, otimizado e traduzido para código de máquina em milissegundos, a cada carregamento.
- **Abriu a IDE:** o autocompletar, o realce de sintaxe e o "renomear variável" rodam sobre uma árvore sintática construída a cada tecla.
- **Consultou um banco:** todo `SELECT` é compilado: analisado, validado, otimizado e transformado num plano de execução.
- **Salvou um arquivo:** Markdown virou HTML (HyperText Markup Language), JSON (JavaScript Object Notation) virou objeto, o formatador reescreveu seu código: tradução em todo lugar.

Compiladores não são um tema restrito a quem projeta linguagens: são a infraestrutura invisível de todo software.

## 01 — A disciplina

Como vamos trabalhar: avaliação, cronograma, ferramentas e bibliografia.

### Competências da disciplina

- **Identificar as fases:** reconhecer o que cada etapa do processo de tradução faz e onde ela começa e termina.
- **Escolher a implementação:** comparar alternativas para cada fase considerando desempenho, uso de recursos e manutenibilidade.
- **Usar geradores:** trabalhar com geradores automáticos de analisadores em vez de escrever tudo manualmente.
- **Produzir tradutores:** construir tradutores aplicáveis a domínios variados: linters, DSLs, ferramentas de teste e análise.

### O semestre em uma página

#### Grau A: reconhecer o texto

1. Introdução
2. Formais + TGA
3. Léxica na mão
4. Flex
5. Top-down
6. LL(1)

Em seguida: entrega do TGA (Trabalho de Grau A) · revisão · prova do Grau A.

#### Grau B: entender e traduzir

1. Ascendente + TGB
2. Bison
3. Tradução dirigida
4. Semântica
5. Geração + futuro

Em seguida: entrega do TGB (Trabalho de Grau B) · revisão · prova do Grau B · devolutivas · prova do Grau C.

### Ferramentas do curso: gratuitas e no navegador

**Flex + Bison** — os geradores clássicos (lex e yacc)

- Padrão da indústria há décadas e a referência da ementa da disciplina.
- Rodam no Google Colab com uma linha de instalação: nada para instalar na sua máquina.
- Software livre, sem licença e sem limite.

**PLY (Python Lex-Yacc) e Lark** — a trilha Python, com a mesma rubrica

- Mesma lógica de lex e yacc, em Python puro: uma trilha equivalente para quem prefere Python.
- Zero compilação: o notebook roda direto.
- Os trabalhos aceitam as duas trilhas, com os mesmos critérios.

Requisito de máquina: nenhum. Tudo roda no Google Colab, apenas com navegador e conta Google. A instalação local é opcional: são ferramentas livres.

### No fim, você terá construído isto

```text
programa .txt  ->  seu léxico  ->  seu parser  ->  sua semântica  ->  tradução
na SUA linguagem   (TGA)           (TGB)           (TGB)              (TGB)
```

- **TGA · Grau A:** uma linguagem estilo C com declarações de `char`, `int` e `float`. Você especifica os tokens, escreve a gramática e entrega o analisador léxico rodando, com erros e número de linha. Enunciado no início do Grau A, entrega antes da prova.
- **TGB · Grau B:** a mesma linguagem cresce: `if`, `switch`, expressões e atribuições. Você entrega o parser completo, a verificação de tipos e uma tradução demonstrável. Enunciado no início do Grau B, entrega antes da prova.

### Bibliografia

| Autor | Título | Perfil |
| --- | --- | --- |
| Aho, Lam, Sethi e Ullman | Compiladores: princípios, técnicas e ferramentas | O livro do dragão. A referência canônica da área. É dele que saem os algoritmos de First, Follow e SLR (LR simples) que veremos. |
| Louden | Compiladores: princípios e práticas | O mais didático. Leitura mais leve, ótimo para acompanhar as aulas e revisar antes da prova. |
| Price e Toscani | Implementação de linguagens de programação | Em português, direto ao ponto. Compacto e claro, escrito por professoras brasileiras. Excelente para o TGA. |
| Cooper e Torczon | Engineering a compiler | Engenharia moderna. Visão contemporânea, forte em geração e otimização de código. |

Todos com acesso pelo catálogo da Biblioteca Unisinos (links no último slide e no cronograma). Três deles em e-book.

### Caso de impacto · Infraestrutura — LLVM

LLVM (Low Level Virtual Machine): o motor por trás de algumas linguagens.

#### Um back-end, muitas linguagens

- Swift, Rust, Julia, Clang (C/C++) e dezenas de outras compilam para a MESMA representação intermediária.
- Quem escreve uma linguagem nova não precisa gerar código para cada processador: entrega LLVM IR (representação intermediária) e ganha x86, ARM e mais.
- Projeto criado por Chris Lattner na universidade e hoje mantido por uma fundação, com uso industrial massivo.

#### A ideia que muda tudo: separar as pontas

```text
front-end (por linguagem)      representação      back-end (por máquina)

Swift   ─┐                                     ┌─ x86
Rust    ─┤                                     ├─ ARM
C / C++ ─┼──────────►  LLVM IR  ──────────────►├─ RISC-V
Julia   ─┘                                     └─ WebAssembly
```

Esta separação é o mapa da disciplina: o front-end ocupa a maior parte do percurso; o back-end, a etapa final.

### Caso de impacto · A web — TypeScript

TypeScript: um compilador que virou padrão de mercado.

```text
código .ts com tipos -> análise léxica -> análise sintática -> checagem de tipos -> código .js (roda no navegador)
```

- **É um transpilador:** traduz de uma linguagem de alto nível para OUTRA de alto nível; o alvo é JavaScript, não código de máquina.
- **O valor está na análise:** os tipos somem na saída; o que o compilador entrega é a VERIFICAÇÃO feita no caminho.
- **Erro que não chega ao usuário:** erro de tipo pego em milissegundos na sua IDE (ambiente integrado de desenvolvimento) é bug que não vira incidente em produção.

As três primeiras fases do TypeScript são as três primeiras do trabalho neste semestre.

### Caso de impacto · Sua IDE

O compilador que roda enquanto você digita.

- **Autocompletar:** para sugerir, a IDE precisa saber em que ponto da GRAMÁTICA você está e o TIPO do que veio antes.
- **Sublinhado vermelho:** erro de sintaxe aparece antes de você salvar: o parser roda a cada tecla, recuperando-se de erros.
- **Renomear variável:** não é buscar e substituir texto: é percorrer a árvore respeitando escopos (tema da análise semântica).
- **Formatar arquivo:** o formatador desmonta seu código em árvore e reimprime a partir dela; por isso nunca quebra o programa.

Consequência de carreira: quem entende análise sintática consegue escrever ferramenta de desenvolvedor, o tipo de software que outros desenvolvedores usam.

### Onde mais existe um tradutor escondido

| Área | Tradução |
| --- | --- |
| SQL (Structured Query Language) | consulta compilada em plano de execução otimizado |
| Markdown e LaTeX | texto marcado traduzido para HTML ou PDF (Portable Document Format) |
| Expressões regulares | seu padrão vira um autômato antes de rodar |
| Planilhas | cada fórmula é analisada, montada em árvore e avaliada |
| Protocolos e formatos | JSON, YAML (YAML Ain't Markup Language) e Protobuf têm parsers de verdade |
| Ferramentas de build | Makefile e pipelines de CI (integração contínua) são linguagens interpretadas |

Regra prática: se alguém escreve num formato e o computador precisa ENTENDER, tem um tradutor no meio.

### Evolução

| Ano | Marco | Descrição |
| --- | --- | --- |
| 1952 | Grace Hopper e o A-0 | a primeira ideia de tradutor automático: programar com palavras em vez de números de máquina |
| 1957 | Fortran | o primeiro compilador completo, liderado por John Backus na IBM. Levou 18 pessoas-ano |
| 1960s | Teoria alcança a prática | gramáticas de Chomsky, BNF (forma de Backus-Naur) e os algoritmos de análise que usamos até hoje |
| 1975 | lex e yacc | nos Bell Labs, geradores automáticos transformam meses de trabalho em um arquivo de regras |
| 2003 | LLVM | a arquitetura modular que hoje sustenta Swift, Rust, Julia e Clang |
| hoje | Compiladores em toda parte | navegadores, GPUs (unidades de processamento gráfico), bancos de dados, IA (inteligência artificial): tradução virou commodity de infraestrutura |

### Caso de impacto · Brasil — Lua

Lua: uma linguagem brasileira rodando no mundo todo. Criada em 1993 no Tecgraf, PUC-Rio.

- Nasceu de uma necessidade real: configurar aplicações da indústria petrolífera.
- Licença MIT, software livre, mantida hoje pelo LabLua na PUC-Rio.
- Interpretador escrito em C padrão, pequeno o bastante para caber em qualquer lugar.

#### Onde ela roda

- **Jogos:** a principal linguagem de script de jogos: World of Warcraft, Angry Birds e muitos outros.
- **Sistemas embarcados:** do middleware Ginga da TV digital brasileira a microprocessadores ARM.
- **Aplicações profissionais:** Adobe Photoshop Lightroom usa Lua para estender funcionalidades.

Feita por professores e alunos. O conteúdo desta disciplina é o que eles usaram.

## 02 — O que é um tradutor

Categorias, definições e a distinção mais confundida entre elas: definição · compilador × interpretador · transpilador · montador.

### A definição oficial: tradutor

> Um programa que recebe como entrada um programa escrito em uma linguagem (a **linguagem fonte**) e produz como saída um programa **equivalente** em outra linguagem (a **linguagem alvo**).

```text
programa fonte -> TRADUTOR -> programa alvo
                           -> + mensagens de erro
```

A palavra que carrega tudo: EQUIVALENTE. Traduzir sem preservar o significado do programa não é traduzir: é corromper o programa.

### Quatro famílias: mesmo princípio

| Categoria | Entrada | Saída | Exemplos | Característica |
| --- | --- | --- | --- | --- |
| Compilador | alto nível | código de máquina | gcc, clang, javac | traduz TUDO antes de executar |
| Interpretador | alto nível | execução direta | Python, Ruby | analisa e executa comando a comando |
| Transpilador | alto nível | outro alto nível | TypeScript, Babel | a saída ainda é legível por humanos |
| Montador | assembly | código objeto | as, nasm | quase um para um com a máquina |

As quatro fazem as MESMAS análises. Muda o que sai no fim da linha de produção.

### Java é compilado ou interpretado? Ambos

```text
Programa.java -> javac -> bytecode .class -> JVM -> JIT
(você escreve)  (compilador)  (portável)   (interpreta) (compila em tempo real)
```

- **Compila uma vez:** o `.java` vira bytecode: análise léxica, sintática e semântica completas acontecem AQUI.
- **Interpreta em qualquer lugar:** a JVM (máquina virtual Java) executa o mesmo bytecode em Windows, Linux ou Mac: é a portabilidade do "escreva uma vez".
- **E compila de novo, quente:** o JIT (just-in-time) observa quais trechos rodam muito e os compila para código nativo durante a execução.

Compilar e interpretar não são times rivais: são estratégias que os sistemas reais combinam.

### O que faz um tradutor ser BOM

Critérios da ementa:

- **Correção:** traduz preservando o significado, sempre. É inegociável: um compilador errado é pior que nenhum.
- **Desempenho:** duas velocidades importam: o tempo de compilar e a qualidade do código gerado.
- **Uso de recursos:** compilar um projeto grande não pode exigir recursos desproporcionais.
- **Bons diagnósticos:** erro com linha, coluna e mensagem clara é decisivo. Compare-se o gcc antigo com Rust ou Elm.
- **Manutenibilidade:** linguagens evoluem: o compilador precisa ser fácil de estender, e é por isso que usamos geradores.
- **Portabilidade:** separar front-end de back-end (a estratégia do LLVM) para não reescrever tudo a cada alvo.

Mensagem de erro com número da linha é um requisito fundamental.

## 03 — A linha de produção

As fases da tradução: o que cada uma recebe, faz e entrega. Léxica · sintática · semântica · geração · otimização.

### As fases do processo de tradução

Diagrama principal de todo o processo:

```text
fonte -> léxica -> sintática -> semântica -> geração -> alvo
```

| Fase | O que faz |
| --- | --- |
| Léxica | agrupa caracteres em TOKENS |
| Sintática | monta a ÁRVORE da estrutura |
| Semântica | confere SENTIDO: tipos e escopos |
| Geração | produz o CÓDIGO alvo |

### O que cada fase enxerga em `soma = a + b * 2;`

1. **Análise léxica** — texto vira sequência de tokens; espaços e comentários somem:

   ```text
   ID(soma) ATRIB ID(a) MAIS ID(b) MULT NUM(2) PV
   ```

2. **Análise sintática** — a árvore já respeita precedência: multiplicação abaixo da soma:

   ```text
   atribuicao( soma , soma( a , produto( b , 2 ) ) )
   ```

3. **Análise semântica** — a árvore ganha tipos e a tabela de símbolos é consultada:

   ```text
   soma, a, b declaradas?  tipos compatíveis?  int × int = int
   ```

4. **Geração de código** — código de três endereços: um operador por instrução:

   ```text
   t1 = b * 2 ;  t2 = a + t1 ;  soma = t2
   ```

### Fase 1 — Análise léxica: de caracteres a tokens

Entrada (texto puro): `int contador = 0 ;` — para o computador, apenas 20 caracteres em sequência.

Saída (tokens):

```text
TIPO(int)  ID(contador)  ATRIB  NUM(0)  PV
```

Cada token tem um TIPO e um lexema (o texto original).

- **Descarta o que não importa:** espaços, quebras de linha e comentários não chegam à próxima fase.
- **Alimenta a tabela de símbolos:** cada identificador novo é registrado com seu nome.
- **Pega o primeiro tipo de erro:** caractere inválido, string sem fechar, número mal formado.

### Fase 2 — Análise sintática: dos tokens à árvore

A árvore de `a + b * 2`:

```text
    +
   / \
  a   *
     / \
    b   2
```

A multiplicação fica ABAIXO: a árvore já carrega a precedência.

- **A gramática manda:** as regras da linguagem (o que é comando, o que é expressão) viram uma gramática livre de contexto.
- **Dois caminhos:** descendente constrói a árvore de cima para baixo; ascendente monta de baixo para cima.
- **Erros de estrutura:** ponto e vírgula faltando, parêntese não fechado, comando fora de lugar.

É a fase mais longa.

### Fase 3 — Análise semântica: está escrito certo, mas faz sentido?

Sintaticamente PERFEITO, semanticamente errado:

```c
int x;
x = y + 1;        <- y nunca foi declarada
int x;            <- x declarada duas vezes
x = "texto";      <- string em variavel int
soma(1, 2, 3);    <- soma espera 2 argumentos
```

- **Tabela de símbolos:** quem foi declarado, com que tipo e em que escopo: a memória do compilador.
- **Verificação de tipos:** a operação faz sentido para esses tipos? Cabe conversão automática?
- **Escopos:** a mesma palavra pode ser variáveis diferentes em blocos diferentes.

É aqui que o compilador vira o revisor mais implacável.

### Fases 4 e 5 — Geração e otimização: o back-end entra em cena

**Código intermediário** — nem alto nível, nem máquina: uma forma simples de manipular.

```text
t1 = b * 2
t2 = a + t1
soma = t2
```

**Otimização** — mesmo significado, menos trabalho:

- **Constantes:** `2 * 8` vira `16` na compilação.
- **Código morto:** o que ninguém usa é apagado.
- **Subexpressões:** calcula `a + b` uma vez só.

**Código alvo** — agora sim: registradores e instruções reais.

```asm
mov  r1, b
imul r1, 2
add  r1, a
mov  soma, r1
```

### Front-end e back-end: a arquitetura do LLVM explicada

| FRONT-END — depende da LINGUAGEM fonte | BACK-END — depende da MÁQUINA alvo |
| --- | --- |
| Análise léxica, sintática e semântica | Otimização e geração de código |
| Produz a representação intermediária | Consome a representação intermediária |
| Trocar de linguagem = trocar o front-end | Trocar de processador = trocar o back-end |
| É o foco principal desta disciplina | Visão geral ao final da disciplina |

A conta que explica o LLVM: com M linguagens e N máquinas, sem a divisão você escreve M × N compiladores; com ela, escreve M + N.

### Duas estruturas que atravessam o compilador inteiro

**Tabela de símbolos** — a memória do compilador:

- A léxica insere cada identificador novo.
- A sintática consulta enquanto monta a árvore.
- A semântica guarda tipo e escopo.
- A geração usa para saber onde a variável vive na memória.

**Tratamento de erros** — cada fase erra do seu jeito:

- Léxico: caractere inválido, string sem fechar.
- Sintático: estrutura fora das regras da gramática.
- Semântico: não declarado, tipo incompatível.
- Bom compilador não para no primeiro erro: ele se recupera e reporta vários.

Nos trabalhos, as duas são requisito: tabela de símbolos funcionando e erro com número da linha.

## 04 — Atividade prática

Uma atividade em grupo e os encaminhamentos da semana: atividade das fases · quiz · missão.

### Atividade em grupo (30 min): onde este programa falha? E em qual fase?

```c
// programa.c
1  int main() {
2    int total;
3    float media;
4    total = 10 + 5;
5    media = total / 2;
6    resultado = media * 2;
7    int total;
8    printf("fim" ;
9    char c = 'ab#';
10   return 0;
11 }
```

Em dupla, para cada problema:

- Em que LINHA está?
- Qual FASE do compilador vai detectá-lo: léxica, sintática ou semântica?
- Que mensagem de erro VOCÊ escreveria para ajudar quem programou?
- Bônus: há algum problema que NENHUMA fase pega, mas que vai dar resultado errado ao executar?

### Competências de quem domina compiladores

- **Ferramentas de desenvolvedor:** formatadores, analisadores estáticos, migradores automáticos de código.
- **Linguagens de domínio (DSL):** regras de negócio, consultas, configuração: empresas criam linguagens próprias.
- **Desempenho de verdade:** entender o que o compilador faz com o código é o que distingue otimização fundamentada de tentativa e erro.
- **Fundamento sólido:** árvores, autômatos, gramáticas e tabelas: a base de parsers, interpretadores e análise de dados.

Ao final da disciplina, o estudante terá construído um tradutor completo, do texto ao código: um projeto de portfólio.

### Linguagens recentes, decisões de compilador

| Linguagem | Recurso | Decisão |
| --- | --- | --- |
| Rust | borrow checker (sem garbage collector) | o compilador PROVA, antes de rodar, que seu programa não tem certos erros de memória. A análise semântica levada ao extremo |
| Go | compilação veloz | obsessão por compilar rápido: gramática simples e poucas dependências para o build ser quase instantâneo |
| Zig | comptime | código que roda em tempo de compilação, gerando outro código: metaprogramação sem macros mágicas |
| Mojo | MLIR (Multi-Level IR) | sintaxe de Python com compilação para acelerador via MLIR, mirando cargas de IA |

Toda linguagem nova é, no fundo, um conjunto de decisões sobre o que o compilador deve garantir e a que custo.

### A IA escreve código. Para que estudar compiladores?

- **As ferramentas de IA usam compiladores:** assistentes de código navegam ÁRVORES sintáticas para entender o seu projeto. Editores modernos usam tree-sitter, um parser incremental, a cada tecla.
- **Quem valida é quem entende:** código gerado precisa compilar, passar em tipos e testes. O compilador é o juiz automático, e você é quem lê o veredito.
- **O raciocínio não se terceiriza:** gramática, árvore, escopo e tipos são o vocabulário para conversar sobre código, com humanos e com máquinas.

Nesta disciplina, IA é ferramenta com auditoria: pode usar nos trabalhos, desde que declare no relatório e se saiba explicar na apresentação.

### Vocabulário

| Termo | Definição |
| --- | --- |
| Token | unidade léxica com tipo e valor |
| Lexema | o texto original que virou o token |
| Padrão | a regra que descreve um token |
| Gramática | as regras de formação da linguagem |
| Derivação | aplicar regras até chegar na cadeia |
| Árvore sintática | a estrutura hierárquica do programa |
| Ambiguidade | duas árvores para a mesma cadeia |
| Tabela de símbolos | o que foi declarado, com tipo e escopo |
| Atributo | informação anexada a um nó da árvore |
| Escopo | onde um nome é visível |
| Código intermediário | forma simples entre fonte e alvo |
| Front-end e back-end | análise (linguagem) e síntese (máquina) |

### Quiz relâmpago

1. **O compilador acusa: variável 'x' não declarada. Qual fase detectou?**
   Semântica: a sintaxe estava perfeita, faltou o sentido.
2. **TypeScript gera JavaScript. Que categoria de tradutor é esse?**
   Transpilador: de alto nível para alto nível.
3. **Por que separar front-end de back-end vale a pena?**
   M linguagens + N máquinas viram M+N peças, e não M×N compiladores.

### Fechando: o que fica deste encontro

1. Tradutores estão em todo lugar: navegador, IDE, banco de dados, planilha. Compilador é infraestrutura, não curiosidade.
2. Tradutor recebe um programa e produz um EQUIVALENTE em outra linguagem, mais as mensagens de erro.
3. Quatro famílias: compilador, interpretador, transpilador e montador. Todas fazem as mesmas análises.
4. A linha de produção tem cinco fases: léxica, sintática, semântica, geração e otimização.
5. Front-end depende da linguagem, back-end depende da máquina. Esta disciplina vive no front-end.

## Referências desta aula

### Livros (Biblioteca)

- AHO, A. V.; LAM, M. S.; SETHI, R.; ULLMAN, J. D. *Compiladores: princípios, técnicas e ferramentas*. 2. ed. Pearson, 2008. (cap. 1: a estrutura de um compilador) · [E-book na Biblioteca Unisinos](https://biblioteca.asav.org.br/acervo/5086254)
- LOUDEN, K. C. *Compiladores: princípios e práticas*. Cengage, 2004. (cap. 1: introdução) · [E-book na Biblioteca Unisinos](https://biblioteca.asav.org.br/acervo/5105260)
- PRICE, A. M. A.; TOSCANI, S. S. *Implementação de linguagens de programação: compiladores*. 3. ed. Bookman, 2008. · [Biblioteca Unisinos](https://biblioteca.asav.org.br/acervo/480632)
- COOPER, K. D.; TORCZON, L. *Engineering a compiler*. Morgan Kaufmann, 2004. · [E-book na Biblioteca (EBSCO)](https://research.ebsco.com/linkprocessor/plink?id=57780613-0fa5-32f1-a1fa097e0e20e37f)

### Ferramentas e fontes

- LLVM PROJECT. The LLVM compiler infrastructure. · [llvm.org](https://llvm.org)
- LUA.ORG. About Lua: história, licença e usos (Tecgraf/PUC-Rio, 1993). · [lua.org/about.html](https://www.lua.org/about.html)
- TREE-SITTER. Parser incremental usado em editores modernos. · [tree-sitter.github.io](https://tree-sitter.github.io)
- MICROSOFT. TypeScript: documentação oficial do compilador. · [typescriptlang.org/docs](https://www.typescriptlang.org/docs)
- Ferramentas do curso: Flex ([github.com/westes/flex](https://github.com/westes/flex)) e Bison ([gnu.org/software/bison](https://www.gnu.org/software/bison)), ambas software livre.
- Trilha Python: PLY ([ply.readthedocs.io](https://ply.readthedocs.io)) e Lark ([lark-parser.readthedocs.io](https://lark-parser.readthedocs.io)).
- Material da disciplina no Moodle · dúvidas: <alexr@unisinos.br>
