from fastapi import FastAPI, status

# Passando o número 1 e 2 no corpo da requisição
from pydantic import BaseModel

# app = FastAPI()
app = FastAPI(
title="API da aula",
summary="API desenvolvida na disciplina de Construção de APIs para IA",
version="0.1",
contact={
"name": "Rogério Rodrigues Carvalho",
"url": "https://github.com/rogerior/",
"email": "rogerior@ufg.br",
},
license_info={
"name": "Apache 2.0",
"url": "https://www.apache.org/licenses/LICENSE-2.0.html",
},
)


class Numeros(BaseModel):
    numero1: int
    numero2: int

class Resultado(BaseModel):
    resultado: int

@app.get("/teste")
def hello_world():
    return {"mensagem": "Hello World"}

# soma formato 1
#http://localhost:8000/soma/3/4
@app.get(path="/v1/soma/{num1}/{num2}",
    response_model=Resultado,
    summary="soma de dois números",
    description="Recebe dois números inteiros e retorna a soma",
    tags=["Operações matemáticas"],
    status_code=status.HTTP_200_OK,
    deprecated=True)
def soma(num1: int, num2: int):
    total = num1 + num2
    return {"resultado": total}

# soma formato 2
# Passando o número 1 e 2 no corpo da requisição
#http://localhost:8000/soma_formato2?numero1=2&numero2=5'
@app.post("/v2/soma_formato2", tags=["Operações matemáticas"], status_code=status.HTTP_200_OK)  # aqui está a diferença, o método é POST e não GET
def soma_formato2(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}

# soma formato 3
@app.post("/v3/soma", response_model=Resultado, tags=["Operações matemáticas"], status_code=status.HTTP_200_OK)
def soma_formato3(numeros: Numeros):
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}