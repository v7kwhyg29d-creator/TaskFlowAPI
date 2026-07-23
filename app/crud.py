from sqlalchemy.orm import Session

from app import models, schemas


def criar_chamado(db: Session, chamado: schemas.ChamadoCreate):
    novo = models.Chamado(
        titulo=chamado.titulo,
        descricao=chamado.descricao,
        prioridade=chamado.prioridade,
    )

    db.add(novo)
    db.commit()
    db.refresh(novo)

    return novo


def listar_chamados(db: Session):
    return db.query(models.Chamado).all()