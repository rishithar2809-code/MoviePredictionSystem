from surprise import Dataset
from surprise import Reader
from surprise import KNNBasic

import pandas as pd

ratings = pd.read_csv(
    "../Data/u.data",
    sep="\t",
    names=["userId", "movieId", "rating", "timestamp"]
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

print("=" * 50)
print("Movie Recommendation Model")
print("=" * 50)
print("\nRecommendation model trained successfully!")
print("\nAlgorithm : KNNBasic")
print("Similarity : Cosine")
print("Recommendation Type : User-Based Collaborative Filtering")