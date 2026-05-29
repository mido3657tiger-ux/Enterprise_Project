import requests
import sqlite3
import threading
from datetime import datetime

conn = sqlite3.connect('tiger_db.sqlite')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS vulns (id INTEGER PRIMARY KEY, url TEXT, status INTEGER, time TEXT)')

def hunter(target):
    try:
        url = f"http://{target}"
        resp = requests.get(url, timeout=3)
        if resp.status_code in [200, 403]:
            cursor.execute("INSERT INTO vulns (url, status, time) VALUES (?, ?, ?)", (target, resp.status_code, datetime.now().strftime("%H:%M:%S")))
            conn.commit()
            print(f"[+] FOUND: {target} | Status: {resp.status_code}")
    except: pass

targets = ["google.com", "yahoo.com", "github.com", "microsoft.com"]
threads = [threading.Thread(target=hunter, args=(t,)) for t in targets]
for th in threads: th.start()
for th in threads: th.join()
print("--- SCAN COMPLETE. DATA SAVED IN tiger_db.sqlite ---")
