from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import json
import random

app = FastAPI()

# Pasta de arquivos estáticos (CSS, imagens, etc.)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates HTML
templates = Jinja2Templates(directory="templates")

# Carrega os hexagramas
with open("hexagramas.json", "r", encoding="utf-8") as arquivo:
    HEXAGRAMAS = json.load(arquivo)


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.get("/sorte", response_class=HTMLResponse)
def sorte(request: Request):

    hexagrama = random.choice(HEXAGRAMAS)

    return templates.TemplateResponse(
        request=request,
        name="resultado.html",
        context={
            "hexagrama": hexagrama
        }
    )