from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Login Page
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # Simple demo login
        if username and password:
            return redirect(url_for("home"))

    return render_template("login.html")


# MedAI Dashboard
@app.route("/home", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":
        action = request.form.get("action")
        user_input = request.form.get("user_input")

        if action == "reminder":
            result = f" Reminder set successfully for: {user_input}"

        elif action == "symptom":
            symptoms = user_input.lower()

            if "fever" in symptoms:
                result = " Possible Viral Infection. Please consult a doctor."

            elif "cough" in symptoms:
                result = " Possible Common Cold. Stay hydrated."

            elif "headache" in symptoms:
                result = " Possible stress or dehydration."

            elif "stomach pain" in symptoms:
                result = " Possible digestive issue. Please monitor symptoms."

            else:
                result = " Unable to identify symptoms. Please consult a healthcare professional."

        elif action == "chatbot":
            question = user_input.lower()

            if "water" in question:
                result = " Drink around 2-3 litres of water daily."

            elif "sleep" in question:
                result = " Adults should sleep 7-9 hours daily."

            elif "exercise" in question:
                result = " Exercise at least 30 minutes daily."

            elif "diet" in question:
                result = " Maintain a balanced diet rich in fruits and vegetables."

            else:
                result = " Please maintain a healthy lifestyle and consult professionals when needed."

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)