from flask import Flask, render_template, Response
import time
import json
import random

app = Flask(__name__)

NUM_PLCS = 6
UPDATE_INTERVAL = 1.0

# Simulate PLC state tracking
plc_values = {f"PLC-{i+1}": 50 + random.uniform(-5, 5) for i in range(NUM_PLCS)}


def generate_states():
    while True:
        states = []
        for i in range(NUM_PLCS):
            plc_id = f"PLC-{i+1}"
            # Simulate realistic data with slight fluctuations
            plc_values[plc_id] += random.uniform(-2, 2)
            plc_values[plc_id] = max(0, min(100, plc_values[plc_id]))  # Clamp 0-100
            
            states.append({
                "id": plc_id,
                "value": round(plc_values[plc_id], 1),
                "status": "OK" if random.random() > 0.05 else "Warning",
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
