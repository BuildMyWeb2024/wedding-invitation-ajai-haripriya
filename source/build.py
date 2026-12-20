import base64, re, sys, os, json
img_dir, audio, src, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
ICON_DIR = os.environ.get("LUCIDE_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons"))
html = open(src, encoding="utf-8").read()

def sub(m):
    k = m.group(1)
    jp = os.path.join(img_dir, k + ".jpg")
    if os.path.exists(jp):
        return "data:image/jpeg;base64," + base64.b64encode(open(jp, "rb").read()).decode()
    return "data:image/webp;base64," + base64.b64encode(open(os.path.join(img_dir, k + ".webp"), "rb").read()).decode()
html = re.sub(r"\{\{IMG:(\w+)\}\}", sub, html)
html = html.replace("{{AUDIO}}", "data:audio/mpeg;base64," + base64.b64encode(open(audio, "rb").read()).decode())

# Inline only the Lucide icons the page uses (data-ic="name" or ic('name'))
listed = []
for m in re.finditer(r"ICONS:\s*([\w\- ]+)", html):
    listed += m.group(1).split()
names = sorted(set(re.findall(r'data-ic="([\w-]+)"', html) + re.findall(r"\bic\('([\w-]+)'", html) + [n for n in re.findall(r"'([a-z][a-z0-9-]+)'", html) if os.path.exists(os.path.join(ICON_DIR, n + ".svg")) and n in ("house","calendar-heart","mail-open","book-heart","images","map-pin","send")] + listed))
icons = {}
for n in names:
    svg = open(os.path.join(ICON_DIR, n + ".svg"), encoding="utf-8").read()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1).strip()
    icons[n] = re.sub(r"\s+", " ", inner)
html = html.replace("{{ICONS}}", json.dumps(icons, separators=(",", ":")).replace("</", "<\\/"))
open(out, "w", encoding="utf-8").write(html)
print(out, os.path.getsize(out) // 1024, "KB;", len(icons), "icons")
