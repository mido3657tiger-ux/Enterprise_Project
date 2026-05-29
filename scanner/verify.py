import requests

vulns = [
    "https://shop.starbucks.com//google.com",
    "https://app.starbucks.com//google.com", 
    "https://stories.starbucks.com//google.com",
    "https://www.athome.starbucks.com//google.com",
]

print("[*] Verifying real Open Redirects...")
real_vulns = []

for url in vulns:
    try:
        r = requests.get(url, timeout=5, allow_redirects=True)
        final = r.url
        if "google.com" in final and "starbucks.com" not in final:
            print(f"[✓] REAL VULN: {url}")
            print(f"    Final URL: {final}")
            real_vulns.append(url)
        else:
            print(f"[✗] FALSE POSITIVE: {url}")
            print(f"    Final URL: {final}")
    except Exception as e:
        print(f"[!] Error: {url} - {e}")

print(f"\n[*] Real vulnerabilities: {len(real_vulns)}")
for v in real_vulns:
    print(f"    {v}")
