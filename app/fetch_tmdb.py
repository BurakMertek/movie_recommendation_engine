import os, csv, requests

TMDB_API_KEY = os.getenv("TMDB_API_KEY")
BASE = "https://api.themoviedb.org/3"

def fetch_movies(category="popular", pages=5):
    movies = []
    for page in range(1, pages+1):
        url = f"{BASE}/movie/{category}"
        r = requests.get(url, params={"api_key": TMDB_API_KEY, "language":"en-US", "page": page})
        if r.status_code != 200:
            continue
        for m in r.json().get("results", []):
            tmdb_id = m["id"]
            d = requests.get(f"{BASE}/movie/{tmdb_id}", params={"api_key": TMDB_API_KEY, "language":"en-US"}).json()
            c = requests.get(f"{BASE}/movie/{tmdb_id}/credits", params={"api_key": TMDB_API_KEY}).json()
            cast = [p["name"] for p in c.get("cast", [])[:5]] if "cast" in c else []
            director = next((p["name"] for p in c.get("crew", []) if p.get("job")=="Director"), "")
            movies.append({
                "tmdb_id": tmdb_id,
                "title": d.get("title",""),
                "overview": d.get("overview",""),
                "genres": " ".join([g["name"] for g in d.get("genres",[])]),
                "release_year": (d.get("release_date") or "")[:4],
                "cast": " ".join(cast),
                "director": director
            })
    return movies

def save_to_csv(movies, path="data/movies.csv"):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["tmdb_id","title","overview","genres","release_year","cast","director"])
        writer.writeheader()
        for m in movies:
            writer.writerow(m)
    print(f"Saved {len(movies)} movies to {path}")

if __name__ == "__main__":
    if not TMDB_API_KEY:
        raise RuntimeError("Set TMDB_API_KEY env var")
    movies = fetch_movies(category="popular", pages=10)  
    save_to_csv(movies)
