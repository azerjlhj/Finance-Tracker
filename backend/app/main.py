from fastapi import FastAPI
from app.routers import categories, transactions

app = FastAPI(title="Finance Tracker API")
app.include_router(categories.router)
app.include_router(transactions.router)

# An endpoint 
@app.get("/api/health")     # Instructs FastAPI to execute function below whenever it receives an HTTP GET req at /api/health

# An endpoint function
def health_check():
    return {"status": "ok"}
