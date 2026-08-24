
GET- und POST-Anfragen
======================

.. topic:: Ziel

   In diesem Kapitel bringst du den FastAPI-Quiz-Server dazu, auf Benutzereingaben zu reagieren.

Parametertypen
---------------

FastAPI unterstützt drei Hauptwege, um Daten an einen Endpunkt zu übergeben:

===================== ======== ========================================= =================================================
Typ                   Anfrage  Beispiel-URL                              Beschreibung
===================== ======== ========================================= =================================================
**Path Parameters**   GET      http://127.0.0.1/questions/7              Werte, die im URL-Pfad angegeben werden
**Query Parameters**  GET      http://127.0.0.1/questions?topic=basics   Schlüssel-Wert-Paare in der URL nach ``?``
**Body Parameters**   POST     http://127.0.0.1/questions/guess          Daten, die im Anfragekörper gesendet werden
===================== ======== ========================================= =================================================


Exercise 1: Quizdaten untersuchen
---------------------------------

In den nächsten Übungen verwenden wir einen Datensatz mit Multiple-Choice-Fragen zu Python.
Schau dir den Datensatz zunächst an. Das ``json``-Modul ist in jeder Python-Installation enthalten. Lege die Datei :download:`quiz.json` im selben Ordner wie deine App ab.

Schreibe in eine leere Python-Datei und führe sie aus:

.. code-block:: python

    import json
    from pathlib import Path
    from pprint import pprint

    filename = Path(__file__).parent / 'quiz.json'
    with open(filename) as f:
        questions = json.load(f)

    pprint(questions)

.. note::

    **Woher kommen die Fragen?**

    Die Fragen wurden von Claude anhand meines `Python Basics Material <https://www.academis.eu/python_basics/>`__ als Eingabe generiert.


Exercise 2: Einen Endpunkt mit Path Parameters erstellen
--------------------------------------------------------

Du wirst alle drei Parametertypen aus der obigen Tabelle ausprobieren.
Beginnen wir mit **Path Parameters**.
Path Parameters werden häufig verwendet, um Datenobjekte abzurufen (oft als Ressourcen bezeichnet).

Zunächst muss die API die Fragen intern laden.
Füge den Code zum Einlesen der Quizdaten in die Variable ``quiz.json`` zur Datei ``app.py`` hinzu:

Füge dann den folgenden Endpunkt hinzu, sodass er einen Fragedatensatz zurückgibt:

.. code-block:: python

    @app.get("/questions/{questions_id}")
    def get_question(questions_id: int):
        selected = df.filter(id=question_id)
        return selected.to_dicts()

Probiere den Endpunkt als rohe URL oder auf der ``docs/``-Seite aus. Du solltest in der Lage sein, Fragedatensätze abzurufen.

Exercise 3: Einen GET-Endpunkt mit Query Parameters erstellen
-------------------------------------------------------------

Suchen wir nach Fragen anhand des Themas.
Diesmal brauchen wir einen Endpunkt mit Filterung.
Du kannst **Query Parameters** verwenden, die häufig für Filter, Paginierung oder Suchbegriffe eingesetzt werden.
Diese werden zu URL-Parametern.

.. code-block:: python

    @app.get("/questions/")
    def find_questions(topic: str, min_answers: int | None = None):
        ...
        return ...


- Vervollständige die Funktion.
- Kümmere dich um den optionalen Parameter ``min_answers``.
- Füge einen weiteren Query Parameter hinzu, der eine Stichwortsuche ermöglicht
- Probiere alles aus

.. warning::

    Der Such-Endpunkt muss vor dem anderen Endpunkt mit dem Path Parameter stehen, wenn sich ihre URL-Pfade überschneiden.

Exercise 4: Zusätzliche Validierung
-----------------------------------

Python-Type-Hints sind sehr nützlich zur Validierung von Eingabedaten.
FastAPI übernimmt die Prüfung, daher genügt es oft, die Datentypen anzugeben.
Falls du die gültigen Arten einschränken möchtest.

Erweitere die Funktion aus der vorherigen Übung um Folgendes:

.. code-block:: python

    from typing import Literal

    Topics = Literal['basics', 'conditionals', 'data_types', 'dictionaries',
                     'functions', 'lists', 'loops', 'operators', 'strings',
                     'tuples']

    def find_questions(topic: Topics, ...):
        ...

Du solltest eventuell eine Fehlerbehandlung einbauen, falls keine Frage gefunden wird.
Füge der Funktion ``find_questions()`` eine Prüfung oder ``try.. except`` hinzu.

.. code-block:: python

   from fastapi import HTTPException

   if ...:
       raise HTTPException(status_code=404, detail="No questions found")


------

Exercise 5: Eine POST-Anfrage mit Body Parameters erstellen
-----------------------------------------------------------

Bei POST-Anfragen werden Daten im Anfragekörper gesendet, typischerweise als JSON.
Zusätzlich können beliebige Dateien im Körper gesendet werden, wie E-Mail-Anhänge.
POST-Anfragen werden für komplexe Daten verwendet, z.B. beim Erstellen oder Aktualisieren von Ressourcen.
Im Gegensatz zu GET-Anfragen gibt es keine Größenbeschränkung.

Hier ist Beispielcode für einen API-Endpunkt:

.. code-block:: python

    from pydantic import BaseModel

    class Answer(BaseModel):
        question_id: int
        guess: str

    @app.post("/questions/guess")
    def answer_question(answer: Answer):
        ...

Füge dem Funktionskörper eine ``print``-Anweisung hinzu, um die gesendeten Daten zu sehen.


Exercise 6: Anfragen mit curl senden
------------------------------------

Um deine API von der Kommandozeile aus zu testen, benötigst du das Programm ``curl``.
Öffne ein neues Terminal und teste deine API:

.. code-block:: bash

   # Einfache Anfrage
   curl http://localhost:8000/

    # Path Parameter
    curl http://localhost:8000/questions/1

    # Query Parameter
    curl "http://localhost:8000/questions?topic=basics"

    # Body Parameter (POST mit JSON)
    curl -X POST http://localhost:8000/questions/guess \
         -H "Content-Type: application/json" \
         -d '{"question_id": 1, "guess": ".py"}'

.. hint::

    Probiere ``curl -v ...``, um die HTTP-Header zu untersuchen.


Exercise 7: Anfrage mit postman senden
--------------------------------------

Installiere das Werkzeug **postman**.

Verwende postman, um eine POST-Anfrage an den Endpunkt /order/ zu senden. Setze den **Body** der Anfrage mit dem Typ **raw JSON**:

.. code::

   {
       "question_id": 1,
       "guess": ".py"
   }
