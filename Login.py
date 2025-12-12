from fastapi import APIRouter
from models.schemas import LoginRequest

router = APIRouter(prefix="/auth", tags=["Autenticação"])


@router.post("/login", status_code=200)
async def login(dados: LoginRequest):
    return {"message": "Login endpoint"}
