"""
utils/validador.py
------------------
Funções utilitárias para validar os dados recebidos nas requisições.
Manter validações separadas deixa as rotas mais limpas e legíveis.
"""


def validar_pergunta(dados: dict) -> str | None:
    """
    Valida se o body da requisição contém uma pergunta válida.

    Args:
        dados: Dicionário com os dados recebidos no body da requisição.

    Returns:
        Mensagem de erro (str) se inválido, ou None se válido.
    """
    # Verifica se o body foi enviado
    if not dados:
        return "Body da requisição não encontrado. Envie JSON com a chave 'pergunta'."

    # Verifica se a chave 'pergunta' existe
    if "pergunta" not in dados:
        return "Campo 'pergunta' é obrigatório."

    pergunta = dados["pergunta"]

    # Verifica se é uma string
    if not isinstance(pergunta, str):
        return "O campo 'pergunta' deve ser um texto."

    # Verifica se não está vazia
    if not pergunta.strip():
        return "O campo 'pergunta' não pode estar vazio."

    # Limite de caracteres para evitar abusos
    if len(pergunta) > 2000:
        return "A pergunta não pode ter mais de 2000 caracteres."

    return None
