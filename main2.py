import pickle 
import streamlit as st
import pandas as pd
import requests 

# Function to fetch movie details
def details_movies(movie_id):
    url1 = "https://api.themoviedb.org/3/account/20916035"
    headers = {
        "accept": "application/json",
        "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiIxMmU5NGEzMjBjMmFhOTU5Yjg0ZGRkMDU2ODEwNDAzYyIsInN1YiI6IjY1OWZkNmM4YzE0ZmVlMDEyZDZkN2ExNSIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.SyF65ZRB2Cq8fhE_Osc01SZBqtBWKHZ4dux0w8cY0JE"
    }
    data = requests.get(url1,headers)
    final_data = data.json()
    return final_data

# Function to fetch movie poster
def movie_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key=c7ec19ffdd3279641fb606d19ceb9bb1&language=en-US".format(movie_id)
    data = requests.get(url)
    data = data.json()
    poster_path = data['poster_path']
    full_path = "https://image.tmdb.org/t/p/w500/"+poster_path
    return full_path

# Load movies data and similarity matrix
movies_data = pickle.load(open("movies_list.pkl","rb"))
similarity = pickle.load(open("similarity.pkl","rb"))
title_list = movies_data['title'].values

# Streamlit UI
st.header("Movie Recommendation System")
select_val = st.selectbox("Select the Movie", title_list)

# Function to recommend movies
def recommend_movies(movies_title):
    index = movies_data[movies_data['title'] == movies_title].index[0]
    movies_dis = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda vector:vector[1])
    recommended_movie = []
    movies_poster = []
    for i in movies_dis[0:20]:
        movies_id = movies_data.iloc[i[0]].id
        recommended_movie.append(movies_data.iloc[i[0]].title)
        movies_poster.append(movie_poster(movies_id))
    return recommended_movie, movies_poster

if st.button("Show Recommendation"):
    movie_name, movie_poster = recommend_movies(select_val)
    for i in range(0, 20, 5):
        cols = st.columns(5)
        for j in range(i, i + 5):
            with cols[j - i]:
                st.image(movie_poster[j])
                st.text(movie_name[j])
                st.button("Show Details")
                # Add functionality for showing details when button is clicked
