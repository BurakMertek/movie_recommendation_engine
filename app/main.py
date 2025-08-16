from fastapi import FastAPI, HTTPException
from app.recommender import MovieRecommender

app = FastAPI(title="Movie Recommendation Engine")
rec = MovieRecommender("data/movie_dataset.csv")

@app.get("/")
def root():
    return {"msg": "Movie Recommendation Engine is live!"}

@app.get("/recommend")
def recommend(title: str, k: int = 10):
    recs = rec.recommend(title, k)
    if not recs:
        raise HTTPException(status_code=404, detail="Movie not found")
    return {"title": title, "recommendations": recs}
