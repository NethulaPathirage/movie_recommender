from collections import Counter

from tmdb_client import search_movie, get_similar_movies


def get_recommendations(liked_titles, top_n=10):
    liked_ids = set()
    all_similar = {}

    for title in liked_titles:
        movie = search_movie(title)
        if movie is None:
            print(f"Warning: couldn't find '{title}' on TMDB, skipping.")
            continue

        liked_ids.add(movie["id"])
        similar = get_similar_movies(movie["id"], limit=20)

        for s in similar:
            all_similar[s["id"]] = s

    appearance_counts = Counter()

    for title in liked_titles:
        movie = search_movie(title)
        if movie is None:
            continue
        similar = get_similar_movies(movie["id"], limit=20)
        for s in similar:
            appearance_counts[s["id"]] += 1

    for movie_id in liked_ids:
        appearance_counts.pop(movie_id, None)

    
    MIN_VOTE_COUNT = 50
    ranked_ids = sorted(
        (mid for mid in appearance_counts if all_similar[mid]["vote_count"] >= MIN_VOTE_COUNT),
        key=lambda mid: (appearance_counts[mid], all_similar[mid]["vote_average"]),
        reverse=True,
    )

    recommendations = []
    for mid in ranked_ids[:top_n]:
        movie = all_similar[mid]
        recommendations.append({
            "title": movie["title"],
            "score": appearance_counts[mid],
            "vote_average": movie["vote_average"],
            "release_date": movie.get("release_date", "Unknown"),
        })

    return recommendations