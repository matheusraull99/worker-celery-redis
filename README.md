# Worker Celery + Redis

> 🔴 Sênior — Processamento assíncrono de tarefas com Celery, Redis e API FastAPI

## Diagrama

```mermaid
flowchart TD
    A([FastAPI]) -->|.delay| B[Redis Broker]
    B --> C[Celery Worker]
    C --> D{Task}
    D -->|processar_relatorio| E[CPU-bound job]
    D -->|enviar_email| F[IO-bound job]
    D -->|limpar_cache| G[Manutenção]
    E & F & G --> H[Redis Backend]
    A -->|GET /tarefas/id| H
    H -->|resultado| A
```

## Tecnologias

- Python 3.11+
- Celery 5
- Redis
- FastAPI
- Docker (Redis)

## Como usar

```bash
# 1. Subir Redis
docker compose up -d
# 2. Instalar deps
pip install -r requirements.txt
# 3. Worker
celery -A tasks worker --loglevel=info
# 4. API (outro terminal)
uvicorn api:app --reload
```

## Estrutura

```
worker-celery-redis/
├── tasks.py
├── api.py
├── docker-compose.yml
└── requirements.txt
```
