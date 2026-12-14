
import threading

import requests
from concurrent.futures import ThreadPoolExecutor, as_completed


urls = [
    "https://www.google.com",
    "https://www.yahoo.com",
    "https://www.bing.com",
]


with ThreadPoolExecutor(max_workers=3) as executor:
    futures = [executor.submit(requests.get, url) for url in urls]
    
    for future in as_completed(futures):
        response = future.result()
        print(f"URL: {response.url}, Status Code: {response.status_code}")
        
        




cache = {}

lock = threading.Lock()



def get_user(user_id):
    
    global cache
    
    if user_id in cache:
        return cache[user_id]
    
    with lock:
        if user_id not in cache:
            cache[user_id] = db.load_user(user_id)
        return cache[user_id]
    
    




seats = {"Ali": None}


def book(seat, user):
    
    with lock:
        free = seats[seat] is None
        
        if free:
            seat[seat] = user
            return True
        
        return False






import logging

log = logging.getLogger(__name__)


with ThreadPoolExecutor(8) as executor:
    
    futures = {executor.submit(send_email, order): order for order in orders}
    
    
    failures = []
    for future in as_completed(futures):
        
        order = futures[future]
        
        try:
            future.result()
        except Exception:
            log.exception("email not sended")
            failures.append(order)
            
            



"""
    
orders: [o1, o2, o3, ... o100]

        ↓ submit

navbat (queue): o1 o2 o3 o4 ... o100

T1 ← o1      T1 tugatdi → navbatdan keyingisini oladi: o9
T2 ← o2      T2 sekin (email server javobi kech)... hali o2 ustida
T3 ← o3      T3 tugatdi → o10
...
T8 ← o8    

"""