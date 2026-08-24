
Best Practices
==============

.. topic:: Ziel

   Wende gängige Muster für produktionsreife FastAPI-Anwendungen an.


.. literalinclude:: request_lifecycle.rst


Exercise 1: Das OpenAPI-Schema erkunden
---------------------------------------

Starte deine FastAPI-App und besuche ``/docs``, um die interaktive Dokumentation zu sehen.

Exportiere das Schema als JSON:

.. code-block:: bash

   curl http://localhost:8000/openapi.json > schema.json

Dieses Schema kann verwendet werden, um Client-Bibliotheken zu erzeugen oder API-Verträge zu validieren.

Umgebungsvariablen
---------------------

.. figure:: env_vars.png

Exercise 2: Konfiguration mit Pydantic-settings
------------------------------------------------


Verwende ``pydantic-settings``, um Konfiguration aus Umgebungsvariablen zu laden:

.. code-block:: bash

   uv add pydantic-settings

.. code-block:: python

   from pydantic_settings import BaseSettings

   class Settings(BaseSettings):
       model_path: str = "model.pkl"
       debug: bool = False

   settings = Settings()

Setze Werte über Umgebungsvariablen: ``MODEL_PATH=./models/v2.pkl``


Exercise 3: Teure Ressourcen zwischenspeichern
----------------------------------------------

Lade Modelle oder Datenbankverbindungen einmalig beim Start:

.. code-block:: python

   from functools import lru_cache

   @lru_cache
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
