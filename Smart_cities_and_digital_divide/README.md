# Smart Cities & Digital Divide: Análise da Produção Científica (2005-2024)

Este projeto suporta a componente aplicada da disciplina de [Introdução à Ciência dos Dados](https://www.ua.pt/pt/uc/15127), do plano curricular do Mestrado da [Universidade de Aveiro](https://www.ua.pt/pt/c/473/p).

#### -- Estado do projeto: [CONCLUÍDO]

## Descrição e Objetivos do Projeto
O presente projeto dedica-se ao mapeamento e análise da produção científica global sobre a intersecção entre as **Smart Cities** e o **Digital Divide** (Fosso Digital). 

Diferente de uma análise sociológica direta, o objetivo central é estudar a **literatura académica** para compreender:
* Como o tema evoluiu nos últimos 20 anos.
* Quais os eixos geográficos e autores mais influentes.
* Se a narrativa científica privilegia uma visão tecnocêntrica (eficiência e sensores) ou uma visão sociocêntrica (inclusão e literacia digital), utilizando as **Seis Dimensões de Giffinger** como referencial teórico.

## Objetivos de Aprendizagem
Ao longo do projeto, foram aplicadas competências fundamentais de Ciência de Dados:
* **Aquisição de Dados:** Extração avançada via Scopus.
* **Text Mining & NLP:** Processamento de linguagem natural com `spaCy` (lematização e filtragem gramatical).
* **Aprendizagem Automática (Não Supervisionada):** Utilização de `NMF` (Non-negative Matrix Factorization) para modelação de tópicos.
* **Semântica Avançada:** Uso de `S-BERT` para o cálculo de índices de orientação semântica.
* **IA Generativa:** Integração de LLMs (`Llama 3.2`) para síntese e rotulagem de conhecimento.
* **Visualização & SAD:** Desenvolvimento de um Sistema de Apoio à Decisão via `Streamlit`.

## Ferramentas e Tecnologias

### Ferramentas Utilizadas
* **NLP:** spaCy (Modelo `en_core_web_sm`)
* **Topic Modeling:** Scikit-learn (NMF)
* **Embeddings:** Sentence-Transformers (S-BERT)
* **LLM Engine:** Ollama (Llama 3.2:1b)
* **Dashboard:** Streamlit
* **Gestão de Dados:** Pandas & Plotly

### Principais Tecnologias
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Visual Studio Code](https://img.shields.io/badge/Visual%20Studio%20Code-0078d7.svg?style=for-the-badge&logo=visual-studio-code&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626.svg?style=for-the-badge&logo=Jupyter&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B.svg?style=for-the-badge&logo=Streamlit&logoColor=white)

## Estrutura de Pastas
O repositório segue a seguinte estrutura de organização:
* `/data`: Ficheiros CSV (raw e processed).
* `/notebooks`: Pipeline de análise e modelação (.ipynb).
* `/exports`: Versão estática do trabalho (.html com outputs).
* `/src`: Código-fonte do Dashboard (.py).
* `/environment`: Configuração do ambiente conda (.yml).
* `/docs`: Relatório final e memória descritiva.

## Instruções Iniciais

### 1. Preparação do Ambiente
Recomenda-se a utilização do gestor de pacotes **Miniforge/Conda**. Para criar o ambiente virtual com todas as dependências:
```bash
conda env create -f "./environment/environment.yml"
conda activate icd_smartcities