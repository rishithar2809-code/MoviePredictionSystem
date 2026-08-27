import pandas as pd
import matplotlib.pyplot as plt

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

plt.figure(figsize=(8,5))
plt.hist(data["rating"], bins=5)
plt.title("Distribution of Movie Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.savefig("../Output/Rating_Distribution.png")
plt.show()

top10 = (
    data.groupby("title")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,6))
top10.sort_values().plot(kind="barh")
plt.title("Top 10 Most Rated Movies")
plt.xlabel("Number of Ratings")
plt.ylabel("Movie Title")
plt.tight_layout()
plt.savefig("../Output/Top10_Movies.png")
plt.show()

print("\nTop 10 Most Rated Movies:\n")
print(top10)