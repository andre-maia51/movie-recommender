import pandas as pd
import joblib

class MovieRecommender:
    def __init__(self):
        self.movies_df = joblib.load('models/movies_list.pkl')
        self.similarity_matrix = joblib.load('models/movies_similarity.pkl')

    def recommend(self, movie_title, top_n=5):
        if movie_title not in self.movies_df['Series_Title'].values:
            return [f'Filme !{movie_title} não encontrado!']

        idx = self.movies_df[self.movies_df['Series_Title'] == movie_title].index[0]

        distances = self.similarity_matrix[idx]

        sorted_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:top_n+1]

        recommended_movies = []
        for i in sorted_list:
            movie_name = self.movies_df.iloc[i[0]]['Series_Title']
            recommended_movies.append(movie_name)

        return recommended_movies