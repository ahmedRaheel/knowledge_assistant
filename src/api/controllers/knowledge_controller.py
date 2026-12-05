from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from src.domain.models.knowledge import (
 KnowledgeRequest,
 KnowledgeResponse
)
from typing import Annotated

from src.usecase.interactors.ask_question import AskQuestion
from src.main.ioc.dependencies import (
 get_ask_question
)

router = APIRouter(
 prefix="/knowledge",
 tags=["Knowledge AI"]
)

AskQuestionDep = Annotated[
 AskQuestion,
 Depends(get_ask_question)
]


@router.post("/ask", response_model=KnowledgeResponse)
async def ask(
 request: KnowledgeRequest,
 use_case: AskQuestionDep
):
    if not request.question.strip():
        raise HTTPException(
            status_code=422,
            detail="Question is required"
        )
    return await use_case.execute(
         request.question
 )

@router.post("/stream")
async def stream(request: KnowledgeRequest, use_case: AskQuestionDep):
    if not request.question.strip():
        raise HTTPException(
            status_code=422,
            detail="Question is required"
            )
    return StreamingResponse(use_case.stream(request.question),media_type="text/plain")