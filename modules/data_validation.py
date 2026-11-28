
import pandas as pd
import unicodedata
from pathlib import Path


# =====================================================
# NORMALIZAÇÃO DOS NOMES DOS ARQUIVOS
# =====================================================

def normalize_filename(filename: str) -> str:
    """
    Normaliza o nome do arquivo para facilitar
    a identificação de sua possível origem.
    """

    filename = Path(filename).stem.lower()

    filename = unicodedata.normalize(
        "NFKD",
        filename
    )

    filename = "".join(
        character
        for character in filename
        if not unicodedata.combining(character)
    )

    return filename


# =====================================================
# IDENTIFICAÇÃO DA POSSÍVEL ORIGEM
# =====================================================

def identify_report_type(filename: str) -> str:
    """
    Identifica indícios da origem do relatório
    com base no nome do arquivo.

    O resultado não representa uma confirmação
    definitiva da origem dos dados.
    """

    filename = normalize_filename(filename)

    commercial_keywords = [
        "comercial",
        "commercial",
        "vendas",
        "sales"
    ]

    financial_keywords = [
        "financeiro",
        "financeira",
        "financial",
        "finance"
    ]

    is_commercial = any(
        keyword in filename
        for keyword in commercial_keywords
    )

    is_financial = any(
        keyword in filename
        for keyword in financial_keywords
    )

    if is_commercial and not is_financial:
        return "commercial"

    if is_financial and not is_commercial:
        return "financial"

    return "unknown"


# =====================================================
# VALIDAÇÃO DA ESTRUTURA DOS RELATÓRIOS
# =====================================================

def validate_report_structure(
    report: pd.DataFrame,
    report_name: str
) -> list:
    """
    Verifica a presença das colunas obrigatórias
    e identifica relatórios vazios.
    """

    errors = []

    required_columns = [
        "transaction_id",
        "amount",
        "status"
    ]

    if report.empty:

        errors.append(
            f"O relatório {report_name} está vazio."
        )

    for column in required_columns:

        if column not in report.columns:

            errors.append(
                f"Coluna obrigatória ausente no "
                f"relatório {report_name}: {column}."
            )

    return errors


# =====================================================
# DETECÇÃO DE RELATÓRIOS IDÊNTICOS
# =====================================================

def are_reports_identical(
    commercial: pd.DataFrame,
    financial: pd.DataFrame
) -> bool:
    """
    Verifica se os relatórios possuem conteúdo
    idêntico, desconsiderando a ordem das
    linhas e das colunas.
    """

    if commercial.shape != financial.shape:
        return False

    if set(commercial.columns) != set(financial.columns):
        return False

    columns = sorted(commercial.columns)

    commercial_normalized = (
        commercial[columns]
        .sort_values(by=columns)
        .reset_index(drop=True)
    )

    financial_normalized = (
        financial[columns]
        .sort_values(by=columns)
        .reset_index(drop=True)
    )

    return commercial_normalized.equals(
        financial_normalized
    )


# =====================================================
# VALIDAÇÃO PRINCIPAL DOS ARQUIVOS
# =====================================================

def validate_input_reports(
    commercial: pd.DataFrame,
    financial: pd.DataFrame,
    commercial_filename: str,
    financial_filename: str
) -> dict:
    """
    Executa a validação dos relatórios antes
    da investigação financeira.

    Retorna:
    - Indicação de validade.
    - Lista de erros.
    - Lista de alertas.
    """

    errors = []
    warnings = []

    # -------------------------------------------------
    # 1. VALIDAR A ESTRUTURA
    # -------------------------------------------------

    errors.extend(
        validate_report_structure(
            commercial,
            "comercial"
        )
    )

    errors.extend(
        validate_report_structure(
            financial,
            "financeiro"
        )
    )

    # -------------------------------------------------
    # 2. IDENTIFICAR POSSÍVEL INVERSÃO
    # -------------------------------------------------

    commercial_type = identify_report_type(
        commercial_filename
    )

    financial_type = identify_report_type(
        financial_filename
    )

    if (
        commercial_type == "financial"
        and financial_type == "commercial"
    ):

        warnings.append(
            "Possível inversão dos relatórios. "
            "Os nomes dos arquivos sugerem que os "
            "relatórios Comercial e Financeiro "
            "foram enviados em posições invertidas."
        )

    elif commercial_type == "financial":

        warnings.append(
            "O nome do arquivo enviado no campo "
            "Comercial sugere uma origem financeira."
        )

    elif financial_type == "commercial":

        warnings.append(
            "O nome do arquivo enviado no campo "
            "Financeiro sugere uma origem comercial."
        )

    # -------------------------------------------------
    # 3. IDENTIFICAR RELATÓRIOS IDÊNTICOS
    # -------------------------------------------------

    if not errors:

        if are_reports_identical(
            commercial,
            financial
        ):

            warnings.append(
                "Os dois relatórios possuem conteúdo "
                "idêntico. Verifique se o mesmo "
                "relatório foi enviado nos dois campos."
            )

    # -------------------------------------------------
    # 4. RETORNAR RESULTADO DA VALIDAÇÃO
    # -------------------------------------------------

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings
    }
