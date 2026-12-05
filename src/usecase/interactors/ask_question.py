from typing import AsyncIterator

from src.usecase.interface.knowledge_service import (
    KnowledgeService
)

from src.domain.models.knowledge import (
    KnowledgeResponse
)

class  AskQuestion:
    def __init__(self, service: KnowledgeService):
        self.service = service

    async def execute(self, question: str) -> KnowledgeResponse:
        if not question.strip():
            raise ValueError("Question is required")

        answer = await self.service.ask(question)
        return answer

    async def stream(self, question: str) -> AsyncIterator[str]:
        if not question.strip():
                raise ValueError("Question is required")
        async for chunks in self.service.stream(question):
             yield chunks
             
             
        



    