import os
import requests
from dotenv import load_dotenv

from network_fix import force_ipv4
force_ipv4()

load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")
BASE_URL = "https://api.themoviedb.org/3"


def search_movie(title):
    url = f"{BASE_URL}/search/movie"
    params = {"api_key": API_KEY, "query": title}
    response = requests.get(url, params=params)
    response.raise_for_status()

    results = response.json().get("results", [])
    if not results:
        return None
    return results[0]

def get_similar_movies(movie_id, limit=10):
    url = f"{BASE_URL}/movie/{movie_id}/similar"
    params = {"api_key": API_KEY}
    response = requests.get(url, params=params)
    response.raise_for_status()

    results = response.json().get("results", [])
    return results[:limit]

def get_recommended_movies(movie_id, limit=10):
    url = f"{BASE_URL}/movie/{movie_id}/recommendations"
    params = {"api_key": API_KEY}
    response = requests.get(url, params=params)
    response.raise_for_status()

    results = response.json().get("results", [])
    return results[:limit]