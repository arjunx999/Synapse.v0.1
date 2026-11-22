from fastapi import FastAPI

app = FastAPI(
    title="Synapse API",
    description="Graph-Enhanced Multi-Hop Scientific Information Retrieval",
    version="0.1.0"
)


@app.get("/")
def root():
    return {"message": "Welcome to Synapse API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
