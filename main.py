import pickle
import streamlit as st
import requests

# Page Config
st.set_page_config(
    page_title="Movie Recommendation System",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

h1 {
    text-align: center;
    color: white;
}

.stButton>button {
    width: 100%;
    border-radius: 10px;
    height: 3em;
    font-size: 18px;
}

img {
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)


# Fetch Movie Poster
def movie_poster(movie_id):

    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=c7ec19ffdd3279641fb606d19ceb9bb1&language=en-US"

        response = requests.get(url, timeout=10)

        data = response.json()

        poster_path = data.get('poster_path')

        if poster_path:
            full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
            return full_path

        else:
            return "https://via.placeholder.com/300x450?text=No+Image"

    except:
        return "https://via.placeholder.com/300x450?text=Error"


# Load Data
movies_data = pickle.load(open("movies_list.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

title_list = movies_data['title'].values


# Title
st.title("🎬 Movie Recommendation System")


# Dropdown
select_val = st.selectbox(
    "Select the Movie",
    title_list
)


# Recommendation Function
def recommend_movies(movie_title):

    index = movies_data[movies_data['title'] == movie_title].index[0]

    movies_dis = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda vector: vector[1]
    )

    recommended_movie = []
    recommended_poster = []

    # Skip same movie
    for i in movies_dis[1:21]:

        movie_id = movies_data.iloc[i[0]].id

        recommended_movie.append(
            movies_data.iloc[i[0]].title
        )

        recommended_poster.append(
            movie_poster(movie_id)
        )

    return recommended_movie, recommended_poster


# Button
if st.button("Show Recommendation"):

    movie_name, movie_poster_list = recommend_movies(select_val)

    # Display Movies in 4 Rows
    for i in range(0, 20, 5):

        cols = st.columns(5)

        for j in range(5):

            with cols[j]:

                st.image(movie_poster_list[i + j])

                st.caption(movie_name[i + j])