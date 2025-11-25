import streamlit as st
import pandas as pd
import plotly.express as px
from utils.carrega_dados import carregar_dados

st.set_page_config(layout="wide", page_title="Popularidade & Tendências", page_icon="🔥")

st.title("🔥 Popularidade & Tendências no Spotify")
st.markdown("""
Explore a popularidade das músicas ao longo dos anos, artistas, álbuns e gêneros.
Use os filtros para analisar tendências por ano, gênero ou artista.
""")

df = carregar_dados()
df = df.dropna(subset=["track_popularity"])
df["year"] = df["year"].astype(int)

st.sidebar.header("Filtros")
selected_year = st.sidebar.slider("Ano de lançamento", int(df['year'].min()), int(df['year'].max()), (2015, 2025))
selected_genre = st.sidebar.multiselect("Gêneros", df['artist_genres'].explode().unique(), default=None)
selected_artist = st.sidebar.text_input("Filtrar por artista")

filtered_df = df[(df['year'] >= selected_year[0]) & (df['year'] <= selected_year[1])]
if selected_genre:
    filtered_df = filtered_df[filtered_df['artist_genres'].apply(lambda x: any(g in x for g in selected_genre))]
if selected_artist:
    filtered_df = filtered_df[filtered_df['artist_name'].str.contains(selected_artist, case=False, na=False)]

st.header("Indicadores Gerais de Popularidade")
col1, col2, col3 = st.columns(3)
col1.metric("Popularidade Média", round(filtered_df["track_popularity"].mean(), 2))
col2.metric("Popularidade Máxima", filtered_df["track_popularity"].max())
col3.metric("Popularidade Mínima", filtered_df["track_popularity"].min())

st.markdown("---")

st.subheader("Evolução da Popularidade Média por Ano")
pop_year = filtered_df.groupby("year")['track_popularity'].mean().reset_index()

fig1 = px.line(
    pop_year,
    x="year",
    y="track_popularity",
    markers=True,
    title="Evolução da popularidade média das músicas",
    labels={"year": "Ano", "track_popularity": "Popularidade Média"}
)
st.plotly_chart(fig1, use_container_width=True)

st.subheader("Top 20 Artistas por Popularidade Média")
top_artists = filtered_df.groupby("artist_name")['track_popularity'].mean().reset_index().sort_values(
    by="track_popularity", ascending=False).head(20)

fig2 = px.bar(
    top_artists,
    x="track_popularity",
    y="artist_name",
    orientation="h",
    text="track_popularity",
    title="Top 20 artistas por popularidade média",
    labels={"track_popularity": "Popularidade Média", "artist_name": "Artista"}
)
fig2.update_traces(texttemplate='%{text:.2f}', textposition='outside')
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Top 20 Músicas Mais Populares")
top_tracks = filtered_df[["track_name", "artist_name", "track_popularity"]].sort_values(
    by="track_popularity", ascending=False).head(20)
st.dataframe(top_tracks, use_container_width=True, height=450)

st.subheader("Distribuição da Popularidade das Músicas")
fig3 = px.histogram(
    filtered_df,
    x="track_popularity",
    nbins=40,
    title="Distribuição da popularidade",
    labels={"track_popularity": "Popularidade"},
)
st.plotly_chart(fig3, use_container_width=True)

st.subheader("Popularidade por Tipo de Álbum")
album_pop = filtered_df.groupby("album_type")['track_popularity'].mean().reset_index().sort_values(
    by="track_popularity", ascending=False)

fig4 = px.bar(
    album_pop,
    x="album_type",
    y="track_popularity",
    text="track_popularity",
    title="Popularidade média por tipo de álbum",
    labels={"album_type": "Tipo de Álbum", "track_popularity": "Popularidade Média"}
)
fig4.update_traces(texttemplate='%{text:.2f}', textposition='outside')
st.plotly_chart(fig4, use_container_width=True)

st.subheader("🎶 Popularidade Média por Gênero")
genre_pop = filtered_df.explode("artist_genres").groupby("artist_genres")['track_popularity'].mean().reset_index()
genre_pop = genre_pop.sort_values(by="track_popularity", ascending=False).head(20)

fig5 = px.bar(
    genre_pop,
    x="track_popularity",
    y="artist_genres",
    orientation="h",
    text="track_popularity",
    title="Top 20 gêneros por popularidade média",
    labels={"track_popularity": "Popularidade Média", "artist_genres": "Gênero"}
)
fig5.update_traces(texttemplate='%{text:.2f}', textposition='outside')
st.plotly_chart(fig5, use_container_width=True)
