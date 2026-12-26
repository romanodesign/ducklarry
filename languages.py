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
    "Say a new word in Spanish or English, and DuckLarry adds its meaning, every form and its topic. Learn your own words in short sprints. Free to start, on iPhone.":
        ("Додаток для вивчення англійських та іспанських слів. Скажи слово, і DuckLarry додасть значення, усі форми й тему. Почати можна безкоштовно, на iPhone.",
         "App para guardar y aprender palabras en inglés: di la palabra y DuckLarry añade su significado, todas sus formas y su tema. Empieza gratis en tu iPhone."),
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
    "He lives on a farm in the app, and he needs you to practice.":
        ("Він живе на фермі в застосунку, і йому потрібні твої тренування.", "Vive en una granja dentro de la app y necesita que practiques."),
    "Short sprints": ("Короткі спринти", "Sprints cortos"),
    "5, 10 or 20 questions. Each word comes back just before you’d forget it.":
        ("5, 10 або 20 питань. Кожне слово повертається якраз перед тим, як забудеться.", "5, 10 o 20 preguntas. Cada palabra vuelve justo antes de que se te olvide."),
    "When you stay away": ("Коли тебе немає", "Cuando no estás"),
    "Practice every day and DuckLarry stays happy. Stay away for a few days and the fox comes for him.":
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
    "Practice three days in a row, learn your first 50 words, save DuckLarry at the last minute: each earns a medal. Fourteen to collect. Tap one to spin it, then share it.":
        ("Три дні тренувань поспіль, перші 50 слів, порятунок DuckLarry в останню мить: за все це є медалі. Їх чотирнадцять. Торкнись медалі, щоб вона закрутилася, і поділися нею.",
         "Practica tres días seguidos, aprende tus primeras 50 palabras, salva a DuckLarry en el último momento: todo tiene su medalla. Hay catorce. Toca una para que gire y compártela."),
    "DuckLarry, with his medals going around him":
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

    "Questions and answers.": ("Питання й відповіді.", "Preguntas y respuestas."),
    "How do I keep the new words from a lesson with a tutor?":
        ("Як зберегти нові слова з уроків із викладачем?", "¿Cómo guardo las palabras nuevas de una clase con mi profe?"),
    "Say each word or type it, during the lesson or right after, in whatever form you heard it. DuckLarry adds its meaning, every form and its topic, so there is nothing to write out. DuckLarry for Mac is coming soon: it will pick out the new words from an online lesson for you, without recording any audio.":
        ("Скажи слово вголос або введи його, на уроці чи одразу після, у будь-якій формі. DuckLarry додасть значення, усі форми й тему, тож виписувати нічого не треба. Скоро буде DuckLarry для Mac: він сам вибиратиме нові слова з онлайн-уроку, не записуючи звук.",
         "Di cada palabra o escríbela, durante la clase o justo después, en cualquiera de sus formas. DuckLarry añade su significado, todas sus formas y su tema, así que no tienes que copiar nada. Pronto llegará DuckLarry para Mac: elegirá por ti las palabras nuevas de una clase en línea, sin grabar el sonido."),
    "How is DuckLarry different from Anki or Quizlet?":
        ("Чим DuckLarry відрізняється від Anki та Quizlet?", "¿En qué se diferencia DuckLarry de Anki o Quizlet?"),
    "Anki and Quizlet start with cards: you make them yourself, take a ready-made set or, in Quizlet, let AI draft them from your notes. DuckLarry starts with a word you say: its meaning, every form and its topic are filled in for you. Then DuckLarry brings each word back just before you’d forget it.":
        ("В Anki та Quizlet усе починається з карток: їх робиш вручну, береш готовий набір або, у Quizlet, доручаєш ШІ скласти їх із нотаток. У DuckLarry досить сказати слово, а значення, усі форми й тема зʼявляться самі. Потім DuckLarry повертає кожне слово якраз перед тим, як воно забудеться.",
         "En Anki y Quizlet todo empieza con las tarjetas: las creas tú, usas un conjunto ya hecho o, en Quizlet, dejas que la IA las prepare a partir de tus apuntes. En DuckLarry basta con decir la palabra: el significado, todas las formas y el tema aparecen solos. Después, DuckLarry te trae de vuelta cada palabra justo antes de que se te olvide."),
    "Which languages can I learn?": ("Які мови можна вчити?", "¿Qué idiomas puedo aprender?"),
    "Spanish, with meanings in English or Ukrainian, and English, with meanings in Spanish or Ukrainian. German, French, Italian, Portuguese and Dutch are coming.":
        ("Зараз англійську та іспанську, зі значеннями українською. Далі будуть німецька, французька, італійська, португальська та нідерландська.",
         "Inglés, con los significados en español o en ucraniano, y español, con los significados en inglés o en ucraniano. Después llegarán el alemán, el francés, el italiano, el portugués y el neerlandés."),
    "How much does DuckLarry cost?": ("Скільки коштує DuckLarry?", "¿Cuánto cuesta DuckLarry?"),
    "It’s free to use, with up to 10 new words a day. DuckLarry Pro takes that limit away. In the US it costs $5.99 a month or $39.99 a year, and new subscribers get the first week of the yearly plan free. The App Store shows the price for your country.":
        ("Користуватися можна безкоштовно, до 10 нових слів на день. DuckLarry Pro знімає це обмеження. В Україні він коштує $3,99 на місяць або $29,99 на рік. Для нових підписників перший тиждень річної підписки безкоштовний. Ціну для своєї країни видно в App Store.",
         "Se puede usar gratis, con hasta 10 palabras nuevas al día. DuckLarry Pro quita ese límite. En España cuesta 5,99 € al mes o 39,99 € al año, y los nuevos suscriptores tienen gratis la primera semana del plan anual. El App Store muestra el precio de tu país."),
    "Where can I get DuckLarry?": ("Де можна завантажити DuckLarry?", "¿Dónde puedo descargar DuckLarry?"),
    "In the App Store in 34 countries: the EU, the UK, Norway, Switzerland, Ukraine, the US, Canada and Australia. You need an iPhone 11 or later with iOS 26 or later.":
        ("В App Store у 34 країнах: в Україні, країнах ЄС, Великій Британії, Норвегії, Швейцарії, США, Канаді та Австралії. Потрібен iPhone 11 або новіший з iOS 26 або новішою.",
         "En el App Store de 34 países: los de la Unión Europea, el Reino Unido, Noruega, Suiza, Ucrania, Estados Unidos, Canadá y Australia. Necesitas un iPhone 11 o posterior con iOS 26 o posterior."),
    "I’m a teacher. Can I give DuckLarry to my students?":
        ("Я викладаю. Чи можна подарувати DuckLarry учням?", "Doy clases. ¿Puedo regalar DuckLarry a mis alumnos?"),
    "Yes. Write to us for a code, and your students get their first month of DuckLarry Pro free. After that the subscription renews at the regular price. If they cancel it, they can keep using DuckLarry for free. If your students like it (and they will), the DuckLarry team may have more good offers for you. What matters most to us is that they can keep learning comfortably.":
        ("Так. Напишіть нам, і ми підготуємо код: перший місяць DuckLarry Pro для ваших учнів буде безкоштовним. Далі підписка продовжується за звичайним тарифом. Якщо її скасувати, DuckLarry й далі працюватиме безкоштовно. Якщо вашим учням сподобається (а їм точно сподобається), команда DuckLarry може запропонувати вам нові вигідні умови. Для нас насамперед важливо, щоб учні мали змогу й далі вчитися з комфортом.",
         "Sí. Escríbenos y te preparamos un código: tus alumnos tendrán gratis el primer mes de DuckLarry Pro. Después, la suscripción se renueva al precio habitual. Si la cancelan, pueden seguir usando DuckLarry gratis. Si a tus alumnos les gusta (y seguro que les gustará), el equipo de DuckLarry puede ofrecerte nuevas condiciones ventajosas. Para nosotros, lo más importante es que puedan seguir aprendiendo con comodidad."),
    "More for teachers and schools": ("Докладніше для викладачів і шкіл", "Más para profesores y escuelas"),

    "Start your": ("Почни свій", "Empieza hoy"),
    "dictionary today.": ("словник сьогодні.", "tu diccionario."),
    "Free to start. DuckLarry Pro takes the limits away and gives you more ways to learn.":
        ("Почати можна безкоштовно. DuckLarry Pro знімає обмеження й дає більше способів вчитися.", "Empieza gratis. DuckLarry Pro quita los límites y te da más formas de aprender."),
    "Get DuckLarry": ("Завантажити DuckLarry", "Descargar DuckLarry"),
    "Today you can learn Spanish and English, and more languages are coming.":
        ("Зараз можна вчити англійську та іспанську, скоро буде більше мов.", "Ya puedes aprender inglés y español, y pronto habrá más idiomas."),
}

MAC = {
    "DuckLarry for Mac: the words from your language lessons":
        ("DuckLarry для Mac: слова з уроків із викладачем", "DuckLarry para Mac: las palabras de tus clases de idiomas"),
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
    text = re.sub(r"<!-- (look|header|film|name|language|facts|counter) -->.*?<!-- /\1 -->", r"<!-- \1 --><!-- /\1 -->", text, flags=re.S)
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
