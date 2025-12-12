from pydantic import BaseModel
from typing import Optional
from datetime import date


class TutorCreate(BaseModel):
    nome: str
    email: str
    telefone: str


class AnimalCreate(BaseModel):
    nome: str
    especie: str
    raca: Optional[str]
    ano_nascimento: int
    data_nascimento: Optional[date]
    tutor_id: int


class AtendimentoCreate(BaseModel):
    animal_id: int
    descricao: str
    data: date


class LoginRequest(BaseModel):
    username: str
    password: str
