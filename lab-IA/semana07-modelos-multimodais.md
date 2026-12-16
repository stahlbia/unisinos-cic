# Modelos Multimodais: Do CLIP aos VLMs

Laboratório de IA | Semana 7 — Material Síntese

## 1. Introdução a Modelos Multimodais

Modelos multimodais processam e relacionam diferentes tipos de dados (imagem,
texto, áudio). O avanço-chave foi aprender representações alinhadas em um espaço
vetorial comum, permitindo operações cross-modal como busca de imagens por
texto.

## 2. CLIP (Contrastive Language-Image Pre-training)

CLIP aprende a alinhar embeddings de imagem e texto através de treinamento
contrastivo em 400M de pares imagem-texto da web.

### 2.1 Arquitetura

- **Image Encoder:** ViT ou ResNet que mapeia imagem para vetor de embedding
- **Text Encoder:** Transformer que mapeia texto para vetor de mesma dimensão
- **Projeção Linear:** Projeta ambos para espaço de embedding compartilhado

### 2.2 Treinamento Contrastivo (InfoNCE Loss)

Dado um batch de N pares (imagem, texto), o objetivo é:

- Maximizar similaridade coseno entre pares corretos (diagonal)
- Minimizar similaridade entre pares incorretos (off-diagonal)

```
L = -log(exp(sim(I,T)/τ) / Σexp(sim(I,Tj)/τ))
```

### 2.3 Zero-Shot Classification

CLIP permite classificar imagens em classes nunca vistas durante o treinamento,
apenas descrevendo as classes em texto.

```
Processo:
1. Criar prompts de texto para cada classe:
   "a photo of a cat", "a photo of a dog", ...
2. Computar embeddings de texto para cada classe
3. Para uma nova imagem:
   - Computar embedding da imagem
   - Calcular similaridade coseno com cada embedding de classe
   - Predição = classe com maior similaridade
```

## 3. Variantes e Evoluções do CLIP

| Modelo | Inovação |
| --- | --- |
| OpenCLIP | Reimplementação open-source treinada em LAION-5B (5 bilhões de pares) |
| SigLIP | Usa sigmoid loss em vez de softmax, mais eficiente para batches grandes |
| BLIP | Adiciona decoder para geração de captions, multimodal encoder-decoder |
| BLIP-2 | Q-Former para conectar encoder visual congelado a LLM congelado |

## 4. Vision-Language Models (VLMs)

VLMs conectam encoders visuais a LLMs, permitindo conversas sobre imagens,
análise de documentos, e raciocínio visual.

### 4.1 Arquitetura Típica de VLM

1. **Visual Encoder:** CLIP ViT ou similar, geralmente congelado
2. **Projection Layer:** MLP que mapeia embeddings visuais para dimensão do LLM
3. **LLM Backbone:** LLaMA, Vicuna, ou similar, processa tokens visuais + textuais
4. **Instruction Tuning:** Fine-tuning em dados de instrução visual

### 4.2 Exemplos de VLMs

| Modelo | Base | Características |
| --- | --- | --- |
| LLaVA | CLIP + Vicuna | Open-source, dados gerados por GPT-4 |
| GPT-4V | Proprietário (OpenAI) | Estado da arte, multimodal nativo |
| Claude 3 | Proprietário (Anthropic) | Forte em análise de documentos |
| Qwen-VL | Qwen + ViT | Open-source, forte em OCR |

## 5. Código: Usando CLIP

```python
import torch
from PIL import Image
from transformers import CLIPProcessor, CLIPModel

# Carregar modelo
model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

# Preparar imagem e textos
image = Image.open("photo.jpg")
texts = ["a photo of a cat", "a photo of a dog", "a photo of a car"]

# Processar
inputs = processor(text=texts, images=image, return_tensors="pt", padding=True)

# Forward
with torch.no_grad():
    outputs = model(**inputs)

# Similaridades (zero-shot classification)
logits_per_image = outputs.logits_per_image  # [1, num_texts]
probs = logits_per_image.softmax(dim=1)

print(f"Probabilidades: {probs}")
print(f"Predição: {texts[probs.argmax()]}")

# Para image-text retrieval
image_embeds = outputs.image_embeds  # [1, embed_dim]
text_embeds = outputs.text_embeds    # [num_texts, embed_dim]

# Similaridade coseno
similarity = torch.nn.functional.cosine_similarity(
    image_embeds, text_embeds
)
```

## 6. Benchmarks de Avaliação

| Benchmark | O que Avalia |
| --- | --- |
| VQA | Visual Question Answering: responder perguntas sobre imagens |
| COCO Captions | Geração de legendas para imagens |
| MMMU | Perguntas multi-disciplina que requerem conhecimento + visão |
| Flickr30k/MSCOCO | Image-text retrieval: busca cross-modal |

## 7. Aplicações Práticas

- **Busca de imagens por texto:** encontrar imagens relevantes para uma query textual
- **Zero-shot classification:** classificar sem treinar especificamente
- **Geração de captions:** descrever automaticamente imagens
- **Visual QA:** responder perguntas sobre imagens/documentos
- **OCR + compreensão:** extrair e interpretar texto de documentos
- **Assistentes visuais:** chatbots que entendem imagens
