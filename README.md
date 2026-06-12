#  Forest Fire Weather Index Prediction

## 📌 Project Overview

This project is a Machine Learning web application that predicts the **Fire Weather Index (FWI)** using meteorological and environmental parameters. The application helps estimate the risk of forest fires based on weather conditions and displays the corresponding fire danger level.

The project is built using **Python, Flask, Scikit-Learn, HTML, and CSS**.

---

## 🚀 Features

* Predicts Fire Weather Index (FWI)
* User-friendly web interface
* Real-time prediction using a trained Machine Learning model
* Displays Fire Danger Level:

  * Very Low
  * Low
  * Moderate
  * High
  * Extreme
* Flask-based deployment

---

## 🧠 Machine Learning Model

Model Used:

* Ridge Regression

Preprocessing:

* StandardScaler

Libraries:

* NumPy
* Pandas
* Scikit-Learn

---

## 📊 Input Features

The model uses the following parameters:

| Feature     | Description             |
| ----------- | ----------------------- |
| Temperature | Air Temperature         |
| RH          | Relative Humidity       |
| Ws          | Wind Speed              |
| Rain        | Rainfall                |
| FFMC        | Fine Fuel Moisture Code |
| DMC         | Duff Moisture Code      |
| ISI         | Initial Spread Index    |
| Classes     | Fire Class              |
| Region      | Region Identifier       |

---

## 🔥 Fire Danger Scale

| FWI Value | Fire Danger |
| --------- | ----------- |
| 0 - 5     | Very Low    |
| 5 - 15    | Low         |
| 15 - 30   | Moderate    |
| 30 - 45   | High        |
| 45+       | Extreme     |

---

## 🛠️ Technologies Used

* Python
* Flask
* HTML
* CSS
* Scikit-Learn
* NumPy
* Pandas

---

## 📂 Project Structure

Forest-Fire-Prediction/

├── application.py

├── models/

│ ├── ridge.pkl

│ └── scaler.pkl

├── templates/

│ ├── index.html

│ └── home.html

├── requirements.txt

└── README.md

---

## ▶️ Running the Project

1. Clone the repository

```bash
git clone <repository-link>
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the Flask application

```bash
python application.py
```

4. Open the browser and visit

```text
http://127.0.0.1:5000
```

---

## 📈 Future Improvements

* Deploy on AWS/Render/Heroku
* Use advanced ensemble models
* Add graphical visualizations
* Improve UI/UX
* Integrate real-time weather APIs

---

## 👨‍💻 Author

Prithvi Raj Mukhiya

Electronics and Communication Engineering Student (IIIT Kota,Rajasthan)

Interested in Machine Learning, Data Science, and AI Engineering.
