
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

Richtlinien zur Wahl von Attributen
-----------------------------------

Allgemeine Überlegungen:
++++++++++++++++++++++++

- halte dich an Namenskonventionen (Groß-/Kleinschreibung usw.)
- was bedeutet ein fehlender Wert?
- was bedeutet ein leerer Wert?

**Wie würden deine Attributwerte die folgenden Fälle unterscheiden?**

.. code::

    F: Welche Farbe hat dein Fahrrad?

    A1: Ich weiß es nicht.

    A2: Das sage ich dir nicht.

    A3: Es hat keine.

    A4: Keine der Farben, die du kennst.

Bezeichner:
++++++++++++

Die Wahl von Bezeichnern ist trickreicher, als man denkt.
In vielen Fällen sollen deine Bezeichner:

- eindeutig sein
- dauerhaft sein (nur einmal pro Lebensdauer der API vergeben werden)
- unvorhersehbar sein (um zu verhindern, dass Angreifer IDs erraten, und für besseres Sharding)
- nur ASCII-Zeichen verwenden
- schnell sein (nicht zu lang)
- informationsdicht sein
- überprüfbar sein (um Tippfehler zu erkennen)
- teilbar / leicht zu lesen und zu kopieren sein
- zufällige Bytes sind gut
- von UUIDs wird abgeraten (eher lang)

Eine gute Praxis ist es, **Crockford-Base-32-Zeichen** zu verwenden (a-z, 0-9, aber keines von ``ilou``) und den Modulus durch 37 als Prüfsumme anzuhängen.

.. note::

    In vielen Fällen wirst du wollen, dass deine API sich um die Vergabe von Bezeichnern kümmert,
    obwohl es auch Ausnahmen gibt.


Numerische Werte:
+++++++++++++++++

- gib eine Einheit im Namen an, falls zutreffend
- erzwinge Grenzwerte (auch weil sich Grenzwerte zwischen Programmiersprachen unterscheiden)
- wie viel numerische Präzision brauchst du?
- musst du Floats auf Gleichheit vergleichen (probier 0.1 + 0.2)?
- auf welche Zeitzone beziehen sich Zeitstempel?
- erwäge, große Zahlen als Strings zu serialisieren

Zeichenketten-Werte:
++++++++++++++++++++

- gibt es eine Mindest- oder Maximallänge?
- gibt es spezielle Werte wie `"default"`?
- gibt es eine Maximallänge für Werte von Listen?
- gibt es eine Maximallänge für Schlüssel/Werte von Dictionaries?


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
    POST /items/  -> Item

    # eins lesen
    GET /items/<item-id>/ -> Item

    # mehrere lesen
    GET /items/ -> [Item]

    # aktualisieren
    PATCH /items/<item-id>/ -> Item

    # ersetzen
    PUT /items/<item-id>/ -> Item

    # löschen
    DELETE /items/<item-id> -> None

    # neues Kindobjekt erstellen
    POST /items/<item-id>/child/ -> Child



Reflexionsfragen
--------------------

- Was sollte passieren, wenn du versuchst, eine nicht existierende Ressource zu löschen?
- Was sollte passieren, wenn eine POST-Anfrage mit denselben Daten zweimal gesendet wird?
- Warum ist Idempotenz für PUT wichtig, aber nicht für POST?

.. seealso::

   - `REST-API-Design <https://restfulapi.net/>`__
   - `HTTP-Methoden <https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods>`__
   - `FastAPI Path Operations <https://fastapi.tiangolo.com/tutorial/first-steps/>`__
