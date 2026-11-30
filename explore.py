import pandas as pd

# Exercise 1
print("\nExercise1")

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2
print("\nExercise 2")

south = df[df["region"] == "South"]

print(len(south))
print(south.head())

