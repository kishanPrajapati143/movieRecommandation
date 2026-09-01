import streamlit as st
import pandas as pd
import pickle
import requests 

def fetch_poster(movie_id):
    response = requests.get('https://api.themoviedb.org/3/movie/{}?api_key=d59ef7cf74a7e27df900f96f7f72b8ca&language=en-US'.format(movie_id))
    data = response.json()
    return data['poster_path']    


def recommand(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommanded_movies = []

    for i in movies_list:
        movie_id = i[0] 
        recommanded_movies.append(movies.iloc[i[0]].title)
    return recommanded_movies

movies_dict = pickle.load(open('moviedict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

movies_dict = movies['title'].values

st.title("movie recommender system")

select_movie_name = st.selectbox('Select a movie', movies['title'].values)
if st.button("recommand"):
    recommandations = recommend(select_movie_name)
    for i in recommandations:
        st.write(i)


# import os

# import requests
# header=your_token

# def load_token():
#     token = os.getenv("TMDB_BEARER_TOKEN")
#     if token:
#         return token

#     env_path = os.path.join(os.path.dirname(__file__), ".env")
#     if os.path.exists(env_path):
#         with open(env_path, encoding="utf-8") as env_file:
#             for line in env_file:
#                 name, separator, value = line.partition("=")
#                 if separator and name.strip() in {"TMDB_BEARER_TOKEN", "header"}:
#                     return value.strip().strip('"\'')
#     return None


# def fetch_poster(tv_name):
#     """Return the TMDB poster URL for a TV show title."""
#     token = load_token()
#     if not token:
#         raise RuntimeError("Set the TMDB_BEARER_TOKEN environment variable first.")

#     response = requests.get(
#         "https://api.themoviedb.org/3/search/tv",
#         headers={"Authorization": f"Bearer {token}"},
#         params={"query": tv_name, "language": "en-US"},
#         timeout=10,
#     )
#     response.raise_for_status()

#     results = response.json().get("results", [])
#     if not results or not results[0].get("poster_path"):
#         return None

#     return f"https://image.tmdb.org/t/p/w500{results[0]['poster_path']}"

# poster_url = fetch_poster("Breaking Bad")
# print(poster_url)
