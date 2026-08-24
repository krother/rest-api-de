
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def quiz_question():
    return {
        "topic": "basics",
        "question": "What file extension should a Python program have?",
        "alternatives": [
        ".py",
        ".pyt",
        ".python",
        ".exe"
        ],
    }
