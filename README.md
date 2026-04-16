# Pipeline de Dados IoT com Docker e Streamlit 🌡️

Este projeto implementa um pipeline de dados completo para processar, armazenar e visualizar dados de sensores de temperatura de dispositivos IoT. Os dados são extraídos de um arquivo CSV, carregados em um banco de dados PostgreSQL (executando em um container Docker) e, por fim, disponibilizados para análise em um dashboard interativo construído com Streamlit.

## ✨ Principais Funcionalidades

- **ETL Robusto:** Extrai dados de um arquivo CSV, realiza a limpeza e transformação com Pandas e carrega no PostgreSQL.
- **Armazenamento em Container:** Utiliza Docker para criar um ambiente de banco de dados PostgreSQL isolado e reproduzível.
- **Análises Pré-calculadas:** Cria Views SQL no banco de dados para otimizar consultas de agregação (ex: média de temperatura por dispositivo, contagem de leituras por hora).
- **Dashboard Interativo:** Apresenta os dados e as análises de forma visual e interativa usando Streamlit e Plotly.

## 🚀 Tecnologias Utilizadas

- **Python:** Linguagem principal para o script de extração e transformação.
- **Docker & PostgreSQL:** Para armazenamento relacional isolado em container.
- **Pandas & SQLAlchemy:** Para manipulação de dados e conexão com o banco.
- **Streamlit & Plotly:** Para criação do dashboard interativo.
- **Python-Dotenv:** Para gerenciamento de variáveis de ambiente.

## 📁 Estrutura do Projeto

```text
/
├── data/
│   └── IOT-temp.csv       # Dataset de exemplo (deve ser baixado)
├── src/
│   ├── data_pipeline.py   # Script de ETL (Extração, Transformação e Carga)
│   └── dashboard.py       # Aplicação do Dashboard com Streamlit
├── .env.example           # Arquivo de exemplo para variáveis de ambiente
├── requirements.txt       # Dependências Python do projeto
└── README.md              # Documentação do projeto
```


## ⚙️ Como executar o projeto

### 1. Preparação do Ambiente

Clone este repositório:

```bash
git clone https://github.com/ichcamile/projeto_iot_pipeline.git
cd projeto_iot_pipeline
```


Crie e ative um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate  # No Windows use: venv\Scripts\activate
```


Instale as dependências:

```bash
pip install -r requirements.txt
```


Baixe o dataset do Kaggle, renomeie para IOT-temp.csv e coloque dentro da pasta /data/.

### 2. Subindo o Banco de Dados (Docker)

Abra seu terminal e execute o comando abaixo para criar um container PostgreSQL:

```bash
docker run --name postgres-iot -e POSTGRES_PASSWORD=sua_senha -p 5432:5432 -d postgres
```


### 3. Rodando o Pipeline de Dados

Execute o script Python para processar o CSV, subir para o banco e criar as Views SQL:

```bash
cd src
python data_pipeline.py
```


### 4. Executando o Dashboard Interativo

Com os dados no banco, inicie a aplicação Streamlit:

```bash
streamlit run dashboard.py
```


O dashboard abrirá automaticamente no seu navegador em `http://localhost:8501`.