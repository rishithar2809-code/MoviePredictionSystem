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

print("=" * 50)
print("MovieLens 100K Dataset")
print("=" * 50)

print("\nRatings Dataset Shape:")
print(ratings.shape)

print("\nMovies Dataset Shape:")
print(movies.shape)

print("\nFirst 5 Ratings:")
print(ratings.head())

print("\nFirst 5 Movies:")
print(movies.head())

print("\nNumber of Users :", ratings["userId"].nunique())
print("Number of Movies:", movies["movieId"].nunique())
print("Number of Ratings:", len(ratings))