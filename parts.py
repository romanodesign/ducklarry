"""The parts the pages share, one source for every page: the header, the film and the languages.

    python3 -I parts.py      writes them into every page listed in PAGES

It first makes the start page and the Mac page in Ukrainian and Spanish out of
the English ones (languages.py). Then, on every page:

The header is the same bar everywhere: the name, the pages, the language, the
keys. Only the keys are each page's own. Its look is header.css; header.js closes
the list of languages. The film is one player: film.css, film.js. The two styles
are written into each page ("look"), so that a page waits for no style file.

The list of questions on the start page and the partners pages is one, too:
questions.css.

In the head, "facts" tells search engines and AI in their own form what the start
page says in words: the app, its prices, the questions and answers. It is read off
the page, so the two never differ. "language" names the page's address and the same page in the other
languages, for search engines; the English pages, whose addresses are the plain
ones, also send a reader whose browser is in Ukrainian or Spanish there.

A page keeps the marks <!-- header --> and <!-- /header -->, and so for look,
film, name, language, facts and counter; what stands between them is made here, never by hand.
"""
import hashlib
import html
import importlib.util
import json
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parent
BASE = "https://ducklarry.com/"
spec = importlib.util.spec_from_file_location("languages", SITE / "languages.py")
languages = importlib.util.module_from_spec(spec)
spec.loader.exec_module(languages)
SECTIONS = languages.SECTIONS
STORE = "https://apps.apple.com/app/apple-store/id6824313956?pt=129625617&amp;ct=site&amp;mt=8"  # the campaign mark for the site, for App Store Connect
WAITLIST = "https://forms.gle/NN7zHrxRvxzzborJ6"

# The words of the bar: "Mac", its pill, schools, the name of the list of pages, "Language".
WORDS = {
    "en": ("Mac App", "Soon", "For teachers", "Pages", "Language"),
    "uk": ("Mac App", "Скоро", "Викладачам", "Сторінки", "Мова"),
    "es": ("Mac App", "Pronto", "Para profesores", "Páginas", "Idioma"),
}
LANGS = (("uk", "Укр", "Українська"), ("en", "Eng", "English"), ("es", "Esp", "Español"))

PRESENT = ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/>'
           '<path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"/></svg>')


def home(root, to):
    """The way home: the icon and the name, its letters black here and white in the dark, the outlines of img/ducklarry.svg."""
    return ('<a class="home" href="%s"><img src="%simg/icon.webp" width="30" height="30" alt=""><svg class="name" viewBox="4.2 3.8 539.8 95.3" role="img" aria-label="DuckLarry">'
            '<use href="%simg/ducklarry.svg#l"/></svg></a>' % (to, root, root))


DOWN = '<svg class="down" viewBox="0 0 12 12" aria-hidden="true"><path d="m2.5 4.5 3.5 3.5 3.5-3.5"/></svg>'
TICK = '<svg class="tick" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'


def link(href, words, new=False):
    return '<a class="key" href="%s"%s>%s</a>' % (href, ' target="_blank" rel="noopener"' if new else "", words)


def offer(early, code):
    """The schools' two keys: to the early birds on the page, and the list of ways to write (#reach) for a code."""
    return ('<a class="key light" href="#bird">%s</a>\n    <button class="key" type="button" popovertarget="reach">%s<span>%s</span></button>' % (early, PRESENT, code))


# The section, its language and its keys; where it stands is SECTIONS'.
PAGES = (
    ("", "en", link(STORE, "Get the app")),
    ("", "uk", link(STORE, "Завантажити")),
    ("", "es", link(STORE, "Descargar")),
    ("mac/", "en", link(WAITLIST, "Join waitlist", new=True)),
    ("mac/", "uk", link(WAITLIST, "Записатися", new=True)),
    ("mac/", "es", link(WAITLIST, "Apuntarme", new=True)),
    ("partners/", "en", offer("Be an early bird", "Get a code")),
    ("partners/", "uk", offer("Бути першими", "Отримати код")),
    ("partners/", "es", offer("Ser de los primeros", "Pedir un código")),
)

# The plain address speaks the reader's language: the first of the browser's languages the site has. A reader who
# came from another page of the site, or chose English in the list (#en), is where they want to be and stays.
# The #en then leaves the address: the English page is ducklarry.com and no more; the choice is kept with the page's place in the history.
SEND = """<script>
  (function () {
    function plain() { if (location.hash === '#en') history.replaceState({ en: true }, '', location.pathname + location.search); }
    addEventListener('hashchange', plain);
    plain();
    if (location.hash || history.state && history.state.en || document.referrer.indexOf(location.origin + '/') === 0) return;
    var list = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || 'en'];
    for (var i = 0; i < list.length; i++) {
      var code = String(list[i]).slice(0, 2).toLowerCase();
      if (code === 'en') return;
      if (code === 'uk' || code === 'es') { location.replace(code + '/' + location.search); return; }
    }
  })();
</script>
"""


def language(section, lang):
    here = SECTIONS[section]
    return "%s<link rel=\"canonical\" href=\"%s\">\n%s\n<meta property=\"og:url\" content=\"%s\">" % (
        SEND if lang == "en" else "", BASE + here[lang],
        "\n".join('<link rel="alternate" hreflang="%s" href="%s">' % (c, BASE + here[k]) for c, k in (("en", "en"), ("uk", "uk"), ("es", "es"), ("x-default", "en"))),
        BASE + here[lang])


def header(section, lang, key):
    root = "../" * SECTIONS[section][lang].count("/") or "./"
    mac, soon, schools, pages, language_word = (html.escape(w) for w in WORDS[lang])

    def one(to, words):
        return '<a class="link" href="%s"%s>%s</a>' % (root + SECTIONS[to][lang], ' aria-current="page"' if to == section else "", words)

    links = one("mac/", '%s <span class="soon">%s</span>' % (mac, soon)) + one("partners/", schools)
    short, name = next((s, n) for c, s, n in LANGS if c == lang)
    # The English address carries #en: a choice made by hand, not to be sent on (SEND).
    menu = '\n    <details class="lang"><summary aria-label="%s: %s"><span>%s</span>%s</summary><ul>%s</ul></details>' % (
        language_word, name, short, DOWN, "".join(
            '<li><a href="%s" hreflang="%s" lang="%s"%s>%s%s</a></li>' % (
                root + SECTIONS[section][c] + ("#en" if c == "en" else ""), c, c, ' aria-current="true"' if c == lang else "", n, TICK if c == lang else "")
            for c, s, n in LANGS))
    return """<nav class="nav" aria-label="DuckLarry">
  <div class="nav-bar">
    %s
    <div class="nav-links">%s</div>%s
    %s
  </div>
</nav>
<nav class="under-nav" aria-label="%s">%s</nav>
<script src="%sheader.js" defer></script>""" % (home(root, root + SECTIONS[""][lang]), links, menu, key, pages, links, root)


# What the film shows; then its keys: play, pause, sound on, sound off.
FILM = {
    "en": ("A short film about DuckLarry: say a word, see every form, sort words into topics, practice in sprints, and keep the fox away",
           "Play the film", "Pause the film", "Turn the sound on", "Turn the sound off"),
    "uk": ("Короткий ролик про DuckLarry: сказати слово, побачити всі форми, розкласти слова за темами, вчити у\u00a0спринтах і\u00a0не підпустити лиса",
           "Увімкнути відео", "Зупинити відео", "Увімкнути звук", "Вимкнути звук"),
    "es": ("Un vídeo corto sobre DuckLarry: decir una palabra, ver todas sus formas, ordenar las palabras por temas, practicar en sprints y mantener lejos al zorro",
           "Reproducir el vídeo", "Pausar el vídeo", "Activar el sonido", "Quitar el sonido"),
}
SPEAKER = '<path d="M11 5.2 6.6 8.8H3.5a.9.9 0 0 0-.9.9v4.6c0 .5.4.9.9.9h3.1l4.4 3.6c.5.4 1.2 0 1.2-.6V5.8c0-.6-.7-1-1.2-.6Z" fill="currentColor"/><path d="%s" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'


def film(section, lang):
    root = "../" * SECTIONS[section][lang].count("/")
    what, play, pause, on, off = (html.escape(w) for w in FILM[lang])
    return """<div class="film">
  <video muted loop playsinline preload="auto" poster="%svideo/film-poster.jpg" aria-label="%s">
    <source src="%svideo/film-1280.mp4" type="video/mp4" media="(max-width: 760px)">
    <source src="%svideo/film-1920.mp4" type="video/mp4">
  </video>
  <div class="film-keys">
    <button class="sound" type="button" aria-label="%s" data-off="%s" data-on="%s">
      <svg class="mute" viewBox="0 0 24 24" aria-hidden="true">%s</svg>
      <svg class="loud" viewBox="0 0 24 24" aria-hidden="true">%s</svg>
    </button>
    <button class="run" type="button" aria-label="%s" data-off="%s" data-on="%s">
      <svg class="pause" viewBox="0 0 14 14" aria-hidden="true"><rect x="2" y="1" width="3.4" height="12" rx="1" fill="currentColor"/><rect x="8.6" y="1" width="3.4" height="12" rx="1" fill="currentColor"/></svg>
      <svg class="play" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1.6v10.8a.8.8 0 0 0 1.2.7l8.6-5.4a.8.8 0 0 0 0-1.4L4.2.9A.8.8 0 0 0 3 1.6Z" fill="currentColor"/></svg>
    </button>
  </div>
</div>
<script src="%sfilm.js" defer></script>""" % (root, what, root, root, on, on, off, SPEAKER % "m16.5 9.5 5 5m0-5-5 5", SPEAKER % "M15.8 9.2a4 4 0 0 1 0 5.6M18.6 6.4a8 8 0 0 1 0 11.2",
                                              pause, play, pause, root)


def look(section):
    """The styles of the header, the film and the questions, written into the page: nothing to wait for before it can be drawn."""
    names = ["header.css"] if section == "mac/" else ["header.css", "film.css", "questions.css"]
    return "<style>\n%s</style>" % "".join(re.sub(r"/\*.*?\*/\s*", "", (SITE / n).read_text(encoding="utf-8"), flags=re.S) for n in names)


# DuckLarry Pro by the page's language: the country the page names, its currency, a month, a year, and how the page
# writes the two. They are App Store Connect's prices; a change there is a change here and in the answer on the page.
PRICES = {
    "en": ("US", "USD", "5.99", "39.99", "$5.99", "$39.99"),
    "uk": ("UA", "USD", "3.99", "29.99", "$3,99", "$29,99"),
    "es": ("ES", "EUR", "5.99", "39.99", "5,99 €", "39,99 €"),
}
COUNTRIES = "AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE GB NO CH UA US CA AU"


def facts(lang, text):
    """The app and the questions of the start page `text`, in schema.org's words."""
    def plain(t):
        return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\u00a0", " ").strip()

    asked = re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", text, flags=re.S)
    assert asked, "the start page (%s) has no questions" % lang
    country, currency, month, year, month_said, year_said = PRICES[lang]
    answers = " ".join(plain(a) for q, a in asked)
    assert month_said in answers and year_said in answers, "the start page (%s) names another price than PRICES" % lang
    assert "34" in answers and len(COUNTRIES.split()) == 34
    here = BASE + SECTIONS[""][lang]
    about = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', text)[1]).replace("\u00a0", " ")

    def pro(name, price, every):
        return {"@type": "Offer", "name": name, "price": price, "priceCurrency": currency, "eligibleRegion": country,
                "priceSpecification": {"@type": "UnitPriceSpecification", "price": price, "priceCurrency": currency, "billingDuration": every}}

    app = {"@type": "MobileApplication", "@id": BASE + "#app", "name": "DuckLarry", "alternateName": "DuckLarry: Best Vocabulary",
           "description": about, "url": here, "image": BASE + "img/icon-512.png", "applicationCategory": "EducationalApplication",
           "operatingSystem": "iOS 26.0 or later", "availableOnDevice": "iPhone 11 or later", "countriesSupported": COUNTRIES,
           "installUrl": "https://apps.apple.com/app/id6824313956", "author": {"@type": "Person", "name": "Roman Shpylovyi"},
           "offers": [{"@type": "Offer", "name": "DuckLarry", "price": "0", "priceCurrency": currency},
                      pro("DuckLarry Pro, monthly", month, "P1M"), pro("DuckLarry Pro, yearly", year, "P1Y")]}
    page = {"@type": "FAQPage", "@id": here + "#questions", "inLanguage": lang,
            "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in asked]}
    made = json.dumps({"@context": "https://schema.org", "@graph": [app, page]}, ensure_ascii=False, indent=1)
    return '<script type="application/ld+json">\n%s\n</script>' % made.replace("<", "\\u003c")


# The visit counter: Cloudflare Web Analytics, no cookies. The site's token from Cloudflare's own snippet; empty, no
# page carries the counter. It stands on the pages made here and never on privacy/, reset/ or confirmed/, as the
# privacy policy says.
COUNTER = "12afee303ff149fbafb9ac85e7de1a55"


def counter():
    return """<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "%s"}'></script>""" % COUNTER if COUNTER else ""


def stamp(path):
    """A mark that changes with the file: a browser never sets a new page in an old style from its cache."""
    return hashlib.sha256(path.read_bytes()).hexdigest()[:8]


def write():
    languages.make()
    for section, lang, key in PAGES:
        page = SECTIONS[section][lang]
        file, root = SITE / page / "index.html", "../" * page.count("/") or "./"
        text = file.read_text(encoding="utf-8")
        for name, made in (("look", look(section)), ("header", header(section, lang, key)), ("film", film(section, lang)), ("name", home(root, root + SECTIONS[""][lang])), ("language", language(section, lang)), ("facts", facts(lang, text) if section == "" else ""), ("counter", counter())):
            text, n = re.subn(r"<!-- %s -->.*?<!-- /%s -->" % (name, name), lambda m: "<!-- %s -->\n%s\n<!-- /%s -->" % (name, made, name), text, flags=re.S)
            assert n == 1 or (name == "film" and n == 0) or (name == "facts" and section and n == 0), "%s: the marks of the %s stand %d times" % (file, name, n)
        text = re.sub(r'((?:href|src)="([^":?]*?)(header|film|partners)\.(css|js))(?:\?v=\w+)?"', lambda m: '%s?v=%s"' % (m[1], stamp((file.parent / (m[2] + m[3] + "." + m[4])))), text)
        file.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    write()
