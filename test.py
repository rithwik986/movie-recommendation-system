import streamlit as st
import pickle
import requests

# Load data
movie = pickle.load(open('movies_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))
title_list = movie['title'].values

# CSS style for columns
COLUMN_STYLE = """
    <style>
        .movie-column {
            padding: 10px;
            text-align: center;
        }
        .movie-poster {
            max-width: 200px;
            height: auto;
        }
    </style>
"""

st.header("Movie Recommendation System")
select_val = st.selectbox("Select the Movie", title_list)

def fetch_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key=c7ec19ffdd3279641fb606d19ceb9bb1&language=en-US".format(movie_id)
    data = requests.get(url).json()
    poster_path = data['poster_path']
    full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
    return full_path

def overview(movie_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key=c7ec19ffdd3279641fb606d19ceb9bb1&language=en-US".format(movie_id)
    data = requests.get(url).json()
    overview = data['overview']
    return overview

def movies(title):
    index = movie[movie['title'] == title].index[0]
    movie_dis = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda vector: vector[1])
    movie_poster = []
    movie_overview = []
    for i in movie_dis[0:20]:
        movies_id = movie.iloc[i[0]].id
        movie_poster.append(fetch_poster(movies_id))
        movie_overview.append(overview(movies_id))
    return movie_poster, movie_overview

if st.button("Show Recommendation"):
    poster_fetch, overviews = movies(select_val)

    # Inject CSS styles
    st.markdown(COLUMN_STYLE, unsafe_allow_html=True)

    cols = st.columns(5)
    for i in range(20):
        with cols[i % 5]:
            st.markdown(
                f'<div class="movie-column"><img class="movie-poster" src="{poster_fetch[i]}"><br>{overviews[i]}</div>',
                unsafe_allow_html=True
            )
