from flask import Flask, render_template, Response
import time
import json
import random

app = Flask(__name__)

NUM_PLCS = 4
UPDATE_INTERVAL = 1.0


def generate_states():
    while True:
        states = []
        for i in range(NUM_PLCS):
            states.append({
                "id": f"PLC-{i+1}",
                "value": round(random.uniform(0, 100), 2),
                "status": "OK",
                "timestamp": time.time()
            })
        yield f"data: {json.dumps(states)}\n\n"
        time.sleep(UPDATE_INTERVAL)


@app.route("/")
def index():
    return render_template("index.html")


@app.route('/stream')
def stream():
    return Response(generate_states(), mimetype='text/event-stream')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True, threaded=True)
