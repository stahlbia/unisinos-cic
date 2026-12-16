# Roteiro de apresentação — Slides 8 a 13

Fala oral para a segunda parte da apresentação (a colega apresenta até o slide 7). Texto em português natural para ler ou decorar. Tempo total aproximado: 3,5 minutos.

## Slide 8 — Resultados (~45s)

"Agora os resultados no conjunto de teste: 500 produtos, 100 por classe, que o modelo nunca viu durante o treino. Comparamos os dois algoritmos. A Regressão Logística chegou a 62% de acurácia, e o Random Forest a 73%. Ou seja, o Random Forest acertou 365 dos 500 produtos. Olhando o F1-macro, que leva as cinco classes em conta de forma equilibrada, o Random Forest ficou em 0,730 contra 0,618 da Regressão Logística. Então o Random Forest foi o melhor modelo nas duas métricas."

## Slide 9 — Matriz de confusão (~45s)

"Pra entender *onde* o modelo erra, geramos a matriz de confusão do Random Forest, salva direto do notebook. As cores mostram acertos na diagonal e erros fora dela. O que se vê é que as classes intermediárias são as mais difíceis: a classe B teve recall de 60%, a mais baixa, enquanto a classe D ficou em 80%. Os erros quase sempre caem em classes vizinhas — um B confundido com A ou C, por exemplo — e não em classes distantes, o que mostra que o modelo captou a ordem A até E."

## Slide 10 — Interpretação / importância dos atributos (~35s)

"O Random Forest também permite ver quais nutrientes mais pesaram na decisão. Os três maiores foram: sal, com 18,9%; açúcares, com 14,6%; e gorduras saturadas, com 14,1%. Vale a ressalva importante: isso é a importância *interna* do modelo, mostra o que ele usou pra separar as classes — não é prova de efeito sobre a saúde nem relação de causa."

## Slide 11 — Reflexão crítica (~45s, marcado "ambos" — pode dividir com a colega)

"Fechando com a crítica ao que fizemos. O que demonstramos: o modelo reproduz boa parte da classificação A–E usando só os nutrientes; o Random Forest supera a Regressão Logística; e existem padrões nutricionais claros entre as classes. Mas tem limitações sérias: a amostra é balanceada de propósito, 500 por classe, então não representa a distribuição real dos produtos; o campo fibras tinha 33,4% de ausência, que tratamos por imputação; e o Nutri-Score é um índice derivado de nutrientes — não é avaliação clínica. Então o projeto reproduz um rótulo que já existe, não define se o alimento é saudável."

## Slide 12 — Conclusão (~30s)

"Respondendo à pergunta inicial: sim, é possível prever parte da classificação nutricional a partir dos nutrientes. O Random Forest foi o melhor dos dois modelos, com 73% de acurácia e F1-macro 0,730. Mas reforçando: o resultado *estima* uma nota que já existe, não substitui uma avaliação nutricional individual."

## Slide 13 — Referências / fechamento (~10s)

"Por fim, as referências: os dados e a documentação vêm do Open Food Facts, base pública e colaborativa, coletados pela API oficial. Todo o código, gráficos e métricas estão no notebook em Python que acompanha o projeto. Obrigada!"
