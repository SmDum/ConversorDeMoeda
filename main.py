import streamlit as st
import requests
import plotly.express as px

st.set_page_config(page_title="Conversor de Moedas", layout="centered")
st.title(" Conversor de Moedas")

API_KEY = "88c6d6124fb6f9ab5f376818"
API_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/"
moedas = ["USD", "BRL", "EUR", "JPY", "GBP", "ARS", "CAD", "AUD", "CHF", "CNY"]

valor = st.number_input("Valor a ser convertido:", min_value=0.0, step=0.01, format="%.2f")

col1, col2 = st.columns(2)

with col1:
    moeda_origem = st.selectbox("Moeda de origem:", moedas, index=0)
with col2:
    moeda_destino = st.selectbox("Moeda de destino:", moedas, index=1)
    
@st.cache_data(ttl=600)
def obter_taxa_atual(moeda_base):
    url = API_URL + moeda_base
    resposta = requests.get(url)
    return resposta.json()
   
if st.button("Converter"):
    with st.spinner("Convertendo..."):
        try:
            dados = obter_taxa_atual(moeda_origem)
            
            if "conversion_rates" not in dados:
                st.error("Erro ao obter dados da API. Verifique a chave de API e a URL.")
            
            else:
                taxa = dados["conversion_rates"][moeda_destino]
                convertido = valor * taxa
                st.metric(label=f"{moeda_origem} → {moeda_destino}", value=f"{convertido:.2f} {moeda_destino}")
            
        except Exception as e:
            st.error(f"Erro ao converter: {e}")
                