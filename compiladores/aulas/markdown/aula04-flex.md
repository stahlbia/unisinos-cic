# Aula 04 — Flex: o gerador de analisadores léxicos

> Ciência da Computação · Compiladores
>
> Análise léxica: expressões regulares convertidas em um analisador executável
>
> Da especificação manual ao analisador gerado

Tópicos: conheça o Flex · anatomia do arquivo `.l` · execução no navegador · trilha Python.

## Conhecimentos prévios

### O que a construção manual estabeleceu

Três resultados do estudo anterior sustentam tudo o que segue.

#### 📚 Vocabulário

- Padrão: a expressão regular que descreve o token.
- Lexema: o texto encontrado no arquivo.
- Token: a classificação atribuída a esse texto.
- No trecho `int soma;` o padrão `[a-zA-Z_][a-zA-Z0-9_]*` encontra o lexema `soma` e produz o token `ID(soma)`.

#### ⚙ Mecanismo

- O analisador léxico é um laço que consulta uma tabela de transição.
- A tabela deriva das expressões regulares da especificação.

#### 🔍 Desempate

- O maior casamento, o trecho mais longo atendido, decide entre lexemas de tamanhos diferentes.
- A ordem das regras decide os empates de tamanho.

---

- Anteriormente a análise foi conduzida manualmente, caractere por caractere.
- Agora a tarefa passa ao gerador: as mesmas expressões regulares produzem um analisador executável.

A especificação é a mesma; muda apenas quem constrói o autômato.

### Agenda: o percurso deste estudo

1. 🔧 **Conheça o Flex e o Bison** — história, licença, disponibilidade e razões da escolha.
2. 📄 **Anatomia de um arquivo `.l`** — três seções, regras e ações.
3. ⌨ **Execução no navegador** — do arquivo `.l` ao executável, com saídas reais.
4. 🐍 **Trilha Python (PLY, Python Lex-Yacc)** — o mesmo léxico, outra sintaxe.
5. ⚠ **Recursos avançados e armadilhas** — modos, definições nomeadas e erros recorrentes.

O percurso vai da ferramenta à especificação executável.

## 01 — Conheça as ferramentas

Antes do uso, convém saber o que são, de onde vieram e por que foram escolhidas. Flex · Bison · panorama · em execução.

### Flex: o gerador de analisadores léxicos

**🔧 Flex** — *fast lexical analyzer generator*

| Item | Detalhe |
| --- | --- |
| Criado em 1987 | por Vern Paxson, como reimplementação livre do lex dos Bell Labs |
| Versão estável 2.6.4, de 2017 | ferramenta madura: poucas mudanças porque o problema está resolvido |
| Licença | software livre, estilo BSD (Berkeley Software Distribution), sem custo nem limite de uso |
| Plataformas | Windows, Linux e macOS; em ambiente de nuvem, uma linha instala |

🌐 [github.com/westes/flex](https://github.com/westes/flex) · [westes.github.io/flex/manual](https://westes.github.io/flex/manual)

#### 📚 Breve histórico do Flex

- O lex original foi escrito por Lesk e Schmidt nos Bell Labs, junto com o Unix e a linguagem C.
- Os Bell Labs eram o laboratório de pesquisa da empresa de telefonia AT&T, e não de uma universidade, embora publicassem como um centro acadêmico.
- Tornou-se padrão POSIX (Portable Operating System Interface, a norma que define o que todo sistema Unix oferece).
- O Flex é a reimplementação livre e mais rápida, sem as restrições de licença do original.
- Segue em compiladores de produção, incluindo partes do GCC (GNU Compiler Collection) e do PostgreSQL.

---

- Papel neste estudo: a partir das expressões regulares já especificadas, o Flex gera o código C do analisador completo.
- Autômato, buffer e laço de consulta saem prontos, sem programação manual.

A ferramenta materializa o percurso já estudado: expressão regular, autômato e tabela de transição.

### Bison: o gerador de analisadores sintáticos

**🔧 Bison** — o yacc do projeto GNU; lê-se *báizon* em inglês, ou *bíson*.

| Item | Detalhe |
| --- | --- |
| O yacc é de 1975 | escrito por Stephen Johnson nos Bell Labs, junto com o Unix |
| Bison criado em 1985 | por Robert Corbett, como a versão livre do projeto GNU |
| Versão estável 3.8.2, de 2021 | projeto mantido, com lançamentos ao longo de quatro décadas |
| Licença | software livre sob GPL, com exceção que libera o código gerado para qualquer projeto |

🌐 [gnu.org/software/bison](https://www.gnu.org/software/bison) — manual completo online.

#### 📚 Breve histórico do Bison

- yacc significa *yet another compiler compiler*, ou seja, um compilador que gera compiladores; é sigla, e não o nome de um animal.
- A sigla, porém, lê-se *iaque*, igual ao boi peludo do Himalaia; o bisão é outro bovino, e o nome Bison costuma ser lido como um trocadilho com essa coincidência (🐃 iaque · 🦬 bisão).
- A dupla lex e yacc definiu como se constroem tradutores há meio século.
- O Bison implementa a análise LALR (look-ahead LR), variante eficiente da análise ascendente.
- Sustenta projetos como PHP, Ruby, MySQL e Bash.

---

- Papel neste estudo: o Bison entra em cena na análise sintática, quando o léxico passa a servir um consumidor de tokens.
- Neste momento, apresenta-se apenas a dupla de ferramentas.

Conhecer o par completo evita retrabalho: o léxico escrito hoje já nasce pronto para o sintático.

### Panorama: geradores de analisadores em uso corrente

Quatro famílias dominam a prática profissional.

| Ferramenta | Perfil | Linguagens | Descrição |
| --- | --- | --- | --- |
| Flex e Bison ★ | o adotado | C e C++ | Os clássicos, presentes em todo sistema Unix. [github.com/westes/flex](https://github.com/westes/flex) |
| ANTLR | difundido | Java, C#, Python, JS, Go | ANother Tool for Language Recognition; gera analisador descendente (LL). [antlr.org](https://www.antlr.org) |
| JavaCC | mundo Java | Java | Gera analisador descendente recursivo. [javacc.github.io/javacc](https://javacc.github.io/javacc) |
| PLY e Lark ★ | trilha alternativa | Python | lex e yacc em Python puro, sem etapa de compilação. [ply.readthedocs.io](https://ply.readthedocs.io) |

- Todos partem da mesma ideia: declara-se a especificação e a ferramenta gera o código.
- O que se aprende com um transfere-se para qualquer outro.

### A ferramenta em ação: as três etapas, com a saída real

O slide original traz a captura de uma execução real (imagem não convertida).

#### ⌨ Onde executar estes comandos

- Sem instalar nada: no navegador, pelo Google Colab, em [colab.research.google.com](https://colab.research.google.com).
- Com o Flex instalado: em qualquer terminal, inclusive o terminal integrado do VS Code.
- A opção `-o` vem de *output* e escolhe o nome do arquivo de saída; sem ela, o Flex grava sempre em `lex.yy.c`.

#### O que cada etapa produz

- ⌨ **As versões respondem:** `flex`, `bison` e `gcc` mostram a versão: o ambiente está pronto.
- 📄 **O arquivo `.l` vira C:** o comando `flex` lê `lexico.l` e escreve `lexico.c`.
- ⚙ **O C vira executável:** o `gcc` compila e produz o programa `lexico`.
- ⚡ **O analisador classifica:** `int` vira `TIPO(int)`, `a` vira `ID(a)`, a vírgula vira `VIRG` e o ponto e vírgula vira `PV`.

Os comandos e a saída são de uma execução real.

## 02 — Anatomia de um arquivo .l

Três seções e um conjunto reduzido de regras bastam para obter um analisador. Estrutura · regras e ações · variáveis · compilação.

### As três seções, separadas por %%

Esqueleto de um arquivo `.l`, comentado linha a linha:

```lex
/* noyywrap: nao ha um segundo arquivo de entrada */
/* yylineno: mantem o numero da linha atualizado  */
%{
#include <stdio.h>        /* para usar printf */
int contador = 0;         /* variavel do usuario */
%}
%option noyywrap yylineno
%%
"int"|"float"       { printf("TIPO"); }
                    /* palavras reservadas */
[a-zA-Z_][a-zA-Z0-9_]*  { printf("ID"); }
                    /* letra ou _, depois letras, digitos ou _ */
[ \t\n]             ;
                    /* espaco, tabulacao e quebra: descarta */
%%
int main(void){     /* codigo do usuario */
  yylex();          /* yylex: funcao gerada; roda a analise */
  return 0;
}
```

1. **Definições (topo)**
   - Código C entre `%{` e `%}` é copiado para o começo do arquivo gerado.
   - Também abriga as opções que ligam recursos do Flex.
2. **Regras (meio)**
   - Cada linha traz um padrão, que é uma expressão regular, e uma ação em C.
   - Quando o padrão é atendido, a ação executa.
3. **Código do usuário (fim)**
   - Copiado literalmente para o fim do arquivo gerado.
   - Normalmente contém a função `main`, que chama `yylex()`.

Os três separadores são a única coisa a decorar: `%{ %}` para o código C, e `%%` duas vezes para cercar as regras. O restante é a especificação da linguagem.

### Regras: padrão à esquerda, ação à direita

O padrão é a expressão regular do token; a ação é o código C executado quando o padrão é atendido.

| Padrão | Ação | Comentário |
| --- | --- | --- |
| `"char"\|"int"\|"float"` | `{ printf("TIPO(%s) ", yytext); }` | reconhece os tipos e imprime o lexema |
| `[a-zA-Z_][a-zA-Z0-9_]*` | `{ printf("ID(%s) ", yytext); }` | identificadores, depois das palavras reservadas |
| `","` | `{ printf("VIRG "); }` | símbolo simples, ação simples |
| `[ \t\n]` | `;` | espaço, tabulação e quebra de linha: descarta |
| `.` | `{ printf("ERRO: %s", yytext); }` | curinga: o não previsto; vem por último |

#### As variáveis e funções yy, com a leitura de cada nome

| Nome | Leitura | Significado |
| --- | --- | --- |
| `yytext` | yy + text | o texto do lexema que acabou de ser atendido |
| `yyleng` | yy + leng(th) | o comprimento desse lexema |
| `yylineno` | yy + line + no. | o número da linha atual (no. abrevia number) |
| `yylex()` | yy + lex | a função do analisador: chamá-la inicia a análise |

O prefixo `yy` marca tudo o que o gerador produz; é herança do lex e do yacc e evita conflito com nomes do usuário.

A ordem das regras é a ordem de prioridade: palavras reservadas antes do identificador, curinga sempre por último.

### Três comandos produzem o executável

```text
lexico.l  ->  flex  ->  lexico.c  ->  gcc  ->  lexico
(escrita      (gera)    (código C)   (compila)  (roda)
 manual)
```

No notebook do navegador, os mesmos comandos levam `!` na frente, e a saída aparece logo abaixo da célula. O slide original traz a captura da execução real (imagem não convertida).

- 🌐 **Nada é instalado na máquina:** o notebook roda no navegador, pelo Google Colab.
- 📄 **O arquivo gerado é extenso:** não há necessidade de abrir `lexico.c`: são milhares de linhas de tabela.
- ⚠ **Erro de compilação do gcc:** quase sempre é chave ou ponto e vírgula ausente na ação em C.

Os notebooks de apoio, com o Flex e com a trilha Python, acompanham o material da unidade.

### %option: as diretivas que evitam problemas

| Opção | Efeito | Observação |
| --- | --- | --- |
| `noyywrap` | informa que não há segundo arquivo de entrada | sem ela, o gcc acusa `yywrap` como função não definida |
| `yylineno` | mantém o número da linha atualizado | é o que permite reportar a linha do erro sem contagem manual |
| `case-insensitive` | faz os padrões ignorarem maiúsculas | útil para SQL e Pascal, inadequado para C e Java |
| `nodefault` | remove a regra padrão que ecoa o não atendido | faz o Flex avisar quando um caractere não tem regra |
| `outfile="lex.c"` | escolhe o nome do arquivo gerado | evita depender do nome padrão `lex.yy.c` |
| `stack` | habilita empilhar e desempilhar estados | necessário para aninhamento em vários níveis |

```lex
%option noyywrap yylineno nodefault
```

Esta é a linha a reproduzir no início de todo arquivo `.l`: as três opções resolvem a maior parte das dificuldades iniciais.

### As duas regras de desempate do Flex

#### 🔍 1 · Maior casamento: o trecho mais longo atendido

- Entre dois padrões atendidos, vence o que consome mais caracteres.
- Diante de `intx`, os dois são atendidos: `"int"` com 3 letras e `[a-z]+` com 4; vence `[a-z]+`.

#### 📄 2 · Ordem no arquivo

- Diante de `int`, os dois padrões atendem as mesmas 3 letras: é empate.
- No empate, vence o padrão escrito mais acima no arquivo `.l`.

O mesmo teste, com as regras em duas ordens: execução real, entrada `int` nas duas.

Ordem A · a palavra reservada vem antes:

```lex
"int"    { printf("TIPO(%s) ", yytext); }
[a-z]+   { printf("ID(%s) ", yytext); }
```

Saída real: `TIPO(int)`

Ordem B · o identificador vem antes:

```lex
[a-z]+   { printf("ID(%s) ", yytext); }
"int"    { printf("TIPO(%s) ", yytext); }
```

Saída real, e o flex ainda avisa: `ID(int)` — `warning, rule cannot be matched`

#### 🔍 Por que a ordem A não dá erro, e a B também não trava

- Nas duas ordens os dois padrões atendem as mesmas três letras, e a primeira regra do arquivo vence; na A vence a palavra reservada, e na B vence o identificador.
- Nenhuma das duas gera erro em execução: muda apenas o token produzido. Na ordem B o Flex ainda avisa, ao gerar, que a regra de `int` nunca poderá ser usada.

## 03 — Execução no navegador

Do aquecimento ao léxico completo da linguagem de estudo, com saídas reais. Contador · léxico completo · erros.

### Aquecimento: um contador de linhas e palavras em dez linhas

A execução acontece no notebook do navegador, com os mesmos comandos vistos antes. O código e a saída estão em imagem no slide original (não convertida).

- 💡 **Sem tabela escrita à mão:** nenhum laço, nenhum condicional: o Flex gerou tudo a partir de três regras.
- ⚠ **A ordem importa aqui também:** o curinga `.` é a última regra; antes disso, atenderia toda a entrada.
- 🔍 **Cinco palavras?** `int`, `a`, `b`, `float` e `x`; a vírgula e o ponto e vírgula caem no curinga.

---

- As três regras dizem apenas o que contar: uma palavra, uma quebra de linha e todo o resto.
- A contagem e a impressão ficam no código do usuário, na terceira seção do arquivo `.l`.

### O léxico completo: a linguagem de estudo, agora no gerador

`lexico.l` · a especificação completa, comentada:

```lex
%option noyywrap yylineno
%%
"char"|"int"|"float"   { printf("TIPO(%s) ", yytext); }
                       /* palavras reservadas primeiro */
[a-zA-Z_][a-zA-Z0-9_]* { printf("ID(%s) ", yytext); }
                       /* identificador */
[0-9]+                 { printf("NUM(%s) ", yytext); }
                       /* numero inteiro */
","                    { printf("VIRG "); }
";"                    { printf("PV\n"); }
[ \t\n]                ;
                       /* espaco, tabulacao e quebra */
.   { printf("\n[linha %d] ERRO LEXICO", yylineno); }
                       /* sempre a ultima regra */
%%
int main(void) {
  yylex();             /* le ate o fim da entrada */
  return 0;
}
```

O programa de teste e a saída obtida:

```console
$ printf "int a, b, c; float x_2;
  char nome;" | ./lexico

TIPO(int) ID(a) VIRG ID(b) VIRG ID(c) PV
TIPO(float) ID(x_2) PV
TIPO(char) ID(nome) PV
```

- **A primeira linha é o teste:** o texto após `printf` é o programa submetido; o restante é a saída do analisador.
- **Palavras reservadas antes do ID:** `int` vira TIPO, e não ID: a ordem das regras em funcionamento.
- **NUM é o nome do token:** vale para todo número da linguagem, e é o mesmo nome usado no estudo manual.

A mesma notação do estudo manual, TIPO, ID, NUM, VIRG e PV, agora produzida por um analisador gerado.

### O erro léxico reportado com o número da linha

Saída real com entrada inválida:

```console
$ printf "int a;\nfloat x@;\n" | ./lexico

TIPO(int) ID(a) PV
TIPO(float) ID(x)
[linha 2] ERRO LEXICO: '@'
PV
```

- ⚠ **O `@` vira erro:** caractere fora do alfabeto da linguagem cai no curinga.
- ⚡ **A análise continua:** depois do erro, o analisador prossegue: recuperação em modo pânico na prática.
- 🔍 **A linha está correta:** `yylineno` acompanhou a quebra de linha e reportou a linha dois.

#### 💡 Decisão de projeto

- Parar no primeiro erro ou continuar?
- Compiladores reais continuam, para reportar vários problemas de uma única vez.
- A escolha adotada deve ser documentada na especificação do projeto.

A mensagem com número de linha exige apenas uma opção e uma variável.

### Start conditions: quando o léxico muda de modo

Dentro de um comentário, quase tudo deve ser ignorado até o fechamento; *start condition* é o modo de trabalho que expressa isso.

As regras no arquivo `.l`, comentadas:

```lex
%{
int nivel = 0;   /* conta comentarios abertos */
%}
%x COMENTARIO
%%
"/*"             { BEGIN(COMENTARIO); nivel = 1; }  /* entra */
<COMENTARIO>"/*" { nivel++; }             /* abriu outro dentro */
<COMENTARIO>"*/" { if (--nivel == 0) BEGIN(INITIAL); }
                                          /* so sai no ultimo */
<COMENTARIO>\n   { }                      /* quebra: ignora */
<COMENTARIO>.    { }                      /* o resto: ignora */
```

- **`%x` declara um modo exclusivo:** dentro dele, só valem as regras marcadas com `<COMENTARIO>`.
- **`BEGIN` troca o modo:** `INITIAL` é o modo inicial, sempre disponível.
- **O contador resolve o aninhamento:** é a memória extra que a expressão regular sozinha não possui.

O programa de entrada é o código submetido ao analisador; abaixo, a entrada e o que a ferramenta devolve.

Entrada · o programa analisado:

```c
int x;
/* fora /* dentro */ ainda fora */
int y;
```

Saída real · o comentário sumiu inteiro:

```text
TIPO(int) ID(x) PV
TIPO(int) ID(y) PV
```

O analisador leu as três linhas, entrou no modo `COMENTARIO` no `/*` e só saiu no `*/` correspondente: nada do comentário virou token.

### String com escape, reconhecida caractere a caractere

`st.l` · este exemplo trata apenas de strings:

```lex
%x STRING
%%
\"              { BEGIN(STRING); printf("STRING("); }
                /* a aspa liga o modo STRING */
<STRING>\\.     { printf("%s", yytext); }
                /* barra + caractere saem juntos */
<STRING>\"      { printf(")\n"); BEGIN(INITIAL); }
                /* aspa sem barra antes: fecha */
<STRING>\n      { printf(") ERRO: nao fechada\n");
                  BEGIN(INITIAL); }
<STRING>.       { printf("%s", yytext); }  /* copia */
.|\n            ;   /* fora da string: ignora tudo */
```

O teste e a saída real:

```text
entrada:
  char *m = "ele disse
  \"oi\" e saiu";

saída:
  STRING(ele disse
  \"oi\" e saiu)
```

#### 💡 Duas dúvidas que este exemplo costuma levantar

- **Por que não houve erro?** Porque este arquivo `.l` só trata de strings: a última regra descarta tudo o que está fora das aspas, inclusive `char`, `*m` e o sinal de igual.
- `char c` guarda um único caractere, mas `char *m` é um ponteiro para caractere, que em C é a forma de guardar uma cadeia de texto inteira.

1. **A aspa abre:** a primeira `"` liga o modo `STRING`; fora dele, essas regras não valem.
2. **O escape passa:** a regra `<STRING>\\.` consome a barra e o caractere seguinte juntos, então `\"` não encerra a string.
3. **A aspa fecha:** a `"` sem barra antes encerra a string e devolve o analisador ao modo normal.
4. **A quebra é erro:** string aberta até o fim da linha é reportada, e a análise volta ao normal em vez de travar.

### Recursos avançados: o que existe além do essencial, e quando procurar

💡 Recursos para casos específicos: resolvem situações que as regras comuns não alcançam; consulte quando o caso aparecer.

Quatro ações que mudam o trecho atendido:

| Ação | Efeito | Uso típico |
| --- | --- | --- |
| `yyless(n)` | mantém só os n primeiros caracteres e devolve o restante à entrada | separar o número da unidade em `25cm` |
| `yymore()` | anexa o próximo trecho atendido ao `yytext` atual, em vez de substituir | reunir uma string longa lida em partes |
| `REJECT` | recusa este trecho e tenta a próxima regra que também seria atendida | contar ocorrências sobrepostas |
| `unput(c)` | devolve um caractere para a entrada | desfazer uma leitura feita adiante |

#### O yyless em três passos, com a entrada 25cm

1. **A regra atende `25cm` inteiro:** o padrão `[0-9]+"cm"` consome os quatro caracteres de uma vez.
2. **`yyless(yyleng-2)` devolve os 2 últimos:** `yyleng` é o tamanho do trecho; sobram `25` em `yytext`, e o `cm` volta para a entrada.
3. **A regra do cm lê o que voltou:** a saída fica `NUM(25) UNID(cm)`, separando o número da unidade.

### Como depurar no Flex: a opção -d mostra qual regra venceu

Com a opção `-d`, o analisador narra cada decisão, indicando a linha da regra usada.

`dbg.l` · quatro regras, com o número de cada linha:

```lex
1  %option noyywrap
2  %%
3  "int"    { printf("TIPO "); }
4  [a-z]+   { printf("ID "); }
5  ";"      { printf("PV "); }
6  [ \t\n]  ;
```

Saída real · entrada `int x;`:

```console
$ flex -d -o dbg.c dbg.l
$ gcc dbg.c -o dbg
$ printf 'int x;' | ./dbg

--accepting rule at line 3 ("int")
--accepting rule at line 6 (" ")
--accepting rule at line 4 ("x")
--accepting rule at line 5 (";")
```

- **A linha 3 venceu para `int`:** é a regra da palavra reservada, exatamente a esperada.
- **A linha 4 venceu para `x`:** a regra do identificador, também correta.
- **Se aparecesse a linha 4 para `int`:** seria o sinal de que a ordem das regras está trocada.
- **Depois de depurar, remova o `-d`:** o rastro polui a saída do programa.

---

- O rastro aponta a linha da regra, e não o nome do token: é no arquivo `.l` que se procura.
- O arquivo gerado nunca será editado, mas vale abri-lo uma vez para reconhecer a tabela que o Flex construiu.

## 04 — Recursos que fecham o léxico

Definições nomeadas, recursos opcionais e a ponte com a próxima fase.

### Definições nomeadas tornam o arquivo .l legível

`defs.l` · nome à esquerda, padrão à direita:

```lex
/* DIGITO: um algarismo */
DIGITO   [0-9]
/* LETRA: uma letra ou o sublinhado */
LETRA    [a-zA-Z_]
/* ID: letra, depois letras e algarismos */
ID       {LETRA}({LETRA}|{DIGITO})*
/* REAL: com parte decimal e expoente */
REAL     {DIGITO}+"."{DIGITO}+([eE][-+]?{DIGITO}+)?
%%
{ID}     { printf("ID(%s) ", yytext); }
{REAL}   { printf("REAL(%s) ", yytext); }
```

Saída real · entrada `float taxa = 3.14e-2;`:

```text
TIPO(float)
ID(taxa)
[linha 1] ERRO: '='
REAL(3.14e-2)
[linha 1] ERRO: ';'
```

#### ⚠ Por que há erro na linha 1?

- Este exemplo mínimo só tem regra para `{ID}` e `{REAL}`.
- O `=` e o `;` não têm regra e caem na regra de erro; na especificação completa, a pontuação tem regra própria.

---

- **A regra fica curta:** compare `{REAL}` com o padrão inteiro escrito na linha da regra.
- **Reuso sem repetição:** `{DIGITO}` aparece em três definições, escrito uma única vez.
- **Chaves são obrigatórias:** `REAL` sem chaves procura a cadeia literal R E A L.
- **A ordem importa:** uma definição só usa outra declarada acima.

O erro reportado é o comportamento correto: o analisador aponta exatamente o que a especificação ainda não cobre.

## 05 — Trilha Python

O mesmo léxico com PLY, para quem prefere Python. PLY · comparação · armadilhas.

### PLY: lex e yacc em Python puro

`lexico.py`, comentado · [ply.readthedocs.io](https://ply.readthedocs.io)

```python
import ply.lex as lex

# a lista de tokens e obrigatoria
tokens = ("TIPO", "ID", "NUM",
          "VIRG", "PV")

def t_TIPO(t):
    r"char|int|float"  # o padrao
    return t

# regra simples: so o padrao
t_ID = r"[a-zA-Z_][a-zA-Z0-9_]*"
t_NUM = r"[0-9]+"
t_VIRG = r","
t_PV = r";"
t_ignore = " \t"  # descarta espacos e tabulacoes

def t_error(t):  # papel do curinga
    print("ERRO:", t.value[0])
    t.lexer.skip(1)
```

#### O dicionário do Flex para o PLY

| No Flex | No PLY |
| --- | --- |
| regra do Flex | vira função ou variável `t_NOME` |
| a expressão regular | vira a docstring da função, ou o valor da variável |
| ordem das regras | funções antes das variáveis; entre funções, a ordem do arquivo |
| `yytext` | vira `t.value` |
| `yylineno` | vira `t.lexer.lineno` |
| curinga `.` | vira a função `t_error` |

🐍 **O que é o prefixo r:** `r"..."` cria uma *raw string*: o Python não interpreta a barra invertida, que chega intacta à expressão regular.

A lógica é idêntica à do Flex: padrões, ações e as mesmas regras de desempate, sem etapa de compilação.

### Flex ou Python: o que pesa na decisão

| Critério | Flex + C | PLY / Lark (Python) |
| --- | --- | --- |
| ⚡ velocidade do analisador | muito alta: é C compilado | adequada; menor que C |
| ⌨ ciclo de teste | editar, gerar, compilar, rodar | editar e rodar |
| 🔧 integração com o sintático | nativa com o Bison | o PLY traz o próprio yacc |
| ⚠ mensagens de erro | erros de C são difíceis de interpretar | erros de Python são mais claros |
| 📚 tradição | é o lex clássico da literatura | equivalente conceitual |

- Quem domina C adota o Flex; quem domina Python adota o PLY.
- Convém manter a mesma trilha do início ao fim de um projeto.

### Armadilhas do Flex: quatro erros recorrentes na prática

- ⚠ **Identificador engolindo as palavras reservadas:** se `[a-zA-Z_]+` vier antes, `int` vira ID. Solução: palavras reservadas primeiro.
- ⚠ **Esquecer `%option noyywrap`:** o gcc acusa `yywrap` não definida. Solução: declarar a opção no topo.
- ⚠ **Curinga em posição errada:** o ponto antes das outras regras só devolve erro. Solução: o curinga vem por último.
- ⚠ **Espaço dentro do padrão:** o Flex separa padrão e ação por espaço. Espaço no padrão quebra a regra; use aspas ou colchetes.

Comportamento inesperado tem quase sempre a mesma causa: a ordem das regras.

### Quatro armadilhas a mais: os erros que aparecem quando o léxico cresce

- **A regra que nunca é atendida** (`warning: rule cannot be matched`): algum padrão anterior já cobre tudo o que este cobriria; o aviso aponta a linha da regra morta.
- **A quebra de linha que passa sem ser vista** (o número da linha para de bater): `[^"]` significa qualquer caractere que não seja aspa, e a quebra de linha entra nessa conta; se ela for consumida por essa regra, o Flex não a vê como quebra, o `yylineno` não avança e o erro passa a ser reportado na linha errada.
- **Chaves esquecidas na definição** (busca pela cadeia literal): escrever `REAL` em vez de `{REAL}` faz o Flex procurar as letras R, E, A e L, e não o padrão definido.
- **Ação de duas instruções sem chaves** (só a primeira executa): a ação sem chaves é um único comando; com dois ou mais, as chaves em volta são obrigatórias.

Nenhuma das quatro impede a compilação: o programa executa de modo incorreto. Por isso o teste com entrada preparada é obrigatório.

### Prévia da próxima fase: o que vai mudar neste mesmo arquivo .l

Os dois quadros abaixo são arquivos `.l` do Flex, e a diferença entre eles é apenas a ação: hoje o léxico imprime o token, e na próxima fase ele passa a devolvê-lo ao analisador sintático.

Arquivo `.l` de hoje: o léxico é o programa inteiro.

```lex
[a-z]+   { printf("ID(%s)\n", yytext); }
         /* mostra o token na tela e continua */
[0-9]+   { printf("NUM(%s)\n", yytext); }

int main(void) {
  return yylex();   /* le tudo de uma vez */
}
```

Arquivo `.l` depois: o léxico vira uma função.

```lex
#include "parser.tab.h"
         /* os codigos dos tokens vem daqui */
[a-z]+   { return ID; }
         /* devolve um token e para */
[0-9]+   { yylval = atoi(yytext);
           return NUM; }
         /* yylval leva o valor junto */
```

- **`printf` vira `return`:** em vez de mostrar na tela, a ação devolve o código do token a quem chamou.
- **`yylval` carrega o conteúdo:** o código diz o tipo do token; `yylval` leva o valor, como o número ou o nome.
- **O `main` desaparece:** quem passa a chamar `yylex()`, um token por vez, é o analisador sintático.
- **O restante permanece:** as mesmas regras, as mesmas definições, o mesmo arquivo `.l`.

---

- Para que serve saber isto agora: o arquivo `.l` escrito neste estudo não será descartado, ele vira a frente do compilador completo.
- Nada aqui precisa ser feito ainda; a mudança de `printf` para `return` acontece na próxima fase.

### Roteiro do arquivo .l: lista de verificação do analisador léxico

A ordem dos sete passos é a ordem do próprio arquivo `.l`, de cima para baixo.

1. **Cabeçalho e opções** — `%option noyywrap yylineno`, mais os includes que as ações usarem.
2. **Definições nomeadas** — DIGITO, LETRA, ID, INTEIRO, REAL: escreva uma vez, use em toda parte.
3. **Palavras reservadas primeiro** — antes do padrão de identificador, sob pena de nunca serem atendidas.
4. **Identificadores, números e operadores** — na ordem do mais específico para o mais geral.
5. **Brancos e comentários descartados** — ação vazia, ou start condition quando houver aninhamento.
6. **Regra final para o erro** — um ponto que atende o restante e reporta linha e lexema.
7. **Teste com entrada válida e inválida** — os dois arquivos registrados junto com a saída obtida.

Conferir os sete pontos, na ordem, é revisar o arquivo inteiro antes de considerá-lo pronto.

## Fechamento

### Verificação rápida: três perguntas sobre o Flex

1. **Se o padrão de identificador vier antes das palavras reservadas, o que acontece com `int`?**
   Vira `ID(int)`: no empate de tamanho, a primeira regra vence.
2. **Para que serve `yytext` dentro de uma ação?**
   Guarda o lexema que acabou de atender um padrão, para imprimir ou registrar.
3. **O gcc parou com `undefined reference to yywrap`. O que faltou no arquivo `.l`?**
   Faltou a linha `%option noyywrap` na seção de definições; sem ela o Flex espera uma função `yywrap`, que serviria para indicar se há um segundo arquivo a analisar.

As três tratam do Flex, e retomam problemas reais da prática com a ferramenta.

### Síntese: o que fica deste estudo

1. Flex e Bison formam a dupla clássica: um gera o analisador léxico, o outro o sintático; ambos livres e presentes em todo sistema Unix.
2. Um arquivo `.l` tem três seções separadas por `%%`: definições, regras e código do usuário.
3. Cada regra é uma expressão regular com uma ação em C; `yytext` traz o lexema e `yylineno` traz o número da linha.
4. Do arquivo `.l` ao executável são três comandos, e tudo executa no navegador sem instalação local.
5. A mesma especificação transfere-se para a trilha Python, com o PLY, mantendo a lógica e o resultado.

### Encerramento: o que vem a seguir

#### 📄 Exercício da unidade

- O estudo de caso da unidade encontra-se em material próprio, com enunciado e gabarito separados.
- O caso aplica o gerador ao mesmo programa já analisado manualmente.

#### 📚 Sequência do estudo

- O próximo tema é a análise sintática descendente.
- Derivações e árvores na prática.
- Ambiguidade e como evitá-la.
- Recursão à esquerda e fatoração.

O léxico está pronto; o próximo assunto é a estrutura do programa.

## Referências

### 📚 Livros

- AHO, A. V.; LAM, M. S.; SETHI, R.; ULLMAN, J. D. *Compiladores: princípios, técnicas e ferramentas*. 2. ed. Pearson, 2008. Cap. 3.5. [Biblioteca](https://biblioteca.asav.org.br/acervo/5086254)
- LOUDEN, K. C. *Compiladores: princípios e práticas*. Cengage, 2004. Cap. 2.6. [Biblioteca](https://biblioteca.asav.org.br/acervo/5105260)
- PRICE, A. M. A.; TOSCANI, S. S. *Implementação de linguagens de programação*. 3. ed. Bookman, 2008. [Biblioteca](https://biblioteca.asav.org.br/acervo/480632)
- COOPER, K. D.; TORCZON, L. *Engineering a compiler*. Morgan Kaufmann, 2004. Cap. 2. [EBSCO](https://research.ebsco.com/linkprocessor/plink?id=57780613-0fa5-32f1-a1fa097e0e20e37f)
- LESK, M. E.; SCHMIDT, E. Lex: a lexical analyzer generator. Computing Science Technical Report 39, Bell Laboratories, 1975. [cs.utexas.edu/~novak/lexpaper.htm](https://www.cs.utexas.edu/~novak/lexpaper.htm)

### 🌐 Ferramentas, com endereço oficial

- FLEX. Repositório e manual. [github.com/westes/flex](https://github.com/westes/flex) · [westes.github.io/flex/manual](https://westes.github.io/flex/manual)
- BISON. Manual oficial do projeto GNU. [gnu.org/software/bison](https://www.gnu.org/software/bison)
- PLY. Documentação oficial da trilha Python. [ply.readthedocs.io](https://ply.readthedocs.io) · [github.com/dabeaz/ply](https://github.com/dabeaz/ply)
- LARK. Alternativa moderna em Python. [lark-parser.readthedocs.io](https://lark-parser.readthedocs.io)
- ANTLR. Gerador multilinguagem. [antlr.org](https://www.antlr.org)
- GOOGLE COLAB. Ambiente de execução no navegador. [colab.research.google.com](https://colab.research.google.com)
- Notebooks de apoio, com o Flex e com a trilha Python, acompanham o material da unidade.
