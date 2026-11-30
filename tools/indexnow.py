"""Tell IndexNow search engines (Bing, Yandex, Seznam, Naver, ...) that the
site's pages changed. Free, no account. Run it after publishing changes:

  python tools/indexnow.py            # submit every URL in sitemap.xml
  python tools/indexnow.py --dry-run  # print the request, send nothing

The key file <KEY>.txt at the site root proves we own the host.
"""
import argparse, json, os, re, sys, urllib.request

HOST = "rsvr-apps.github.io"
KEY = "9ff9382558d942d9d1623b0d391a69df"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def urls():
    xml = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    return re.findall(r"<loc>([^<]+)</loc>", xml)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    body = {"host": HOST, "key": KEY, "keyLocation": KEY_LOCATION, "urlList": urls()}
    if a.dry_run:
        print(json.dumps(body, indent=2)); return
    req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow:", r.status, r.reason)  # 200 or 202 = accepted
    except urllib.error.HTTPError as e:
        print("IndexNow error:", e.code, e.reason); sys.exit(1)

if __name__ == "__main__":
    main()
