from recommender import get_recommendations

recs = get_recommendations(["The Dark Knight", "Batman Begins", "The Dark Knight Rises"])
for r in recs:
    print(f"{r['title']} — score: {r['score']}, rating: {r['vote_average']}")