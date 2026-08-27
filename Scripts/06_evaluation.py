from surprise import Dataset
from surprise import Reader
from surprise import KNNBasic
from surprise.model_selection import cross_validate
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

sim_options = {
    "name": "cosine",
    "user_based": True
}

model = KNNBasic(sim_options=sim_options)

results = cross_validate(
    model,
    data,
    measures=["RMSE", "MAE"],
    cv=5,
    verbose=True
)

avg_rmse = results["test_rmse"].mean()
avg_mae = results["test_mae"].mean()

print("\n" + "=" * 50)
print("Evaluation Results")
print("=" * 50)

print(f"Average RMSE : {avg_rmse:.4f}")
print(f"Average MAE  : {avg_mae:.4f}")