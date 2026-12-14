# 🎓 Student Marks Prediction

A Machine Learning web application that predicts a student's expected marks based on the number of hours they study using **Linear Regression**.

Built with Python, Scikit-learn, and Flask, this project demonstrates how a simple machine learning model can be integrated into a web application and exposed through REST API endpoints.

## 🚀 Features

- **Marks Prediction:** Predict expected marks based on study hours.
- **Linear Regression:** Uses a supervised machine learning algorithm to identify the relationship between study hours and student marks.
- **Flask Web Application:** Provides a lightweight web interface for making predictions.
- **REST API:** Supports predictions through JSON-based API requests.
- **Model Evaluation:** Displays model performance metrics and sample training data.
- **Input Validation:** Accepts numeric study hours between 0 and 24.
- **Unit Testing:** Includes automated tests using Python's built-in `unittest` framework.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Scikit-learn | Machine Learning and Linear Regression |
| Flask | Web application and REST API |
| NumPy | Numerical computations |
| Pandas | Data handling |
| HTML / CSS | Web interface |
| Unittest | Automated testing |

## 📂 Project Structure

```text
Student-Marks-Prediction/
│
├── app.py                       # Flask application
├── student_marks_prediction.py  # Original ML implementation
├── requirements.txt             # Project dependencies
├── README.md                    # Project documentation
│
├── templates/
│   └── index.html               # Web application interface
│
└── tests/
    └── test_app.py              # Application unit tests
```

## ⚙️ Installation & Setup

### 1. Create a Virtual Environment

```powershell
py -m venv .venv
```

### 2. Activate the Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

Open your browser and visit:

**http://127.0.0.1:5000**

## 🔌 REST API Documentation

The application provides the following API endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Check application health |
| GET | `/api/model` | Retrieve model metrics and sample data |
| POST | `/api/predict` | Predict marks from study hours |

### 1. Health Check

**Request:**

```http
GET /api/health
```

Checks whether the Flask application is running.

### 2. Model Information

**Request:**

```http
GET /api/model
```

Returns model evaluation metrics and sample training data.

### 3. Predict Student Marks

**Request:**

```http
POST /api/predict
Content-Type: application/json
```

**Request Body:**

```json
{
    "hours": 7
}
```

Returns the predicted marks based on the supplied study hours.

**Input Constraints:**
- Minimum study hours: 0
- Maximum study hours: 24
- Input must be numeric.

### Example API Testing with Python

```python
import requests

url = "http://127.0.0.1:5000/api/predict"

response = requests.post(
    url,
    json={"hours": 7}
)

print(response.json())
```

## 🧠 Machine Learning Approach

This project uses **Simple Linear Regression**, a supervised learning algorithm.

The model learns the relationship between two variables:

- **Independent Variable (X):** Hours spent studying.
- **Dependent Variable (Y):** Student marks.

The linear regression equation is:

\[
Y = mX + c
\]

Where:

- `Y` = Predicted marks
- `X` = Study hours
- `m` = Regression coefficient (slope)
- `c` = Intercept

After training, the model estimates student marks based on the number of study hours provided.

## 🧪 Running Tests

Execute the automated test suite using:

```powershell
python -m unittest discover -s tests -v
```
## 👨‍💻 Author

**Praveenkumar R.**
---

⭐ If you find this project useful, consider giving it a star!
