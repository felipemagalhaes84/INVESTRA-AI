
<div align="center">

<img src="assets/logo.jpeg" alt="INVESTRA AI" width="180">

# INVESTRA AI

### Investigue os dados. Revele as causas. Decida com confiança.

**Plataforma de investigação e confiabilidade de dados financeiros**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

![Status](https://img.shields.io/badge/Status-Protótipo%20Funcional-success)
![Validação](https://img.shields.io/badge/Validação-7%2F7-success)
![Consolidação](https://img.shields.io/badge/Consolidação-5%2F5-success)
![Homologação](https://img.shields.io/badge/Homologação%20Local-14%2F14-success)

### [🚀 Experimente o INVESTRA AI](https://investra-ai-xjzrbr3ufksxokkcnmjtpy.streamlit.app/)

Não é necessário instalar nenhum software para experimentar a demonstração.

</div>

---

## 📖 Sobre o projeto

O INVESTRA AI é uma proposta de solução tecnológica voltada à investigação financeira, à confiabilidade dos dados e ao apoio à tomada de decisão.

Desenvolvido no contexto do desafio YouShop, o projeto explora uma oportunidade de aplicação da Ciência de Dados e da Inteligência Artificial aos processos de Controladoria.

Seu objetivo é ir além da identificação de divergências financeiras, investigando possíveis inconsistências nos registros e apresentando evidências que auxiliem os profissionais na compreensão de suas origens.

A versão atual consiste em uma prova de conceito funcional, baseada em regras automatizadas de investigação, preparada para demonstrar os fundamentos de uma futura solução de IA investigativa.

---

## 🎯 O problema

A Controladoria desempenha um papel estratégico na consolidação, análise e confiabilidade das informações financeiras de uma organização.

Entretanto, dados provenientes de diferentes departamentos, sistemas e processos podem apresentar:

- Divergências entre relatórios.
- Registros duplicados.
- Transações canceladas com valores associados.
- Transações estornadas com valores associados.
- Inconsistências na consolidação das informações.
- Dificuldades na identificação das possíveis causas.

A conferência manual dessas informações pode consumir tempo, aumentar o esforço operacional e dificultar a tomada de decisão.

Identificar uma divergência é importante.

Compreender suas possíveis origens é o próximo desafio.

---

## 💡 A solução

O INVESTRA AI propõe uma camada investigativa capaz de transformar divergências financeiras em informações estruturadas para análise.

A solução busca responder a três perguntas fundamentais:

1. Existe uma divergência entre os relatórios?
2. Quais registros apresentam possíveis inconsistências?
3. Quais evidências podem orientar a investigação?

A proposta não é substituir o profissional de Controladoria, mas ampliar sua capacidade de análise, direcionando sua atenção para registros que necessitam de investigação.

---

## 💎 Proposta de valor

| Desafio | Proposta do INVESTRA AI |
|---|---|
| Conferência manual de relatórios | Automatização da análise inicial |
| Divergências sem explicação imediata | Identificação de possíveis ocorrências relacionadas |
| Informações dispersas | Consolidação estruturada dos resultados |
| Dificuldade de investigação | Apresentação de evidências individualizadas |
| Sobreposição de inconsistências | Consolidação sem repetir o valor da mesma linha |
| Risco de interpretação incorreta | Alertas e validação humana |

Os benefícios apresentados representam objetivos da solução. A mensuração de ganhos operacionais em ambientes reais dependerá de validações futuras.

---

## ⚙️ Funcionalidades implementadas

### Entrada e tratamento de dados

- Importação de relatórios CSV e Excel.
- Limpeza e padronização dos dados.
- Normalização dos valores financeiros.
- Pré-visualização dos relatórios.

### Validação dos relatórios

- Verificação das colunas obrigatórias.
- Identificação de relatórios vazios.
- Detecção de possíveis inversões dos arquivos.
- Identificação de relatórios com conteúdo idêntico.
- Comparação de conteúdo independentemente da ordem das linhas e colunas.
- Bloqueio da investigação diante de erros estruturais detectados.
- Confirmação do usuário diante de alertas.
- Vinculação da confirmação ao nome e ao conteúdo dos arquivos por meio de SHA-256.

### Reconciliação financeira

- Cálculo do total comercial.
- Cálculo do total financeiro.
- Identificação da divergência entre os relatórios.

### Investigação bilateral

- Análise dos relatórios comercial e financeiro.
- Identificação de possíveis registros duplicados.
- Identificação de transações canceladas com valores associados.
- Identificação de transações estornadas com valores associados.
- Identificação individualizada dos registros.
- Apresentação das evidências encontradas.

### Consolidação das ocorrências

- Quantidade de ocorrências identificadas.
- Quantidade de registros sinalizados.
- Identificação de ocorrências sobrepostas.
- Prevenção da dupla contagem da mesma linha.
- Cálculo do montante bruto sinalizado.
- Distribuição dos valores por relatório.

### Experiência do usuário

- Interface interativa desenvolvida em Streamlit.
- Identidade visual própria.
- Modo demonstração com dados sintéticos.
- Download dos relatórios demonstrativos.
- Upload manual de arquivos.
- Aplicação disponível publicamente em nuvem.

---

## 🧠 Arquitetura da solução

O projeto utiliza uma arquitetura modular, separando as responsabilidades de carregamento, tratamento, validação, reconciliação, investigação e apresentação dos resultados.

```mermaid
flowchart TD
    A[Entrada dos relatórios] --> B[Carregamento dos dados]
    B --> C[Limpeza e padronização]
    C --> D[Validação dos relatórios]

    D --> E{Resultado da validação}

    E -->|Erro estrutural| F[Bloquear investigação]
    E -->|Alerta| G[Confirmação do usuário]
    E -->|Sem alertas| H[Reconciliação financeira]

    G -->|Confirmado| H
    G -->|Não confirmado| I[Aguardar revisão]

    H --> J[Investigação bilateral]
    J --> K[Consolidação das ocorrências]
    K --> L[Apresentação das evidências]
    L --> M[Validação humana]
```

### Estrutura principal do projeto

```text
INVESTRA-AI/
│
├── app/
│   └── main.py
│
├── assets/
│   └── logo.jpeg
│
├── data/
│   └── input/
│       ├── relatorio_comercial_demo.csv
│       └── relatorio_financeiro_demo.csv
│
├── modules/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── data_validation.py
│   ├── database.py
│   ├── reconciliation.py
│   └── investigation.py
│
├── tests/
│   ├── test_data_loader.py
│   ├── test_data_cleaning.py
│   ├── test_data_validation.py
│   ├── test_reconciliation.py
│   ├── test_investigation.py
│   └── test_findings_summary.py
│
├── criar_dados_demo.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Responsabilidades dos módulos

| Módulo | Responsabilidade |
|---|---|
| `data_loader.py` | Carregamento dos relatórios |
| `data_cleaning.py` | Limpeza e padronização dos dados |
| `data_validation.py` | Validação estrutural e alertas |
| `reconciliation.py` | Reconciliação financeira |
| `investigation.py` | Investigação bilateral e consolidação |
| `main.py` | Interface e integração dos módulos |

---

## 📊 Cenário demonstrativo

Para demonstrar o funcionamento da solução, foram desenvolvidos relatórios financeiros sintéticos contendo inconsistências previamente planejadas.

### Resultado da reconciliação

| Indicador | Valor |
|---|---:|
| Total comercial | R$ 150.000,00 |
| Total financeiro | R$ 143.500,00 |
| Divergência identificada | R$ 6.500,00 |

### Evidências identificadas

| Transação | Ocorrência | Valor associado |
|---|---|---:|
| 104 | Possível registro duplicado | R$ 2.000,00 |
| 105 | Transação cancelada | R$ 2.500,00 |
| 106 | Transação estornada | R$ 2.000,00 |
| **Total** | | **R$ 6.500,00** |

### Consolidação da investigação

| Indicador | Resultado |
|---|---:|
| Ocorrências identificadas | 3 |
| Registros sinalizados | 3 |
| Ocorrências sobrepostas | 0 |
| Montante bruto sinalizado | R$ 6.500,00 |

Nesse cenário sintético, o montante associado aos registros sinalizados coincide com a divergência identificada.

Essa correspondência foi planejada para demonstrar o potencial investigativo da solução e não constitui, isoladamente, uma comprovação de causalidade em situações reais.

---

## 🛡️ Confiabilidade dos dados

Um dos diferenciais do protótipo é a preocupação com a qualidade e a interpretação dos dados.

### Possível inversão dos relatórios

O sistema analisa os nomes dos arquivos para identificar indícios de que os relatórios comercial e financeiro possam ter sido enviados em posições incorretas.

A investigação permanece disponível mediante confirmação do usuário.

### Relatórios idênticos

O sistema identifica quando os relatórios apresentam conteúdo idêntico, inclusive quando as linhas ou colunas estão organizadas em ordens diferentes, conforme os critérios de comparação implementados.

### Prevenção da dupla contagem

Um mesmo registro pode apresentar mais de uma inconsistência.

Por exemplo:

| Ocorrência | Valor associado |
|---|---:|
| Duplicidade | R$ 2.000,00 |
| Cancelamento | R$ 2.000,00 |

Quando ambas as ocorrências pertencem à mesma linha de um relatório, o sistema preserva as duas evidências, mas contabiliza o valor do registro apenas uma vez.

| Indicador | Resultado |
|---|---:|
| Ocorrências identificadas | 2 |
| Registros sinalizados | 1 |
| Ocorrências sobrepostas | 1 |
| Montante bruto sinalizado | R$ 2.000,00 |

Essa abordagem evita a superestimação do montante decorrente da aplicação de múltiplas regras sobre uma mesma linha.

---

## 🧪 Testes e homologação

O desenvolvimento foi acompanhado por testes de carregamento, tratamento, reconciliação, investigação, validação e consolidação.

### Resultados das etapas finais

| Categoria | Resultado |
|---|---:|
| Testes de validação | 7/7 |
| Testes de consolidação | 5/5 |
| Homologação manual local | 14/14 |
| Teste de regressão da investigação | Aprovado |
| Homologação manual em nuvem | Aprovada nos cenários avaliados |

### Cenários avaliados

- Relatórios corretamente selecionados.
- Relatórios invertidos.
- Relatórios idênticos.
- Ausência de colunas obrigatórias.
- Relatórios vazios.
- Nomes de arquivos desconhecidos.
- Conteúdo idêntico em ordem diferente.
- Ocorrências sobrepostas.
- Ocorrências em registros distintos.
- Investigação bilateral.
- Valores financeiros positivos e negativos.
- Ausência de ocorrências.
- Confirmação dos alertas.
- Modo demonstração.
- Upload manual de relatórios.

### Execução dos testes principais

```bash
python -m tests.test_data_validation
python -m tests.test_investigation
python -m tests.test_findings_summary
```

Os resultados demonstram o funcionamento das funcionalidades nos cenários avaliados, sem representar uma garantia de cobertura integral de todos os possíveis dados financeiros.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento da lógica e do motor investigativo |
| Pandas | Manipulação, tratamento e análise de dados |
| Streamlit | Interface interativa |
| OpenPyXL | Suporte à leitura de arquivos Excel |
| Hashlib | Identificação do conteúdo dos arquivos por SHA-256 |
| Git | Controle de versão |
| GitHub | Hospedagem do código-fonte |
| Streamlit Community Cloud | Publicação da aplicação |

---

## 🚀 Experimente a aplicação

A versão demonstrativa está disponível publicamente:

### [Acessar INVESTRA AI](https://investra-ai-xjzrbr3ufksxokkcnmjtpy.streamlit.app/)

Para experimentar:

1. Acesse a aplicação.
2. Clique em **Iniciar modo demonstração**.
3. Confira os relatórios selecionados.
4. Clique em **Investigar divergências**.
5. Explore os indicadores e as evidências encontradas.

Também é possível baixar os relatórios demonstrativos e realizar o upload manual dos arquivos.

---

## 💻 Como executar localmente

### 1. Clone o repositório

```bash
git clone https://github.com/felipemagalhaes84/INVESTRA-AI.git
```

### 2. Entre na pasta do projeto

```bash
cd INVESTRA-AI
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

Windows — PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

### 5. Instale as dependências

```bash
python -m pip install -r requirements.txt
```

### 6. Execute a aplicação

```bash
python -m streamlit run app/main.py
```

A aplicação será disponibilizada localmente pelo Streamlit.

---

## 🤖 Evolução com Inteligência Artificial

A versão atual estabelece os fundamentos de uma futura plataforma de investigação financeira assistida por Inteligência Artificial.

A proposta de evolução contempla:

### Investigação contextual

Utilização de modelos de IA para relacionar evidências, interpretar o contexto dos registros e sugerir hipóteses sobre possíveis origens das divergências.

### Detecção de anomalias

Aplicação de técnicas de Machine Learning para identificar padrões incomuns que não estejam contemplados pelas regras previamente configuradas.

### Priorização inteligente

Classificação das ocorrências considerando critérios como materialidade financeira, recorrência, relevância e contexto operacional.

### Explicabilidade

Geração de explicações em linguagem natural, vinculadas às evidências encontradas, facilitando a compreensão dos resultados.

### Aprendizado com validação humana

Incorporação futura do feedback dos analistas para avaliar e aprimorar os modelos investigativos.

### Integração corporativa

Possibilidade de integração com bancos de dados, ERPs, sistemas financeiros e ferramentas de Business Intelligence.

Essas funcionalidades representam propostas de evolução e não estão implementadas na versão atual.

---

## ⚠️ Limitações e responsabilidade

O INVESTRA AI representa uma prova de conceito.

A versão atual:

- Utiliza regras automatizadas de investigação.
- Não possui um modelo de Inteligência Artificial integrado.
- Trabalha com uma estrutura específica de relatórios.
- Depende da qualidade dos dados fornecidos.
- Identifica possíveis inconsistências, e não necessariamente erros contábeis comprovados.
- Utiliza os nomes dos arquivos como indícios de sua possível origem.
- Evita a dupla contagem da mesma linha, mas não realiza a identificação completa de eventos econômicos equivalentes entre diferentes relatórios.
- Calcula o montante bruto sinalizado utilizando valores absolutos.
- Não realiza correções financeiras automaticamente.

Todos os resultados devem ser avaliados e validados por profissionais responsáveis antes de qualquer decisão ou correção financeira.

Os dados demonstrativos são integralmente sintéticos e não representam informações financeiras reais da YouShop.

Para utilização da aplicação pública, recomenda-se exclusivamente o envio de dados fictícios ou devidamente anonimizados.

---

## 👨‍💻 Autor

**Luis Felipe Magalhães Pereira**

Graduado em Análise e Desenvolvimento de Sistemas e Química, estudante de Ciência de Dados e Inteligência Artificial.

Projeto desenvolvido com foco na aplicação da tecnologia, da análise de dados e do pensamento investigativo à resolução de problemas de negócio.

[GitHub](https://github.com/felipemagalhaes84)

---

<div align="center">

### INVESTRA AI

**Investigue os dados. Revele as causas. Decida com confiança.**

Transformando divergências em evidências e evidências em oportunidades de decisão.

</div>
