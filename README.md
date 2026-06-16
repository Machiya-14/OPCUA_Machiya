# Simple OPC UA Client

This is a minimal OPC UA client project that you can use as a starting point.
It is intended to be linked to the GitHub repository: https://github.com/Machiya-14/OPCUA_Machiya

Usage

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate    # Windows
pip install -r requirements.txt
```

2. Run the client (default endpoint is opc.tcp://localhost:4840):

```bash
python main.py opc.tcp://localhost:4840
```

Linking with your GitHub repo

A simple `setup_repo.cmd` script is included to initialize git, add a remote, and push. The repo at https://github.com/Machiya-14/OPCUA_Machiya is currently empty; you'll need to have push access and be authenticated (e.g., using Git credentials or a PAT).

Be careful when running the push command—authenticate first.
