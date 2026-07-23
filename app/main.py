from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app import crud, schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="TaskFlow API",
    description="API para gerenciamento de chamados de TI",
    version="1.0.0",
)


@app.get("/")
def home():
    return {"message": "Bem-vindo à API TaskFlow"}


@app.post("/chamados", response_model=schemas.ChamadoResponse)
def criar_chamado(chamado: schemas.ChamadoCreate, db: Session = Depends(get_db)):
    return crud.criar_chamado(db, chamado)


@app.get("/chamados", response_model=list[schemas.ChamadoResponse])
def listar_chamados(db: Session = Depends(get_db)):
    return crud.listar_chamados(db)