import sys, pathlib
from playwright.sync_api import sync_playwright
AUDIT = """() => {
  const out = [], W = innerWidth;
  for (const e of document.querySelectorAll('body *')) {
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if (!r.width || !r.height || s.visibility === 'hidden') continue;
    const name = e.tagName.toLowerCase() + ' "' + (e.innerText || e.getAttribute('aria-label') || '').trim().slice(0, 30) + '"';
    if (r.right > W + 1 || r.left < -1) out.push('OFF-SCREEN ' + name);
    if (e.matches('button,a,input,select,[role=button]') && (r.width < 44 || r.height < 44))
      out.push('SMALL TAP ' + name + ' ' + Math.round(r.width) + 'x' + Math.round(r.height));
    const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (own && parseFloat(s.fontSize) < 12) out.push('TINY TEXT ' + name + ' ' + s.fontSize);
    if (own && e.scrollWidth > e.clientWidth + 1 && s.overflow !== 'visible') out.push('CLIPPED ' + name);
  }
  return out;
}"""
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    for f in sorted(src.glob("*.html")):
        pg.goto(f.resolve().as_uri()); pg.wait_for_timeout(500)
        pg.screenshot(path=out / f"{f.stem}-phone.png")
        pg.screenshot(path=out / f"{f.stem}-full.png", full_page=True)
        pg.evaluate("document.documentElement.style.filter='blur(8px) grayscale(1)'")
        pg.screenshot(path=out / f"{f.stem}-squint.png")
        print(f.name, *(pg.evaluate(AUDIT) or ["no measured problems"]), sep="\n  ")
    b.close()
