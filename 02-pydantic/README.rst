
Pydantic-Modelle
================

.. topic:: Ziel

   In diesem Kapitel erweiterst du die Quiz-API um robuste Datenvalidierung mithilfe von Pydantic-Modellen.

**Pydantic** ist eine Python-Bibliothek zur Datenvalidierung mithilfe von Type Hints.
Sie wandelt Eingabedaten in Python-Typen um, validiert Einschränkungen automatisch
und liefert klare Fehlermeldungen, wenn die Validierung fehlschlägt.
FastAPI verwendet Pydantic zur Serialisierung von Anfragen/Antworten
und macht deine API mit minimalem Code typsicher.


Exercise 1: Validierung zum POST-Endpunkt hinzufügen
----------------------------------------------------

Um einen POST-Endpunkt zu erstellen, musst du die Anfrage als Pydantic-Modell definieren.
In diesem Fall enthält sie alle Daten, die zum Beantworten einer Quizfrage nötig sind.
Ein Beispiel dazu hast du bereits im vorherigen Abschnitt gesehen.

.. code-block:: python

    from pydantic import BaseModel

    class Answer(BaseModel):
        question_id: int
        guess: str

    @app.post("/questions/guess")
    def answer_question(answer: Answer):
        ...

Betrachte die folgende Alternative:

.. code-block:: python

    class Answer(BaseModel):
        question_id: int
        answer_no: int


.. note::

    Welche der beiden Alternativen gefällt dir besser und warum?

Teste, dass die Validierung funktioniert, indem du ungültige Daten sendest:

.. code-block:: bash

    # Das sollte einen 422-Fehler zurückgeben
    curl -X POST http://localhost:8000/penguins/predict \
         -H "Content-Type: application/json" \
         -d '{"body_mass": "not a number", "bill_length": 39.0}'

Beachte, wie Pydantic automatisch Typen validiert und detaillierte Fehlermeldungen zurückgibt.


Exercise 2: Ein Response Model definieren
-----------------------------------------

Definiere eine weitere Klasse ``AnswerResponse``, die enthält, was die API zurückgeben wird:

.. code-block:: python

    class AnswerResponse(BaseModel):
        correct: bool
        message: str

Erweitere den POST-Endpunkt entsprechend. Beachte, dass du den Response-Typ als **Type Hint** in der Funktionsdefinition verwenden kannst:

.. code-block:: python

    @app.post("/questions/guess", response_model=AnswerResponse)
    def answer_question(answer: Answer):
        ...

        return AnswerResponse(
            correct=...,
            ...
        )

Teste den Endpunkt.


Exercise 3: Optionale Felder und Standardwerte
----------------------------------------------

Erweitere dein Modell um optionale Felder und Felder mit Standardwerten:

.. code-block:: python

    class Answer(BaseModel):
        question_id: int = 1
        guess: str|None = None


Füge diese Felder hinzu und teste den Endpunkt mit verschiedenen Kombinationen.

Hier ist eine passende curl-Anfrage:

.. code-block:: bash

    # Vollständige Anfrage (alle Felder)
    curl -X POST http://localhost:8000/questions/guess \
         -H "Content-Type: application/json" \
         -d '{"question_id": 1, "guess": ".py"}'


Sieh dir die Seite ``/docs`` an, um zu sehen, wie optionale Felder unterschiedlich dargestellt werden.

----

Exercise 4: Verschachtelte Quiz-Informationen hinzufügen
--------------------------------------------------------

Erstelle eine Klasse ``QuizMetadata``, die generelle Informationen über das Quiz enthält.
Füge das Feld ``metadata`` zur Klasse ``Answer`` hinzu.
Ändere den Code so, dass die Antwort deines Endpunkts wie folgt aussieht:

.. code-block:: python

    class QuizMetadata(BaseModel):
        available_topics: list[str]
        total_questionse: int


    class Answer(BaseModel):
        ...
        metadata: QuizMetadata

    return Answer(
        species=...,
        ...
        metadata=QuizMetadata(
            available_topics=...,
            total_questionse=...,
        )
    )

Überprüfe, dass die verschachtelte Struktur korrekt in der Antwort erscheint.


Exercise 5: Zusätzliche Attribute verbieten
-------------------------------------------

Schau dir an, was passiert, wenn du ein zusätzliches Feld in die Eingabe oder die Antwort aufnimmst.
Standardmäßig sollte pydantic zusätzliche Felder ignorieren.

Für eine strengere Qualitätsprüfung konfiguriere dein Modell so, dass es Anfragen mit unbekannten Feldern ablehnt:

.. code-block:: python

    from pydantic import ConfigDict

    class Answer(BaseModel):
        model_config = ConfigDict(extra="forbid")

        question_id: int = 1
        guess: str|None = None

Teste, dass zusätzliche Felder jetzt abgelehnt werden:

.. code-block:: bash

    # Das sollte einen 422-Fehler zurückgeben
    curl -X POST http://localhost:8000/questions/guess \
         -H "Content-Type: application/json" \
         -d '{"question_id": 1, "guess": ".py", "unknown_field": "oops"}'

Füge dieselbe Konfiguration auch dem Anfragemodell hinzu.

.. hint::

    Weitere nützliche Konfigurationsoptionen sind: ``str_strip_whitespace``, ``validate_default``, ``frozen``

----

Exercise 6: Benutzerdefinierter Validator
-----------------------------------------

Für noch strengere Qualitätsprüfungen füge einen Validator hinzu, der sicherstellt, dass die Frage-ID gültig ist (1 bis 50):

.. code-block:: python

    from pydantic import field_validator

    class Answer(BaseModel):
        ...

        @field_validator("question_id")
        @classmethod
        def validate_question_id(cls, v):
            if v < 1 or v > len(questions):
                raise ValueError(f"Question Id must be between 0 and {len(questions)}")
            return v

Teste den Validator:

.. code-block:: bash

    # sollte fehlschlagen
    curl -X POST http://localhost:8000/predict \
         -H "Content-Type: application/json" \
         -d '{"question_id": -1, "guess": ".py"}'

    # sollte ebenfalls fehlschlagen
    curl -X POST http://localhost:8000/predict \
         -H "Content-Type: application/json" \
         -d '{"question_id": 99, "guess": ".py"}'

Füge denselben Validator auch zu deinen anderen Endpunkten hinzu.


Exercise 7: Field Constraints und Annotated
-------------------------------------------

Pydantic bietet zwei Möglichkeiten, Einschränkungen hinzuzufügen, ohne eigene Validatoren zu schreiben:

**Mit Field():**

.. code-block:: python

    from pydantic import Field

    class Answer(BaseModel):
        question_id: int = Field(ge=1, le=50, description="numerical ID of the quiz question")


**Mit Annotated:**

.. code-block:: python

    from typing import Annotated
    from pydantic import Field

    QuestionId = Annotated[int, Field(ge=1, le=50, description="numerical ID of the quiz question")]


    class Answer(BaseModel):
        question_id: QuestionId

Der ``Annotated``-Ansatz erlaubt es dir, Typdefinitionen über mehrere Modelle hinweg wiederzuverwenden.

**Deine Aufgabe:** Refaktoriere dein Modell so, dass es ``Annotated``-Constraints verwendet.
Sieh dir die Seite ``/docs`` an, um zu sehen, wie die Beschreibungen in der API-Dokumentation erscheinen.

----

Reflexionsfragen
--------------------

- Welche Vorteile bieten ``pydantic``-Anfrage- und Rückgabetypen?
- Wann läuft die Pydantic-Validierung - vor oder nach deinem Endpunkt-Code?
- Wie verbessern Field-Beschreibungen deine API-Dokumentation?
- Wann würdest du eine Validator-Funktion einem ``Field`` oder ``Annotated`` vorziehen?

.. seealso::

   - Pydantic-Dokumentation: https://docs.pydantic.dev/
   - FastAPI Request Body: https://fastapi.tiangolo.com/tutorial/body/
   - Pydantic-Validatoren: https://docs.pydantic.dev/latest/concepts/validators/
