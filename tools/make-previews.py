"""Render the 1280x640 social preview images with Pillow.

  python tools/make-previews.py [--out DIR]

Writes og-image.png (the site) and rsoverlay/rsplayspace/rsfacetracking/
rsvr-setup-preview.png into img/, and, with --out, copies of the four repo
previews into DIR (upload them in each repo's Settings > Social preview).
Run tools/optimize-images.py first (it makes the logos in img/).
"""
import argparse, os, shutil
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "img")
W, H = 1280, 640
BG, CARD, ROSE, TEXT, MUTED = (11, 11, 13), (22, 22, 26), (232, 143, 162), (240, 238, 240), (170, 166, 172)
S = 2  # supersample

def font(weight, size):
    f = "Inter-Medium.ttf" if weight == "m" else "Inter-Regular.ttf"
    return ImageFont.truetype(os.path.join(ROOT, "tools", "fonts", f), size * S)

def rounded(im, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    out = im.convert("RGBA"); out.putalpha(m); return out

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw * S: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def base():
    im = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(im)
    # soft rose glow, top-left
    glow = Image.new("RGB", im.size, BG)
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-300 * S, -380 * S, 560 * S, 380 * S), fill=(48, 24, 31))
    from PIL import ImageFilter
    glow = glow.filter(ImageFilter.GaussianBlur(120 * S))
    im = glow
    d = ImageDraw.Draw(im)
    d.rectangle((0, (H - 6) * S, W * S, H * S), fill=ROSE)
    return im, d

def logo(slug, size):
    l = Image.open(os.path.join(IMG, f"{slug}-logo.png")).convert("RGBA")
    return rounded(l.resize((size * S, size * S), Image.LANCZOS), size * S // 5)

def app_preview(slug, name, pitch, tag, shot, crop_top=False):
    im, d = base()
    im.paste(logo(slug, 120), (72 * S, 72 * S), logo(slug, 120))
    # Shrink long names (RSFaceTracking) so they stop before the screenshot.
    size = 76
    while size > 40 and d.textlength(name, font=font("m", size)) > 500 * S:
        size -= 2
    d.text((72 * S, (230 + (76 - size) * 0.6) * S), name, font=font("m", size), fill=TEXT)
    y = 330 * S
    for line in wrap(d, pitch, font("r", 34), 470):
        d.text((72 * S, y), line, font=font("r", 34), fill=MUTED); y += 48 * S
    y += 18 * S
    f = font("m", 26)
    tw = d.textlength(tag, font=f)
    d.rounded_rectangle((72 * S, y, 72 * S + tw + 40 * S, y + 52 * S), 26 * S, fill=ROSE)
    d.text((72 * S + 20 * S, y + 9 * S), tag, font=f, fill=(20, 10, 14))
    d.text((72 * S, 584 * S), "rsvr-apps.github.io", font=font("r", 24), fill=(120, 116, 122))
    # screenshot inset, bleeding off the right edge
    s = Image.open(os.path.join(IMG, f"{slug}-{shot}.webp")).convert("RGB")
    tw_, th_ = 660, 560
    if crop_top:
        s = s.crop((0, 0, s.width, int(s.width * th_ / tw_)))
    s = s.resize((tw_ * S, int(tw_ * S * s.height / s.width)), Image.LANCZOS)
    s = s.crop((0, 0, tw_ * S, min(s.height, th_ * S)))
    pad = 6 * S
    frame = Image.new("RGB", (s.width + 2 * pad, s.height + 2 * pad), ROSE)
    frame.paste(s, (pad, pad))
    frame = rounded(frame, 22 * S)
    x, yy = 600 * S, (H * S - frame.height) // 2 - 3 * S
    im.paste(frame, (x, yy), frame)
    # cover the part bleeding past the edge is automatic (paste clips)
    return im

def site_preview():
    im, d = base()
    d.text((72 * S, 92 * S), "rsvr-apps", font=font("m", 96), fill=TEXT)
    y = 232 * S
    for line in wrap(d, "Small, fast VR apps for SteamVR. Free, open source, no telemetry.", font("r", 38), 1000):
        d.text((72 * S, y), line, font=font("r", 38), fill=MUTED); y += 54 * S
    cards = [("rsoverlay", "RSOverlay", "XSOverlay alternative"), ("rsplayspace", "RSPlayspace", "OVR Advanced Settings alternative"),
             ("rsfacetracking", "RSFaceTracking", "VRCFaceTracking alternative"), ("rsvr-setup", "RSVR Setup", "One installer")]
    cw, gap, x0, y0, ch = 270, 20, 72, 366, 202
    for i, (slug, n, sub) in enumerate(cards):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle((x * S, y0 * S, (x + cw) * S, (y0 + ch) * S), 20 * S, fill=CARD, outline=(46, 40, 44), width=2 * S)
        l = logo(slug, 64); im.paste(l, ((x + 20) * S, (y0 + 20) * S), l)
        d.text(((x + 20) * S, (y0 + 102) * S), n, font=font("m", 27), fill=TEXT)
        f = font("r", 19)
        yy = (y0 + 140) * S
        for line in wrap(d, sub, f, cw - 40):
            d.text(((x + 20) * S, yy), line, font=f, fill=ROSE); yy += 24 * S
    d.text((72 * S, 592 * S), "rsvr-apps.github.io", font=font("r", 24), fill=(120, 116, 122))
    return im

def save(im, path):
    im.resize((W, H), Image.LANCZOS).save(path, optimize=True)
    print(path, os.path.getsize(path) // 1024, "KB")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out"); a = ap.parse_args()
    jobs = {
        "rsoverlay": app_preview("rsoverlay", "RSOverlay", "Your desktop, windows and widgets in VR, with a wrist toolbar and VR keyboard.", "XSOverlay alternative", "vr-work"),
        "rsplayspace": app_preview("rsplayspace", "RSPlayspace", "Move, turn and level your SteamVR playspace.", "OVR Advanced Settings alternative", "dashboard-move"),
        "rsfacetracking": app_preview("rsfacetracking", "RSFaceTracking", "Eye and face tracking for VRChat, on most headsets or a phone.", "VRCFaceTracking alternative", "dashboard-status"),
        "rsvr-setup": app_preview("rsvr-setup", "RSVR Setup", "One installer for all three apps. No admin needed.", "Free, open source", "setup-main", crop_top=True),
    }
    for slug, im in jobs.items():
        save(im, os.path.join(IMG, f"{slug}-preview.png"))
    save(site_preview(), os.path.join(IMG, "og-image.png"))
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        for slug in jobs:
            shutil.copy(os.path.join(IMG, f"{slug}-preview.png"), a.out)

if __name__ == "__main__":
    main()
