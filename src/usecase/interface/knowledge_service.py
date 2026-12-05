from typing import Protocol, AsyncIterator
from src.domain.models.knowledge import  KnowledgeResponse

class KnowledgeService(Protocol):

    async def ask(self, question : str) -> KnowledgeResponse: ...
    def stream(self,  question: str) -> AsyncIterator[str]:  ...
