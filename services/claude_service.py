"""
services/gemini_service.py
--------------------------
Responsável por toda a comunicação com a API do Google Gemini.
Isolar isso num serviço separado facilita testes e manutenção.
"""

import google.generativeai as genai
from config import Config


def obter_resposta(pergunta: str) -> dict:
    """
    Envia uma pergunta para o Gemini e retorna a resposta formatada.

    Args:
        pergunta: Texto da pergunta enviada pelo usuário.

    Returns:
        Dict com a pergunta, resposta e modelo usado.
        Em caso de erro, retorna dict com chave "erro".
    """
    try:
        # Configura a chave de API
        genai.configure(api_key=Config.GEMINI_API_KEY)

        # Inicializa o modelo
        modelo = genai.GenerativeModel(Config.GEMINI_MODEL)

        # Envia a pergunta e obtém a resposta
        resultado = modelo.generate_content(pergunta)

        return {
            "pergunta": pergunta,
            "resposta": resultado.text,
            "modelo": Config.GEMINI_MODEL
        }

    except Exception as e:
        mensagem = str(e)

        if "API_KEY" in mensagem or "invalid" in mensagem.lower():
            return {"erro": "Chave de API inválida. Verifique o arquivo .env"}

        if "quota" in mensagem.lower():
            return {"erro": "Limite gratuito atingido. Tente novamente amanhã."}

        return {"erro": f"Erro inesperado: {mensagem}"}
