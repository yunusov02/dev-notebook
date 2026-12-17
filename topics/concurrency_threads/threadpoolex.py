"""ThreadPoolExecutor in practice: requests, cache, booking, error handling.

Run: python threadpoolex.py     (the first example needs the internet)
"""

import logging
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

log = logging.getLogger(__name__)


# --- 1. Several HTTP requests at the same time ---

urls = [
    "https://www.google.com",
    "https://www.yahoo.com",
    "https://www.bing.com",
]


def fetch_all():

    with ThreadPoolExecutor(max_workers=3) as executor:
        # always set a timeout: without it one dead server blocks a thread forever
        futures = {executor.submit(requests.get, url, timeout=10): url for url in urls}

        for future in as_completed(futures):      # the fastest answer comes first
            try:
                response = future.result()
                print(f"URL: {response.url}, Status Code: {response.status_code}")
            except requests.RequestException as e:
                print(f"URL: {futures[future]}, failed: {e}")


# --- 2. Cache: load each user only once (double-checked locking) ---

cache = {}
cache_lock = threading.Lock()


def load_user(user_id):
    print(f"loading user {user_id} from the database")
    time.sleep(0.1)
    return {"id": user_id}


def get_user(user_id):

    if user_id in cache:                 # fast path, no lock
        return cache[user_id]

    with cache_lock:
        if user_id not in cache:         # check again: another thread may have loaded it
            cache[user_id] = load_user(user_id)
        return cache[user_id]


# --- 3. Booking: "check" and "write" must be one step ---

seats = {"A1": None}
seats_lock = threading.Lock()


def book(seat, user):

    with seats_lock:                     # without the lock two users can both see a free seat
        free = seats[seat] is None

        if free:
            seats[seat] = user
            return True

        return False


# --- 4. Many tasks, and one error must not stop the rest ---

def send_email(order):
    if order == 3:
        raise ConnectionError("email server did not answer")


def send_all(orders):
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

    failures = []

    with ThreadPoolExecutor(max_workers=8) as executor:

        futures = {executor.submit(send_email, order): order for order in orders}

        for future in as_completed(futures):

            order = futures[future]

            try:
                future.result()          # the error from the thread is raised here
            except Exception:
                log.exception("email for order %s was not sent", order)
                failures.append(order)

    return failures


if __name__ == "__main__":
    fetch_all()

    with ThreadPoolExecutor(max_workers=5) as executor:
        print(list(executor.map(get_user, [1, 1, 1, 2, 2])))

    with ThreadPoolExecutor(max_workers=2) as executor:
        print(list(executor.map(book, ["A1", "A1"], ["Ali", "Vali"])), seats)

    print("failed orders:", send_all(range(1, 11)))
