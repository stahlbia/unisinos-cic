# Transformers do Zero ao ViT

Laboratório de IA | Semana 3 — Material Síntese

## 1. Introdução aos Transformers

A arquitetura Transformer, introduzida no paper "Attention Is All You Need" (2017),
revolucionou o campo de deep learning. Diferente de RNNs que processam
sequências de forma serial, Transformers processam todas as posições em paralelo
usando mecanismos de atenção, permitindo capturar dependências de longo
alcance de forma eficiente.

## 2. O Mecanismo de Self-Attention

Self-attention permite que cada posição em uma sequência "atenda" a todas as
outras posições, aprendendo quais são mais relevantes para cada contexto.

### 2.1 Query, Key, Value (Q, K, V)

Para cada posição, o modelo computa três vetores através de projeções lineares
aprendidas:

- **Query (Q):** "O que estou procurando?" — representa a consulta da posição atual
- **Key (K):** "O que eu tenho para oferecer?" — representa o conteúdo de cada posição
- **Value (V):** "Qual informação eu carrego?" — a informação efetivamente transferida

### 2.2 Scaled Dot-Product Attention

A fórmula fundamental do attention:

```
Attention(Q, K, V) = softmax(QKᵀ / √d_k) × V
```

- `QKᵀ`: produto escalar entre queries e keys (scores de atenção)
- `√d_k`: fator de escala para estabilidade (d_k = dimensão das keys)
- `softmax`: normaliza os scores para somar 1 (pesos de atenção)
- `× V`: média ponderada dos values pelos pesos de atenção

### 2.3 Multi-Head Attention

Em vez de um único attention, usamos múltiplas "heads" em paralelo, cada uma
com suas próprias projeções Q, K, V. Isso permite ao modelo capturar diferentes
tipos de relações simultaneamente (sintáticas, semânticas, etc.). Os outputs são
concatenados e projetados de volta à dimensão original.

```
MultiHead(Q, K, V) = Concat(head₁, ..., headₕ) × Wᴼ
onde headᵢ = Attention(Q × Wᵢᴼ, K × Wᵢᴷ, V × Wᵢᵛ)
```

## 3. Componentes do Transformer

### 3.1 Positional Encoding

Como attention é permutation-invariant (não distingue ordem), adicionamos
informação posicional através de vetores de posição. O paper original usa funções
senoidais de diferentes frequências; modelos modernos frequentemente usam
embeddings posicionais aprendidos.

### 3.2 Feed-Forward Network

Após o attention, cada posição passa por uma rede feed-forward idêntica mas
aplicada independentemente: `FFN(x) = max(0, xW₁ + b₁)W₂ + b₂`. Tipicamente a
dimensão interna é 4x maior que d_model.

### 3.3 Layer Normalization e Residual Connections

Cada sub-camada (attention e FFN) é envolvida por uma conexão residual seguida
de layer norm: `output = LayerNorm(x + Sublayer(x))`. Isso estabiliza o treinamento de
redes profundas e facilita o fluxo de gradientes.

## 4. Tokenização

Tokenização converte texto em sequências de inteiros que o modelo pode
processar. Diferentes estratégias afetam eficiência e cobertura.

| Método | Como Funciona | Usado Por |
| --- | --- | --- |
| BPE | Merge iterativo de pares de bytes mais frequentes até atingir vocab size | GPT-2, GPT-3, GPT-4 |
| WordPiece | Similar ao BPE mas usa likelihood para decidir merges | BERT, DistilBERT |
| SentencePiece | Trata texto como sequência de bytes, language-agnostic | T5, LLaMA, modelos multilíngues |

## 5. Variantes de Arquitetura

### 5.1 Encoder-Only (BERT)

Usa apenas o encoder com atenção bidirecional — cada posição pode atender a
todas as outras. Ideal para tarefas de compreensão: classificação, NER, question
answering extractivo. Pré-treinado com Masked Language Modeling (MLM).

### 5.2 Decoder-Only (GPT)

Usa apenas o decoder com atenção causal (mascarada) — cada posição só atende
às anteriores. Ideal para geração de texto. Pré-treinado com next token prediction.
Base de todos os LLMs modernos (GPT-4, Claude, LLaMA).

### 5.3 Encoder-Decoder (T5)

Arquitetura completa original. Encoder processa a entrada, decoder gera a saída
com cross-attention ao encoder. Ideal para tarefas seq2seq: tradução, sumarização,
question answering generativo.

## 6. Vision Transformer (ViT)

O Vision Transformer aplica a arquitetura Transformer a imagens, demonstrando
que attention pode substituir convoluções em visão computacional.

### 6.1 Processo

1. **Patchify:** divide a imagem em patches (tipicamente 16×16 pixels)
2. **Linear Projection:** cada patch é achatado e projetado para d_model
3. **Add Positional Embeddings:** adiciona informação de posição espacial
4. **Prepend [CLS] Token:** token especial para classificação
5. **Transformer Encoder:** processa a sequência de patches
6. **Classification Head:** MLP no [CLS] token para predição

### 6.2 ViT vs CNN

| | ViT | CNN |
| --- | --- | --- |
| Receptive field | Atenção global desde a primeira camada | Receptive field cresce gradualmente |
| Dados | Precisa de mais dados para treinar bem | Inductive bias ajuda com poucos dados |
| Escala | Escala melhor com mais dados/compute | Mais eficiente em escala menor |

## 7. Exemplo de Código com Hugging Face

```python
from transformers import AutoTokenizer, AutoModel
import torch

# Carregar tokenizer e modelo BERT
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
model = AutoModel.from_pretrained("bert-base-uncased")

# Tokenizar texto
text = "Transformers are amazing!"
inputs = tokenizer(text, return_tensors="pt")
print(f"Tokens: {tokenizer.convert_ids_to_tokens(inputs['input_ids'][0])}")

# Forward pass
with torch.no_grad():
    outputs = model(**inputs)
    # outputs.last_hidden_state: [batch, seq_len, hidden_dim]
    # outputs.pooler_output: [batch, hidden_dim] (CLS token)

# Para ViT
from transformers import ViTImageProcessor, ViTModel
from PIL import Image

processor = ViTImageProcessor.from_pretrained("google/vit-base-patch16-224")
vit_model = ViTModel.from_pretrained("google/vit-base-patch16-224")

image = Image.open("image.jpg")
inputs = processor(images=image, return_tensors="pt")

with torch.no_grad():
    outputs = vit_model(**inputs)
    # outputs.last_hidden_state: [batch, num_patches+1, hidden_dim]
```

## 8. Conceitos-Chave para Revisão

- Self-attention permite capturar dependências globais em paralelo
- Q, K, V são projeções aprendidas que definem a interação entre posições
- Multi-head permite capturar diferentes tipos de relações
- Positional encoding adiciona informação de ordem/posição
- Encoder-only (BERT) para compreensão, decoder-only (GPT) para geração
- ViT trata imagens como sequências de patches
