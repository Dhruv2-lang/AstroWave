# 🌌 AstroWave

> **AI-Powered Music Recommendation System using Machine Learning and Streamlit**

AstroWave is a machine learning-based music recommendation system that suggests songs with similar audio characteristics using Spotify's audio features. Built with Python, Streamlit, and Scikit-learn, AstroWave demonstrates how machine learning can power personalized music discovery through content-based filtering.

---

## 🚀 Features

- 🎵 AI-powered music recommendations
- 🤖 Content-based recommendation using K-Nearest Neighbors (KNN)
- 📊 Spotify audio feature analysis
- 🎧 Song similarity based on audio characteristics
- 📈 Recommendation confidence (similarity score)
- 🎨 Interactive Streamlit web interface
- ⚡ Fast recommendation generation using cosine similarity
- 📂 Clean and modular project structure

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas |
| Web Framework | Streamlit |
| Model | K-Nearest Neighbors (KNN) |
| Similarity Metric | Cosine Similarity |
| Dataset | Spotify Tracks Dataset |

---

## 📂 Project Structure

```text
AstroWave/
│
├── app.py                     # Streamlit Application
├── README.md
├── requirements.txt
├── .gitignore
│
├── assets/                    # Images and static assets
├── data/
│   ├── Spotify.csv
│   └── processed_spotify.csv
│
├── models/
│   └── scaler.pkl
│
├── notebooks/
│
├── screenshots/
│
└── src/
    ├── config.py
    ├── preprocessing.py
    ├── recommender.py
    ├── utils.py
    └── visualizations.py
```

---

## 📊 Dataset

The project uses a Spotify Tracks Dataset containing thousands of songs with their corresponding audio features.

Some of the features include:

- Danceability
- Energy
- Loudness
- Speechiness
- Acousticness
- Instrumentalness
- Liveness
- Valence
- Tempo
- Popularity

These features are scaled before training the recommendation model.

---

## 🤖 Machine Learning Pipeline

1. Load Spotify dataset
2. Data preprocessing
3. Remove missing values
4. Remove duplicates
5. Feature scaling using StandardScaler
6. Train K-Nearest Neighbors model
7. Compute cosine similarity
8. Recommend similar songs

---

## 🎵 Recommendation Algorithm

AstroWave uses **Content-Based Filtering**.

Instead of recommending songs based on user history, it compares the audio characteristics of songs using:

- Danceability
- Energy
- Loudness
- Tempo
- Popularity
- Acousticness
- Speechiness
- Instrumentalness
- Liveness
- Valence

Nearest songs are found using the **K-Nearest Neighbors (KNN)** algorithm with **Cosine Similarity**.

---

## 💻 Installation

Clone the repository

```bash
git clone https://github.com/Dhruv2-lang/AstroWave.git
```

Move into the project directory

```bash
cd AstroWave
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### macOS / Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📸 Screenshots

> Screenshots will be added as the project evolves.

---

## 🔮 Upcoming Features

- 🎨 Spotify-inspired UI
- 🌙 Travis Scott-inspired dark theme
- 📈 Interactive analytics dashboard
- 📊 Audio feature visualizations
- 🎯 Genre filtering
- 🎤 Artist filtering
- ❤️ Favourite songs
- 📥 Export recommendations to CSV
- 🖼️ Album artwork support
- 📱 Responsive interface
- 🎵 Mood-based recommendations
- 🔥 Trending songs section

---

## 📚 Learning Outcomes

This project demonstrates:

- Machine Learning
- Recommendation Systems
- Feature Engineering
- Data Preprocessing
- Cosine Similarity
- K-Nearest Neighbors
- Streamlit Application Development
- Data Visualization
- Python Project Organization

---

## 👨‍💻 Author

**Dhruv Singh**

GitHub: https://github.com/Dhruv2-lang

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.

It helps support the project and motivates future development.

---

