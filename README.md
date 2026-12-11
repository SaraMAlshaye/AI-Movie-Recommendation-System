# AI Movie Recommendation System

A small Flask web application that suggests movies based on a selected mood and an optional text description.

> **Project note:** This repository is a fork of the original project by [saaraaldayel](https://github.com/saaraaldayel/ai.movie). The fork keeps that relationship visible. Changes made in this repository are documented in its commit history.

## What it does

- Lets the user choose a mood: Happy, Sad, Dark, Emotional, Exciting, or Funny.
- Accepts an optional description of the type of movie the user wants.
- Uses **CountVectorizer** to turn movie genre and mood text into numerical features.
- Uses **cosine similarity** to rank matching movies.
- Shows up to five relevant results with IMDb search links.
- Displays a helpful message when no close match is found.

## How it works

1. The application loads movie information from `movies.csv`.
2. It combines each movie's genre and mood into a text feature.
3. Scikit-learn's `CountVectorizer` creates a numerical representation of those features.
4. The user's selected mood and optional description are transformed using the same vectorizer.
5. Cosine similarity ranks the movies, and the application displays the closest matches.

The recommendation logic is content-based. It does not use a trained machine-learning model or learn from user ratings.

## Tech stack

- Python
- Flask
- Pandas
- Scikit-learn
- HTML and CSS
- CSV

## Project structure

```text
ai.movie/
├── app.py
├── movies.csv
├── requirements.txt
├── .gitignore
└── templates/
    ├── start.html
    └── index.html
```

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/SaraMAlshaye/ai.movie.git
cd ai.movie
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Current limitations

- The sample dataset contains 20 movies, so recommendations are limited by the available records.
- Matching is based on the genre and mood text in the CSV file.
- The optional description can improve text matching, but the system does not understand natural language semantically.
- IMDb links open a title search; the application does not fetch movie details from IMDb.

## Possible future improvements

- Expand and validate the movie dataset.
- Add movie posters and additional metadata.
- Add automated tests and deploy the application.
- Explore richer text representations for more flexible recommendations.
