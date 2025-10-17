from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok", "service": "PositivePrabhakar Agent"}

@app.get("/")
def home():
    return {"message": "Welcome to Positive Prabhakar – Global Positive Movement!"}
