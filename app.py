import streamlit as st
import pickle
import pandas as pd

from poster_fetcher import fetch_poster

# Page config
st.set_page_config(
    page_title="CineMatch AI",
    page_icon="🎬",
    layout="wide"
)

# Load data
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Title
st.title("🎬 CineMatch AI")
st.markdown("### AI Powered Movie Recommendation System")

# Sidebar
st.sidebar.header("Search Filters")

# Genre search
search_movie = st.sidebar.text_input("Search Movie")

# Rating slider
user_rating = st.sidebar.slider(
    "Rate Movies",
    1,
    5,
    3
)

# Movie list
movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Select a movie",
    movie_list
)

# Recommendation function
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x:x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []
    similarity_scores = []

    for i in movies_list:

        movie_id = movies.iloc[i[0]].movie_id

        recommended_movies.append(
            movies.iloc[i[0]].title
        )

        recommended_posters.append(
            fetch_poster(movie_id)
        )

        similarity_scores.append(
            round(i[1] * 100, 2)
        )

    return recommended_movies, recommended_posters, similarity_scores

# Recommend button
if st.button("🎯 Recommend"):

    names, posters, scores = recommend(selected_movie)

    cols = st.columns(5)

    for idx, col in enumerate(cols):

        with col:

            st.image(posters[idx])

            st.subheader(names[idx])

            st.write(f"⭐ Match: {scores[idx]}%")

            st.progress(int(scores[idx]))

            st.write(f"👤 User Rating: {user_rating}/5")