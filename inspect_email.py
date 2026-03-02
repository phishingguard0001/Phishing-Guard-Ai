import pandas as pd

file_path = "/Users/divyangchunara/.cache/kagglehub/datasets/naserabdullahalam/phishing-email-dataset/versions/1/phishing_email.csv"

df = pd.read_csv(file_path)

print("First 5 rows:")
print(df.head())

print("\nColumns:")
print(df.columns)

print("\nShape:")
print(df.shape)