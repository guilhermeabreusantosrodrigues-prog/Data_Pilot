import pandas as pd
from pathlib import Path


# Localização dos arquivos
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
RAW_FILE = DATA_DIR / "sales.csv"
CLEAN_FILE = DATA_DIR / "sales_clean.csv"


def process_data():

    # 1. Verificar se o arquivo original existe
    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {RAW_FILE}"
        )

    # 2. Ler o CSV original
    df = pd.read_csv(
        RAW_FILE,
        sep=",",
        skipinitialspace=True
    )

    # 3. Padronizar os nomes das colunas
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
    )

    # 4. Remover espaços desnecessários dos textos
    text_columns = [
        "pedido_id",
        "produto",
        "categoria",
        "cliente_id",
        "cidade",
        "canal",
        "status"
    ]

    for column in text_columns:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
        )

    # 5. Padronizar os status
    df["status"] = df["status"].str.upper()

    # 6. Converter datas
    df["data"] = pd.to_datetime(
        df["data"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    # 7. Converter valores numéricos
    df["quantidade"] = pd.to_numeric(
        df["quantidade"],
        errors="coerce"
    )

    df["preco_unitario"] = pd.to_numeric(
        df["preco_unitario"],
        errors="coerce"
    )

    # 8. Remover pedidos duplicados
    duplicados = df.duplicated(
        subset=["pedido_id"]
    ).sum()

    df = df.drop_duplicates(
        subset=["pedido_id"],
        keep="first"
    )

    # 9. Calcular a receita apenas dos pedidos concluídos
    df["receita"] = (
        df["quantidade"] * df["preco_unitario"]
    ).where(
        df["status"] == "CONCLUIDO",
        0
    ).fillna(0).round(2)

    # 10. Salvar a base tratada
    df.to_csv(
        CLEAN_FILE,
        sep=";",
        decimal=",",
        index=False,
        date_format="%Y-%m-%d"
    )

    # 11. Ler novamente no formato padronizado
    df = pd.read_csv(
        CLEAN_FILE,
        sep=";",
        decimal=","
    )

    df["data"] = pd.to_datetime(
        df["data"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    # 12. Exibir relatório do processamento
    print("\n===== DATA PILOT | TRATAMENTO DE DADOS =====")

    print(f"Total de registros: {len(df)}")

    print(
        "Pedidos concluídos:",
        (df["status"] == "CONCLUIDO").sum()
    )

    print(
        "Pedidos cancelados:",
        (df["status"] == "CANCELADO").sum()
    )

    print(
        "Datas inválidas:",
        df["data"].isna().sum()
    )

    print("Duplicados removidos:", duplicados)

    print(f"\nArquivo salvo em: {CLEAN_FILE}")

    print("\nTratamento concluído com sucesso!")


if __name__ == "__main__":
    process_data()