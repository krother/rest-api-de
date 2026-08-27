
Asynchrone Anfragen
===================

.. topic:: Ziel

   Vergleiche die Performance von synchronen und asynchronen Endpunkten
   und lerne, wann welcher Ansatz zum Einsatz kommt.


Sync vs. Async
--------------

FastAPI unterstützt sowohl synchrone als auch asynchrone Endpunkte:

- **Synchron** (``def``): blockiert den Worker, während er auf E/A wartet
- **Asynchron** (``async def``): gibt den Worker während der E/A frei und erlaubt gleichzeitige Anfragen

Verwende ``async`` für E/A-lastige Aufgaben (Netzwerkaufrufe, Datenbankabfragen, Dateioperationen).
Verwende normales ``def`` für CPU-lastige Aufgaben oder beim Aufruf synchroner Bibliotheken.

.. literalinclude:: app.py
   :language: python


Übung 1: Performance vergleichen
--------------------------------

Das Skript :download:`send_many.py` schickt viele parallele Abfragen in kurzer Abfolge.

Starte den Server:

.. code-block:: bash

   uv run fastapi dev 12-async/app.py

Teste eine einzelne synchrone Anfrage:

.. code-block:: bash

   curl http://localhost:8000/wait?secs=2

Sende nun mit dem Testskript viele gleichzeitige Anfragen:

.. code-block:: bash

   time uv run 12-async/send_many.py

Beobachte die Gesamtzeit. Ändere dann ``send_many.py`` so, dass stattdessen ``/wait_async`` aufgerufen wird,
und führe es erneut aus. Vergleiche die Ergebnisse.


Übung 2: Einen asynchronen Endpunkt testen
------------------------------------------

Schreibe einen Test für den asynchronen Endpunkt mit ``pytest`` und ``httpx``:

.. code-block:: python

   import pytest
   from httpx import AsyncClient, ASGITransport
   from app import app

   @pytest.mark.asyncio
   async def test_wait_async():
       transport = ASGITransport(app=app)
       async with AsyncClient(transport=transport, base_url="http://test") as client:
           response = await client.get("/wait_async?secs=1")
           assert response.status_code == 200
           assert response.json()["status"] == "ready"

Installiere die benötigten Pakete:

.. code-block:: bash

   uv add pytest-asyncio httpx


Hintergrund-Worker
------------------

Für lang laufende Aufgaben, die typische Anfrage-Timeouts überschreiten, ziehe Hintergrund-Worker in Betracht:

- **Celery**: verteilte Task-Queue mit Redis oder RabbitMQ als Broker
- **ARQ**: leichtgewichtige asynchrone Task-Queue auf Basis von Redis
- **Dramatiq**: einfache Alternative zu Celery mit weniger Abhängigkeiten

Damit kannst du dem Client sofort antworten und Aufgaben asynchron verarbeiten.


Große Datenmengen verarbeiten
-----------------------------

Wenn deine API große Datenübertragungen verarbeiten muss:

- **Streaming-Antworten**: verwende ``StreamingResponse``, um Daten in Blöcken zu senden
- **Datei-Uploads**: verwende ``UploadFile`` mit blockweisem Lesen für große Dateien
- **Paginierung**: teile große Ergebnismengen in Seiten auf
- **Kompression**: aktiviere gzip-Kompression für JSON/CSV-Antworten
- **Hintergrundverarbeitung**: nimm den Upload an, gib eine Job-ID zurück, verarbeite asynchron


Reflexionsfragen
--------------------

- Wann wäre ein blockierendes ``time.sleep()`` in der Produktion ein Problem?
- Wie würdest du eine Mischung aus CPU-lastigen und E/A-lastigen Operationen handhaben?
- Was passiert, wenn ein asynchroner Endpunkt eine blockierende Funktion aufruft?
- Wie würdest du die Performance abstimmen (Thread Pool vs. Async)?

.. seealso::

   - `FastAPI-Async-Dokumentation <https://fastapi.tiangolo.com/async/>`_
   - `Rate Limiting und Request Throttling mit slowapi <https://github.com/laurentS/slowapi>`__
