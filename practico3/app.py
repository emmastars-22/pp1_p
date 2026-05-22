from fastapi import FastAPI, Path, HTTPException
from typing import Annotated
from pydantic import BaseModel, Field

app = FastAPI()

app.title = "Practico_3"

IdCorrecto = Annotated[int, Path(gt=0, description="ID del juego debe ser mayor que 0.")]
StrCorto = Annotated[str, Field(min_length=4, max_length=40)]
Precio = Annotated[float, Field(ge=0, le=99999, default=10000)]
BoolActivo = Annotated[bool, Field(description="¿Sigue disponible?")]

class Juego(BaseModel):
    id: IdCorrecto
    nombre: StrCorto
    genero: StrCorto
    precio: Precio
    activo: BoolActivo = True

class JuegoUpdate(BaseModel):
    nombre: StrCorto
    genero: StrCorto
    precio: Precio
    activo: BoolActivo = True

juegos = [
    {"id": 1, "nombre": "Hades", "genero": "Roguelike", "precio": 14000, "activo":True},
    {"id": 2, "nombre": "Dark Souls", "genero": "Soulslike", "precio": 20000, "activo":True},
    {"id": 3, "nombre": "Sims 4", "genero": "Simulacion", "precio": 43000, "activo":True},
    {"id": 4, "nombre": "Silent Hills", "genero": "Survival Horror", "precio": 17000, "activo":True},
    {"id": 5, "nombre": "Bloodborne", "genero": "Soulslike", "precio": 32000, "activo":True},
    {"id": 6, "nombre": "Hollow Knight", "genero": "Metroidvania", "precio": 9800, "activo":True},
    {"id": 7, "nombre": "Resident Evil", "genero": "Survival Horror", "precio": 7500, "activo":True},
    {"id": 8, "nombre": "Castlevania: Symphony of the Night", "genero": "Metroidvania", "precio": 4100, "activo":True},
    {"id": 9, "nombre": "Elden Ring", "genero": "Soulslike", "precio": 54000, "activo":True}
]


NOT_FOUND = {
    404:{
        "description":"Response not found si no se encuentra el ID",
        "content":{
                    "application/json":{
                                        "example":{"detail":"Artículo no encontrado"}
                    }
                },
        },
}

@app.get("/juegos", response_model=list[Juego])             #------------------- GET TODOS ---------------------
async def get_juegos():
    return [juego for juego in juegos if juego["activo"]]


@app.get("/juegos/{id}",        #-------------------------- GET SOLO 1 -----------------------
         responses=NOT_FOUND,
         response_model=Juego,
)
async def get_juego_by_id(id: IdCorrecto):
    for juego in juegos:
        if juego["id"] == id:
            return juego
    raise HTTPException(status_code=404, detail= "Artículo no encontrado")

@app.post("/juegos", response_model=Juego) #--------------------- SUBIR ------------------
async def crear_juego(nuevo_juego: Juego):
    juegos.append(nuevo_juego)
    return nuevo_juego

@app.delete("/juegos/{id}",           #----------------------------- BORRAR --------------------
            responses=NOT_FOUND,
            response_model=Juego
)
async def borrar_juego(
    id: IdCorrecto,
    logico: BoolActivo = False
):
    for juego in juegos:
        if juego["id"] == id:
            if logico:
                juego["activo"] = False
            else:
                juegos.remove(juego)
            return juego
    raise HTTPException(status_code=404, detail="Articulo no encontrado")
    
@app.put("/juegos/{id}",            #----------------------------------EDITAR ----------------
         responses=NOT_FOUND,
         response_model=Juego
)
async def editar_juego(
    id: IdCorrecto,
    juego_a_modificar: JuegoUpdate
):
    for juego in juegos:
        if juego["id"] == id:
            juego["nombre"] = juego_a_modificar.nombre
            juego["genero"] = juego_a_modificar.genero
            juego["precio"] = juego_a_modificar.precio
            juego["activo"] = juego_a_modificar.activo
            return juego
    raise HTTPException(status_code=404, detail="Articulo no encontrado")