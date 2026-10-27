# AI Movie Recommendation System

A Flask web application that recommends movies based on a user's selected mood and optional description.

## Overview

The application uses a small movie dataset stored in `movies.csv`. It combines each movie's genre and mood-related text, converts that text into numerical features with Scikit-learn's `CountVectorizer`, and ranks movies using cosine similarity. The app returns up to five recommendations with links to search for each title on IMDb.

## Features

- Mood-based movie recommendations
- Optional text input to describe what the user wants to watch
- Content-based similarity scoring using Scikit-learn
- IMDb search links for recommended titles
- Flask web interface with HTML templates

## Tech Stack

- Python
- Flask
- Pandas
- Scikit-learn
- HTML templates
- CSV dataset

## Project Structure

```text
ai.movie/
├── app.py
├── movies.csv
├── requirements.txt
└── templates/
    ├── start.html
    └── index.html
```

## Run Locally

### 1. Clone this repository

```bash
git clone https://github.com/SaraMAlshaye/ai.movie.git
cd ai.movie
```

### 2. Create and activate a virtual environment (recommended)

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

### 4. Start the application

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## How Recommendations Work

1. The app reads movie records from `movies.csv`.
2. It combines the genre and mood fields into a text feature for each movie.
3. `CountVectorizer` converts those features into numerical vectors.
4. Cosine similarity is used to rank the movies against the user's input.
5. The app displays up to five movie titles with IMDb search links.

## Current Scope and Possible Improvements

This repository is an early-stage project. Potential next steps include expanding and validating the dataset, improving how free-text descriptions affect ranking, adding movie posters and metadata, validating user input, writing automated tests, and deploying the app.

## Attribution

This repository is a fork of the original project by [saaraaldayel](https://github.com/saaraaldayel/ai.movie). The fork relationship preserves the connection to the original work. Any additional changes made in this repository should be documented clearly.

