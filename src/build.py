import html, pathlib, shutil, struct, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import L
from guide import G
from home import H
here = pathlib.Path(__file__).parent; out = here.parent/"docs"
SITE = "https://clara.jaaapiii.com"; PAGES = ("guide", "support", "accessibility", "privacy")
CSP = "default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'"
# Sul computer un link senza paese apre la pagina americana: per le altre lingue si indica il paese.
STORE = {l: f"https://apps.apple.com/{c}app/id6852198713" for l, c in dict(it="it/", en="", fr="fr/", de="de/", es="es/").items()}
# Dimostrano a Google Search Console e a Bing Webmaster Tools che il sito è di Pippo. Se si tolgono, la verifica decade.
VERIFY = ('<meta name="google-site-verification" content="G2qtk6stJQH_sV_ZkixgQDbJFF7rEe6Imc1fP33N6Yo">\n'
          '<meta name="msvalidate.01" content="8BEBE0F9F135728456949AC758BBA7A3">\n')
# La home inglese sta alla radice del sito; /en/ è una copia che rimanda lì con il canonical.
def url(lang, page="home"):
    return ("/" if lang == "en" else f"/{lang}/") if page == "home" else f"/{lang}/{page}"
LOGO = '<img src="/icon.png" alt="" width="64" height="64">'
def meta(lang, page):
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{url(l, page)}">\n' for l in L)
    alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{url("en", page)}">\n'
    return f'<meta name="description" content="{html.escape(H[lang]["desc"][page])}">\n<link rel="canonical" href="{SITE}{url(lang, page)}">\n{alt}'
def picture(lang, name, alt, lazy=True):
    file = f"{lang}-{name}.png"
    w, h = struct.unpack(">II", (here/"img"/file).read_bytes()[16:24])
    return f'<img class="shot" src="/img/{file}" alt="{html.escape(alt)}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""}>'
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
        cur = lambda c: ' aria-current="page"' if c else ""
        nav = "".join(f'<li><a href="/{lang}/{q}"{cur(q==page)}>{t}</a></li>' for q, t in zip(PAGES, d["nav"]))
        langs = "".join(f'<li><a href="/{l}/{page}" lang="{l}" hreflang="{l}"{cur(l==lang)}>{x["name"]}</a></li>' for l, x in L.items())
        (out/lang/f"{page}.html").write_text(head(lang, title, meta(lang, page)) + f'''<a class="skip" href="#main">{d["skip"]}</a>
<header>
<p class="brand"><a href="{url(lang)}">{LOGO}Clara</a></p>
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
# Home: le lingue stanno in alto, perché chi arriva alla radice del sito trova l'inglese.
for lang, d in L.items():
    c = H[lang]
    nav = "".join(f'<li><a href="/{lang}/{q}">{t}</a></li>' for q, t in zip(PAGES, d["nav"]))
    langs = "".join(f'<li><a href="{url(l)}" lang="{l}" hreflang="{l}"{cur(l==lang)}>{x["name"]}</a></li>' for l, x in L.items())
    get = f'<p><a class="key" href="{STORE[lang]}">{c["get"]}</a></p>'
    sections = "".join(f"<h2>{t}</h2><p>{x}</p>" + (picture(lang, *img) if img else "") for t, x, img in c["sections"])
    limits = "".join(f"<li>{x}</li>" for x in c["limits"])
    page = head(lang, c["title"], meta(lang, "home") + '<meta name="apple-itunes-app" content="app-id=6852198713">\n' + (VERIFY if lang == "en" else "")) + f'''<a class="skip" href="#main">{d["skip"]}</a>
<header>
<p class="brand">{LOGO}Clara</p>
<nav aria-label="{d["pages"]}"><ul>{nav}</ul></nav>
<nav aria-label="{d["langs"]}"><ul>{langs}</ul></nav>
</header>
<main id="main" tabindex="-1">
<h1>{c["h1"]}</h1>
<p>{c["intro"]}</p>
{get}
<p>{c["req"]}</p>
{picture(lang, "tasti", c["hero"], lazy=False)}
{sections}
<h2>{c["know"]}</h2><ul>{limits}</ul>
{get}
<p><a class="line" href="/{lang}/guide">{c["guide"]}</a></p>
<p><a class="line" href="/{lang}/support">{c["write"]}</a></p>
</main>
</body>
</html>
'''
    (out/lang/"index.html").write_text(page)
    if lang == "en": (out/"index.html").write_text(page)
links = "".join(f'<li><a href="{url(l)}" lang="{l}" hreflang="{l}">{x["name"]}</a></li>' for l, x in L.items())
(out/"404.html").write_text(head("en", "Clara") + f'<main>\n<p class="brand">{LOGO}</p>\n<h1>Clara</h1>\n<nav aria-label="Languages"><ul>{links}</ul></nav>\n</main>\n</body>\n</html>\n')
urls = "".join(f"<url><loc>{SITE}{url(l, q)}</loc></url>\n" for q in ("home", *PAGES) for l in L)
(out/"sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
(out/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
shutil.copytree(here/"img", out/"img", dirs_exist_ok=True)
(out/"icon.png").write_bytes((here/"icon.png").read_bytes())
(out/"style.css").write_text((here/"style.css").read_text())
