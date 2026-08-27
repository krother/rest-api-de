
HTML-Frontend
=============

Endpoints in FastAPI können nicht nur JSON-Dokumente liefern, sondern auch HTML-Dokumente.

Übung 1: Eine HTML-Seite
------------------------

HTML-Responses sind kein Problem. Du musst FastAPI aber sagen, dass du HTML als Ausgabe möchtest.
Definiere folgenden Endpoint:

.. code:: python

    from fastapi.responses import HTMLResponse

    app = FastAPI()

    @app.get("/", response_class=HTMLResponse)
    def startseite():
        return "<h1>Hello World</h1>"


Übung 2: Templates
------------------

Für dynamische Webseiten ist es günstig, Platzhalter für Daten im HTML-Dokument zu definieren.
Erstelle eine Datei `templates/startseite.html`:

.. code::

    <h1>{{ titel }}</h1>




Verwende Jinja2, um das Template mit Daten zu befüllen:

.. code:: python

    from jinja2 import Environment, FileSystemLoader

    env = Environment(loader=FileSystemLoader('templates'))

    @app.get("/", response_class=HTMLResponse)
    def startseite():
        template = env.get_template("startseite.html")
        return template.render(titel="Hello World")


Du solltest jetzt den Titel auf der Seite sehen.

.. note::

   Endpoints mit GET funktionieren mit HTML genauso. Formulare mit POST sind anders aber nicht wirklich schwierig.
