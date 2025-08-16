import pandas as pd, numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class MovieRecommender:
    def __init__(self, csv_path="data/movie_dataset.csv"):
        self.df = pd.read_csv(csv_path)
        for col in ["overview","genres","cast","director"]:
            self.df[col] = self.df[col].fillna("")
        self.df["combined"] = (
            self.df["overview"] + " " +
            self.df["genres"] + " " +
            self.df["cast"] + " " +
            self.df["director"]
        )
        cv = CountVectorizer(stop_words="english", max_features=50000)
        count_matrix = cv.fit_transform(self.df["combined"])
        self.cos_sim = cosine_similarity(count_matrix)
        self.title_to_index = {t.lower(): i for i, t in enumerate(self.df["title"])}

    def recommend(self, title, k=10):
        idx = self.title_to_index.get(title.lower())
        if idx is None: return []
        scores = list(enumerate(self.cos_sim[idx]))
        scores = sorted(scores, key=lambda x: x[1], reverse=True)
        scores = [s for s in scores if s[0] != idx][:k]
        return [(self.df.iloc[i]["title"], float(round(s,3))) for i,s in scores]
