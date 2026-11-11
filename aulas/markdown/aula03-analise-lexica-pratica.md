# Aula 03 — Análise léxica na prática

> Ciência da Computação · Unisinos · Compiladores
>
> Material complementar: decisões de implementação e aplicações
>
> Análise léxica: primeira fase do processo de compilação

Tópicos: decisões · desempenho · limites · aplicações.

## Referencial básico

### Três termos empregados ao longo do material

O material pode ser consultado de forma autônoma, desde que estes três termos estejam claros.

- **Analisador léxico:** é a fase do compilador que lê o texto do programa e o divide em unidades dotadas de significado. Sua execução antecede qualquer verificação gramatical.
- **Lexema e token:** o lexema é o texto encontrado no arquivo, como `soma`. O token é a classificação atribuída a ele, como `ID(soma)`, em que ID indica identificador.
- **Expressão regular:** é a regra que descreve a forma de um lexema. Exemplo: um nome de variável inicia por letra e prossegue com letras ou dígitos. Repetição: `a*` aceita zero ou mais ocorrências, e `a+` exige pelo menos uma.

#### Sequência dos tópicos

1. **Decisões de projeto** — implementação por tabela ou por condicionais.
2. **Desempenho** — a leitura do arquivo em blocos.
3. **Limites da expressão regular** — casos que exigem contagem e custo de execução.
4. **Aplicações** — editor de código e identificadores em Unicode.

O conteúdo não é exigido na avaliação e destina-se a contextualizar a prática profissional do que se estuda em aula.

## Decisões de projeto

### Decisão de projeto 1: implementação por tabela ou por condicionais

As duas formas produzem o mesmo resultado; a diferença reside na manutenção do código.

Em síntese: a tabela equivale a um mapa consultado, enquanto a cadeia de condicionais equivale a um roteiro percorrido linha a linha.

| Sequência de condicionais | Tabela de transição |
| --- | --- |
| A leitura é simples quando a linguagem é reduzida. | O código não muda quando a linguagem muda, apenas a tabela. |
| Cada token novo exige alterar o código e repetir os testes. | Corresponde ao artefato produzido pelo gerador de forma automática. |
| É a forma usual em uma primeira implementação. | Ocupa mais memória e é difícil de depurar pela leitura do código. |
| O comportamento permanece visível na leitura, o que facilita a depuração. | Comporta bem o crescimento da linguagem ao longo do tempo. |

Orientação prática: linguagem reduzida e estável admite condicionais; linguagem em expansão requer tabela.

### Decisão de projeto 2: onde guardar as palavras reservadas

As palavras `int`, `float` e `char` apresentam a mesma forma de um identificador, e requerem algum critério de separação.

Em síntese: o lexema é reconhecido primeiro e, em seguida, confrontado com uma lista de nomes reservados.

| Opção A: dentro do autômato | Opção B: em uma lista à parte |
| --- | --- |
| Cada palavra reservada recebe um caminho próprio no diagrama. | Um único autômato reconhece qualquer palavra. |
| O reconhecimento é direto, sem consulta extra. | Ao encerrar o lexema, verifica-se sua presença na lista. |
| O acréscimo de uma palavra exige redesenhar o autômato. | O acréscimo de uma palavra corresponde a uma linha na lista. |
| Com dez ou vinte palavras, o diagrama torna-se excessivamente extenso. | É o procedimento adotado pelo Flex (Fast Lexical Analyzer Generator) e pela maioria dos compiladores. |

Com uma tabela de dispersão a consulta tem custo desprezível, e a opção B é a recomendada na generalidade dos projetos.

## Desempenho

### A leitura do arquivo em blocos

A leitura de caracteres é a operação mais repetida de toda a compilação.

Em síntese: a leitura de um bloco de milhares de caracteres é muito mais eficiente do que a requisição de um caractere por vez ao sistema operacional.

- **O problema:** um arquivo de código pode conter milhões de caracteres. Um teste adicional por caractere é multiplicado por esse total.
- **A solução, dois blocos:** o texto é carregado em dois blocos alternados. Enquanto um é consumido, o outro já se encontra em carregamento.
- **A sentinela:** um caractere especial marca o fim de cada bloco. Dispensa-se, assim, a verificação de fim de arquivo a cada caractere lido.

O mecanismo não precisa ser implementado, pois o Flex já o realiza; conhecê-lo explica o desempenho do analisador gerado.

## Limites da ferramenta

### Os limites da expressão regular

Dois casos clássicos em que a regra simples é insuficiente.

#### Texto entre aspas, com aspas dentro

```c
"ele disse \"oi\" e saiu"
```

- A regra ingênua encerra na primeira aspa interna e devolve um texto truncado.
- A regra correta prevê a barra invertida seguida de qualquer caractere.
- O problema é análogo ao da leitura de arquivos CSV (Comma-Separated Values, valores separados por vírgula) com vírgulas no interior do campo.

#### Comentário dentro de comentário

```c
/* fora /* dentro */ ainda fora? */
```

- Determinar onde o comentário termina exige contar aberturas e fechamentos.
- A contagem está fora do alcance de uma expressão regular.
- C e Java proíbem o aninhamento; Rust e Swift o admitem, mediante contador à parte.

Orientação prática: quando for necessário contar aberturas e fechamentos, a expressão regular é insuficiente.

Nos dois casos o Flex resolve por meio de regras dedicadas, e uma linguagem que admita comentários aninhados exige código próprio de contagem.

### Por que um padrão correto pode travar o processador

O padrão abaixo está escrito de forma correta, e ainda assim a resposta pode demorar minutos.

```text
padrão   (a+)+$
entrada  aaaaaaaaaaaaaaaaaaaaaaaaaaX   (26 letras a seguidas de X)
```

#### Como ler o padrão

- `a+` corresponde a uma ou mais letras a, ao passo que `a*` aceitaria também zero.
- `(a+)+` corresponde a um ou mais grupos desse tipo, e cada grupo já é uma ou mais letras a.
- `$` exige que a correspondência alcance o fim da linha, e a linha termina em X.

#### O que o motor por retrocesso faz

- Divide a sequência de letras a em grupos e testa essa divisão.
- Chega ao X, falha, e retrocede para experimentar outra divisão.
- Só responde que não há correspondência depois de esgotar todas as divisões possíveis.
- Com trinta letras a, essa busca ocupa o processador por minutos.

Com apenas três letras a, as divisões possíveis já são quatro: `(aaa)` · `(aa)(a)` · `(a)(aa)` · `(a)(a)(a)`.

| Letras a na entrada | Divisões testadas pelo motor |
| --- | --- |
| 3 | 4 |
| 10 | 512 |
| 20 | 524.288 |
| 30 | mais de 500 milhões |

Cada letra a acrescentada duplica o número de divisões, e é isso que torna o custo exponencial.

### Dois mecanismos de execução para o mesmo padrão

A diferença de custo não está na expressão escrita, e sim no mecanismo que a executa.

| Execução por retrocesso | Execução por autômato |
| --- | --- |
| Avalia uma combinação e, ao falhar, retrocede para avaliar outra. | Percorre todos os caminhos simultaneamente, sem retrocesso. |
| É o mecanismo de Python, Java, JavaScript e da biblioteca PCRE (Perl Compatible Regular Expressions). | É o mecanismo da biblioteca RE2, do Google, da biblioteca regex do Rust e do Flex. |
| Com o padrão do slide anterior, o número de tentativas duplica a cada caractere acrescentado. | O tempo cresce de forma linear no tamanho da entrada, em qualquer padrão. |
| Trinta caracteres são suficientes para ocupar o processador por minutos. | Decorre da conversão da regra em tabela de transição. |

| Mesma entrada | Por retrocesso | Por autômato |
| --- | --- | --- |
| 26 letras a seguidas de X | cerca de 33 milhões de tentativas | 26 passos |
| 30 letras a seguidas de X | mais de 500 milhões de tentativas | 30 passos |

A vulnerabilidade correspondente denomina-se **ReDoS** (Regular Expression Denial of Service), negação de serviço por expressão regular.

Ao escolher a biblioteca de expressões regulares de um projeto, o mecanismo de execução importa mais que a sintaxe.

## Aplicações

### O analisador léxico no editor de código

A divisão de texto em tokens é rotina em ferramentas alheias à compilação.

Em síntese: o editor executa um analisador léxico a cada tecla pressionada, com o mesmo princípio estudado em aula.

- **Realce de sintaxe:** cada cor corresponde a uma classe de token. Palavras reservadas, números e cadeias entre aspas recebem cores distintas.
- **Completação e navegação:** o editor comunica-se com um servidor de linguagem. A comunicação segue o protocolo LSP (Language Server Protocol, protocolo de servidor de linguagem).
- **Reanálise incremental:** bibliotecas como o tree-sitter reanalisam somente o trecho editado. Por essa razão o realce preserva o desempenho em arquivos extensos.

Outras aplicações correntes: formatadores de código, verificadores de estilo e leitores de registros e de arquivos de configuração.

### Segurança: acentos e outros alfabetos em nomes de variáveis

Python, Java, Go, Rust, C# e JavaScript admitem identificadores fora do alfabeto inglês.

Duas linhas que parecem declarar a mesma variável:

```python
area  = 1      # 'a' do alfabeto latino
аrea  = 2      # 'а' do alfabeto cirílico, e este é outro identificador
print(area)    # exibe 1, porque a variável da primeira linha não foi alterada
```

- **O que muda:** identificadores como `área` e `código` passam a ser válidos. A regra deixa de ser um intervalo de letras e passa a referir-se a categorias de caractere.
- **O problema:** letras de alfabetos distintos podem ser idênticas na tela. Para o compilador, porém, são duas variáveis distintas.
- **Implicação de segurança:** o recurso já foi empregado para ocultar código malicioso em repositórios. O analisador deve normalizar os identificadores antes de compará-los.

A notação U+ indica o código do caractere na tabela Unicode, e é esse código que o compilador compara:

| Caractere | Código | Descrição |
| --- | --- | --- |
| a | U+0061 | letra a do alfabeto latino |
| а | U+0430 | letra a do alfabeto cirílico |

Escolha corrente e segura: admitir esses caracteres nos identificadores e manter as palavras reservadas em ASCII (American Standard Code for Information Interchange, código padrão americano para intercâmbio de informação).

## Referências

### Livros da disciplina, no acervo da Biblioteca Unisinos

- AHO, A. V.; LAM, M. S.; SETHI, R.; ULLMAN, J. D. *Compiladores: princípios, técnicas e ferramentas*. 2. ed. São Paulo: Pearson, 2008. Cap. 3. [Biblioteca](https://biblioteca.asav.org.br/acervo/5086254)
- LOUDEN, K. C. *Compiladores: princípios e práticas*. São Paulo: Cengage Learning, 2004. Cap. 2. [Biblioteca](https://biblioteca.asav.org.br/acervo/5105260)
- MENEZES, P. B. *Linguagens formais e autômatos*. 6. ed. Porto Alegre: Bookman, 2011. Conversão da expressão regular em autômato. [Biblioteca](https://biblioteca.asav.org.br/acervo/5002214)
- LEVINE, J.; MASON, T.; BROWN, D. *Lex & yacc*. 2. ed. Sebastopol: O'Reilly, 1992.

### Ferramentas citadas neste guia

- Flex, gerador de analisadores léxicos: [westes.github.io/flex/manual](https://westes.github.io/flex/manual).
- RE2, biblioteca de expressões regulares sem retrocesso: [github.com/google/re2](https://github.com/google/re2).
- tree-sitter, análise incremental usada em editores: [tree-sitter.github.io](https://tree-sitter.github.io).
