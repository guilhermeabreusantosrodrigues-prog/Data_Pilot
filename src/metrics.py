import pandas as pd
from pathlib import Path


# Localização do arquivo tratado
BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_FILE = BASE_DIR / "data" / "sales_clean.csv"


# 1. Carregar os dados tratados
def carregar_dados():

    if not CLEAN_FILE.exists():
        raise FileNotFoundError(
            "Arquivo sales_clean.csv não encontrado. "
            "Execute primeiro data_processing.py."
        )

    df = pd.read_csv(
        CLEAN_FILE,
        sep=";",
        decimal=","
    )

    df["status"] = (
        df["status"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    df["receita"] = pd.to_numeric(
        df["receita"],
        errors="coerce"
    ).fillna(0)

    df["data"] = pd.to_datetime(
        df["data"],
        errors="coerce"
    )

    return df


# 2. Filtrar por categoria
def filtrar_categoria(df, categoria=None):

    if categoria is None or categoria.lower() == "todas":
        return df.copy()

    return df[
        df["categoria"].str.strip().str.lower()
        == categoria.strip().lower()
    ].copy()


# 3. Selecionar somente pedidos concluídos
def pedidos_concluidos(df, categoria=None):

    dados = filtrar_categoria(df, categoria)

    return dados[
        dados["status"] == "CONCLUIDO"
    ]


# 4. Calcular receita total
def calcular_receita(df, categoria=None):

    pedidos = pedidos_concluidos(df, categoria)

    return round(pedidos["receita"].sum(), 2)


# 5. Contar pedidos concluídos
def contar_pedidos(df, categoria=None):

    pedidos = pedidos_concluidos(df, categoria)

    return pedidos["pedido_id"].nunique()


# 6. Calcular ticket médio
def calcular_ticket_medio(df, categoria=None):

    pedidos = contar_pedidos(df, categoria)

    if pedidos == 0:
        return 0.0

    receita = calcular_receita(df, categoria)

    return round(receita / pedidos, 2)


# 7. Contar clientes únicos
def contar_clientes_unicos(df, categoria=None):

    pedidos = pedidos_concluidos(df, categoria)

    return pedidos["cliente_id"].nunique()


# 8. Calcular taxa de cancelamento
def calcular_taxa_cancelamento(df, categoria=None):

    dados = filtrar_categoria(df, categoria)

    total = dados["pedido_id"].nunique()

    if total == 0:
        return 0.0

    cancelados = dados[
        dados["status"] == "CANCELADO"
    ]["pedido_id"].nunique()

    return round((cancelados / total) * 100, 2)


# 9. Testar as métricas
if __name__ == "__main__":

    df = carregar_dados()

    print("\n========== DATA PILOT ==========")

    print(f"Receita total: R$ {calcular_receita(df):,.2f}")

    print(f"Pedidos concluídos: {contar_pedidos(df)}")

    print(f"Ticket médio: R$ {calcular_ticket_medio(df):,.2f}")

    print(f"Clientes únicos: {contar_clientes_unicos(df)}")

    print(
        f"Taxa de cancelamento: "
        f"{calcular_taxa_cancelamento(df)}%"
    )

    print("================================")