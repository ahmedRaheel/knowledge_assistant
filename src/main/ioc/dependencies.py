from fastapi import Request
from src.usecase.interactors.ask_question import (
 AskQuestion
)

def get_ask_question(
 request: Request
) -> AskQuestion:
 return AskQuestion(
     service=request.app.state.knowledge_service
 )

