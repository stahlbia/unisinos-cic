# Checklist de Boas Práticas em Deep Learning

Laboratório de IA | Semana 2 — Material Síntese

Este documento apresenta um checklist prático das boas práticas essenciais para
desenvolvimento profissional de projetos de deep learning, incluindo
reprodutibilidade, organização de código, tracking de experimentos e debugging
sistemático.

## 1. Reprodutibilidade

Garantir que experimentos possam ser reproduzidos exatamente é fundamental para
pesquisa e desenvolvimento profissional.

### 1.1 Fixando Seeds Aleatórias

```python
import random
import numpy as np
import torch

def set_seed(seed=42):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    # Para determinismo completo (pode reduzir performance)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
```

### 1.2 Versionamento

- **Código:** Git com commits semânticos e branches por experimento
- **Dados:** DVC (Data Version Control) para datasets grandes
- **Modelos:** MLflow Model Registry ou Weights & Biases Artifacts
- **Ambiente:** requirements.txt ou environment.yml com versões exatas

## 2. Organização de Código

### 2.1 Estrutura de Projeto Recomendada

```text
projeto/
├── configs/           # Arquivos YAML/JSON de configuração
│   ├── model.yaml
│   └── train.yaml
├── data/              # Scripts de processamento de dados
│   ├── dataset.py
│   └── transforms.py
├── models/            # Definições de arquitetura
│   └── network.py
├── trainers/          # Lógica de treinamento
│   └── trainer.py
├── utils/             # Funções auxiliares
│   ├── metrics.py
│   └── visualization.py
├── scripts/           # Scripts executáveis
│   ├── train.py
│   └── evaluate.py
├── notebooks/         # Exploração e análise
├── tests/             # Testes unitários
├── requirements.txt
└── README.md
```

### 2.2 Configurações Externalizadas

Use arquivos YAML para hiperparâmetros em vez de hardcoding:

```yaml
# config.yaml
model:
  name: resnet50
  num_classes: 10
  pretrained: true
training:
  batch_size: 32
  learning_rate: 0.001
  epochs: 100
  optimizer: adam
data:
  train_path: ./data/train
  val_path: ./data/val
  augmentation: true
```

## 3. Tracking de Experimentos

### 3.1 Weights & Biases (Recomendado)

```python
import wandb

# Inicializar run
run = wandb.init(
    project="meu-projeto",
    config={
        "learning_rate": 0.001,
        "batch_size": 32,
        "architecture": "ResNet50"
    }
)

# Durante treinamento
for epoch in range(epochs):
    train_loss = train_one_epoch()
    val_loss, val_acc = validate()

    wandb.log({
        "train_loss": train_loss,
        "val_loss": val_loss,
        "val_accuracy": val_acc,
        "epoch": epoch
    })

# Salvar modelo
wandb.save("model.pt")
wandb.finish()
```

### 3.2 O que Registrar

- **Hiperparâmetros:** learning rate, batch size, arquitetura, optimizer
- **Métricas:** loss (train/val), accuracy, precision, recall, F1
- **Sistema:** GPU utilization, memória, tempo por epoch
- **Artefatos:** checkpoints, curvas de aprendizado, exemplos de predições
- **Código:** commit hash, diff do código

## 4. Checkpointing Robusto

```python
import torch

def save_checkpoint(model, optimizer, epoch, metrics, config, path):
    checkpoint = {
        'epoch': epoch,
        'model_state_dict': model.state_dict(),
        'optimizer_state_dict': optimizer.state_dict(),
        'metrics': metrics,
        'config': config  # suas configurações
    }
    torch.save(checkpoint, path)

def load_checkpoint(model, optimizer, path):
    checkpoint = torch.load(path)
    model.load_state_dict(checkpoint['model_state_dict'])
    optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
    return checkpoint['epoch'], checkpoint['metrics']

# Estratégia de salvamento
# 1. Sempre salvar último checkpoint
save_checkpoint(model, optimizer, epoch, metrics, config, 'last.pt')

# 2. Salvar melhor baseado em métrica
if val_acc > best_val_acc:
    best_val_acc = val_acc
    save_checkpoint(model, optimizer, epoch, metrics, config, 'best.pt')

# 3. Salvar a cada N epochs (opcional)
if epoch % 10 == 0:
    save_checkpoint(model, optimizer, epoch, metrics, config, f'epoch_{epoch}.pt')
```

## 5. PyTorch Lightning

PyTorch Lightning estrutura seu código e elimina boilerplate, fornecendo callbacks,
logging e treinamento distribuído de graça.

```python
import torch
import torch.nn.functional as F
import pytorch_lightning as pl
from pytorch_lightning.callbacks import EarlyStopping, ModelCheckpoint
from pytorch_lightning.loggers import WandbLogger

class LitModel(pl.LightningModule):
    def __init__(self, model, learning_rate=1e-3):
        super().__init__()
        self.model = model
        self.learning_rate = learning_rate
        self.save_hyperparameters(ignore=['model'])

    def forward(self, x):
        return self.model(x)

    def training_step(self, batch, batch_idx):
        x, y = batch
        y_hat = self(x)
        loss = F.cross_entropy(y_hat, y)
        self.log('train_loss', loss)
        return loss

    def validation_step(self, batch, batch_idx):
        x, y = batch
        y_hat = self(x)
        loss = F.cross_entropy(y_hat, y)
        acc = (y_hat.argmax(dim=1) == y).float().mean()
        self.log('val_loss', loss)
        self.log('val_acc', acc)

    def configure_optimizers(self):
        return torch.optim.Adam(self.parameters(), lr=self.learning_rate)

# Treinamento
lit_model = LitModel(model)

trainer = pl.Trainer(
    max_epochs=100,
    accelerator='gpu',
    callbacks=[
        EarlyStopping(monitor='val_loss', patience=10),
        ModelCheckpoint(monitor='val_acc', mode='max')
    ],
    logger=WandbLogger(project='meu-projeto')
)

trainer.fit(lit_model, train_loader, val_loader)
```

## 6. Debugging Sistemático

### 6.1 Checklist de Debugging

- **Overfit em 1 batch:** Se não consegue decorar 10 exemplos, há bug no código
- **Verificar shapes:** Use asserts para validar dimensões em cada etapa
- **Visualizar dados:** Plote amostras após augmentation para verificar
- **Gradientes:** Checar se gradientes fluem (não são NaN ou zero)
- **Learning rate:** Teste diferentes valores; LR finder pode ajudar

### 6.2 Sinais de Problemas

| Sintoma | Possível Causa |
| --- | --- |
| Loss não diminui | LR muito alto/baixo, bug no data loading, labels errados |
| Loss = NaN | LR muito alto, divisão por zero, log de número ≤ 0 |
| Train loss desce, val sobe | Overfitting — adicione regularização, augmentation |
| Accuracy estagnada em ~random | Modelo não aprende — verifique gradientes, arquitetura |

## 7. Checklist Pré-Experimento

Antes de iniciar um experimento, verifique:

- [ ] Seeds fixadas para reprodutibilidade
- [ ] Configurações em arquivo externo (não hardcoded)
- [ ] Tracking de experimentos configurado (W&B/MLflow)
- [ ] Checkpointing implementado (best + last)
- [ ] Separação correta train/val/test
- [ ] Data augmentation apenas no treino
- [ ] Verificação de overfit em batch pequeno
- [ ] Commit do código antes de rodar
- [ ] Recursos computacionais adequados reservados
