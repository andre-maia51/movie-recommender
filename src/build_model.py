import pandas as pd
import joblib
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

class ModelBuilder:
    def __init__(self):
        self.df = pd.read_csv('../data/processed/movies_processed.csv')

    def build_model(self):
        tfidf = TfidfVectorizer(stop_words='english')

        tfidf_matrix = tfidf.fit_transform(self.df['Tags'])

        similarity = cosine_similarity(tfidf_matrix)

        joblib.dump(self.df, '../models/movies_list.pkl')
        joblib.dump(similarity, '../models/movies_similarity.pkl')

if __name__ == '__main__':
    builder = ModelBuilder()
    builder.build_model()