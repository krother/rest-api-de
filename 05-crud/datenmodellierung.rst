
Datenmodellierung
=================

.. note::

    **Aufwärmübung:**

    Zählt so viele Datentypen auf wie möglich.

Identifikatoren
---------------

Schaue dir folgende Datenbank-ID's an. Welche sind gut oder schlecht geeignet, um Daten zu identifizieren?

.. code::

   max.mueller@email.de
   1
   user_001
   a
   a4bf2m8
   Il1O0o
   550e8400-e29b-41d4-a716-446655440000
   ABC123!@#
   あいう123
   temp_id_will_change
   2024-01-15-record-42

Richtlinien für Identifikatoren
-------------------------------

Die Wahl von Identifikatoren (Bezeichnern) ist trickreicher, als man denkt.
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

Attribute:
----------

Auch bei den übrigen Datenfeldern gibt es Fragen die nicht offensichtlich sind.
Zum Beispiel musst du entscheiden was fehlende und leere Werte bedeuten.
Hier ein Beispiel:

**Wie würden deine Attributwerte die folgenden Fälle unterscheiden?**

.. code::

    Welche Farbe hat dein Fahrrad?

    a) ich weiß es nicht.
    b) das sage ich dir nicht.
    c) es hat keine.
    d) keine der Farben, die du kennst.
    e) gelb-schwarz getigert
    f) das darf ich dir nicht sagen.
    g) heute oder letzte Woche?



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


Fragen zur Datenmodellierung
----------------------------

Hier ist eine Checkliste mit Fragen, die bei der Datenmodellierung in einem neuen Projekt helfen können:

1. Wie viele Daten gibt es?
2. Wie stark werden die Daten voraussichtlich anwachsen?
3. Was sind deine 3 wichtigsten Anwendungsfälle / Nutzungsszenarien?
4. Wer soll die Daten verwenden?
5. Wie sollen die Daten gespeichert werden?
6. Wie werden Backups und Transaktionslogs verwaltet?
7. Soll es inkrementelle Updates geben?
8. Gibt es ein fest stehendes Vokabular (unveränderliche Begriffe)?
9. Gibt es Anwendungsfälle, die im Konflikt zueinander stehen (z.B. OLTP vs OLAP)
10. Was für Änderungen am Datenmodell oder der Nutzung erwartest du in Zukunft?
11. Welche Anwendungsfälle oder Queries müssen schnell sein? Wie schnell genau?
12. Was macht einen Eintrag eindeutig identifizierbar?
