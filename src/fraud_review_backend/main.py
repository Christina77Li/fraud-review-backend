from fastapi import FastAPI

app = FastAPI(title="Fraud Review Backend")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}