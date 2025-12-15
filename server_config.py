server_name = "prod-app-01"
cpu_threshold = 80
ports = [80, 443, 22]
service_status = {
    "apache2": "running",
    "docker": "running",
    "ssh": "active"
}

print("Server Name:", server_name)
print("CPU Threshold:", cpu_threshold)
print("Ports:", ports)
print("Service Status:", service_status)
