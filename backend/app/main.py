from fastapi import FastAPI

app = FastAPI(title="Finance Tracker API")

# An endpoint 
@app.get("/api/health")     # Instructs FastAPI to execute function below whenever it receives an HTTP GET req at /api/health

# An endpoint function
def health_check():
    return {"status": "ok"}
