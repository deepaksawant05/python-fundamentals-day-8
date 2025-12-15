import subprocess

#Check status of ssh service
result = subprocess.run(
    ["systemctl", "status", "ssh"],
    capture_output=True,
    text=True
)

#Print the full output
print(result.stdout)

