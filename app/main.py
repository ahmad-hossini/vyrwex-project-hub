from fastapi import FastAPI

app = FastAPI(title="DevPulse API")

@app.get("/health")
def health_check():
    return {"status": "online"}