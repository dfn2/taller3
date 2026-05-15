from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient
from datetime import datetime
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Conexión a MongoDB - usa variable de entorno en Render, o directa local
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://ISIS2304C21202610:IR4t4OIUwnW8@157.253.236.88:8087/")
client = MongoClient(MONGO_URI)
db = client["ISIS2304C21202610"]  # <-- tu base de datos


@app.get("/")
def inicio():
    return {"estado": "API funcionando correctamente"}


# ─── COMENTARIOS ────────────────────────────────────────────────────────────────

@app.get('/bares/{bar_id}/comentarios')
def get_comentarios(bar_id: int):
    comentarios = list(db["comentarios_bares"].find({"bar_id": bar_id}, {"_id": 0}))
    return comentarios


@app.post('/bares/{bar_id}/comentarios')
def post_comentario(bar_id: int, datos: dict):
    datos['bar_id'] = bar_id
    datos['date'] = datetime.now().isoformat()
    db["comentarios_bares"].insert_one(datos)
    datos.pop('_id', None)  # quitar el _id que agrega MongoDB antes de retornar
    return {'mensaje': 'Comentario guardado'}


# ─── EVENTOS ────────────────────────────────────────────────────────────────────

@app.get('/bares/{bar_id}/eventos')
def get_eventos(bar_id: int):
    eventos = list(db["eventos"].find({"bar_id": bar_id}, {"_id": 0}))
    return eventos


@app.post('/bares/{bar_id}/eventos')
def post_evento(bar_id: int, datos: dict):
    datos['bar_id'] = bar_id
    datos['fecha_creacion'] = datetime.now().isoformat()
    db["eventos"].insert_one(datos)
    datos.pop('_id', None)  # quitar el _id que agrega MongoDB antes de retornar
    return {'mensaje': 'Evento guardado'}
