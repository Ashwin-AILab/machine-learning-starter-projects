import pandas as pd
from sklearn.linear_model import LinearRegression
import warnings

warnings.filterwarnings("ignore")

data = {
    "attendance": [60, 70, 75, 80, 85, 90, 95],
    "assignment": [50, 60, 65, 70, 75, 85, 90],
    "test": [45, 55, 60, 70, 75, 85, 95],
    "final_score": [50, 60, 65, 72, 78, 88, 95]
}

df = pd.DataFrame(data)

X = df[["attendance", "assignment", "test"]]
y = df["final_score"]

model = LinearRegression()
model.fit(X, y)

print("Student Performance Predictor")

attendance = float(input("Attendance (%): "))
assignment = float(input("Assignment Marks: "))
test = float(input("Test Marks: "))

prediction = model.predict([[attendance, assignment, test]])

score = prediction[0]

print(f"\nPredicted Final Score: {score:.2f}")

if score >= 75:
    print("Result: Distinction")
elif score >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")