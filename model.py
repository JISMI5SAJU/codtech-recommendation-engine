import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

data = pd.read_csv("data.csv")

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(data['genre'])

cosine_sim = cosine_similarity(tfidf_matrix)

def recommend(movie_title, num_recommendations=3):
    if movie_title not in data['title'].values:
        return []

    idx = data[data['title'] == movie_title].index[0]

    similarity_scores = list(enumerate(cosine_sim[idx]))
    similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

    recommended_movies = []

    for i in similarity_scores[1:num_recommendations+1]:
        recommended_movies.append(data.iloc[i[0]]['title'])

    return recommended_movies
