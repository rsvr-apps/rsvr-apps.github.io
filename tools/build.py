"""Build the site's HTML pages from the text below.

    python tools/build.py

Edit APPS / HOME to change the site, then commit the generated .html
files. Keep the wording plain and short: show what each app does with
screenshots and a few grouped points; the GitHub repos have the details.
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
        "version": "0.2.0-beta.12",
        "line": "Your desktop and windows in VR, with a wrist toolbar, a keyboard and voice typing.",
        "replaces": "XSOverlay",
        "replaces_paid": True,
        "title": "RSOverlay: a free XSOverlay alternative for SteamVR",
        "description": "RSOverlay puts your desktop and windows in VR, with a wrist toolbar, a VR keyboard and voice typing. A free, open-source XSOverlay alternative that imports your XSOverlay settings.",
        "shot": ("rsoverlay-vr-work.webp", "RSOverlay in VR: windows around you, the wrist toolbar and the keyboard"),
        "teaser": ["Any monitor or window in VR", "Clock, music and batteries on your wrist", "Keyboard with voice typing"],
        "sections": [
            ("Windows in VR", [
                "Mirror any monitor or a single window, several at once",
                "Click, drag and scroll on the real window with your laser",
                "Make a window see-through to keep an eye on the game",
                "Pin windows to the world, your head or a hand; snap them into a wall",
                "Save layouts that also put your desktop windows back where they were",
            ]),
            ("On your wrist", [
                "Clock and music controls",
                "Battery levels for your headset, controllers and trackers, with time left",
                "CPU, GPU, RAM, VRAM and VR frame rate, red when the game falls behind",
                "You pick what it shows and arrange it in VR",
            ]),
            ("Keyboard", [
                "Uses your own keyboard layout; keys really hold down, so it works in games",
                "Voice typing in many languages, run on your graphics card so the CPU stays free",
                "VRChat chatbox mode",
                "Silent mode with haptics only",
            ]),
            ("And", [
                "Notifications from apps like VRCX work unchanged (same API as XSOverlay)",
                "Shows its own CPU, RAM and GPU use",
                "Updates itself",
            ]),
        ],
        "coming": "Coming from XSOverlay? RSOverlay imports your XSOverlay settings and controller binds.",
        "gallery": [
            ("rsoverlay-vr-gaming.webp", "A guide next to your wrist toolbar while you play"),
            ("rsoverlay-vr-social.webp", "VRChat chatbox and the keyboard"),
            ("rsoverlay-vr-wrist-compact.webp", "The wrist toolbar"),
            ("rsoverlay-vr-dashboard.webp", "The dashboard: music, PC performance and batteries"),
        ],
        "why": "XSOverlay is paid and closed source. I wanted an overlay anyone can use for free, read and fix, and that shows its own CPU, RAM and GPU use, so you can check it isn't slowing your game.",
    },
    {
        "slug": "rsplayspace",
        "name": "RSPlayspace",
        "repo": "RSPlayspace",
        "version": "0.1.0-beta.5",
        "line": "Move, turn and level your SteamVR playspace.",
        "replaces": "OVR Advanced Settings",
        "title": "RSPlayspace: an OVR Advanced Settings alternative for moving your playspace",
        "description": "RSPlayspace moves, turns and levels your SteamVR playspace: grab the world, turn, fix the floor, auto-turn at walls. Free and open source: an alternative to OpenVR Advanced Settings.",
        "shot": ("rsplayspace-dashboard-move.webp", "RSPlayspace's Move page in the SteamVR dashboard"),
        "teaser": ["Grab the world and pull yourself around", "Snap, smooth and auto-turn", "Fix your floor height"],
        "sections": [
            ("Move", [
                "Hold the grab button and pull the world around you, hand over hand",
                "Optionally turn the world with your wrist",
                "See and nudge your offset in 10 cm steps",
                "Save offsets by name and bring the last one back at start",
            ]),
            ("Turn", [
                "Snap or smooth turn, bound in SteamVR's controller bindings",
                "Auto-turn: walk up to a wall and the world turns with you",
                "It turns the way that untwists your cable, and counts your turns",
            ]),
            ("Floor", [
                "Lay a controller on the floor and press Fix floor",
                "Undo puts your room setup back exactly as it was",
            ]),
            ("Headsets that recenter themselves", [
                "The Steam Frame and other inside-out headsets recenter on their own",
                "RSPlayspace keeps your offset through that",
            ]),
        ],
        "coming": "Coming from OVR Advanced Settings? Your settings and saved offsets come over on first start, and RSPlayspace can turn OVRAS's autostart off so the two don't fight.",
        "gallery": [
            ("rsplayspace-dashboard-turn.webp", "Snap and smooth turn"),
            ("rsplayspace-dashboard-autoturn.webp", "Auto-turn at walls"),
            ("rsplayspace-dashboard-floor.webp", "Fix floor"),
            ("rsplayspace-dashboard-profiles.webp", "Saved offsets"),
        ],
        "why": "OVR Advanced Settings is a big settings suite, and I only used it to move my playspace. Headsets that recenter themselves, like the Steam Frame, also need an offset that survives that. RSPlayspace does just that one job.",
    },
    {
        "slug": "rsfacetracking",
        "name": "RSFaceTracking",
        "repo": "RSFaceTracking",
        "version": "0.1.0-beta.3",
        "line": "Eye and face tracking for your VRChat avatar.",
        "replaces": "VRCFaceTracking",
        "title": "RSFaceTracking: a VRCFaceTracking alternative for VRChat",
        "description": "RSFaceTracking sends eye and face tracking to VRChat from the Steam Frame, Quest Pro, Pico, Vive, PS VR2, Pimax, Varjo and more, or an iPhone or webcam. Free and open source: an alternative to VRCFaceTracking.",
        "shot": ("rsfacetracking-dashboard-status.webp", "RSFaceTracking showing your eyes and face live"),
        "teaser": ["Every popular headset built in", "Works with VRCFaceTracking avatars", "Live preview of your eyes and face"],
        "sections": [
            ("Headsets", [
                "Steam Frame, Bigscreen Beyond 2e, Quest Pro, PICO 4 Pro",
                "Vive Pro Eye, Vive Facial Tracker, Focus 3, XR Elite, Focus Vision",
                "PS VR2, Pimax Crystal, Varjo, EyeTrackVR",
                "All built in: nothing extra to install per headset",
            ]),
            ("Your avatar", [
                "Avatars made for VRCFaceTracking work unchanged",
                "Avatars with VRChat's own face tracking work too",
                "Avatars with neither still get eye tracking",
                "Smoothing for eyes and face, so they move like real ones, not jittery",
            ]),
            ("No headset tracking?", [
                "Try it on a desktop avatar with an iPhone, an Android phone or a webcam",
            ]),
            ("The app", [
                "A window on your desktop and a tab in the SteamVR dashboard",
                "Starts and closes with SteamVR",
                "No telemetry; updates itself",
            ]),
        ],
        "coming": "Coming from VRCFaceTracking? No modules to install. Just quit VRCFaceTracking first, as both use the same ports.",
        "note": "Tested on the Steam Frame so far; the other headsets are built from their published formats and should work. Reports welcome on GitHub.",
        "gallery": [
            ("rsfacetracking-dashboard-sources.webp", "Sources: each headset shows if it's connected"),
            ("rsfacetracking-dashboard-sources-more.webp", "More headsets"),
            ("rsfacetracking-dashboard-sources-phone.webp", "Phone and webcam sources"),
            ("rsfacetracking-dashboard-settings.webp", "Settings"),
        ],
        "why": "VRCFaceTracking had a run of buggy releases, needs a separate module for each headset and sends crash reports to a third party. RSFaceTracking is one small app with every headset built in and no telemetry.",
    },
    {
        "slug": "rsvr-setup",
        "name": "RSVR Setup",
        "repo": "RSVR-Setup",
        "version": "0.1.0-beta.2",
        "line": "Installs any of the three apps in one go.",
        "replaces": None,
        "title": "RSVR Setup: install RSOverlay, RSPlayspace and RSFaceTracking",
        "description": "One installer for RSOverlay, RSPlayspace and RSFaceTracking: tick the apps, press Install. No admin needed; they start with SteamVR.",
        "shot": ("rsvr-setup-setup-fresh.webp", "RSVR Setup with all three apps ticked"),
        "tall": True,
        "teaser": ["Tick the apps, press Install", "No administrator needed", "They start with SteamVR"],
        "sections": [
            ("Install", [
                "Shows each app's installed and latest version",
                "Tick the ones you want and press Install or Update",
                "Installs for your user only, no administrator",
                "Adds them to SteamVR so they start with it, and to the Start menu",
            ]),
            ("Remove", [
                "Takes an app off cleanly, from here or from Windows' Apps list",
                "Keeps your settings unless you tick the box",
            ]),
        ],
        "coming": None,
        "gallery": [
            ("rsvr-setup-setup-installing.webp", "Installing"),
            ("rsvr-setup-setup-main.webp", "Installed, with an update waiting"),
        ],
        "why": "Installing three apps by hand means three downloads and three setups. This does it in one go.",
    },
]

HOME = {
    "title": "rsvr-apps: free, open-source SteamVR apps",
    "description": "Free, open-source SteamVR apps: alternatives to XSOverlay, OVR Advanced Settings and VRCFaceTracking, written in Rust.",
    "line": "Free, open-source apps for SteamVR: an overlay, a playspace mover and face tracking.",
    "promises": [
        ("Free", "No price, no ads, no account."),
        ("Light", "Small native programs that leave your PC for the game."),
        ("Private", "No telemetry. The only thing that goes online is the update check."),
        ("Plug and play", "They start with SteamVR and update themselves."),
    ],
    "why": [
        "I made these because the tools I used in VR were heavy, closed source, or got in the way. So I rewrote the ones I use, from scratch, in Rust.",
    ],
}


def alt_label(a, bold=False):
    """'Free alternative to X' only where X is paid (XSOverlay); the others
    (OVR Advanced Settings, VRCFaceTracking) are free too."""
    name = f"**{a['replaces']}**" if bold else e(a["replaces"])
    return ("Free alternative to " if a.get("replaces_paid") else "Alternative to ") + name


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
<header class="wrap top"><a class="brand" href="{rel or './'}"><img src="{rel}img/rsvr-apps-logo.png" width="28" height="28" alt="">rsvr-apps</a><nav>{nav(rel)}</nav></header>
<main class="wrap">
"""


def nav(rel):
    links = "".join(f'<a href="{rel}{a["slug"]}/">{e(a["name"])}</a>' for a in APPS[:3])
    return links + f'<a href="{GH}">GitHub</a>'


FOOT = """</main>
<footer class="wrap">Free and open source (MIT or Apache-2.0). Windows and SteamVR. This site has no cookies or trackers. <a href="https://github.com/rsvr-apps">github.com/rsvr-apps</a></footer>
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
        "applicationCategory": "UtilitiesApplication",
        "softwareVersion": a["version"],
        "license": "https://opensource.org/licenses/MIT",
        "downloadUrl": f"{GH}/{a['repo']}/releases",
        "screenshot": f"{SITE}/img/{a['shot'][0]}",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }


def img(src, alt, cls, tall=False):
    h = 1247 if tall else 720
    return f'<img class="{cls}" src="{src}" width="1280" height="{h}" alt="{e(alt)}" loading="lazy">'


def app_page(a):
    shot, alt = a["shot"]
    replaces = f'<p class="alt">{alt_label(a)}</p>' if a["replaces"] else ""
    secs = "".join(
        f'<section class="feat"><h3>{e(h)}</h3><ul>{"".join(f"<li>{e(p)}</li>" for p in pts)}</ul></section>'
        for h, pts in a["sections"]
    )
    coming = f'<p class="coming">{e(a["coming"])}</p>' if a.get("coming") else ""
    note = f'<p class="muted small">{e(a["note"])}</p>' if a.get("note") else ""
    gallery = "".join(
        f'<figure>{img("../img/" + s, c, "", a.get("tall", False))}<figcaption>{e(c)}</figcaption></figure>'
        for s, c in a["gallery"]
    )
    tall = " tall" if a.get("tall") else ""
    body = f"""<div class="hero">
<img class="logo" src="../img/{a['slug']}-logo.png" width="72" height="72" alt="">
<div><h1>{e(a['name'])}</h1>{replaces}</div>
</div>
<p class="line">{e(a['line'])}</p>
<p class="buttons"><a class="btn" href="{GH}/{a['repo']}/releases">Download</a><a class="btn ghost" href="{GH}/{a['repo']}">GitHub</a></p>
<p class="muted small">Free beta {e(a['version'])} · Windows · SteamVR · or get it with <a href="../rsvr-setup/">RSVR Setup</a></p>
<img class="shot{tall}" src="../img/{shot}" width="1280" height="{1247 if a.get('tall') else 720}" alt="{e(alt)}">
<h2>What it does</h2>
<div class="feats">{secs}</div>
{coming}{note}
<h2>Screenshots</h2>
<div class="gallery{tall}">{gallery}</div>
<h2>Why I made it</h2>
<p>{e(a['why'])}</p>
<p class="buttons"><a class="btn" href="{GH}/{a['repo']}/releases">Download {e(a['name'])}</a></p>
<p class="muted small">Setup, every setting and how it works: <a href="{GH}/{a['repo']}#readme">the README on GitHub</a>.</p>
"""
    page = body.replace(" · or get it with <a href=\"../rsvr-setup/\">RSVR Setup</a>", "") if a["slug"] == "rsvr-setup" else body
    return head(a["title"], a["description"], f"{SITE}/{a['slug']}/", f"{a['slug']}-preview.png", "../", [app_ld(a)]) + page + FOOT


def home_page():
    cards = "".join(
        f"""<a class="card" href="{a['slug']}/"><img class="thumb{' tall' if a.get('tall') else ''}" src="img/{a['shot'][0]}" width="1280" height="{1247 if a.get('tall') else 720}" alt="" loading="lazy"><div class="body"><div class="title"><img src="img/{a['slug']}-logo.png" width="36" height="36" alt=""><b>{e(a['name'])}</b></div><p>{e(a['line'])}</p><ul>{''.join(f'<li>{e(t)}</li>' for t in a['teaser'])}</ul>{f'<p class="alt">{alt_label(a)}</p>' if a['replaces'] else ''}</div></a>"""
        for a in APPS
    )
    promises = "".join(f"<div><b>{e(t)}</b><span>{e(d)}</span></div>" for t, d in HOME["promises"])
    why = "".join(f"<p>{e(p)}</p>" for p in HOME["why"])
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "rsvr-apps", "url": SITE + "/", "logo": f"{SITE}/img/rsvr-apps-logo.png", "sameAs": [GH]}
    body = f"""<h1>rsvr-apps</h1>
<p class="line">{e(HOME['line'])}</p>
<p class="buttons"><a class="btn" href="{GH}/RSVR-Setup/releases">Download RSVR Setup</a></p>
<p class="muted small">One installer: pick the apps you want and press Install. Or download each app on its own page.</p>
<div class="promises">{promises}</div>
<div class="cards">{cards}</div>
<h2>Why I made these</h2>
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


# ---- READMEs -------------------------------------------------------------
# Each app repo's README starts with the same intro as its site page,
# between these markers; everything after the end marker is the repo's own
# reference text. `python tools/build.py --readmes` rewrites the intros
# (repos checked out next to this one: ../RSOverlay etc.).
START = "<!-- intro: generated by rsvr-apps.github.io/tools/build.py; edit it there -->"
END = "<!-- /intro -->"

STATUS = {
    "rsoverlay": "Early testing. A Steam release is planned.",
    "rsplayspace": "Public beta. Tested on a Steam Frame (with its own and Index controllers); other headsets are covered by simulated tests and should work.",
    "rsfacetracking": "Early beta. Tested on a Steam Frame; the other headsets are built from their published formats and should work.",
    "rsvr-setup": "Beta.",
}


def repo_img(a, site_name):
    # Site images are <slug>-<name>.webp; the repos keep docs/store/<name>.png.
    return "docs/store/" + site_name[len(a["slug"]) + 1:].rsplit(".", 1)[0] + ".png"


def readme_intro(a):
    rel = f"{GH}/{a['repo']}/releases"
    tags = ([alt_label(a, bold=True)] if a["replaces"] else [])
    tags += ([] if a.get("replaces_paid") else ["Free"]) + ["Windows", "SteamVR", "MIT OR Apache-2.0"]
    links = f"**[Download]({rel})** · [Website]({SITE}/{a['slug']}/)"
    if a["slug"] != "rsvr-setup":
        links += f" · or install with [RSVR Setup]({GH}/RSVR-Setup/releases)"
    out = [
        START,
        f'<p align="center"><img src="docs/brand/{a["slug"]}-logo-1024.png" width="96" alt=""></p>',
        "",
        f"# {a['name']}",
        "",
        f"**{a['line']}**",
        "",
        " · ".join(tags),
        "",
        links,
        "",
        f"> {STATUS[a['slug']]} Reports welcome: [issues]({GH}/{a['repo']}/issues).",
        "",
        f"![{a['shot'][1]}]({repo_img(a, a['shot'][0])})",
        "",
        "## What it does",
        "",
    ]
    for h, pts in a["sections"]:
        out += [f"**{h}**", ""] + [f"- {p}" for p in pts] + [""]
    if a.get("coming"):
        out += [f"> {a['coming']}", ""]
    g = a["gallery"]
    out += ["## Screenshots", ""]
    for i in range(0, len(g), 2):
        pair = g[i:i + 2]
        if i == 0:
            out += ["| " + " | ".join(" " for _ in pair) + " |", "|" + "---|" * len(pair)]
        out.append("| " + " | ".join(f"![{c}]({repo_img(a, s)})<br>{c}" for s, c in pair) + " |")
    out += ["", "## Why I made it", "", a["why"], "", END]
    return "\n".join(out) + "\n"


def write_readme(a, repos):
    p = os.path.join(repos, a["repo"], "README.md")
    s = open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in s else "\n"
    s = s.replace("\r\n", "\n")
    i, j = s.find(START), s.find(END)
    assert i != -1 and j > i, f"{p}: intro markers missing"
    s = s[:i] + readme_intro(a) + "\n" + s[j + len(END):].lstrip("\n")
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s.replace("\n", nl))
    print(p)


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(rel)


if __name__ == "__main__":
    import sys
    if "--readmes" in sys.argv:
        for a in APPS:
            write_readme(a, os.path.dirname(ROOT))
        sys.exit()
    write("index.html", home_page())
    write("404.html", not_found())
    for a in APPS:
        write(f"{a['slug']}/index.html", app_page(a))
