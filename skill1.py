import pandas as pd
import matplotlib.pyplot as plt

# Load dataset (update path if needed)
df = pd.read_csv("netflix_titles.csv")

# -------------------
# Basic info
# -------------------
print("Total Titles:", len(df))
print("\nDataset Columns:", df.columns.tolist())
print("\nMissing values per column:\n", df.isna().sum())

# -------------------
# Movies vs TV Shows
# -------------------
type_counts = df['type'].value_counts()
print("\nMovies vs TV Shows:\n", type_counts)

plt.figure()
type_counts.plot(kind="bar")
plt.title("Movies vs TV Shows")
plt.xlabel("Type")
plt.ylabel("Count")
plt.show()

# -------------------
# Top Content Ratings
# -------------------
rating_counts = df['rating'].value_counts().head(10)
print("\nTop Content Ratings:\n", rating_counts)

plt.figure()
rating_counts.plot(kind="bar")
plt.title("Top Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.show()

# -------------------
# Top Genres
# -------------------
df['listed_in'] = df['listed_in'].fillna("")
all_genres = df['listed_in'].str.split(", ").explode()
genre_counts = all_genres.value_counts().head(10)
print("\nTop Genres:\n", genre_counts)

plt.figure()
genre_counts.plot(kind="barh")
plt.title("Top 10 Genres")
plt.xlabel("Count")
plt.ylabel("Genre")
plt.show()

# -------------------
# Release Trend Over Years
# -------------------
release_trend = df['release_year'].value_counts().sort_index()
print("\nReleases by Year:\n", release_trend.tail())

plt.figure()
release_trend.plot(kind="line")
plt.title("Content Releases by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.show()

# -------------------
# Top 10 Countries
# -------------------
df['country'] = df['country'].fillna("")
all_countries = df['country'].str.split(", ").explode()
country_counts = all_countries.value_counts().head(10)
print("\nTop Countries:\n", country_counts)

plt.figure()
country_counts.plot(kind="barh")
plt.title("Top 10 Producing Countries")
plt.xlabel("Count")
plt.ylabel("Country")
plt.show()
