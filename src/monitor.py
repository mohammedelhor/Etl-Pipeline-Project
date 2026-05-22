import json
import os
from datetime import datetime

STATUS_FILE = "logs/status.json"

def write_status(status, message):
    data = {
        "status": status,
        "message": message,
        "timestamp": str(datetime.now())
    }

    os.makedirs("logs", exist_ok=True)

    with open(STATUS_FILE, "w") as f:
        json.dump(data, f, indent=4)