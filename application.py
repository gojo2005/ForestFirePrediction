import pickle
from flask import Flask, request, jsonify, render_template
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

application = Flask(__name__)
app = application

# import ridge regressor and standard scaler pickle
ridge_model = pickle.load(open('models/ridge.pkl', 'rb'))
standard_scaler = pickle.load(open('models/scaler.pkl', 'rb'))

@app.route("/")
def index():
    return render_template('index.html')


@app.route('/predictdata', methods=['GET', 'POST'])
def predict_datapoint():

    if request.method == "POST":

        Temperature = float(request.form.get('Temperature'))
        RH = float(request.form.get('RH'))
        Ws = float(request.form.get('Ws'))
        Rain = float(request.form.get('Rain'))
        FFMC = float(request.form.get('FFMC'))
        DMC = float(request.form.get('DMC'))
        ISI = float(request.form.get('ISI'))
        Classes = float(request.form.get('Classes'))
        Region = float(request.form.get('Region'))

        new_data_scaled = standard_scaler.transform(
            [[Temperature, RH, Ws, Rain, FFMC, DMC, ISI, Classes, Region]]
        )

        result = ridge_model.predict(new_data_scaled)

        # Fire Danger Level Logic
        if result[0] <= 5:
            danger = "Very Low"
        elif result[0] <= 15:
            danger = "Low"
        elif result[0] <= 30:
            danger = "Moderate"
        elif result[0] <= 45:
            danger = "High"
        else:
            danger = "Extreme"

        return render_template(
            'home.html',
            results=round(result[0], 2),
            danger=danger
        )

    else:
        return render_template('home.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0")