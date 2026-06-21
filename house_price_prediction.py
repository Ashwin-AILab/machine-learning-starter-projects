import pandas as pd
from sklearn.linear_model import LinearRegression
import warnings

warnings.filterwarnings("ignore")

# Sample data
data = {
    "size": [800, 1000, 1200, 1500, 1800, 2200],
    "price": [40, 55, 65, 80, 95, 120]
}

df = pd.DataFrame(data)

X = df[["size"]]
y = df["price"]

model = LinearRegression()
model.fit(X, y)

print("House Price Predictor")
size = int(input("Enter house size (sq ft): "))

prediction = model.predict([[size]])

print(f"Predicted Price: ₹{prediction[0]:.2f} Lakhs")