from flask import Flask, render_template, request
import csv
import numpy as np
from joblib import load

app = Flask(__name__)

model = load("random_forest_model_4_features.joblib")


def load_combined_code_labels():
    labels = {}
    with open("web_attacks_balanced.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            key = row["Flow ID"] + row["Source IP"] + row["Destination IP"] + row["Source Port"]
            labels[key] = row["Label"]
    return labels


COMBINED_CODE_LABELS = load_combined_code_labels()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:

        combined_code = request.form.get("combined_code", "").strip()
        if combined_code:
            prediction = COMBINED_CODE_LABELS.get(combined_code)
            if prediction is None:
                prediction = f"Unknown code: {combined_code}"
            return render_template(
                "index.html",
                prediction=prediction
            )

        feature_values = []

        html_input_names = [
            "flow_duration",
            "total_fwd_packets",
            "total_backward_packets",
            "total_length_fwd_packets"
        ]

        for name in html_input_names:
            feature_values.append(float(request.form[name]))

        input_data = np.array([feature_values])

        prediction = model.predict(input_data)[0]

        return render_template(
            "index.html",
            prediction=prediction
        )

    except Exception as e:
        return f"Prediction Error: {e}"


if __name__ == "__main__":
    app.run(debug=True)
