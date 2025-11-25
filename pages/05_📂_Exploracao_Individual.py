import streamlit as st
import pandas as pd
import plotly.express as px
from utils.carrega_dados import carregar_dados

st.set_page_config(page_title="Exploração Individual", page_icon="📂", layout="wide")

if "df" not in st.session_state:
    st.session_state.df = carregar_dados()

df = st.session_state.df

st.title("📂 Exploração Individual de Músicas")
st.markdown("Explore as características detalhadas de cada música e compare com o restante do dataset.")

st.subheader("Escolha uma música para explorar")

selected_track = st.selectbox("Selecione a música:", df["track_name"].unique())
song = df[df["track_name"] == selected_track].iloc[0]

st.subheader("Informações Gerais da Música")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Artista", song["artist_name"])

with col2:
    genres = ", ".join(song["artist_genres"]) if isinstance(song["artist_genres"], list) else song["artist_genres"]
    st.metric("Gênero(s)", genres)

with col3:
    st.metric("Popularidade", int(song["track_popularity"]))

st.markdown("### Perfil da Música (Radar Chart)")

radar_cols = {
    "Popularidade da Música": "track_popularity",
    "Popularidade do Artista": "artist_popularity",
    "Seguidores do Artista": "artist_followers",
    "Duração (minutos)": "track_duration_min"
}

radar_values = []
for label, col in radar_cols.items():
    min_val = df[col].min()
    max_val = df[col].max()
    norm_value = (song[col] - min_val) / (max_val - min_val)
    radar_values.append(norm_value)

radar_df = pd.DataFrame({
    "attribute": list(radar_cols.keys()),
    "value": radar_values
})

fig_radar = px.line_polar(
    radar_df,
    r="value",
    theta="attribute",
    line_close=True,
    markers=True,
    title="Perfil Normalizado da Música"
)

st.plotly_chart(fig_radar, use_container_width=True)

st.subheader("Comparação da Música com o Dataset")

colA, colB = st.columns(2)

with colA:
    fig_pop = px.box(df, y="track_popularity", points="all", title="Popularidade no contexto global")
    fig_pop.add_hline(y=song["track_popularity"], line_color="red")
    st.plotly_chart(fig_pop, use_container_width=True)

with colB:
    fig_scatter = px.scatter(
        df,
        x="track_duration_min",
        y="track_popularity",
        opacity=0.4,
        title="Duração da Música × Popularidade"
    )
    fig_scatter.add_scatter(
        x=[song["track_duration_min"]],
        y=[song["track_popularity"]],
        mode="markers",
        marker=dict(size=14, color="red"),
        name="Selecionada"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)
