from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    form_data = {
        "Pregnancies": request.form["Pregnancies"],
        "Glucose": request.form["Glucose"],
        "BloodPressure": request.form["BloodPressure"],
        "SkinThickness": request.form["SkinThickness"],
        "Insulin": request.form["Insulin"],
        "BMI": request.form["BMI"],
        "DiabetesPedigreeFunction": request.form["DiabetesPedigreeFunction"],
        "Age": request.form["Age"]
    }

    try:
        pregnancies = int(form_data["Pregnancies"])
        glucose = int(form_data["Glucose"])
        blood_pressure = int(form_data["BloodPressure"])
        skin_thickness = int(form_data["SkinThickness"])
        insulin = int(form_data["Insulin"])
        bmi = float(form_data["BMI"])
        dpf = float(form_data["DiabetesPedigreeFunction"])
        age = int(form_data["Age"])

        # Validation
        if not (0 <= pregnancies <= 20):
            raise ValueError("Pregnancies must be between 0 and 20.")

        if not (40 <= glucose <= 300):
            raise ValueError("Glucose must be between 40 and 300.")

        if not (40 <= blood_pressure <= 180):
            raise ValueError("Blood Pressure must be between 40 and 180.")

        if not (0 <= skin_thickness <= 100):
            raise ValueError("Skin Thickness must be between 0 and 100.")

        if not (0 <= insulin <= 900):
            raise ValueError("Insulin must be between 0 and 900.")

        if not (10 <= bmi <= 70):
            raise ValueError("BMI must be between 10 and 70.")

        if not (0.0 <= dpf <= 3.0):
            raise ValueError("Diabetes Pedigree Function must be between 0 and 3.")

        if not (1 <= age <= 120):
            raise ValueError("Age must be between 1 and 120.")

    except ValueError as e:
        return render_template(
            "index.html",
            error=str(e),
            form_data=form_data
        )

    patient = pd.DataFrame({
        "Pregnancies": [pregnancies],
        "Glucose": [glucose],
        "BloodPressure": [blood_pressure],
        "SkinThickness": [skin_thickness],
        "Insulin": [insulin],
        "BMI": [bmi],
        "DiabetesPedigreeFunction": [dpf],
        "Age": [age]
    })

    prediction = model.predict(patient)[0]
    probability = model.predict_proba(patient)
    confidence = round(max(probability[0]) * 100, 2)

    if prediction == 1:
        result = "⚠ High Risk of Diabetes"
        advice = "Please consult a healthcare professional."
        result_class = "high-risk"
    else:
        result = "✅ Low Risk of Diabetes"
        advice = "Maintain a healthy lifestyle."
        result_class = "low-risk"

    return render_template(
        "index.html",
        prediction=result,
        advice=advice,
        confidence=confidence,
        result_class=result_class,
        form_data=form_data
    )


if __name__ == "__main__":
    app.run(debug=True)