from fastapi import FastAPI
from routers import tutors, animais, atendimentos

app = FastAPI(title="API Tutores e Animais")

app.include_router(tutors.router)
app.include_router(animais.router)
app.include_router(atendimentos.router)
