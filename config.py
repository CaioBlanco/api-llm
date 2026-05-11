"""
config.py
---------
Configurações gerais da aplicação.
As variáveis sensíveis (como a chave de API) são lidas do arquivo .env.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # Chave da API do Google Gemini — lida do .env
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

    # Modelo gratuito e muito capaz
    GEMINI_MODEL = "gemini-2.0-flash"

    DEBUG = os.getenv("DEBUG", "true").lower() == "true"
