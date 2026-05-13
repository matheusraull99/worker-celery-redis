from fastapi import FastAPI
from pydantic import BaseModel
from tasks import processar_relatorio, enviar_email, limpar_cache

app = FastAPI(title="Celery Worker API")

class RelatorioIn(BaseModel):
    nome: str
    periodo: str

@app.post("/tarefas/relatorio", tags=["Tasks"])
def enfileirar_relatorio(data: RelatorioIn):
    task = processar_relatorio.delay(data.model_dump())
    return {"task_id": task.id, "status": "enfileirado"}

@app.post("/tarefas/email", tags=["Tasks"])
def enfileirar_email(destinatario: str, assunto: str):
    task = enviar_email.delay(destinatario, assunto)
    return {"task_id": task.id}

@app.get("/tarefas/{task_id}", tags=["Tasks"])
def status_tarefa(task_id: str):
    from celery.result import AsyncResult
    from tasks import app as celery_app
    r = AsyncResult(task_id, app=celery_app)
    return {"task_id": task_id, "status": r.status, "result": r.result if r.ready() else None}
