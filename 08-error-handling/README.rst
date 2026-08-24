
Fehlerbehandlung und Logging
============================

.. topic:: Ziel

   In diesem Kapitel fängst du Fehler ab, die die API erzeugt, und protokollierst sie.


Exercise 1: Einen Exception Handler erstellen
---------------------------------------------

FastAPI erlaubt es dir, eigene Exception Handler zu definieren, die Fehler abfangen
und passende Antworten zurückgeben. Füge deiner ``app.py`` folgenden Code hinzu:

.. code-block:: python

   from fastapi import Request
   from fastapi.responses import JSONResponse

   @app.exception_handler(IndexError)
   def db_error_handler(request: Request, exc: IndexError):
       print("log message", str(exc))
       return JSONResponse(
           status_code=422,
           content={
               "message": "an error occurred but I'm not telling you which one. Sorry."
           },
       )

Teste den Handler, indem du einen Endpunkt erstellst, der einen ``IndexError`` auslöst.


Exercise 2: In separate Dateien refaktorieren
---------------------------------------------

Verschiebe den Exception Handler in ein separates Modul, um deinen Code organisiert zu halten.

Erstelle eine neue Datei ``handlers.py``:

.. code-block:: python

   from fastapi import Request
   from fastapi.responses import JSONResponse

   def db_error_handler(request: Request, exc: IndexError):
       print("log message", str(exc))
       return JSONResponse(
           status_code=422,
           content={"message": "an error occurred"},
       )

Importiere und registriere den Handler in deiner ``app.py``:

.. code-block:: python

   from fastapi import FastAPI
   from handlers import db_error_handler

   app = FastAPI()
   app.add_exception_handler(IndexError, db_error_handler)


Exercise 3: Eigene Exceptions
-----------------------------

Definiere eine eigene Exception-Klasse und schreibe einen Exception Handler dafür.

Erstelle eine eigene Exception in ``exceptions.py``:

.. code-block:: python

   class PredictionError(Exception):
       def __init__(self, message: str):
           self.message = message

Registriere dafür einen Handler in ``app.py``:

.. code-block:: python

   from exceptions import PredictionError

   @app.exception_handler(PredictionError)
   def prediction_error_handler(request: Request, exc: PredictionError):
       return JSONResponse(
           status_code=400,
           content={"message": exc.message},
       )


Exercise 4: Einen Logger erstellen
----------------------------------

Verwende Pythons Standard-Modul ``logging``, um Nachrichten zu protokollieren, wenn Vorhersagen getroffen werden.

Füge deinem Endpunkt Logging hinzu:

.. code-block:: python

   import logging

   logging.basicConfig(level=logging.INFO)
   logger = logging.getLogger(__name__)

   @app.post("/predict")
   def predict(data: InputData):
       logger.info(f"Prediction requested for: {data}")
       result = make_prediction(data)
       logger.info(f"Prediction result: {result}")
       return {"prediction": result}


Exercise 5: Latenz messen
---------------------------

Verwende ``time.time()``, um die Laufzeit jedes API-Aufrufs zu berechnen und zu protokollieren.

.. code-block:: python

   import time
   import logging

   logger = logging.getLogger(__name__)

   @app.post("/predict")
   def predict(data: InputData):
       start_time = time.time()

       result = make_prediction(data)

       elapsed = time.time() - start_time
       logger.info(f"Prediction completed in {elapsed:.3f} seconds")
       return {"prediction": result}


Exercise 6: Konfiguration
-------------------------

Steuere das Log-Level über eine Umgebungsvariable mithilfe einer ``.env``-Datei.

Installiere zunächst das Paket ``python-dotenv``:

.. code-block:: bash

   uv add python-dotenv

Erstelle eine ``.env``-Datei im Wurzelverzeichnis deines Projekts:

.. code-block:: text

   LOG_LEVEL=INFO

Lade die Konfiguration in deiner ``app.py``:

.. code-block:: python

   import os
   import logging
   from dotenv import load_dotenv

   load_dotenv()

   log_level = os.getenv("LOG_LEVEL", "INFO")
   logging.basicConfig(level=getattr(logging, log_level))


Reflexionsfragen
--------------------

- Kann man zu viel protokollieren?
- Welche Informationen solltest du nicht protokollieren (z.B. Passwörter, personenbezogene Daten)?
- Wie würdest du Logging in einer Produktionsumgebung handhaben?
