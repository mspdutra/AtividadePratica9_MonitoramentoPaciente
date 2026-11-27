from fastapi import FastAPI
import time

app = FastAPI(title="Sistema de Monitoramento de Pacientes")

dispositivos = [
    {
        "id": 1,
        "nome": "Sensor de temperatura corporal",
        "valor": 36.5,
        "unidade": "°C"
    },
    {
        "id": 2,
        "nome": "Sensor de saturação de oxigênio",
        "valor": 98,
        "unidade": "%"
    },
    {
        "id": 3,
        "nome": "Sensor de frequência cardíaca",
        "valor": 75,
        "unidade": "bpm"
    }
]

@app.get("/dispositivos")
def listar_dispositivos():
    return dispositivos

@app.get("/dispositivos/lento")
def listar_dispositivos_lento():
    time.sleep(2)
    return dispositivos
