#  Movie Recommendation System

##  Project Overview

The Movie Recommendation System is a Data Science project developed using Python. It recommends movies to users based on their previous ratings using **User-Based Collaborative Filtering (UBCF)**.

This project was completed as part of the **Techn Global Internship Program**.

---

##  Objectives

- Build a movie recommendation system using collaborative filtering.
- Analyse user movie ratings.
- Generate personalised movie recommendations.
- Evaluate the recommendation model using RMSE and MAE.

---

##  Technologies Used

- Python 3.13
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Scikit-Surprise
- VS Code

---

##  Dataset

**Dataset:** MovieLens Latest Small Dataset

Contents:

- movies.csv
- ratings.csv

Dataset Statistics:

- Users: 610
- Movies: 9,742
- Ratings: 100,836

---

##  Project Structure

```
MovieRecommendationSystem
│
├── Data
│   ├── movies.csv
│   └── ratings.csv
│
├── Scripts
│   ├── 01_load_data.py
│   ├── 02_preprocessing.py
│   ├── 03_eda.py
│   ├── 04_recommendation.py
│   ├── 05_generate_recommendations.py
│   └── 06_evaluation.py
│
├── Output
│   ├── Rating_Distribution.png
│   ├── Top10_Movies.png
│   └── recommended_movies.csv
│
├── Report
│
├── requirements.txt
└── README.md
```

---

##  Features

- Load MovieLens dataset
- Data preprocessing
- Exploratory Data Analysis (EDA)
- Rating distribution visualization
- Top 10 most rated movies visualization
- User-Based Collaborative Filtering recommendation engine
- Generate Top 10 movie recommendations
- Model evaluation using RMSE and MAE

---

##  Workflow

1. Load Dataset
2. Data Preprocessing
3. Exploratory Data Analysis
4. Build Recommendation Model
5. Generate Recommendations
6. Evaluate the Model
7. Document Results

---

##  Results

### Model Used

- User-Based Collaborative Filtering (UBCF)
- Cosine Similarity
- KNNBasic (Surprise Library)

### Evaluation Metrics

| Metric | Value |
|---------|--------|
| Average RMSE | 0.9729 |
| Average MAE | 0.7492 |

---

##  Output Files

- Rating_Distribution.png
- Top10_Movies.png
- recommended_movies.csv

---

##  How to Run

### Step 1

Install required libraries:

```bash
pip install -r requirements.txt
```

### Step 2

Navigate to the Scripts folder.

### Step 3

Run the files in the following order:

```bash
python 01_load_data.py
python 02_preprocessing.py
python 03_eda.py
python 04_recommendation.py
python 05_generate_recommendations.py
python 06_evaluation.py
```

---

##  Libraries Used

- pandas
- numpy
- matplotlib
- scikit-learn
- scikit-surprise

---

##  Future Enhancements

- Item-Based Collaborative Filtering
- Hybrid Recommendation System
- Matrix Factorization (SVD/SVD++)
- Deep Learning Recommendation Models
- Web Application using Flask or Streamlit
- Real-time recommendation updates

---

##  Author

"Rishitha R"

Bachelor of Engineering (Computer Science)

APS College of Engineering

---

##  Internship

Project developed during the **Techn Global Internship Program**.

---

##  License

This project is created for educational and internship purposes.