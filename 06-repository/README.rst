
Das Repository Pattern
======================

.. topic:: Ziel

   In diesem Kapitel verbindest du eine Datenbank mit deiner API und strukturierst den Code mithilfe des Repository Pattern.

Beim Aufbau einer datenzentrierten API musst du Daten über die Lebensdauer einer einzelnen Anfrage hinaus persistieren.
Das **Repository Pattern** trennt die Datenzugriffslogik von der Geschäftslogik und macht deinen Code wartbarer und testbarer.

.. figure:: repo_diagram.png

Das Repository fungiert als Vermittler zwischen deiner API und dem Datenspeicher.
Dadurch kannst du das Speicher-Backend austauschen, ohne deinen API-Code zu ändern.

Pydantic-Serialisierung
-----------------------

Pydantic-Modelle lassen sich leicht in JSON umwandeln und wieder zurück, was für dateibasierte Speicherung und Debugging nützlich ist.

.. code-block:: python

   from pydantic import BaseModel

   class Cat(BaseModel):
       id: int
       name: str
       color: str

   cat = Cat(id=1, name="Felix", color="orange")

   # in JSON-String umwandeln
   j = cat.model_dump_json()

   # in Dictionary umwandeln
   data = cat.model_dump()

   # aus JSON-String parsen
   cat2 = Cat.model_validate_json(j)

   # aus Dictionary parsen
   cat3 = Cat.model_validate(data)


Exercise 1: Todo-Listen als JSON speichern
------------------------------------------

Passe den obigen Code an, um zwei Funktionen zu implementieren:

- Todo-Listen-Daten in eine JSON-Datei schreiben.
- Todo-Listen-Daten aus einer JSON-Datei lesen.


.. hint::

    Um ein Objekt mit ``datetime``-Attributen zu speichern, verwende:

    .. code-block:: python

       j = myobject.model_dump(mode="json")

Teste die Funktion.


Exercise 2: Aufgaben in DuckDB speichern
----------------------------------------

DuckDB ist eine leichtgewichtige Datenbank-Engine, die keine Servereinrichtung erfordert.
Installiere sie mit:

.. code-block:: bash

   uv add duckdb

Erstelle eine Verbindung und speichere Aufgaben. Passe den Code an dein Datenmodell an:

.. code-block:: python

   import duckdb

   # Eine In-Memory-Datenbank erstellen
   con = duckdb.connect()

   # Eine Tabelle erstellen
   con.execute("""
       CREATE TABLE tasks (
           id INTEGER PRIMARY KEY,
           ...
       )
   """)

   task = Task(id=1, title="Buy groceries", completed=False, created_at=datetime.now())
   con.execute(
       "INSERT INTO tasks VALUES (?, ?, ?, ?)",
       [task.id, task.title, task.completed, task.created_at]
   )

.. note::

   Für persistente Speicherung verwende stattdessen ``duckdb.connect("tasks.db")``.


Exercise 3: Aufgaben aus DuckDB lesen
-------------------------------------

Frage Aufgaben aus der Datenbank ab und wandle sie zurück in Pydantic-Modelle um:

.. code-block:: python

   def get_all_tasks(con: duckdb.DuckDBPyConnection) -> list[Task]:
       result = con.execute("SELECT * FROM tasks").fetchall()
       return [
           Task(id=row[0], title=row[1], completed=row[2], created_at=row[3])
           for row in result
       ]

   def get_task_by_id(con: duckdb.DuckDBPyConnection, task_id: int) -> Task | None:
       ...

Teste die Abfragen.


Exercise 4: Eine Repository-Klasse implementieren
-------------------------------------------------

Verschiebe den Datenbankcode in eine dedizierte Repository-Klasse in einer separaten Datei ``repository.py``:

.. code-block:: python

   import duckdb


   class TaskRepository:

       def __init__(self, db_path: str = ":memory:"):
           self.con = duckdb.connect(db_path)
           self.create_table()

       def create_table(self):
           self.con.execute("""
               CREATE TABLE IF NOT EXISTS tasks (
                   id INTEGER PRIMARY KEY,
                   title VARCHAR,
                   completed BOOLEAN,
                   created_at TIMESTAMP
               )
           """)

       def add(self, task: Task) -> Task:
           ...

       def get(self, task_id: int) -> Task | None:
           ...

       def get_all(self) -> list[Task]:
           ...

       def update(self, task: Task) -> Task:
           ...

       def delete(self, task_id: int) -> bool:
           ...

.. note::

    Die Repository-Funktionen müssen nicht zwangsläufig zum Ressourcenmodell deiner API passen.
    Manchmal musst du die Datenbankobjekte auf Entitäten deiner Ressourcenstruktur abbilden.
    Der Sinn des Repository Pattern ist, dass sich sowohl das Datenmodell als auch das Ressourcenmodell unabhängig voneinander ändern können.


Exercise 5: Das Repository in FastAPI verwenden
-----------------------------------------------

Verbinde das Repository mit deinen API-Endpunkten.

Stelle sicher, dass deine Todo-Einträge Serverneustarts überdauern.


Exercise 6: Schema-Migration diskutieren
----------------------------------------

Wenn sich dein Datenmodell ändert (z.B. durch Hinzufügen eines Felds ``due_date``), können bestehende Daten in der Datenbank inkompatibel werden.

Diskutiert in eurer Gruppe:

- Was passiert, wenn du eine neue erforderliche Spalte zur Datenbank hinzufügst?
- Wie würdest du mit bestehenden Zeilen umgehen, die das neue Feld nicht haben?
- Welche Strategien gibt es für die Migration von Datenschemata?

.. hint::

   Werkzeuge wie `Alembic <https://alembic.sqlalchemy.org/>`__ oder `yoyo-migrations <https://ollycope.com/software/yoyo/latest/>`__ helfen bei der Verwaltung von Datenbankmigrationen in Python.


Reflexionsfragen
--------------------

- Welche Vorteile bietet das Repository Pattern?
- Wie erleichtert das Pattern das Testen?
- Wann würdest du JSON-Dateien einer Datenbank vorziehen?
- Was würde sich ändern, wenn du von DuckDB zu PostgreSQL wechseln würdest?

.. seealso::

   - `Erklärung des Repository Pattern <https://martinfowler.com/eaaCatalog/repository.html>`__
   - `SQLModel - Pydantic + SQLAlchemy <https://sqlmodel.tiangolo.com/>`__
   - `DuckDB Python API <https://duckdb.org/docs/api/python/overview>`__
