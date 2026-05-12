from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from urllib.parse import quote

app = Flask(__name__)

movies = pd.read_csv("movies.csv")
movies["features"] = movies["genre"] + " " + movies["mood"]

vectorizer = CountVectorizer()
movie_matrix = vectorizer.fit_transform(movies["features"])

def recommend_movies(mood, description=""):
    user_input = mood + " " + description
    user_vector = vectorizer.transform([user_input])
    scores = cosine_similarity(user_vector, movie_matrix)
    best_indices = scores[0].argsort()[-5:][::-1]

    recommendations = []
    for i in best_indices:
        title = movies.iloc[i]["title"]
        recommendations.append({
            "title": title,
            "link": "https://www.imdb.com/find/?q=" + quote(title)
        })

    return recommendations

@app.route("/")
def start():
    return render_template("start.html")

@app.route("/recommend", methods=["GET", "POST"])
def recommend():
    recommendations = []

    if request.method == "POST":
        mood = request.form["mood"]
        description = request.form.get("description", "")
        recommendations = recommend_movies(mood, description)

    return render_template("index.html", recommendations=recommendations)

if __name__ == "__main__":
    app.run(debug=True)