"""
Objekte für den Datenaustausch für ein Python Quiz
"""
from pydantic import BaseModel
from typing import Literal

Topic = Literal["grundlagen","datentypen","operatoren","strings",
               "listen","tupel","dictionaries","schleifen",
               "bedingungen","funktionen"]
Buchstabe = Literal["a", "b", "c", "d"]

#
# Beispiele:
#

# Fall 1: Frage abholen
class QuestionRequest(BaseModel):
    topic: Topic | None = None

class QuestionRequest2(BaseModel):
    id: str|None = None

class QuestionListRequest(BaseModel):
    pass

class QuestionResponse(BaseModel):
    question_id: str
    question: str
    alternatives: list[str]  # ungemischt
    #
    alternatives2: list[tuple[Buchstabe, str]]
    alternatives3: dict[Buchstabe, str]

class RateversuchRequest(BaseModel):
    question_id: str
    guess: Buchstabe

class QuizMetadata(BaseModel):
    available_topics: list[str]
    total_questions: int

class RateversuchResponse(BaseModel):
    question_id: str
    correct: bool
    correct_letters: list[Buchstabe]
    alternatives: list[tuple[Buchstabe, str, bool]]
    metadata: QuizMetadata
