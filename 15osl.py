from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

def run_ml_pipeline():
    print("Loading dataset...")
    X, y = load_iris(return_X_y=True)

    print("Splitting data...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    print("Preprocessing (Scaling)...")
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    print("Training model...")
    model = DecisionTreeClassifier()
    model.fit(X_train, y_train)

    print("Making predictions...")
    predictions = model.predict(X_test)

    print("Done! Predictions:")
    print(predictions)


# Run the pipeline
run_ml_pipeline()