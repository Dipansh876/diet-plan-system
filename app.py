from flask import Flask, render_template, request, jsonify
import pickle

app = Flask(__name__)
model = pickle.load(open("model.pkl", "rb"))

def calculate_bmi(height, weight):
    h = height / 100
    return round(weight / (h*h), 2)

def diet_plan(category):

    if category == "Underweight":
        return {
            "veg": ["Milk", "Banana", "Paneer", "Rice", "Nuts"],
            "nonveg": ["Eggs", "Chicken", "Fish"],
            "avoid": ["Skipping meals"],
            "schedule": {
                "morning": "Milk + Banana",
                "lunch": "Rice + Dal + Paneer",
                "dinner": "Chapati + Sabji"
            },
            "ai": "You need more calories. Increase protein and energy-rich food."
        }

    elif category == "Normal":
        return {
            "veg": ["Chapati", "Dal", "Vegetables", "Fruits"],
            "nonveg": ["Eggs", "Chicken", "Fish"],
            "avoid": ["Too much sugar"],
            "schedule": {
                "morning": "Fruits + Milk",
                "lunch": "Chapati + Dal",
                "dinner": "Light meal"
            },
            "ai": "You are healthy. Maintain balanced diet and exercise."
        }

    elif category == "Overweight":
        return {
            "veg": ["Oats", "Salad", "Fruits"],
            "nonveg": ["Grilled chicken", "Boiled eggs"],
            "avoid": ["Fried food", "Sugar"],
            "schedule": {
                "morning": "Warm water + Oats",
                "lunch": "Salad + Chapati",
                "dinner": "Soup"
            },
            "ai": "Reduce calories and increase physical activity."
        }

    else:
        return {
            "veg": ["Soup", "Salad"],
            "nonveg": ["Boiled chicken"],
            "avoid": ["Fast food"],
            "schedule": {
                "morning": "Green tea",
                "lunch": "Salad",
                "dinner": "Light meal"
            },
            "ai": "Strict diet and workout required."
        }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    height = float(request.form["height"])
    weight = float(request.form["weight"])

    bmi = calculate_bmi(height, weight)
    category = model.predict([[height, weight, bmi]])[0]

    diet = diet_plan(category)

    return jsonify({
        "bmi": bmi,
        "category": category,
        "veg": diet["veg"],
        "nonveg": diet["nonveg"],
        "avoid": diet["avoid"],
        "schedule": diet["schedule"],
        "ai": diet["ai"]
    })

app.run(debug=True)