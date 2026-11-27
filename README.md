# Sistema de Monitoramento de Pacientes

## Objetivo

O projeto consiste em uma API REST que simula um sistema de monitoramento de pacientes por meio de sensores de temperatura corporal, saturação de oxigênio e frequência cardíaca.

O objetivo é analisar a latência das requisições e o comportamento da comunicação diante de atrasos e indisponibilidade do servidor.

## Tecnologias utilizadas

- Python
- FastAPI
- Uvicorn
- Requests

## Arquivos do projeto

- main.py: implementação da API REST.
- medir_latencia.py: experimento de latência com 100 requisições.
- teste_timeout.py: simulação de atrasos e diferentes limites de espera.
- teste_indisponibilidade.py: teste de disponibilidade do servidor.
- requirements.txt: dependências do projeto.

## Instalação

Criar o ambiente virtual:

    python -m venv .venv

Ativar o ambiente virtual no Git Bash (Windows):

    source .venv/Scripts/activate

Instalar as dependências:

    pip install -r requirements.txt

## Execução

Iniciar o servidor:

    python -m uvicorn main:app --port 8000

Em outro terminal, com o ambiente virtual ativado, executar os testes:

    python medir_latencia.py
    python teste_timeout.py
    python teste_indisponibilidade.py

Para simular a indisponibilidade, desligar o servidor com Ctrl+C e executar novamente o teste de indisponibilidade.

## Resultados

- 100 requisições bem-sucedidas no experimento de latência.
- Nenhum erro durante o experimento em condições normais.
- Latência média de 9,03 ms utilizando o endereço 127.0.0.1.
- Ocorrência de timeout com limites de 0,5 e 1 segundo.
- Sucesso com timeout de 3 segundos.
- Falha de conexão com o servidor desligado.
