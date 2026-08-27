import pandas as pd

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

data = pd.merge(ratings, movies, on="movieId")

print("=" * 50)
print("Missing Values")
print("=" * 50)
print(data.isnull().sum())

print("\nDuplicate Rows:", data.duplicated().sum())

print("\nDataset Shape:", data.shape)

print("\nFirst 5 Records:")
print(data.head())