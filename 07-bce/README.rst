
Eine größere API strukturieren
==============================

.. topic:: Ziel

   In diesem Kapitel strukturierst du deine API mit dem BCE-Pattern (Boundary-Control-Entity), um eine wartbare, testbare Codebasis zu schaffen.


Wenn deine API wächst, wird es unhandlich, den gesamten Code in einer einzigen Datei zu halten.
Das **BCE-Pattern (Boundary-Control-Entity)** teilt deinen Code in drei Schichten:

.. mermaid::

   flowchart LR
       subgraph Boundary
           A[API-Endpunkte]
           B[Top-Level-Funktionen]
       end
       subgraph Control
           C[Services]
       end
       subgraph Entity
           D[Repository]
           E[Business Objects]
       end

       A --> B
       B --> C
       C --> D
       C --> E

- **Boundary**: Einstiegspunkte deiner Anwendung (die öffentliche Schnittstelle)
- **Control**: Geschäftslogik und Orchestrierung (Services)
- **Entity**: Datenmodelle und Persistenz (Repositories, Datenbankmodelle)

Das zentrale Prinzip ist, dass **Abhängigkeiten nach innen zeigen**: Boundary hängt von Control ab, Control hängt von Entity ab.
Die Entity weiß nichts über die äußeren Schichten.


Exercise 1: Eine saubere Projektstruktur erstellen
--------------------------------------------------

Richte eine ordentliche Python-Paketstruktur für deine Todo-Listen-API ein.

Initialisiere das Projekt mit ``uv``:

.. code-block:: bash

   uv init

Aktualisiere ``pyproject.toml``:

.. literalinclude:: pyproject.toml

Exercise 2: Die Ordnerstruktur erstellen
----------------------------------------

Wir wollen eine REST-API mit zwei separaten Anwendungen erstellen: die Pinguin-Vorhersage und die Todo-Liste.
Richte die folgende Ordnerstruktur ein:

.. code-block:: text

   my_project/
   ├── pyproject.toml
   ├── README.md
   ├── my_app/
       ├── app.py
       ├── pingu_predictor/
           ├── __init__.py
           ├── endpoints.py
           ├── boundary.py
           ├── models.py
           └── services.py
       └── todo_list/
           ├── __init__.py
           ├── endpoints.py
           ├── boundary.py
           ├── models.py
           └── services.py
   └── tests/
       ├── test_pingu_predictor.py
       └── test_todo_list.py


Exercise 3: Endpunkte definieren
--------------------------------

In der ``endpoints.py`` sollen schlanke Endpunkte stehen, die nur die Anfrage- und Antwortobjekte enthalten und sonst nichts. Hier ist ein Beispiel:

.. code-block:: python

   from fastapi import APIRouter

   router = APIRouter()

   @router.post("/tasks/", status_code=201)
   def create_task(data: TaskCreate) -> Task:
       ...

Lass den Rumpf der Endpunkte vorerst leer oder belasse den bestehenden Code dort.

In der Haupt-``app.py`` musst du deine Endpunkte importieren:

.. code-block:: python

   from fastapi import Depends, FastAPI
   import pingu_predictor

   app = FastAPI(dependencies=[Depends(get_user)]) # <-- optional: Auth für alle Endpunkte

   app.include_router(pingu_predictor.endpoints.router)

   # Alternative mit mehr Details
   app.include_router(
       todolist.endpoints.router,
       prefix="/todo-list",
       tags=["admin"],
       dependencies=[Depends(get_token_header)],
       responses={418: {"description": "I'm a teapot"}},
   )


.. seealso::

    `FastAPI-Anleitung zum Verteilen einer App auf mehrere Module <https://fastapi.tiangolo.com/tutorial/bigger-applications/#apirouter>`__


Exercise 4: Boundaries definieren
---------------------------------

Die Datei ``boundary.py`` enthält öffentliche Funktionen, die andere Teile deines Programms verwenden können.
Sie sind:

- sehr dünne Funktionen
- Nicht-HTTP-Nachbildungen deiner Endpunkte
- kennen nichts über HTTP
- ermöglichen es den verschiedenen Teilen deiner App, sich gegenseitig aufzurufen
- delegieren die gesamte Logik an die Service-Schicht
- können weggelassen werden, wenn du nur die Endpunkte benötigst

.. code-block:: python

   def create_task(data: TaskCreate) -> Task:
       ...

.. note::

    Die Boundary-Datei mag zunächst überflüssig erscheinen.
    Sie zahlt sich erst bei einer größeren API aus.


Exercise 5: Entities erstellen
------------------------------

Die Entity-Schicht enthält deine **Business Objects**. Sie ist auch ein guter Ort für dein Repository.
In der Datei ``models.py`` sammelst du:

- dein **Ressourcenmodell** (die Hauptklassen für die Daten, mit denen deine API arbeitet)
- Anfrage-/Antwortklassen nach Bedarf
- schlanke Klassen ohne viel Logik


.. code-block:: python

   from datetime import datetime
   from pydantic import BaseModel

   class Task(BaseModel):
       id: int
       title: str
       completed: bool = False
       created_at: datetime

   class TaskCreate(BaseModel):
       title: str

Verschiebe das Repository aus dem vorherigen Kapitel nach ``repository.py``.


Exercise 6: Die Control-Schicht erstellen
-----------------------------------------

Die Control-Schicht enthält deine gesamte Geschäftslogik.
Erstelle eine Datei ``services.py``.
Hier kannst du beliebige Funktionen oder Klassen erstellen, um die Aufgabe zu erledigen.

.. code-block:: python

    def create_task(self, data: TaskCreate) -> Task:
        ...

    def get_task(self, task_id: int) -> Task | None:
        ...

    def list_tasks(self, completed: bool | None = None) -> list[Task]:
        ...

    def delete_task(self, task_id: int) -> bool:
        ...

Rufe diese Funktionen aus der Boundary-Schicht auf.

.. note::

    Die Service-Schicht sollte nichts über HTTP oder FastAPI wissen.
    Verwende eigene Exception-Klassen, keine HTTP-Fehler.


Exercise 7: Data Transfer Objects
---------------------------------

Manchmal unterscheidet sich dein Datenbankmodell von deinem API-Modell.
Zum Beispiel könnte die Datenbank zusätzliche Felder speichern, die du nicht offenlegen möchtest.
Du möchtest vielleicht zusätzliche **Data Transfer Objects** in einer separaten Datei ``dto.py`` definieren.

In diesem Fall erstelle Mapping-Funktionen, um zwischen dem DTO und deinen Entities zu konvertieren.
Diese Trennung erlaubt dir:

- interne Felder vor der API zu verbergen
- das Datenbankschema zu ändern, ohne die API zu brechen
- berechnete Felder zur Antwort hinzuzufügen


Exercise 8: Tests anpassen
--------------------------

Passe die Imports deiner Tests an.
Führe dann die Tests aus:

.. code-block:: bash

   uv run pytest tests/ -v


Reflexionsfragen
--------------------

- Welche Vorteile bietet das BCE-Pattern?
- Welche Teile des BCE-Pattern gelten als öffentlich?
- Wie erleichtert die Trennung der Schichten das Testen?
- Was gehört in die Service-Schicht und was in die Repository-Schicht?

.. seealso::

   - `Clean Architecture von Robert C. Martin <https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html>`__
   - `BCE-Pattern von Robert C. Martin, Video <https://www.youtube.com/watch?v=sn0aFEMVTpA&t=570s>`__
   - `Hexagonal Architecture <https://alistair.cockburn.us/hexagonal-architecture/>`__
   - `FastAPI Dependency Injection <https://fastapi.tiangolo.com/tutorial/dependencies/>`__
