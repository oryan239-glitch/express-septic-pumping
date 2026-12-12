#!/usr/bin/env python3
"""Submit expresssepticpumping.com URLs to IndexNow (Bing, Yandex, Seznam, Naver, Yep) AFTER a production deploy.

Usage (from the repo root, production only):
  python3 tools/indexnow_submit.py --confirm-production            # every URL in sitemap.xml
  python3 tools/indexnow_submit.py --confirm-production /faq/ /    # only the listed paths

Safety:
  * Refuses to run unless --confirm-production is passed.
  * Refuses to run if robots.txt in this checkout is the preview "Disallow: /" file (PREVIEW=True build).
  * Checks that https://expresssepticpumping.com/<key>.txt is live and contains the key before submitting.
The key is public by design (IndexNow verifies ownership by fetching the key file); it is not a secret.
"""
import glob, json, os, re, sys, urllib.request

HOST = "expresssepticpumping.com"
BASE = "https://" + HOST
ENDPOINT = "https://api.indexnow.org/indexnow"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def find_key():
    for p in glob.glob(os.path.join(ROOT, "*.txt")):
        name = os.path.basename(p)[:-4]
        if re.fullmatch(r"[0-9a-f]{32}", name) and open(p).read().strip() == name:
            return name
    sys.exit("No IndexNow key file (<32-hex>.txt containing the key) found at the repo root.")

def main(argv):
    if "--confirm-production" not in argv:
        sys.exit("Refusing: pass --confirm-production (run only after a production deploy).")
    robots = open(os.path.join(ROOT, "robots.txt")).read()
    if re.search(r"^Disallow:\s*/\s*$", robots, re.M):
        sys.exit("Refusing: robots.txt is the preview build (Disallow: /). Rebuild with PREVIEW=False.")
    key = find_key()
    key_url = f"{BASE}/{key}.txt"
    live = urllib.request.urlopen(key_url, timeout=20).read().decode().strip()
    if live != key:
        sys.exit(f"Refusing: {key_url} is not serving the key yet.")
    paths = [a for a in argv if a.startswith("/")]
    if paths:
        urls = [BASE + p for p in paths]
    else:
        urls = re.findall(r"<loc>([^<]+)</loc>", open(os.path.join(ROOT, "sitemap.xml")).read())
    urls = [u for u in urls if u.startswith(BASE + "/")]
    for i in range(0, len(urls), 10000):
        body = json.dumps({"host": HOST, "key": key, "keyLocation": key_url, "urlList": urls[i:i+10000]}).encode()
        req = urllib.request.Request(ENDPOINT, data=body, headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: HTTP {r.status} for {len(urls[i:i+10000])} URLs")

if __name__ == "__main__":
    main(sys.argv[1:])
