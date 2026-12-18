from fastapi import FastAPI, status, HTTPException, Header, Depends

# Passando o número 1 e 2 no corpo da requisição
from pydantic import BaseModel


def common_api_token(api_token: str):
    if api_token != API_TOKEN:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,   detail="Token inválido")
    return {"api_token": api_token}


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
dependencies=[Depends(common_api_token)]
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
@app.post("/v2/soma_formato2", tags=["Operações matemáticas"], # aqui está a diferença, o método é POST e não GET
status_code=status.HTTP_200_OK)
#dependencies=[Depends(common_api_token)])  
def soma_formato2(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}

API_TOKEN = '123'

# soma formato 3
@app.post("/v3/soma", response_model=Resultado, 
tags=["Operações matemáticas"], 
status_code=status.HTTP_200_OK) 
# dependencies=[Depends(common_api_token)])
# def soma_formato3(numeros: Numeros):
#    total = numeros.numero1 + numeros.numero2
#    return {"resultado": total}
def soma_formato3(numeros: Numeros): 
# api_token: str = Header()):
    #if api_token != API_TOKEN:
    #    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Token inválido")
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}


@app.post("/divisao", tags=["Operações matemáticas"], 
status_code=status.HTTP_200_OK, 
response_model=Resultado)
# dependencies=[Depends(common_api_token)])
def divisao(numeros: Numeros):
    if numeros.numero2 == 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Não é permitida a divisão por zero")
    return {"resultado": numeros.numero1 / numeros.numero2}

