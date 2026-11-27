
from pathlib import Path

import pandas as pd


def load_report(file, filename: str | None = None) -> pd.DataFrame:
    """
    Carrega um relatório financeiro em CSV ou Excel.

    Aceita:
    - Caminho de arquivo (str ou Path)
    - Arquivo enviado pelo Streamlit

    Retorna:
    - DataFrame do Pandas
    """

    if filename is None:
        if isinstance(file, (str, Path)):
            filename = Path(file).name
        else:
            filename = getattr(file, "name", None)

    if not filename:
        raise ValueError("Não foi possível identificar o nome do arquivo.")

    extension = Path(filename).suffix.lower()

    try:
        if extension == ".csv":
            df = pd.read_csv(file)

        elif extension in [".xlsx", ".xls"]:
            df = pd.read_excel(file)

        else:
            raise ValueError(
                f"Formato não suportado: {extension}. "
                "Utilize arquivos CSV ou Excel."
            )

        if df.empty:
            raise ValueError("O arquivo está vazio.")

        return df

    except (ValueError, pd.errors.EmptyDataError):
        raise

    except Exception as error:
        raise RuntimeError(
            f"Erro ao carregar o arquivo {filename}: {error}"
        ) from error
