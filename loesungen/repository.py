"""
Repository: verantwortlich für Kontakt mit der Datenbank
"""
import duckdb

duckdb.connect("quiz.db")

def get_question(question_id: str):
    """Beispiel für eine Funktion, die Daten abfragt"""
    ...


# Beispielcode: Tabelle mit SQL erstellen und abfragen
con.execute("""CREATE TABLE enten (
    id INTEGER PRIMARY KEY,
    name VARCHAR(20) NOT NULL,
    farbe VARCHAR,
    beschreibung TEXT,
    laenge NUMERIC
    )""")
con.execute("""INSERT INTO enten VALUES (1, 'Donald', 'orange', 'typische Ente', 1.234);""")
c = con.execute("""SELECT * FROM enten""")
print(c.fetchall())

# Beispielcode: JSON direkt in Duckdb laden
duckdb.read_json("quiz.json")
c = con.execute("""SELECT * FROM 'quiz.json' LIMIT 3;""")
c.fetchall()
duckdb.read_json("quiz.json")



duckdb.read_json("quiz.json")
c = con.execute("""SELECT * FROM 'quiz.json' WHERE topic='operatoren' LIMIT 3;""")
c.fetchall()