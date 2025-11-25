import streamlit as st
import plotly.express as px
import pandas as pd

st.set_page_config(page_title="Características", page_icon="🎧", layout="wide")
st.title("🎧 Características das Músicas")
st.markdown("""
Explore detalhadamente as características das músicas do dataset.
Comparações, distribuições e gráficos interativos ajudam a entender padrões e tendências.
""")

df = st.session_state.df 

st.sidebar.header("Filtros avançados")
selected_year = st.sidebar.slider("Ano de lançamento", int(df['year'].min()), int(df['year'].max()), (2015, 2025))
selected_genre = st.sidebar.multiselect("Gêneros", df['artist_genres'].explode().unique(), default=None)
selected_artist = st.sidebar.text_input("Filtrar por artista")

filtered_df = df[(df['year'] >= selected_year[0]) & (df['year'] <= selected_year[1])]
if selected_genre:
    filtered_df = filtered_df[filtered_df['artist_genres'].apply(lambda x: any(g in x for g in selected_genre))]
if selected_artist:
    filtered_df = filtered_df[filtered_df['artist_name'].str.contains(selected_artist, case=False, na=False)]

st.markdown("## Distribuição de características")
col1, col2, col3 = st.columns(3)
with col1:
    fig = px.histogram(filtered_df, x="track_popularity", nbins=40, title="Popularidade das músicas")
    st.plotly_chart(fig, use_container_width=True)
with col2:
    fig = px.histogram(filtered_df, x="artist_popularity", nbins=40, title="Popularidade dos artistas")
    st.plotly_chart(fig, use_container_width=True)
with col3:
    fig = px.histogram(filtered_df, x="track_duration_min", nbins=40, title="Duração das músicas (min)")
    st.plotly_chart(fig, use_container_width=True)

st.markdown("## Comparação entre atributos")
attribute_x = st.selectbox("Escolha o eixo X:", ["track_popularity", "artist_popularity", "track_duration_min"], index=0)
attribute_y = st.selectbox("Escolha o eixo Y:", ["artist_popularity", "track_popularity", "track_duration_min"], index=1)
color_by = st.selectbox("Colorir por:", ["artist_name", "year"], index=1)

fig = px.scatter(
    filtered_df, x=attribute_x, y=attribute_y, color=color_by,
    hover_data=['track_name', 'artist_name', 'album_name', 'year'],
    opacity=0.7, title=f"{attribute_y} vs {attribute_x} colorido por {color_by}"
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("## Popularidade média por artista")
mean_df = filtered_df.groupby("artist_name")[["track_popularity"]].mean().reset_index()
top_artists = mean_df.sort_values(by="track_popularity", ascending=False).head(20)
fig = px.bar(
    top_artists, x="artist_name", y="track_popularity",
    text="track_popularity", title="Top 20 artistas por popularidade média das músicas"
)
fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
st.plotly_chart(fig, use_container_width=True)


