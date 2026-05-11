"""
routes/perguntas.py
-------------------
Define as rotas relacionadas a perguntas e respostas.
Usa Blueprint para manter o código modular e organizado.
"""

from flask import Blueprint, request, jsonify
from services.claude_service import obter_resposta
from utils.validador import validar_pergunta

# Blueprint agrupa rotas relacionadas — facilita organização do projeto
perguntas_bp = Blueprint("perguntas", __name__)


@perguntas_bp.route("/perguntar", methods=["POST"])
def perguntar():
    """
    Recebe uma pergunta em JSON e retorna a resposta do Claude.

    Body esperado:
        {
            "pergunta": "Qual é a capital do Brasil?"
        }

    Retorno:
        {
            "pergunta": "Qual é a capital do Brasil?",
            "resposta": "A capital do Brasil é Brasília.",
            "modelo": "claude-sonnet-4-20250514"
        }
    """
    # Pega o JSON enviado na requisição
    dados = request.get_json()

    # Valida se a pergunta foi enviada corretamente
    erro = validar_pergunta(dados)
    if erro:
        return jsonify({"erro": erro}), 400

    pergunta = dados["pergunta"].strip()

    # Chama o serviço que se comunica com a API do Claude
    resultado = obter_resposta(pergunta)

    # Se houve erro na chamada à API, retorna erro 500
    if "erro" in resultado:
        return jsonify(resultado), 500

    return jsonify(resultado), 200
