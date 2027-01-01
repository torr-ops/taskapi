from fastapi import FastAPI

app = FastAPI(title="Gestor de tareas")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "API de tareas funcionando."}

