import argparse

from recommender import get_recommendations


def main():
    parser = argparse.ArgumentParser(
        description="Get movie recommendations based on films you already like."
    )
    parser.add_argument(
        "movies",
        nargs="+",
        help="One or more movie titles you like, e.g. main.py \"Inception\" \"The Dark Knight\"",
    )
    parser.add_argument(
        "--top", "-n",
        type=int,
        default=10,
        help="Number of recommendations to show (default: 10)",
    )
    args = parser.parse_args()

    print(f"Finding recommendations based on: {', '.join(args.movies)}\n")

    recommendations = get_recommendations(args.movies, top_n=args.top)

    if not recommendations:
        print("No recommendations found — check your movie titles and try again.")
        return

    print(f"{'Rank':<6}{'Title':<45}{'Score':<8}{'Rating':<8}")
    print("-" * 65)
    for i, rec in enumerate(recommendations, start=1):
        title = rec['title']
        if len(title) > 42:
            title = title[:39] + "..."
        print(f"{i:<6}{title:<45}{rec['score']:<8}{rec['vote_average']:<8}")


if __name__ == "__main__":
    main()