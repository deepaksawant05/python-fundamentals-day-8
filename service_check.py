# Filename: service_check.py

#!/usr/bin/env python3
services = ["apache2", "docker", "ssh"]

for service in services:
    print(f"Checking {service}")
    
    # In real automation, you would check the actual service status.
    # Here we simulate status for demonstration:
    status = "stopped"  # Example: change to "running" to test
    
    if status != "running":
        print(f"{service} needs attention")
    else:
        print(f"{service} is running")

