from fastapi import APIRouter, Query, Path
from models.schemas import TutorCreate

router = APIRouter(prefix="/tutores", tags=["Tutores"])


@router.get("/", status_code=200)
async def listar_tutores(
    search: str | None = Query(default=None),
    order: str | None = Query(default=None)
):
    return {"message": "Listar tutores"}


@router.get("/{id}", status_code=200)
async def obter_tutor(id: int = Path(...)):
    return {"message": f"Obter tutor {id}"}


@router.post("/", status_code=201)
async def criar_tutor(tutor: TutorCreate):
    return {"message": "Tutor criado"}


@router.put("/{id}", status_code=200)
async def atualizar_tutor(id: int, tutor: TutorCreate):
    return {"message": f"Atualizar tutor {id}"}


@router.delete("/{id}", status_code=204)
async def deletar_tutor(id: int):
    return
