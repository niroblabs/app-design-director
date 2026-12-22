"""Usage: python3 build_studio.py PROJECT_FOLDER [OUTPUT.html]   (the folder holds studio.json and screens/)"""
import base64, html, json, mimetypes, pathlib, re, sys
root = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else root / "studio.html"
d = json.loads((root / "studio.json").read_text("utf-8"))
KEYS = {"bg", "surface", "text", "muted", "accent", "onAccent", "tint", "line", "hero", "onHero", "pop", "pop2"}
for p in d["palettes"]:
    for t in ("light", "dark"):
        if set(p[t]) != KEYS: sys.exit(f"{p['name']} {t}: needs exactly {sorted(KEYS)}")
if len(d["versions"]) < 2: sys.exit("Add at least two versions to compare")
css = root / "screens" / "base.css"
base = "<style>" + css.read_text("utf-8") + "</style>" if css.exists() else ""
d["beforeHtml"] = (root / d["before"]).read_text("utf-8")
def embed(m):
    f = (root / m[1]).resolve()
    if root.resolve() not in f.parents: sys.exit(f"Image is outside the project: {m[1]}")
    return f"data:{mimetypes.guess_type(f)[0]};base64,{base64.b64encode(f.read_bytes()).decode()}"
for v in d["versions"]: v["html"] = base + re.sub(r"\{\{img:([^}]+)\}\}", embed, (root / v["file"]).read_text("utf-8"))
tpl = (pathlib.Path(__file__).parent.parent / "assets" / "studio-template.html").read_text("utf-8")
data = json.dumps(d, ensure_ascii=False).replace("<", "\\u003c")
out.write_text(tpl.replace("__TITLE__", html.escape(d["app"]["name"] + " redesign")).replace("__DATA__", data), "utf-8")
print(out)
