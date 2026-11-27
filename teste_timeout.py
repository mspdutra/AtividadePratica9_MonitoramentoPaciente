import requests
import time

url = "http://127.0.0.1:8000/dispositivos/lento"

for timeout in [0.5, 1, 3]:
    print(f"\nTeste com timeout de {timeout} segundos")
    inicio = time.perf_counter()

    try:
        resposta = requests.get(url, timeout=timeout)
        resposta.raise_for_status()
        print("Resultado: Sucesso")

    except requests.exceptions.Timeout:
        print("Resultado: Falha por timeout")

    except requests.RequestException as erro:
        print("Resultado:", erro)

    duracao = time.perf_counter() - inicio
    print(f"Duração: {duracao:.2f} segundos")
