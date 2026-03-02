import pandas as pd

file_path = "/Users/divyangchunara/.cache/kagglehub/datasets/akashkr/phishing-website-dataset/versions/2/dataset.csv"

df = pd.read_csv(file_path)

print("First 5 rows:")
print(df.head())

print("\nColumns:")
print(df.columns)

print("\nShape:")
print(df.shape)