import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("zomato_dataset.csv", encoding="latin1")

print("Dataset Loaded Successfully")

print("\nFirst 5 Rows")
print(df.head())

print("\nLast 5 Rows")
print(df.tail())

print("\nShape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nDataset Information")
print(df.info())

print("\nStatistical Summary")
print(df.describe(include="all"))


# Data Cleaning


print("\nMissing Values")
print(df.isnull().sum())

df.drop_duplicates(inplace=True)

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Convert Prices to numeric
df["Prices"] = (
    df["Prices"]
    .astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.extract(r'(\d+\.?\d*)')[0]
)

df["Prices"] = pd.to_numeric(df["Prices"], errors="coerce")

# Convert ratings and votes to numeric
df["Dining Rating"] = pd.to_numeric(df["Dining Rating"], errors="coerce")
df["Votes"] = pd.to_numeric(df["Votes"], errors="coerce")

# Fill Best Seller NaN as Normal
df["Best Seller"] = df["Best Seller"].fillna("Normal")

# Removing missing values
df.dropna(inplace=True)

print("\nDataset Shape After Cleaning")
print(df.shape)

# QUESTION 1 restaurant name

cuisine_count = (
    df.groupby("Cuisine")["Item Name"]
    .count()
    .sort_values(ascending=False)
)

print("\nCuisine Wise Menu Items")
print(cuisine_count)

plt.figure(figsize=(12,6))
cuisine_count.head(10).plot(kind="bar", color="skyblue")

plt.title("Top 10 Cuisines by Number of Menu Items")
plt.xlabel("Cuisine")
plt.ylabel("Number of Menu Items")
plt.xticks(rotation=45)

plt.savefig("Q1_Cuisine_Menu_Items.png")
plt.show()


# QUESTION 2 dining rating

restaurant_count = (
    df.groupby("Restaurant Name")["Item Name"]
    .count()
    .sort_values(ascending=False)
)

print("\nTop 10 Restaurants")
print(restaurant_count.head(10))

plt.figure(figsize=(12,6))
restaurant_count.head(10).plot(kind="bar", color="orange")

plt.title("Top 10 Restaurants by Menu Items")
plt.xlabel("Restaurant")
plt.ylabel("Menu Items")
plt.xticks(rotation=60)

plt.savefig("Q2_Top10_Restaurants.png")
plt.show()

# QUESTION 3 delivery rating

plt.figure(figsize=(10,6))

sns.histplot(df["Prices"], bins=30)

plt.title("Distribution of Menu Item Prices")
plt.xlabel("Price")
plt.ylabel("Frequency")

plt.savefig("Q3_Price_Distribution.png")
plt.show()


# QUESTION 4 dining votes

top_items = (
    df.groupby("Item Name")["Votes"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Menu Items")
print(top_items)

plt.figure(figsize=(12,6))

top_items.sort_values().plot(kind="barh", color="green")

plt.title("Top 10 Menu Items by Votes")
plt.xlabel("Votes")
plt.ylabel("Menu Item")

plt.savefig("Q4_Top10_Menu_Items.png")
plt.show()


# QUESTION 5 delivery votes

df["Best Seller"] = df["Best Seller"].fillna("Normal")


df["Best Seller"] = df["Best Seller"].replace({
    "NOT eligible for coupons": "Normal",
    "Recommended": "Normal",
    "Signature": "Normal",
    "Chef Special": "CHEF'S SPECIAL",
    "Must Try": "MUST TRY",
    "Bestseller": "BESTSELLER"
})
allowed = ["BESTSELLER", "MUST TRY", "CHEF'S SPECIAL", "Normal"]

df["Best Seller"] = df["Best Seller"].apply(
    lambda x: x if x in allowed else "Normal"
)

bestseller = df["Best Seller"].value_counts()

print(bestseller)

plt.figure(figsize=(8,8))

colors = ["#4E79A7", "#F28E2B", "#59A14F", "#E15759"]

plt.pie(
    bestseller.values,
    labels=bestseller.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=colors,
    explode=[0.03]*len(bestseller)
)

plt.title("Best Seller Categories")

plt.tight_layout()

plt.savefig("Q5_BestSeller_Percentage.png", dpi=300)

plt.show()

print("\nPART 1 COMPLETED SUCCESSFULLY")
print("PNG Images Saved Successfully")