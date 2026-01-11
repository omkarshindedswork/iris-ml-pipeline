import pandas as pd
import joblib

# Load trained pipeline
model = joblib.load("random_forest_pipeline.pkl")

# Input sample (sepal_length, sepal_width, petal_length, petal_width)
sample = pd.DataFrame(
    [[5.1, 3.5, 1.4, 0.2]],
    columns=["sepal_length","sepal_width","petal_length","petal_width"]
)

# Predict encoded class
predicted_class = model.predict(sample)[0]

# Map encoded class to species name
species_map = {
    0: "setosa",
    1: "versicolor",
    2: "virginica"
}

print("Predicted species:", species_map[predicted_class])