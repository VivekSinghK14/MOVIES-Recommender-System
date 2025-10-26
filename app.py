import streamlit as st
import pickle
import pandas as pd

st.set_page_config(page_title="Movie Recommender", layout="centered")

@st.cache_data
def load_data():
    movies = pd.read_csv("movies.csv")
    similar = pickle.load(open("similar.pkl", "rb"))
    return movies, similar

movies, similar = load_data()

st.title("Movie Recommender System")

movie_list = movies['title'].values
selected_movie = st.selectbox("Select a movie", movie_list)

def recommend(movie, top_n=5):
    idx = movies[movies['title'] == movie].index[0]
    distances = similar[idx]
    recommended = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:top_n+1]
    return [movies.iloc[i[0]].title for i in recommended]

if st.button("Recommend"):
    recs = recommend(selected_movie)
    st.subheader("You might like:")
    for r in recs:
        st.write("• " + r)