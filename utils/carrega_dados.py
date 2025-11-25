import pandas as pd
import streamlit as st

@st.cache_data
def carregar_dados():
    df = pd.read_csv('./dataset/spotify_data_clean.csv')

    df['album_release_date'] = pd.to_datetime(df['album_release_date'], errors='coerce')

    df['year'] = df['album_release_date'].dt.year

    return df
