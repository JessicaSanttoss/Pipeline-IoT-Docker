# Pipeline de Dados com IoT e Docker

Este projeto consiste em um pipeline de dados completo para processar leituras de temperatura de dispositivos IoT. O sistema utiliza Docker para hospedar um banco de dados PostgreSQL, Python para ingestão e processamento de dados, e Streamlit para visualização.

## 🚀 Tecnologias Utilizadas

- **Python**: Linguagem principal para processamento de dados.
- **Docker**: Para containerização do banco de dados PostgreSQL.
- **PostgreSQL**: Banco de dados relacional para armazenamento das leituras.
- **SQLAlchemy**: ORM para conexão entre Python e PostgreSQL.
- **Pandas**: Para manipulação e limpeza de dados CSV.
- **Streamlit**: Para criação do dashboard interativo.
- **Plotly**: Para geração de gráficos interativos.

## 📂 Estrutura do Projeto

- `/src`: Contém os scripts Python (`ingest_data.py` e `dashboard.py`).
- `/data`: Local para armazenar o arquivo CSV do Kaggle (`IOT-temp.csv`).
- `/docs`: Documentação adicional.
- `requirements.txt`: Lista de dependências Python.

## ⚙️ Configuração e Execução

### 1. Pré-requisitos
Certifique-se de ter o **Docker** e o **Python** instalados em sua máquina.

### 2. Configuração do Banco de Dados (Docker)
Execute o seguinte comando para iniciar o container do PostgreSQL:

```bash
docker run --name postgres-iot -e POSTGRES_PASSWORD=sua_senha -p 5432:5432 -d postgres
```

### 3. Instalação de Dependências
Crie um ambiente virtual e instale as bibliotecas necessárias:

```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Ingestão de Dados
1. Baixe o conjunto de dados do Kaggle: [Temperature Readings: IoT Devices](https://www.kaggle.com/datasets/atulanandjha/temperature-readings-iot-de).
2. Salve o arquivo como `data/IOT-temp.csv`.
3. Execute o script de ingestão:

```bash
python src/ingest_data.py
```

### 5. Visualização (Dashboard)
Para visualizar os dados no Streamlit, execute:

```bash
streamlit run src/dashboard.py
```

## 📊 Views SQL e Insights

O projeto utiliza três views SQL principais para análise:

1.  **`avg_temp_por_dispositivo`**: Calcula a média de temperatura por ID do dispositivo. Útil para identificar anomalias ou padrões de aquecimento em sensores específicos.
2.  **`leituras_por_hora`**: Conta o número de leituras em cada hora do dia. Ajuda a entender os horários de maior atividade ou frequência de reporte dos sensores.
3.  **`temp_max_min_por_dia`**: Mostra as temperaturas máximas e mínimas registradas em cada dia. Essencial para monitorar variações climáticas ao longo do tempo.

## 📝 Comandos Git Utilizados

```bash
git init
git add .
git commit -m "Projeto inicial: Pipeline de Dados IoT"
git remote add origin <URL_DO_REPOSITORIO>
git push -u origin main
```
