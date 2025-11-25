import streamlit as st
from utils.carrega_dados import carregar_dados

st.set_page_config(
    page_title="Spotify Global Music Dataset",
    page_icon="🎵",
    layout="wide"
)

st.title("Spotify Global Music Dataset: Análise e Tendências Globais")

df = carregar_dados()

st.session_state.df = df

st.markdown(f"""
Bem-vindo(a) ao dashboard interativo do **Spotify Global Music Dataset**!  
Aqui você pode explorar mais de 400k músicas do Spotify, analisando padrões, tendências,
e informações gerais sobre faixas, artistas e álbuns ao redor do mundo.

---

### Objetivo do Dashboard
Permitir a análise de:

- **Popularidade das músicas e artistas**
- **Tendências ao longo dos anos**
- **Distribuição de características gerais das músicas**
- **Informações detalhadas de artistas, álbuns e faixas**
- **Comparações entre métricas reais do dataset (popularidade, seguidores, duração, etc.)**

---

### Como Navegar Entre as Seções

Use o menu lateral (à esquerda) para acessar as páginas:

- **📊 Visão Geral**
- **🎧 Características das Músicas**
- **🔥 Popularidade & Tendências**
- **📂 Exploração Individual**

---

### Estrutura do Dataset

Este conjunto de dados contém:

- **Linhas:** `{df.shape[0]}`  
- **Colunas:** `{df.shape[1]}` 

---

Aproveite a exploração!  
""")

st.header("Visualização Inicial dos Dados")
st.dataframe(df.head())
