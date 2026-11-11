%option noyywrap yylineno
%%
"char"|"int"|"float"   { printf("TIPO(%s) ", yytext); }
                       /* palavras reservadas primeiro */
[a-zA-Z_][a-zA-Z0-9_]* { printf("ID(%s) ", yytext); }
[0-9]+                 { printf("NUM(%s) ", yytext); }
","                    { printf("VIRG "); }
";"                    { printf("PV\n"); }
[ \t\n]                ;  /* descarta brancos */
.   { printf("\n[linha %d] ERRO LEXICO: '%s'\n", yylineno, yytext); }
                       /* a regra de erro fica sempre por ultimo */
%%
int main(void){ yylex(); return 0; }