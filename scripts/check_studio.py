"""Usage: python3 check_studio.py studio.html   Checks every version, view, palette and user profile."""
import sys, pathlib
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1400, "height": 950})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(pathlib.Path(sys.argv[1]).resolve().as_uri(), wait_until="domcontentloaded"); pg.wait_for_timeout(600)
    bad, n = [], 0
    for v in range(pg.evaluate("studio.D.versions.length")):
        pg.evaluate("v=>studio.set({v})", v); pg.wait_for_timeout(300)
        r = pg.evaluate("""()=>{const o=[];let n=0;for(const lang of ['en','bn'])for(const art of ['full','lite'])for(const text of [100,115,130])for(const width of [320,360,390,430,768]){
          studio.set({motion:'off',art,lang,text:String(text),width:String(width)});n++;const x=studio.layoutProblems();if(x.length)o.push([studio.D.versions[studio.get().v].name,lang,art,text,width,...x].join(' | '))}return[n,o]}""")
        n += r[0]; bad += r[1]
    con = pg.evaluate("""()=>{const o=[];for(const p of studio.D.palettes)for(const t of ['light','dark'])for(const c of studio.contrastChecks(p[t]))if(c[1]<c[2])o.push([p.name,t,c[0],c[1].toFixed(2)].join(' | '));for(const p of studio.D.palettes)for(const t of ['light','dark']){const c=studio.clash(p[t]);if(c)o.push([p.name,t,'close to '+c.name].join(' | '))}return o}""")
    prof = pg.evaluate("""()=>{const G=studio.GROUPS,sub=k=>{const a=Object.keys(G[k].o),r=[];for(let i=G[k].min?1:0;i<2**a.length;i++)r.push(a.filter((_,j)=>i>>j&1));return r};let n=0,bad=0;
      for(const market in G.market.o)for(const audience in G.audience.o)for(const mode in G.mode.o)for(const age of sub('age'))for(const needs of sub('needs')){const p={market,audience,mode,age,needs},r=studio.rulesFor(p);n++;
        const t=r.rules.map(x=>x[1]);if(t.length<3||new Set(t).size!==t.length||studio.best(studio.D.versions,p)<0)bad++;
        const a=studio.approachFor(p);if(!(a.energy>=1&&a.energy<=5)||a.rows.length!==6||a.rows.some(x=>!x[1])||(mode==='health'||mode==='work')&&a.energy>3)bad++;
        if(age.includes('u13')&&r.rules[0][0]!=='Safety')bad++}return[n,bad]}""")
    b.close()
print(f"Layouts checked: {n}, with problems: {len(bad)}", *bad, sep="\n  ")
print(f"Palette problems: {len(con)}", *con, sep="\n  ")
print(f"User profiles checked: {prof[0]}, with problems: {prof[1]}")
print("Script errors:", errs or "none")
sys.exit(bool(bad or con or prof[1] or errs))
