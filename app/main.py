
import sys
import hashlib
from pathlib import Path

import streamlit as st
import pandas as pd


# =====================================================
# CONFIGURAÇÃO DOS CAMINHOS
# =====================================================

ROOT_DIR = Path(__file__).resolve().parents[1]

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


# =====================================================
# IMPORTAÇÃO DOS MÓDULOS
# =====================================================

from modules.data_loader import load_report
from modules.data_cleaning import clean_report
from modules.data_validation import validate_input_reports
from modules.reconciliation import reconcile_reports

from modules.investigation import (
    investigate_discrepancies,
    summarize_findings
)


# =====================================================
# CAMINHOS DOS ARQUIVOS
# =====================================================

LOGO_PATH = ROOT_DIR / "assets" / "logo.jpeg"

COMMERCIAL_DEMO_PATH = (
    ROOT_DIR
    / "data"
    / "input"
    / "relatorio_comercial_demo.csv"
)

FINANCIAL_DEMO_PATH = (
    ROOT_DIR
    / "data"
    / "input"
    / "relatorio_financeiro_demo.csv"
)


# =====================================================
# CONFIGURAÇÃO DA PÁGINA
# =====================================================

st.set_page_config(
    page_title="INVESTRA AI",
    page_icon=(
        str(LOGO_PATH)
        if LOGO_PATH.is_file()
        else "🔎"
    ),
    layout="wide"
)


# =====================================================
# FUNÇÕES AUXILIARES
# =====================================================

def format_brl(value):

    return (
        f"R$ {value:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


def get_file_signature(file):

    if isinstance(file, Path):
        content = file.read_bytes()
    else:
        content = file.getvalue()

    return hashlib.sha256(content).hexdigest()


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

.stDownloadButton > button {
    background-color: #193B58;
    color: #61D8D0;
    border: 1px solid #61D8D0;
    border-radius: 8px;
    font-weight: bold;
}

.stDownloadButton > button:hover {
    background-color: #61D8D0;
    color: #101D32;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# CONTROLE DO MODO DEMONSTRAÇÃO
# =====================================================

if "demo_mode" not in st.session_state:
    st.session_state.demo_mode = False


# =====================================================
# CABEÇALHO
# =====================================================

logo_col, title_col = st.columns(
    [1, 7],
    vertical_alignment="center"
)

with logo_col:

    if LOGO_PATH.is_file():

        st.image(
            str(LOGO_PATH),
            width=100
        )

    else:

        st.markdown("## 🔎")


with title_col:

    st.title("INVESTRA AI")

    st.caption(
        "Investigue os dados. "
        "Revele as causas. "
        "Decida com confiança."
    )


st.markdown("""
Uma plataforma de investigação financeira que identifica
divergências, relaciona registros e apresenta evidências
para apoiar decisões mais seguras.
""")

st.divider()


# =====================================================
# MODO DEMONSTRAÇÃO
# =====================================================

st.subheader("🚀 Experimente o INVESTRA AI")

st.markdown("""
Explore um cenário financeiro simulado e descubra como
o INVESTRA AI identifica divergências e apresenta
evidências para apoiar uma investigação.
""")


demo_available = (
    COMMERCIAL_DEMO_PATH.is_file()
    and FINANCIAL_DEMO_PATH.is_file()
)


if demo_available:

    if not st.session_state.demo_mode:

        if st.button(
            "▶ INICIAR MODO DEMONSTRAÇÃO",
            type="primary",
            use_container_width=True
        ):

            st.session_state.demo_mode = True
            st.rerun()

    else:

        st.success(
            "Modo demonstração ativo. "
            "Os relatórios fictícios foram selecionados."
        )

        if st.button(
            "ENCERRAR DEMONSTRAÇÃO",
            use_container_width=True
        ):

            st.session_state.demo_mode = False
            st.rerun()


    st.caption(
        "Se preferir, baixe os relatórios de demonstração "
        "e realize o envio manual dos arquivos."
    )

    download1, download2 = st.columns(2)

    with download1:

        st.download_button(
            label="⬇ Baixar Relatório Comercial",
            data=COMMERCIAL_DEMO_PATH.read_bytes(),
            file_name="relatorio_comercial_demo.csv",
            mime="text/csv",
            use_container_width=True
        )

    with download2:

        st.download_button(
            label="⬇ Baixar Relatório Financeiro",
            data=FINANCIAL_DEMO_PATH.read_bytes(),
            file_name="relatorio_financeiro_demo.csv",
            mime="text/csv",
            use_container_width=True
        )

else:

    st.warning(
        "Os arquivos de demonstração não estão disponíveis. "
        "Utilize o envio manual dos relatórios."
    )

    st.session_state.demo_mode = False


st.divider()


# =====================================================
# ENTRADA DE DADOS
# =====================================================

st.subheader("📂 Entrada de dados")


if st.session_state.demo_mode:

    commercial_file = COMMERCIAL_DEMO_PATH
    financial_file = FINANCIAL_DEMO_PATH

    st.info(
        "Utilizando os relatórios sintéticos de demonstração. "
        "Nenhum dado financeiro real está sendo utilizado."
    )

else:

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

    st.caption(
        "Para esta prova de conceito, utilize dados "
        "fictícios ou devidamente anonimizados."
    )


# =====================================================
# PROCESSAMENTO DOS RELATÓRIOS
# =====================================================

if commercial_file and financial_file:

    try:

        # ---------------------------------------------
        # CARREGAMENTO
        # ---------------------------------------------

        commercial_raw = load_report(commercial_file)

        financial_raw = load_report(financial_file)


        # ---------------------------------------------
        # TRATAMENTO
        # ---------------------------------------------

        commercial = clean_report(commercial_raw)

        financial = clean_report(financial_raw)


        st.success(
            "Os dois relatórios foram carregados "
            "com sucesso!"
        )


        # ---------------------------------------------
        # VALIDAÇÃO DOS RELATÓRIOS
        # ---------------------------------------------

        st.subheader("🛡️ Validação dos relatórios")

        validation = validate_input_reports(
            commercial,
            financial,
            commercial_file.name,
            financial_file.name
        )


        # ---------------------------------------------
        # ERROS ESTRUTURAIS
        # ---------------------------------------------

        if not validation["valid"]:

            for error in validation["errors"]:

                st.error(error)

            st.error(
                "A investigação foi bloqueada. "
                "Corrija os relatórios e tente novamente."
            )

            st.stop()


        # ---------------------------------------------
        # ALERTAS DE VALIDAÇÃO
        # ---------------------------------------------

        can_investigate = True

        if validation["warnings"]:

            for warning in validation["warnings"]:

                st.warning(warning)

            st.caption(
                "Os alertas indicam possíveis problemas "
                "e não comprovam que os arquivos "
                "estejam incorretos."
            )

            # A confirmação fica vinculada aos arquivos
            # selecionados, evitando reaproveitamento
            # indevido após uma troca de relatório.

            confirmation_key = (
                f"confirm_"
                f"{commercial_file.name}_"
                f"{get_file_signature(commercial_file)}_"
                f"{financial_file.name}_"
                f"{get_file_signature(financial_file)}"
            )

            can_investigate = st.checkbox(
                "Conferi os relatórios e desejo "
                "prosseguir com a investigação.",
                key=confirmation_key
            )

        else:

            st.success(
                "Validação concluída. "
                "Nenhum problema foi identificado "
                "pelas regras atuais de validação."
            )


        # ---------------------------------------------
        # PRÉ-VISUALIZAÇÃO
        # ---------------------------------------------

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


        # ---------------------------------------------
        # INICIAR INVESTIGAÇÃO
        # ---------------------------------------------

        if st.button(
            "🔎 INVESTIGAR DIVERGÊNCIAS",
            type="primary",
            use_container_width=True,
            disabled=not can_investigate
        ):

            with st.spinner(
                "Analisando registros e "
                "investigando divergências..."
            ):

                result = reconcile_reports(
                    commercial,
                    financial
                )

                findings = investigate_discrepancies(
                    commercial,
                    financial
                )

                summary = summarize_findings(findings)


            # -----------------------------------------
            # RESULTADO DA RECONCILIAÇÃO
            # -----------------------------------------

            st.subheader(
                "📈 Resultado da investigação"
            )

            metric1, metric2, metric3 = st.columns(3)

            with metric1:

                st.metric(
                    "Total Comercial",
                    format_brl(
                        result["commercial_total"]
                    )
                )

            with metric2:

                st.metric(
                    "Total Financeiro",
                    format_brl(
                        result["financial_total"]
                    )
                )

            with metric3:

                st.metric(
                    "Divergência identificada",
                    format_brl(
                        result["difference"]
                    )
                )


            if result["status"] == "reconciled":

                st.success(
                    "Nenhuma divergência entre os "
                    "totais foi identificada."
                )

                st.caption(
                    "Totais iguais não garantem a "
                    "ausência de inconsistências "
                    "nos registros individuais."
                )

            else:

                st.warning(
                    "Divergência identificada. "
                    "Confira as evidências encontradas."
                )


            # -----------------------------------------
            # EVIDÊNCIAS DA INVESTIGAÇÃO
            # -----------------------------------------

            st.subheader("🧠 Evidências encontradas")

            if findings:

                for index, finding in enumerate(
                    findings,
                    start=1
                ):

                    with st.expander(
                        f"Ocorrência {index}: "
                        f"{finding['description']}"
                    ):

                        st.write(
                            f"**Relatório analisado:** "
                            f"{finding['source'].capitalize()}"
                        )

                        st.write(
                            f"**Transação:** "
                            f"{finding['transaction_id']}"
                        )

                        st.write(
                            f"**Identificador do registro:** "
                            f"{finding['record_id']}"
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
                            "Ocorrência identificada por "
                            "regra automatizada. "
                            "A confirmação depende de "
                            "validação humana."
                        )

            else:

                st.info(
                    "Nenhuma ocorrência foi identificada "
                    "pelas regras atuais."
                )


            # -----------------------------------------
            # CONSOLIDAÇÃO DAS OCORRÊNCIAS
            # -----------------------------------------

            st.divider()

            st.subheader(
                "📋 Consolidação da investigação"
            )

            summary1, summary2 = st.columns(2)

            with summary1:

                st.metric(
                    "Ocorrências identificadas",
                    summary["total_findings"]
                )

            with summary2:

                st.metric(
                    "Registros sinalizados",
                    summary["unique_records"]
                )


            summary3, summary4 = st.columns(2)

            with summary3:

                st.metric(
                    "Ocorrências sobrepostas",
                    summary["overlapping_findings"]
                )

            with summary4:

                st.metric(
                    "Montante bruto sinalizado",
                    format_brl(
                        summary["total_amount"]
                    )
                )


            # -----------------------------------------
            # DISTRIBUIÇÃO POR RELATÓRIO
            # -----------------------------------------

            st.markdown(
                "**Distribuição dos valores sinalizados**"
            )

            source1, source2 = st.columns(2)

            with source1:

                st.metric(
                    "Relatório Comercial",
                    format_brl(
                        summary["commercial_amount"]
                    )
                )

            with source2:

                st.metric(
                    "Relatório Financeiro",
                    format_brl(
                        summary["financial_amount"]
                    )
                )


            # -----------------------------------------
            # PREVENÇÃO DA DUPLA CONTAGEM
            # -----------------------------------------

            if summary["overlapping_findings"] > 0:

                st.success(
                    "🛡️ Ocorrências sobrepostas foram "
                    "identificadas. O valor de cada "
                    "registro foi contabilizado "
                    "apenas uma vez."
                )

            elif findings:

                st.success(
                    "🛡️ Nenhuma sobreposição de "
                    "ocorrências foi identificada."
                )


            st.caption(
                "O montante bruto corresponde à soma "
                "dos valores absolutos dos registros "
                "sinalizados, sem repetir a mesma "
                "linha de um relatório. Registros de "
                "relatórios diferentes podem representar "
                "o mesmo evento econômico. Esse montante "
                "não representa necessariamente prejuízo "
                "ou explicação integral da divergência."
            )


            # -----------------------------------------
            # RODAPÉ
            # -----------------------------------------

            st.divider()

            st.caption(
                "INVESTRA AI — Prova de conceito. "
                "O protótipo utiliza regras automatizadas "
                "de investigação. Os resultados dependem "
                "da qualidade dos dados e das regras "
                "configuradas. Toda ocorrência deve ser "
                "validada por um analista antes de "
                "qualquer correção financeira."
            )


    except Exception as error:

        st.error(
            f"Não foi possível processar "
            f"os relatórios: {error}"
        )


else:

    st.info(
        "Envie os relatórios Comercial e Financeiro "
        "ou inicie o modo demonstração."
    )

    st.markdown("""
    **Formatos aceitos:** CSV e Excel (.xlsx)

    **Próximo passo:** carregue os dois arquivos para
    visualizar os dados e executar a investigação.
    """)
