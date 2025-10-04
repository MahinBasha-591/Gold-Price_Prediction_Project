from flask import Flask, render_template, request, redirect, url_for, session
from flask_bcrypt import Bcrypt

app = Flask(__name__)
app.secret_key = "your_secret_key"  # Change this for production
bcrypt = Bcrypt(app)

# Example user database
users = {"Mahin": bcrypt.generate_password_hash("pass@123").decode('utf-8')}

# --------------------
# Login Page
# --------------------
@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users and bcrypt.check_password_hash(users[username], password):
            session["username"] = username
            return redirect(url_for("predict"))
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")

# --------------------
# Gold Price Prediction Page
# --------------------
@app.route('/predict', methods=["GET", "POST"])
def predict():
    if "username" not in session:
        return redirect(url_for("login"))

    prediction_text = None

    if request.method == "POST":
        # Collect inputs from the form
        try:
            SPX = float(request.form.get("SPX", 0))
            USO = float(request.form.get("USO", 0))
            SLV = float(request.form.get("SLV", 0))
            EURUSD = float(request.form.get("EURUSD", 0))
        except ValueError:
            prediction_text = "Please enter valid numeric values."
            return render_template("gold.html", prediction_text=prediction_text)

        # Dummy prediction logic (replace with your ML model)
        prediction_value = SPX * 0.3 + USO * 0.2 + SLV * 0.4 + EURUSD * 0.1
        prediction_text = f"💰 Predicted Gold Price: {prediction_value:.2f}"

    return render_template("gold.html", prediction_text=prediction_text)

# --------------------
# Logout
# --------------------
@app.route('/logout')
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))

# --------------------
# Home -> Redirect to Login
# --------------------
@app.route('/')
def home():
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
