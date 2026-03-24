import pandas as pd
from sqlalchemy import create_engine, text
import os

# Configurações do banco de dados (ajuste se necessário)
DB_USER = "postgres"
DB_PASSWORD = "sua_senha"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "postgres"

def ingest_data():
    # Caminho do arquivo CSV
    csv_path = os.path.join("data", "IOT-temp.csv")
    
    if not os.path.exists(csv_path):
        print(f"Erro: O arquivo {csv_path} não foi encontrado.")
        print("Por favor, baixe o arquivo do Kaggle e coloque na pasta 'data'.")
        return

    # 1. Carregar dados
    print("Lendo CSV...")
    df = pd.read_csv(csv_path)
    
    # Renomear colunas para facilitar o uso no SQL (opcional, mas recomendado)
    # Colunas originais: id, room_id/id, noted_date, temp, out/in
    df.columns = ['id', 'device_id', 'noted_date', 'temperature', 'location']
    
    # Converter noted_date para datetime
    df['noted_date'] = pd.to_datetime(df['noted_date'], format='%d-%m-%Y %H:%M')
    
    # 2. Conectar ao PostgreSQL
    print("Conectando ao PostgreSQL...")
    engine = create_engine(f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}')
    
    # 3. Inserir dados no banco
    print("Inserindo dados no banco...")
    df.to_sql('temperature_readings', engine, if_exists='replace', index=False)
    print("Dados inseridos com sucesso!")

    # 4. Criar Views SQL
    print("Criando views SQL...")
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
            GROUP BY hora
            ORDER BY hora;
        """))
        
        # View 3: Temperaturas máximas e mínimas por dia
        conn.execute(text("""
            CREATE OR REPLACE VIEW temp_max_min_por_dia AS 
            SELECT DATE(noted_date) as data, MAX(temperature) as temp_max, MIN(temperature) as temp_min 
            FROM temperature_readings 
            GROUP BY data
            ORDER BY data;
        """))
        conn.commit()
    print("Views SQL criadas com sucesso!")

if __name__ == "__main__":
    ingest_data()
