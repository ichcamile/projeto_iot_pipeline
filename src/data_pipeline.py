import pandas as pd
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# Configurações do Banco de Dados PostgreSQL (lidas a partir de variáveis de ambiente)
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME', 'postgres')

# String de conexão SQLAlchemy
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

def main():
    # Validação da senha
    if not DB_PASSWORD:
        print("ERRO: A variável de ambiente DB_PASSWORD não foi definida.")
        print("Por favor, crie um arquivo .env na raiz do projeto e adicione a linha: DB_PASSWORD=sua_senha")
        print("Certifique-se de que a mesma senha foi usada para criar o container Docker.")
        return

    print("1. Conectando ao banco de dados PostgreSQL...")
    engine = create_engine(DATABASE_URL)
    
    # Caminho do arquivo CSV (Baixado do Kaggle)
    csv_path = '/Users/mile/Documents/Projetos/projeto_iot_pipeline/data/IOT-temp.csv'
    
    if not os.path.exists(csv_path):
        print(f"ERRO: Arquivo não encontrado em {csv_path}.")
        print("Por favor, baixe o CSV do Kaggle e coloque na pasta 'data' com o nome 'IOT-temp.csv'")
        return

    print("2. Lendo dados do arquivo CSV...")
    # Lê o CSV. O dataset do Kaggle costuma ter colunas como id, room_id/id, noted_date, temp, out/in
    df = pd.read_csv(csv_path)
    
    # Renomeando colunas para padronizar e facilitar o SQL
    df = df.rename(columns={
        'id': 'reading_id',
        'room_id/id': 'device_id',
        'noted_date': 'noted_date',
        'temp': 'temperature',
        'out/in': 'location_type'
    })
    
    # Convertendo a data para o formato datetime do Pandas
    df['noted_date'] = pd.to_datetime(df['noted_date'], format='%d-%m-%Y %H:%M')

    print("3. Inserindo dados no PostgreSQL (isso pode levar alguns minutos dependendo do tamanho)...")
    # Salva o dataframe no banco de dados, criando a tabela 'temperature_readings'
    df.to_sql('temperature_readings', engine, if_exists='replace', index=False)
    print("Dados inseridos com sucesso!")

    print("4. Criando Views SQL...")
    with engine.connect() as conn:
        # View 1: Média de temperatura por dispositivo
        conn.execute(text("""
            CREATE OR REPLACE VIEW avg_temp_por_dispositivo AS
            SELECT device_id, AVG(temperature) as avg_temp
            FROM temperature_readings
            GROUP BY device_id;
        """))
        
        # View 2: Contagem de leituras por hora
        conn.execute(text("""
            CREATE OR REPLACE VIEW leituras_por_hora AS
            SELECT EXTRACT(HOUR FROM noted_date) as hora, COUNT(*) as contagem
            FROM temperature_readings
            GROUP BY EXTRACT(HOUR FROM noted_date)
            ORDER BY hora;
        """))
        
        # View 3: Temperaturas máximas e mínimas por dia
        conn.execute(text("""
            CREATE OR REPLACE VIEW temp_max_min_por_dia AS
            SELECT DATE(noted_date) as data, MAX(temperature) as temp_max, MIN(temperature) as temp_min
            FROM temperature_readings
            GROUP BY DATE(noted_date)
            ORDER BY data;
        """))
        
        conn.commit()
    print("Views criadas com sucesso!")
    print("Pipeline finalizado! Agora você pode rodar o dashboard.py")

if __name__ == "__main__":
    main()