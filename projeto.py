import pandas as pd
import streamlit as st
import plotly.express as px
from sklearn.ensemble import RandomForestRegressor

# Configuração da página (opcional, mas deixa o app mais bonito)
st.set_page_config(page_title="Predição de Imóveis", layout="wide")

# 1. Função para carregar o dataset
@st.cache_data  # Versão atualizada do @st.cache
def get_data():
    # Certifique-se que o arquivo existe neste caminho ou use uma URL
    try:
        return pd.read_csv("c:/projetoassistido/data.csv")
    except:
        # Fallback caso o arquivo local não seja encontrado (exemplo com dataset Boston online)
        url = "https://raw.githubusercontent.com/selva86/datasets/master/BostonHousing.csv"
        df = pd.read_csv(url)
        df.columns = df.columns.str.upper() # Garante que as colunas fiquem em maiúsculo
        return df

# 2. Função para treinar o modelo
def train_model():
    data = get_data()
    x = data.drop("MEDV", axis=1)
    y = data["MEDV"]
    rf_regressor = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_regressor.fit(x, y)
    return rf_regressor, x.columns # Retornamos as colunas para organizar a predição depois

# --- EXECUÇÃO DO FLUXO ---

data = get_data()
model, model_columns = train_model()

# --- INTERFACE PRINCIPAL ---

st.title("Data App - Prevendo Valores de Imóveis")
st.markdown("""
Este é um Data App utilizado para exibir a solução de Machine Learning 
para o problema de predição de valores de imóveis de Boston.
""")

st.subheader("Selecionando apenas um pequeno conjunto de atributos")

# Atributos para serem exibidos por padrão
defaultcols = ["RM", "PTRATIO", "LSTAT", "MEDV"]
cols = st.multiselect("Atributos", data.columns.tolist(), default=defaultcols)

# Exibindo os top 10 registros
st.dataframe(data[cols].head(10))

st.subheader("Distribuição de imóveis por preço")

# Definindo a faixa de valores
faixa_valores = st.slider("Faixa de preço (MEDV)", float(data.MEDV.min()), float(data.MEDV.max()), (10.0, 50.0))

# Filtrando os dados
dados_filtrados = data[data['MEDV'].between(left=faixa_valores[0], right=faixa_valores[1])]

# Plot do histograma
f = px.histogram(dados_filtrados, x="MEDV", nbins=50, title="Distribuição de Preços", color_discrete_sequence=['#636EFA'])
f.update_layout(xaxis_title="Preço Médio (MEDV)", yaxis_title="Total de Imóveis")
st.plotly_chart(f)

# --- BARRA LATERAL (PREDIÇÃO) ---

st.sidebar.header("Parâmetros para Predição")
st.sidebar.markdown("Defina os atributos para calcular o valor do imóvel.")

# Criando um dicionário para armazenar as entradas do usuário
user_inputs = {}

# Mapeando entradas para as colunas principais
user_inputs['CRIM'] = st.sidebar.number_input("Taxa de Criminalidade (CRIM)", value=float(data.CRIM.mean()))
user_inputs['INDUS'] = st.sidebar.number_input("Proporção de Negócios (INDUS)", value=float(data.INDUS.mean()))
chas_input = st.sidebar.selectbox("Faz limite com o rio? (CHAS)", ("Sim", "Não"))
user_inputs['CHAS'] = 1 if chas_input == "Sim" else 0
user_inputs['NOX'] = st.sidebar.number_input("Concentração de NOX", value=float(data.NOX.mean()))
user_inputs['RM'] = st.sidebar.number_input("Número de Quartos (RM)", value=float(data.RM.median()), step=1.0)
user_inputs['PTRATIO'] = st.sidebar.number_input("Índice Aluno/Professor (PTRATIO)", value=float(data.PTRATIO.mean()))
user_inputs['B'] = st.sidebar.number_input("Proporção B", value=float(data.B.mean()))
user_inputs['LSTAT'] = st.sidebar.number_input("% Status Baixo (LSTAT)", value=float(data.LSTAT.mean()))

# Preenchendo colunas faltantes com a média (para o modelo não quebrar)
for col in model_columns:
    if col not in user_inputs:
        user_inputs[col] = data[col].mean()

# Criar DataFrame de entrada com as colunas na ordem correta
input_df = pd.DataFrame([user_inputs])[model_columns]

btn_predict = st.sidebar.button("Realizar Predição")

if btn_predict:
    prediction = model.predict(input_df)
    st.sidebar.success("Predição realizada!")
    
    st.divider()
    st.subheader("Resultado da Predição")
    # Multiplicando por 1000 caso o valor original esteja em dezenas de milhares
    valor_final = round(prediction[0] * 1000, 2)
    st.metric(label="O valor previsto para o imóvel é:", value=f"US$ {valor_final}")
91
92  #!streamlit run /content/iris-ml-app.py