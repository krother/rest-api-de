
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import json
from pathlib import Path
from typing import Literal
from pydantic import BaseModel


Topic = Literal["grundlagen","datentypen","operatoren","strings",
               "listen","tupel","dictionaries","schleifen",
               "bedingungen","funktionen"]

app = FastAPI()

filename = Path(__file__).parent / 'quiz.json'
with open(filename) as f:
    questions = json.load(f)

# Übung 2 sollte etwa so aussehen:
@app.get("/questions/{question_id}")
def get_question(question_id: int):
    return questions[question_id]


@app.get("/questions/")
def find_questions(topic: Topic, min_answers: int = 4):
    """
    liefert alle Fragen zu einem Thema.
    min_answers gibt an, wie viele alternative Antworten es mindestens geben soll (pro Frage)
    """
    return [q for q in questions 
            if q["topic"] == topic and len(q["alternatives"]) >= min_answers
            ]
    # kurz für:
    result = []
    for q in questions:
        if q["topic"] == topic:
            result.append(q)
    return result



@app.get("/hello", response_class=HTMLResponse)
def hello_world():
    return "<h1>Hello World</h1>"

@app.get("/")
def quiz_question():
    return {
        "topic": "grundlagen",
        "question": "Welche Dateiendung sollte ein Python-Programm haben?",
        "alternatives": [
        ".py",
        ".pyt",
        ".python",
        ".exe"
        ],
    }


class AnswerRequest(BaseModel):
    question_id: int  # 0 .. 49
    guess: str

class AnswerResponse(BaseModel):
    ...

@app.post("/questions/guess")
def answer_question(answer: AnswerRequest) -> AnswerResponse:
    """Rateversuch"""
    q = questions[answer.question_id]
    # TODO: verwende die besseren IDs wie "q01"
    if q["alternatives"][0] == answer.guess:
        return True
    else:
        return False
