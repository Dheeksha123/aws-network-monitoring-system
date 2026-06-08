import psutil
import time
from datetime import datetime

while True:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent

    current_time = datetime.now()

    print(f"\nTime: {current_time}")
    print(f"CPU Usage: {cpu}%")
    print(f"Memory Usage: {memory}%")

    if cpu > 80:
        print("WARNING: HIGH CPU USAGE!")

    if memory > 80:
        print("WARNING: HIGH MEMORY USAGE!")

    time.sleep(5)