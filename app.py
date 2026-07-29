import streamlit as st
import pandas as pd
from sklearn.neighbors import NearestNeighbors

# -------------------- PAGE CONFIG -------------------- #
st.set_page_config(
    page_title="🌌 AstroWave",
    page_icon="🌌",
    layout="wide"
)

# -------------------- LOAD DATA -------------------- #
@st.cache_data
def load_data():
    return pd.read_csv("data/processed_spotify.csv")

df = load_data()

FEATURE_COLUMNS = [
    "danceability",
    "energy",
    "loudness",
    "speechiness",
    "acousticness",
    "instrumentalness",
    "liveness",
    "valence",
    "tempo",
    "popularity",
]

# -------------------- LOAD MODEL -------------------- #
@st.cache_resource
def load_model(data):
    model = NearestNeighbors(
        metric="cosine",
        algorithm="brute",
        n_neighbors=11
    )
    model.fit(data[FEATURE_COLUMNS])
    return model

model = load_model(df)

# -------------------- SIDEBAR -------------------- #
st.sidebar.title("🌌 AstroWave")

st.sidebar.markdown("### Dataset")

st.sidebar.write(f"🎵 Songs: **{len(df):,}**")
st.sidebar.write(f"🎤 Artists: **{df['artists'].nunique():,}**")
st.sidebar.write(f"🎼 Genres: **{df['track_genre'].nunique()}**")

# -------------------- HEADER -------------------- #
st.title("🌌 AstroWave")
st.markdown("### AI-Powered Music Recommendation System")

st.write(
    "Discover songs with similar audio characteristics using "
    "Machine Learning and Spotify audio features."
)

# -------------------- SONG SELECTOR -------------------- #
song = st.selectbox(
    "🎵 Choose a song",
    sorted(df["track_name"].unique())
)

num_recommendations = st.slider(
    "Number of recommendations",
    min_value=5,
    max_value=20,
    value=10
)

# -------------------- RECOMMEND BUTTON -------------------- #
if st.button("🚀 Recommend Songs", use_container_width=True):

    matches = df[df["track_name"] == song]

    if matches.empty:
        st.error("Song not found.")
    else:

        idx = matches.index[0]

        distances, indices = model.kneighbors(
            [df.loc[idx, FEATURE_COLUMNS]],
            n_neighbors=num_recommendations + 1
        )

        st.success(f"Recommendations based on **{song}**")

        for i in range(1, len(indices[0])):

            row = df.iloc[indices[0][i]]

            similarity = (1 - distances[0][i]) * 100

            with st.container():

                st.markdown("---")

                col1, col2 = st.columns([5, 1])

                with col1:

                    st.subheader(row["track_name"])

                    st.write(f"🎤 **Artist:** {row['artists']}")
                    st.write(f"🎼 **Genre:** {row['track_genre']}")

                with col2:

                    st.metric(
                        label="Match",
                        value=f"{similarity:.1f}%"
                    )