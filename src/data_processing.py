import pandas as pd
pd.set_option('display.max_columns', None)

class DataProcessing:
    def __init__(self):
        self.original_df = pd.read_csv("../data/raw/imdb_top_1000.csv")

    def process_data(self):
        target_cols = [
            'Poster_Link',
            'Series_Title',
            'Genre',
            'Overview',
            'Director',
            'Star1',
            'Star2',
            'Star3',
            'Star4',
            'IMDB_Rating',
            'Released_Year',
        ]

        df = self.original_df.loc[:, target_cols].copy()

        cols_to_clean = [
            'Director',
            'Star1',
            'Star2',
            'Star3',
            'Star4',
        ]

        for col in cols_to_clean:
            df[col] = df[col].fillna('').astype(str).str.replace(' ', '')

        df['Genre'] = df['Genre'].fillna('').astype(str).str.replace(',', ' ')

        df['Tags'] = (
                df['Overview'] + " " +
                df['Genre'] + " " +
                df['Director'] + " " +
                df['Star1'] + " " +
                df['Star2'] + " " +
                df['Star3'] + " " +
                df['Star4']
        )

        df['Tags'] = df['Tags'].str.lower()

        final_df = df.loc[
            :,
            [
                'Series_Title',
                'Tags',
                'Poster_Link',
                'IMDB_Rating',
                'Genre',
                'Overview',
                'Released_Year'
            ]
        ]

        final_df.to_csv("../data/processed/movies_processed.csv", index=False)

if __name__ == "__main__":
    processor = DataProcessing()
    processor.process_data()