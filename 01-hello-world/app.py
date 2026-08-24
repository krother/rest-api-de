
from fastapi import FastAPI

app = FastAPI()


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
