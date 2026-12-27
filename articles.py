"""The articles: a page for each, in each language it is written in.

    python3 -I parts.py      makes the pages, then the shared parts

An article is its words in article_words/ and nothing else: the layout is `page`
below, the look article.css, and the header, the foot and the rest are the site's shared
parts. A language with no words yet has no page, no place in the list of
languages and no line in the foot. No dates on the page.

FACTS an article leans on, read at the source on 26 December 2026:
  Karpicke & Roediger 2008, Science 319:966: 40 Swahili-English pairs, a final test after a week; about 80% recalled
  where every pair went on being tested, 36% where a recalled pair was only studied again.
  Cepeda et al. 2008, Psychol Sci 19:1095: more than 1,350 people taught facts; the best pause was about 20 to 40%
  of a 1-week delay (1.4 to 2.8 days) and 5 to 10% of a 1-year delay (18 to 37 days).
  57 of 61, 18 the first day, five learners: DuckLarry's own test group, as on the partners pages.
  Verb forms: the counts and their two sources stand in article_words/verbs.py and on the page.
  Anki: its manual (docs.ankiweb.net), apps.ankiweb.net, ankiweb.net/shared and the App Store page of AnkiMobile. Free on a
  computer and on Android, the iPhone and iPad app bought once; notes and card types, import of text files, shared decks;
  the manual describes no built-in filling in of a translation or of forms; two algorithms, SM-2 and FSRS.
  Quizlet: its help center and App Store page, as search engines quote them, since the pages turn away automated readers.
  Free with ads and limits, a subscription without; typed terms with suggestions, sets by others, drafts by AI; text to
  speech; Learn, Test, Match, Live; spaced repetition as one of the modes. Look again before the page is changed.
  Duolingo, 27 December 2026: blog.duolingo.com (duolingo-101…, guide-to-duolingo-practice-hub, duolingo-energy, tips-for-maintaining-streak),
  duolingo.com/courses/uk (nine languages from Ukrainian), /super, the App Store page (40+ languages, Energy). No page of it
  describes adding a word of your own and none says it can't be done: the articles say just that. Word practice is free in
  the app since February 2026. Max is no longer sold.
  Babbel, the same day: babbel.com/how-babbel-works, /test-babbel-for-free (13 languages from English), ua.babbel.com (English,
  German and Polish from Ukrainian, free), the App Store page (14 languages). "No words of your own in Review" is its help
  center's, as search engines quote it (support.babbel.com turns away automated readers). No live classes for one person since 2025.
  Pictures: Anki's from its manual, CC BY-SA 4.0. Duolingo's from its press kit, "credit Duolingo … for editorial purposes".
  Babbel's from its press downloads, where no terms are written. Quizlet has none that may be used, so it is only drawn.
"""
import html
import importlib.util
import json
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parent
BASE = "https://ducklarry.com/"
STORE = "https://apps.apple.com/app/apple-store/id6824313956?pt=129625617&amp;ct=articles&amp;mt=8"


def table(name, apps, rows):
    """Apps side by side; on a phone each row turns into its own block, so a cell carries its app's name."""
    return ('<table class="vs" role="table" aria-label="%s">\n    <thead role="rowgroup"><tr role="row"><td role="cell"></td>%s</tr></thead>\n    <tbody role="rowgroup">\n%s\n    </tbody>\n  </table>' % (
        name, "".join('<th role="columnheader" scope="col">%s</th>' % a for a in apps),
        "\n".join('      <tr role="row"><th role="rowheader" scope="row">%s</th>%s</tr>' % (r[0], "".join('<td role="cell" data-app="%s">%s</td>' % x for x in zip(apps, r[1:]))) for r in rows)))


def lanes(you, it, told, note):
    """A drawing: the way of one word in each app, step by step. A step that starts with + is the app's, the rest are the learner's."""
    return ('<figure class="lanes">\n    <p class="who"><span class="you">%s</span> <span class="it">%s</span></p>\n    <div>\n%s\n    </div>\n    <figcaption>%s</figcaption>\n  </figure>' % (
        you, it, "\n".join('      <div><h3>%s</h3><ol>%s</ol></div>' % (app, "".join('<li class="%s">%s</li>' % (("it", s[1:]) if s[0] == "+" else ("you", s)) for s in steps)) for app, steps in told), note))


def words(name, which="WORDS"):
    """`which` words of article_words/<name>.py: with -I this folder is not on the path. `table` and `lanes` are there for it to call."""
    spec = importlib.util.spec_from_file_location("article_" + name, SITE / "article_words" / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    module.table, module.lanes = table, lanes
    spec.loader.exec_module(module)
    return getattr(module, which)


# In the order of the foot.
ARTICLES = {"articles/lesson-words/": words("lesson"),
            "articles/spanish-verb-forms/": words("verbs", "SPANISH_WORDS"), "articles/english-irregular-verbs/": words("verbs", "ENGLISH_WORDS"), "articles/german-verb-forms/": words("verbs", "GERMAN_WORDS"),
            "articles/anki-quizlet/": words("anki"), "articles/duolingo-babbel/": words("duolingo"),
            "articles/story/": words("story")}

BY = {"uk": "Roman Shpylovyi, засновник DuckLarry", "en": "Roman Shpylovyi, founder of DuckLarry", "es": "Roman Shpylovyi, fundador de DuckLarry"}
# The line and the key at the foot of every article.
END = {"uk": ("Зараз можна вчити англійську та іспанську. Безкоштовно можна додавати до 10 нових слів на день.", "Завантажити DuckLarry"),
       "en": ("Right now you can learn Spanish and English. It’s free for up to 10 new words a day.", "Get DuckLarry"),
       "es": ("Por ahora puedes aprender inglés y español. Gratis, hasta 10 palabras nuevas al día.", "Descargar DuckLarry")}


# Where the author can be found, under the name in every article.
LINKS = (("Instagram", "https://www.instagram.com/roman.shpyl/"), ("Threads", "https://www.threads.com/@roman.shpyl"),
         ("LinkedIn", "https://www.linkedin.com/in/roman-shpylovyi-677533176/"))


def size(file):
    """Width and height of a .jpg or a .png, off its own header."""
    b, i = file.read_bytes(), 2
    if b.startswith(b"\x89PNG"):
        return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")
    while not 0xC0 <= b[i + 1] <= 0xC3:
        i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
    return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")


def picture(look, name, alt, root):
    w, h = size(SITE / (name + ".jpg"))
    return ('<picture class="%s"><source srcset="%s.avif" type="image/avif"><img src="%s.jpg" width="%d" height="%d" loading="lazy" decoding="async" alt="%s"></picture>'
            % (look, root + name, root + name, w, h, html.escape(alt)))


def filled(section, lang, body, root, places):
    """The body with its short marks written out:

    {shot name | alt}   the top of a phone on the site's gradient; {phone name | alt} a whole phone
                        name: the article's own img/<lang>/name, or another article's as its-folder/name
    {farm name | alt}   the same as shot with a picture of the site, img/<lang>/name
    {window | alt}      DuckLarry for Mac
    {theirs name | alt | whose it is, with links}
                        another app's picture, img/name.png or .jpg with .avif, whole and unchanged
    {screen name | alt} the same for a phone screen, in the frame of a phone
    {bar label | value | percent}, {end heading}, {store}, {mac}, {articles}, {lang}
    """
    own = "" if lang == "en" else lang + "/"

    def mark(m):
        kind, _, rest = m.group(1).partition(" ")
        rest = [x.strip() for x in rest.split("|")]
        if kind in ("shot", "phone"):
            folder, _, name = rest[0].rpartition("/")
            made = picture("phone cut" if kind == "shot" else "phone", (folder and "articles/" + folder + "/" or section) + "img/" + lang + "/" + name, rest[1], root)
            return '<div class="shot">%s</div>' % made if kind == "shot" else made
        if kind == "farm":
            return '<div class="shot">%s</div>' % picture("phone cut", "img/" + own + rest[0], rest[1], root)
        if kind == "window":
            return picture("mac", "img/mac2/" + own + "1-words-full", rest[1], root)
        if kind == "theirs":
            name = section + "img/" + rest[0]
            if (SITE / (name + ".png")).exists():
                made = '<img src="%s.png" width="%d" height="%d" loading="lazy" decoding="async" alt="%s">' % ((root + name,) + size(SITE / (name + ".png")) + (html.escape(rest[1]),))
            else:
                made = picture("", name, rest[1], root)
            return '<figure class="theirs">%s<figcaption>%s</figcaption></figure>' % (made, rest[2])
        if kind == "screen":
            return picture("phone", section + "img/" + rest[0], rest[1], root)
        if kind == "bar":
            return '<div><dt>%s <b>%s</b></dt><dd><i style="--w: %s%%"></i></dd></div>' % tuple(rest)
        if kind == "end":
            return '<section class="end">\n  <h2>%s</h2>\n  <p>%s</p>\n  <a class="key" href="%s">%s</a>\n</section>' % (rest[0], END[lang][0], STORE, END[lang][1])
        return {"store": STORE, "mac": root + places["mac/"][lang], "articles": root + "articles/", "lang": own}[kind]
    return re.sub(r"\{([^{}]+)\}", mark, body.strip())


def page(section, lang, t, places, tie):
    """One article: `places` is where the site's other pages stand from here, `tie` keeps a one-letter word with the next."""
    here = section if lang == "en" else section + lang + "/"
    root = "../" * here.count("/")
    e = html.escape
    body = filled(section, lang, t["body"], root, places)
    body = "".join(x if x.startswith("<") else tie(x, lang) for x in re.split(r"(<[^>]+>)", body))
    said = {k: tie(v, lang) for k, v in t.items() if k != "body"}
    facts = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": t["h1"], "description": t["about"], "inLanguage": lang,
                        "image": BASE + "img/icon-512.png", "mainEntityOfPage": BASE + here,
                        "author": {"@type": "Person", "name": "Roman Shpylovyi", "jobTitle": BY[lang].partition(", ")[2], "sameAs": [a for _, a in LINKS]},
                        "publisher": {"@type": "Organization", "name": "DuckLarry", "url": BASE, "logo": BASE + "img/icon-512.png"}}, ensure_ascii=False, indent=1)
    style = (SITE / "article.css").read_text(encoding="utf-8").replace("ROOT", root)
    file = SITE / here / "index.html"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- language --><!-- /language -->
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["about"])}">
<meta name="apple-itunes-app" content="app-id=6824313956, affiliate-data=pt=129625617&amp;ct=articles">
<meta property="og:type" content="article">
<meta property="og:site_name" content="DuckLarry">
<meta property="og:title" content="{e(t["h1"])}">
<meta property="og:description" content="{e(t["about"])}">
<meta property="og:image" content="https://ducklarry.com/img/icon-512.png">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/png" href="{root}favicon.png">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="preload" href="{root}fonts/Rubik.woff2" as="font" type="font/woff2" crossorigin>
<!-- look --><!-- /look -->
<script type="application/ld+json">
{facts}
</script>
<style>
{re.sub(r"/[*].*?[*]/ *", "", style, flags=re.S).strip()}
</style>
</head>
<body>

<!-- header --><!-- /header -->

<main>
<article>
<h1>{e(said["h1"])}</h1>
<p class="by">{e(BY[lang])}<span>{" ".join('<a href="%s" rel="me">%s</a>' % (a, name) for name, a in LINKS)}</span></p>
<p class="short">{e(said["short"])}</p>
{body}
</article>
</main>

<!-- footer --><!-- /footer -->
<!-- counter --><!-- /counter -->
</body>
</html>
""", encoding="utf-8")


def sections():
    """Where the articles stand, as languages.SECTIONS has it for the other pages."""
    return {s: {lang: s if lang == "en" else s + lang + "/" for lang in told} for s, told in ARTICLES.items()}


def make(places, tie):
    for section, told in ARTICLES.items():
        for lang, t in told.items():
            page(section, lang, t, places, tie)
