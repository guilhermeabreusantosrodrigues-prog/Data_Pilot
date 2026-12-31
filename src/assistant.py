
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from src.metrics import (
    carregar_dados,
    calcular_receita,
    contar_pedidos,
    calcular_ticket_medio,
    contar_clientes_unicos,
    calcular_taxa_cancelamento
)


# =====================================================
# 1. CONFIGURAÇÃO
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("OPENROUTER_API_KEY")

MODEL = os.getenv(
    "OPENROUTER_MODEL",
    "nvidia/nemotron-3-ultra-550b-a55b:free"
)

if not API_KEY:
    raise ValueError(
        "Chave API não encontrada no arquivo .env"
    )

# Impede o uso acidental de um modelo pago.
if not MODEL.endswith(":free"):
    raise ValueError(
        "Este projeto aceita somente modelos com sufixo :free."
    )


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY,
    default_headers={
        "X-Title": "Data Pilot"
    }
)


# =====================================================
# 2. PARÂMETROS DAS FERRAMENTAS
# =====================================================

PARAMETROS_CATEGORIA = {
    "type": "object",
    "properties": {
        "categoria": {
            "type": "string",
            "description": (
                "Categoria dos produtos. "
                "Use o nome exato da categoria. "
                "Utilize 'Todas' para considerar todas."
            )
        }
    },
    "additionalProperties": False
}


# =====================================================
# 3. DEFINIÇÃO DAS FERRAMENTAS
# =====================================================

TOOLS = [

    {
        "type": "function",
        "function": {
            "name": "get_revenue",
            "description": (
                "Calcula a receita total em reais dos pedidos "
                "concluídos. Utilize quando perguntarem sobre "
                "faturamento, receita ou vendas em dinheiro."
            ),
            "parameters": PARAMETROS_CATEGORIA
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_completed_orders",
            "description": (
                "Conta a quantidade de pedidos concluídos. "
                "Utilize quando perguntarem quantos pedidos "
                "foram realizados ou concluídos."
            ),
            "parameters": PARAMETROS_CATEGORIA
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_average_ticket",
            "description": (
                "Calcula o ticket médio, dividindo a receita "
                "dos pedidos concluídos pela quantidade "
                "de pedidos concluídos."
            ),
            "parameters": PARAMETROS_CATEGORIA
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_unique_customers",
            "description": (
                "Conta quantos clientes diferentes realizaram "
                "pedidos concluídos. Não conta clientes repetidos."
            ),
            "parameters": PARAMETROS_CATEGORIA
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_cancellation_rate",
            "description": (
                "Calcula a porcentagem de pedidos cancelados "
                "em relação ao total de pedidos."
            ),
            "parameters": PARAMETROS_CATEGORIA
        }
    }

]


# =====================================================
# 4. VALIDAR CATEGORIA
# =====================================================

def validar_categoria(df, categoria):

    if categoria is None:
        return None

    if not isinstance(categoria, str):
        raise ValueError("A categoria precisa ser um texto.")

    categoria = categoria.strip()

    if categoria.lower() in [
        "",
        "todas",
        "todos",
        "geral"
    ]:
        return None

    categorias = {
        str(item).strip().casefold(): str(item).strip()
        for item in df["categoria"].dropna().unique()
    }

    categoria_encontrada = categorias.get(
        categoria.casefold()
    )

    if categoria_encontrada is None:

        disponiveis = ", ".join(categorias.values())

        raise ValueError(
            f"Categoria '{categoria}' não encontrada. "
            f"Categorias disponíveis: {disponiveis}"
        )

    return categoria_encontrada


# =====================================================
# 5. EXECUTAR FERRAMENTA ESCOLHIDA PELA IA
# =====================================================

def executar_ferramenta(nome, argumentos, df):

    if nome not in [
        "get_revenue",
        "get_completed_orders",
        "get_average_ticket",
        "get_unique_customers",
        "get_cancellation_rate"
    ]:
        raise ValueError(
            f"Ferramenta não permitida: {nome}"
        )

    categoria = validar_categoria(
        df,
        argumentos.get("categoria")
    )

    nome_categoria = categoria or "Todas"

    # Dicionário de funções permitidas.
    funcoes = {

        "get_revenue": lambda: {
            "indicador": "Receita total",
            "categoria": nome_categoria,
            "valor": calcular_receita(df, categoria),
            "unidade": "BRL"
        },

        "get_completed_orders": lambda: {
            "indicador": "Pedidos concluídos",
            "categoria": nome_categoria,
            "valor": contar_pedidos(df, categoria),
            "unidade": "pedidos"
        },

        "get_average_ticket": lambda: {
            "indicador": "Ticket médio",
            "categoria": nome_categoria,
            "valor": calcular_ticket_medio(df, categoria),
            "unidade": "BRL"
        },

        "get_unique_customers": lambda: {
            "indicador": "Clientes únicos",
            "categoria": nome_categoria,
            "valor": contar_clientes_unicos(df, categoria),
            "unidade": "clientes"
        },

        "get_cancellation_rate": lambda: {
            "indicador": "Taxa de cancelamento",
            "categoria": nome_categoria,
            "valor": calcular_taxa_cancelamento(df, categoria),
            "unidade": "percentual"
        }

    }

    return funcoes[nome]()


# =====================================================
# 6. INSTRUÇÕES DO AGENTE
# =====================================================

SYSTEM_PROMPT = """
Você é o Data Pilot, um assistente especializado
em análise de dados comerciais e vendas.

Sua função é responder perguntas sobre a base de vendas
utilizando exclusivamente as ferramentas Python disponíveis.

REGRAS OBRIGATÓRIAS:

1. Sempre utilize uma ferramenta quando a pergunta envolver
   métricas ou números de vendas.

2. Nunca invente números.

3. Nunca estime receitas, pedidos, clientes ou percentuais.

4. Não calcule métricas mentalmente.
   O Python deve realizar todos os cálculos.

5. Utilize somente os resultados retornados pelas ferramentas.

6. Quando o usuário mencionar uma categoria,
   envie essa categoria como parâmetro da ferramenta.

7. Se o usuário não mencionar categoria,
   consulte todas as categorias.

8. Explique os resultados em português claro,
   com respostas objetivas e profissionais.

9. Se a pergunta não puder ser respondida pelas ferramentas,
   explique essa limitação sem inventar informações.

Você é um assistente analítico.
O Python calcula. Você interpreta e explica.
"""


# =====================================================
# 7. CONVERSAR COM A IA
# =====================================================

def responder_pergunta(pergunta, historico=None):

    if not isinstance(pergunta, str) or not pergunta.strip():
        raise ValueError("Digite uma pergunta.")

    # Carregar os dados utilizados nas ferramentas.
    df = carregar_dados()

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    # Recuperar as últimas mensagens da conversa.
    for item in (historico or [])[-8:]:

        role = item.get("role")
        content = item.get("content")

        if role in ["user", "assistant"] and isinstance(content, str):
            messages.append({
                "role": role,
                "content": content
            })

    messages.append({
        "role": "user",
        "content": pergunta
    })

    # Loop de execução das ferramentas.
    # Limite evita chamadas infinitas.
    for tentativa in range(5):

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
            max_tokens=800
        )

        mensagem = response.choices[0].message

        # Se não houver ferramentas pendentes,
        # retornar a resposta final da IA.
        if not mensagem.tool_calls:

            return mensagem.content or (
                "Não consegui formular uma resposta. "
                "Tente novamente."
            )

        # Guardar a solicitação de ferramenta da IA.
        chamadas = []

        for chamada in mensagem.tool_calls:

            chamadas.append({
                "id": chamada.id,
                "type": "function",
                "function": {
                    "name": chamada.function.name,
                    "arguments": chamada.function.arguments
                }
            })

        messages.append({
            "role": "assistant",
            "content": mensagem.content,
            "tool_calls": chamadas
        })

        # Executar cada ferramenta solicitada.
        for chamada in mensagem.tool_calls:

            nome = chamada.function.name

            try:

                argumentos = json.loads(
                    chamada.function.arguments or "{}"
                )

                resultado = executar_ferramenta(
                    nome,
                    argumentos,
                    df
                )

            except (ValueError, json.JSONDecodeError) as erro:

                resultado = {
                    "erro": str(erro)
                }

            # Entregar o resultado do Python à IA.
            messages.append({
                "role": "tool",
                "tool_call_id": chamada.id,
                "content": json.dumps(
                    resultado,
                    ensure_ascii=False
                )
            })

    raise RuntimeError(
        "O agente atingiu o limite de chamadas de ferramentas."
    )


# =====================================================
# 8. TESTE PELO TERMINAL
# =====================================================

if __name__ == "__main__":

    print("\n========== DATA PILOT AI ==========")

    print(f"Modelo: {MODEL}")

    pergunta = input(
        "\nFaça uma pergunta sobre as vendas: "
    )

    try:

        resposta = responder_pergunta(pergunta)

        print("\nResposta do Data Pilot:")
        print(resposta)

    except Exception as erro:

        print("\nErro ao executar o agente:")
        print(erro)

    print("\n===================================")
