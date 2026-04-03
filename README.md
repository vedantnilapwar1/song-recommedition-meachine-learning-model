# song-recommedition-meachine-learning-model

# What does the project entail?

A song recommendation system that will take the name of the song and will generate the top 10 similar songs based on machine learning technique cosine similarity. In case the song is not available in the database, the program automatically uses Last.fm API which means that it supports practically any song in the world.

# What is the unique feature of this project compared to other ordinary ML projects?

1. Two Sources Recommendations Engine
Most projects made by beginner ML enthusiasts work only on their datasets. That means that once you try to look for something that is not included into the dataset – the answer would be “Song Not Found”. However, this project solves this problem by making a smart fallback:
•	User input → Search in database

•	In the database? Yes → Then use cosine similarity to get top 10 similar

•	Not in the database → Call LastFM API automatically → Get top 10 similar

3. Real API Integration with LastFM
In place of using the same old database for your recommender, this project actually uses Last.fm's musical database and fetches artists from there. In other words:
•	This means that it works for songs from India like Arijit Singh or Atif Aslam

•	This works practically for any song if you specify an artist name

•	This gives actual listener counts and artist data, not just some random numbers

5. Fully functional web project — ML + FastAPI + HTML Frontend
Unlike other projects that are implemented using notebooks, this one has the whole stack:
•	FastAPI backend with 3 routes including /

•	HTML frontend with CSS and JS calling the API

•	CORS configured properly
Frontend (HTML/CSS/JS, UI Design, iTunes API integration): Designed with Claude Code  — I focused on connecting it to my API


# Tech Stack
•	Python, Pandas, NumPy — Data preprocessing

•	Scikit-learn — StandardScaler + Cosine Similarity

•	FastAPI + Uvicorn — REST API backend

•	Last.fm API — Alternative recommendations when no song match is found

•	iTunes Search API — Free album cover art (no API key required)

•	HTML + CSS + JavaScript — Frontend development (no framework)

# Process Overview

Step 1 — Dataset & Feature Selection
Imported the Spotify dataset, removed missing data, and picked 10 audio attributes:
•	energy, danceability, valence, tempo, acousticness

•	loudness, speechiness, instrumentalness, liveness, popularity

Selected a random sample of 15,000 songs for better performance.

Step 2 — ML Model
Performed feature scaling with StandardScaler, computed a 15000 x 15000 Cosine Similarity matrix, and saved it in pickle format:
similarity_mat.pkl                       ← cosine similarity matrix
df_sample.pkl                            ← 15000 songs dataframe

Step 3 — FastAPI Backend
Developed three endpoints:
•	GET /  → Health check endpoint

•	GET /search?query=...  → Live song suggestions based on the song database + Last.fm API

•	GET /recommend?song=...&artist=...  → Recommendations from the song database or Last.fm API

Step 4 — Frontend
Built an HTML/CSS/JS frontend with:
•	Real-time song suggestions as you type

•	Album cover art retrieved from iTunes API automatically

•	Source badge showing where the suggestion came from (my song database or Last.fm API)

•	Similarity progress bar for results generated from my dataset

# Who Developed What:-

ML Model (Dataset, Features, Scaling, Cosine Similarity, Pickle, Function Definitions): Developed by Me

FastAPI Backend (Routes, Model Definitions, Last.fm API Integration, Error Handling): Developed by Me

Frontend (HTML/CSS/JS, UI Design, iTunes API Integration):  Claude Code .
