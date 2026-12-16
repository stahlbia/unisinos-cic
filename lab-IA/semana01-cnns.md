# CNNs na Prática

Laboratório de IA | Semana 1 — Material Síntese

## 1. Introdução às Redes Neurais Convolucionais

As Redes Neurais Convolucionais (CNNs) são a arquitetura fundamental para tarefas
de visão computacional. Diferente de redes totalmente conectadas, CNNs exploram
a estrutura espacial das imagens através de operações de convolução, que detectam
padrões locais independentemente de sua posição na imagem.

O princípio fundamental é a hierarquia de features: camadas iniciais aprendem
detectores de bordas e texturas simples, camadas intermediárias combinam essas
features em padrões mais complexos (olhos, rodas, janelas), e camadas finais
reconhecem objetos completos.

## 2. Componentes Fundamentais

### 2.1 Camada Convolucional

A operação de convolução aplica filtros (kernels) que deslizam sobre a imagem,
computando o produto escalar entre o filtro e cada região local. Cada filtro aprende a
detectar um padrão específico.

- **Kernel/Filtro:** matriz de pesos aprendíveis (tipicamente 3x3 ou 5x5)
- **Stride:** passo do deslocamento do filtro (1 = pixel a pixel, 2 = pula 1)
- **Padding:** adição de zeros nas bordas para controlar dimensão de saída
- **Feature Map:** saída da convolução, uma ativação para cada posição

### 2.2 Camada de Pooling

Pooling reduz a dimensionalidade espacial, diminuindo parâmetros e computação,
além de fornecer invariância a pequenas translações. O Max Pooling (mais comum)
seleciona o valor máximo em cada região; Average Pooling calcula a média.

### 2.3 Funções de Ativação

- **ReLU:** `f(x) = max(0, x)` — padrão em CNNs, resolve vanishing gradient
- **Leaky ReLU:** `f(x) = max(0.01x, x)` — evita "dying ReLU"
- **GELU:** usado em Transformers, suave e diferenciável

## 3. Arquiteturas Clássicas e Modernas

| Arquitetura | Características | Quando Usar |
| --- | --- | --- |
| VGG | Blocos de conv 3x3 empilhadas. Simples e uniforme. | Baseline, extração de features intermediárias |
| ResNet | Skip connections resolvem vanishing gradient. Muito profunda (50-152 layers). | Escolha padrão para transfer learning. ResNet50 é o sweet spot. |
| EfficientNet | Scaling composto (profundidade, largura, resolução). Melhor tradeoff accuracy/FLOPS. | Quando eficiência importa. EfficientNet-B0 a B7. |
| ConvNeXt | CNN modernizada com técnicas de ViT. Compete com Transformers. | Estado da arte em CNNs puras. |

## 4. Data Augmentation

Data augmentation é essencial quando você tem dados limitados. Transformações
aplicadas durante o treinamento aumentam artificialmente a diversidade do dataset,
melhorando a generalização do modelo.

### 4.1 Transformações Geométricas

- **Horizontal/Vertical Flip:** espelhamento (cuidado com texto e orientação)
- **Random Rotation:** rotação em ângulo aleatório (±15° a ±45°)
- **Random Crop:** recorta região aleatória e redimensiona
- **Scale/Zoom:** variação de escala (0.8x a 1.2x)

### 4.2 Transformações de Cor

- **Color Jitter:** variação de brilho, contraste, saturação, matiz
- **Grayscale:** conversão aleatória para escala de cinza
- **Normalize:** normalização com média e desvio padrão do ImageNet

### 4.3 Técnicas Avançadas

- **Mixup:** combina duas imagens e seus labels linearmente
- **CutMix:** recorta região de uma imagem e cola em outra
- **Cutout/Random Erasing:** remove regiões aleatórias da imagem
- **AutoAugment/RandAugment:** políticas de augmentation aprendidas/aleatórias

## 5. Transfer Learning e Fine-tuning

Transfer learning aproveita conhecimento aprendido em um dataset grande
(tipicamente ImageNet) para uma tarefa com menos dados. Fine-tuning é o
processo de adaptar esses pesos pré-treinados.

### 5.1 Estratégias de Fine-tuning

- **Feature Extraction:** congela todas as camadas convolucionais, treina apenas o classificador final
- **Fine-tuning Parcial:** congela camadas iniciais, treina camadas finais (mais comumente usada)
- **Fine-tuning Completo:** treina todas as camadas com learning rate menor

### 5.2 Boas Práticas

- Use learning rate 10-100x menor que o treinamento do zero (ex: 1e-4 ou 1e-5)
- Aplique learning rate diferenciado: menor nas camadas iniciais, maior nas finais
- Comece congelando, depois descongele gradualmente se precisar de mais capacidade
- Use a mesma normalização do pré-treinamento (mean/std do ImageNet)
- Se seu domínio é muito diferente (ex: imagens médicas), considere descongelar mais cedo

## 6. Exemplo de Código em PyTorch

Fine-tuning de ResNet50 para classificação customizada:

```python
import torch
import torch.nn as nn
import torchvision.models as models
import torchvision.transforms as transforms

# Carregar modelo pré-treinado
model = models.resnet50(weights='IMAGENET1K_V2')

# Congelar camadas iniciais
for param in model.parameters():
    param.requires_grad = False

# Substituir classificador final
num_classes = 10  # seu número de classes
model.fc = nn.Linear(model.fc.in_features, num_classes)

# Data augmentation para treinamento
train_transform = transforms.Compose([
    transforms.RandomResizedCrop(224),
    transforms.RandomHorizontalFlip(),
    transforms.ColorJitter(brightness=0.2, contrast=0.2),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406],
                         [0.229, 0.224, 0.225])
])

# Otimizador apenas para parâmetros treináveis
optimizer = torch.optim.Adam(
    filter(lambda p: p.requires_grad, model.parameters()),
    lr=1e-4
)
```

## 7. Checklist de Implementação

- [ ] Verificar dimensões de entrada esperadas pelo modelo (224x224 para maioria)
- [ ] Aplicar normalização correta (ImageNet stats para modelos pré-treinados)
- [ ] Usar augmentation apenas no treino, não na validação/teste
- [ ] Monitorar tanto loss de treino quanto de validação para detectar overfitting
- [ ] Usar early stopping baseado na métrica de validação
- [ ] Salvar o melhor checkpoint, não apenas o último
- [ ] Visualizar algumas predições para sanity check qualitativo
