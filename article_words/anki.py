"""DuckLarry next to Anki and Quizlet: articles/anki-quizlet/. What it says of the two comes from their own pages (FACTS in articles.py)."""
ANKI, QUIZLET = "https://docs.ankiweb.net/", "https://help.quizlet.com/"


APPS = ("Anki", "Quizlet", "DuckLarry")
# The two pictures of Anki are from its own manual, whole and unchanged; the licence asks for the authors, itself and a link.
MANUAL = "https://github.com/ankitects/anki-manual/blob/main/src/media/"
LICENCE = "https://creativecommons.org/licenses/by-sa/4.0/"


def source(told, file):
    return told % ('<a href="%s%s">Anki Manual</a>, <a href="%s">CC BY-SA 4.0</a>' % (MANUAL, file, LICENCE))


WORDS = {
    "uk": {
        "title": "DuckLarry, Anki чи Quizlet: що обрати для слів",
        "about": "Чесне порівняння DuckLarry з Anki та Quizlet: звідки береться картка, хто додає форми, як влаштоване повторення, скільки це коштує і чого DuckLarry не вміє.",
        "foot": "DuckLarry, Anki чи Quizlet",
        "h1": "DuckLarry, Anki чи Quizlet: що обрати для слів",
        "short": "Коротко: Anki підійде, якщо хочеш учити що завгодно й налаштувати все під себе. Quizlet — якщо потрібні готові набори або ігри для групи. DuckLarry — якщо нові слова зʼявляються на уроках і в розмовах, а робити з них картки не хочеться.",
        "body": """
<section>
  <h2>Порівняння</h2>
  <p>DuckLarry створив я, тож стороннім мене не назвеш. Тому факти про Anki та Quizlet узято з їхніх сторінок, а про DuckLarry сказано й те, чого він не вміє. А поради вже мої власні.</p>
  """ + table("Порівняння Anki, Quizlet і DuckLarry", APPS, (
            ("Що вчити", "будь-що", "будь-що", "слова: зараз англійські та іспанські"),
            ("Звідки картка", "робиш її, імпортуєш список або береш готову колоду", "робиш її, вставляєш список, береш готовий набір або просиш ШІ скласти чернетку", "кажеш або вводиш слово"),
            ("Значення й форми", "додаєш, імпортуєш або береш зі спільної колоди, доповнення чи іншого застосунку", "значення підказує; форми є, якщо їх додаєш ти, автор набору або ШІ", "зʼявляються самі"),
            ("Повторення", "за твоїми відповідями, з точними налаштуваннями", "кілька режимів; частина, як-от інтервальне повторення, за твоїми відповідями", "за твоїми відповідями, короткими спринтами"),
            ("Готові набори", "багато спільних колод", "дуже багато наборів від інших людей", "немає"),
            ("Озвучення", "є", "є", "немає"),
            ("Де працює", "Windows, macOS, Linux, iPhone, iPad, Android, браузер", "браузер, iPhone, iPad, Android", "iPhone, скоро Mac"),
            ("Ціна", "безкоштовно, лише застосунок для iPhone та iPad платний: купуєш один раз", "безкоштовно з рекламою й обмеженнями; платні плани їх зменшують або знімають", "безкоштовно до 10 нових слів на день, без обмежень — підписка"),
        )) + """
</section>
<section>
  <h2>Одне слово, три шляхи</h2>
  <p>Уяви: викладач розповідає, як не міг потрапити додому, і каже «I forgot my keys». Фразу шкода загубити. Ось скільки кроків від неї до першого повторення.</p>
  """ + lanes("робиш ти", "робить застосунок", (
            ("Anki", ("обираєш або створюєш колоду", "вписуєш слово", "вписуєш значення", "вписуєш форми: forgot, forgotten", "+планує повторення")),
            ("Quizlet", ("створюєш набір і даєш йому назву", "вписуєш слово", "+підказує значення", "вписуєш форми: forgot, forgotten", "+планує повторення в одному з режимів")),
            ("DuckLarry", ("кажеш фразу вголос", "+знаходить слова та їхні значення", "+додає всі форми", "+добирає тему", "зберігаєш", "+планує повторення")),
        ), "Так виглядає шлях, коли картку створюєш з нуля. Готова колода чи набір, а в Quizlet ще й ШІ, його скорочують.") + """
  <p><b>В Anki</b> картка починається з порожнього вікна. Угорі обираєш колоду, далі заповнюєш два поля: що побачиш спершу і що згадуватимеш. З однієї нотатки можуть вийти картки в обидва боки. Це найгнучкіший спосіб із трьох: полів додаєш скільки хочеш, вигляд їм даєш який хочеш, але й заповнюєш їх ти.</p>
  {theirs anki-add | Вікно додавання картки в Anki: тип, колода, порожні поля Front і Back та рядок для міток | """ + source("Вікно, у якому додають картку в Anki. Зображення: %s.", "add_screen.png") + """}
  <p><b>У Quizlet</b> картки живуть наборами: спершу назва, потім стовпчик слів і стовпчик значень. Поки пишеш, він підказує визначення, а ще може скласти чернетку набору з твоїх нотаток. Форми дієслова будуть там, якщо їх додаєш ти, автор набору або ШІ.</p>
  <p><b>У DuckLarry</b> кажеш усю фразу так, як вона прозвучала. Він знаходить у ній forget і key, показує значення, усі форми й тему. Лишається зберегти й слухати далі.</p>
  {shot lesson-words/heard | DuckLarry почув «I forgot my keys» і знайшов у фразі два слова: forget і key}
</section>
<section>
  <h2>Хто наводить лад</h2>
  <p>Коли слів стає кілька сотень, виникає питання, якого спочатку ніхто не чекає: куди їх складати. В Anki це колоди, підколоди й мітки, у Quizlet набори й теки. Хтось любить таку роботу, і тоді порядок виходить саме той, що треба. А хтось створює теку «Різне», і за місяць у ній лежить усе.</p>
  {theirs anki-decks | Список колод в Anki: Geography, Languages з підколодами English, German і Spanish, My Deck та Other | """ + source("Колоди в Anki: назви й порядок придумуєш ти. Зображення: %s.", "decks_screen.png") + """}
  <p>DuckLarry розкладає слова за темами сам. Молоко, кава й вода опиняються в «Напоях», навіть якщо між ними минув місяць, і тему можна взяти в спринт перед поїздкою чи зустріччю.</p>
  {shot story/topics | Слова в DuckLarry за темами: у групі «Напої» milk, wine, coffee і water}
</section>
<section>
  <h2>Обери Anki, якщо</h2>
  <ul class="dots">
    <li>хочеш самостійно вирішувати, який вигляд має картка і як часто вона повертається;</li>
    <li>хочеш учитися безкоштовно й офлайн, на компʼютері чи Android;</li>
    <li>не хочеш підписок: Anki безкоштовний, а застосунок для iPhone купують один раз.</li>
  </ul>
  <p>Найкорисніший Anki тоді, коли є час на картки й налаштування або знайшлася добра готова колода.</p>
</section>
<section>
  <h2>Обери Quizlet, якщо</h2>
  <ul class="dots">
    <li>викладач уже зібрав набір для групи;</li>
    <li>готуєшся до тесту, і потрібний набір хтось уже зробив;</li>
    <li>хочеться ігор, у які можна грати цілим класом;</li>
    <li>хочеш чути слова без жодних налаштувань.</li>
  </ul>
</section>
<section>
  <h2>Обери DuckLarry, якщо</h2>
  <ul class="dots">
    <li>нові слова зʼявляються на уроках із викладачем, у книжках і розмовах;</li>
    <li>не хочеться робити картки після кожного уроку;</li>
    <li>важливо впізнавати слово в будь-якій формі: go, went, gone чи quiero, quise, quisiera;</li>
    <li>простіше займатися щодня, коли на тебе чекає качка.</li>
  </ul>
  {shot lesson-words/ask | Питання спринту в DuckLarry: яке слово означає «забувати»? Варіанти: forget, waiter, horse}
</section>
<section>
  <h2>Чого DuckLarry не вміє</h2>
  <ul class="dots">
    <li>Працює лише на iPhone 11 і новіших, від iOS 26. Скоро буде версія для Mac, а для Android і браузера версій немає. Anki та Quizlet там працюють.</li>
    <li>Зараз у ньому можна вчити лише англійські та іспанські слова. В Anki та Quizlet — будь-що.</li>
    <li>Готових наборів немає: словник наповнюєш ти.</li>
    <li>Слова не озвучує.</li>
    <li>Безкоштовно можна додати до 10 нових слів на день.</li>
  </ul>
</section>
<section>
  <h2>Можна й разом</h2>
  <p>Набір від викладача може лишатися в Quizlet, велика колода — в Anki, а слова з твоїх уроків — у DuckLarry. Хоч де лежать слова, згадувати їх усе одно доведеться: <a href="{articles}lesson-words/{lang}">ось пʼять кроків, які працюють у будь-якому застосунку</a>.</p>
  <p>А якщо обираєш між словником і курсом, ось <a href="{articles}duolingo-babbel/{lang}">порівняння з Duolingo та Babbel</a>.</p>
</section>
<section class="small">
  <h2>Звідки факти</h2>
  <p>З <a href=\"""" + ANKI + """\">довідки Anki</a>, <a href=\"""" + QUIZLET + """\">довідки Quizlet</a> та їхніх сторінок в App Store. Застосунки змінюються, тож перед вибором перевір, чи все й досі так. Anki та Quizlet — торговельні марки їхніх власників, DuckLarry з ними не повʼязаний.</p>
</section>
{end Спробуй на одному слові}
""",
    },
    "en": {
        "title": "DuckLarry vs. Anki vs. Quizlet: which one for vocabulary?",
        "about": "An honest comparison of DuckLarry, Anki and Quizlet for vocabulary: where a card comes from, who adds the forms, how review works, what it costs, and what DuckLarry can’t do.",
        "foot": "DuckLarry vs. Anki vs. Quizlet",
        "h1": "DuckLarry, Anki or Quizlet: which one for vocabulary?",
        "short": "In short: pick Anki if you want to study any subject at all and set things up your way. Pick Quizlet if you need ready-made sets or games for a group. Pick DuckLarry if new words come from your lessons and conversations, and you don’t want to turn them into cards.",
        "body": """
<section>
  <h2>Side by side</h2>
  <p>I built DuckLarry, so I’m not a neutral judge. That’s why the facts about Anki and Quizlet come from their own pages, and the part about DuckLarry includes what he can’t do. The advice is mine.</p>
  """ + table("Anki, Quizlet and DuckLarry compared", APPS, (
            ("What you can learn", "anything", "anything", "words: Spanish and English for now"),
            ("Where a card comes from", "you make it, import a list or take a shared deck", "you make it, paste in a list, take a ready-made set or have AI draft one", "you say the word or type it"),
            ("Meaning and forms", "you add or import them, or take them from a shared deck, an add-on or another app", "it suggests meanings; the forms are there if you, the set’s author or AI added them", "filled in for you"),
            ("Review", "follows your answers, with fine-grained settings", "several modes; some, like spaced repetition, follow your answers", "follows your answers, in short sprints"),
            ("Ready-made sets", "plenty of shared decks", "a huge number of sets made by others", "none"),
            ("Audio", "yes", "yes", "no"),
            ("Where it works", "Windows, macOS, Linux, iPhone, iPad, Android, web", "web, iPhone, iPad, Android", "iPhone, Mac coming soon"),
            ("Price", "free, except the iPhone and iPad app, which you buy once", "free with ads and limits; paid plans reduce or remove them", "free for up to 10 new words a day; a subscription removes the limit"),
        )) + """
</section>
<section>
  <h2>One word, three ways</h2>
  <p>Say you’re in a lesson, and your tutor plays a customer in a café: “Quisiera un café.” It’s a great word, and you’d hate to lose it. Here’s how many steps there are between that sentence and your first review.</p>
  """ + lanes("you do it", "the app does it", (
            ("Anki", ("pick or create a deck", "type the word", "type the meaning", "type the forms: quiero, quise, quisiera", "+schedules the reviews")),
            ("Quizlet", ("create a set and name it", "type the word", "+suggests a meaning", "type the forms: quiero, quise, quisiera", "+schedules the reviews in one of its modes")),
            ("DuckLarry", ("say the phrase out loud", "+finds the words and their meanings", "+adds every form", "+picks the topic", "save", "+schedules the reviews")),
        ), "This is what it takes to make a card yourself. A shared deck, a ready-made set or Quizlet’s AI gets you there faster.") + """
  <p><b>In Anki</b>, a card starts as an empty window. You pick a deck at the top, then fill in two fields: what you’ll see first and what you’ll have to recall. One note can give you cards in both directions. It’s the most flexible of the three, because you can have as many fields as you like and make them look however you want. But you’re the one who fills them in.</p>
  {theirs anki-add | Anki’s window for adding a card: the type, the deck, empty Front and Back fields and a row for tags | """ + source("The window where you add a card in Anki. Image: %s.", "add_screen.png") + """}
  <p><b>In Quizlet</b>, cards live in sets: first a title, then a column of terms and a column of definitions. It suggests definitions as you type, and it can draft a whole set from your notes. The forms of a verb are there if you, the set’s author or AI added them.</p>
  <p><b>In DuckLarry</b>, you say the whole phrase the way you heard it. Say “quisiera cocinar” (“I’d like to cook”), and he finds querer and cocinar in it and shows you their meanings, all their forms and their topics. All that’s left is to save them and get back to the conversation.</p>
  {shot spanish-verb-forms/heard | DuckLarry heard “quisiera cocinar” and found querer and cocinar with their meanings, forms and topics}
</section>
<section>
  <h2>Who keeps things tidy</h2>
  <p>Once you have a few hundred words, you need somewhere to put them all. Anki has decks, subdecks and tags; Quizlet has sets and folders. Some people love this kind of work, and they end up with exactly the order they want. Others make a folder called “Misc,” and a month later everything is in it.</p>
  {theirs anki-decks | Anki’s list of decks: Geography, Languages with English, German and Spanish inside, My Deck and Other | """ + source("Decks in Anki: the names and the order are up to you. Image: %s.", "decks_screen.png") + """}
  <p>DuckLarry sorts words into topics on his own. A horse, a cat and a dog end up together under Animals, even if you added them a month apart, and you can do a sprint on just one topic before a trip or a meeting.</p>
  {shot story/topics | Words by topic in DuckLarry: el caballo, el gato and el perro under Animals}
</section>
<section>
  <h2>Pick Anki if</h2>
  <ul class="dots">
    <li>you want to decide what a card looks like and how often it comes back;</li>
    <li>you want to study offline for free on a computer or Android;</li>
    <li>you don’t want a subscription: Anki is free, and the iPhone app is a one-time purchase.</li>
  </ul>
  <p>It’s at its best when you have time for cards and settings, or when you find a good shared deck.</p>
</section>
<section>
  <h2>Pick Quizlet if</h2>
  <ul class="dots">
    <li>your teacher already has a set for the group;</li>
    <li>you’re studying for a test, and someone has already made the set you need;</li>
    <li>you want games a whole class can play;</li>
    <li>you want to hear the words without setting anything up.</li>
  </ul>
</section>
<section>
  <h2>Pick DuckLarry if</h2>
  <ul class="dots">
    <li>your new words come from lessons with a tutor, books and conversations;</li>
    <li>you don’t want to make cards after every lesson;</li>
    <li>you want to recognize a word in any form: quiero, quise, quisiera;</li>
    <li>you find it easier to practice every day when a duck is waiting for you.</li>
  </ul>
  {shot lesson-words/ask | A sprint question in DuckLarry: which word means “to forget”? The choices are mesa, olvidar and amigo}
</section>
<section>
  <h2>What DuckLarry can’t do</h2>
  <ul class="dots">
    <li>He only runs on an iPhone 11 or newer with iOS 26 or later. Mac is coming soon; there’s no Android or web version. Anki and Quizlet work on both.</li>
    <li>For now he only teaches Spanish and English words. In Anki and Quizlet, you can study anything.</li>
    <li>There are no ready-made sets: you fill the dictionary yourself.</li>
    <li>He doesn’t read words out loud.</li>
    <li>Without a subscription, you can add up to 10 new words a day.</li>
  </ul>
</section>
<section>
  <h2>You can use them together</h2>
  <p>Your teacher’s set can stay in Quizlet, your big deck in Anki, and the words from your own lessons in DuckLarry. Wherever you keep them, you still have to recall them. <a href="{articles}lesson-words/{lang}">Here are five steps that work in any app</a>.</p>
  <p>And if you’re choosing between a dictionary and a course, here’s <a href="{articles}duolingo-babbel/{lang}">how DuckLarry compares with Duolingo and Babbel</a>.</p>
</section>
<section class="small">
  <h2>Where the facts come from</h2>
  <p>From <a href=\"""" + ANKI + """\">Anki’s manual</a>, <a href=\"""" + QUIZLET + """\">Quizlet’s help center</a> and their App Store pages. Apps change, so check that it all still holds before you choose. Anki and Quizlet are trademarks of their owners; DuckLarry isn’t affiliated with them.</p>
</section>
{end Try it with one word}
""",
    },
    "es": {
        "title": "DuckLarry, Anki o Quizlet para aprender vocabulario",
        "about": "Comparación honesta de DuckLarry con Anki y Quizlet: de dónde sale una tarjeta, quién añade las formas, cómo se repasa, cuánto cuesta y qué no sabe hacer DuckLarry.",
        "foot": "DuckLarry, Anki o Quizlet",
        "h1": "DuckLarry, Anki o Quizlet: cuál elegir para aprender vocabulario",
        "short": "En resumen: elige Anki si quieres aprender de todo y configurarlo a tu gusto. Quizlet, si necesitas conjuntos de tarjetas ya hechos o juegos para un grupo. DuckLarry, si tus palabras nuevas salen de clases y conversaciones y no quieres convertirlas en tarjetas.",
        "body": """
<section>
  <h2>Comparativa</h2>
  <p>DuckLarry lo creé yo, así que no soy imparcial. Por eso, los datos sobre Anki y Quizlet salen de sus propias páginas, y lo de DuckLarry incluye lo que no sabe hacer. Los consejos son míos.</p>
  """ + table("Comparación de Anki, Quizlet y DuckLarry", APPS, (
            ("Qué se aprende", "de todo", "de todo", "palabras: por ahora, en inglés y español"),
            ("De dónde sale la tarjeta", "la haces tú, importas una lista o usas un mazo compartido", "la haces tú, pegas una lista, usas un conjunto ya hecho o pides un borrador a la IA", "dices la palabra o la escribes"),
            ("Significado y formas", "los añades o importas tú, o vienen de un mazo compartido, un complemento u otra app", "sugiere significados; las formas están si las añadiste tú, el autor del conjunto o la IA", "aparecen solos"),
            ("Repaso", "según tus respuestas, con ajustes muy precisos", "varios modos; algunos, como la repetición espaciada, según tus respuestas", "según tus respuestas, en sprints cortos"),
            ("Conjuntos ya hechos", "muchos mazos compartidos", "muchísimos conjuntos hechos por otras personas", "no hay"),
            ("Audio", "sí", "sí", "no"),
            ("Dónde funciona", "Windows, macOS, Linux, iPhone, iPad, Android, navegador", "navegador, iPhone, iPad, Android", "iPhone y, pronto, Mac"),
            ("Precio", "gratis, salvo la app para iPhone y iPad, que se compra una vez", "gratis con anuncios y límites; los planes de pago los reducen o los quitan", "gratis hasta 10 palabras nuevas al día; la suscripción quita el límite"),
        )) + """
</section>
<section>
  <h2>Una palabra, tres caminos</h2>
  <p>Imagina que tu profe te cuenta su fin de semana y dice: «I bought tickets». Ese bought te vendría bien y da pena perderlo. Estos son los pasos que hay entre esa frase y tu primer repaso.</p>
  """ + lanes("lo haces tú", "lo hace la app", (
            ("Anki", ("eliges o creas un mazo", "escribes la palabra", "escribes el significado", "escribes las formas: buys, bought, buying", "+programa los repasos")),
            ("Quizlet", ("creas un conjunto y le pones nombre", "escribes la palabra", "+sugiere el significado", "escribes las formas: buys, bought, buying", "+programa los repasos en uno de sus modos")),
            ("DuckLarry", ("dices la frase en voz alta", "+encuentra las palabras y su significado", "+añade todas las formas", "+elige el tema", "guardas", "+programa los repasos")),
        ), "Así es el camino cuando la tarjeta la haces tú. Un mazo compartido, un conjunto ya hecho o la IA de Quizlet lo acortan.") + """
  <p><b>En Anki</b> una tarjeta empieza siendo una ventana vacía. Arriba eliges el mazo y luego rellenas dos campos: lo que verás primero y lo que tendrás que recordar. De una nota pueden salir tarjetas en los dos sentidos. Es la opción más flexible de las tres, porque puedes poner los campos que quieras y con el aspecto que quieras. Eso sí, los rellenas tú.</p>
  {theirs anki-add | La ventana para añadir una tarjeta en Anki: el tipo, el mazo, los campos Front y Back vacíos y una fila para etiquetas | """ + source("La ventana donde se añade una tarjeta en Anki. Imagen: %s.", "add_screen.png") + """}
  <p><b>En Quizlet</b> las tarjetas viven en conjuntos: primero el título y luego una columna de términos y otra de definiciones. Mientras escribes te sugiere definiciones, y también puede preparar un borrador del conjunto a partir de tus apuntes. Las formas del verbo estarán si las añadiste tú, el autor del conjunto o la IA.</p>
  <p><b>A DuckLarry</b> le dices la frase entera, tal como la has oído. Él encuentra buy y ticket, y te muestra el significado, todas las formas y el tema. Solo queda guardarlas y volver a la conversación.</p>
  {shot english-irregular-verbs/heard | DuckLarry oyó «I bought tickets» y encontró buy y ticket, con sus significados, formas y temas}
</section>
<section>
  <h2>Quién pone orden</h2>
  <p>Cuando ya tienes unos cientos de palabras, aparece una pregunta con la que nadie contaba: dónde se guarda todo eso. En Anki hay mazos, submazos y etiquetas; en Quizlet, conjuntos y carpetas. A algunas personas les encanta ese trabajo y consiguen justo el orden que quieren. Otras crean una carpeta llamada «Varios» y al mes está todo ahí.</p>
  {theirs anki-decks | La lista de mazos de Anki: Geography, Languages con English, German y Spanish dentro, My Deck y Other | """ + source("Los mazos de Anki: los nombres y el orden los pones tú. Imagen: %s.", "decks_screen.png") + """}
  <p>DuckLarry reparte las palabras por temas él solo. La leche, el café y el agua acaban juntos en «Bebidas» aunque los añadas con un mes de diferencia, y puedes llevarte un tema a un sprint antes de un viaje o de una reunión.</p>
  {shot story/topics | Palabras por tema en DuckLarry: milk, wine, coffee y water en el grupo «Bebidas»}
</section>
<section>
  <h2>Elige Anki si</h2>
  <ul class="dots">
    <li>quieres decidir cómo es cada tarjeta y cada cuánto vuelve;</li>
    <li>quieres estudiar gratis y sin conexión en el ordenador o en Android;</li>
    <li>no quieres suscripciones: Anki es gratis y la app para iPhone se compra una vez.</li>
  </ul>
  <p>Rinde más cuando tienes tiempo para las tarjetas y los ajustes, o cuando encuentras un buen mazo ya hecho.</p>
</section>
<section>
  <h2>Elige Quizlet si</h2>
  <ul class="dots">
    <li>tu profe ya tiene un conjunto para el grupo;</li>
    <li>preparas un examen y alguien ya ha hecho el conjunto que necesitas;</li>
    <li>quieres juegos para toda la clase;</li>
    <li>quieres oír las palabras sin configurar nada.</li>
  </ul>
</section>
<section>
  <h2>Elige DuckLarry si</h2>
  <ul class="dots">
    <li>tus palabras nuevas salen de clases con un profe, de libros y de conversaciones;</li>
    <li>no quieres hacer tarjetas después de cada clase;</li>
    <li>quieres reconocer una palabra en cualquier forma: go, went, gone;</li>
    <li>te cuesta menos practicar cada día cuando te espera un pato.</li>
  </ul>
  {shot lesson-words/ask | Una pregunta de un sprint en DuckLarry: ¿qué palabra significa «olvidar»? Opciones: forget, bill y train}
</section>
<section>
  <h2>Lo que DuckLarry no sabe hacer</h2>
  <ul class="dots">
    <li>Solo funciona en un iPhone 11 o posterior con iOS 26 o posterior. Pronto llegará al Mac; no hay versión para Android ni para navegador. Anki y Quizlet funcionan en los dos.</li>
    <li>Por ahora solo enseña palabras en inglés y español. En Anki y Quizlet puedes estudiar de todo.</li>
    <li>No hay conjuntos ya hechos: el diccionario lo llenas tú.</li>
    <li>No lee las palabras en voz alta.</li>
    <li>Gratis puedes añadir hasta 10 palabras nuevas al día.</li>
  </ul>
</section>
<section>
  <h2>También se pueden usar juntos</h2>
  <p>El conjunto de tu profe puede seguir en Quizlet, tu gran mazo en Anki y las palabras de tus clases en DuckLarry. Da igual dónde estén las palabras mientras las recuerdes: <a href="{articles}lesson-words/{lang}">estos cinco pasos sirven en cualquier app</a>.</p>
  <p>Y si dudas entre un diccionario y un curso, aquí tienes <a href="{articles}duolingo-babbel/{lang}">la comparación con Duolingo y Babbel</a>.</p>
</section>
<section class="small">
  <h2>De dónde salen los datos</h2>
  <p>Del <a href=\"""" + ANKI + """\">manual de Anki</a>, del <a href=\"""" + QUIZLET + """\">centro de ayuda de Quizlet</a> y de sus páginas en el App Store. Las aplicaciones cambian, así que comprueba que todo siga igual antes de elegir. Anki y Quizlet son marcas de sus propietarios; DuckLarry no tiene relación con ellos.</p>
</section>
{end Pruébalo con una palabra}
""",
    },
}
