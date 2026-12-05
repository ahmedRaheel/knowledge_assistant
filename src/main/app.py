from contextlib import asynccontextmanager
from fastapi import APIRouter, FastAPI
from src.infrastructure.adopters.langchain_adapter import  LangchainKnowledgeService
from src.api.controllers.knowledge_controller import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.knowledge_service = (
        await LangchainKnowledgeService.create()
    )
    yield

app = FastAPI(title="Knowledge Assistant", lifespan=lifespan)

app.include_router(router, prefix="/api/v1")

@app.get("/health")
async def health():
    return {"status": "healthy"}


