import pandas as pd

# Create DataFrame
data = {
    "Name": ["Amit", "Riya", "Raj"],
    "Age": [20, 21, 19],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

# Display DataFrame
print("Original DataFrame:")
print(df)

# Add new column
df["Grade"] = ["A", "A+", "B"]

# Update value
df.loc[0, "Marks"] = 88

# Delete a column
df.drop("Age", axis=1, inplace=True)

# Display updated DataFrame
print("\nUpdated DataFrame:")
print(df)