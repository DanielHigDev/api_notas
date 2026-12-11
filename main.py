from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()
tareas = [{"id": 1, "texto": "comer"}, {"id": 2, "texto": "jugar"}, {"id": 4, "texto": "caminar"}]

@app.get("/tareas")
def lista_tareas(texto: str | None=None):
    
    resultado=tareas
    if texto is not None:
        resultado=[tarea for tarea in resultado if tarea["texto"]==texto]
    return resultado

@app.get("/tareas/{id}")
def ver_tarea(id: int):
    for tarea in tareas:
        if tarea["id"] == id:
            return tarea
    raise HTTPException(status_code=404, detail="Tarea no encontrada")

class TareaNueva(BaseModel):    
    texto: str

contador_tarea = 4
@app.post("/tareas", status_code=201)
def crear_tarea(tarea: TareaNueva):
    global contador_tarea
    texto_limpio = tarea.texto.strip()

    if texto_limpio == "":
        raise HTTPException(status_code=422, detail="El texto no puede estar vacío")
    
    contador_tarea += 1
    nuevo_id = contador_tarea
    
    nueva_tarea={
    "id": nuevo_id,
    "texto": texto_limpio
    }
    
    tareas.append(nueva_tarea)
    return nueva_tarea

@app.delete("/tareas/{id}", status_code=204)
def eliminar_tarea(id:int):
    for tarea in tareas:
        if tarea["id"] == id:
            tareas.remove(tarea)
            return
    raise HTTPException(status_code=404, detail= "no existe esa tarea")

@app.put("/tareas/{id}")
def actualizar_tarea(id:int, tarea_actualizada:TareaNueva):
    
    texto_limpio = tarea_actualizada.texto.strip()
    if texto_limpio == "":
        raise HTTPException(status_code=422, detail="El texto no puede estar vacío")
            
    for tarea in tareas:
        if tarea["id"] == id:
            tarea["texto"] = texto_limpio  
            return tarea
    raise HTTPException(status_code=404, detail="Tarea no encontrada")