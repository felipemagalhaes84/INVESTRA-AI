
import pandas as pd


def investigate_discrepancies(
    commercial: pd.DataFrame,
    financial: pd.DataFrame
) -> list:
    """
    Investiga divergências entre relatórios comerciais
    e financeiros.

    Identifica:
    - Transações canceladas ainda contabilizadas.
    - Transações estornadas ainda contabilizadas.
    - Registros duplicados no relatório comercial.

    Retorna uma lista de ocorrências identificadas.
    """

    required_columns = ["transaction_id", "amount", "status"]

    for column in required_columns:
        if column not in commercial.columns:
            raise ValueError(
                f"Coluna obrigatória ausente no comercial: {column}"
            )

        if column not in financial.columns:
            raise ValueError(
                f"Coluna obrigatória ausente no financeiro: {column}"
            )

    findings = []

    # 1. Identificar registros duplicados no comercial
    duplicated = commercial[
        commercial.duplicated(
            subset=["transaction_id"],
            keep="first"
        )
    ]

    for _, row in duplicated.iterrows():
        findings.append({
            "type": "duplicate",
            "transaction_id": row["transaction_id"],
            "amount": float(row["amount"]),
            "description": "Registro duplicado no relatório comercial.",
            "evidence": (
                f"A transação {row['transaction_id']} "
                "aparece mais de uma vez no relatório comercial."
            )
        })

    # 2. Identificar cancelamentos e estornos
    for _, row in commercial.iterrows():

        status = str(row["status"]).strip().lower()

        if status in ["cancelado", "cancelada", "canceled"]:
            findings.append({
                "type": "canceled",
                "transaction_id": row["transaction_id"],
                "amount": float(row["amount"]),
                "description": "Transação cancelada ainda contabilizada.",
                "evidence": (
                    f"A transação {row['transaction_id']} "
                    "está marcada como cancelada no relatório comercial."
                )
            })

        elif status in [
            "estornado",
            "estornada",
            "refunded",
            "reembolsado"
        ]:
            findings.append({
                "type": "refunded",
                "transaction_id": row["transaction_id"],
                "amount": float(row["amount"]),
                "description": "Transação estornada ainda contabilizada.",
                "evidence": (
                    f"A transação {row['transaction_id']} "
                    "está marcada como estornada no relatório comercial."
                )
            })

    return findings
