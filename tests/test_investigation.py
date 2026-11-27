
import pandas as pd

from modules.investigation import investigate_discrepancies
from modules.reconciliation import reconcile_reports


# ==========================================
# 1. RELATÓRIO COMERCIAL
# ==========================================

commercial_data = {
    "transaction_id": [101, 102, 103, 104, 104, 105, 106],
    "amount": [
        50000,
        40000,
        35000,
        18500,
        2000,
        2500,
        2000
    ],
    "status": [
        "Pago",
        "Pago",
        "Pago",
        "Pago",
        "Pago",
        "Cancelado",
        "Estornado"
    ]
}

commercial = pd.DataFrame(commercial_data)


# ==========================================
# 2. RELATÓRIO FINANCEIRO
# ==========================================

financial_data = {
    "transaction_id": [101, 102, 103, 104],
    "amount": [50000, 40000, 35000, 18500],
    "status": ["Pago", "Pago", "Pago", "Pago"]
}

financial = pd.DataFrame(financial_data)


# ==========================================
# 3. EXECUTANDO A CONCILIAÇÃO
# ==========================================

reconciliation = reconcile_reports(
    commercial,
    financial
)


# ==========================================
# 4. EXECUTANDO A INVESTIGAÇÃO
# ==========================================

findings = investigate_discrepancies(
    commercial,
    financial
)


# ==========================================
# 5. EXIBINDO RESULTADOS
# ==========================================

print("=" * 55)
print("INVESTRA AI - INVESTIGAÇÃO FINANCEIRA")
print("=" * 55)

print(f"Total comercial: R$ {reconciliation['commercial_total']:,.2f}")
print(f"Total financeiro: R$ {reconciliation['financial_total']:,.2f}")
print(f"Divergência: R$ {reconciliation['difference']:,.2f}")

print("\nOCORRÊNCIAS IDENTIFICADAS")

for finding in findings:
    print(f"\nTipo: {finding['type']}")
    print(f"Transação: {finding['transaction_id']}")
    print(f"Valor: R$ {finding['amount']:,.2f}")
    print(f"Descrição: {finding['description']}")
    print(f"Evidência: {finding['evidence']}")


# ==========================================
# 6. VALIDANDO AS TRÊS OCORRÊNCIAS
# ==========================================

types_found = [finding["type"] for finding in findings]

investigated_total = sum(
    finding["amount"] for finding in findings
)

print("\n" + "=" * 55)
print("VALIDAÇÃO FINAL")
print("=" * 55)

print("Duplicidade identificada:", "duplicate" in types_found)
print("Cancelamento identificado:", "canceled" in types_found)
print("Estorno identificado:", "refunded" in types_found)

print(
    "Soma das ocorrências:",
    investigated_total == 6500.00
)

print(
    "Diferença conciliada com as ocorrências:",
    investigated_total == reconciliation["difference"]
)

print("\n" + "=" * 55)
print("TESTE FINALIZADO")
print("=" * 55)

