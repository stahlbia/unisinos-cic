%{
int linhas = 0, palavras = 0;  /* variaveis em C */
%}
%option noyywrap
%%
[a-zA-Z_]+  { palavras++; }  /* uma palavra */
\n          { linhas++; }    /* uma quebra de linha */
.           ;                /* o resto: ignora */
%%
int main(void){ yylex();
  printf("linhas: %d  palavras: %d\n", linhas, palavras);
  return 0; }