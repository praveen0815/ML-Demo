import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split


def load_data():
    return pd.DataFrame(
        {
            "Hours": [1, 2, 3, 4, 5, 6],
            "Marks": [20, 30, 50, 60, 80, 90],
        }
    )


def train_model():
    data = load_data()
    features = data[["Hours"]]
    target = data["Marks"]

    train_features, test_features, train_target, test_target = train_test_split(
        features,
        target,
        test_size=0.2,
        random_state=42,
    )

    evaluation_model = LinearRegression()
    evaluation_model.fit(train_features, train_target)
    test_predictions = evaluation_model.predict(test_features)

    model = LinearRegression()
    model.fit(features, target)

    metrics = {
        "mae": float(mean_absolute_error(test_target, test_predictions)),
        "r2": float(r2_score(test_target, test_predictions)),
        "sample_count": len(data),
        "hours_range": [float(data["Hours"].min()), float(data["Hours"].max())],
        "slope": float(model.coef_[0]),
        "intercept": float(model.intercept_),
        "data": [
            {"hours": float(row.Hours), "marks": float(row.Marks)}
            for row in data.itertuples(index=False)
        ],
    }

    return model, metrics


def predict_marks(model, hours):
    return model.predict(pd.DataFrame({"Hours": hours}))
