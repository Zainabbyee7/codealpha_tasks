import pandas as pd
df = pd.read_csv("books_dataset.csv")
print(df.shape)   # prints (rows, columns)
print(df.head())  # prints first 5 rows