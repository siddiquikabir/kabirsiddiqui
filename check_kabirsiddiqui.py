# check_kabirsiddiqui.py
import requests
import time
from datetime import datetime

USERNAME = "kabirsiddiqui"            # jis username ko monitor karna hai
CHECK_INTERVAL_SECONDS = 14400        # 4 ghante ke baad check karega (14400 sec)

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
CHECK_URL = f"https://www.instagram.com/{USERNAME}/"

def check_username():
    try:
        r = requests.get(CHECK_URL, headers=HEADERS, timeout=15)
        return r.status_code
    except Exception as e:
        print(f"{datetime.now()}  Request error: {e}")
        return None

def main():
    print(f"{datetime.now()}  Monitoring username: {USERNAME}")
    while True:
        status = check_username()
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if status == 404:
            print(f"[{now}] Username @{USERNAME} appears AVAILABLE! Claim it immediately!")
            with open("username_available.txt", "a") as f:
                f.write(f"{now} - {USERNAME} appears available\n")
            break
        elif status == 200:
            print(f"[{now}] @{USERNAME} still taken. Next check in {CHECK_INTERVAL_SECONDS//3600} hours.")
        else:
            print(f"[{now}] Unexpected status: {status}. Retrying later.")
        time.sleep(CHECK_INTERVAL_SECONDS)

if __name__ == "__main__":
    main()