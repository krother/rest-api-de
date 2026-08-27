
Best Practices
==============

.. topic:: Ziel

   Wende gängige Muster für produktionsreife FastAPI-Anwendungen an.


.. include:: request_lifecycle.rst


Übung 1: Das OpenAPI-Schema erkunden
------------------------------------

Starte deine FastAPI-App und besuche ``/docs``, um die interaktive Dokumentation zu sehen.

Exportiere das Schema als JSON:

.. code-block:: bash

   curl http://localhost:8000/openapi.json > schema.json

Dieses Schema kann verwendet werden, um Client-Bibliotheken zu erzeugen oder API-Verträge zu validieren.

Umgebungsvariablen
---------------------

.. figure:: env_vars.png


Übung 2: Konfiguration von Umgebungsvariablen
---------------------------------------------

Steuere das Log-Level über eine Umgebungsvariable mithilfe einer ``.env``-Datei.

Installiere zunächst das Paket ``python-dotenv``:

.. code-block:: bash

   uv add python-dotenv

Erstelle eine ``.env``-Datei im Wurzelverzeichnis deines Projekts.
Du kannst dort beliebige Variablen definieren, z.B. den Log-Level:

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


Übung 3: Teure Ressourcen zwischenspeichern
-------------------------------------------

Lade Modelle oder Datenbankverbindungen einmalig beim Start:

.. code-block:: python

   from functools import cache

   @cache
   def get_model():
       return load_model(settings.model_path)

   @app.get("/predict")
   def predict(model=Depends(get_model)):
       ...


Diskussionsthemen
-----------------

- Wie würdest du deine API versionieren? (URL-Pfad vs. Header vs. Query-Parameter)
- Wann verwendet man Integrationstests statt Unit-Tests?
- Wie gehst du mit Breaking Changes an deinem Schema um?
