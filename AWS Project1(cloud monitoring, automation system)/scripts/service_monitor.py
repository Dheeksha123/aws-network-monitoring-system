import os
import time

service = "apache2"

while True:
    status = os.system(f"systemctl is-active --quiet {service}")

    if status != 0:
        print("SERVICE DOWN! Restarting...")
        os.system(f"sudo systemctl restart {service}")
        print("Service restarted.")
    else:
        print("Service running normally.")

    time.sleep(10)