r"""Copy brand logos and store screenshots from the app repos into the site,
as optimised WebP (screenshots) / PNG (logos).

Usage: python tools/optimize-images.py
"""
import argparse, os
from PIL import Image

SHOTS = {
    "rsoverlay": ("RSOverlay", ["vr-work", "vr-dashboard", "vr-social", "vr-gaming", "vr-wrist-compact", "vr-wrist-expanded"]),
    "rsplayspace": ("RSPlayspace", ["dashboard-move", "dashboard-turn", "dashboard-autoturn", "dashboard-floor", "dashboard-profiles"]),
    "rsfacetracking": ("RSFaceTracking", ["dashboard-status", "dashboard-sources", "dashboard-sources-more", "dashboard-sources-phone", "dashboard-settings"]),
    "rsvr-setup": ("RSVR-Setup", ["setup-main", "setup-fresh", "setup-installing", "setup-steamvr-running", "setup-remove"]),
}
LOGOS = {
    "rsoverlay": ("RSOverlay", "rsoverlay-logo-1024.png"),
    "rsplayspace": ("RSPlayspace", "rsplayspace-logo-1024.png"),
    "rsfacetracking": ("RSFaceTracking", "rsfacetracking-logo-1024.png"),
    "rsvr-setup": ("RSVR-Setup", "rsvr-setup-logo-1024.png"),
    "rsvr-apps": ("RSOverlay", "rsvr-apps-logo-1024.png"),
}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=r"E:\github")
    a = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = os.path.join(root, "img")
    os.makedirs(out, exist_ok=True)
    for slug, (repo, name) in LOGOS.items():
        im = Image.open(os.path.join(a.src, repo, "docs", "brand", name)).convert("RGBA")
        im.resize((256, 256), Image.LANCZOS).save(os.path.join(out, f"{slug}-logo.png"), optimize=True)
        if slug == "rsvr-apps":
            im.resize((180, 180), Image.LANCZOS).save(os.path.join(root, "apple-touch-icon.png"), optimize=True)
            im.resize((48, 48), Image.LANCZOS).save(os.path.join(root, "favicon.png"), optimize=True)
            im.save(os.path.join(root, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
    for slug, (repo, names) in SHOTS.items():
        for n in names:
            im = Image.open(os.path.join(a.src, repo, "docs", "store", n + ".png")).convert("RGB")
            im = im.resize((1280, round(im.height * 1280 / im.width)), Image.LANCZOS)
            dst = os.path.join(out, f"{slug}-{n}.webp")
            im.save(dst, "WEBP", quality=80, method=6)
            print(dst, os.path.getsize(dst) // 1024, "KB")

if __name__ == "__main__":
    main()
