# rsvr-apps.github.io

The website for [rsvr-apps](https://github.com/rsvr-apps): RSOverlay,
RSPlayspace, RSFaceTracking and RSVR Setup. Published with GitHub Pages at
<https://rsvr-apps.github.io/>. Plain static HTML and CSS: no framework, no
build step, no trackers, no cookies, no third-party scripts or fonts.

It exists so people searching for a SteamVR desktop overlay, a playspace
mover or face tracking for VRChat find the apps through a search engine.
Like the Steam store rules, the site and the READMEs describe the apps on
their own and never name other products.

## Layout

```
index.html                  home: the four apps, Download RSVR Setup
rsoverlay/ rsplayspace/ rsfacetracking/ rsvr-setup/   one page per app (index.html each)
404.html  robots.txt  sitemap.xml
<key>.txt                   IndexNow ownership key (name = the key)
css/site.css  fonts/        Inter (SIL OFL), self-hosted woff2
img/                        logos, optimised screenshots (WebP), social previews
tools/                      Python helpers (below)
```

## Updating

- **New app version:** edit the page's `softwareVersion` in its JSON-LD
  (`<script type="application/ld+json">`) and the "Version x (beta)" line in
  the hero. Download buttons point at each repo's releases list on purpose
  (all releases are pre-releases, so `/latest` would 404).
- **Text / FAQ:** edit the HTML. Keep each FAQ answer identical in the page
  and in its `FAQPage` JSON-LD, and only state what the app's README supports.
- **New page:** add it to `sitemap.xml` and to the nav and footer.
- Bump `<lastmod>` in `sitemap.xml` when a page changes, then run IndexNow.

## Tools (Python 3, Pillow)

```sh
pip install pillow
python tools/optimize-images.py [--src E:\github]   # logos + screenshots from the app repos -> img/
python tools/make-previews.py [--out DIR]           # 1280x640 social previews -> img/ (and copies to DIR)
python tools/indexnow.py [--dry-run]                # ping Bing, Yandex, Seznam, Naver... with the sitemap URLs
```

`make-previews.py` writes `og-image.png` (the site) and one
`<app>-preview.png` per repo. Upload each repo's preview in its
Settings > Social preview. `tools/fonts/` holds the Inter TTFs it renders with.

Run `indexnow.py` only after the site is live: the search engines fetch
`https://rsvr-apps.github.io/<key>.txt` to check it.

## Licence

MIT or Apache-2.0, at your option (see `LICENSE`). Screenshots and logos are
the apps' own; Inter is under the SIL OFL.
