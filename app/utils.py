from faker import Faker
from validate_docbr import CPF
import httpx

fake = Faker("pt_BR")
cpf_generator = CPF()

def gerar_nome():
    return fake.name()

def gerar_cpf():
    return cpf_generator.generate()

def gerar_endereco():
    return fake.address().replace("\n", ", ")

import httpx

def gerar_imagem():
    try:
        response = httpx.get("https://randomuser.me/api/")
        response.raise_for_status()
        data = response.json()
        return data["results"][0]["picture"]["large"]
    except Exception as e:
        print("Erro ao gerar imagem:", e)
        return "https://via.placeholder.com/150"



