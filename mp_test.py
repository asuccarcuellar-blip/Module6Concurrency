
"""

mp_test.py
Author: Andrés Succar
Description: Creates three separate processes that each wait 
a random amount of time and print the current time.


"""

import multiprocessing
import time
import random
from datetime import datetime

def print_time():
    wait = random.uniform(0, 1)
    time.sleep(wait)
    current_time = datetime.now().strftime('%H:%M:%S.%f')
    print(f"Process {multiprocessing.current_process().name} waited {wait:.2f}s - Current time: {current_time}")

if __name__ == '__main__':
    processes = []

    for i in range(3):
        p = multiprocessing.Process(target=print_time, name=f'Process-{i+1}')
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("All processes completed.")