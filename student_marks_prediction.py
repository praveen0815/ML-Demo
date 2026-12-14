
import matplotlib.pyplot as plt

from student_marks_model import load_data, predict_marks, train_model


data = load_data()
model, metrics = train_model()

print("Model trained successfully!")

new_hours = [7, 8, 9]
predictions = predict_marks(model, new_hours)

for hours, marks in zip(new_hours, predictions):
    print(f"{hours} hours -> {marks:.2f} marks")

print("MAE:", round(metrics["mae"], 2))
print("R2 Score:", round(metrics["r2"], 2))

plt.scatter(data["Hours"], data["Marks"], label="Actual Marks")
plt.plot(data["Hours"], predict_marks(model, data["Hours"]), label="Prediction Line")

plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.title("Student Marks Prediction")
plt.legend()
plt.show()
