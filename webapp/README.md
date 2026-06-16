# Simple PLC Simulation Webapp

This small Flask app simulates live data transfers between multiple PLCs using Server-Sent Events (SSE).

Run locally:

```powershell
cd simple_opcua_client/webapp
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000 in your browser.
