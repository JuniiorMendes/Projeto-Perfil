from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from . import models, schemas, database, utils

app = FastAPI(
    title="Criação de Perfis Aleatórios",
    description="API para gerar e consultar perfis aleatórios.",
    version="1.0.0"
)

# Cria o banco de dados
models.Base.metadata.create_all(bind=database.engine)

# Dependência para obter uma sessão do banco
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/perfil", response_model=schemas.PerfilOut)
def criar_perfil(db: Session = Depends(get_db)):
    novo_perfil = models.Perfil(
        nome=utils.gerar_nome(),
        cpf=utils.gerar_cpf(),
        endereco=utils.gerar_endereco(),
        imagem=utils.gerar_imagem()
    )
    db.add(novo_perfil)
    db.commit()
    db.refresh(novo_perfil)
    return novo_perfil

@app.get("/perfil/{perfil_id}", response_model=schemas.PerfilOut)
def buscar_perfil(perfil_id: int, db: Session = Depends(get_db)):
    perfil = db.query(models.Perfil).filter(models.Perfil.id == perfil_id).first()
    if not perfil:
        raise HTTPException(status_code=404, detail="Perfil não encontrado")
    return perfil

# Rota para listar todos os perfis
@app.get("/perfis", response_model=list[schemas.PerfilOut])
def listar_perfis(db: Session = Depends(get_db)):
    perfis = db.query(models.Perfil).all()
    return perfis

# Rota para deletar todos os perfis
@app.delete("/perfis", status_code=status.HTTP_204_NO_CONTENT)
def deletar_todos_perfis(db: Session = Depends(get_db)):
    db.query(models.Perfil).delete()
    db.commit()
    return  # Retorna 204 No Content

@app.get("/")
def root():
    return {"mensagem": "API de perfis funcionando!"}
