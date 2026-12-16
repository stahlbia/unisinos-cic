# Deploy de ML: Templates e Checklist

Laboratório de IA | Semana 6 — Material Síntese

## 1. API com FastAPI

FastAPI é o framework recomendado para criar APIs de ML em Python: rápido, tipado,
com documentação automática.

### 1.1 Template de API para ML

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib

app = FastAPI(title="ML Model API", version="1.0")

# Carregar modelo na inicialização (não a cada requisição!)
model = joblib.load("model.pkl")

class PredictRequest(BaseModel):
    features: list[float]

class PredictResponse(BaseModel):
    prediction: float
    confidence: float = None

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    try:
        features = [request.features]  # sklearn espera 2D
        prediction = model.predict(features)[0]

        confidence = None
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(features)[0]
            confidence = float(max(probs))

        return PredictResponse(
            prediction=float(prediction),
            confidence=confidence
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Rodar: uvicorn main:app --host 0.0.0.0 --port 8000
```

## 2. Containerização com Docker

### 2.1 Dockerfile para ML

```dockerfile
# Use imagem slim para menor tamanho
FROM python:3.10-slim

# Diretório de trabalho
WORKDIR /app

# Copiar e instalar dependências primeiro (cache do Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código e modelo
COPY main.py .
COPY model.pkl .

# Não rodar como root (segurança)
RUN useradd -m appuser && chown -R appuser /app
USER appuser

# Expor porta
EXPOSE 8000

# Comando de inicialização
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 2.2 Comandos Docker Essenciais

```bash
# Construir imagem
docker build -t ml-api:v1 .

# Rodar container
docker run -d -p 8000:8000 --name ml-api ml-api:v1

# Ver logs
docker logs ml-api

# Parar e remover
docker stop ml-api && docker rm ml-api

# Com GPU (requer nvidia-container-toolkit)
docker run --gpus all -p 8000:8000 ml-api:v1
```

### 2.3 docker-compose.yml

```yaml
services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - MODEL_PATH=/app/model.pkl
    volumes:
      - ./models:/app/models  # Para atualizar modelo sem rebuild
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  prometheus:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
```

## 3. Monitoramento

### 3.1 Métricas com Prometheus

```python
from prometheus_fastapi_instrumentator import Instrumentator
from prometheus_client import Counter, Histogram
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class PredictRequest(BaseModel):
    features: list[float]

# Métricas customizadas
PREDICTIONS = Counter(
    "predictions_total",
    "Total de predições",
    ["model_version", "prediction_class"]
)

LATENCY = Histogram(
    "prediction_latency_seconds",
    "Latência das predições"
)

# Instrumentar FastAPI
Instrumentator().instrument(app).expose(app)

# Usar nas predições
@app.post("/predict")
def predict(request: PredictRequest):
    with LATENCY.time():
        features = [request.features]
        prediction = model.predict(features)[0]

    PREDICTIONS.labels(
        model_version="v1",
        prediction_class=str(prediction)
    ).inc()

    return {"prediction": float(prediction)}
```

### 3.2 Detectando Data Drift

Data drift ocorre quando a distribuição dos dados em produção muda em relação ao
treinamento. Monitore:

- Distribuição das features de entrada: média, variância, percentis
- Distribuição das predições: proporção de cada classe
- Performance (se labels disponíveis): accuracy ao longo do tempo

### 3.3 Logging Estruturado

```python
import logging
import json
import random
from datetime import datetime, timezone

# Configurar logging JSON
class JSONFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "request_id": getattr(record, "request_id", None)
        })

# Configurar logger
logger = logging.getLogger("ml_api")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
handler.setFormatter(JSONFormatter())
logger.addHandler(handler)

# Logar predições (amostragem de 1%)
def log_prediction(request_id, features, prediction, latency):
    if random.random() < 0.01:
        logger.info("prediction", extra={
            "request_id": request_id,
            "features": features[:5],
            "prediction": prediction,
            "latency_ms": latency * 1000
        })
```

## 4. Checklist de Pré-Produção

### 4.1 Código e Modelo

- [ ] Modelo versionado e rastreável (hash do commit, W&B artifact)
- [ ] Testes unitários para pré-processamento e pós-processamento
- [ ] Testes de integração para endpoint de predição
- [ ] Validação de schema de entrada/saída
- [ ] Tratamento de erros e exceções

### 4.2 Infraestrutura

- [ ] Dockerfile testado e otimizado
- [ ] Health check configurado
- [ ] Recursos adequados (CPU/memória/GPU)
- [ ] Variáveis de ambiente para configuração
- [ ] Secrets não hardcoded

### 4.3 Observabilidade

- [ ] Métricas de sistema (latência, throughput, erros)
- [ ] Métricas de modelo (distribuição de predições)
- [ ] Logging estruturado configurado
- [ ] Alertas para erros e anomalias
- [ ] Dashboard de monitoramento

### 4.4 Segurança

- [ ] Rate limiting configurado
- [ ] Autenticação/autorização se necessário
- [ ] Validação de entrada (tamanho, tipo, range)
- [ ] Container não roda como root

## 5. Troubleshooting Comum

| Problema | Solução |
| --- | --- |
| Container reinicia em loop | Verifique logs, aumente memória, corrija health check |
| Alta latência | Batch requests, otimize modelo (ONNX, quantização), cache |
| Modelo não carrega | Versão do framework, path do arquivo, permissões |
| OOM (Out of Memory) | Reduza batch size, use streaming, aumente recursos |
