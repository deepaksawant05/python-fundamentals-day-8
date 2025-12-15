import shutil
THRESHOLD = 80
total, used, free = shutil.disk_usage("/")
usage_percent = (used / total) * 100
if usage_percent > THRESHOLD:
    print(f"ALERT: Disk usage is {usage_percent:.2f}%")
else:
    print(f"Disk usage OK: {usage_percent:.2f}%")


