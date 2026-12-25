import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import L
from guide import G
here = pathlib.Path(__file__).parent; out = here.parent/"docs"
SITE = "https://clara.jaaapiii.com"; PAGES = ("guide", "support", "accessibility", "privacy")
CSP = "default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'"
LOGO = '<img src="/icon.png" alt="" width="64" height="64">'
def head(lang, title, extra=""):
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{title}</title>
<link rel="stylesheet" href="/style.css">
<link rel="icon" type="image/png" href="/icon.png">
{extra}</head>
<body>
'''
for lang, d in L.items():
    g = G[lang]
    # Assistenza: contatto, link alla guida, tastiera di Apple. Il resto sta nella guida.
    parts = d["support"][1].split("<h2>")
    t, intro, link = g["use"]
    d["support"] = (d["support"][0], f'<h2>{parts[1]}<h2>{t}</h2><p>{intro}</p><p><a class="line" href="/{lang}/guide">{link}</a></p><h2>{parts[4]}')
    toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in g["sections"])
    d["guide"] = (g["title"], f'<nav class="toc" aria-labelledby="toc"><h2 id="toc">{g["index"]}</h2><ol>{toc}</ol></nav>' + "".join(f'<h2 id="{i}" tabindex="-1">{t}</h2>{x}' for i, t, x in g["sections"]))
    pr, su, ac = d["nav"]; d["nav"] = (g["nav"], su, ac, pr)
for lang, d in L.items():
    (out/lang).mkdir(parents=True, exist_ok=True)
    for page in PAGES:
        title, body = d[page]
        alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}/{l}/{page}">\n' for l in L)
        cur = lambda c: ' aria-current="page"' if c else ""
        nav = "".join(f'<li><a href="/{lang}/{q}"{cur(q==page)}>{t}</a></li>' for q, t in zip(PAGES, d["nav"]))
        langs = "".join(f'<li><a href="/{l}/{page}" lang="{l}" hreflang="{l}"{cur(l==lang)}>{x["name"]}</a></li>' for l, x in L.items())
        (out/lang/f"{page}.html").write_text(head(lang, title, alt) + f'''<a class="skip" href="#main">{d["skip"]}</a>
<header>
<p class="brand">{LOGO}Clara</p>
<nav aria-label="{d["pages"]}"><ul>{nav}</ul></nav>
</header>
<main id="main" tabindex="-1">
<h1>{title}</h1>
{body}
</main>
<footer>
<nav aria-label="{d["langs"]}"><ul>{langs}</ul></nav>
</footer>
</body>
</html>
''')
links = "".join(f'<li><a href="/{l}/support" lang="{l}" hreflang="{l}">{x["name"]}: {x["nav"][1]}</a></li>' for l, x in L.items())
home = head("en", "Clara") + f'<main>\n<p class="brand">{LOGO}</p>\n<h1>Clara</h1>\n<nav aria-label="Languages"><ul>{links}</ul></nav>\n</main>\n</body>\n</html>\n'
(out/"index.html").write_text(home); (out/"404.html").write_text(home)
(out/"icon.png").write_bytes((here/"icon.png").read_bytes())
(out/"style.css").write_text((here/"style.css").read_text())
