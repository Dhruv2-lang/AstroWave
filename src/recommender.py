import pandas as pd
from sklearn.neighbors import NearestNeighbors

# Load processed dataset
df = pd.read_csv("data/processed_spotify.csv")

# Audio features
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

print("Loading recommendation model...")

# Train KNN model
model = NearestNeighbors(
    metric="cosine",
    algorithm="brute",
    n_neighbors=11,
)

model.fit(df[FEATURE_COLUMNS])

print("Model ready!\n")

while True:
    song = input("Enter song name (or 'exit'): ")

    if song.lower() == "exit":
        break

    matches = df[
        df["track_name"].str.lower() == song.lower()
    ]

    if matches.empty:
        print("Song not found.\n")
        continue

    idx = matches.index[0]

    distances, indices = model.kneighbors(
        [df.loc[idx, FEATURE_COLUMNS]]
    )

    print("\nRecommended Songs\n")

    for i in range(1, len(indices[0])):
        row = df.iloc[indices[0][i]]

        similarity = (1 - distances[0][i]) * 100

        print(
            f"{i}. {row['track_name']} - {row['artists']} ({similarity:.2f}% match)"
        )

    print()