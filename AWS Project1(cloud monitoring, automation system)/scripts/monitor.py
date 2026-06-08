import os
import time

while True:
    load = os.getloadavg()[0]

    print("CPU Load:", load)

    if load > 2:
        print("WARNING: HIGH CPU!")

    time.sleep(5)