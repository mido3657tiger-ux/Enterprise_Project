import os, requests

target = "starbucks.com"
print(f"[*] Starting scan on {target}")

os.system(f"subfinder -d {target} -silent | tee subs.txt")

found = 0
with open("subs.txt", "r") as f:
    lines = f.readlines()

print(f"[*] Found {len(lines)} subdomains")

for line in lines:
    sub = line.strip()
    if not sub:
        continue
    url = "https://" + sub + "//google.com"
    try:
        r = requests.get(url, timeout=3, allow_redirects=False)
        location = r.headers.get('Location', '')
        if r.status_code in [301, 302] and "google.com" in location:
            print(f"[!] FOUND Open Redirect: {url}")
            with open("report.txt", "a") as rep:
                rep.write(f"[VULN] {url}\nStatus: {r.status_code}\nLocation: {location}\n\n")
            found += 1
    except:
        pass

print(f"[*] Done! Found {found} vulnerabilities")
print(f"[*] Results saved in report.txt")
