from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.routes import router
from app.services.vector_db import vector_db
from app.services.embedding import embedding_service

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize critical services
    print("Starting up Disaster Memory Engine...")
    vector_db.initialize()
    vector_db.ensure_collection()
    embedding_service.initialize()
    yield
    print("Shutting down Disaster Memory Engine...")

app = FastAPI(
    title="Disaster Response Intelligence Backend",
    description="Mission-critical backend for disaster memory, retrieval, and decision support.",
    version="2.0.0",
    lifespan=lifespan
)

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
