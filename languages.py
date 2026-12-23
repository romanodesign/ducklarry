"""The start page and the Mac page in Ukrainian and Spanish, made from the English ones.

    python3 -I parts.py      makes uk/, es/, mac/uk/ and mac/es/, then the shared parts

index.html and mac/index.html are the pages; what stands here is their words in
the other two languages. A sentence changed there and not here stops the script
and is named, so no page goes out half in English. The layout, the pictures'
places and the scripts come from the English page as they are; the links and the
pictures lead to the same language where there is one (HAS_OWN).
"""
import html
import pathlib
import posixpath
import re

SITE = pathlib.Path(__file__).resolve().parent
LANGS = ("uk", "es")

# The pages that stand in three languages, each address by language.
SECTIONS = {
    "": {"en": "", "uk": "uk/", "es": "es/"},
    "mac/": {"en": "mac/", "uk": "mac/uk/", "es": "mac/es/"},
    "partners/": {"en": "partners/", "uk": "partners/uk/", "es": "partners/es/"},
}
PRIVACY = {"en": "privacy/", "uk": "privacy/#політика-конфіденційності-ducklarry", "es": "privacy/#política-de-privacidad-de-ducklarry"}

# Pictures and clips of the app in the reader's language: name.jpg stands in uk/name.jpg and es/name.jpg beside it.
HAS_OWN = ("img/word", "img/practice", "img/fox-farm", "img/shop", "video/say-home", "video/say-home-poster",
           "img/mac2/1-words-full", "img/mac2/2-call", "img/mac2/3-listening", "img/mac2/4-known", "img/mac2/5-sent")

# The same in every language.
SAME = {"DuckLarry", "ducklarry.main@gmail.com", "© 2026 Roman Shpylovyi", "01", "02", "03", "04"}

BOTH = {
    "DuckLarry for Mac": ("DuckLarry для Mac", "DuckLarry para Mac"),
    "Join the waitlist": ("Записатися в список", "Apuntarme a la lista"),
    "For iPhone": ("Для iPhone", "Para iPhone"),
    "For Mac": ("Для Mac", "Para Mac"),
    "For schools and teachers": ("Для викладачів і шкіл", "Para profesores y escuelas"),
    "Privacy": ("Приватність", "Privacidad"),
    "Privacy Policy": ("Політика конфіденційності", "Política de privacidad"),
    "Support": ("Підтримка", "Ayuda"),
    "Apple, the Apple logo, iPhone and Mac are trademarks of Apple Inc., registered in the U.S. and other countries and regions.":
        ("Apple, логотип Apple, iPhone і Mac є торговельними марками Apple Inc., зареєстрованими у США та інших країнах і регіонах.",
         "Apple, el logotipo de Apple, iPhone y Mac son marcas comerciales de Apple Inc., registradas en EE. UU. y en otros países y regiones."),
    "Apple, the Apple logo, iPhone and Mac are trademarks of Apple Inc., registered in the U.S. and other countries and regions. App Store is a service mark of Apple Inc.":
        ("Apple, логотип Apple, iPhone і Mac є торговельними марками Apple Inc., зареєстрованими у США та інших країнах і регіонах. App Store є знаком обслуговування Apple Inc.",
         "Apple, el logotipo de Apple, iPhone y Mac son marcas comerciales de Apple Inc., registradas en EE. UU. y en otros países y regiones. App Store es una marca de servicio de Apple Inc."),
}

START = {
    "DuckLarry: a vocabulary app with your own dictionary":
        ("DuckLarry: застосунок для вивчення слів із власним словником", "DuckLarry: una app de vocabulario con tu propio diccionario"),
    "DuckLarry: Best Vocabulary":
        ("DuckLarry: застосунок для вивчення слів із власним словником", "DuckLarry: una app de vocabulario con tu propio diccionario"),
    "Build your own dictionary: say a new word and DuckLarry the duck adds its meaning, forms and topic. Then learn your words in short sprints and keep DuckLarry safe.":
        ("Збирай власний словник: скажи нове слово, і DuckLarry додасть значення, форми й тему. Потім вчи свої слова в коротких спринтах і бережи DuckLarry від лиса.",
         "Crea tu propio diccionario: di una palabra nueva y DuckLarry añade su significado, sus formas y su tema. Después, aprende tus palabras en sprints cortos y protege a DuckLarry del zorro."),
    "Build your own dictionary: say a new word and DuckLarry the duck adds its meaning, forms and topic.":
        ("Збирай власний словник: скажи нове слово, і DuckLarry додасть значення, форми й тему.",
         "Crea tu propio diccionario: di una palabra nueva y DuckLarry añade su significado, sus formas y su tema."),

    "The dictionary you build yourself.": ("Словник, який створюєш ти.", "El diccionario que creas tú."),
    "Say a new word and DuckLarry adds its meaning, every form and its topic. Then learn your words in short sprints.":
        ("Скажи нове слово, і DuckLarry додасть значення, усі форми й тему. А потім вчи свої слова в коротких спринтах.",
         "Di una palabra nueva y DuckLarry añade su significado, todas sus formas y su tema. Después, aprende tus palabras en sprints cortos."),
    "Download on the App Store": ("Завантажити з App Store", "Descargar en el App Store"),
    "Free to start · For iPhone": ("Почати можна безкоштовно · Для iPhone", "Empieza gratis · Para iPhone"),

    "Say it.": ("Скажи слово.", "Di la palabra."),
    "DuckLarry does the rest.": ("DuckLarry зробить решту.", "DuckLarry hace el resto."),
    "New words turn up in a lesson with your tutor, in a book, in a conversation. Say one out loud or type it, in whatever form you heard it.":
        ("Нові слова трапляються всюди: на уроці з викладачем, у книжці, у розмові. Скажи слово вголос або введи його, у будь-якій формі.",
         "Las palabras nuevas aparecen en una clase con tu profe, en un libro, en una conversación. Di una en voz alta o escríbela, en cualquiera de sus formas."),
    "DuckLarry’s Home screen: the microphone held down, three Spanish words said, and DuckLarry lists them with their meanings, forms and topics":
        ("Головний екран DuckLarry: мікрофон утримують, звучать три англійські слова, і DuckLarry показує їх списком зі значеннями, формами й темами",
         "La pantalla de inicio de DuckLarry: con el micrófono pulsado se dicen tres palabras en inglés y DuckLarry las muestra en una lista con sus significados, formas y temas"),
    "A word in DuckLarry: querer, to want, to desire, to love, with three example sentences and its topic":
        ("Слово в DuckLarry: forget, забувати, з трьома реченнями-прикладами й темами",
         "Una palabra en DuckLarry: forget, olvidar, con tres frases de ejemplo y sus temas"),
    "quiero": ("forgot", "forgot"),
    "quisiera": ("forgotten", "forgotten"),
    "querido": ("forgetting", "forgetting"),
    "Wanting and needing": ("Памʼять", "Memoria"),
    "Pause the animation": ("Зупинити анімацію", "Pausar la animación"),
    "Play the animation": ("Увімкнути анімацію", "Reproducir la animación"),
    "See what it means": ("Дізнайся значення", "Mira qué significa"),
    "DuckLarry finds the word and tells you what it means.":
        ("DuckLarry знаходить слово й показує, що воно означає.", "DuckLarry encuentra la palabra y te dice qué significa."),
    "Every form": ("Усі форми", "Todas las formas"),
    "Each word comes with all its forms, listed for you.":
        ("До кожного слова є список усіх його форм.", "Cada palabra trae la lista de todas sus formas."),
    "Sorted by topic": ("За темами", "Ordenadas por tema"),
    "Each word goes under the right topic, lesson after lesson.":
        ("Кожне слово потрапляє у свою тему, урок за уроком.", "Cada palabra va al tema que le toca, clase tras clase."),

    "Keep DuckLarry safe.": ("Бережи DuckLarry.", "Cuida de DuckLarry."),
    "He lives on a farm in the app, and he needs you to practise.":
        ("Він живе на фермі в застосунку, і йому потрібні твої тренування.", "Vive en una granja dentro de la app y necesita que practiques."),
    "Short sprints": ("Короткі спринти", "Sprints cortos"),
    "5, 10 or 20 questions. Each word comes back just before you’d forget it.":
        ("5, 10 або 20 питань. Кожне слово повертається якраз перед тим, як забудеться.", "5, 10 o 20 preguntas. Cada palabra vuelve justo antes de que se te olvide."),
    "When you stay away": ("Коли тебе немає", "Cuando no estás"),
    "Practise every day and DuckLarry stays happy. Stay away for a few days and the fox comes for him.":
        ("Тренуйся щодня, і DuckLarry буде щасливий. Зникни на кілька днів, і по нього прийде лис.",
         "Practica cada día y DuckLarry estará contento. Si faltas unos días, el zorro vendrá a por él."),
    "Coins and outfits": ("Монети та вбрання", "Monedas y trajes"),
    "Earn coins in sprints and spend them in the shop to dress DuckLarry up.":
        ("Заробляй монети у спринтах і витрачай їх у магазині на вбрання для DuckLarry.", "Gana monedas en los sprints y gástalas en la tienda para vestir a DuckLarry."),
    "The Practice screen: your words, the ones due now, and a sprint of 5, 10 or 20 questions":
        ("Екран «Практика»: твої слова, слова до повторення й спринт на 5, 10 або 20 питань",
         "La pantalla Práctica: tus palabras, las que toca repasar y un sprint de 5, 10 o 20 preguntas"),
    "The Home screen after days away: rain on the farm, DuckLarry muddy and scared, and the fox right beside him":
        ("Головний екран після кількох днів без занять: на фермі дощ, DuckLarry забруднений і наляканий, а лис зовсім поруч",
         "La pantalla de inicio tras varios días sin practicar: llueve en la granja, DuckLarry está manchado de barro y asustado, y el zorro está justo a su lado"),
    "Medals, and the shop with outfits for DuckLarry":
        ("Медалі та магазин із вбранням для DuckLarry", "Las medallas y la tienda con trajes para DuckLarry"),

    "A medal": ("Медаль", "Una medalla"),
    "for every step.": ("за кожен крок.", "por cada paso."),
    "Practise three days in a row, learn your first 50 words, save DuckLarry at the last minute: each earns a medal. Fourteen to collect. Tap one to spin it, then share it.":
        ("Три дні тренувань поспіль, перші 50 слів, порятунок DuckLarry в останню мить: за все це є медалі. Їх чотирнадцять. Торкнись медалі, щоб вона закрутилася, і поділися нею.",
         "Practica tres días seguidos, aprende tus primeras 50 palabras, salva a DuckLarry en el último momento: todo tiene su medalla. Hay catorce. Toca una para que gire y compártela."),
    "Larry, the DuckLarry duck, with his medals going round him":
        ("DuckLarry, а навколо нього кружляють його медалі", "DuckLarry, con sus medallas girando a su alrededor"),

    "Learning with a tutor?": ("Вчишся з викладачем?", "¿Aprendes con un profe?"),
    "DuckLarry is coming to Mac.": ("DuckLarry скоро буде на Mac.", "DuckLarry llega pronto al Mac."),
    "Every lesson becomes words in your own dictionary. Join the waitlist and get a free month of Pro.":
        ("Кожен урок стає словами у твоєму словнику. Запишись у список очікування й отримай місяць Pro безкоштовно.",
         "Cada clase se convierte en palabras de tu propio diccionario. Apúntate a la lista de espera y consigue un mes gratis de Pro."),
    "DuckLarry for Mac: when a call starts, a panel in the menu bar offers to listen to the lesson":
        ("DuckLarry для Mac: коли починається дзвінок, панель у рядку меню питає, чи слухати урок",
         "DuckLarry para Mac: cuando empieza una llamada, DuckLarry se ofrece a escuchar la clase desde un panel en la barra de menús"),
    "More about the Mac app": ("Більше про версію для Mac", "Más sobre la app para Mac"),

    "Start your": ("Почни свій", "Empieza hoy"),
    "dictionary today.": ("словник сьогодні.", "tu diccionario."),
    "Free to start. DuckLarry Pro takes the limits away and gives you more ways to learn.":
        ("Почати можна безкоштовно. DuckLarry Pro знімає обмеження й дає більше способів вчитися.", "Empieza gratis. DuckLarry Pro quita los límites y te da más formas de aprender."),
    "Get DuckLarry": ("Завантажити DuckLarry", "Descargar DuckLarry"),
    "Today you can learn Spanish and English, and more languages are coming.":
        ("Зараз можна вчити англійську та іспанську, скоро буде більше мов.", "Ya puedes aprender inglés y español, y pronto habrá más idiomas."),
}

MAC = {
    "DuckLarry for Mac turns every lesson with your tutor into words in your own dictionary. Join the waitlist and get a free month of Pro when it is ready.":
        ("DuckLarry для Mac перетворює кожен урок із викладачем на слова у твоєму словнику. Запишись у список очікування й отримай місяць Pro безкоштовно, коли застосунок буде готовий.",
         "DuckLarry para Mac convierte cada clase con tu profe en palabras de tu propio diccionario. Apúntate a la lista de espera y consigue un mes gratis de Pro cuando la app esté lista."),
    "Every lesson with your tutor becomes words in your own dictionary. Join the waitlist and get a free month of Pro.":
        ("Кожен урок із викладачем стає словами у твоєму словнику. Запишись у список очікування й отримай місяць Pro безкоштовно.",
         "Cada clase con tu profe se convierte en palabras de tu propio diccionario. Apúntate a la lista de espera y consigue un mes gratis de Pro."),
    "· Coming soon": ("· Скоро", "· Pronto"),
    "Every lesson becomes words in your own dictionary.":
        ("Кожен урок стає словами у твоєму словнику.", "Cada clase se convierte en palabras de tu propio diccionario."),
    "When a call with your tutor starts, DuckLarry offers to listen. It picks out the new words, you check them on your Mac, and they arrive on your iPhone, grouped by lesson.":
        ("Коли починається дзвінок із викладачем, DuckLarry питає, чи слухати урок. Він вибирає нові слова, ти переглядаєш їх на Mac, і вони зʼявляються на iPhone, згруповані за уроками.",
         "Cuando empieza la llamada con tu profe, DuckLarry se ofrece a escuchar. Él elige las palabras nuevas, tú las revisas en el Mac y llegan a tu iPhone, agrupadas por clase."),
    "Get a free month of Pro when it’s ready.": ("Місяць Pro безкоштовно, коли застосунок буде готовий.", "Un mes gratis de Pro cuando la app esté lista."),
    "DuckLarry for Mac on a Mac's desktop: the new words from a lesson, each with its meaning, ticked to keep, ready to send to your phone.":
        ("DuckLarry для Mac на робочому столі: нові слова з уроку, кожне зі значенням, позначені й готові до надсилання на телефон.",
         "DuckLarry para Mac en el escritorio: las palabras nuevas de una clase, cada una con su significado, marcadas y listas para enviar al teléfono."),

    "From the call to your phone.": ("Від дзвінка до телефона.", "De la llamada a tu teléfono."),
    "Lesson time?": ("Час уроку?", "¿Hora de clase?"),
    "When a call starts, DuckLarry offers to listen in one click.":
        ("Коли починається дзвінок, DuckLarry питає, чи слухати урок. Досить одного кліку.", "Cuando empieza una llamada, DuckLarry se ofrece a escuchar. Basta un clic."),
    "The DuckLarry panel under the menu bar: a call has started, is it a lesson? The lesson is in Spanish, explanations in English, and a pink Start Lesson button.":
        ("Панель DuckLarry під рядком меню: почався дзвінок, це урок? Урок іспанською, пояснення українською, і рожева кнопка «Почати урок».",
         "El panel de DuckLarry bajo la barra de menús: ha empezado una llamada, ¿es una clase? La clase es en inglés, las explicaciones en español, y hay un botón rosa, Empezar la clase."),
    "Just talk": ("Просто говори", "Tú solo habla"),
    "Speech becomes text on your Mac. Nothing is recorded.":
        ("Сказане стає текстом на твоєму Mac. Звук не записується.", "La voz se convierte en texto en tu Mac. El sonido no se graba."),
    "The DuckLarry panel during a lesson: listening for 43 minutes to you and the call, with an End Lesson button. It ends by itself when the call ends.":
        ("Панель DuckLarry під час уроку: він уже 43 хвилини слухає тебе й дзвінок, нижче кнопка «Закінчити урок». Урок закінчиться сам разом із дзвінком.",
         "El panel de DuckLarry durante la clase: lleva 43 minutos escuchando tu voz y la llamada, con un botón Terminar la clase. Termina sola cuando termina la llamada."),
    "Already know it?": ("Уже знаєш?", "¿Ya la conoces?"),
    "Words already in your dictionary wait in their own tab.":
        ("Слова, які вже є у твоєму словнику, чекають в окремій вкладці.", "Las palabras que ya tienes en tu diccionario esperan en su propia pestaña."),
    "The lesson's words on the Mac, on the In Your Dictionary tab: nine words you already have, such as semana, week, and trabajar, to work.":
        ("Слова з уроку на Mac, вкладка «Уже в словнику»: девʼять слів, які вже є, наприклад semana, тиждень, і trabajar, працювати.",
         "Las palabras de la clase en el Mac, en la pestaña Ya en tu diccionario: nueve palabras que ya tienes, como week, semana, y work, trabajar."),
    "Off to your phone": ("І на телефон", "Y al teléfono"),
    "Your words arrive in DuckLarry, grouped by lesson.":
        ("Твої слова зʼявляються в DuckLarry, згруповані за уроками.", "Tus palabras llegan a DuckLarry, agrupadas por clase."),
    "The lesson's window after sending: 13 words are on their way to your phone, listed with their meanings, one left out.":
        ("Вікно уроку після надсилання: 13 слів зі значеннями вже на шляху до твого телефона, одне не взято.",
         "La ventana de la clase después de enviar: 13 palabras van camino de tu teléfono, con sus significados, y una queda sin incluir."),

    "Be the first": ("Спробуй", "Pruébalo"),
    "to try it.": ("серед перших.", "antes que nadie."),
    "Leave your email and we’ll write when DuckLarry for Mac is ready, with a code for a free month of Pro.":
        ("Залиш свою пошту, і ми напишемо, коли DuckLarry для Mac буде готовий, і надішлемо код на безкоштовний місяць Pro.",
         "Déjanos tu correo y te escribiremos cuando DuckLarry para Mac esté listo, con un código para un mes gratis de Pro."),
    "Works with DuckLarry on your iPhone.": ("Працює разом із DuckLarry на iPhone.", "Funciona con DuckLarry en tu iPhone."),
    "A free month of Pro": ("Місяць Pro безкоштовно", "Un mes gratis de Pro"),
}

WORDS = {"": {**BOTH, **START}, "mac/": {**BOTH, **MAC}}


def up(page):
    return "../" * page.count("/")


def tie(text, lang):
    """A Ukrainian one-letter word stays with the word after it."""
    return re.sub(r"(?<![\w’ʼ])([УВІЙЗАОувійзао]) (?=\S)", "\\1\u00a0", text) if lang == "uk" else text


def address(value, source, lang, target):
    """An address on the English page `source`, as it reads from `target`, in that language where there is one."""
    if not value or re.match(r"[a-z]+:|#", value):
        return value
    path, mark, rest = value.partition("#")
    path, ask, query = path.partition("?")
    whole = posixpath.normpath(posixpath.join("/", source, path)).lstrip("/")
    if path.endswith("/") or whole in ("", "mac", "partners", "privacy"):
        whole = whole and whole + "/"
    if whole in SECTIONS:
        whole = SECTIONS[whole][lang]
    elif whole == "privacy/":
        whole = PRIVACY[lang]
    else:
        stem, dot, end = whole.rpartition(".")
        if stem.startswith("img/laptop/"):      # the laptop's frames: img/laptop/d/35.avif, img/laptop/uk/d/35.avif
            whole = whole.replace("img/laptop/", "img/laptop/%s/" % lang)
        elif stem in HAS_OWN:
            folder, _, name = stem.rpartition("/")
            whole = "%s/%s/%s.%s" % (folder, lang, name, end)
        if end and not path.endswith("/"):
            assert (SITE / whole).is_file(), "%s: no such file (%s)" % (whole, lang)
    return (up(target) + whole or "./") + ask + query + mark + rest


def page(source, lang):
    """The English page `source` in the language `lang`."""
    target, at = SECTIONS[source][lang], LANGS.index(lang)
    words, used = WORDS[source], set()
    text = (SITE / source / "index.html").read_text(encoding="utf-8")
    text = re.sub(r"<!-- (look|header|film|name|language|counter) -->.*?<!-- /\1 -->", r"<!-- \1 --><!-- /\1 -->", text, flags=re.S)
    text = re.sub(r'<script type="application/ld\+json">.*?</script>\n', "", text, flags=re.S)    # the site's name for search engines: the start page's alone

    def said(w):
        w = html.unescape(w)
        if w in SAME:
            return w
        if w not in words:
            raise SystemExit("languages.py: no %s for %r (%sindex.html)" % (lang, w, source))
        used.add(w)
        return tie(words[w][at], lang)

    def tag(t):
        def attribute(m):
            name, value = m[1], m[2]
            if name in ("href", "src", "poster"):
                value = address(value, source, lang, target)
            elif name == "srcset":
                value = ", ".join(" ".join([address(x.split()[0], source, lang, target)] + x.split()[1:]) for x in value.split(", "))
            elif name in ("alt", "aria-label") and value:
                value = html.escape(said(value))
            return '%s="%s"' % (name, value)

        if t.startswith("<meta"):
            if re.search(r'(name="description"|property="og:(title|description)")', t):
                return re.sub(r'content="([^"]*)"', lambda m: 'content="%s"' % html.escape(said(m[1])), t)
            if 'property="og:image"' in t and source == "mac/":
                return t.replace("img/mac/1-words.jpg", "img/mac2/%s/1-words-full.jpg" % lang)
            return t
        return re.sub(r'(?<![\w-])(href|src|srcset|poster|alt|aria-label)="([^"]*)"', attribute, t)

    def script(t):
        t = re.sub(r"'(Pause the animation|Play the animation)'", lambda m: "'%s'" % said(m[1]), t)
        return t.replace("'img/laptop/'", "'img/laptop/%s/'" % lang).replace("'img/", "'%simg/" % up(target))

    def style(t):
        t = re.sub(r'url\(("?)([^")]+)\1\)', lambda m: "url(%s%s%s)" % (m[1], address(m[2], source, lang, target), m[1]), t)
        return re.sub(r'"(img/[^"]+)" type\(', lambda m: '"%s" type(' % address(m[1], source, lang, target), t)    # image-set()

    out = []
    for piece in re.split(r"(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)", text, flags=re.S):
        if piece.startswith("<!--"):
            out.append(piece)
        elif piece.startswith("<script"):
            out.append(script(piece))
        elif piece.startswith("<style"):
            out.append(style(piece))
        elif piece.startswith("<html"):
            out.append(piece.replace('lang="en"', 'lang="%s"' % lang))
        elif piece.startswith("<"):
            out.append(tag(piece))
        elif piece.strip():
            bare = piece.strip()
            out.append(piece.replace(bare, html.escape(said(bare), quote=False)))
        else:
            out.append(piece)
    left = set(START if source == "" else MAC) - used
    if left:
        raise SystemExit("languages.py: words no longer on %sindex.html: %r" % (source, sorted(left)))
    file = SITE / target / "index.html"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text("".join(out), encoding="utf-8")


def make():
    for source in WORDS:
        for lang in LANGS:
            page(source, lang)
