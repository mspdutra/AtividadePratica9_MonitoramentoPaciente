import requests

url = "http://127.0.0.1:8000/dispositivos"

try:
    resposta = requests.get(url, timeout=3)
    resposta.raise_for_status()
    print("Servidor disponível")
    print("Status HTTP:", resposta.status_code)

except requests.exceptions.ConnectionError:
    print("Falha de conexão: servidor indisponível")

except requests.exceptions.Timeout:
    print("Falha por timeout")

except requests.RequestException as erro:
    print("Erro:", erro)
