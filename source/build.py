import base64, re, sys, os
img_dir, audio, src, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
html = open(src, encoding="utf-8").read()
def sub(m):
    k = m.group(1)
    data = base64.b64encode(open(os.path.join(img_dir, k + ".jpg"), "rb").read()).decode()
    return "data:image/jpeg;base64," + data
html = re.sub(r"\{\{IMG:(\w+)\}\}", sub, html)
html = html.replace("{{AUDIO}}", "data:audio/mpeg;base64," + base64.b64encode(open(audio, "rb").read()).decode())
open(out, "w", encoding="utf-8").write(html)
print(out, os.path.getsize(out) // 1024, "KB")
