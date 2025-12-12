from fastapi import APIRouter, Query, Path
from models.schemas import AnimalCreate

router = APIRouter(prefix="/animais", tags=["Animais"])


@router.get("/", status_code=200)
async def listar_animais(
    species: str | None = Query(default=None),
    order: str | None = Query(default=None)
):
    return {"message": "Listar animais"}


@router.get("/{id}", status_code=200)
async def obter_animal(id: int = Path(...)):
    return {"message": f"Obter animal {id}"}


@router.post("/", status_code=201)
async def criar_animal(animal: AnimalCreate):
    return {"message": "Animal criado"}


@router.put("/{id}", status_code=200)
async def atualizar_animal(id: int, animal: AnimalCreate):
    return {"message": f"Atualizar animal {id}"}


@router.delete("/{id}", status_code=204)
async def deletar_animal(id: int):
    return
