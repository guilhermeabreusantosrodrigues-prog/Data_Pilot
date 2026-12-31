
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, AuthenticationError, RateLimitError


# Localizar e carregar o arquivo .env
BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


# Recuperar as configurações
API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")


# Verificar configurações
if not API_KEY or API_KEY == "SUA_NOVA_CHAVE":
    raise ValueError(
        "Chave API não encontrada. Confira seu arquivo .env."
    )

# Proteção: este teste só permite o roteador gratuito.
if MODEL != "openrouter/free":
    raise ValueError(
        "Modelo diferente do roteador gratuito. "
        "Altere OPENROUTER_MODEL no arquivo .env."
    )


# Criar cliente OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY,
    default_headers={
        "X-Title": "Data Pilot"
    }
)


# Fazer uma solicitação de teste
print("\nConectando ao OpenRouter...")

try:

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "Você é um assistente objetivo."
            },
            {
                "role": "user",
                "content": "Responda em português: a conexão está funcionando? Responda em uma frase."
            }
        ],
        max_tokens=100
    )

    resposta = response.choices[0].message.content

    print("\nConexão realizada com sucesso!")
    print("\nResposta da IA:")
    print(resposta)

    print("\nModelo utilizado:")
    print(response.model)

except AuthenticationError:
    print("\nERRO: chave API inválida ou revogada.")

except RateLimitError:
    print("\nERRO: limite de solicitações atingido.")

except Exception as erro:
    print("\nNão foi possível completar a solicitação.")
    print(f"Detalhes: {erro}")
