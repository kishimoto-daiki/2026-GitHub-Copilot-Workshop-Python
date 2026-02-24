from flask import Flask, render_template, jsonify, request

from timer import PomodoroTimer


app = Flask(__name__)

timer = PomodoroTimer()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/timer", methods=["GET"])
def get_timer():
    return jsonify(timer.get_state())


@app.route("/api/timer/start", methods=["POST"])
def start_timer():
    mode = request.args.get("mode")
    timer.start(mode)
    return jsonify({"status": "started"})


@app.route("/api/timer/stop", methods=["POST"])
def stop_timer():
    timer.stop()
    return jsonify({"status": "stopped"})


@app.route("/api/timer/reset", methods=["POST"])
def reset_timer():
    timer.reset()
    return jsonify({"status": "reset"})


if __name__ == "__main__":
    app.run(debug=True)
