# Aula 03 — Análise léxica manual

> Ciência da Computação · Unisinos · Compiladores
>
> Como a máquina lê o programa-fonte, caractere a caractere
>
> Análise léxica: primeira fase do processo de compilação

Tópicos: token, lexema e padrão · autômato · tabela de símbolos · erros léxicos.

## Abertura

### Quantas palavras reservadas cada linguagem define

Reconhecer esse conjunto é a primeira tarefa do analisador léxico, e o conjunto é pequeno mesmo em linguagens extensas.

| Linguagem | Versão atual | Ano | Palavras reservadas | Palavras contextuais |
| --- | --- | --- | --- | --- |
| Python | Python 3.14 | 2025 | 35 | 4 |
| JavaScript | ECMAScript 2026 | 2026 | 35 | 6 |
| Java | Java 25 | 2025 | 51 | 17 |
| C# | C# 14, sobre .NET 10 | 2025 | 77 | 54 |
| C++ | C++23 | 2024 | 97 | 6 |
| C | C23 | 2024 | 56 | 0 |
| Go | Go 1.27 | 2026 | 25 | 0 |
| Rust | Rust 1.97 | 2026 | 39 | 5 |

Um vocabulário fechado e de poucas dezenas de palavras é exatamente o que permite reconhecê-lo por tabela, e não por busca em lista.

JavaScript é padronizado sob o nome ECMAScript. Palavra contextual é reservada apenas em posições determinadas, o que exige informação além do léxico. As contagens seguem a especificação de cada linguagem, que evolui e deve ser consultada na versão vigente.

### Conhecimentos prévios: pressupostos desta unidade

- Expressões regulares (ER) descrevem tokens: três operadores bastam.
- ER convertem-se em autômatos, e autômatos em tabelas.
- Autômatos finitos determinísticos: estados, transições e estado de aceitação.

Esta unidade percorre o caminho manualmente: cabe ao estudante atuar como analisador léxico, lendo caractere a caractere; o gerador automático executa o mesmo procedimento em uma fração do tempo, uma vez compreendido o mecanismo.

### Plano de estudo

1. **Token, lexema e padrão** — três conceitos distintos, frequentemente confundidos.
2. **O autômato em ação** — tabela de transição preenchida passo a passo.
3. **Tabela de símbolos** — estrutura criada aqui e mantida até o fim da compilação.
4. **Erros léxicos** — detecção, relato e recuperação.
5. **Consolidação** — síntese dos conceitos e verificação da aprendizagem.

## 01 — O que faz o analisador léxico

A primeira triagem: de caracteres isolados a unidades com significado. Token · lexema · padrão · o que se descarta.

### Primeira fase da linha de produção

```text
código-fonte -> [análise léxica] -> análise sintática -> análise semântica -> geração de código -> código-alvo
```

#### 1 · Entrada

`int  soma, total ;`

Para a máquina, apenas uma sequência de caracteres: `'i','n','t',' ','s','o','m','a',',',...` — sem estrutura e sem significado.

#### 2 · O que o analisador faz

- Agrupa caracteres contíguos em lexemas.
- Classifica cada lexema segundo o padrão que ele satisfaz.
- Descarta espaços, tabulações e comentários.
- Registra cada identificador na tabela de símbolos.

#### 3 · Saída

```text
TIPO(int)  ID(soma)  VIRG  ID(total)  PV
```

5 tokens, cada um com tipo e lexema. Tabela de símbolos: soma, total.

Legenda dos tokens: TIPO = palavra reservada de tipo · ID = identificador · VIRG = vírgula · PV = ponto e vírgula.

O analisador léxico não avalia se o programa faz sentido: ele apenas agrupa caracteres em unidades nomeadas.

### Token, lexema e padrão: três conceitos distintos

| Conceito | O que é | Exemplo | Observação |
| --- | --- | --- | --- |
| PADRÃO | a regra que descreve a forma | `[a-zA-Z_][a-zA-Z0-9_]*` | é a expressão regular que se escreve |
| LEXEMA | o texto concreto encontrado | `soma` | os caracteres exatos que estavam no arquivo |
| TOKEN | a classificação devolvida | `ID(soma)` | tipo e lexema: a unidade consumida pelo analisador sintático |

#### Um padrão, muitos lexemas, um tipo de token

- Um único padrão reconhece muitos lexemas: `soma`, `total`, `_x2` e `contador` tornam-se tokens do tipo ID.
- Os lexemas `int`, `float` e `char` também correspondem ao padrão de identificador, porém devem ser classificados como TIPO; por essa razão as palavras reservadas antecedem o identificador na lista de regras.

### O léxico também decide o que descartar

- **Espaços e quebras de linha:** reconhecidos e descartados; em C, é indiferente escrever o programa em uma linha ou em vinte.
- **Comentários:** reconhecidos e descartados: o analisador sintático não toma conhecimento de que existiram.
- **A linha, contudo, é preservada:** o contador de linhas continua ativo, para que os erros das fases seguintes possam indicar sua localização.

Consequência prática: a regra que reconhece espaços não devolve token algum; o contador de linhas é o que permite localizar o erro.

## 02 — O autômato em ação

Da classe de caracteres à tabela de transição, construída passo a passo em aula. Classes · tabela · simulação.

### O gerador converte a expressão em tabela

A expressão regular não é executável, e a conversão até a tabela é inteiramente mecânica.

| Etapa | Artefato | Características |
| --- | --- | --- |
| 1 · Expressão regular | `(a\|b)*abb` | É a notação escrita na especificação. Legível para a pessoa, não executável pela máquina. |
| 2 · Autômato intermediário | AFN e AFD | O gerador constrói um autômato finito não determinístico (AFN) e o converte em determinístico (AFD). A etapa é automática e invisível para quem programa. |
| 3 · Tabela de transição | estado × classe | É o artefato executável: uma matriz consultada em laço. É também o artefato construído manualmente nesta unidade. |

- **Thompson** é o algoritmo que constrói o autômato não determinístico a partir da expressão regular, ou seja, leva do quadro 1 para o quadro 2 acima.
- **Subconjuntos** é o algoritmo que converte esse autômato não determinístico no autômato determinístico equivalente.
- **Minimização** é o algoritmo que reduz o autômato determinístico ao menor número de estados possível, do qual a tabela é extraída.
- As três são executadas automaticamente dentro do gerador, e o detalhamento de cada uma está em MENEZES (2011), indicado nas referências.

O artefato construído manualmente é o do quadro 3, porque é ele que revela por que um lexema é classificado de um modo e não de outro.

### Da expressão regular à tabela, passo a passo

Os quatro passos são executados sempre nesta ordem, da regra escrita até a tabela consultada em execução.

1. **Escrever a expressão regular** — o padrão que define o token, exatamente como irá para o arquivo de especificação.
2. **Agrupar os caracteres em classes** — letra, dígito, sublinhado e outro: a tabela terá uma coluna por classe.
3. **Desenhar o autômato** — um estado por situação de leitura, com as transições rotuladas pelas classes.
4. **Transcrever para a tabela** — cada aresta do diagrama corresponde a uma célula, e o laço de execução apenas consulta a matriz.

### O detalhamento de cada passo

#### Passo 1 · expressão regular

`[a-zA-Z_][a-zA-Z0-9_]*`

#### Passo 2 · classes de caracteres

letra · dígito · `_` · outro

#### Passo 3 · o autômato

```text
                 letra ou _             letra · dígito · _
início -> (q0) -------------> ((q1)) <----------------------+
                                 |__________________________|
```

- **q0:** estado inicial: aguarda o primeiro caractere do lexema.
- **q1 (aceitação):** dentro do identificador: continua acumulando caracteres.
- **fim:** o lexema terminou: devolve o token e retorna a q0.

#### Passo 4 · a tabela de transição

| estado | letra | dígito | `_` | outro |
| --- | --- | --- | --- | --- |
| q0 | q1 | erro | q1 | erro |
| q1 \* | q1 | q1 | q1 | fim |
| fim | - | - | - | q0 |

\* estado de aceitação.

O analisador léxico é um laço que lê um caractere, consulta a tabela, muda de estado e repete.

### Passo a passo da análise de `int x2;`

| # | Estado | Lê | Classe | Vai para | Efeito |
| --- | --- | --- | --- | --- | --- |
| 1 | q0 | `i` | letra | q1 | início da formação do lexema |
| 2 | q1 | `n` | letra | q1 | acumula: 'in' |
| 3 | q1 | `t` | letra | q1 | acumula: 'int' |
| 4 | q1 | `' '` | outro | fim | devolve o lexema 'int' |
| 5 | - | - | - | - | 'int' é palavra reservada: token TIPO(int) |
| 6 | q0 | `x` | letra | q1 | novo lexema |
| 7 | q1 | `2` | dígito | q1 | acumula: 'x2' (dígito no interior é permitido) |
| 8 | q1 | `';'` | outro | fim | devolve 'x2': não é reservada, token ID(x2) |
| 9 | q0 | `';'` | outro | - | regra própria do símbolo: token PV |

Resultado: `TIPO(int)  ID(x2)  PV` — três tokens em nove passos.

### Como reconhecer todos os tokens ao mesmo tempo

- **Identificadores e reservadas:** um único autômato; ao encerrar o lexema, consulta-se a lista de palavras reservadas para decidir o tipo.
- **Números:** dígitos; um ponto seguido de novos dígitos caracteriza um real, e o ponto sem dígito subsequente constitui erro.
- **Símbolos e pontuação:** cada símbolo tem sua regra; os operadores de dois caracteres exigem atenção, pois `==` deve ser testado antes de `=`.

#### As duas regras de desempate

1. **Maior casamento:** entre `int` e `intx`, vence o lexema mais longo: `intx` é um identificador.
2. **Ordem das regras:** se dois padrões casam com o mesmo tamanho, vence o que aparece primeiro na especificação.

É por isso que, no Flex (Fast Lexical Analyzer Generator), as palavras reservadas são listadas antes do identificador. A ordem no arquivo é a ordem de prioridade.

### Números inteiros e reais: onde começa e onde termina

```text
           dígito            ponto           dígito
início -> (q0) ----> ((q1)) ------> (q2) ------> ((q3))
                     ^    |                      ^    |
                     |____| dígito               |____| dígito
```

- Círculo duplo = estado de aceitação.
- q1: fim aceito: inteiro.
- q2 não aceita: `3.` isolado não é número (parar aqui rejeita).
- q3: fim aceito: real.

Do início ao fim: quatro percursos completos.

| Entrada | Percurso, do estado inicial ao fim da cadeia | Estado final | Resultado |
| --- | --- | --- | --- |
| `42` | q0 --4--> q1 --2--> q1 --fim--> | q1 aceita | ACEITA como inteiro |
| `3.14` | q0 --3--> q1 --.--> q2 --1--> q3 --4--> q3 --fim--> | q3 aceita | ACEITA como real |
| `3.` | q0 --3--> q1 --.--> q2 --fim--> | q2 não aceita | REJEITA |
| `3.5.7` | q0 --3--> q1 --.--> q2 --5--> q3 --.--> sem transição | interrompido em q3 | REJEITA |

Duas causas distintas de rejeição: parar em estado que não aceita (caso `3.`) e não haver transição para o caractere lido (caso `3.5.7`).

### Por que o léxico é uma fase separada

- **Simplicidade:** a gramática do analisador sintático torna-se menor, pois opera sobre tokens e não sobre caracteres; sem o léxico, cada regra teria de tratar espaços e comentários.
- **Eficiência:** a leitura de caracteres é a operação mais frequente da compilação, e isolá-la permite otimizações de buffer e tabela sem afetar as demais fases.
- **Portabilidade:** acentos, codificação de arquivo e diferenças de fim de linha entre Windows e Unix ficam confinados a uma única fase.

Separar responsabilidades corresponde à mesma engenharia que orienta a divisão de um sistema em camadas.

## 03 — A tabela de símbolos

Estrutura em que os identificadores do programa passam a ser registrados. O que guarda · operações · exemplo.

### Tabela de símbolos: o registro dos identificadores

#### Conteúdo da estrutura

Uma linha por identificador encontrado no programa-fonte. Preenchida ao analisar:

```c
int soma, total;   float media;
```

| nome | tipo | linha | categoria |
| --- | --- | --- | --- |
| soma | int | 1 | variável |
| total | int | 1 | variável |
| media | float | 1 | variável |

O léxico insere o nome. O tipo e a categoria são preenchidos pelas fases seguintes.

#### Operações da estrutura

As três funções que a tabela oferece às fases do compilador:

- `inserir(nome)` — acionada quando um identificador ocorre pela primeira vez.
- `buscar(nome)` — consultada a cada uso, para verificar se o identificador foi declarado.
- `atualizar(nome, info)` — a análise semântica acrescenta tipo, escopo e endereço.

Implementação típica: tabela hash, em que as três operações acima custam tempo constante; programas extensos registram dezenas de milhares de símbolos.

Os nomes acima designam as operações da estrutura, e não trechos do programa-fonte; cada fase do compilador aciona a que necessita.

## 04 — Erros léxicos

Detecção, relato e recuperação no curso da análise. Tipos de erro · recuperação · mensagens.

### Quatro erros interceptados já na primeira fase

- **Caractere inválido** — o `@` não pertence ao alfabeto da linguagem:

  ```c
  int a@b;      // @ fora do alfabeto
  ```

- **Número mal formado** — dois pontos decimais não formam um número válido:

  ```c
  float x = 3.5.7;   // segundo ponto invalida
  ```

- **String não fechada** — a linha (ou o arquivo) termina com a aspa ainda aberta:

  ```c
  "texto sem fim        // falta a aspa final
  ```

- **Comentário não fechado** — o arquivo acaba dentro do comentário:

  ```c
  /* comeca e nao termina   // falta */
  ```

A cadeia `int 2contador;` não é erro léxico: são dois tokens válidos, NUM (número) e ID (identificador), em uma ordem que o analisador sintático rejeita.

### Como o compilador reage a um erro

Mensagem inadequada:

```text
erro de sintaxe
erro na linha 42
unexpected token
```

Mensagem adequada:

```text
linha 7, coluna 12:
caractere '@' nao reconhecido
  int a@b;
       ^
```

| Elemento | Conteúdo |
| --- | --- |
| Onde | linha e, sempre que possível, coluna |
| O quê | qual caractere ou lexema causou o problema |
| Contexto | reproduzir a linha do código com um marcador |
| Sugestão | quando possível, indicação da grafia provavelmente pretendida |

**Recuperação em modo pânico:** descartar o caractere problemático e prosseguir. Reportar todos os erros de uma só vez é preferível a exigir uma compilação por erro.

A coluna é apenas um contador: soma 1 a cada caractere consumido e volta a 1 em cada quebra de linha.

### Implementação manual ou com gerador

| Critério | Manual | Com gerador (Flex) |
| --- | --- | --- |
| Como se especifica | código: laços, condicionais e tabela | expressões regulares, uma por linha |
| Tamanho típico | centenas de linhas de C | 20 a 40 linhas de especificação |
| Adicionar um token | alterar o autômato e repetir os testes | uma linha nova no arquivo `.l` |
| Desempenho | depende da implementação | tabela otimizada, comparável à melhor implementação manual |
| Aplicabilidade | estudo do mecanismo e casos muito específicos | praticamente todo projeto real |

O procedimento manual destina-se à compreensão do mecanismo; nos projetos reais adota-se o gerador. Compreender o que existe sob a ferramenta é o que permite depurá-la quando o comportamento é inesperado.

### Lista de verificação do analisador léxico

1. **Listar todos os tokens** — tipos, identificadores, números, símbolos e pontuação.
2. **Escrever uma expressão regular por token** — cada uma testada contra exemplos válidos e inválidos.
3. **Reservadas antes do identificador** — ou tratamento por tabela de consulta ao final.
4. **Definir o que descartar** — espaços, tabulações, quebras de linha e comentários.
5. **Contar as linhas** — sem isso não há mensagem de erro adequada.
6. **Tratar o caractere desconhecido** — última regra: tudo o que não estiver previsto é erro léxico com linha.

Seis passos aplicáveis a qualquer analisador léxico que venha a ser escrito.

## 05 — Consolidação

Síntese dos conceitos da unidade e verificação da aprendizagem.

### Verificação rápida: três perguntas de fechamento

1. **O padrão é `[a-zA-Z_][a-zA-Z0-9_]*` e o texto é `total`. Qual é o lexema e qual é o token?**
   Lexema: `total`; token: `ID(total)`; o padrão é a regra.
2. **Diante de `intx`, o analisador léxico devolve `TIPO(int)` e `ID(x)`?**
   Não; pela regra do maior casamento, devolve `ID(intx)`.
3. **`int 2contador;` é erro léxico?**
   Não; todos os tokens existem, e é a ordem que a análise sintática rejeita. O léxico devolve `TIPO(int) NUM(2) ID(contador) PV`, pela regra do maior casamento. A regra de declaração exige um identificador logo após o tipo, e ali aparece um número.

As três perguntas retomam os pontos que concentram as dúvidas mais frequentes da unidade.

### Síntese: principais conclusões da unidade

1. Padrão é a regra, lexema é o texto encontrado e token é a classificação devolvida: três conceitos distintos.
2. O analisador léxico é um laço com uma tabela de transição: lê caractere, muda de estado, devolve token.
3. Duas regras de desempate governam tudo: maior casamento e ordem das regras.
4. A tabela de símbolos nasce aqui e acompanha o compilador até o fim.
5. Erro léxico é caractere ou lexema mal formado. Ordem errada de tokens é problema do analisador sintático.

### Preparação: atividades preparatórias

#### Atividades a realizar

- Manter uma conta Google ativa, pois o estudo do gerador transcorre integralmente no Google Colab, apenas com navegador.
- Rever as expressões regulares dos tokens estudados, pois elas se convertem em código no estudo do gerador.
- Leitura complementar: cap. 2 de Louden ou de Price e Toscani, dedicado à análise léxica.

#### Desdobramentos: Flex, o gerador de analisadores léxicos

- Flex e Bison (gerador de analisadores sintáticos do projeto GNU, GNU's Not Unix): origem, licença e documentação.
- Do arquivo `.l` ao executável, no Google Colab.
- Trilha alternativa em Python (PLY, Python Lex-Yacc).

Próxima etapa: léxico executável. O procedimento manual é executado pelo Flex em milissegundos; a diferença reside em compreender o que a ferramenta realiza.

## Referências

### Livros da disciplina, no acervo da Biblioteca Unisinos

- AHO, A. V.; LAM, M. S.; SETHI, R.; ULLMAN, J. D. *Compiladores: princípios, técnicas e ferramentas*. 2. ed. São Paulo: Pearson, 2008. Cap. 3. [Biblioteca](https://biblioteca.asav.org.br/acervo/5086254)
- LOUDEN, K. C. *Compiladores: princípios e práticas*. São Paulo: Cengage Learning, 2004. Cap. 2. [Biblioteca](https://biblioteca.asav.org.br/acervo/5105260)
- MENEZES, P. B. *Linguagens formais e autômatos*. 6. ed. Porto Alegre: Bookman, 2011. [Biblioteca](https://biblioteca.asav.org.br/acervo/5002214)
- PRICE, A. M. A.; TOSCANI, S. S. *Implementação de linguagens de programação*. 3. ed. Porto Alegre: Bookman, 2008. Cap. 2 e 3.

### Fontes complementares

- RABIN, M. O.; SCOTT, D. Finite automata and their decision problems. *IBM (International Business Machines) Journal of Research and Development*, v. 3, n. 2, 1959.
- THOMPSON, K. Regular expression search algorithm. *Communications of the ACM* (Association for Computing Machinery), v. 11, n. 6, 1968.
- LESK, M. E.; SCHMIDT, E. Lex: a lexical analyzer generator. Bell Laboratories, 1975. [Manual do Flex](https://westes.github.io/flex/manual).
