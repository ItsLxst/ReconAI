from fastapi import FastAPI

app = FastAPI(title="ReconAI API")


@app.get("/health")
def health():
    return {"status": "ok"}