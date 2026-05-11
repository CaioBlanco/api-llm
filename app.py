"""
app.py
------
Ponto de entrada da API. Define as rotas e inicia o servidor Flask.

Uso:
    python app.py

Endpoints:
    POST /perguntar  → envia uma pergunta e recebe a resposta do Claude
    GET  /saude      → verifica se a API está funcionando
"""

from flask import Flask
from routes.perguntas import perguntas_bp
from config import Config

# Inicializa o app Flask
app = Flask(__name__)
app.config.from_object(Config)

# Registra o blueprint de perguntas
app.register_blueprint(perguntas_bp)


@app.route("/saude", methods=["GET"])
def saude():
    """Rota simples para verificar se a API está no ar."""
    return {"status": "ok", "mensagem": "API funcionando!"}, 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
