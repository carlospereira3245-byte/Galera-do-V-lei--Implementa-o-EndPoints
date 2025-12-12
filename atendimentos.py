from fastapi import APIRouter, Query, Path
from models.schemas import AtendimentoCreate

router = APIRouter(prefix="/atendimentos", tags=["Atendimentos"])


@router.get("/", status_code=200)
async def listar_atendimentos(
    animal_id: int | None = Query(default=None),
    tutor_id: int | None = Query(default=None),
    order: str | None = Query(default=None)
):
    return {"message": "Listar atendimentos"}


@router.post("/", status_code=201)
async def criar_atendimento(atendimento: AtendimentoCreate):
    return {"message": "Atendimento criado"}


@router.delete("/{id}", status_code=204)
async def deletar_atendimento(id: int = Path(...)):
    return
