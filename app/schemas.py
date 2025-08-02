from pydantic import BaseModel

class PerfilCreate(BaseModel):
    nome: str
    cpf: str
    endereco: str
    imagem: str

class PerfilOut(PerfilCreate):
    id: int

    model_config = {
        "from_attributes": True
    }
