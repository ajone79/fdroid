"""Writes site/index.html: the repo address, an 'Add to F-Droid' link and a QR code."""
import json, os, segno, html
idx = json.load(open("repo/index-v2.json")) if os.path.exists("repo/index-v2.json") else None
fp = os.environ.get("FDROID_FP", "")
owner = os.environ.get("GITHUB_REPOSITORY_OWNER", "ajone79")
name = os.environ.get("GITHUB_REPOSITORY", "ajone79/fdroid").split("/")[1]
url = f"https://{owner}.github.io/{name}/repo"
full = f"{url}?fingerprint={fp}" if fp else url
segno.make(full, error="m").save("qr.svg", scale=8, border=2)
apps = []
if idx:
    for pkg, a in idx.get("packages", {}).items():
        meta = a.get("metadata", {})
        nm = meta.get("name", {})
        nm = nm.get("en-US") if isinstance(nm, dict) else nm
        apps.append(nm or pkg)
li = "".join(f"<li>{html.escape(a)}</li>" for a in sorted(apps))
open("index.html", "w").write(f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Ajay's apps</title>
<style>body{{font:18px/1.45 system-ui,sans-serif;max-width:640px;margin:0 auto;padding:16px;color:#1f2a37;background:#f4f5f7}}
.card{{background:#fff;border-radius:14px;padding:18px;margin:14px 0}} code{{word-break:break-all;background:#eef;padding:2px 6px;border-radius:6px}}
a.btn{{display:inline-block;background:#0f766e;color:#fff;padding:12px 18px;border-radius:10px;text-decoration:none;font-weight:700}} img{{width:240px;max-width:100%}}</style></head>
<body><h1>Ajay's apps</h1>
<div class="card"><h2>Add this repo to F-Droid</h2>
<ol><li>Install F-Droid from <a href="https://f-droid.org">f-droid.org</a>.</li>
<li>On the tablet, tap: <a class="btn" href="fdroidrepos://{owner}.github.io/{name}/repo?fingerprint={fp}">Add to F-Droid</a></li>
<li>Or in F-Droid: Settings → Repositories → + → scan this QR code.</li></ol>
<img src="qr.svg" alt="QR code for the repo"><p>Repo address:<br><code>{html.escape(full)}</code></p></div>
<div class="card"><h2>Apps</h2><ul>{li or "<li>None yet</li>"}</ul></div></body></html>""")
print("index.html written;", len(apps), "apps; fingerprint", fp[:12])
