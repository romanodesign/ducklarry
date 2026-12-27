"""DuckLarry next to Duolingo and Babbel: articles/duolingo-babbel/. What it says of the two comes from their own pages (FACTS in articles.py).

The pictures of the two are from their press pages, whole and unchanged: Duolingo asks for a credit in editorial use,
Babbel names no terms at all. The hearts in Duolingo's pictures are Energy in the app now, and the caption says so.
"""
APPS = ("Duolingo", "Babbel", "DuckLarry")
OWL = '<a href="https://duolingopress.lingoapp.com/s/UI-Screens-R316ve">Duolingo</a>'
BABBEL = '<a href="https://www.babbel.com/press/en-us/downloads/product-babbel">Babbel</a>'
SOURCES = ("https://blog.duolingo.com/duolingo-101-how-to-learn-a-language-on-duolingo/", "https://www.duolingo.com/help",
           "https://www.babbel.com/how-babbel-works", "https://support.babbel.com/hc/en-us/articles/205600228-Vocab-workout-Review")


def pair(left, right):
    return '<div class="pair">\n    <figure>%s</figure>\n    <figure>%s</figure>\n  </div>' % tuple("{%s}<figcaption>%s</figcaption>" % x for x in (left, right))


WORDS = {
    "uk": {
        "title": "DuckLarry, Duolingo чи Babbel: курс чи власний словник",
        "about": "Чим DuckLarry відрізняється від Duolingo та Babbel: хто обирає наступне слово, куди подіти слова з уроку, скільки це коштує і чому курс зі словником добре дружать.",
        "foot": "DuckLarry, Duolingo чи Babbel",
        "h1": "DuckLarry, Duolingo чи Babbel: курс чи власний словник",
        "short": "Коротко: Duolingo та Babbel — це курси, вони ведуть тебе своїм маршрутом. DuckLarry — словник, який збираєш ти зі слів, що трапилися саме тобі. Якщо починаєш із нуля, бери курс. Якщо вже є викладач, книжка чи розмови, із яких сиплються нові слова, бери DuckLarry. А можна й те, і те.",
        "body": """
<section>
  <h2>Хто обирає наступне слово</h2>
  <p>Застосунок для вивчення мов, у ньому живе птах, і цей птах засмучується, коли ти зникаєш. Перша думка зрозуміла: це такий собі Duolingo, тільки з качкою замість сови. Схожість справді є, але на птахах вона й закінчується: самі застосунки роблять різне.</p>
  <p>Курс схожий на екскурсію з гідом. Маршрут уже прокладено, і зупинки обирає не турист: сьогодні вітаємося, завтра замовляємо рибу, за місяць дістаємося минулого часу. Власний словник більше схожий на кишені після прогулянки: у них лежить те, що впало в око саме тобі.</p>
  """ + lanes("робиш ти", "робить застосунок", (
            ("Duolingo та Babbel", ("+обирає тему уроку", "+дає слова цієї теми", "виконуєш вправи", "+повертає ці слова на повторення")),
            ("DuckLarry", ("чуєш слово на уроці, у книжці чи в розмові", "кажеш його вголос", "+додає значення, форми й тему", "зберігаєш", "+повертає твої слова в коротких спринтах")),
        ), "Нове слово в курсі обирає застосунок, а у власному словнику — ти.") + """
</section>
<section>
  <h2>Duolingo: маршрут, яким легко йти щодня</h2>
  <p>У Duolingo курс — це одна стежка з розділів і коротких уроків. Порядок тем склали укладачі курсу, а повторення й роботу над помилками підкидає сам застосунок. Для початку це дуже зручно: відкриваєш, тиснеш велику кнопку, і думати, що вчити сьогодні, уже не треба. Плюс серії, ліги й сова, яку незручно засмучувати.</p>
  """ + pair(("screen duolingo-word | Вправа в Duolingo: нове слово poisson і чотири картинки на вибір", "Duolingo: нове слово обрав курс. Зображення: " + OWL + "."),
             ("phone heard | DuckLarry почув «quisiera cocinar» і знайшов два слова: querer і cocinar", "DuckLarry: нове слово прозвучало на твоєму уроці.")) + """
  <p>Складнощі починаються, коли в тебе зʼявляються власні слова. Викладач сьогодні сказав «оренда», «довідка» і «черга», а на стежці в цей час риба, сир і полуниця. Способу додати до курсу свої слова Duolingo не описує, а в <a href="https://blog.duolingo.com/tips-for-maintaining-streak">одній зі своїх порад</a> сам пропонує записувати нове окремо, у зошит чи в інший застосунок.</p>
  """ + pair(("screen duolingo-path | Стежка курсу в Duolingo: розділ 1, блок 1 і відкритий урок", "Стежка Duolingo: теми йдуть у порядку курсу. Замість сердець у застосунку тепер енергія. Зображення: " + OWL + "."),
             ("phone topics | Слова в DuckLarry за темами: валіза, напої та тварини", "Слова в DuckLarry: теми складаються з того, що додаєш ти.")) + """
</section>
<section>
  <h2>Babbel: курс, який пояснює</h2>
  <p>Babbel теж курс, але спокійніший. Уроки короткі, їх пишуть мовознавці й викладачі, граматику пояснюють словами, а теми взято з життя: познайомитися, замовити їжу, поїхати кудись. Матеріал залежить і від рідної мови, тож це не один і той самий курс, перекладений усіма мовами.</p>
  {theirs babbel-lesson | Урок у Babbel: фото двох людей, фраза «¿Cómo estás?» і переклад під нею | Урок у Babbel. Зображення: """ + BABBEL + """.}
  <p>Слова з уроків Babbel зберігає й повертає на повторення, зі щоразу довшими паузами. Їх можна складати у власні добірки, але тільки з того, що вже було в курсі: додати слово ззовні, за довідкою Babbel, не вийде.</p>
  <p>Для тих, хто вчить мови з української, Babbel має курси англійської, німецької та польської, і вони безкоштовні.</p>
</section>
<section>
  <h2>DuckLarry: словник, який збираєш ти</h2>
  <p>DuckLarry не веде тебе за руку й не вирішує, що сьогодні день риби. Він чекає, поки слово трапиться тобі. Кажеш його вголос, у будь-якій формі, і DuckLarry знаходить значення, додає всі форми, кладе слово до потрібної теми, а далі повертає в коротких спринтах, доки не запамʼятається.</p>
  <p>Тому він найкорисніший не замість викладача чи курсу, а поруч із ними. Він не пояснить, навіщо потрібен артикль, зате слово, яке пояснив хтось інший, уже не загубиться.</p>
  {farm fox-farm | Лис прийшов на ферму: спринт урятує DuckLarry}
</section>
<section>
  <h2>Усе поруч</h2>
  """ + table("Порівняння Duolingo, Babbel і DuckLarry", APPS, (
            ("Що це", "курс від нуля", "курс від нуля", "твій власний словник"),
            ("Хто обирає слова", "курс", "курс", "ти"),
            ("Свої слова", "такої можливості не описано", "не додаються, але слова з уроків можна складати в добірки", "із них усе й складається"),
            ("Повторення", "вбудоване в курс, є й окрема практика слів", "слова з уроків, зі щоразу довшими паузами", "твої слова, за твоїми відповідями, у коротких спринтах"),
            ("Граматика й розмова", "є", "є", "немає, лише форми слів"),
            ("Озвучення", "є", "є", "немає"),
            ("Мови", "понад 40, з української девʼять", "14, з української три: англійська, німецька, польська", "зараз англійська та іспанська"),
            ("Де працює", "iPhone, iPad, Android, браузер", "iPhone, iPad, Android, браузер", "iPhone, скоро Mac"),
            ("Ціна", "безкоштовно з рекламою й запасом енергії; підписка прибирає і те, і те", "підписка або разова купівля, перший урок безкоштовний; курси з української безкоштовні", "безкоштовно до 10 нових слів на день, без обмежень — підписка"),
        )) + """
</section>
<section>
  <h2>Що обрати</h2>
  <ul class="dots">
    <li><b>Duolingo</b>, якщо починаєш із нуля, хочеш учитися безкоштовно й любиш, коли хтось щодня кличе на урок.</li>
    <li><b>Babbel</b>, якщо хочеш зрозумілих пояснень і діалогів, які знадобляться в поїздці.</li>
    <li><b>DuckLarry</b>, якщо вже вчишся з викладачем, читаєш чи розмовляєш, а нові слова нікуди складати.</li>
  </ul>
  <p>Обирати щось одне не обовʼязково. Курс дає основу, викладач виправляє й розмовляє, а DuckLarry памʼятає слова, на яких сьогодні затнулася розмова. Разом у них виходить найкраще.</p>
  <p>Якщо ж ідеться не про курс, а про картки, ось <a href="{articles}anki-quizlet/{lang}">порівняння з Anki та Quizlet</a>.</p>
</section>
<section>
  <h2>Чого DuckLarry не вміє</h2>
  <ul class="dots">
    <li>Навчити мови з нуля: уроків, пояснень граматики й розмовних вправ у ньому немає.</li>
    <li>Озвучити слово.</li>
    <li>Працювати на Android чи в браузері: потрібен iPhone 11 або новіший, з iOS 26 або новішою.</li>
    <li>Допомогти з німецькою, французькою, італійською, португальською чи нідерландською: вони ще попереду, а зараз є англійська та іспанська.</li>
  </ul>
</section>
<section class="small">
  <h2>Звідки факти</h2>
  <p>DuckLarry створив я, тож стороннім мене не назвеш. Факти про Duolingo взято з <a href="%s">його блогу</a> та <a href="%s">довідки</a>, про Babbel — з <a href="%s">його сайту</a> та <a href="%s">довідки</a>, а також зі сторінок обох в App Store. Застосунки змінюються, тож перед вибором перевір, чи все й досі так. Duolingo та Babbel — торговельні марки їхніх власників, DuckLarry з ними не повʼязаний.</p>
</section>
{end Додай своє перше слово}
""" % SOURCES,
    },
    "en": {
        "title": "DuckLarry vs. Duolingo vs. Babbel: a course or your own words?",
        "about": "How DuckLarry differs from Duolingo and Babbel: who picks the next word, where the words from your lessons go, what it costs, and why a course and a dictionary get along.",
        "foot": "DuckLarry vs. Duolingo vs. Babbel",
        "h1": "DuckLarry, Duolingo or Babbel: a course or your own words?",
        "short": "In short: Duolingo and Babbel are courses, and they take you along their own route. DuckLarry is a dictionary you put together yourself, from the words you run into. If you’re starting from zero, take a course. If you already have a tutor, a book or conversations that keep throwing new words at you, take DuckLarry. Or use both.",
        "body": """
<section>
  <h2>Who picks the next word</h2>
  <p>It’s a language app, there’s a bird living in it, and the bird gets upset when you disappear. So it’s natural to assume that DuckLarry is Duolingo with a duck instead of an owl. The resemblance is real, but it pretty much ends there, because the two birds have different jobs.</p>
  <p>A course is a guided tour. The route is already planned, and the tourist doesn’t choose the stops: today we say hello, tomorrow we order fish, next month we reach the past tense. Your own dictionary is more like your pockets after a walk. What’s in there is whatever you picked up.</p>
  """ + lanes("you do it", "the app does it", (
            ("Duolingo and Babbel", ("+picks the topic of the lesson", "+gives you the words for it", "do the exercises", "+brings those words back for review")),
            ("DuckLarry", ("hear a word in a lesson, a book or a conversation", "say it out loud", "+adds the meaning, the forms and the topic", "save it", "+brings your words back in short sprints")),
        ), "In a course, the app picks the new word. In your dictionary, you do.") + """
</section>
<section>
  <h2>Duolingo: a route that’s easy to walk every day</h2>
  <p>A Duolingo course is a single path made of sections and short lessons. The people who design it decide the order of topics, and the app slips in reviews and your past mistakes on its own. When you’re starting out, that’s a relief: you open it, press the big button, and never have to wonder what to study today. Then there are the streaks, the leagues and an owl you’d feel bad about disappointing.</p>
  """ + pair(("screen duolingo-word | An exercise in Duolingo: the new word poisson and four pictures to choose from", "Duolingo: the course picked the new word. Image: " + OWL + "."),
             ("phone heard | DuckLarry heard “quisiera cocinar” and found two words, querer and cocinar", "DuckLarry: the new word came up in your own lesson.")) + """
  <p>It gets harder once you have words of your own. Your tutor said “rent,” “paperwork” and “waiting in line” today, and the path is still on fish, cheese and strawberries. Duolingo doesn’t describe any way to add your own words to a course. In <a href="https://blog.duolingo.com/tips-for-maintaining-streak">one of its own tips</a>, it suggests writing new vocabulary down separately, in a notebook or another app.</p>
  """ + pair(("screen duolingo-path | The path of a Duolingo course: section 1, unit 1, with a lesson open", "Duolingo’s path: topics come in the order of the course. The app now has energy instead of hearts. Image: " + OWL + "."),
             ("phone topics | Words by topic in DuckLarry, with animals among them", "Words in DuckLarry: the topics fill up with whatever you add.")) + """
</section>
<section>
  <h2>Babbel: a course that explains</h2>
  <p>Babbel is a course too, but a calmer one. The lessons are short and written by linguists and teachers, grammar is explained in plain words, and the topics come from real life: meeting people, ordering food, going places. The material also depends on your native language, so it isn’t one course translated into every language.</p>
  {theirs babbel-lesson | A Babbel lesson: a photo of two people, the phrase “¿Cómo estás?” and its translation below | A lesson in Babbel. Image: """ + BABBEL + """.}
  <p>Babbel keeps the words from your lessons and brings them back at longer and longer intervals. You can group them into collections of your own, but only from what the course has already covered. According to Babbel’s help pages, you can’t add a word from somewhere else.</p>
</section>
<section>
  <h2>DuckLarry: a dictionary you put together</h2>
  <p>DuckLarry doesn’t take you by the hand or decide that today is fish day. He waits for a word to come your way. You say it out loud, in any form, and he finds the meaning, adds all the forms, files it under the right topic and then keeps bringing it back in short sprints until it sticks.</p>
  <p>That’s why he’s at his best alongside a tutor or a course, not in place of one. He won’t explain when to use ser and when to use estar. But once somebody has explained it, the words won’t get lost.</p>
  {farm fox-farm | The fox is at the farm: a sprint keeps DuckLarry safe}
</section>
<section>
  <h2>Side by side</h2>
  """ + table("Duolingo, Babbel and DuckLarry compared", APPS, (
            ("What it is", "a course from zero", "a course from zero", "your own dictionary"),
            ("Who picks the words", "the course", "the course", "you"),
            ("Your own words", "no such option described", "can’t be added, but you can group the words from your lessons", "that’s what it’s made of"),
            ("Review", "built into the course, plus separate word practice", "words from your lessons, with longer and longer breaks", "your words, following your answers, in short sprints"),
            ("Grammar and speaking", "yes", "yes", "no, only the forms of words"),
            ("Audio", "yes", "yes", "no"),
            ("Languages", "more than 40", "14 in all, 13 for English speakers", "Spanish and English for now"),
            ("Where it works", "iPhone, iPad, Android, web", "iPhone, iPad, Android, web", "iPhone, Mac coming soon"),
            ("Price", "free with ads and limited energy; a subscription removes both", "a subscription or a one-time purchase; the first lesson is free", "free for up to 10 new words a day; a subscription removes the limit"),
        )) + """
</section>
<section>
  <h2>Which one to pick</h2>
  <ul class="dots">
    <li><b>Duolingo</b>, if you’re starting from zero, want to learn for free and need somebody to nudge you every day.</li>
    <li><b>Babbel</b>, if you want clear explanations and dialogues you’ll use on a trip.</li>
    <li><b>DuckLarry</b>, if you already study with a tutor, read or talk to people, and your new words have nowhere to go.</li>
  </ul>
  <p>You don’t have to choose just one. A course gives you the basics, a tutor corrects you and keeps you talking, and DuckLarry remembers the words you tripped over today. They get along just fine.</p>
  <p>And if you’re looking at flashcards rather than courses, here’s <a href="{articles}anki-quizlet/{lang}">how DuckLarry compares with Anki and Quizlet</a>.</p>
</section>
<section>
  <h2>What DuckLarry can’t do</h2>
  <ul class="dots">
    <li>Teach you a language from zero: there are no lessons, grammar explanations or speaking exercises.</li>
    <li>Read a word out loud.</li>
    <li>Run on Android or in a browser: you need an iPhone 11 or newer with iOS 26 or later.</li>
    <li>Help you with German, French, Italian, Portuguese or Dutch yet. Right now there’s Spanish and English.</li>
  </ul>
</section>
<section class="small">
  <h2>Where the facts come from</h2>
  <p>I built DuckLarry, so I’m not a neutral judge. The facts about Duolingo come from <a href="%s">its blog</a> and <a href="%s">help center</a>, the ones about Babbel from <a href="%s">its website</a> and <a href="%s">help pages</a>, plus the App Store pages for both. Apps change, so check that it all still holds before you choose. Duolingo and Babbel are trademarks of their owners; DuckLarry isn’t affiliated with them.</p>
</section>
{end Add your first word}
""" % SOURCES,
    },
    "es": {
        "title": "DuckLarry, Duolingo o Babbel: ¿curso o tu propio diccionario?",
        "about": "En qué se diferencia DuckLarry de Duolingo y Babbel: quién elige la siguiente palabra, dónde van las de tus clases, cuánto cuesta y por qué curso y diccionario se llevan bien.",
        "foot": "DuckLarry, Duolingo o Babbel",
        "h1": "DuckLarry, Duolingo o Babbel: un curso o tu propio diccionario",
        "short": "En resumen: Duolingo y Babbel son cursos y te llevan por su ruta. DuckLarry es un diccionario que vas haciendo tú con las palabras que te salen al paso. Si empiezas de cero, elige un curso. Si ya tienes un profe, un libro o conversaciones de las que no paran de salir palabras nuevas, elige DuckLarry. O quédate con los dos.",
        "body": """
<section>
  <h2>Quién elige la siguiente palabra</h2>
  <p>Una aplicación de idiomas en la que vive un bicho con plumas al que le sienta fatal que desaparezcas. Lo primero que uno piensa es que DuckLarry será un Duolingo con pato en lugar de búho. Algo de eso hay, pero ahí se acaba el parecido: se dedican a cosas distintas.</p>
  <p>Un curso es como una visita guiada. La ruta ya está hecha y las paradas no las elige el turista: hoy saludamos, mañana pedimos pescado y dentro de un mes llegamos al pasado. Tu propio diccionario se parece más a los bolsillos después de un paseo: ahí dentro está lo que has ido recogiendo tú.</p>
  """ + lanes("lo haces tú", "lo hace la app", (
            ("Duolingo y Babbel", ("+elige el tema de la lección", "+te da las palabras de ese tema", "haces los ejercicios", "+te trae esas palabras para repasarlas")),
            ("DuckLarry", ("oyes una palabra en clase, en un libro o en una conversación", "la dices en voz alta", "+añade el significado, las formas y el tema", "la guardas", "+te trae tus palabras en sprints cortos")),
        ), "En un curso la palabra nueva la elige la app; en tu diccionario, tú.") + """
</section>
<section>
  <h2>Duolingo: una ruta fácil de seguir cada día</h2>
  <p>Un curso de Duolingo es un solo camino hecho de secciones y lecciones cortas. El orden de los temas lo deciden quienes diseñan el curso, y los repasos y tus errores los va colando la propia app. Para empezar es comodísimo: la abres, pulsas el botón grande y no tienes que pensar qué toca hoy. Súmale las rachas, las ligas y un búho al que da apuro decepcionar.</p>
  """ + pair(("screen duolingo-word | Un ejercicio de Duolingo: la palabra nueva poisson y cuatro imágenes para elegir", "Duolingo: la palabra nueva la ha elegido el curso. Imagen: " + OWL + "."),
             ("phone heard | DuckLarry oyó «I bought tickets» y encontró dos palabras: buy y ticket", "DuckLarry: la palabra nueva ha salido en tu clase.")) + """
  <p>La cosa se complica cuando empiezas a tener palabras propias. Tu profe ha dicho hoy «alquiler», «papeleo» y «cola», y el camino anda con el pescado, el queso y las fresas. Duolingo no describe ninguna forma de añadir tus palabras al curso, y en <a href="https://blog.duolingo.com/tips-for-maintaining-streak">uno de sus consejos</a> él mismo propone apuntar lo nuevo aparte, en un cuaderno o en otra aplicación.</p>
  """ + pair(("screen duolingo-path | El camino de un curso de Duolingo: sección 1, unidad 1, con una lección abierta", "El camino de Duolingo: los temas van en el orden del curso. En la app, los corazones ahora son energía. Imagen: " + OWL + "."),
             ("phone topics | Palabras por tema en DuckLarry, con las bebidas entre ellas", "Las palabras en DuckLarry: los temas salen de lo que añades tú.")) + """
</section>
<section>
  <h2>Babbel: un curso que explica</h2>
  <p>Babbel también es un curso, pero más tranquilo. Las lecciones son cortas y las escriben lingüistas y profesores, la gramática viene explicada y los temas salen de la vida: conocer a alguien, pedir comida, irse de viaje. El material depende además de tu lengua materna, así que no es el mismo curso traducido a cada idioma.</p>
  {theirs babbel-lesson | Una lección de Babbel: una foto de dos personas, la frase «¿Cómo estás?» y debajo su traducción | Una lección de Babbel. Imagen: """ + BABBEL + """.}
  <p>Babbel guarda las palabras de tus lecciones y te las hace repasar con pausas cada vez más largas. Puedes agruparlas en colecciones propias, pero solo con lo que ya ha salido en el curso: según su ayuda, no se puede añadir una palabra de fuera.</p>
</section>
<section>
  <h2>DuckLarry: un diccionario que haces tú</h2>
  <p>DuckLarry no te lleva de la mano ni decide que hoy toca pescado. Espera a que una palabra se cruce en tu camino. La dices en voz alta, en cualquier forma, y él encuentra el significado, añade todas las formas, la guarda en su tema y después te la va trayendo en sprints cortos hasta que se te queda.</p>
  <p>Por eso funciona mejor junto a un profe o un curso que en su lugar. No te va a explicar cuándo se usa el «present perfect», pero las palabras que salgan en esa clase ya no se perderán.</p>
  {farm fox-farm | El zorro ha llegado a la granja: un sprint salva a DuckLarry}
</section>
<section>
  <h2>Los tres, frente a frente</h2>
  """ + table("Comparación de Duolingo, Babbel y DuckLarry", APPS, (
            ("Qué es", "un curso desde cero", "un curso desde cero", "tu propio diccionario"),
            ("Quién elige las palabras", "el curso", "el curso", "tú"),
            ("Tus propias palabras", "no describe esa opción", "no se añaden, pero puedes agrupar las de tus lecciones", "está hecho de ellas"),
            ("Repaso", "dentro del curso, y además hay práctica de palabras", "las palabras de tus lecciones, con pausas cada vez más largas", "tus palabras, según tus respuestas, en sprints cortos"),
            ("Gramática y conversación", "sí", "sí", "no, solo las formas de las palabras"),
            ("Audio", "sí", "sí", "no"),
            ("Idiomas", "más de 40 en total", "14 en total", "por ahora, inglés y español"),
            ("Dónde funciona", "iPhone, iPad, Android, navegador", "iPhone, iPad, Android, navegador", "iPhone y, pronto, Mac"),
            ("Precio", "gratis con anuncios y energía limitada; la suscripción quita las dos cosas", "suscripción o pago único; la primera lección es gratis", "gratis hasta 10 palabras nuevas al día; la suscripción quita el límite"),
        )) + """
</section>
<section>
  <h2>Cuál elegir</h2>
  <ul class="dots">
    <li><b>Duolingo</b>, si empiezas de cero, quieres aprender gratis y te viene bien que alguien te lo recuerde cada día.</li>
    <li><b>Babbel</b>, si quieres explicaciones claras y diálogos que te sirvan en un viaje.</li>
    <li><b>DuckLarry</b>, si ya estudias con un profe, lees o conversas y no sabes dónde meter las palabras nuevas.</li>
  </ul>
  <p>Tampoco hace falta quedarse con uno solo. El curso te da la base, el profe te corrige y te hace hablar, y DuckLarry se acuerda de las palabras con las que hoy has tropezado. Juntos es como mejor funcionan.</p>
  <p>Y si lo que buscas no es un curso, sino tarjetas, aquí tienes <a href="{articles}anki-quizlet/{lang}">la comparación con Anki y Quizlet</a>.</p>
</section>
<section>
  <h2>Lo que DuckLarry no sabe hacer</h2>
  <ul class="dots">
    <li>Enseñarte un idioma desde cero: no tiene lecciones, explicaciones de gramática ni ejercicios para hablar.</li>
    <li>Leer una palabra en voz alta.</li>
    <li>Funcionar en Android o en el navegador: hace falta un iPhone 11 o posterior con iOS 26 o posterior.</li>
    <li>Ayudarte con el alemán, el francés, el italiano, el portugués o el neerlandés: aún están por llegar. Por ahora hay inglés y español.</li>
  </ul>
</section>
<section class="small">
  <h2>De dónde salen los datos</h2>
  <p>DuckLarry lo creé yo, así que no soy imparcial. Los datos sobre Duolingo salen de <a href="%s">su blog</a> y de <a href="%s">su ayuda</a>; los de Babbel, de <a href="%s">su web</a> y de <a href="%s">su ayuda</a>; y los de ambos, también de sus páginas en el App Store. Las aplicaciones cambian, así que comprueba que todo siga igual antes de elegir. Duolingo y Babbel son marcas de sus propietarios; DuckLarry no tiene relación con ellos.</p>
</section>
{end Añade tu primera palabra}
""" % SOURCES,
    },
}
