# Movie Recommendation Engine 

I built this because I wanted something more useful than TMDB's own "similar movies" feature, which honestly gives pretty random results half the time. This tool lets you list a few movies you actually like, and it recommends things based on how much they overlap — so if three different favorites all point to the same recommendation, that one bubbles up to the top.

## What it does

You give it a handful of movie titles. It looks each one up on TMDB, pulls their recommendations, and then counts how often the same movie shows up across your list. A film that's recommended for two or three of your picks ranks higher than one that only came up once. It also filters out movies with barely any votes, since a "10/10" rating means a lot less when it's based on two people rating it than when it's based on ten thousand.

## Running it

You'll need a free TMDB API key — grab one at [themoviedb.org](https://www.themoviedb.org/settings/api), then create a `.env` file in the project folder with: TMDB_API_KEY=your_key_here


Then:

```bash
pip install -r requirements.txt
python main.py "Inception" "The Dark Knight" "Interstellar"
```

You can also control how many results come back:

```bash
python main.py "Inception" "Interstellar" --top 5
```

## The IPv6 bug

This one held me up for a while. Every single API call was failing with a connection reset during the SSL handshake, but the exact same URL worked completely fine when I opened it in my browser. That was the clue — if the browser can reach it and Python can't, it's not the API or my code, it's something about how Python is connecting.

Turned out my network has flaky IPv6, and browsers quietly fall back to IPv4 when that happens, but Python's `requests` library doesn't do that automatically. `network_fix.py` forces every connection to go over IPv4 instead, which fixed it immediately.

## Built with

Python, requests, python-dotenv, TMDB's API

---

Nethula Pathirage — Computer Science student, Aberystwyth University