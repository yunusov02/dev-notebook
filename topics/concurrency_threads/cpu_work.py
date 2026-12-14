


from concurrent.futures import ThreadPoolExecutor
import time


def cpu(_=None, n=5_000_000):
    
    s = 0
    
    for i in range(n): s += i
    
    return s



def io(_=None):
    time.sleep(1)
    
    
    
with ThreadPoolExecutor(max_workers=4) as executor:
    print(list(executor.map(cpu, range(4))))
    
    
    
with ThreadPoolExecutor(max_workers=4) as executor:
    print(list(executor.map(cpu, range(4))))
    
    
    
with ThreadPoolExecutor(max_workers=4) as executor:
    print(list(executor.map(io, range(4))))
    