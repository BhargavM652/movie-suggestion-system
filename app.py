import streamlit as st
import pandas as pd
import ast

# Load dataset
movies = pd.read_csv("tmdb_5000_movies.csv")

# Select required columns only
movies = movies[['title', 'genres', 'vote_average']]

# Convert genres text to list
def extract_genres(text):
    return [g['name'] for g in ast.literal_eval(text)]

movies['genres_list'] = movies['genres'].apply(extract_genres)

# UI
st.title("🎞️ Browser Movies by Genre & Rating")

# Genre dropdown
all_genres = sorted(
    set(genre for sublist in movies['genres_list'] for genre in sublist)
)

selected_genre = st.selectbox("🎭 Select Genre", all_genres)

# Rating slider
min_rating = st.slider(
    "⭐ Select Minimum Rating",
    min_value=0.0,
    max_value=10.0,
    step=0.5,
    value=7.0
)

# Show results
if st.button("Show Movies"):
    filtered_movies = movies[
        (movies['genres_list'].apply(lambda x: selected_genre in x)) &
        (movies['vote_average'] >= min_rating)
    ].sort_values(by='vote_average', ascending=False)

    if filtered_movies.empty:
        st.warning("No movies found for this selection.")
    else:
        for _, row in filtered_movies.head(15).iterrows():
            st.write(f"🎬 {row['title']}  | ⭐ {row['vote_average']}")
