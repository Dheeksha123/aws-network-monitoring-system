import os
import time

server = "8.8.8.8"

while True:
    response = os.system(f"ping -c 1 {server}")

    if response == 0:
        print(f"{server} is UP")
    else:
        print(f"{server} is DOWN")

    time.sleep(5)