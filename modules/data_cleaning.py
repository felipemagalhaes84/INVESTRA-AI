
import re
import pandas as pd


def clean_report(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpa e padroniza um relatório financeiro.

    - Preserva o DataFrame original.
    - Padroniza nomes das colunas.
    - Remove espaços desnecessários.
    - Padroniza valores monetários.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("O arquivo precisa ser um DataFrame.")

    if df.empty:
        raise ValueError("O relatório está vazio.")

    cleaned = df.copy()

    # 1. Padronizar nomes das colunas
    cleaned.columns = [
        re.sub(
            r"_+",
            "_",
            re.sub(r"\s+", "_", str(column).strip().lower())
        ).strip("_")
        for column in cleaned.columns
    ]

    # 2. Limpar espaços dos campos de texto
    for column in cleaned.select_dtypes(include=["object", "string"]).columns:
        cleaned[column] = cleaned[column].apply(
            lambda value: (
                re.sub(r"\s+", " ", value).strip()
                if isinstance(value, str)
                else value
            )
        )

    # 3. Padronizar valores monetários
    if "amount" in cleaned.columns:

        def convert_amount(value):
            if pd.isna(value):
                return value

            if isinstance(value, (int, float)):
                return float(value)

            value = str(value).strip()
            value = value.replace("R$", "").replace(" ", "")

            if "," in value and "." in value:
                if value.rfind(",") > value.rfind("."):
                    value = value.replace(".", "").replace(",", ".")
                else:
                    value = value.replace(",", "")

            elif "," in value:
                value = value.replace(",", ".")

            return pd.to_numeric(value, errors="coerce")

        cleaned["amount"] = cleaned["amount"].apply(convert_amount)

    return cleaned
