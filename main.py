from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn  # <--- Faltava esse carinha aqui!

app = FastAPI()

@app.get("/nada", response_class=HTMLResponse)
def fazernada():
    return """
    <html>
        <head><title>Minha Página</title></head>
        <body>
            <h1 style="color: blue;">Olá! Você está na rota /nada</h1>
            <p>Isso aqui é um <b>HTML</b> sendo servido pelo FastAPI!</p>
        </body>
    </html>
    """

@app.get("/bolinha")
def rolar_bolinha():
    return {"status": "a bolinha está rolando"}

if __name__ == "__main__":
    # Mudamos para 127.0.0.1 (localhost)
    uvicorn.run(app, host="127.0.0.1", port=8000)