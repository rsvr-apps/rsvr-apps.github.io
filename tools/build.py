"""Build the site's HTML pages from the short text below.

    python tools/build.py

Edit the APPS list (and HOME) to change the site, then commit the
generated index.html files. Kept short on purpose: the GitHub repos have
the details.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://rsvr-apps.github.io"
GH = "https://github.com/rsvr-apps"

APPS = [
    {
        "slug": "rsoverlay",
        "name": "RSOverlay",
        "repo": "RSOverlay",
        "version": "0.2.0-beta.11",
        "line": "Your desktop and windows in VR, with a wrist toolbar and a keyboard.",
        "replaces": "XSOverlay",
        "title": "RSOverlay: a free XSOverlay alternative for SteamVR",
        "description": "RSOverlay puts your desktop and windows in VR, with a wrist toolbar, a VR keyboard and voice typing. A free, open-source XSOverlay alternative that imports your XSOverlay settings.",
        "shot": ("rsoverlay-vr-work.webp", "RSOverlay in VR: windows around you and the keyboard below"),
        "points": [
            "Bring any monitor or window into VR and use it with your laser",
            "Wrist toolbar with the time, batteries and music",
            "VR keyboard with voice typing",
            "Imports your XSOverlay settings and button binds",
            "Updates itself",
        ],
        "why": "XSOverlay is paid and closed source, and built on a game engine that takes RAM and CPU your game could use. RSOverlay is one small native program, free and open.",
        "category": "UtilitiesApplication",
    },
    {
        "slug": "rsplayspace",
        "name": "RSPlayspace",
        "repo": "RSPlayspace",
        "version": "0.1.0-beta.4",
        "line": "Move, turn and level your SteamVR playspace.",
        "replaces": "OVR Advanced Settings",
        "title": "RSPlayspace: a free OVR Advanced Settings alternative for moving your playspace",
        "description": "RSPlayspace moves, turns and levels your SteamVR playspace: grab the world, turn, fix the floor, auto-turn at walls. A free, open-source OpenVR Advanced Settings alternative.",
        "shot": ("rsplayspace-dashboard-move.webp", "RSPlayspace in the SteamVR dashboard"),
        "points": [
            "Grab the world and pull yourself around",
            "Snap or smooth turn",
            "Fix the floor height",
            "Auto-turn when you walk up to a wall",
            "Keeps your offset when the headset recenters itself (Steam Frame)",
            "Brings over your OVR Advanced Settings settings",
        ],
        "why": "OVR Advanced Settings is a big settings suite, and I only used it to move my playspace. Headsets that recenter themselves, like the Steam Frame, also need an offset that survives that. RSPlayspace does just that one job.",
        "category": "UtilitiesApplication",
    },
    {
        "slug": "rsfacetracking",
        "name": "RSFaceTracking",
        "repo": "RSFaceTracking",
        "version": "0.1.0-beta.2",
        "line": "Eye and face tracking for VRChat.",
        "replaces": "VRCFaceTracking",
        "title": "RSFaceTracking: a free VRCFaceTracking alternative for VRChat",
        "description": "RSFaceTracking sends eye and face tracking to VRChat from the Steam Frame, Quest Pro, Pico, Vive, PS VR2, Pimax, Varjo and more, or an iPhone or webcam. A free, open-source VRCFaceTracking alternative.",
        "shot": ("rsfacetracking-dashboard-status.webp", "RSFaceTracking showing your eyes and face live"),
        "points": [
            "Works with avatars made for VRCFaceTracking",
            "Steam Frame, Quest Pro, Pico 4 Pro, Vive, PS VR2, Pimax, Varjo, Bigscreen Beyond and more",
            "No headset? An iPhone, Android phone or webcam works too",
            "A window on your desktop and a tab in the SteamVR dashboard",
            "Updates itself",
        ],
        "why": "VRCFaceTracking had a run of buggy releases, needs a separate module for each headset and sends crash reports to a third party. RSFaceTracking is one small app with every headset built in and no telemetry.",
        "category": "UtilitiesApplication",
    },
    {
        "slug": "rsvr-setup",
        "name": "RSVR Setup",
        "repo": "RSVR-Setup",
        "version": "0.1.0-beta.1",
        "line": "Installs any of the three apps in one go.",
        "replaces": None,
        "title": "RSVR Setup: install RSOverlay, RSPlayspace and RSFaceTracking",
        "description": "One installer for RSOverlay, RSPlayspace and RSFaceTracking: tick the apps, press Install. No admin needed; they start with SteamVR.",
        "shot": ("rsvr-setup-setup-fresh.webp", "RSVR Setup with all three apps ticked"),
        "points": [
            "Tick the apps you want and press Install",
            "No administrator needed",
            "They start with SteamVR afterwards",
            "Remove them cleanly any time",
        ],
        "why": "Installing three apps by hand means three downloads and three setups. This does it in one go.",
        "category": "UtilitiesApplication",
    },
]

HOME = {
    "title": "rsvr-apps: free, open-source SteamVR apps",
    "description": "Free, open-source SteamVR apps: alternatives to XSOverlay, OVR Advanced Settings and VRCFaceTracking, written in Rust.",
    "line": "Free, open-source SteamVR apps.",
    "why": [
        "I made these because the tools I used in VR were heavy, closed source, or got in the way. So I rewrote the ones I use, from scratch, in Rust.",
        "They're small, they don't collect anything, and they update themselves.",
    ],
}


def e(s):
    return html.escape(s, quote=True)


def head(title, desc, url, image, rel, extra_ld):
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in extra_ld)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0b0b0d">
<meta name="color-scheme" content="dark">
<link rel="icon" href="{rel}favicon.ico" sizes="any">
<link rel="icon" href="{rel}favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{rel}apple-touch-icon.png">
<link rel="stylesheet" href="{rel}css/site.css">
<meta property="og:type" content="website">
<meta property="og:site_name" content="rsvr-apps">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/{image}">
<meta name="twitter:card" content="summary_large_image">
{ld}
</head>
<body>
<header class="wrap top"><a class="brand" href="{rel or './'}"><img src="{rel}img/rsvr-apps-logo.png" width="28" height="28" alt="">rsvr-apps</a><a href="{GH}">GitHub</a></header>
<main class="wrap">
"""


FOOT = """</main>
<footer class="wrap">Free and open source (MIT or Apache-2.0). This site has no cookies or trackers. <a href="https://github.com/rsvr-apps">github.com/rsvr-apps</a></footer>
</body>
</html>
"""


def app_ld(a):
    return {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": a["name"],
        "url": f"{SITE}/{a['slug']}/",
        "description": a["description"],
        "operatingSystem": "Windows",
        "applicationCategory": a["category"],
        "softwareVersion": a["version"],
        "license": "https://opensource.org/licenses/MIT",
        "downloadUrl": f"{GH}/{a['repo']}/releases",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }


def app_page(a):
    rel = "../"
    shot, alt = a["shot"]
    replaces = f' <span class="muted">Alternative to {e(a["replaces"])}.</span>' if a["replaces"] else ""
    pts = "".join(f"<li>{e(p)}</li>" for p in a["points"])
    body = f"""<p class="crumb"><a href="../">rsvr-apps</a></p>
<img class="logo" src="../img/{a['slug']}-logo.png" width="72" height="72" alt="">
<h1>{e(a['name'])}</h1>
<p class="line">{e(a['line'])}{replaces}</p>
<p class="buttons"><a class="btn" href="{GH}/{a['repo']}/releases">Download</a> <a class="btn ghost" href="{GH}/{a['repo']}">GitHub</a></p>
<p class="muted small">Beta {e(a['version'])} for Windows and SteamVR.</p>
<img class="shot" src="../img/{shot}" width="1280" height="720" alt="{e(alt)}">
<ul>{pts}</ul>
<h2>Why</h2>
<p>{e(a['why'])}</p>
<p class="muted">Everything else (setup, settings, how it works) is on <a href="{GH}/{a['repo']}">GitHub</a>.</p>
"""
    return head(a["title"], a["description"], f"{SITE}/{a['slug']}/", f"{a['slug']}-preview.png", rel, [app_ld(a)]) + body + FOOT


def home_page():
    rows = "".join(
        f"""<li><img src="img/{a['slug']}-logo.png" width="48" height="48" alt=""><div><a class="name" href="{a['slug']}/">{e(a['name'])}</a><span>{e(a['line'])}{(' Alternative to ' + e(a['replaces']) + '.') if a['replaces'] else ''}</span></div></li>"""
        for a in APPS
    )
    why = "".join(f"<p>{e(p)}</p>" for p in HOME["why"])
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "rsvr-apps", "url": SITE + "/", "logo": f"{SITE}/img/rsvr-apps-logo.png", "sameAs": [GH]}
    body = f"""<h1>rsvr-apps</h1>
<p class="line">{e(HOME['line'])}</p>
<p class="buttons"><a class="btn" href="{GH}/RSVR-Setup/releases">Download RSVR Setup</a></p>
<p class="muted small">Pick the apps you want and press Install. Windows and SteamVR.</p>
<ul class="apps">{rows}</ul>
<h2>Why</h2>
{why}
"""
    return head(HOME["title"], HOME["description"], SITE + "/", "og-image.png", "", [org]) + body + FOOT


def not_found():
    body = """<h1>Page not found</h1>
<p class="line">That page doesn't exist (any more).</p>
<p class="buttons"><a class="btn" href="/">rsvr-apps home</a></p>
"""
    # Absolute paths: GitHub Pages serves this for any missing URL.
    page = head("Page not found - rsvr-apps", "Page not found.", SITE + "/404.html", "og-image.png", "/", [])
    return page.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1) + body + FOOT


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(rel)


if __name__ == "__main__":
    write("index.html", home_page())
    write("404.html", not_found())
    for a in APPS:
        write(f"{a['slug']}/index.html", app_page(a))
