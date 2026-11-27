
# 🔎 INVESTRA AI

### Investigue os dados. Revele as causas. Decida com confiança.

Plataforma de investigação financeira desenvolvida para identificar divergências entre relatórios, relacionar registros suspeitos e apresentar evidências que apoiem a tomada de decisão.

## 🎯 O problema

A consolidação de informações financeiras provenientes de diferentes departamentos e sistemas pode gerar inconsistências, duplicidades e divergências.

A conferência manual desses dados demanda tempo e dificulta a identificação das possíveis origens dos problemas.

## 💡 A solução

O INVESTRA AI propõe uma camada inteligente de investigação financeira capaz de:

- Carregar relatórios em CSV e Excel.
- Padronizar e preparar os dados.
- Comparar valores entre relatórios.
- Identificar possíveis duplicidades.
- Detectar transações canceladas e estornadas.
- Apresentar evidências associadas às ocorrências identificadas.

## ⚙️ Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- NumPy
- Git e GitHub
- Pytest

## 🧠 Como funciona

1. Carregamento dos relatórios.
2. Limpeza e padronização dos dados.
3. Conciliação dos valores.
4. Investigação automatizada de ocorrências.
5. Apresentação dos resultados e evidências.

## 📊 Cenário demonstrativo

O protótipo utiliza dados sintéticos para demonstrar uma investigação financeira.

| Indicador | Valor |
|---|---:|
| Total comercial | R$ 150.000,00 |
| Total financeiro | R$ 143.500,00 |
| Divergência | R$ 6.500,00 |

Ocorrências identificadas:

- Registro duplicado: R$ 2.000,00
- Transação cancelada: R$ 2.500,00
- Transação estornada: R$ 2.000,00

## 🚀 Como executar localmente

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta:

```bash
cd INVESTRA-AI
```

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a aplicação:

```bash
python -m streamlit run app/main.py
```

## 🧪 Testes

Os testes automatizados estão disponíveis na pasta `tests`.

## ⚠️ Limitações e responsabilidade

Esta versão representa uma prova de conceito.

As investigações são realizadas por regras automatizadas implementadas em Python. Os resultados identificam possíveis inconsistências, mas não comprovam, isoladamente, suas causas contábeis.

A validação humana é necessária antes de qualquer correção financeira.

Os dados utilizados na demonstração são sintéticos.

## 👨‍💻 Desenvolvimento

Projeto desenvolvido como protótipo de solução tecnológica voltada à investigação e confiabilidade de dados financeiros.
