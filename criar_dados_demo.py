
from pathlib import Path

import pandas as pd


# Pasta onde os arquivos de demonstração serão salvos
PASTA_SAIDA = Path("data/input")
PASTA_SAIDA.mkdir(parents=True, exist_ok=True)


# RELATÓRIO COMERCIAL
dados_comerciais = {
    "transaction_id": [101, 102, 103, 104, 104, 105, 106],
    "description": [
        "Venda de equipamento",
        "Venda de software",
        "Contrato de serviço",
        "Venda de licença",
        "Lançamento adicional da transação 104",
        "Pedido cancelado",
        "Pedido estornado",
    ],
    "amount": [
        50000,
        40000,
        35000,
        18500,
        2000,
        2500,
        2000,
    ],
    "status": [
        "Pago",
        "Pago",
        "Pago",
        "Pago",
        "Pago",
        "Cancelado",
        "Estornado",
    ],
}


# RELATÓRIO FINANCEIRO
dados_financeiros = {
    "transaction_id": [101, 102, 103, 104],
    "description": [
        "Venda de equipamento",
        "Venda de software",
        "Contrato de serviço",
        "Venda de licença",
    ],
    "amount": [
        50000,
        40000,
        35000,
        18500,
    ],
    "status": [
        "Pago",
        "Pago",
        "Pago",
        "Pago",
    ],
}


# Criar DataFrames
relatorio_comercial = pd.DataFrame(dados_comerciais)
relatorio_financeiro = pd.DataFrame(dados_financeiros)


# Salvar arquivos CSV
arquivo_comercial = PASTA_SAIDA / "relatorio_comercial_demo.csv"
arquivo_financeiro = PASTA_SAIDA / "relatorio_financeiro_demo.csv"

relatorio_comercial.to_csv(
    arquivo_comercial,
    index=False,
    encoding="utf-8-sig"
)

relatorio_financeiro.to_csv(
    arquivo_financeiro,
    index=False,
    encoding="utf-8-sig"
)


# Exibir confirmação
print("=" * 55)
print("INVESTRA AI - ARQUIVOS DE DEMONSTRAÇÃO")
print("=" * 55)

print(f"\nRelatório comercial: R$ {relatorio_comercial['amount'].sum():,.2f}")
print(f"Relatório financeiro: R$ {relatorio_financeiro['amount'].sum():,.2f}")

diferenca = (
    relatorio_comercial["amount"].sum()
    - relatorio_financeiro["amount"].sum()
)

print(f"Divergência: R$ {diferenca:,.2f}")

print("\nArquivos criados:")
print(arquivo_comercial.resolve())
print(arquivo_financeiro.resolve())

print("\nArquivos prontos para utilização!")
