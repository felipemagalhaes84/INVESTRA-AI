
import pandas as pd

from modules.data_cleaning import clean_report


# ==========================================
# 1. CRIANDO DADOS COM INCONSISTÊNCIAS
# ==========================================

dados = {
    "Transaction ID": [101, 102, 103],
    " Description ": [
        " Venda de Produtos ",
        "Prestação   de serviços",
        " Venda de equipamentos"
    ],
    "Amount": [
        "R$ 2.500,00",
        "R$ 3.500,00",
        "R$ 4.000,00"
    ],
    "Status": [
        " Pago ",
        "Pago",
        " Pendente "
    ]
}

df_original = pd.DataFrame(dados)


# ==========================================
# 2. EXECUTANDO A LIMPEZA
# ==========================================

df_cleaned = clean_report(df_original)


# ==========================================
# 3. EXIBINDO RESULTADOS
# ==========================================

print("=" * 50)
print("DADOS ORIGINAIS")
print("=" * 50)

print(df_original)

print("\n" + "=" * 50)
print("DADOS APÓS A LIMPEZA")
print("=" * 50)

print(df_cleaned)


# ==========================================
# 4. VALIDANDO RESULTADOS
# ==========================================

print("\n" + "=" * 50)
print("VALIDAÇÃO")
print("=" * 50)

print(
    "Colunas padronizadas:",
    "transaction_id" in df_cleaned.columns
    and "description" in df_cleaned.columns
    and "amount" in df_cleaned.columns
    and "status" in df_cleaned.columns
)

print(
    "Valores monetários convertidos:",
    df_cleaned["amount"].tolist() == [2500.0, 3500.0, 4000.0]
)

print(
    "Espaços removidos:",
    df_cleaned["status"].tolist() == ["Pago", "Pago", "Pendente"]
)

print(
    "Dados originais preservados:",
    "Transaction ID" in df_original.columns
)
