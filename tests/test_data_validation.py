
import pandas as pd

from modules.data_validation import validate_input_reports


# =====================================================
# DADOS SINTÉTICOS PARA OS TESTES
# =====================================================

commercial = pd.DataFrame({
    "transaction_id": [101, 102, 103],
    "amount": [5000, 3000, 2000],
    "status": ["Pago", "Pago", "Cancelado"]
})

financial = pd.DataFrame({
    "transaction_id": [101, 102],
    "amount": [5000, 3000],
    "status": ["Pago", "Pago"]
})


# =====================================================
# FUNÇÃO AUXILIAR DE TESTE
# =====================================================

def show_result(test_name, result, expected):

    print("-" * 55)
    print(test_name)
    print("-" * 55)

    print(f"Relatórios válidos: {result['valid']}")

    print("Erros:")

    for error in result["errors"]:
        print(f"  - {error}")

    print("Alertas:")

    for warning in result["warnings"]:
        print(f"  - {warning}")

    print(
        f"Resultado: "
        f"{'APROVADO' if expected else 'REPROVADO'}"
    )

    print()

    return expected


# =====================================================
# EXECUÇÃO DOS TESTES
# =====================================================

def run_tests():

    results = []

    print("=" * 55)
    print("INVESTRA AI - VALIDAÇÃO DOS RELATÓRIOS")
    print("=" * 55)

    # -------------------------------------------------
    # TESTE 1 - RELATÓRIOS CORRETOS
    # -------------------------------------------------

    result = validate_input_reports(
        commercial,
        financial,
        "relatorio_comercial_demo.csv",
        "relatorio_financeiro_demo.csv"
    )

    results.append(
        show_result(
            "TESTE 1 - Relatórios corretos",
            result,
            result["valid"]
            and not result["errors"]
            and not result["warnings"]
        )
    )

    # -------------------------------------------------
    # TESTE 2 - RELATÓRIOS INVERTIDOS
    # -------------------------------------------------

    result = validate_input_reports(
        financial,
        commercial,
        "relatorio_financeiro_demo.csv",
        "relatorio_comercial_demo.csv"
    )

    results.append(
        show_result(
            "TESTE 2 - Relatórios invertidos",
            result,
            result["valid"]
            and any(
                "inversão" in warning.lower()
                for warning in result["warnings"]
            )
        )
    )

    # -------------------------------------------------
    # TESTE 3 - RELATÓRIOS IDÊNTICOS
    # -------------------------------------------------

    result = validate_input_reports(
        commercial,
        commercial.copy(),
        "relatorio_comercial.csv",
        "relatorio_financeiro.csv"
    )

    results.append(
        show_result(
            "TESTE 3 - Relatórios idênticos",
            result,
            result["valid"]
            and any(
                "idêntico" in warning.lower()
                for warning in result["warnings"]
            )
        )
    )

    # -------------------------------------------------
    # TESTE 4 - COLUNA OBRIGATÓRIA AUSENTE
    # -------------------------------------------------

    invalid_report = commercial.drop(
        columns=["amount"]
    )

    result = validate_input_reports(
        invalid_report,
        financial,
        "relatorio_comercial.csv",
        "relatorio_financeiro.csv"
    )

    results.append(
        show_result(
            "TESTE 4 - Coluna obrigatória ausente",
            result,
            not result["valid"]
            and any(
                "amount" in error
                for error in result["errors"]
            )
        )
    )

    # -------------------------------------------------
    # TESTE 5 - RELATÓRIO VAZIO
    # -------------------------------------------------

    empty_report = commercial.iloc[0:0].copy()

    result = validate_input_reports(
        empty_report,
        financial,
        "relatorio_comercial.csv",
        "relatorio_financeiro.csv"
    )

    results.append(
        show_result(
            "TESTE 5 - Relatório vazio",
            result,
            not result["valid"]
            and any(
                "vazio" in error.lower()
                for error in result["errors"]
            )
        )
    )

    # -------------------------------------------------
    # TESTE 6 - NOMES DE ARQUIVOS DESCONHECIDOS
    # -------------------------------------------------

    result = validate_input_reports(
        commercial,
        financial,
        "dados_01.csv",
        "dados_02.csv"
    )

    results.append(
        show_result(
            "TESTE 6 - Nomes de arquivos desconhecidos",
            result,
            result["valid"]
            and not result["warnings"]
        )
    )

    # -------------------------------------------------
    # TESTE 7 - CONTEÚDO IDÊNTICO EM ORDEM DIFERENTE
    # -------------------------------------------------

    reordered_report = (
        commercial.iloc[::-1]
        .reset_index(drop=True)
    )

    reordered_report = reordered_report[
        ["status", "amount", "transaction_id"]
    ]

    result = validate_input_reports(
        commercial,
        reordered_report,
        "relatorio_comercial.csv",
        "relatorio_financeiro.csv"
    )

    results.append(
        show_result(
            "TESTE 7 - Dados idênticos em ordem diferente",
            result,
            result["valid"]
            and any(
                "idêntico" in warning.lower()
                for warning in result["warnings"]
            )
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
