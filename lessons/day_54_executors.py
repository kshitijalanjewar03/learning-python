# ThreadPoolExecutor
from concurrent.futures import ThreadPoolExecutor
import time
def task(n):
    time.sleep(0.1)
    return n * 2
with ThreadPoolExecutor(max_workers=2) as executor:
    results = list(executor.map(task, [1, 2, 3]))
    print(results)
