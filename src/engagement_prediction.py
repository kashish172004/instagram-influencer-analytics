import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
# Load influencer post data

df = pd.read_csv("data/phase2/posts.csv")

print("Dataset Preview:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)
# Calculate engagement rate

df["engagement_rate"] = (
    (df["likes"] + df["comments"])
    / df["followers"]
) * 100

# Select input features
X = df[["likes", "comments", "followers"]]

# Select target variable
y = df["engagement_rate"]

print("\nML Features:")
print(X.head())

print("\nTarget Values:")
print(y.head())
# Split dataset into training and testing sets

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)
# Create Linear Regression model

model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

print("\nModel Training Completed Successfully!")
# Make predictions on testing data

y_pred = model.predict(X_test)

print("\nActual Engagement Rates:")
print(y_test.values)

print("\nPredicted Engagement Rates:")
print(y_pred)
# Evaluate model performance

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation:")
print("Mean Absolute Error:", round(mae, 2))
print("R2 Score:", round(r2, 2))
import joblib

# Save trained model
joblib.dump(model, "data/phase2/engagement_model.pkl")

print("\nModel Saved Successfully!")