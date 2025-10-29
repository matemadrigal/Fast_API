from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()

# Modelo Pydantic para Veterinario
class Veterinario(BaseModel):
    id: str
    nombre: str
    especialidad: str
    telefono: str
    experiencia_años: int

# Base de datos simulada (en memoria)
veterinarios_db: dict[str, Veterinario] = {}

# POST - Crear veterinario
@router.post("/veterinarios", response_model=Veterinario)
async def create_veterinario(veterinario: Veterinario):
    """
    Crear un nuevo veterinario en la base de datos.
    URL: 127.0.0.1:8000/veterinarios
    """
    if veterinario.id in veterinarios_db:
        raise HTTPException(status_code=400, detail="Veterinario ya existe")

    veterinarios_db[veterinario.id] = veterinario
    return veterinario

# PUT - Actualizar veterinario
@router.put("/veterinarios/{veterinario_id}", response_model=Veterinario)
async def update_veterinario(veterinario_id: str, veterinario: Veterinario):
    """
    Actualizar un veterinario existente.
    URL: 127.0.0.1:8000/veterinarios/v_id=X
    """
    if veterinario_id not in veterinarios_db:
        raise HTTPException(status_code=404, detail="Veterinario no encontrado")

    veterinario.id = veterinario_id  # Asegurar que el ID coincida
    veterinarios_db[veterinario_id] = veterinario
    return veterinario

# GET - Obtener todos los veterinarios
@router.get("/veterinarios/all", response_model=List[Veterinario])
async def get_veterinarios():
    """
    Devuelve una lista de objetos de Veterinario.
    URL: 127.0.0.1:8000/veterinarios/all
    """
    return list(veterinarios_db.values())

# GET - Obtener veterinario por ID
@router.get("/veterinarios/v_id={veterinario_id}", response_model=Veterinario)
async def get_veterinario_by_id(veterinario_id: str):
    """
    Devuelve un Veterinario con ese Id.
    URL: 127.0.0.1:8000/veterinarios/v_id=X
    """
    if veterinario_id not in veterinarios_db:
        raise HTTPException(status_code=404, detail="Veterinario no encontrado")

    return veterinarios_db[veterinario_id]

# DELETE - Eliminar veterinario (bonus)
@router.delete("/veterinarios/{veterinario_id}")
async def delete_veterinario(veterinario_id: str):
    """
    Eliminar un veterinario de la base de datos.
    URL: 127.0.0.1:8000/veterinarios/X
    """
    if veterinario_id not in veterinarios_db:
        raise HTTPException(status_code=404, detail="Veterinario no encontrado")

    deleted = veterinarios_db.pop(veterinario_id)
    return {"message": "Veterinario eliminado", "veterinario": deleted}
