# Gerador de Perfis - Microserviço com FastAPI

Este projeto é um microserviço desenvolvido com **Python** e **FastAPI** que gera perfis aleatórios contendo:

- Nome completo
- CPF válido
- Endereço completo
- Link para imagem de rosto gerada artificialmente

Além de gerar os perfis, a API permite a **consulta de perfis existentes** salvos em um banco de dados SQLite.

---

## 🚀 Tecnologias utilizadas

- Python 3.11+
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Faker (geração de dados fictícios)
- HTTPX (requisições HTTP)

---

## ⚙️ Como executar o projeto localmente

1. **Clone o repositório**:

   ```bash
   git clone https://github.com/seu-usuario/nome-do-repo.git
   cd nome-do-repo
   ```

2. **Crie e ative um ambiente virtual** (recomendado):

   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   .\venv\Scripts\activate    # Windows
   ```

3. **Instale as dependências**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Execute o servidor**:

   ```bash
   uvicorn app.main:app --reload

   ```

5. Acesse a documentação interativa:

   - 📚 Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🥪 Como utilizar a API

### 🔹 Gerar um perfil (POST)

```
POST /perfil
```

- Não precisa enviar dados no corpo da requisição.
- Retorna um JSON com nome, CPF, endereço, imagem e ID.

### 🔹 Buscar um perfil pelo ID (GET)

```
GET /perfil/{id}
```

- Substitua `{id}` pelo ID retornado no POST.
- Exemplo: `GET /perfil/1`


### 🔹 Deletar todos os perfil
DELETE /perfis

Deletar todos os perfis (DELETE)

- Remove todos os perfis do banco de dados.

- Retorna uma mensagem confirmando a exclusão.

---

## 💾 Banco de dados

O microserviço utiliza **SQLite** e cria automaticamente um arquivo `perfis.db` ao rodar pela primeira vez. Ele armazena todos os perfis gerados.

---

## 📄 Licença

Este projeto é apenas para fins de estudo e demonstração em entrevistas. Nenhum dado pessoal real é utilizado.

---

## ✍️ Autor

Desenvolvido por **Juniior Mendes**.

