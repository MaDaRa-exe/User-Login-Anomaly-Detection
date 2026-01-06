from flask import Flask, request, jsonify
from datetime import datetime
from anomaly_detector import LoginTimeAnomalyDetector
from database import get_user_logins, save_login

app = Flask(__name__)
models = {}

@app.route("/login", methods=["POST"])
def login():
    username = request.json.get("username")
    hour = datetime.now().hour

    history = get_user_logins(username)

    model = models.get(username, LoginTimeAnomalyDetector())
    if len(history) >= 5:
        model.train(history)

    anomaly = model.is_anomalous(hour)

    save_login(username, hour)
    models[username] = model

    return jsonify({
        "login_hour": hour,
        "anomalous": anomaly
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
