
import pandas as pd


def reconcile_reports(
    commercial: pd.DataFrame,
    financial: pd.DataFrame
) -> dict:
    """
    Compara os totais de dois relatórios financeiros.

    Retorna os totais, a diferença e o resultado
    da conciliação.
    """

    if "amount" not in commercial.columns:
        raise ValueError(
            "O relatório comercial não possui a coluna amount."
        )

    if "amount" not in financial.columns:
        raise ValueError(
            "O relatório financeiro não possui a coluna amount."
        )

    commercial_total = commercial["amount"].sum()
    financial_total = financial["amount"].sum()

    difference = commercial_total - financial_total

    return {
        "commercial_total": round(float(commercial_total), 2),
        "financial_total": round(float(financial_total), 2),
        "difference": round(float(difference), 2),
        "status": (
            "reconciled"
            if difference == 0
            else "divergence_detected"
        )
    }
