from pathlib import Path
from urllib.parse import quote

import pandas as pd
from flask import Flask, render_template, request
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "movies.csv"
REQUIRED_COLUMNS = {"title", "genre", "mood"}

app = Flask(__name__)

movies = pd.read_csv(DATA_PATH)
missing_columns = REQUIRED_COLUMNS.difference(movies.columns)
if missing_columns:
    raise ValueError(f"movies.csv is missing required columns: {', '.join(sorted(missing_columns))}")

movies = movies.dropna(subset=["title"]).copy()
movies["title"] = movies["title"].astype(str).str.strip()
movies["features"] = (
    movies["genre"].fillna("").astype(str) + " " +
    movies["mood"].fillna("").astype(str)
).str.strip()

vectorizer = CountVectorizer()
movie_matrix = vectorizer.fit_transform(movies["features"])


def recommend_movies(mood, description="", limit=5):
    """Return the most relevant movies for a selected mood and optional description."""
    mood = (mood or "").strip()
    description = (description or "").strip()
    if not mood:
        return []

    user_input = f"{mood} {description}".strip()
    user_vector = vectorizer.transform([user_input])
    scores = cosine_similarity(user_vector, movie_matrix).ravel()

    ranked_indices = scores.argsort()[::-1]
    recommendations = []
    seen_titles = set()

    for index in ranked_indices:
        score = float(scores[index])
        title = movies.iloc[index]["title"]

        # Do not show unrelated movies when the input has no matching features.
        if score <= 0:
            break
        if title in seen_titles:
            continue

        seen_titles.add(title)
        recommendations.append({
            "title": title,
            "score": round(score, 3),
            "link": f"https://www.imdb.com/find/?q={quote(title)}",
        })

        if len(recommendations) >= limit:
            break

    return recommendations


@app.route("/")
def start():
    return render_template("start.html")


@app.route("/recommend", methods=["GET", "POST"])
def recommend():
    recommendations = []
    error = None
    selected_mood = "Happy"
    description = ""

    if request.method == "POST":
        selected_mood = request.form.get("mood", "").strip()
        description = request.form.get("description", "").strip()

        if not selected_mood:
            error = "Please choose a mood before continuing."
        else:
            recommendations = recommend_movies(selected_mood, description)
            if not recommendations:
                error = "No close matches found. Try another mood or description."

    return render_template(
        "index.html",
        recommendations=recommendations,
        error=error,
        selected_mood=selected_mood,
        description=description,
    )


if __name__ == "__main__":
    app.run(debug=False)
