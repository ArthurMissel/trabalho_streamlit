import streamlit as st
import pandas as pd
import plotly.express as px
from utils.carrega_dados import carregar_dados

st.set_page_config(page_title="Visão Geral", layout="wide")

st.title("📊 Visão Geral do Spotify")
st.markdown("""
Panorama geral do dataset de músicas globais do Spotify.
Use os filtros para explorar tendências por ano, gênero ou artista.
""")

# ===== CARREGAR DADOS =====
df = carregar_dados()

# ===== FILTROS =====
st.sidebar.header("Filtros")
selected_year = st.sidebar.slider(
    "Ano de lançamento", 
    int(df['year'].min()), 
    int(df['year'].max()), 
    (2015, 2025)
)
selected_genre = st.sidebar.multiselect(
    "Gêneros", 
    df['artist_genres'].explode().unique(), 
    default=None
)
selected_artist = st.sidebar.text_input("Filtrar por artista")

filtered_df = df[(df['year'] >= selected_year[0]) & (df['year'] <= selected_year[1])]
if selected_genre:
    filtered_df = filtered_df[filtered_df['artist_genres'].apply(lambda x: any(g in x for g in selected_genre))]
if selected_artist:
    filtered_df = filtered_df[filtered_df['artist_name'].str.contains(selected_artist, case=False, na=False)]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total de músicas", filtered_df.shape[0])
col2.metric("Artistas únicos", filtered_df['artist_name'].nunique())
col3.metric("Álbuns únicos", filtered_df['album_name'].nunique())
col4.metric("Anos no dataset", filtered_df['year'].nunique())

st.markdown("---")

st.subheader("Popularidade média por ano")
pop_year = filtered_df.groupby("year")['track_popularity'].mean().reset_index()
fig1 = px.line(
    pop_year, x="year", y="track_popularity",
    markers=True, title="Evolução da popularidade média das músicas"
)
st.plotly_chart(fig1, use_container_width=True)

st.subheader("Top 10 artistas por número de músicas")
top_artists = (
    filtered_df.groupby("artist_name")['track_id']
    .count()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
    .rename(columns={'track_id': 'total_tracks'})
)
fig2 = px.bar(
    top_artists, x="artist_name", y="total_tracks",
    text="total_tracks", title="Top 10 artistas por número de músicas"
)
fig2.update_traces(textposition="outside")
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Distribuição dos gêneros musicais")
genre_counts = filtered_df['artist_genres'].explode().value_counts().reset_index()
genre_counts.columns = ['genre', 'count']
fig3 = px.treemap(
    genre_counts, path=['genre'], values='count',
    title="Distribuição dos gêneros"
)
st.plotly_chart(fig3, use_container_width=True)
