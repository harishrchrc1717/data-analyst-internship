# ===============================
# TASK 2: MACHINE LEARNING MODEL
# ===============================

# Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset (use same superstore dataset)
df = pd.read_csv(r"C:\Users\haris\Downloads\archive\Sample - Superstore.csv", encoding='latin1')

# Data cleaning
df = df.dropna()

# Select features (input) and target (output)
X = df[["Quantity", "Discount"]]   # input features
y = df["Sales"]                    # target

# Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluate model
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

# ===============================
# OUTPUT INSIGHTS
# ===============================

print("\nINSIGHTS:")
print("1. Model trained using Quantity and Discount.")
print("2. Model predicts Sales values.")
print("3. Performance evaluated using MSE and R2 score.")
# ===============================
# VISUALIZATION (IMPORTANT)
# ===============================

import matplotlib.pyplot as plt

# Scatter plot: Actual vs Predicted
plt.figure(figsize=(6,5))
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Sales")
plt.ylabel("Predicted Sales")
plt.title("Actual vs Predicted Sales")
plt.show()