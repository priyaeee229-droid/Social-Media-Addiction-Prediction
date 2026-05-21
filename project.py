import pandas as pd

# Load dataset
df = pd.read_csv("social_media.csv")

# Show first rows
print(df.head())

# Check dataset info
print(df.info())

# Check missing values
print(df.isnull().sum())

# Remove Student_ID
df = df.drop("Student_ID", axis=1)

# STEP 7
def addiction_level(score):
    if score <= 3:
        return "Low"
    elif score <= 7:
        return "Moderate"
    else:
        return "High"

df["Addiction_Level"] = df["Addicted_Score"].apply(addiction_level)

df = df.drop("Addicted_Score", axis=1)

print(df.head())
from sklearn.preprocessing import LabelEncoder

# Create encoder
le = LabelEncoder()

# List of text columns
categorical_cols = [
    "Gender",
    "Academic_Level",
    "Country",
    "Most_Used_Platform",
    "Affects_Academic_Performance",
    "Relationship_Status",
    "Addiction_Level"
]

# Convert text to numbers
for col in categorical_cols:
    df[col] = le.fit_transform(df[col])

# Show result
print(df.head())
# STEP 9 - Split input and output

X = df.drop("Addiction_Level", axis=1)
y = df["Addiction_Level"]

print(X.head())
print(y.head())
from sklearn.model_selection import train_test_split

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)
from sklearn.ensemble import RandomForestClassifier

# Create model
model = RandomForestClassifier()

# Train model
model.fit(X_train, y_train)

print("Model trained successfully")
# Predict on testing data
y_pred = model.predict(X_test)

print(y_pred)
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Accuracy
print("Accuracy:", accuracy_score(y_test, y_pred))

# Confusion Matrix
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Detailed Report
print("Classification Report:")
print(classification_report(y_test, y_pred))
import joblib

# Save model
joblib.dump(model, "social_media_addiction_model.pkl")

print("Model saved successfully")