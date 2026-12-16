# LLMs e Geração de Texto

Laboratório de IA | Semana 4 — Material Síntese

## 1. O que são Large Language Models

Large Language Models (LLMs) são modelos autorregressivos baseados em
Transformer treinados para prever o próximo token em uma sequência. Apesar do
objetivo simples, o treinamento em escala massiva resulta em capacidades
emergentes impressionantes.

### 1.1 Modelagem Autorregressiva

```
P(x₁...xₙ) = P(x₁) × P(x₂|x₁) × ... × P(xₙ|x₁...xₙ₋₁)
```

## 2. Estratégias de Geração

| Estratégia | Como Funciona | Quando Usar |
| --- | --- | --- |
| Greedy | Sempre escolhe o token mais provável | Raramente. Tende a ser repetitivo. |
| Beam Search | Mantém k sequências mais prováveis em paralelo | Tradução, tarefas com resposta correta única |
| Top-k | Amostra apenas dos k tokens mais prováveis | k=40-100 típico |
| Top-p (nucleus) | Amostra do menor conjunto com prob cumulativa >= p | p=0.9-0.95. Padrão na prática. |

### 2.1 Temperatura

A temperatura T escala os logits antes do softmax: `softmax(logits/T)`

- **T < 1 (0.2-0.5):** Mais determinístico, conservador
- **T = 1:** Distribuição original do modelo
- **T > 1 (1.2-1.5):** Mais aleatório, criativo

## 3. Fine-tuning e Alinhamento

### 3.1 Full Fine-tuning vs LoRA

- **Full Fine-tuning:** Atualiza todos os pesos. Caro mas eficaz.
- **LoRA:** Adiciona matrizes de baixo rank treináveis. Muito mais eficiente em memória.

### 3.2 RLHF (Reinforcement Learning from Human Feedback)

Processo para alinhar LLMs com preferências humanas:

1. **SFT:** Fine-tuning supervisionado em demonstrações de alta qualidade
2. **Reward Model:** Treinar modelo que prevê preferências humanas
3. **PPO:** Otimizar LLM para maximizar recompensa com regularização KL

## 4. Técnicas de Prompting

| Técnica | Descrição e Exemplo |
| --- | --- |
| Zero-shot | Descreve a tarefa sem exemplos. "Classifique o sentimento: [texto]". |
| Few-shot | Fornece exemplos no prompt. "Texto: ótimo -> positivo. Texto: ruim -> negativo. Texto: [novo] -> ?". |
| Chain-of-Thought | Pede raciocínio passo a passo. "Pense passo a passo" ou exemplos com raciocínio explícito. |
| Self-Consistency | Gera múltiplas respostas com CoT e vota na mais frequente. Melhora raciocínio. |

## 5. Código: Geração com Hugging Face

```python
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

model_name = "meta-llama/Llama-2-7b-chat-hf"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float16,
    device_map="auto"
)

prompt = "Explique machine learning em uma frase:"
inputs = tokenizer(prompt, return_tensors="pt").to("cuda")

outputs = model.generate(
    **inputs,
    max_new_tokens=50,
    temperature=0.7,
    top_p=0.9,
    do_sample=True,
    pad_token_id=tokenizer.eos_token_id
)

response = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(response)
```

## 6. Limitações dos LLMs

- **Alucinações:** Geram informações plausíveis mas incorretas
- **Sem memória persistente:** Cada conversa começa do zero
- **Cutoff de conhecimento:** Não sabem eventos após data de treinamento
- **Context window limitado:** Não processam documentos muito longos
- **Prompt injection:** Vulneráveis a manipulação via prompts adversariais

## 7. Parâmetros de Geração Recomendados

| Caso de Uso | Temperatura | Top-p |
| --- | --- | --- |
| Código / Factual | 0.2 - 0.4 | 0.9 |
| Conversacional | 0.7 - 0.8 | 0.9 - 0.95 |
| Criativo / Brainstorm | 0.9 - 1.2 | 0.95 - 1.0 |
