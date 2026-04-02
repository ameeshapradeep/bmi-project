from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    bmi = None
    category = ""
    suggestions = []
    scale = 0   # for progress bar %

    if request.method == "POST":
        weight = float(request.form["weight"])
        feet = float(request.form["feet"])
        inches = float(request.form["inches"])

        # Convert height to meters
        height = (feet * 0.3048) + (inches * 0.0254)

        if weight <= 0 or height <= 0:
            return render_template("index.html", error="Invalid input!")

        bmi = weight / (height * height)
        bmi = round(bmi, 2)

        # Convert BMI to percentage (0–40 range approx)
        scale = min(int((bmi / 40) * 100), 100)

        # Categories + suggestions
        if bmi < 18.5:
            category = "Underweight"
            suggestions = [
                "🥗 Eat more healthy calories",
                "🥚 Increase protein intake",
                "🏋️ Start strength training"
            ]

        elif bmi < 24.9:
            category = "Normal"
            suggestions = [
                "✅ Maintain your current diet",
                "🚶 Stay active daily",
                "🥦 Eat balanced meals"
            ]

        elif bmi < 29.9:
            category = "Overweight"
            suggestions = [
                "🚫 Reduce junk food",
                "🏃 Do regular exercise",
                "🔥 Follow calorie deficit"
            ]

        else:
            category = "Obese"
            suggestions = [
                "⚠️ Follow strict healthy diet",
                "🏃‍♂️ Do cardio exercises",
                "👨‍⚕️ Consult a fitness expert"
            ]

    return render_template(
        "index.html",
        bmi=bmi,
        category=category,
        suggestions=suggestions,
        scale=scale
    )
import os
if __name__ == "__main__":
    app.run(host="0.0.0.0",port=int(os.environ.get("PORT",5000)))