# 🤖 API de Perguntas com Gemini (Google AI)

API REST construída com **Flask** que recebe perguntas e retorna respostas geradas pelo modelo **Gemini** do Google — totalmente gratuito!

## 📁 Estrutura do Projeto

```
api-llm/
│
├── app.py                  # Ponto de entrada — inicia o servidor
├── config.py               # Configurações e variáveis de ambiente
│
├── routes/
│   └── perguntas.py        # Rotas da API (endpoints)
│
├── services/
│   └── claude_service.py   # Comunicação com a API do Gemini
│
├── utils/
│   └── validador.py        # Validação dos dados recebidos
│
├── .env.example            # Exemplo de variáveis de ambiente
├── requirements.txt
└── README.md
```

## 🛠️ Tecnologias

| Biblioteca             | Uso                              |
|------------------------|----------------------------------|
| `flask`                | Framework web para a API         |
| `google-generativeai`  | SDK oficial do Google Gemini     |
| `python-dotenv`        | Leitura de variáveis de ambiente |

## 🚀 Como Executar

### 1. Clone o repositório
```bash
git clone https://github.com/CaioBlanco/api-llm.git
cd api-llm
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Obtenha sua chave gratuita do Gemini
1. Acesse **aistudio.google.com/app/apikey**
2. Clique em **"Create API Key"**
3. Copie a chave gerada

### 4. Configure o .env
```bash
cp .env.example .env
# Abra o .env e cole sua chave:
# GEMINI_API_KEY=sua-chave-aqui
```

### 5. Inicie o servidor
```bash
python app.py
```

O servidor estará rodando em `http://localhost:5000`

## 📡 Endpoints

### `GET /saude`
Verifica se a API está funcionando.

**Resposta:**
```json
{
  "status": "ok",
  "mensagem": "API funcionando!"
}
```

### `POST /perguntar`
Envia uma pergunta e recebe a resposta do Gemini.

**Body:**
```json
{
  "pergunta": "O que é machine learning?"
}
```

**Resposta:**
```json
{
  "pergunta": "O que é machine learning?",
  "resposta": "Machine learning é uma área da inteligência artificial...",
  "modelo": "gemini-1.5-flash"
}
```

## 🧪 Testando

```bash
curl -X POST http://localhost:5000/perguntar \
  -H "Content-Type: application/json" \
  -d "{\"pergunta\": \"O que é machine learning?\"}"
```

## 👤 Autor

Feito por **Caio Blanco Schaidhauer** — [LinkedIn](https://www.linkedin.com/in/caio-blanco-501267253/) · [GitHub](https://github.com/CaioBlanco)
