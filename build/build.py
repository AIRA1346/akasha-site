# -*- coding: utf-8 -*-
"""정적 페이지 생성: python3 build/build.py  →  index.html, en/index.html, ja/index.html"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from content import C, LANGS, STEAM, MAIL, COMPANY  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://akashalibrary.com/"
e = html.escape


def path_for(lang):
    return "" if lang == "ko" else lang + "/"


def br(text):
    return "<br>".join(e(x) for x in text.split("\n"))


def ext(label, href, cls, t, arrow=True):
    a = ' <span aria-hidden="true">↗</span>' if arrow else ""
    return (f'<a class="{cls}" href="{e(href)}" target="_blank" rel="noopener noreferrer">{label}{a}'
            f'<span class="sr-only"> {e(t["new_tab"])}</span></a>')


def page(lang):
    t = C[lang]
    up = "" if lang == "ko" else "../"
    A = up + "assets/"

    alternates = "\n".join(
        f'  <link rel="alternate" hreflang="{code}" href="{SITE}{path_for(code)}">' for code, _, _ in LANGS
    ) + f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}">'

    langs = "".join(
        f'<a href="{up}{path_for(code)}" lang="{code}" hreflang="{code}"'
        + (' aria-current="page"' if code == lang else "")
        + f'><span aria-hidden="true">{short}</span><span class="sr-only">{name}</span></a>'
        for code, name, short in LANGS
    )

    nav = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in t["nav"])
    mnav = "".join(f'<a href="#{i}">{e(n)} <span>0{k + 1}</span></a>' for k, (i, n) in enumerate(t["nav"]))

    facts = "".join(f"<span>{e(f)}</span>" for f in t["facts"])

    feats = []
    for k, f in enumerate(t["features"]):
        shot = (f'<figure class="shot"><img src="{A}screens/{f['shot']}.webp" width="1600" height="900" alt="{e(f['alt'])}" loading="lazy" decoding="async"></figure>'
                if f.get("shot") else "")
        note = f'<p class="feature-note">{e(f["note"])}</p>' if f.get("note") else ""
        cls = "feature" + (" is-reverse" if k % 2 else "") + ("" if shot else " is-text")
        feats.append(f"""
      <article class="{cls}" id="feature-{f['id']}">
        {shot}
        <div class="feature-copy">
          <span class="feature-number">0{k + 1} /</span>
          <h3>{e(f['title'])}</h3>
          <p>{e(f['body'])}</p>
          {note}
          <span class="feature-english">{e(f['en'])}</span>
        </div>
      </article>""")

    files = "".join(f"""
        <div class="principle"><span class="principle-number">0{k + 1} /</span><h3>{e(f['title'])}</h3><p>{e(f['body'])}</p><span class="principle-english">{e(f['en'])}</span></div>"""
                    for k, f in enumerate(t["files"]))

    books = []
    for b in t["books"]:
        margins = "".join(f"<p>{e(m)}</p>" for m in b["margins"])
        books.append(f"""
        <details class="book">
          <summary>
            <span class="book-numeral">{b['numeral']}</span>
            <span class="book-name">{e(b['name'])}</span>
            <span class="book-quote">{br(b['quote'])}</span>
            <span class="book-more">{e(t['read_more'])} <span aria-hidden="true">+</span></span>
          </summary>
          <div class="book-body"><p class="book-fragment">{e(b['fragment'])}</p>{margins}</div>
        </details>""")

    links = "".join(f"<li>{ext(f'<span>{e(n)}</span>', h, 'link-row', t)}</li>" for n, h in t["links"])

    return f"""<!doctype html>
<html lang="{t['html_lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="theme-color" content="#f7f6f2">
  <title>{e(t['title'])}</title>
  <meta name="description" content="{e(t['description'])}">
  <link rel="canonical" href="{SITE}{path_for(lang)}">
{alternates}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="AKASHA">
  <meta property="og:title" content="{e(t['title'])}">
  <meta property="og:description" content="{e(t['description'])}">
  <meta property="og:url" content="{SITE}{path_for(lang)}">
  <meta property="og:image" content="{SITE}assets/og.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{A}favicon.png" type="image/png">
  <link rel="stylesheet" href="{A}styles.css">
  <script src="{A}script.js" defer></script>
</head>
<body>
  <a class="skip-link" href="#main">{e(t['skip'])}</a>
  <header class="site-header">
    <div class="header-inner wrap">
      <a class="brand" href="#top" aria-label="{e(t['home_label'])}">
        <img src="{A}akasha-mark.webp" width="40" height="40" alt="">
        <span>AKASHA<span class="brand-caption">{e(t['caption'])}</span></span>
      </a>
      <nav class="desktop-nav" aria-label="AKASHA">{nav}</nav>
      <nav class="lang-switch" aria-label="{e(t['lang_label'])}">{langs}</nav>
      {ext(e(t['steam_short']), STEAM, 'header-steam', t)}
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="{e(t['menu_open'])}" data-open="{e(t['menu_open'])}" data-close="{e(t['menu_close'])}"><span></span><span></span></button>
    </div>
    <nav class="mobile-nav" id="mobile-nav" aria-label="AKASHA" hidden>{mnav}</nav>
  </header>
  <main id="main">
    <section class="hero wrap" id="top" aria-labelledby="hero-heading">
      <div class="hero-copy">
        <p class="eyebrow"><span class="tiny-diamond" aria-hidden="true"></span> {e(t['eyebrow'])}</p>
        <h1 id="hero-heading">{e(t['h1'][0])}<br><span>{e(t['h1'][1])}</span></h1>
        <p class="hero-description">{t['hero_desc']}</p>
        <div class="hero-actions">
          {ext(e(t['cta']), STEAM, 'button', t)}
          <a class="text-link" href="#features">{e(t['cta_secondary'])} <span aria-hidden="true">→</span></a>
        </div>
        <p class="facts">{facts}</p>
      </div>
      <div class="brand-study" aria-hidden="true">
        <div class="study-top"><span>THE LIBRARY</span><span>AKASHA</span></div>
        <div class="study-frame"><div class="study-arch"></div><div class="study-axis"></div></div>
        <img class="hero-mark" src="{A}akasha-mark.webp" width="512" height="512" alt="">
        <div class="study-bottom"><span>MAY YOUR WORLD REMAIN</span><span class="study-cross">+</span></div>
      </div>
      <figure class="hero-shot shot"><img src="{A}screens/library.webp" width="1600" height="900" alt="{e(t['hero_shot_alt'])}" fetchpriority="high"></figure>
      <div class="hero-bottom"><span>{e(t['hero_bottom'])}</span><a href="#about">{e(t['scroll'])} <span aria-hidden="true">↓</span></a></div>
    </section>

    <section class="about section wrap" id="about" aria-labelledby="about-heading">
      <div class="section-label"><span class="index">01</span> ABOUT</div>
      <div class="about-content">
        <h2 id="about-heading">{e(t['about_h'])}</h2>
        <div class="about-detail">{''.join(f'<p>{e(p)}</p>' for p in t['about_p'])}</div>
      </div>
    </section>

    <section class="features section wrap" id="features" aria-labelledby="features-heading">
      <div class="section-heading"><div><p class="section-label"><span class="index">02</span> FEATURES</p><h2 id="features-heading">{t['features_h']}</h2></div><span class="heading-note">{e(t['features_note'])}</span></div>{''.join(feats)}
      <p class="shots-note">{e(t['shots_note'])}</p>
    </section>

    <section class="files section wrap" id="files" aria-labelledby="files-heading">
      <div class="section-heading"><div><p class="section-label"><span class="index">03</span> YOUR FILES</p><h2 id="files-heading">{t['files_h']}</h2></div></div>
      <div class="principles">{files}
      </div>
    </section>

    <section class="stories section wrap" id="stories" aria-labelledby="stories-heading">
      <div class="section-heading"><div><p class="section-label"><span class="index">04</span> STORIES</p><h2 id="stories-heading">{t['stories_h']}</h2></div><span class="heading-note">{e(t['stories_note'])}</span></div>
      <div class="books">{''.join(books)}
      </div>
    </section>

    <section class="start section wrap" id="start" aria-labelledby="start-heading">
      <div class="section-label"><span class="index">05</span> {e(t['start_label'])}</div>
      <div class="start-content">
        <div>
          <h2 id="start-heading">{e(t['start_h'])}</h2>
          <p class="start-meta">{e(t['start_p'])}</p>
          {ext(e(t['cta']), STEAM, 'button', t)}
        </div>
        <div>
          <ul class="link-list">{links}</ul>
          <p class="contact-line"><span>{e(t['contact_label'])}</span><a href="mailto:{MAIL}">{MAIL}</a></p>
        </div>
      </div>
    </section>
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-main">
        <a class="footer-brand" href="#top"><img src="{A}akasha-mark.webp" width="48" height="48" alt=""><span>AKASHA<span>{e(t['caption'])}</span></span></a>
        <p>{e(t['footer_tag'])}</p>
        <a class="back-top" href="#top">{e(t['back_top'])} <span aria-hidden="true">↑</span></a>
      </div>
      <div class="footer-bottom"><span>{e(t['copyright'])}</span><span>{e(t['footer_made'])} · {ext(e(t['footer_company']), COMPANY, 'footer-company', t, arrow=False)}</span><span class="footer-langs">{langs}</span></div>
    </div>
  </footer>
</body>
</html>
"""


REDIRECT = """<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><title>AKASHA</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={rel}"></head>
<body><p><a href="{rel}">AKASHA</a></p></body></html>
"""


def main():
    # 예전 ChatGPT Sites 경로(/gallery/, /features/, /updates/)는 같은 언어 첫 화면으로 보냄
    for code, _, _ in LANGS:
        for old, anchor in (("gallery", "#features"), ("features", "#features"), ("updates", "#start")):
            rel = "../" + anchor
            out = os.path.join(ROOT, path_for(code), old, "index.html")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(REDIRECT.format(lang=code, url=SITE + path_for(code), rel=rel))
    for code, _, _ in LANGS:
        out = os.path.join(ROOT, path_for(code), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(page(code))
        print("wrote", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main()
