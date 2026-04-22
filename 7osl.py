from sklearn.model_selection import train_test_split
from sklearn import datasets

# Load dataset (Iris)
data = datasets.load_iris()

X = data.data      # Features (input)
y = data.target    # Labels (output)

# Split into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Display results
print("Training data size:", X_train.shape)
print("Testing data size:", X_test.shape)