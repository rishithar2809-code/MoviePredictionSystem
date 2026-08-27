import pandas as pd
from surprise import Dataset, Reader, KNNBasic

ratings = pd.read_csv(
    "../Data/u.data",
    sep="\t",
    names=["userId", "movieId", "rating", "timestamp"]
)

movies = pd.read_csv(
    "../Data/u.item",
    sep="|",
    encoding="latin-1",
    header=None,
    usecols=[0, 1],
    names=["movieId", "title"]
)

reader = Reader(rating_scale=(1, 5))

data = Dataset.load_from_df(
    ratings[["userId", "movieId", "rating"]],
    reader
)

trainset = data.build_full_trainset()

sim_options = {
    "name": "cosine",
    "user_based": True
}

model = KNNBasic(sim_options=sim_options)
model.fit(trainset)

user_id = 1

movies_watched = ratings[ratings["userId"] == user_id]["movieId"].tolist()

movies_not_watched = movies[~movies["movieId"].isin(movies_watched)]

predictions = []

for movie in movies_not_watched["movieId"]:
    pred = model.predict(user_id, movie)
    predictions.append((movie, pred.est))

recommendations = pd.DataFrame(
    predictions,
    columns=["movieId", "Predicted_Rating"]
)

recommendations = recommendations.merge(
    movies,
    on="movieId"
)

recommendations = recommendations.sort_values(
    by="Predicted_Rating",
    ascending=False
)

top10 = recommendations.head(10)

print("=" * 50)
print("Top 10 Recommended Movies")
print("=" * 50)

print(top10[["title", "Predicted_Rating"]])

top10.to_csv(
    "../Output/recommended_movies.csv",
    index=False
)

print("\nRecommendations saved successfully!")