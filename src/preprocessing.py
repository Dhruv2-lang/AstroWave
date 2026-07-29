import pandas as pd
from sklearn.preprocessing import StandardScaler
import joblib
import os

# Load dataset
df = pd.read_csv("data/Spotify.csv")

# Remove duplicate songs
df = df.drop_duplicates(subset=["track_name", "artists"])

# Remove rows with missing values
df = df.dropna()

# Audio features used for recommendation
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

# Scale the features
scaler = StandardScaler()
df[FEATURE_COLUMNS] = scaler.fit_transform(df[FEATURE_COLUMNS])

# Save processed dataset
df.to_csv("data/processed_spotify.csv", index=False)

# Save scaler
os.makedirs("models", exist_ok=True)
joblib.dump(scaler, "models/scaler.pkl")

print("=====================================")
print("AstroWave Preprocessing Complete")
print("=====================================")
print(f"Songs: {len(df)}")
print(f"Features: {len(FEATURE_COLUMNS)}")
print("Processed dataset saved to data/processed_spotify.csv")
print("Scaler saved to models/scaler.pkl")