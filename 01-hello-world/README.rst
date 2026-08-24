Erste Schritte mit FastAPI
============================

.. topic:: Ziel

   In diesem Kapitel startest du einen einfachen FastAPI-Server.

Das HTTP-Protokoll
------------------

.. figure:: http.png


HTTP-Statuscodes
-----------------

Hier sind die häufigsten HTTP-Statuscodes, denen du beim Erstellen von APIs begegnen wirst:

.. list-table::
   :header-rows: 1
   :widths: 15 30 55

   * - Code
     - Name
     - Wann verwenden
   * - 200
     - OK
     - Anfrage erfolgreich (Standard für GET)
   * - 201
     - Created
     - Ressource wurde erfolgreich erstellt (verwenden für POST)
   * - 400
     - Bad Request
     - Client hat ungültige Daten gesendet
   * - 401
     - Unauthorized
     - Authentifizierung erforderlich oder fehlgeschlagen
   * - 404
     - Not Found
     - Angeforderte Ressource existiert nicht
   * - 422
     - Unprocessable Entity
     - Validierungsfehler (FastAPIs Standard für ungültige Eingaben)
   * - 500
     - Internal Server Error
     - Auf dem Server ist etwas schiefgelaufen

Exercise 1: Python-Quiz-API
---------------------------

In diesem Tutorial baust du eine Python-Quiz-App über eine REST-API.

Erstelle eine Datei ``app.py`` mit einer minimalen FastAPI-Anwendung:

.. literalinclude:: app.py

.. seealso::

   `fastapi.tiangolo.com/#example <https://fastapi.tiangolo.com/#example>`__

Exercise 2: Die Quiz-App starten
--------------------------------

Starte den FastAPI-Entwicklungsserver:

.. code-block:: bash

    uv run fastapi dev app.py

Du solltest sehen, dass das Python-Programm weiterläuft und auf Anfragen von außen wartet.

Exercise 3: Von einem Client aus verbinden
------------------------------------------

Besuche diese URLs in deinem Browser:

- `http://localhost:8000/ <http://localhost:8000/>`__ - Die Wurzel deiner API
- `http://localhost:8000/docs <http://localhost:8000/docs>`__ - Interaktive Swagger-UI-Dokumentation
- `http://localhost:8000/redoc <http://localhost:8000/redoc>`__ - ReDoc-Dokumentation (nur lesend, übersichtlicheres Layout)

.. hint::

   Swagger UI (``/docs``) ermöglicht es dir, Anfragen interaktiv zu senden - nützlich zum Testen.
   ReDoc bietet eine schlankere, besser lesbare Ansicht deiner API-Dokumentation.

Reflexionsfragen
--------------------

Überlege dir nach dem Abschluss der Übungen folgende Fragen:

- Woher weiß FastAPI, welche Dokumentation es unter ``docs/`` erzeugen soll?
- Was passiert, wenn du den falschen Datentyp an einen Endpunkt sendest? Wie kommuniziert FastAPI den Fehler?
- Welchen Statuscode gibt FastAPI bei erfolgreichen GET-Anfragen zurück? Bei Validierungsfehlern?
- Warum könntest du FastAPI gegenüber Django für einen Microservice bevorzugen?

.. seealso::

    - Offizielle FastAPI-Dokumentation: https://fastapi.tiangolo.com/
    - Pydantic-Dokumentation: https://docs.pydantic.dev/
    - OpenAPI-Spezifikation: https://www.openapis.org/
