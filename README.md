# 🎬 Movie Recommender System

A content-based movie recommendation system that helps users discover similar movies using NLP, Bag of Words, and cosine similarity. Built with Python, Scikit-learn, and Streamlit, the application recommends five movies based on a selected title and displays their posters using the TMDB API.

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-FF4B4B?logo=streamlit)](https://streamlit.io/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-F7931E?logo=scikitlearn)](https://scikit-learn.org/)

**[🚀 Try the Live App](https://movie-recommender-system-kmy4sv9pemdubi7wtkgzyi.streamlit.app/)**

## Overview

The application uses content-based filtering rather than user ratings or viewing history. It combines movie metadata into a single textual representation, converts that representation into numerical vectors, and ranks other movies using cosine similarity.

## Features

- Search and select a movie from a dropdown.
- Receive five similar movie recommendations.
- View recommended movie titles and posters.
- Retrieve posters from The Movie Database (TMDB) API.
- Use precomputed similarity scores for recommendation retrieval.
- Download the similarity matrix from Hugging Face Hub at runtime.
- Display a placeholder when a poster cannot be retrieved.

## Dataset

The training notebook uses two CSV files:

- `tmdb_5000_movies.csv`
- `tmdb_5000_credits.csv`

They are merged on the movie title. After removing missing values, the notebook produces **4,806 movie records**.

The following features are used:

| Feature | Description |
| --- | --- |
| Overview | Movie plot |
| Genres | Movie categories |
| Keywords | Associated keywords |
| Cast | Actor names |
| Crew | Director names |

## How It Works

### 1. Data preprocessing

- Merge movie and credit datasets.
- Remove rows with missing values.
- Parse structured metadata using `ast.literal_eval`.
- Extract director names and convert metadata into token lists.
- Remove spaces inside names and multi-word metadata entries.
- Combine overview, genres, keywords, cast, and directors into a single `tags` column.
- Convert tags to lowercase and apply Porter stemming.

### 2. Feature extraction

The processed tags are converted into numerical vectors using `CountVectorizer`:

```python
CountVectorizer(max_features=5000, stop_words='english')
```

This creates a **4,806 × 5,000** feature matrix using the Bag of Words representation.

### 3. Cosine similarity

The system calculates pairwise cosine similarity between movie vectors:

```
similarity(A, B) = (A · B) / (||A|| × ||B||)
```

This produces a **4,806 × 4,806** similarity matrix. A higher similarity score indicates greater similarity between the movie representations.

### 4. Recommendation

When a user selects a movie:

1. Find its index in the movie dataset.
2. Retrieve its precomputed similarity scores.
3. Sort movies in descending order of similarity.
4. Skip the selected movie and return the next five titles.
5. Fetch their posters using TMDB.

## Technology Stack

| Category | Technologies |
| --- | --- |
| Language | Python |
| Data processing | Pandas, NumPy |
| NLP | NLTK, Porter Stemmer |
| Machine learning | Scikit-learn |
| Web application | Streamlit |
| API | TMDB |
| Model storage | Pickle, Hugging Face Hub |

## Project Structure

```text
movie-recommender-system/
├── model/
│   └── movie_list.pkl
├── app.py
├── main.py
├── requirements.txt
├── setup.sh
├── testapi.py
└── .gitignore
```

The training notebook generates `movie_list.pkl` and `similarity.pkl`. The application loads the movie list locally and retrieves the similarity matrix from Hugging Face Hub.

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Dhruvgupta0908/movie-recommender-system.git
cd movie-recommender-system
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the TMDB API key

Store your TMDB API key in Streamlit secrets rather than committing it to GitHub.

Create `.streamlit/secrets.toml`:

```toml
TMDB_API_KEY = "your_api_key"
```

Update the API request in `app.py` to read the key using:

```python
st.secrets["TMDB_API_KEY"]
```

### 4. Start the application

```bash
streamlit run app.py
```

## Limitations and Future Improvements

- Evaluate recommendation quality using relevance judgments or metrics such as Precision@5.
- Add user ratings and collaborative filtering for personalized recommendations.
- Improve scalability by avoiding a full pairwise similarity matrix.
- Compare Bag of Words with TF-IDF or embedding-based representations.
- Improve handling of duplicate titles and similarity ties.
- Cache model loading and API responses to improve performance.

## Deployment

The application is deployed on Streamlit Community Cloud. The similarity matrix is hosted separately on Hugging Face Hub.

- [Live application](https://movie-recommender-system-kmy4sv9pemdubi7wtkgzyi.streamlit.app/)
- [GitHub repository](https://github.com/Dhruvgupta0908/movie-recommender-system)

---
