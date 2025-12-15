import shutil
import json

THRESHOLD = 80

total, used, free = shutil.disk_usage("/")

usage_percent = (used / total) * 100

result = {
    "disk": "/",
    "usage_percent": round(usage_percent, 2),
    "status": "OK"
}

if usage_percent > THRESHOLD:
    result["status"] = "WARNING"

print(json.dumps(result, indent=2))
