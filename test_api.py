from tmdb_client import search_movie, get_similar_movies

movie = search_movie("Inception")
print(f"Found: {movie['title']} (ID: {movie['id']})")

similar = get_similar_movies(movie["id"])
print("\nSimilar movies:")
for m in similar:
    print(f"  - {m['title']}")