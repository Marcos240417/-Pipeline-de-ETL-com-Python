import json
import os
import openai

# Configura a chave da API via variável de ambiente
openai.api_key = os.getenv("OPENAI_API_KEY")

# Lista de usuários em memória
users = [
    {"id": 1, "name": "Ana"},
    {"id": 2, "name": "Carlos"},
    {"id": 3, "name": "Marcos"},
    {"id": 4, "name": "Juliana"}
]

# Função para gerar mensagem personalizada
def generate_ai_news(user):
    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",  # ✅ alterado para modelo disponível
            messages=[
                {"role": "system", "content": "Você é um especialista em marketing bancário."},
                {
                    "role": "user",
                    "content": f"Crie uma mensagem para {user['name']} sobre a importância dos investimentos (máx. 100 caracteres)"
                }
            ]
        )
        content = response.choices[0].message.content
        return content.strip() if content else ""
    except Exception as e:
        return f"Erro ao gerar mensagem: {str(e)}"

# Gera mensagens para cada usuário
for user in users:
    news = generate_ai_news(user)
    user["news"] = [{
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": news
    }]

# Salva em JSON
with open("users_news.json", "w", encoding="utf-8") as f:
    json.dump(users, f, indent=2, ensure_ascii=False)

# Exibe no console
print(json.dumps(users, indent=2, ensure_ascii=False))
