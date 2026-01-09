import streamlit as st
from src.recommender import MovieRecommender

st.set_page_config(page_title="Movie Recommender", page_icon="🍿", layout="wide")

st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    .stExpander p {
        text-align: justify;
        font-size: 14px;
    }

    div[data-testid="stImage"] {
        display: flex;
        justify-content: center;
    }

    .movie-title {
        text-align: center;
        font-weight: bold;
        margin-top: 5px;
        height: 50px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def get_recommender():
    return MovieRecommender()

recommender = get_recommender()

with st.sidebar:
    st.title("🍿 Recommender")
    st.write("Chose a movie you love")

    movie_list = recommender.movies_df['Series_Title'].values
    selected_movie = st.selectbox("I enjoyed:", movie_list)

    if st.button("Search", type="primary"):
        st.session_state['show_recommendations'] = True
        st.session_state['selected_movie'] = selected_movie

if 'show_recommendations' in st.session_state and st.session_state['show_recommendations']:
    active_movie = st.session_state['selected_movie']

    st.subheader(f"Because you watched **{active_movie}**, we suggest:")
    st.markdown("---")

    recommendations = recommender.recommend(active_movie)

    cols = st.columns(5)

    for idx, movie_title in enumerate(recommendations):
        row = recommender.movies_df[recommender.movies_df['Series_Title'] == movie_title].iloc[0]

        with cols[idx]:
            poster_link = row.get('Poster_Link', '')
            st.markdown(f"<div style='display: flex; justify-content: center;'>"
                        f"<img src='{poster_link}' "
                        f"style='width: 140px; border-radius: 10px; box-shadow: 0px 4px 6px rgba(0,0,0,0.1);'>"
                        f"</div>", unsafe_allow_html=True)

            st.markdown(f"<div class='movie-title'>{movie_title}</div>", unsafe_allow_html=True)
            st.markdown(f"<div style='text-align: center; color: gray; font-size: 12px; margin-bottom: 5px;'>"
                        f"⭐ {row.get('IMDB_Rating', 'N/A')} | 📅 {row.get('Released_Year', 'N/A')}"
                        f"</div>", unsafe_allow_html=True)

            with st.expander("Overview"):
                st.write(row.get('Overview', 'No overview available'))
else:
    st.title("Ready to know your next movie night?")
    st.markdown("Use the sidebar to get started.")