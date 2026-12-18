
from flask import Flask, render_template, request

app = Flask(__name__)


# HOME PAGE AND CYBER FRAUD DETECTION
@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    risk = ""
    submitted_message = ""

    if request.method == "POST":

        submitted_message = request.form.get("message", "").strip()
        message = submitted_message.lower()

        if not message:
            risk = "NO INPUT"
            result = "Please enter some details."

        else:
            suspicious_words = [
                "urgent",
                "bank account blocked",
                "click this link",
                "send money",
                "account suspended",
                "claim your prize",
                "verify immediately",
                "share otp",
                "remote access",
                "winning prize",
                "free gift",
                "password"
            ]

            found = [
                word for word in suspicious_words
                if word in message
            ]

            if found:
                risk = "HIGH RISK"
                result = (
                    "Potential fraud warning detected! "
                    "Suspicious indicators: "
                    + ", ".join(found)
                )

            else:
                risk = "LOW RISK"
                result = (
                    "No obvious fraud indicators found. "
                    "Always verify the sender and information independently."
                )

    return render_template(
        "index.html",
        result=result,
        risk=risk,
        submitted_message=submitted_message
    )


# ABOUT PAGE
@app.route("/about")
def about():
    return render_template("about.html")


# SERVICES PAGE
@app.route("/services")
def services():
    return render_template("services.html")


# RESOURCES PAGE
@app.route("/resources")
def resources():
    return render_template("resources.html")


# CONTACT PAGE
@app.route("/contact")
def contact():
    return render_template("contact.html")


# RUN APPLICATION
if __name__ == "__main__":
    app.run(debug=True)
