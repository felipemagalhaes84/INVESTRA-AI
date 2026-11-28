
import pandas as pd

from modules.investigation import (
    investigate_discrepancies,
    summarize_findings
)


# =====================================================
# FUNÇÃO AUXILIAR DE TESTE
# =====================================================

def show_result(test_name, approved):

    print("-" * 55)
    print(test_name)
    print("-" * 55)

    print(
        f"Resultado: "
        f"{'APROVADO' if approved else 'REPROVADO'}"
    )

    print()

    return approved


# =====================================================
# EXECUÇÃO DOS TESTES
# =====================================================

def run_tests():

    results = []

    print("=" * 55)
    print("INVESTRA AI - CONSOLIDAÇÃO DAS OCORRÊNCIAS")
    print("=" * 55)

    # -------------------------------------------------
    # TESTE 1 - OCORRÊNCIAS SOBREPOSTAS
    # -------------------------------------------------

    commercial = pd.DataFrame({
        "transaction_id": [104, 104],
        "amount": [2000, 2000],
        "status": ["Pago", "Cancelado"]
    })

    financial = pd.DataFrame({
        "transaction_id": [104],
        "amount": [2000],
        "status": ["Pago"]
    })

    findings = investigate_discrepancies(
        commercial,
        financial
    )

    summary = summarize_findings(findings)

    print("Ocorrências:", summary["total_findings"])
    print("Registros únicos:", summary["unique_records"])
    print("Sobreposições:", summary["overlapping_findings"])
    print("Montante associado:", summary["total_amount"])

    results.append(
        show_result(
            "TESTE 1 - Prevenção da dupla contagem",
            summary["total_findings"] == 2
            and summary["unique_records"] == 1
            and summary["overlapping_findings"] == 1
            and summary["total_amount"] == 2000
        )
    )

    # -------------------------------------------------
    # TESTE 2 - OCORRÊNCIAS EM REGISTROS DIFERENTES
    # -------------------------------------------------

    commercial = pd.DataFrame({
        "transaction_id": [101, 102],
        "amount": [2000, 2500],
        "status": ["Cancelado", "Estornado"]
    })

    financial = pd.DataFrame({
        "transaction_id": [103],
        "amount": [5000],
        "status": ["Pago"]
    })

    findings = investigate_discrepancies(
        commercial,
        financial
    )

    summary = summarize_findings(findings)

    results.append(
        show_result(
            "TESTE 2 - Registros distintos",
            summary["total_findings"] == 2
            and summary["unique_records"] == 2
            and summary["overlapping_findings"] == 0
            and summary["total_amount"] == 4500
        )
    )

    # -------------------------------------------------
    # TESTE 3 - OCORRÊNCIAS NOS DOIS RELATÓRIOS
    # -------------------------------------------------

    commercial = pd.DataFrame({
        "transaction_id": [101],
        "amount": [2000],
        "status": ["Cancelado"]
    })

    financial = pd.DataFrame({
        "transaction_id": [102],
        "amount": [3000],
        "status": ["Estornado"]
    })

    findings = investigate_discrepancies(
        commercial,
        financial
    )

    summary = summarize_findings(findings)

    results.append(
        show_result(
            "TESTE 3 - Consolidação bilateral",
            summary["total_findings"] == 2
            and summary["unique_records"] == 2
            and summary["commercial_amount"] == 2000
            and summary["financial_amount"] == 3000
            and summary["total_amount"] == 5000
        )
    )

    # -------------------------------------------------
    # TESTE 4 - VALORES POSITIVOS E NEGATIVOS
    # -------------------------------------------------

    commercial = pd.DataFrame({
        "transaction_id": [101, 102],
        "amount": [2000, -2000],
        "status": ["Cancelado", "Estornado"]
    })

    financial = pd.DataFrame({
        "transaction_id": [103],
        "amount": [5000],
        "status": ["Pago"]
    })

    findings = investigate_discrepancies(
        commercial,
        financial
    )

    summary = summarize_findings(findings)

    results.append(
        show_result(
            "TESTE 4 - Consolidação de valores absolutos",
            summary["unique_records"] == 2
            and summary["total_amount"] == 4000
        )
    )

    # -------------------------------------------------
    # TESTE 5 - AUSÊNCIA DE OCORRÊNCIAS
    # -------------------------------------------------

    summary = summarize_findings([])

    results.append(
        show_result(
            "TESTE 5 - Nenhuma ocorrência identificada",
            summary["total_findings"] == 0
            and summary["unique_records"] == 0
            and summary["overlapping_findings"] == 0
            and summary["commercial_amount"] == 0
            and summary["financial_amount"] == 0
            and summary["total_amount"] == 0
        )
    )

    # -------------------------------------------------
    # RESULTADO FINAL
    # -------------------------------------------------

    approved = sum(results)
    total = len(results)

    print("=" * 55)
    print("RESULTADO FINAL")
    print("=" * 55)

    print(f"Testes executados: {total}")
    print(f"Testes aprovados: {approved}")
    print(f"Testes reprovados: {total - approved}")
    print(f"Taxa de aprovação: {approved / total:.0%}")

    print("=" * 55)

    assert all(results), "Existem testes reprovados."

    print("TODOS OS TESTES FORAM APROVADOS!")
    print("=" * 55)


# =====================================================
# INICIALIZAÇÃO
# =====================================================

if __name__ == "__main__":
    run_tests()
