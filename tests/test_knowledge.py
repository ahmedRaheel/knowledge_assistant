import httpx
import pytest
import asyncio
from src.usecase.interactors.ask_question import AskQuestion
from src.domain.models.knowledge import KnowledgeResponse


class FakeKnowledgeService:
    async def ask(self, question):
        return KnowledgeResponse(
            answer="Refunds within 14 days.",
            sources=["refund-policy"]
        )
    async def stream(self, question):
        yield "Refunds "
        yield "within 14 days."
    def test_ask_question():
        use_case = AskQuestion(
            FakeKnowledgeService()
        )
       
        result = asyncio.run(
                use_case.execute(
                    "What is the refund policy?"
                )
            )
        assert result.answer == (
            "Refunds within 14 days."
        )
        assert result.sources == [
            "refund-policy"
        ]
def test_empty_question():
    use_case = AskQuestion(
        FakeKnowledgeService()
    )
    with pytest.raises(ValueError):
        asyncio.run(
            use_case.execute(" ")
        )
def test_stream():
    use_case = AskQuestion(
        FakeKnowledgeService()
    )
    async def collect():
        chunks = []
        async for chunk in use_case.stream("Refund policy?"):
            chunks.append(chunk)
        return "".join(chunks)
    result = asyncio.run(collect())
    assert result == (
        "Refunds within 14 days."
    )
