import math

from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import BadRequest

from student_marks_model import predict_marks, train_model


def create_app():
    app = Flask(__name__)
    model, metrics = train_model()

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/api/health")
    def health():
        return jsonify({"status": "ok"})

    @app.get("/api/model")
    def model_summary():
        return jsonify(metrics)

    @app.post("/api/predict")
    def predict():
        if not request.is_json:
            return jsonify({"error": "Request body must be JSON."}), 415

        try:
            payload = request.get_json()
        except BadRequest:
            return jsonify({"error": "Request body contains invalid JSON."}), 400

        if not isinstance(payload, dict) or "hours" not in payload:
            return jsonify({"error": 'Provide "hours" as a number.'}), 400

        hours = payload["hours"]
        if isinstance(hours, bool) or not isinstance(hours, (int, float)):
            return jsonify({"error": '"hours" must be a number.'}), 400
        if not 0 <= hours <= 24 or not math.isfinite(hours):
            return jsonify({"error": '"hours" must be between 0 and 24.'}), 400

        predicted_marks = float(predict_marks(model, [hours])[0])
        low, high = metrics["hours_range"]

        return jsonify(
            {
                "hours": float(hours),
                "predicted_marks": predicted_marks,
                "is_extrapolation": not low <= hours <= high,
                "exceeds_mark_scale": not 0 <= predicted_marks <= 100,
            }
        )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
