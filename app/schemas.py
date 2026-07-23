from pydantic import BaseModel


class ChamadoBase(BaseModel):
    titulo: str
    descricao: str
    prioridade: str


class ChamadoCreate(ChamadoBase):
    pass


class ChamadoResponse(ChamadoBase):
    id: int
    status: str

    class Config:
        from_attributes = True