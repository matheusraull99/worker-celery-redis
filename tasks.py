import time, random
from celery import Celery

app = Celery("tasks", broker="redis://localhost:6379/0", backend="redis://localhost:6379/1")
app.conf.task_serializer = "json"

@app.task(bind=True, max_retries=3)
def processar_relatorio(self, dados: dict) -> dict:
    try:
        print(f"  Processando relatório: {dados.get('nome')}")
        time.sleep(random.uniform(1, 3))
        return {"status": "ok", "registros": random.randint(100, 999), "nome": dados["nome"]}
    except Exception as exc:
        raise self.retry(exc=exc, countdown=5)

@app.task
def enviar_email(destinatario: str, assunto: str) -> dict:
    time.sleep(0.5)
    print(f"  Email enviado → {destinatario}: {assunto}")
    return {"sent": True, "to": destinatario}

@app.task
def limpar_cache() -> dict:
    time.sleep(0.2)
    n = random.randint(10, 100)
    print(f"  Cache limpo: {n} entradas")
    return {"cleared": n}
