from flask import Flask, request, jsonify, render_template
import pickle
import pandas as pd
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model   = pickle.load(open(os.path.join(BASE_DIR, "model.pkl"),   "rb"))
columns = pickle.load(open(os.path.join(BASE_DIR, "columns.pkl"), "rb"))

@app.route('/')
def home():
    return render_template('index2.html')

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(force=True)
    if not data:
        return jsonify({"error": "No JSON payload received"}), 400

    try:
        input_df = pd.DataFrame([data])
        input_df = pd.get_dummies(input_df)
        input_df = input_df.reindex(columns=columns, fill_value=0)

        prediction   = int(model.predict(input_df)[0])
        probability  = round(float(model.predict_proba(input_df)[0][1]) * 100, 1)
        result       = "Cancelled" if prediction == 1 else "Not Cancelled"

        return jsonify({
            "prediction":  prediction,
            "result":      result,
            "probability": probability          # cancellation probability %
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
