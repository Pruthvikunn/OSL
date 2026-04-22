import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler

# Create sample dataset
data = {
    "Name": ["Amit", "Riya", "Raj", "Amit"],
    "Age": [20, None, 19, 20],
    "City": ["Pune", "Mumbai", "Pune", "Delhi"],
    "Salary": [50000, 60000, None, 50000]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# -----------------------------
# 1. Data Cleaning
# -----------------------------

# Fill missing values
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Salary"].fillna(df["Salary"].mean(), inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# -----------------------------
# 2. Encoding (Convert text → numbers)
# -----------------------------
le = LabelEncoder()
df["City"] = le.fit_transform(df["City"])

# -----------------------------
# 3. Feature Scaling
# -----------------------------
scaler = StandardScaler()
df[["Age", "Salary"]] = scaler.fit_transform(df[["Age", "Salary"]])

# -----------------------------
# Final Output
# -----------------------------
print("\nProcessed Data:")
print(df)