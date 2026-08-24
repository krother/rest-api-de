
Testen
=======

.. topic:: Ziel

   Automatisierte Tests einer REST-API ausführen.

Automatisierte Tests helfen dir zu überprüfen, dass deine API korrekt funktioniert
und weiterhin funktioniert, während du sie erweiterst oder refaktorierst.
In diesem Kapitel verwendest du Werkzeuge zur statischen Analyse
und schreibst Unit-Tests für FastAPI-Endpunkte.


Exercise 1: Statische Prüfungen
-------------------------------

Werkzeuge zur statischen Analyse prüfen deinen Code, ohne ihn auszuführen.
Installiere drei essenzielle Werkzeuge:

.. code-block:: bash

    uv add --dev ty black ruff

Untersuche die Datei ``pyproject.toml`` und sieh dir an, was sich geändert hat.

**ty** ist ein Type Checker, der überprüft, ob deine Type Hints konsistent sind:

.. code-block:: bash

    uv run ty check .

**black** formatiert deinen Code in einem konsistenten Stil:

.. code-block:: bash

    uv run black .

**ruff** ist ein schneller Linter, der häufige Fehler und Stilprobleme aufspürt:

.. code-block:: bash

    uv run ruff check .

Führe alle drei Befehle in deinem Projekt aus und behebe alle gemeldeten Probleme.

Exercise 2: Einen Test erstellen
--------------------------------

FastAPI stellt einen ``TestClient`` bereit, um Endpunkte zu testen, ohne tatsächlich einen Server zu starten.
Er ist vollständig kompatibel mit der Bibliothek ``pytest``.
Erstelle eine Datei ``tests/test_app.py``:

.. code-block:: python

    from fastapi.testclient import TestClient
    from app import app

    client = TestClient(app)


    def test_root():
        response = client.get("/")
        assert response.status_code == 200
        j = response.json()
        assert j["question"] == "What file extension should a Python program have?",


Installiere pytest und führe den Test aus:

.. code-block:: bash

    uv add --dev pytest
    uv run pytest

Du solltest sehen, dass der Test fehlschlägt. Versuche, die erwartete Antwort zu ändern, um einen erfolgreichen Test zu sehen.

Exercise 3: POST-Endpunkte testen
---------------------------------

Teste deinen Vorhersage-Endpunkt, indem du eine POST-Anfrage mit JSON-Daten sendest:

.. code-block:: python

    def test_answer_question():
        response = client.post(
            "/questions/guess",
            json={"question_id": 1, "guess": ".py"}
        )
        assert response.status_code == 200
        data = response.json()
        assert "correct" is True


Schreibe zusätzliche Tests, die Folgendes überprüfen:

- Der Endpunkt gibt False zurück, wenn die Antwort falsch ist
- Der Endpunkt gibt bei ungültiger Eingabe einen 422-Fehler zurück


Exercise 4: Fixtures
--------------------

Fixtures stellen wiederverwendbare Testdaten und Setup-Code bereit.
Erstelle eine Datei ``tests/conftest.py`` mit gemeinsamen Fixtures:

.. code-block:: python

    import pytest
    from fastapi.testclient import TestClient
    from app import app


    @pytest.fixture
    def client():
        return TestClient(app)


    @pytest.fixture
    def correct_answer():
        return {
            "question_id": 1,
            "guess": ".py",
        }

    @pytest.fixture
    def wrong_answer():
        return {
            "question_id": 1,
            "guess": ".exe",
        }

Verwende die Fixtures nun in deinen Tests:

.. code-block:: python

    def test_answer_question(client, correct_answer):
        response = client.post("/questions", json=correct_answer)
        assert ...



Exercise 5: Für Testbarkeit refaktorieren
-----------------------------------------

Extrahiere die Geschäftslogik in eine separate Funktion, die ohne FastAPI getestet werden kann.
Erstelle ein Modul ``quiz.py``:

.. code-block:: python

    def get_question(question_id: int) -> QuizQuestion:
       ...

    def guess(answer: Answer) -> AnswerResponse:
       ...

Verschiebe alle nötigen Codeteile und Imports nach ``quiz.py``.
Jetzt kannst du die Quiz-Logik ohne die REST-API testen:

.. code-block:: python

    from quiz import get_question

    def test_get_question():
        result = get_question(question_id=1)
        assert len(result.answers) == 4

    def test_guess():
        ...

Dieser Ansatz macht Unit-Tests schneller und einfacher zu schreiben.
Außerdem wird dein Code in ``app.py`` schlanker.


Exercise 6: Testabdeckung
-------------------------

Analysiere als letzte Prüfung, ob der gesamte Code getestet wurde.
Installiere pytest-cov:

.. code-block:: bash

    uv add --dev pytest-cov

Führe dann aus:

.. code-block:: bash

    uv run pytest --cov

Um herauszufinden, welche Zeilen ausgelassen wurden, probiere:

.. code-block:: bash

   uv run coverage html

Öffne die Datei ``htmlcov/index.html`` in einem Browser.

Grenzen des Testens
----------------------

Automatisiertes Testen ist alles andere als trivial.
Ein Problem ist, dass der Raum möglicher Ein- und Ausgaben viel zu groß ist, um alle gültigen Paare zu testen:

.. figure:: dilemma1.png

Was zeigt ein fehlschlagender Test an?
--------------------------------------

Leider sagt ein fehlschlagender Test nicht besonders viel aus.
Der Grund könnte sein, dass der Code falsch ist, der Test falsch ist oder beides falsch ist.
Ebenso bedeutet ein erfolgreicher Test nicht, dass das Programm korrekt ist (bestenfalls ist es *unvollständig*).
Hier ist eine Matrix möglicher Situationen:

.. figure:: dilemma2.png

Es gibt jedoch zwei Situationen, in denen automatisierte Tests verwertbare Informationen liefern:

- ein Test, der **früher funktioniert hat, aber jetzt fehlschlägt** (nützlich bei Regressionen)
- ein Test, der **zuerst fehlgeschlagen ist, aber jetzt funktioniert** (nützlich beim Debuggen oder der Entwicklung)


Reflexionsfragen
--------------------

- Welche Information liefert dir ein erfolgreicher Test?
- Welche Information liefert dir ein fehlschlagender Test?
- Wie viel Testen ist genug?
- Warum ist es nützlich, Tests zu haben, die keine HTTP-Anfragen benötigen?

.. seealso::

   - FastAPI-Testen: https://fastapi.tiangolo.com/tutorial/testing/
   - pytest-Dokumentation: https://docs.pytest.org/
   - pytest-mock: https://pytest-mock.readthedocs.io/
