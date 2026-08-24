
Datenzentrierte APIs
====================

.. topic:: Ziel

   In diesem Kapitel implementierst du eine datenzentrierte REST-API mit Standard-Endpunkten zum Erstellen, Lesen, Aktualisieren und Löschen von Ressourcen.

In einer datenzentrierten API ist die **Ressource** das zentrale Konzept.
Eine Ressource ist jedes Datenobjekt, das über die API identifiziert, abgerufen und bearbeitet werden kann.
Beispiele sind Benutzer, Produkte, Bestellungen oder Aufgaben.

Jede Ressource hat typischerweise:

- einen eindeutigen Bezeichner (ID)
- eine Reihe von Attributen
- Beziehungen zu anderen Ressourcen

CRUD-Operationen
----------------

CRUD steht für die vier grundlegenden Operationen auf Objekten (Ressourcen):

.. list-table::
   :header-rows: 1
   :widths: 15 15 50

   * - HTTP-Methode
     - Daten
     - Beschreibung
   * - GET
     - nur URL-Parameter
     - **Abrufen** eines oder mehrerer Objekte
   * - POST
     - JSON-Payload und/oder Dateien
     - **Erstellen** eines neuen Objekts
   * - PUT
     - JSON-Payload und/oder Dateien
     - **Aktualisieren** eines bestehenden Objekts
   * - DELETE
     - Payload erlaubt, aber unüblich
     - **Entfernen** eines Objekts
   * - QUERY
     - JSON-Payload und/oder Dateien
     - **Abrufen** eines Objekts (Alternative zu GET für komplexere Situationen)


Idempotenz
-----------

Eine Operation ist **idempotent**, wenn ihr mehrfacher Aufruf denselben Effekt hat wie ein einmaliger Aufruf.
Das ist wichtig für den Aufbau zuverlässiger APIs:

- **POST** ist NICHT idempotent (mehrfaches Erstellen kann Duplikate erzeugen)
- **GET** ist idempotent (das Lesen von Daten verändert sie nicht)
- **PUT** ist idempotent (einen Wert zweimal auf X zu setzen ergibt dasselbe Ergebnis)
- **DELETE** kann idempotent sein oder nicht (Designentscheidung)


Exercise 1: Eine Ressourcenstruktur entwerfen
---------------------------------------------

Zeichne ein Klassendiagramm für die **Ressourcenstruktur** einer **Mehrbenutzer-Todo-Listen-Anwendung**.
Gehe die folgenden Teilaufgaben durch:

- Welche Entitäten brauchst du? (Benutzer, Listen, Aufgaben, ...)
- Welche Attribute sollte jede Entität haben?
- Wie sind die Entitäten miteinander verbunden (Eins-zu-viele, Viele-zu-viele)?


Exercise 2: Pydantic-Modelle erstellen
--------------------------------------

Erstelle basierend auf deinem Entwurf Pydantic-Modelle für die Todo-Listen-App.
Verwende die obige Liste von Richtlinien zur Wahl der Attribute.

.. hint::

   In Pydantic kannst du ``datetime``-Felder verwenden:

   .. code-block:: python

      from datetime import datetime
      from pydantic import BaseModel

      class MyEntity(BaseModel):
          ...
          created_at: datetime | None = None


Exercise 3: Verfügbare Ressourcen festlegen
-------------------------------------------

Der Entwurf eines Ressourcenmodells ähnelt stark dem Entwurf eines Datenmodells in anderen Kontexten.
Es gibt einen bemerkenswerten Unterschied: Nicht alle Entitäten müssen direkt über die API verfügbar sein.
Bei Eltern-Kind-Beziehungen hast du folgende Optionen:

- separate Endpunkte für Operationen auf dem Eltern- und dem Kindobjekt erstellen
- Endpunkte für das Elternobjekt erstellen und dabei auch die Kindobjekte abrufen oder ändern.

Das funktioniert, weil JSON-Objekte das Einreichen oder Zurückgeben verschachtelter Objekte erlauben.

Exercise 4: Standard-Endpunkte erstellen
----------------------------------------

Erstelle Funktionssignaturen für jede verfügbare Ressource, die die CRUD-Fälle abdecken.
Hier ist ein Standardsatz von Endpunkten für eine Ressource, der konsistent und idealerweise idempotent ist.
Endpunkte, die der Standardspezifikation folgen, sollten keine Seiteneffekte haben.

.. code::

    # neu erstellen
    POST /questions/  -> Question

    # eins lesen
    GET /questions/<question_id>/ -> Question

    # mehrere lesen
    GET /questions/ -> [Question]

    # aktualisieren
    PATCH /questions/<question_id>/ -> Question

    # ersetzen
    PUT /questions/<question_id>/ -> Question

    # löschen
    DELETE /questions/<question_id> -> None

    # neues Child-Objekt erstellen
    POST /questions/<question_id>/child/ -> Child



Reflexionsfragen
--------------------

- Was sollte passieren, wenn du versuchst, eine nicht existierende Ressource zu löschen?
- Was sollte passieren, wenn eine POST-Anfrage mit denselben Daten zweimal gesendet wird?
- Warum ist Idempotenz für PUT wichtig, aber nicht für POST?

.. seealso::

   - `REST-API-Design <https://restfulapi.net/>`__
   - `HTTP-Methoden <https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods>`__
   - `FastAPI Path Operations <https://fastapi.tiangolo.com/tutorial/first-steps/>`__
