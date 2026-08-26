"""
Services: öffentliche Funktionen, aber ohne FastAPI
"""
from dto import QuestionRequest, QuestionResponse, RateversuchRequest, RateversuchResponse

def frage_abholen(QuestionRequest) -> QuestionResponse:
    ...

def joker_einsetzen(question_id: str) -> QuestionResponse:
    ...

def rateversuch(RateversuchRequest) -> RateversuchResponse:
    ...

