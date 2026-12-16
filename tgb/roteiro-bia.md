# Roteiro de apresentação: Bia (slides 11 a 16)

Tempo total: 3 min, com o vídeo. Fala em cerca de 1min40s, vídeo em cerca de 1min20s.

O vídeo não está dentro do `.pptx`. Deixe aberto à parte (JaamSim ou arquivo de vídeo).

## Slide 11: Desistências, vazão e conservação (cerca de 40s)

> "Agora os indicadores de perda e de fluxo. Nos cenários com **dois atendentes** (C1, C3 e C4), tivemos em média **3,43 desistências por replicação**, o que dá 103 clientes em 30 replicações, ou **5,4% dos clientes**. Com **três atendentes** (C2 e C5), caiu pra **0,53 por replicação**, só 16 clientes, uma **redução de cerca de 84%**. Os intervalos de confiança não se sobrepõem, então a diferença é conclusiva.
>
> Na **vazão**, C2 e C5 atendem um pouco mais, 23,73 contra 22,57 pedidos por hora. Mas os ICs se sobrepõem, então **não dá pra afirmar diferença** na vazão.
>
> Por último, a **conservação**: em todas as 150 execuções, gerados é igual a atendidos mais desistentes mais remanescentes, com **zero pedidos e zero lanches sobrando** aos 9000 segundos. Ou seja, o modelo não perde nem cria entidades, e todo mundo é atendido antes do fim."

Se perguntarem: a desistência acontece quando o cliente encontra 6 ou mais lanches na fila. Como a fila conta lanches e não clientes, um pedido de 3 lanches ocupa 3 posições.

## Slide 12: Respostas (cerca de 40s)

> "Respondendo as perguntas do início:
>
> 1. **Espera no balcão abaixo de 5 minutos?** Sim. No C1 foi 109,59 s, bem abaixo dos 300 s.
> 2. **O terceiro atendente reduz a espera em pelo menos 40%?** Sim, reduziu **68,37%**.
> 3. **Tostagem de 75% aumenta o tempo total em mais de 20%?** Não. Aumentou só **2,08%**, sem diferença significativa em relação ao C1.
> 4. **Um segundo caixa sozinho reduz o tempo total?** Reduziu 4,41%, mas **sem diferença significativa**.
> 5. **Três atendentes e dois caixas melhoram?** Sim. A espera no caixa caiu de **23,58 para 1,11 segundo**, sem piorar o balcão."

## Slide 13: Conclusão, recomendações e referências (cerca de 30s)

> "Concluindo: **colocar mais atendentes é a mudança com mais efeito**. Reduz a espera, as desistências e o tempo total. O **C5**, com três atendentes e dois caixas, teve o **melhor resultado geral**, com lead time médio de **217,21 s**.
>
> **Recomendações:** se a prioridade for reduzir o tempo total, a melhor opção é o C5. Mesmo assim, a decisão de investir depende dos **custos de pessoal e equipamento**, que não entraram no estudo. Como próximos passos, sugerimos **coletar dados reais**, como o tipo de pedido, a quantidade de lanches e quem desiste ao ver a fila, e **incluir os custos** pra comparar C2 e C5 também pelo lado financeiro.
>
> O modelo, os scripts e os resultados estão no GitHub do slide. As referências são o relatório do GB, o enunciado e a documentação do JaamSim."

## Slides 14 a 16: Demonstração em vídeo e encerramento (cerca de 1min20s com o vídeo)

> "Agora a demonstração. **Cenário 1** é a configuração de referência: 2 atendentes e 55% de pedidos tostados. [vídeo] Reparem na fila do balcão crescendo e nas desistências quando passa de 5 lanches.
>
> **Cenário 2**: 3 atendentes, mesma tostagem. A fila esvazia bem mais rápido.
>
> **Cenário 3**: 2 atendentes, mas 75% tostados, com mais carga na tostadeira."

Encerramento:

> "É isso. Obrigada, e ficamos à disposição pra perguntas."

## Dicas

- O vídeo é o que mais come tempo. Se passar dos 3 min, corte as respostas 3 e 4 do slide 12 pra só "sem diferença significativa".
- No slide 12, não leia o texto inteiro. Fale só o "sim" ou "não" e o número.
