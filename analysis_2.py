import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("zomato_dataset.csv",encoding="latin1")
df.columns = df.columns.str.strip()
print(df.columns)
print("dataset loaded successfully")

print(df.columns.tolist())
# QUESTION 6 restaurants present in each city


restaurant_city = (
    df.groupby("City")["Restaurant Name"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nRestaurants in Each City")
print(restaurant_city)

plt.figure(figsize=(12,6))
restaurant_city.plot(kind="bar", color="skyblue")

plt.title("Number of Restaurants in Each City")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("Q6_Restaurants_Per_City.png", dpi=300)
plt.show()

# QUESTION 7 avg dining rating for each city

city_rating = (
    df.groupby("City")["Dining Rating"]
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage Dining Rating by City")
print(city_rating)

plt.figure(figsize=(12,6))
city_rating.plot(kind="bar", color="orange")

plt.title("Average Dining Rating by City")
plt.xlabel("City")
plt.ylabel("Average Rating")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("Q7_Average_Dining_Rating.png", dpi=300)
plt.show()

# QUESTION 8 menu item in each cuisine

cuisine_items = (
    df.groupby("Cuisine")["Item Name"]
    .count()
    .sort_values(ascending=False)
)

print("\nCuisine Wise Menu Items")
print(cuisine_items)

# Top 10 cuisines for  visualization
plt.figure(figsize=(12,6))

cuisine_items.head(10).plot(
    kind="bar",
    color="green"
)

plt.title("Top 10 Cuisines by Menu Items")
plt.xlabel("Cuisine")
plt.ylabel("Number of Menu Items")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("Q8_Menu_Items_Per_Cuisine.png", dpi=300)
plt.show()


# QUESTION 9 Relationship Between menu item Price and Votes


plt.figure(figsize=(10,6))

sns.scatterplot(
    data=df,
    x="Prices",
    y="Votes"
)

plt.title("Price vs Votes")
plt.xlabel("Price")
plt.ylabel("Votes")

plt.tight_layout()
plt.savefig("Q9_Price_vs_Votes.png", dpi=300)
plt.show()


# QUESTION 10 Distribution of Dining Ratings

plt.figure(figsize=(10,6))

sns.histplot(
    df["Dining Rating"],
    bins=20,
    kde=True,
    color="purple"
)

plt.title("Distribution of Dining Ratings")
plt.xlabel("Dining Rating")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("Q10_Dining_Rating_Distribution.png", dpi=300)
plt.show()


print("\nTop 10 Cities by Restaurants")
print(restaurant_city.head(10))

print("\nTop 10 Cities by Average Rating")
print(city_rating.head(10))

print("\nTop 10 Cuisines")
print(cuisine_items.head(10))

print("\nAnalysis Completed Successfully")
print("All charts saved successfully as PNG images.")