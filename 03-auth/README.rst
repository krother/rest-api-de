
Authentifizierung
=================

.. topic:: Ziel

   In diesem Kapitel sicherst du deine API mit JSON Web Tokens (JWT) ab
   und lernst, wie du Authentifizierung in FastAPI integrierst.


Der OAuth2-Prozess
------------------

OAuth2 ist ein Autorisierungsprotokoll, das Zugriff ermöglicht, ohne Passwörter zu teilen.
Es basiert auf einer dritten Stelle, dem **Auth Server**, um ein Token zu erzeugen.
Dieses Token wird normalerweise mit einem kryptografischen Algorithmus signiert.

Das OAuth2-Protokoll trifft mehrere Annahmen:

- eine **sichere Übertragung von Geheimnissen** zwischen dem Auth Server und dem API-Server ist möglich. Dies kann lange vor jeder Anfrage geschehen. Eine wichtige Frage ist, welcher Authentifizierungsquelle deine API vertrauen soll und für wie lange.
- der Client kann sich sicher beim Auth Server identifizieren
- der Client kann das Token verschlüsselt zum API-Server übertragen

.. mermaid::

   sequenceDiagram
       participant Client
       participant API
       participant AuthServer

       Client->>AuthServer: Login (Benutzername/Passwort)
       AuthServer->>Client: JWT Token
       Client->>API: Anfrage + JWT Token
       API->>API: Token prüfen
       API->>Client: Geschützte Ressource

Als Token wird typischerweise ein **JWT** (JSON Web Token) verwendet. Es besteht aus einem **Header**, der den für die Signatur verwendeten Algorithmus enthält, einer **Payload**, die typischerweise mindestens eine Benutzer-ID enthält, und einer **Signatur**, die zur Authentifizierung dient.
Wenn ein solches Token als HTTP-Anfrage an einen Server gesendet wird, wird es auch als **Bearer Token** bezeichnet.

In der Praxis werden mehrere Varianten des OAuth2-Prozesses verwendet.
Zum Beispiel könntest du das signierte JWT bei jeder HTTP-Anfrage senden, oder es einmalig verwenden, um einen kryptografischen Schlüssel für sicheren Datenverkehr auszutauschen. In jedem Fall sollten verschlüsselte **HTTPS**-Verbindungen verwendet werden. Typischerweise wird HTTPS von einem Proxy-Server und nicht von FastAPI übernommen, und wir werden es hier ignorieren.


Übung 1: Ein JWT erstellen und dekodieren
-----------------------------------------

Installiere die PyJWT-Bibliothek mit Unterstützung für Kryptografie:

.. code-block:: bash

   uv add "pyjwt[crypto]"

Erstelle ein einfaches JWT-Token:

.. code-block:: python

   import jwt

   payload = {"user_id": 42, "username": "ada"}
   secret = "..."

   token = jwt.encode(payload=payload, key=secret, algorithm="HS256")
   print(token)

Kopiere das Token und füge es bei `jwt.io <https://jwt.io>`_ ein, um seinen Inhalt zu dekodieren und zu untersuchen.

Dekodiere das Token in Python:

.. code-block:: python

   decoded = jwt.decode(token, key=secret, algorithms=["HS256"])
   print(decoded)

.. note::

   HS256 ist ein **symmetrischer** Algorithmus. Auf einem Server würdest du typischerweise einen asymmetrischen Algorithmus verwenden.

.. warning::

   Es ist entscheidend zu verstehen, dass die vom JWT transportierte Information nicht selbst verschlüsselt ist.
   Jeder Base64-Decoder kann auf die Payload zugreifen, ohne das Geheimnis zu kennen.
   Das Geheimnis kann jedoch verwendet werden, um die **Signatur** im JWT zu prüfen.

Übung 2: JWT mit RSA signieren
------------------------------

RSA bietet asymmetrische Verschlüsselung: signieren mit einem privaten Schlüssel, verifizieren mit einem öffentlichen Schlüssel.

Erzeuge ein RSA-Schlüsselpaar:

.. code-block:: bash

   ssh-keygen -t rsa -b 2048 -f rsa.key -N ""

Signiere ein Token mit dem privaten Schlüssel:

.. code-block:: python

   import jwt
   from cryptography.hazmat.primitives import serialization

   # Privaten Schlüssel laden
   with open("rsa.key", "r") as f:
       private_key_data = f.read()

   private_key = serialization.load_ssh_private_key(
       private_key_data.encode(),
       password=None
   )

   # Token erstellen und signieren
   payload = {"user_id": 42, "username": "ada"}
   token = jwt.encode(payload=payload, key=private_key, algorithm="RS256")
   print(token)

Verifiziere das Token mit dem öffentlichen Schlüssel:

.. code-block:: python

   # Öffentlichen Schlüssel laden
   with open("rsa.key.pub", "r") as f:
       public_key_data = f.read()

   public_key = serialization.load_ssh_public_key(public_key_data.encode())

   # Verifizieren und dekodieren
   decoded = jwt.decode(token, key=public_key, algorithms=["RS256"])
   print(decoded)


Übung 3: Dependency Injection
-----------------------------

FastAPI verwendet **Dependency Injection**, um Authentifizierung zu handhaben.
Die Abhängigkeit wird von FastAPI aufgelöst, bevor die Funktion aufgerufen wird.
In der Praxis funktioniert das sehr ähnlich wie das `Decorator Pattern <https://refactoring.guru/design-patterns/decorator>`__, nur dass es syntaktisch huckepack auf Pythons Type-Hint-System reitet.

Erstelle in einem ersten Schritt eine Platzhalterfunktion, die den Injektionsmechanismus demonstriert.
Die Funktion ``get_current_user()`` wird FastAPI als Callback-Funktion übergeben. Es ist, als würde man sagen:
*"ruf das hier auf, um einen authentifizierten Benutzernamen zu erhalten"*.

.. code-block:: python

   from fastapi import FastAPI, Depends

   app = FastAPI()

   def get_current_user():
      print("Sicherheitsprüfung findet jetzt statt!")
      return "Ada"


   @app.get("/protected")
   def protected_route(user: str = Depends(get_current_user)):
      return {"message": f"Hello, {user}!"}


.. note::

   Ich bin kein großer Fan dieser Design-Lösung. In den meisten anderen Sprachen würdest du eine Klasse oder ein Interface definieren, auf Kosten ein paar weiterer Codezeilen. Ich verstehe auch, dass die Autoren von FastAPI keinen Python-Decorator verwendet haben, weil dieser bereits stark für HTTP-Routen genutzt wird. Ich schätze die Kürze der ``Depends()``-Notation, allerdings ist es zumindest einen kritischen Gedanken wert, für Sicherheit ein Syntaxelement zu verwenden, das eindeutig für etwas anderes gebaut wurde.


Übung 4: Einen Endpunkt schützen
--------------------------------

Jetzt kannst du den Ansatz mit dem JWT-Token kombinieren, das du zuvor erzeugt hast.
Dabei simulierst du das Aufsetzen eines Auth-Servers, der JWT-Tokens erzeugt.
Ersetze die Funktion ``get_current_user()`` durch Folgendes:

Setze für **SECRET_KEY** das beim Generieren des ersten Tokens verwendete secret ein.

.. code-block:: python

   from fastapi import FastAPI, Depends, HTTPException, status
   from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
   import jwt

   security = HTTPBearer()

   SECRET_KEY = "..."

   def get_current_user(
       credentials: HTTPAuthorizationCredentials = Depends(security)
   ):
       token = credentials.credentials
       try:
           payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
           return payload["username"]
       except jwt.InvalidTokenError:
           raise HTTPException(
               status_code=status.HTTP_401_UNAUTHORIZED,
               detail="Invalid token",
           )

.. note::

   Der an den Endpunkt zurückgegebene Benutzer ist jetzt ein ``dict``, kein ``str`` mehr.

Teste den Endpunkt auf: `http://localhost:8000/docs <http://localhost:8000/docs>`__ . Dort sollte ein neuer Knopf **"Authorize"** zu finden sein, wo du das Token einfügen kannst. 

1. Erzeuge ein Token mit dem Code aus Exercise 1
2. Sende eine Anfrage mit dem Authorization-Header:

Du kannst die Anfrage auch mit **curl** schicken:

.. code-block:: bash

   curl -H "Authorization: Bearer <your-token>" http://localhost:8000/protected

Übung 5: RSA-Tokens
-------------------

Falls du für den produktiven Einsatz keinen JWT-Server für OAuth2 aufsetzen möchtest, könntest du stattdessen ein privates/öffentliches Schlüsselpaar verwenden.
In diesem Fall müsstest du Folgendes tun:

1. Jeder Client muss sein eigenes Schlüsselpaar erzeugen
2. Der API-Server muss den **öffentlichen Schlüssel** jedes Clients speichern
3. Der Client erstellt ein JWT und signiert es mit seinem **privaten Schlüssel**
4. Der Client greift auf einen Endpunkt zu und sendet das JWT mit
5. Der Server verifiziert die Signatur mit dem öffentlichen Schlüssel.

Übung 6: Middleware
-------------------

Erstelle eine `FastAPI-Middleware <https://fastapi.tiangolo.com/tutorial/middleware/>`__, die für **jede Anfrage** ein Bearer Token validiert, sodass du nicht versehentlich einen einzelnen Endpunkt offenlegst, weil du `Depends()` vergessen hast.

Reflexionsfragen
--------------------

- Wer sollte das vom HS256-Algorithmus verwendete Geheimnis kennen?
- Wann würdest du symmetrische (HS256) statt asymmetrische (RS256) Signierung verwenden?
- Welche Claims sollte ein JWT für deine Anwendung enthalten?
- Wie trägt der Ablauf von JWT-Tokens dazu bei, eine Anwendung sicherer zu machen?
- Welche Information erhält ein Angreifer, wenn er ein gültiges JWT abfängt?
- Welche Information erhält ein Angreifer, wenn er ein abgelaufenes JWT abfängt?

.. seealso::

   - `OAuth2-Tutorial mit Passwörtern in der FastAPI-Dokumentation <https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/>`__
   - `OAuth2-Spezifikation <https://oauth.net/2/>`__
   - `JWT-Einführung <https://jwt.io/introduction>`__
