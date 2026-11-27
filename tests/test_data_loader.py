
import pandas as pd

from pandas.testing import assert_frame_equal
from modules.data_loader import load_report


# ==========================================
# 1. CRIANDO DADOS FICTÍCIOS
# ==========================================

dados = {
    "transaction_id": [101, 102, 103],
    "description": [
        "Venda de produtos",
        "Prestação de serviços",
        "Venda de equipamentos"
    ],
    "amount": [2500.00, 3500.00, 4000.00],
    "status": ["Pago", "Pago", "Pendente"]
}

df_original = pd.DataFrame(dados)


# ==========================================
# 2. CRIANDO ARQUIVOS DE TESTE
# ==========================================

df_original.to_csv(
    "data/input/relatorio_teste.csv",
    index=False
)

df_original.to_excel(
    "data/input/relatorio_teste.xlsx",
    index=False
)


# ==========================================
# 3. TESTANDO LEITURA DE CSV
# ==========================================

print("=" * 50)
print("TESTANDO LEITURA DE CSV")
print("=" * 50)

df_csv = load_report("data/input/relatorio_teste.csv")
print(df_csv)


# ==========================================
# 4. TESTANDO LEITURA DE EXCEL
# ==========================================

print("\n" + "=" * 50)
print("TESTANDO LEITURA DE EXCEL")
print("=" * 50)

df_excel = load_report("data/input/relatorio_teste.xlsx")
print(df_excel)


# ==========================================
# 5. VALIDANDO RESULTADOS
# ==========================================

print("\n" + "=" * 50)
print("RESULTADO DOS TESTES")
print("=" * 50)

try:
    assert_frame_equal(
        df_csv,
        df_original,
        check_dtype=False
    )
    print("CSV: APROVADO")

except AssertionError as erro:
    print("CSV: FALHOU")
    print(erro)


try:
    assert_frame_equal(
        df_excel,
        df_original,
        check_dtype=False
    )
    print("Excel: APROVADO")

except AssertionError as erro:
    print("Excel: FALHOU")
    print(erro)


print("\n" + "=" * 50)
print("TESTES FINALIZADOS")
print("=" * 50)
