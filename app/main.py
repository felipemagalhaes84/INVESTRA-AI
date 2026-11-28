
import sys
from pathlib import Path

import streamlit as st
import pandas as pd

# =====================================================
# CONFIGURAÇÃO DO CAMINHO DOS MÓDULOS
# =====================================================

ROOT_DIR = Path(__file__).resolve().parents[1]

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from modules.data_loader import load_report
from modules.data_cleaning import clean_report
from modules.reconciliation import reconcile_reports
from modules.investigation import investigate_discrepancies


# =====================================================
# CONFIGURAÇÕES DA APLICAÇÃO
# =====================================================

st.set_page_config(
    page_title="INVESTRA AI",
    page_icon="🔎",
    layout="wide"
)


# =====================================================
# FUNÇÕES AUXILIARES
# =====================================================

def format_brl(value):
    """Formata valores no padrão monetário brasileiro."""

    return (
        f"R$ {value:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


# =====================================================
# IDENTIDADE VISUAL
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #101D32;
    color: #FFFFFF;
}

h1, h2, h3 {
    color: #61D8D0;
}

div[data-testid="stMetric"] {
    background-color: #193B58;
    padding: 18px;
    border-radius: 10px;
}

div[data-testid="stMetricLabel"] {
    color: #FFFFFF;
}

div[data-testid="stMetricValue"] {
    color: #61D8D0;
}

.stButton > button {
    background-color: #61D8D0;
    color: #101D32;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    padding: 10px 24px;
}

.stButton > button:hover {
    background-color: #FFFFFF;
    color: #101D32;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# CABEÇALHO
# =====================================================

st.title("🔎 INVESTRA AI")

st.caption(
    "Investigue os dados. Revele as causas. "
    "Decida com confiança."
)

st.markdown("""
Uma plataforma de investigação financeira que identifica
divergências, relaciona registros e apresenta evidências
para apoiar decisões mais seguras.
""")

st.divider()


# =====================================================
# UPLOAD DOS RELATÓRIOS
# =====================================================

st.subheader("📂 Entrada de dados")

col1, col2 = st.columns(2)

with col1:
    commercial_file = st.file_uploader(
        "Relatório Comercial",
        type=["csv", "xlsx"],
        key="commercial"
    )

with col2:
    financial_file = st.file_uploader(
        "Relatório Financeiro",
        type=["csv", "xlsx"],
        key="financial"
    )


# =====================================================
# PROCESSAMENTO DOS ARQUIVOS
# =====================================================

if commercial_file and financial_file:

    try:

        commercial_raw = load_report(commercial_file)
        financial_raw = load_report(financial_file)

        commercial = clean_report(commercial_raw)
        financial = clean_report(financial_raw)

        st.success("Os dois relatórios foram carregados com sucesso!")

        # -------------------------------------------------
        # PRÉ-VISUALIZAÇÃO
        # -------------------------------------------------

        st.subheader("📊 Pré-visualização dos dados")

        preview1, preview2 = st.columns(2)

        with preview1:
            st.markdown("**Relatório Comercial**")
            st.dataframe(
                commercial,
                use_container_width=True
            )

        with preview2:
            st.markdown("**Relatório Financeiro**")
            st.dataframe(
                financial,
                use_container_width=True
            )

        st.divider()

        # -------------------------------------------------
        # INVESTIGAÇÃO
        # -------------------------------------------------

        if st.button(
            "🔎 INVESTIGAR DIVERGÊNCIAS",
            type="primary",
            use_container_width=True
        ):

            with st.spinner(
                "Analisando registros e investigando divergências..."
            ):

                result = reconcile_reports(
                    commercial,
                    financial
                )

                findings = investigate_discrepancies(
                    commercial,
                    financial
                )

            st.subheader("📈 Resultado da investigação")

            metric1, metric2, metric3 = st.columns(3)

            with metric1:
                st.metric(
                    "Total Comercial",
                    format_brl(result["commercial_total"])
                )

            with metric2:
                st.metric(
                    "Total Financeiro",
                    format_brl(result["financial_total"])
                )

            with metric3:
                st.metric(
                    "Divergência identificada",
                    format_brl(result["difference"])
                )

            if result["status"] == "reconciled":
                st.success(
                    "Nenhuma divergência entre os totais foi identificada."
                )

            else:
                st.warning(
                    "Divergência identificada. "
                    "Iniciando apresentação das evidências."
                )

            # -------------------------------------------------
            # OCORRÊNCIAS IDENTIFICADAS
            # -------------------------------------------------

            st.subheader("🧠 Evidências encontradas")

            if findings:

                for index, finding in enumerate(findings, start=1):

                    with st.expander(
                        f"Ocorrência {index}: {finding['description']}"
                    ):

                        st.write(
                            f"**Transação:** "
                            f"{finding['transaction_id']}"
                        )

                        st.write(
                            f"**Valor associado:** "
                            f"{format_brl(finding['amount'])}"
                        )

                        st.write(
                            f"**Evidência:** "
                            f"{finding['evidence']}"
                        )

                        st.caption(
                            "Ocorrência identificada por regra automatizada. "
                            "A confirmação depende de validação humana."
                        )

                total_findings = sum(
                    finding["amount"]
                    for finding in findings
                )

                st.divider()

                st.metric(
                    "Total associado às ocorrências identificadas",
                    format_brl(total_findings)
                )

            else:

                st.info(
                    "Nenhuma ocorrência foi identificada pelas regras atuais."
                )

            # -------------------------------------------------
            # AVISO DE RESPONSABILIDADE
            # -------------------------------------------------

            st.divider()

            st.caption(
                "INVESTRA AI — Prova de conceito. "
                "Os resultados dependem da qualidade dos dados "
                "e das regras de investigação configuradas. "
                "Toda ocorrência deve ser validada por um analista "
                "antes de qualquer correção financeira."
            )

    except Exception as error:

        st.error(
            f"Não foi possível processar os relatórios: {error}"
        )

else:

    st.info(
        "Envie os relatórios Comercial e Financeiro "
        "para iniciar uma investigação."
    )

    st.markdown("""
    **Formatos aceitos:** CSV e Excel (.xlsx)

    **Próximo passo:** carregue os dois arquivos para
    visualizar os dados e executar a investigação.
    """)
