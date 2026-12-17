from fastapi import FastAPI

# Passando o número 1 e 2 no corpo da requisição
from pydantic import BaseModel

app = FastAPI()

class Numeros(BaseModel):
    numero1: int
    numero2: int

@app.get("/teste")
def hello_world():
    return {"mensagem": "Hello World"}

# soma formato 1
#http://localhost:8000/soma/3/4
@app.get(path="/soma/{num1}/{num2}")
def soma(num1: int, num2: int):
    total = num1 + num2
    return {"resultado": total}

# soma formato 2
# Passando o número 1 e 2 no corpo da requisição
#http://localhost:8000/soma_formato2?numero1=2&numero2=5'
@app.post("/soma_formato2")  # aqui está a diferença, o método é POST e não GET
def soma_formato2(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}

# soma formato 3
@app.post("/soma_formato3")
def soma_formato3(numeros: Numeros):
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}