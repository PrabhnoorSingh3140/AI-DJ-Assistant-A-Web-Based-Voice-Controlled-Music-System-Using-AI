from flask import Flask, render_template, request, jsonify
import pywhatkit
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/command", methods=["POST"])
def command():
    data = request.json
    cmd = data.get("command").lower()

    if "play" in cmd:
        song = cmd.replace("play", "")
        pywhatkit.playonyt(song)
        return jsonify({"response": f"Playing {song}"})

    elif "time" in cmd:
        time = datetime.datetime.now().strftime('%H:%M')
        return jsonify({"response": f"Time is {time}"})

    elif "hello" in cmd:
        return jsonify({"response": "Hello, I am your AI DJ"})

    else:
        return jsonify({"response": "Command not recognized"})

if __name__ == "__main__":
    app.run(debug=True)