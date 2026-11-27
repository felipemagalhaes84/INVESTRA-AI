
import pandas as pd

from modules.reconciliation import reconcile_reports


# ==========================================
# 1. CRIANDO RELATÓRIO COMERCIAL
# ==========================================

commercial_data = {
    "transaction_id": [101, 102, 103, 104],
    "description": [
        "Venda de produtos",
        "Prestação de serviços",
        "Venda de equipamentos",
        "Pedido adicional"
    ],
    "amount": [50000.00, 40000.00, 35000.00, 25000.00]
}

commercial = pd.DataFrame(commercial_data)


# ==========================================
# 2. CRIANDO RELATÓRIO FINANCEIRO
# ==========================================

financial_data = {
    "transaction_id": [101, 102, 103, 104],
    "description": [
        "Venda de produtos",
        "Prestação de serviços",
        "Venda de equipamentos",
        "Pedido adicional"
    ],
    "amount": [50000.00, 40000.00, 35000.00, 18500.00]
}

financial = pd.DataFrame(financial_data)


# ==========================================
# 3. EXECUTANDO A CONCILIAÇÃO
# ==========================================

result = reconcile_reports(commercial, financial)


# ==========================================
# 4. EXIBINDO RESULTADOS
# ==========================================

print("=" * 50)
print("INVESTRA AI - CONCILIAÇÃO FINANCEIRA")
print("=" * 50)

print(f"Total comercial: R$ {result['commercial_total']:,.2f}")
print(f"Total financeiro: R$ {result['financial_total']:,.2f}")
print(f"Divergência: R$ {result['difference']:,.2f}")

print(f"Status: {result['status']}")


# ==========================================
# 5. VALIDANDO RESULTADOS
# ==========================================

print("\n" + "=" * 50)
print("VALIDAÇÃO DOS RESULTADOS")
print("=" * 50)

print(
    "Total comercial correto:",
    result["commercial_total"] == 150000.00
)

print(
    "Total financeiro correto:",
    result["financial_total"] == 143500.00
)

print(
    "Diferença correta:",
    result["difference"] == 6500.00
)

print(
    "Divergência identificada:",
    result["status"] == "divergence_detected"
)
