
Vorbereitungen
==============

Bevor du mit der Erstellung von FastAPI-Servern beginnen kannst, musst du ein paar Programme installieren:

- Python
- Visual Studio Code oder PyCharm
- Python-Bibliotheken


Übung 1: Python installieren
----------------------------

Gehe zu `www.python.org/downloads <https://www.python.org/downloads/>`__ und lade die Python-Version für dein System herunter.
Zum Ausprobieren und Lernen empfehle ich, die **zweitneueste** Version zu verwenden.
Dabei kannst du sicher sein, dass alle Bibliotheken bereits angepasst wurden.

Dieses Tutorial sollte mit Python-Versionen 3.12 und neuer funktionieren.

Falls du bereits eine andere Python-Distribution hast, z.B. **Anaconda**, sollte das ebenfalls funktionieren.

Führe das Installationsprogramm aus.

.. hint::

    Achte unter Windows darauf, das Kästchen **"add Python to PATH"** anzuhaken, damit du Python vom Terminal aus verwenden kannst.

    .. figure:: images/path.png

Übung 2: VS Code installieren
-----------------------------

Lade den Code-Editor **Visual Studio Code** von `code.visualstudio.com/ <https://code.visualstudio.com/>`__ herunter und installiere ihn.

Installiere anschließend die Python-Erweiterung:

- starte VSCode
- öffne den Erweiterungen-Tab auf der linken Seite (die vier quadratischen Symbole)
- suche nach der **Python**-Erweiterung und installiere sie.

.. note::

    Wenn du bereits mit PyCharm vertraut bist, kannst du auch dieses verwenden.

Übung 3: Bibliotheken installieren
----------------------------------

Erstelle einen neuen Ordner für das Kursprojekt und lege die folgende ``pyproject.toml``-Datei dort ab:

.. literalinclude:: 01-hello-world/pyproject.toml

Verwende dann den Paketmanager ``uv``, um eine virtuelle Umgebung zu erstellen.
Öffne ein Terminal, wechsle in den Projektordner und gib ein:

.. code-block:: bash

    curl -LsSf https://astral.sh/uv/install.sh | sh
    uv sync

Du solltest sehen, wie mehrere Pakete heruntergeladen werden. Ein ``.venv``-Ordner sollte erscheinen.

Erinnerung: Terminal-Befehle
----------------------------

Während dieses Tutorials wirst du das Terminal ein wenig benutzen.
Falls du es bisher nicht viel verwendet hast, hier die wichtigsten Befehle:

=========================== ================== ============================================
Windows                     Linux/MacOS        Beschreibung
=========================== ================== ============================================
``dir``                     ``ls``             Dateien und Ordner auflisten
``cd <name>``               ``cd <name>``      in einen Ordner wechseln
``cd "C:\Users\Jane Doe\"`` ``cd jane\ doe``   in einen Ordner mit Laufwerksname und Leerzeichen wechseln
``cd ..``                   ``cd ..``          eine Ebene nach oben gehen
``[TAB]``                   ``[TAB]``          automatische Vervollständigung von Ordner- und Dateinamen
``[UP ARROW]``              ``[UP ARROW]``     letzter Befehl
=========================== ================== ============================================
