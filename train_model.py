import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

# Load dataset
file_path = "/Users/divyangchunara/.cache/kagglehub/datasets/akashkr/phishing-website-dataset/versions/2/dataset.csv"
df = pd.read_csv(file_path)

# Drop useless index column
df = df.drop(columns=["index"])

# Fix weird column names (clean duplicates)
df.columns = df.columns.str.replace("having_IPhaving_IP_Address", "having_IP_Address")
df.columns = df.columns.str.replace("URLURL_Length", "URL_Length")

# Convert target column
df["Result"] = df["Result"].replace(-1, 0)

print("Target distribution:")
print(df["Result"].value_counts())

# Separate features and target
X = df.drop(columns=["Result"])
y = df["Result"]

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(
    n_estimators=300,
    max_depth=None,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

# Save model
joblib.dump(model, "url_model.pkl")

print("\nModel saved as url_model.pkl")