import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

# Configuração da página
st.set_page_config(page_title="IoT Analytics", layout="wide")

# Conexão com o banco de dados
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME', 'postgres')

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(DATABASE_URL)

# Função cacheada para carregar dados das views
@st.cache_data
def load_data(view_name):
    query = f"SELECT * FROM {view_name}"
    return pd.read_sql(query, engine)

# Título do dashboard
st.title('🌡️ Dashboard de Monitoramento - Temperaturas IoT')
st.markdown("Visualização de dados processados em pipeline via **Docker** e **PostgreSQL**.")
st.divider()

col1, col2 = st.columns(2)

with col1:
    # Gráfico 1: Média de temperatura por dispositivo
    st.subheader('Média de Temperatura por Dispositivo')
    df_avg_temp = load_data('avg_temp_por_dispositivo')
    fig1 = px.bar(df_avg_temp, x='device_id', y='avg_temp', 
                  labels={'device_id': 'ID do Dispositivo', 'avg_temp': 'Temperatura Média (°C)'},
                  color='avg_temp', color_continuous_scale='Reds')
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    # Gráfico 2: Contagem de leituras por hora
    st.subheader('Volume de Leituras por Hora do Dia')
    df_leituras_hora = load_data('leituras_por_hora')
    fig2 = px.line(df_leituras_hora, x='hora', y='contagem', markers=True,
                   labels={'hora': 'Hora do Dia (0-23)', 'contagem': 'Qtd de Leituras'},
                   line_shape='spline')
    st.plotly_chart(fig2, use_container_width=True)

# Gráfico 3: Temperaturas máximas e mínimas por dia
st.subheader('Temperaturas Máximas e Mínimas por Dia')
df_temp_max_min = load_data('temp_max_min_por_dia')
# Convertendo para datetime para melhor visualização no eixo X
df_temp_max_min['data'] = pd.to_datetime(df_temp_max_min['data'])
fig3 = px.line(df_temp_max_min, x='data', y=['temp_max', 'temp_min'], 
               labels={'data': 'Data', 'value': 'Temperatura (°C)', 'variable': 'Legenda'},
               color_discrete_map={'temp_max': 'red', 'temp_min': 'blue'})
st.plotly_chart(fig3, use_container_width=True)

st.caption("Desenvolvido para a disciplina de Disruptive Architectures: IoT, Big Data e IA")
