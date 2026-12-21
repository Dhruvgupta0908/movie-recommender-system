import pickle
import streamlit as st
import requests
from huggingface_hub import hf_hub_download


import requests
import time

def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={'a8c649fee896a575700a2f2d3e390066'}&language=en-US"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        data = response.json()
        poster_path = data.get('poster_path')

        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"

        return "https://placehold.co/500x750?text=Poster+Not+Available"

    except requests.RequestException as e:
        print(f"Poster fetch failed for {movie_id}: {e}")
        return "https://placehold.co/500x750?text=Poster+Not+Available"




    api_key = "a8c649fee896a575700a2f2d3e390066"

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    for attempt in range(3):

        try:
            response = requests.get(
                url,
                params={"api_key": api_key},
                timeout=20
            )

            response.raise_for_status()

            data = response.json()

            poster_path = data.get('poster_path')

            if poster_path:
                return "https://image.tmdb.org/t/p/w500/" + poster_path

            return None

        except requests.exceptions.RequestException as e:

            print(f"Attempt {attempt + 1} failed: {e}")

            time.sleep(2)

    return None


def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:6]:
        # fetch the movie poster
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names,recommended_movie_posters


st.header('Movie Recommender System')
# Load movie dataset from local folder
movies = pickle.load(open('model/movie_list.pkl', 'rb'))

# Download similarity model from Hugging Face
similarity_path = hf_hub_download(
    repo_id="dhruv9654/Movie-Recommendation-System",
    filename="similarity.pkl"
)

similarity = pickle.load(open(similarity_path, 'rb'))
movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    recommended_movie_names,recommended_movie_posters = recommend(selected_movie)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0])
    with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1])

    with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2])
    with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3])
    with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4])




