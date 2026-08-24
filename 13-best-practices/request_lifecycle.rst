Lebenszyklus einer HTTP-Anfrage in FastAPI
------------------------------------------

.. mermaid::

   sequenceDiagram
       participant Client
       participant Uvicorn
       participant FastAPI
       participant Endpoint

       Client->>Uvicorn: HTTP-Anfrage
       Uvicorn->>FastAPI: ASGI-Anfrage
       FastAPI->>FastAPI: Routing-Abgleich
       FastAPI->>FastAPI: Middleware aufrufen
       FastAPI->>FastAPI: Abhängigkeiten auflösen
       FastAPI->>FastAPI: Parameter validieren
       FastAPI->>Endpoint: Funktion aufrufen
       Endpoint->>Endpoint: Geschäftslogik
       Endpoint-->>FastAPI: Rückgabewert
       FastAPI-->>FastAPI: Antwort serialisieren
       FastAPI-->>Uvicorn: ASGI-Antwort
       Uvicorn-->>Client: HTTP-Antwort


Wenn ein Client eine Anfrage an deine FastAPI-Anwendung sendet, durchläuft sie mehrere Schichten:

1. **Client sendet Anfrage**: Ein Browser, curl oder ein Python-Client sendet eine HTTP-Anfrage an den Server
2. **Der Uvicorn-ASGI-Server empfängt die Anfrage**: Uvicorn nimmt die Verbindung an und parst die rohen HTTP-Daten. Das ASGI (Asynchronous Server Gateway Interface) ermöglicht asynchrone Unterstützung für performante Anwendungen
3. **Routing**: Die Anfrage-URL wird mit den registrierten Path Operations abgeglichen. Middleware wird aufgerufen. Beides wird von der Bibliothek `starlette` gehandhabt
4. **Auflösung von Abhängigkeiten**: FastAPI löst alle im Endpunkt deklarierten Abhängigkeiten auf
5. **Parametervalidierung**: Path-, Query- und Body-Parameter werden extrahiert und validiert
6. **Endpunkt aufrufen**: Deine Python-Funktion läuft und erzeugt einen Rückgabewert
7. **Serialisierung der Antwort**: Der Rückgabewert wird in JSON (oder ein anderes Format) umgewandelt
8. **Antwort gesendet**: Die HTTP-Antwort läuft über Uvicorn zurück zum Client
