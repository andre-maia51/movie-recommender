# 🎬 CineMatch AI - Content-Based Movie Recommender

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-orange)
![Pandas](https://img.shields.io/badge/Data-Pandas-150458)

> **CineMatch AI** is a machine learning-powered movie recommendation engine. Unlike simple filtering, it uses **Natural Language Processing (NLP)** to understand the *content* of movies (plot, genre, cast, director) and suggest titles that are mathematically similar to your favorites.

---

## 🔗 Live Demo
Check out the live application running on Streamlit Cloud:
👉 **[Click here to access CineMatch AI](https://movie-recommender-andre.streamlit.app/)**

---

## 📸 Screenshots

![App Interface](movie-recommender.png)

---

## 🧠 How It Works (The Science)

This project uses a **Content-Based Filtering** approach. Here is the step-by-step logic:

1.  **Data Processing (ETL):**
    * We ingest raw data from the IMDB Top 1000 dataset.
    * We create a **"Semantic Soup"**: A single text string for each movie containing the *Synopsis (Overview)*, *Genre*, *Director*, and main *Actors*.
    * Data cleaning involves removing stop-words and unifying names (e.g., converting "Ian McKellen" to "ianmckellen" so the model treats it as a unique entity).

2.  **Vectorization (TF-IDF):**
    * Computers don't understand text, they understand numbers. We use **TF-IDF (Term Frequency-Inverse Document Frequency)** to convert the "Semantic Soup" into numeric vectors.
    * This technique highlights unique words (like "Hobbit" or "Gotham") while downplaying common words (like "the", "movie").

3.  **Similarity Calculation:**
    * We calculate the **Cosine Similarity** between the vectors.
    * The result is a matrix representing the angular distance between every movie. Closer angles = Higher similarity.

---

## 🛠️ Tech Stack

* **Language:** Python
* **Data Manipulation:** Pandas
* **Machine Learning:** Scikit-Learn (TfidfVectorizer, Cosine Similarity)
* **Web App Framework:** Streamlit
* **Model Persistence:** Joblib
* **Environment:** Virtualenv / Pip

---

## 📂 Project Structure

```bash
movie-recommender/
├── app.py                  # Main application entry point (Streamlit frontend)
├── requirements.txt        # Project dependencies
├── src/
│   ├── data_processing.py  # ETL: Cleans data and creates 'Tags'
│   ├── build_model.py      # ML: Trains TF-IDF and saves .pkl files
│   └── recommender.py      # Logic: Class to handle recommendations
├── data/
│   ├── raw/                # Original CSV data
│   └── processed/          # Cleaned CSV data
└── models/
    ├── movies_list.pkl       # Serialized dataframe (lightweight)
    └── movies_similarity.pkl # Serialized similarity matrix
```

---

## 🚀 How to Run Locally

If you want to run this project on your own machine, follow these steps:

### 1. Clone the repository

```bash
git clone https://github.com/andre-maia51/movie-recommender.git
cd movie-recommender
```

### 2. Create a Virtual Environment (Optional but recommended)

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Process Data & Build Model
 
```bash
# Clean and process the raw CSV
python -m src.data_processing

# Train the TF-IDF model and save the matrix
python -m src.build_model
```

### 5. Run the App

```bash
streamlit run app.py
```