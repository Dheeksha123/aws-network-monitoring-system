import psutil
import time
from datetime import datetime

log_file = "system_logs.txt"

while True:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent

    current_time = datetime.now()

    log_message = f"{current_time} | CPU: {cpu}% | Memory: {memory}%\n"

    print(log_message)

    with open(log_file, "a") as file:
        file.write(log_message)

    time.sleep(5)