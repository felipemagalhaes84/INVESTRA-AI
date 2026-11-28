
import pandas as pd


# =====================================================
# VALIDAÇÃO DOS RELATÓRIOS
# =====================================================

def validate_report(
    report: pd.DataFrame,
    report_name: str
) -> None:
    """
    Verifica se o relatório possui as colunas
    obrigatórias para a investigação.
    """

    required_columns = [
        "transaction_id",
        "amount",
        "status"
    ]

    for column in required_columns:

        if column not in report.columns:

            raise ValueError(
                f"Coluna obrigatória ausente no "
                f"relatório {report_name}: {column}"
            )


# =====================================================
# INVESTIGAÇÃO INDIVIDUAL DOS RELATÓRIOS
# =====================================================

def investigate_report(
    report: pd.DataFrame,
    report_name: str
) -> list:
    """
    Investiga possíveis inconsistências em um relatório.

    Identifica:
    - Registros duplicados.
    - Transações canceladas.
    - Transações estornadas.

    Cada ocorrência possui um identificador do registro
    para permitir a prevenção da dupla contagem.
    """

    findings = []

    # Cria uma cópia com posições de linha únicas
    report = report.reset_index(drop=True).copy()

    # -------------------------------------------------
    # 1. IDENTIFICAR REGISTROS DUPLICADOS
    # -------------------------------------------------

    duplicated = report[
        report.duplicated(
            subset=["transaction_id"],
            keep="first"
        )
    ]

    for row_index, row in duplicated.iterrows():

        findings.append({
            "type": "duplicate",
            "source": report_name,
            "record_id": f"{report_name}:{row_index}",
            "transaction_id": row["transaction_id"],
            "amount": float(row["amount"]),
            "description": (
                f"Registro duplicado no relatório "
                f"{report_name}."
            ),
            "evidence": (
                f"A transação {row['transaction_id']} "
                f"aparece mais de uma vez no relatório "
                f"{report_name}."
            )
        })

    # -------------------------------------------------
    # 2. IDENTIFICAR CANCELAMENTOS E ESTORNOS
    # -------------------------------------------------

    for row_index, row in report.iterrows():

        status = str(
            row["status"]
        ).strip().lower()

        amount = float(row["amount"])

        record_id = f"{report_name}:{row_index}"

        # Evita sinalizar registros sem valor financeiro
        if amount == 0:
            continue

        # ---------------------------------------------
        # TRANSAÇÕES CANCELADAS
        # ---------------------------------------------

        if status in [
            "cancelado",
            "cancelada",
            "canceled",
            "cancelled"
        ]:

            findings.append({
                "type": "canceled",
                "source": report_name,
                "record_id": record_id,
                "transaction_id": row["transaction_id"],
                "amount": amount,
                "description": (
                    f"Transação cancelada com valor "
                    f"associado no relatório {report_name}."
                ),
                "evidence": (
                    f"A transação {row['transaction_id']} "
                    f"está marcada como cancelada e possui "
                    f"valor diferente de zero no relatório "
                    f"{report_name}."
                )
            })

        # ---------------------------------------------
        # TRANSAÇÕES ESTORNADAS
        # ---------------------------------------------

        elif status in [
            "estornado",
            "estornada",
            "refunded",
            "reembolsado",
            "reembolsada"
        ]:

            findings.append({
                "type": "refunded",
                "source": report_name,
                "record_id": record_id,
                "transaction_id": row["transaction_id"],
                "amount": amount,
                "description": (
                    f"Transação estornada com valor "
                    f"associado no relatório {report_name}."
                ),
                "evidence": (
                    f"A transação {row['transaction_id']} "
                    f"está marcada como estornada e possui "
                    f"valor diferente de zero no relatório "
                    f"{report_name}."
                )
            })

    return findings


# =====================================================
# CONSOLIDAÇÃO FINANCEIRA DAS OCORRÊNCIAS
# =====================================================

def summarize_findings(findings: list) -> dict:
    """
    Consolida as ocorrências identificadas sem contabilizar
    mais de uma vez o valor de um mesmo registro.

    Preserva todas as evidências da investigação.
    """

    unique_records = {}

    for finding in findings:

        record_id = finding["record_id"]

        if record_id not in unique_records:

            unique_records[record_id] = {
                "source": finding["source"],
                "amount": float(finding["amount"])
            }

    # Soma os valores absolutos dos registros sinalizados
    commercial_amount = sum(
        abs(record["amount"])
        for record in unique_records.values()
        if record["source"] == "comercial"
    )

    financial_amount = sum(
        abs(record["amount"])
        for record in unique_records.values()
        if record["source"] == "financeiro"
    )

    total_amount = commercial_amount + financial_amount

    return {
        "total_findings": len(findings),
        "unique_records": len(unique_records),
        "overlapping_findings": (
            len(findings) - len(unique_records)
        ),
        "commercial_amount": round(commercial_amount, 2),
        "financial_amount": round(financial_amount, 2),
        "total_amount": round(total_amount, 2)
    }


# =====================================================
# MOTOR PRINCIPAL DE INVESTIGAÇÃO
# =====================================================

def investigate_discrepancies(
    commercial: pd.DataFrame,
    financial: pd.DataFrame
) -> list:
    """
    Realiza a investigação bilateral dos relatórios
    comercial e financeiro.

    Etapas:
    1. Validação da estrutura dos relatórios.
    2. Investigação do relatório comercial.
    3. Investigação do relatório financeiro.
    4. Consolidação das ocorrências identificadas.

    As ocorrências representam evidências que
    necessitam de validação humana.
    """

    validate_report(
        commercial,
        "comercial"
    )

    validate_report(
        financial,
        "financeiro"
    )

    commercial_findings = investigate_report(
        commercial,
        "comercial"
    )

    financial_findings = investigate_report(
        financial,
        "financeiro"
    )

    findings = (
        commercial_findings
        + financial_findings
    )

    return findings
