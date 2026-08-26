# prüft den Endpoint /questions/7

from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_root():
    response = client.get("/questions/7")
    assert response.status_code == 200
    j = response.json()
    assert j["question"].startswith("Welcher")


"""
import requests

url = "http://127.0.0.1:8000/questions/7"
response = requests.get(url)

if response.status_code == 200:
    print("status code ok")

if response.json()["question"].startswith("Welcher"):
    print("frage ok")
"""
