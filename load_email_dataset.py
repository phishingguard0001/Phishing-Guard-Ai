import kagglehub
import os

# Download dataset
path = kagglehub.dataset_download("naserabdullahalam/phishing-email-dataset")

print("Dataset downloaded to:", path)

# List files inside folder
print("\nFiles inside dataset folder:")
print(os.listdir(path))