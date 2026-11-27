import statistics
import time
import requests

amostras = []
erros = 0

for _ in range(100):
    inicio = time.perf_counter()

    try:
        r = requests.get(
            #"http://127.0.0.1:8000/dispositivos",
            "http://127.0.0.1:8000/dispositivos",
            timeout=1
        )
        r.raise_for_status()
        amostras.append((time.perf_counter() - inicio) * 1000)

    except requests.RequestException:
        erros += 1

amostras.sort()

def perc(p):
    if not amostras:
        return None

    idx = min(len(amostras) - 1, int((p / 100) * len(amostras)))
    return amostras[idx]

print("RESULTADOS DO EXPERIMENTO")
print("Requisições bem-sucedidas:", len(amostras))
print("Erros:", erros)

if amostras:
    print(f"Média: {statistics.mean(amostras):.2f} ms")
    print(f"p50: {perc(50):.2f} ms")
    print(f"p95: {perc(95):.2f} ms")
    print(f"p99: {perc(99):.2f} ms")
else:
    print("Nenhuma requisição bem-sucedida.")
