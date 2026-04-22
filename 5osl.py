from sklearn import datasets

# Load dataset (Iris dataset)
data = datasets.load_iris()

# Display basic information
print("Feature Names:", data.feature_names)
print("Target Names:", data.target_names)

# Display first 5 rows
print("\nFirst 5 Data Points:")
print(data.data[:5])

# Display target values
print("\nTarget Values:")
print(data.target[:5])

# Shape of dataset
print("\nShape of Data:", data.data.shape)