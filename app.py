
from flask import Flask, render_template, request

app = Flask(__name__)

scenarios = {
    "urgent_message": {
        "title": "Urgent Account Warning",
        "message": "Your account will be suspended in 30 minutes. Confirm your information using the link in this message.",
        "options": [
            ("verify", "Verify through an official channel"),
            ("click", "Click the link immediately"),
            ("reply", "Reply with the requested information")
        ],
        "feedback": {
            "verify": ("Good decision!", "You chose to verify independently. Urgency and unexpected requests are common warning signs.", True),
            "click": ("Be careful!", "Clicking an unexpected link may expose you to phishing. Verify the sender independently first.", False),
            "reply": ("Be careful!", "Never share sensitive information in response to an unexpected message. Verify the request through an official channel.", False)
        }
    }
}

@app.route("/", methods=["GET", "POST"])
def home():
    scenario = scenarios["urgent_message"]
    result = None

    if request.method == "POST":
        answer = request.form.get("answer")
        result = scenario["feedback"].get(answer)

    return render_template("index.html", scenario=scenario, result=result)

if __name__ == "__main__":
    app.run()
