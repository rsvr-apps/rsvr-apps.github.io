"""Build the site's HTML pages from the text below.

    python tools/build.py

Edit APPS / HOME to change the site, then commit the generated .html
files. Keep the wording plain and short: show what each app does with
screenshots and a few grouped points; the GitHub repos have the details.
"""
import html
import json
import os
import subprocess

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
        "title": "RSOverlay: your desktop and windows in SteamVR",
        "description": "RSOverlay puts your desktop and windows in VR, with a wrist toolbar, a VR keyboard and voice typing. Free and open source, and light on your PC.",
        "shot": ("rsoverlay-vr-work.webp", "Both your monitors in VR, with a full-size keyboard"),
        # A video for the site, an animated picture (docs/store/) for the README.
        "video": ("rsoverlay-tour.mp4", "rsoverlay-tour-poster.webp", "tour.webp", "RSOverlay in VR: monitors around you, music and lyrics on your wrist, and a keyboard"),
        "teaser": ["Any monitor or window in VR", "Clock, music and batteries on your wrist", "Keyboard with voice typing"],
        "sections": [
            ("Windows in VR", [
                "Mirror any monitor or a single window, several at once",
                "Click, drag and scroll on the real window with your laser",
                "Make a window see-through to keep an eye on the game",
                "Windows open in front of you, wherever you turned or walked",
                "Pin windows to the world, your head or a hand; snap them into a wall",
                "Angle a window in place so it faces you, or stretch it to fit more",
                "Save layouts that also put your desktop windows back where they were",
                "Grid: gather every window into tidy rows in front of you",
                "Crop a window to just the part you need",
                "DJ layout: rekordbox or Serato at deck height in front of you",
            ]),
            ("On your wrist", [
                "Clock and music controls",
                "Lyrics that roll along with the song, for Spotify, Apple Music and other players and music sites",
                "VRChat's server status, and an alert when VRChat reports a problem",
                "Battery levels for your headset, controllers and trackers, with time left",
                "CPU, GPU, RAM, VRAM and VR frame rate, red when the game falls behind",
                "You pick what it shows and arrange it in VR",
            ]),
            ("Performance log", [
                "Optional: records how each game ran, with average fps, 1% low and a graph",
                "CPU and GPU frame times, reprojection, load and GPU temperature",
                "A CSV per session; nothing leaves your PC",
            ]),
            ("Keyboard", [
                "Uses your own keyboard layout; keys really hold down, so it works in games",
                "Opens where you had it around you, wherever you turned or walked",
                "Voice typing in many languages, run on your graphics card so the CPU stays free",
                "VRChat chatbox mode",
                "Silent mode with haptics only",
                "Saved keyboard set-ups that follow your view or go with a layout",
            ]),
            ("And", [
                "Notifications from apps like VRCX, also from your phone if you allow it",
                "Shortcuts on your joystick or HOTAS for sims; Discord mute and deafen on the wrist",
                "Spacing presets and saved looks you can switch between",
                "Runs on Linux and on the Steam Frame itself; settings sync between your Frame and PC",
                "In English, German, French, Spanish, Portuguese, Japanese, Russian, Chinese and Korean",
                "Colour themes, or make your own in a small text file",
                "Shows its own CPU, RAM and GPU use",
                "Updates itself",
            ]),
        ],
        "gallery": [
            ("rsoverlay-vr-work.webp", "Both your monitors in VR, with a full-size keyboard"),
            ("rsoverlay-vr-gaming.webp", "A guide next to your wrist toolbar while you play"),
            ("rsoverlay-vr-social.webp", "Chat, the keyboard, VRChat's server status and your notifications"),
            ("rsoverlay-vr-wrist-compact.webp", "Your wrist: music with lyrics, batteries and your PC"),
            ("rsoverlay-vr-wrist-expanded.webp", "More opens every button and your saved layouts"),
            ("rsoverlay-vr-dashboard.webp", "The dashboard: music, PC performance and batteries"),
        ],
        "why": "I wanted an overlay anyone can use for free, read and fix, and that shows its own CPU, RAM and GPU use, so you can check it isn't slowing your game.",
    },
    {
        "slug": "rsplayspace",
        "name": "RSPlayspace",
        "repo": "RSPlayspace",
        "version": "0.1.0-beta.5",
        "line": "Move, turn and level your SteamVR playspace.",
        "title": "RSPlayspace: move, turn and level your SteamVR playspace",
        "description": "RSPlayspace moves, turns and levels your SteamVR playspace: grab the world, turn, fix the floor, auto-turn at walls. Free and open source.",
        "shot": ("rsplayspace-dashboard-move.webp", "RSPlayspace's Move page in the SteamVR dashboard"),
        "teaser": ["Grab the world and pull yourself around", "Snap, smooth and auto-turn", "Fix your floor height"],
        "sections": [
            ("Move", [
                "Hold the grab button and pull the world around you, hand over hand",
                "Grab speed from 0.25× to 20×, with one-tap presets",
                "Optionally turn the world with your wrist",
                "See and nudge your offset in 10 cm steps",
                "Save offsets by name and bring the last one back at start",
                "Height buttons: stand tall while you sit, and back",
                "Fling and gravity: let go mid-swing to glide or spin on, jump and fall back to the floor (off by default)",
            ]),
            ("On your desktop", [
                "The same settings in a normal window, before or during VR",
                "Closes with SteamVR, and opens with it if you like",
            ]),
            ("Lying down", [
                "Tilts the world to your head, so you stand upright in it from bed",
                "Press again and the floor is level and back where it was",
                "New, and not tried in a headset yet: reports welcome",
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
                "Runs on the Frame itself too, and keeps its settings in sync with your PC's copy",
            ]),
            ("Boundary", [
                "A warning near the walls: shows the boundary and buzzes the controller",
                "Turn SteamVR's boundary off, or dim or hide it",
                "On the Steam Frame: stop the cameras turning on by themselves, or push the boundary lines out",
            ]),
        ],
        "gallery": [
            ("rsplayspace-dashboard-turn.webp", "Snap and smooth turn"),
            ("rsplayspace-dashboard-autoturn.webp", "Auto-turn at walls"),
            ("rsplayspace-dashboard-floor.webp", "Fix floor"),
            ("rsplayspace-dashboard-profiles.webp", "Saved offsets"),
        ],
        "why": "I only needed to move my playspace, not a whole settings suite. Headsets that recenter themselves, like the Steam Frame, also need an offset that survives that. RSPlayspace does just that one job.",
    },
    {
        "slug": "rsfacetracking",
        "name": "RSFaceTracking",
        "repo": "RSFaceTracking",
        "version": "0.1.0-beta.3",
        "line": "Eye and face tracking for your VRChat avatar.",
        "title": "RSFaceTracking: eye and face tracking for VRChat",
        "description": "RSFaceTracking sends eye and face tracking to VRChat from the Steam Frame, Quest Pro, Pico, Vive, PS VR2, Pimax, Varjo and more, or an iPhone or webcam. Free and open source.",
        "shot": ("rsfacetracking-dashboard-status.webp", "RSFaceTracking showing your eyes and face live"),
        "teaser": ["Every popular headset built in", "Works with face-tracking avatars", "Live preview of your eyes and face"],
        "sections": [
            ("Headsets", [
                "Steam Frame, Bigscreen Beyond 2e, Quest Pro, PICO 4 Pro",
                "Vive Pro Eye, Vive Facial Tracker, Focus 3, XR Elite, Focus Vision",
                "PS VR2, Pimax Crystal, Varjo, EyeTrackVR",
                "All built in: nothing extra to install per headset",
            ]),
            ("Your avatar", [
                "Community face-tracking avatars work unchanged",
                "Avatars with VRChat's own face tracking work too",
                "Avatars with neither still get eye tracking",
                "Pick which tracker drives your eyes and which your face, or leave it on automatic",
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
        "note": "Tested on the Steam Frame so far; the other headsets are built from their published formats and should work. Reports welcome on GitHub.",
        "gallery": [
            ("rsfacetracking-dashboard-sources.webp", "Sources: each headset shows if it's connected"),
            ("rsfacetracking-dashboard-sources-more.webp", "More headsets"),
            ("rsfacetracking-dashboard-sources-phone.webp", "Phone and webcam sources"),
            ("rsfacetracking-dashboard-settings.webp", "Settings"),
        ],
        "why": "I wanted one small app with every headset built in, nothing extra to install per headset, and no telemetry.",
    },
    {
        "slug": "rsvr-setup",
        "name": "RSVR Setup",
        "repo": "RSVR-Setup",
        "version": "0.1.0-beta.2",
        "line": "Installs any of the three apps in one go.",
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
        "gallery": [
            ("rsvr-setup-setup-installing.webp", "Installing"),
            ("rsvr-setup-setup-main.webp", "Installed, with an update waiting"),
        ],
        "why": "Installing three apps by hand means three downloads and three setups. This does it in one go.",
    },
]

HOME = {
    "title": "rsvr-apps: free, open-source SteamVR apps",
    "description": "Free, open-source SteamVR apps written in Rust: a desktop overlay, a playspace mover and face tracking for VRChat.",
    "intro": "A small set of SteamVR apps written in Rust: an overlay, a playspace mover and face tracking for VRChat, plus an installer for all three. They're free, open source and in beta.",
    "why": [
        "I made these because the tools I used in VR were heavy, closed source, or got in the way. So I rewrote the ones I use, from scratch, in Rust.",
        "They don't collect anything. They go online to check GitHub for updates. RSOverlay also reads VRChat's public status page while VRChat runs (you can turn that off), looks up song lyrics if you turn that on (it sends the title and artist to lrclib.net), downloads the voice typing model if you use that, and talks to Discord if you turn on Rich Presence. They start with SteamVR and update themselves.",
    ],
}

NEEDS = {
    "rsoverlay": "Windows, Linux x86_64, or natively on the Steam Frame; SteamVR",
    "rsplayspace": "Windows, Linux x86_64, or natively on the Steam Frame; SteamVR",
    "rsfacetracking": "Windows or Linux x86_64 (on the PC that runs VRChat); VRChat with OSC on; SteamVR for the dashboard tab",
    "rsvr-setup": "Windows, Linux x86_64, or the Steam Frame",
}


def e(s):
    return html.escape(s, quote=True)


# ---- release facts from the app repos (checked out next to this one) ----
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def _git(repo, *args):
    d = os.path.join(os.path.dirname(ROOT), repo)
    if not os.path.isdir(d):
        return ""
    r = subprocess.run(["git", "-C", d, *args], capture_output=True, text=True, encoding="utf-8")
    return r.stdout if r.returncode == 0 else ""


def nice_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def releases(a, n=3):
    """Newest first: (tag, date, first line of its release notes)."""
    out = []
    for tag in _git(a["repo"], "tag", "--sort=-creatordate").split():
        if not tag.startswith("v"):
            continue
        date = _git(a["repo"], "log", "-1", "--format=%cs", tag).strip()
        # The main branch has the notes as last edited. A version without
        # any there was withdrawn or never came out.
        notes = _git(a["repo"], "show", f"HEAD:docs/releases/{tag}.md")
        if not notes:
            continue
        first = next((l.strip() for l in notes.splitlines() if l.strip()), "")
        out.append((tag, nice_date(date) if date else "", first))
        if len(out) == n:
            break
    return out


_REL = {}


def latest(a):
    """Release facts for `a` (cached); also sets a['version'] from the newest tag."""
    if a["slug"] not in _REL:
        _REL[a["slug"]] = releases(a)
    rel = _REL[a["slug"]]
    if rel:
        a["version"] = rel[0][0].lstrip("v")
    return rel


def rel_url(a, tag):
    return f"{GH}/{a['repo']}/releases/tag/{tag}"


def dl_urls(a):
    """(Windows, Linux, all downloads) of the newest release; the first two
    are None before any release. Asset names follow the release workflow:
    <Repo>-<tag>-windows-x64.zip (RSVR Setup: .exe), -linux-x64.tar.gz.
    Pinned to the tag: GitHub's /releases/latest skips pre-releases."""
    rel = latest(a)
    every = f"{GH}/{a['repo']}/releases"
    if not rel:
        return None, None, every
    tag = rel[0][0]
    base = f"{GH}/{a['repo']}/releases/download/{tag}/{a['repo']}-{tag}"
    win = base + ("-windows-x64.exe" if a["slug"] == "rsvr-setup" else "-windows-x64.zip")
    return win, base + "-linux-x64.tar.gz", every


def dl_links(a):
    """Direct downloads: a Windows button, a Linux link and the releases page."""
    win, lin, every = dl_urls(a)
    if not win:
        return f'<a class="dl" href="{every}">Download {e(a["name"])}</a>'
    return (f'<a class="dl" href="{win}">Download for Windows</a> '
            f'<a href="{lin}">Linux</a> '
            f'<a href="{every}">All downloads</a>')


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
<meta name="color-scheme" content="light dark">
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
<header class="wrap top"><a class="brand" href="{rel or './'}"><img src="{rel}img/rsvr-apps-logo.png" width="22" height="22" alt="">rsvr-apps</a><nav>{nav(rel)}</nav></header>
<main class="wrap">
"""


def nav(rel):
    links = "".join(f'<a href="{rel}{a["slug"]}/">{e(a["name"])}</a>' for a in APPS)
    return links + f'<a href="{GH}">GitHub</a>'


FOOT = """</main>
<footer class="wrap">MIT or Apache-2.0 · Windows and SteamVR · no cookies or trackers on this site · source on <a href="https://github.com/rsvr-apps">github.com/rsvr-apps</a></footer>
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


def shot_html(src, alt, tall=False, caption=None):
    h = 1247 if tall else 720
    cap = f"<figcaption>{e(caption)}</figcaption>" if caption else ""
    return f'<figure class="shot{" tall" if tall else ""}"><img src="{src}" width="1280" height="{h}" alt="{e(alt)}" loading="lazy">{cap}</figure>'


def video_html(src, poster, alt):
    return f'<figure class="shot"><video src="{src}" poster="{poster}" width="1280" height="720" aria-label="{e(alt)}" autoplay muted loop playsinline controls></video></figure>'


def meta(tag, date):
    return f'<span class="meta">{e(tag)}{" · " + e(date) if date else ""}</span>'


def app_page(a):
    rel = latest(a)
    shot, alt = a["shot"]
    tall = a.get("tall", False)
    secs = "".join(
        f'<h3>{e(h)}</h3><ul>{"".join(f"<li>{e(p)}</li>" for p in pts)}</ul>' for h, pts in a["sections"]
    )
    coming = f'<p class="note">{e(a["coming"])}</p>' if a.get("coming") else ""
    note = f'<p class="note">{e(a["note"])}</p>' if a.get("note") else ""
    if v := a.get("video"):
        hero = video_html("../img/" + v[0], "../img/" + v[1], v[3])
    else:
        hero = shot_html("../img/" + shot, alt, tall)
    gallery = "".join(shot_html("../img/" + s, c, tall, c) for s, c in a["gallery"])
    facts = [("Version", e(a["version"]))]
    if rel and rel[0][1]:
        facts.append(("Released", e(rel[0][1])))
    facts.append(("Needs", e(NEEDS[a["slug"]])))
    facts.append(("Licence", "MIT or Apache-2.0"))
    facts.append(("Source", f'<a href="{GH}/{a["repo"]}">github.com/rsvr-apps/{e(a["repo"])}</a>'))
    if a["slug"] != "rsvr-setup":
        facts.append(("Install", 'the download above, or <a href="../rsvr-setup/">RSVR Setup</a>'))
    dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in facts)
    recent = "".join(f'<li>{meta(t, d)} {e(f)} <a href="{rel_url(a, t)}">Notes</a></li>' for t, d, f in rel)
    recent_html = f'<h2>Recent releases</h2>\n<ul class="rel">{recent}</ul>' if recent else ""
    body = f"""<p class="crumb"><a href="../">rsvr-apps</a> / {e(a['name'])}</p>
<h1><img src="../img/{a['slug']}-logo.png" width="44" height="44" alt="">{e(a['name'])}</h1>
<p class="lede">{e(a['line'])}</p>
<p class="actions">{dl_links(a)} <a href="{GH}/{a['repo']}">Source on GitHub</a></p>
<dl class="facts">{dl}</dl>
{hero}
<h2>What it does</h2>
{secs}
{coming}{note}
<h2>Screenshots</h2>
<div class="gallery">{gallery}</div>
{recent_html}
<h2>Why I made it</h2>
<p>{e(a['why'])}</p>
<p class="muted">Setup, every setting and how it works are in <a href="{GH}/{a['repo']}#readme">the README</a>.</p>
"""
    return head(a["title"], a["description"], f"{SITE}/{a['slug']}/", f"{a['slug']}-preview.png", "../", [app_ld(a)]) + body + FOOT


def home_page():
    for a in APPS:
        latest(a)
    setup = next(a for a in APPS if a["slug"] == "rsvr-setup")
    srel = latest(setup)
    rows = ""
    for a in APPS:
        rel = latest(a)
        when = meta("v" + a["version"], rel[0][1] if rel else "")
        rows += (
            f'<tr><td class="name"><img src="img/{a["slug"]}-logo.png" width="24" height="24" alt="">'
            f'<a href="{a["slug"]}/">{e(a["name"])}</a></td><td>{e(a["line"])}</td><td>{when}</td></tr>\n'
        )
    sections = ""
    for a in APPS:
        if a["slug"] == "rsvr-setup":
            continue
        rel = latest(a)
        newest = ""
        if rel:
            t, d, f = rel[0]
            newest = f'<p class="latest">Latest: {meta(t, d)} {e(f)} <a href="{rel_url(a, t)}">Release notes</a></p>'
        sections += f"""<section class="app" id="{a['slug']}">
<h2><img src="img/{a['slug']}-logo.png" width="28" height="28" alt=""><a href="{a['slug']}/">{e(a['name'])}</a></h2>
<p>{e(a['line'])}</p>
{shot_html("img/" + a['shot'][0], a['shot'][1])}
{newest}
<p><a href="{a['slug']}/">More about {e(a['name'])}</a></p>
</section>
"""
    why = "".join(f"<p>{e(p)}</p>" for p in HOME["why"])
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "rsvr-apps", "url": SITE + "/", "logo": f"{SITE}/img/rsvr-apps-logo.png", "sameAs": [GH]}
    smeta = meta("v" + setup["version"], srel[0][1] if srel else "")
    body = f"""<h1>rsvr-apps</h1>
<p class="lede">{e(HOME['intro'])}</p>
<p class="actions">{dl_links(setup)} {smeta}</p>
<table class="apps">
<thead><tr><th>App</th><th>What it does</th><th>Latest</th></tr></thead>
<tbody>
{rows}</tbody>
</table>
<h2>How to install</h2>
<ol>
<li>Download <a href="rsvr-setup/">RSVR Setup</a> (the button above) and run it. It installs for your user only, so no administrator is needed.</li>
<li>Tick the apps you want and press Install.</li>
<li>Start SteamVR. The apps start with it from then on and keep themselves up to date.</li>
</ol>
<p class="muted">Rather do it by hand? Each app's page links its own download.</p>
{sections}
<h2>Why</h2>
{why}
"""
    return head(HOME["title"], HOME["description"], SITE + "/", "og-image.png", "", [org]) + body + FOOT


def not_found():
    body = """<h1>Page not found</h1>
<p class="lede">That page doesn't exist (any more).</p>
<p><a href="/">Go to the rsvr-apps home page</a></p>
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
    tags = ["Free", "Windows", "SteamVR", "MIT OR Apache-2.0"]
    win, lin, _ = dl_urls(a)
    links = f"[All downloads]({rel}) · [Website]({SITE}/{a['slug']}/)"
    if a["slug"] != "rsvr-setup":
        links += f" · or install with [RSVR Setup]({GH}/RSVR-Setup/releases)"
    badge = "https://img.shields.io/badge/Download-{}-{}?style=for-the-badge&logo={}&logoColor={}"
    buttons = []
    if win:
        buttons = [
            "<p align=\"center\">",
            f'<a href="{win}"><img src="{badge.format("Windows", "0078D6", "windows", "white")}" alt="Download for Windows"></a>',
            "&nbsp;",
            f'<a href="{lin}"><img src="{badge.format("Linux", "FCC624", "linux", "black")}" alt="Download for Linux"></a>',
            "</p>",
            "",
        ]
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
        *buttons,
        links,
        "",
        f"> {STATUS[a['slug']]} Reports welcome: [issues]({GH}/{a['repo']}/issues).",
        "",
        f"![{a['video'][3]}](docs/store/{a['video'][2]})" if a.get("video") else f"![{a['shot'][1]}]({repo_img(a, a['shot'][0])})",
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
    out += ["", "## Why I made it", "", a["why"], ""]
    out += [END]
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
