"""Which verb forms come up most, a page for each language learned: articles/spanish-verb-forms/, articles/english-irregular-verbs/
and articles/german-verb-forms/. A page is written in the languages its readers speak, so the Spanish one has no Spanish version.
A new language to learn is one more table of verbs, one more *_WORDS below and a line in ARTICLES (articles.py).

The numbers: the 50,000 commonest words of film and TV subtitles (FrequencyWords, OpenSubtitles 2018) matched with
DuckLarry's dictionary, whose forms come from Wiktionary; counted on 26 and 27 December 2026. Both sources are named on the page.
"""
FREQ = "https://github.com/hermitdave/FrequencyWords"
WIKT = "https://en.wiktionary.org/"
CC = "https://creativecommons.org/licenses/by-sa/4.0/"
TOP = "es, está, estoy, ha, vamos, hay, tengo, estás, sé, he, ser, tiene, puedo, quiero, hacer, fue, era, soy, son, tienes, creo, voy, sabes, estaba, puede, eres, va, quieres, siento, hace"
# A verb, its three commonest forms, what it means in Ukrainian and in English.
SPANISH = (("ser", "es, ser, era", "бути", "to be"), ("estar", "está, estoy, estás", "бути, перебувати", "to be (state, place)"),
           ("haber", "ha, hay, he", "мати (допоміжне); hay — є", "to have (helper verb); hay: there is"), ("tener", "tengo, tiene, tienes", "мати", "to have"),
           ("ir", "vamos, voy, va", "йти, їхати", "to go"), ("hacer", "hacer, hace, haciendo", "робити", "to do, to make"),
           ("poder", "puedo, puede, puedes", "могти", "can, to be able to"), ("decir", "decir, dijo, dice", "казати", "to say, to tell"),
           ("saber", "sé, sabes, sabe", "знати, вміти", "to know"), ("querer", "quiero, quieres, quiere", "хотіти, любити", "to want, to love"),
           ("ver", "ver, visto, veo", "бачити", "to see"), ("creer", "creo, crees, cree", "вважати, вірити", "to think, to believe"),
           ("deber", "debe, debería, debo", "мусити", "must, should"), ("dar", "da, dar, dame", "давати", "to give"),
           ("dejar", "dejar, deja, déjame", "залишати, дозволяти", "to leave, to let"), ("pasar", "pasa, pasó, pasar", "минати, траплятися", "to pass, to happen"),
           ("sentir", "siento, siente, sientes", "відчувати", "to feel"), ("gustar", "gusta, gustaría, gustan", "подобатися", "to like"),
           ("necesitar", "necesito, necesita, necesitamos", "потребувати", "to need"), ("hablar", "hablar, hablando, habla", "говорити", "to speak"))
# The 25 commonest irregular verbs, in order: the past, the participle, what it means in Spanish and in Ukrainian.
ENGLISH = (("be", "was, were", "been", "ser, estar", "бути"), ("do", "did", "done", "hacer", "робити"), ("get", "got", "gotten, got", "conseguir", "отримувати"),
           ("have", "had", "had", "tener, haber", "мати"), ("say", "said", "said", "decir", "казати"), ("see", "saw", "seen", "ver", "бачити"),
           ("go", "went", "gone", "ir", "йти, їхати"), ("think", "thought", "thought", "pensar", "думати"), ("tell", "told", "told", "decir, contar", "розповідати"),
           ("make", "made", "made", "hacer", "робити"), ("leave", "left", "left", "irse, dejar", "залишати"), ("come", "came", "come", "venir", "приходити"),
           ("take", "took", "taken", "tomar, llevar", "брати"), ("know", "knew", "known", "saber, conocer", "знати"), ("find", "found", "found", "encontrar", "знаходити"),
           ("give", "gave", "given", "dar", "давати"), ("hear", "heard", "heard", "oír", "чути"), ("lose", "lost", "lost", "perder", "губити"),
           ("shoot", "shot", "shot", "disparar", "стріляти"), ("meet", "met", "met", "conocer, quedar", "зустрічати"), ("bring", "brought", "brought", "traer", "приносити"),
           ("break", "broke", "broken", "romper", "ламати"), ("send", "sent", "sent", "enviar", "надсилати"), ("forget", "forgot", "forgotten", "olvidar", "забувати"),
           ("feel", "felt", "felt", "sentir", "відчувати"))

# German: the 30 commonest forms, then the 20 commonest verbs with the forms heard most.
TOP_DE = "ist, hat, haben, sind, war, habe, bin, hast, kann, wird, bist, weiß, muss, werden, will, geht, hab, können, sagen, machen, tun, gehen, sehen, komm, gibt, wissen, müssen, soll, werde, würde"
GERMAN = (("sein", "ist, sind, war", "бути", "to be", "ser, estar"), ("haben", "hat, haben, habe", "мати", "to have", "tener, haber"),
          ("werden", "wird, werden, werde", "ставати; допоміжне для майбутнього й пасиву", "to become; helper for the future and the passive", "llegar a ser; auxiliar del futuro y la pasiva"),
          ("können", "kann, können, kannst", "могти, вміти", "can, to be able to", "poder, saber"), ("wollen", "will, willst, wollen", "хотіти", "to want", "querer"),
          ("wissen", "weiß, wissen, weißt", "знати", "to know", "saber"), ("sagen", "sagen, gesagt, sagte", "казати", "to say", "decir"),
          ("gehen", "geht, gehen, geh", "йти", "to go", "ir"), ("kommen", "komm, kommen, kommt", "приходити", "to come", "venir"),
          ("machen", "machen, macht, gemacht", "робити", "to do, to make", "hacer"), ("müssen", "muss, müssen, musst", "мусити", "must, to have to", "tener que"),
          ("sehen", "sehen, gesehen, sieht", "бачити", "to see", "ver"), ("tun", "tun, tut, getan", "робити", "to do", "hacer"),
          ("sollen", "soll, sollte, sollten", "мати (щось зробити)", "to be supposed to, should", "deber"), ("geben", "gibt, geben, gib", "давати; es gibt — є", "to give; es gibt: there is", "dar; es gibt: hay"),
          ("lassen", "lassen, lass, lässt", "лишати, дозволяти", "to let, to leave", "dejar"), ("hören", "hör, hören, hört", "чути, слухати", "to hear, to listen", "oír, escuchar"),
          ("denken", "dachte, denke, denken", "думати", "to think", "pensar"), ("glauben", "glaube, glauben, glaubst", "вважати, вірити", "to believe, to think", "creer"),
          ("finden", "finden, gefunden, finde", "знаходити", "to find", "encontrar"))
# "To be" in the languages DuckLarry has and is getting: the verb, I, he or she.
BE = (("be", "am", "is"), ("ser", "soy", "es"), ("sein", "bin", "ist"), ("être", "suis", "est"), ("essere", "sono", "è"), ("ser", "sou", "é"), ("zijn", "ben", "is"))


def table(name, heads, rows):
    """A plain table; the first cell of a row names it."""
    return '<table class="list" aria-label="%s">\n    <thead><tr>%s</tr></thead>\n    <tbody>\n%s\n    </tbody>\n  </table>' % (
        name, "".join('<th scope="col">%s</th>' % h for h in heads),
        "\n".join('      <tr><th scope="row">%s</th>%s</tr>' % (r[0], "".join("<td>%s</td>" % c for c in r[1:])) for r in rows))


def forms(words):
    return '<ol class="forms">%s</ol>' % "".join('<li>%s</li>' % w for w in words.split(", "))


def everywhere(caption, heads, names):
    """The same verb in seven languages, one row each."""
    return table(caption, heads, [(n,) + b for n, b in zip(names, BE)])


BE_UK = everywhere("Дієслово «бути» сімома мовами", ("Мова", "«Бути»", "Я", "Він, вона"), ("Англійська", "Іспанська", "Німецька", "Французька", "Італійська", "Португальська", "Нідерландська"))
BE_EN = everywhere("The verb “to be” in seven languages", ("Language", "“To be”", "I", "He, she"), ("English", "Spanish", "German", "French", "Italian", "Portuguese", "Dutch"))
BE_ES = everywhere("El verbo «ser» en siete idiomas", ("Idioma", "«Ser»", "Yo", "Él, ella"), ("Inglés", "Español", "Alemán", "Francés", "Italiano", "Portugués", "Neerlandés"))


SPANISH_WORDS = {
    "uk": {
        "title": "Найчастіші форми іспанських дієслів: з яких почати",
        "about": "Які форми іспанських дієслів учити першими: 30 найчастіших форм, головні часи та 20 дієслів у тих формах, які справді чути. Пораховано за субтитрами до фільмів.",
        "foot": "Найчастіші форми іспанських дієслів",
        "h1": "Найчастіші форми іспанських дієслів",
        "short": "Коротко: в іспанських субтитрах до фільмів приблизно половина форм дієслів стоїть у теперішньому часі, а сто найчастіших форм становлять близько половини всіх почутих дієслів. З них і варто починати, а не з усієї таблиці.",
        "body": """
<section>
  <h2>Навіщо рахувати форми</h2>
  <p>Слово часто звучить не так, як стоїть у словнику. Французьке être у розмові стає suis, італійське andare — vado, німецьке gehen — ging. Іспанська тут одна з найщедріших: у словнику DuckLarry querer має 159 форм, якщо рахувати й форми із займенниками.</p>
  <p>Вивчити їх усі поспіль мало кому вдається, та й потреби немає. Одні форми чути в кожній розмові, інші трапляються раз на цілий роман. Щоб відрізнити перші від других, ми взяли 50 000 найчастіших слів із субтитрів до фільмів і серіалів та зіставили їх зі словником DuckLarry.</p>
</section>
<section>
  <h2><span class="n">01</span> Половина — це теперішній час</h2>
  <p>Так розподілилися форми дієслів у субтитрах. Приклад усюди один, hablar:</p>
  <dl class="bars">
    {bar Теперішній час, hablo | близько 50% | 50}
    {bar Інфінітив, hablar | 14% | 14}
    {bar Pretérito, hablé | 9% | 9}
    {bar Subjuntivo, hable | 6% | 6}
    {bar Із займенником, háblame | 5% | 5}
    {bar Imperfecto, hablaba | 5% | 5}
    {bar Майбутній час, hablaré | 4% | 4}
    {bar Gerundio, hablando | 3% | 3}
    {bar Condicional, hablaría | 2% | 2}
  </dl>
  <p>Теперішній час та інфінітив разом дають майже дві третини. Для початку цього цілком досить.</p>
</section>
<section>
  <h2><span class="n">02</span> 30 форм, які чути найчастіше</h2>
  <p>Від найчастішої:</p>
  """ + forms(TOP) + """
  <p>Ці 30 форм — приблизно третина всіх дієслів, які чути в субтитрах. Сто форм дають близько половини, двісті — близько 60%, а щоб дійти до 80%, треба вже близько тисячі.</p>
</section>
<section>
  <h2><span class="n">03</span> Найчастіша форма — часто не інфінітив</h2>
  <p>У словнику стоїть sentir, а в субтитрах siento чути приблизно в 11 разів частіше. Creo трапляється майже у 8 разів частіше, ніж creer. Тож дієслово краще вчити одразу з тими формами, які справді звучать:</p>
  """ + table("Іспанські дієслова та їхні найчастіші форми", ("Дієслово", "Найчастіші форми", "Значення"), [(v, f, uk) for v, f, uk, en in SPANISH]) + """
</section>
<section>
  <h2><span class="n">04</span> Quiero чи quisiera?</h2>
  <p>Quiero в субтитрах трапляється приблизно в 19 разів частіше, ніж quisiera. Але рідкісне не означає зайве: quisiera звучить мʼякше, і коли щось просиш, воно дуже доречне. Такі форми не треба вчити наперед. Досить упізнати дієслово, коли форма трапиться.</p>
  {shot heard | DuckLarry почув «quisiera cocinar» і знайшов дієслова querer і cocinar}
  <p>Тут і допомагає словник, який знає всі форми: кажеш те, що прозвучало, і бачиш, від якого дієслова ця форма.</p>
  {shot forms | Форми querer у DuckLarry: quiero, quieres, quiere, queremos, queréis, quieren}
</section>
<section>
  <h2><span class="n">05</span> В інших мовах так само</h2>
  <p>Ми окремо порахували іспанські й німецькі дієслова і здивувалися: в обох десять найчастіших дієслів дають половину всіх дієслівних форм. А перше місце в них і в англійській посідає «бути», дієслово, яке в розмові здебільшого не схоже на себе зі словника:</p>
  """ + BE_UK + """
  <p>Тож хоч би яка мова була наступною, почати можна однаково: кілька дієслів, теперішній час, а решта форм — коли трапляться. Для <a href="{articles}german-verb-forms/{lang}">німецьких дієслів</a> і <a href="{articles}english-irregular-verbs/{lang}">неправильних дієслів англійської</a> є окремі підрахунки.</p>
</section>
<section>
  <h2>Як учити ці форми</h2>
  <ol class="steps">
    <li>Почни з теперішнього часу та інфінітива.</li>
    <li>Вчи дієслово з тією формою, яка звучить найчастіше, і разом із фразою.</li>
    <li>Рідкісні форми додавай, коли вони трапляться: на уроці, у фільмі, у книжці.</li>
  </ol>
</section>
<section class="app">
  <div>
    <h2>Як це робить DuckLarry</h2>
    <p>DuckLarry — особистий словник із твоїх власних слів.</p>
    <ul>
      <li>Скажи слово в будь-якій формі: DuckLarry знайде дієслово, від якого вона утворена.</li>
      <li>Поруч зі значенням будуть усі форми й приклади з ними.</li>
      <li>Короткі спринти повертатимуть слово якраз перед тим, як воно забудеться.</li>
    </ul>
  </div>
  {phone lesson-words/word | Слово в DuckLarry: forget, забувати, з реченнями-прикладами, де виділено форми forgot, forgotten, forget}
</section>
<section class="small">
  <h2>Як ми рахували</h2>
  <p>Частота слів узята зі списків <a href=\"""" + FREQ + """\">FrequencyWords</a>, складених за субтитрами OpenSubtitles; чимало з них — переклади. Форми — зі словника DuckLarry, в основі якого англомовний <a href=\"""" + WIKT + """\">Вікісловник</a>. Обидва джерела доступні за ліцензією <a href=\"""" + CC + """\">CC BY-SA 4.0</a>.</p>
  <p>Числа приблизні. Іспанські слова, які пишуться так само, як інше слово (como, casa, para, hecho), ми здебільшого не рахували, тож дієприкметників насправді трохи більше. Ha, he та інші форми haber у складі минулого часу враховано як теперішній, так само й mira та oye, хоча вони бувають і наказовими.</p>
</section>
{end Почни зі слова, яке прозвучало сьогодні}
""",
    },
    "en": {
        "title": "The most common Spanish verb forms: 30 to learn first",
        "about": "Which Spanish verb forms to learn first: the 30 you’ll hear most, the tenses that matter, and the top forms of 20 common verbs. Counted from movie and TV subtitles.",
        "foot": "The most common Spanish verb forms",
        "h1": "The most common Spanish verb forms",
        "short": "In short: in Spanish subtitles for movies and TV, about half of the verb forms are in the present tense, and the 100 most common forms make up about half of all the verbs you’ll hear. Start there, not with the whole table.",
        "body": """
<section>
  <h2>Why count forms</h2>
  <p>Words often don’t show up in their dictionary form. In conversation, French être turns into suis, Italian andare into vado, German gehen into ging. Spanish is one of the most generous: in DuckLarry’s dictionary, querer has 159 forms, counting the ones with pronouns.</p>
  <p>Hardly anyone manages to learn them all in a row, and you don’t need to. Some forms turn up in every conversation, others once in a whole novel. To find out which is which, we took the 50,000 most common words from movie and TV subtitles and matched them with DuckLarry’s dictionary.</p>
</section>
<section>
  <h2><span class="n">01</span> Half of it is the present tense</h2>
  <p>Here’s how the verb forms in the subtitles break down. The example is always hablar:</p>
  <dl class="bars">
    {bar Present, hablo | about 50% | 50}
    {bar Infinitive, hablar | 14% | 14}
    {bar Preterite, hablé | 9% | 9}
    {bar Subjunctive, hable | 6% | 6}
    {bar With a pronoun, háblame | 5% | 5}
    {bar Imperfect, hablaba | 5% | 5}
    {bar Future, hablaré | 4% | 4}
    {bar Gerund, hablando | 3% | 3}
    {bar Conditional, hablaría | 2% | 2}
  </dl>
  <p>The present and the infinitive together make up almost two-thirds. That’s where to start.</p>
</section>
<section>
  <h2><span class="n">02</span> The 30 forms you’ll hear most</h2>
  <p>The most common one comes first:</p>
  """ + forms(TOP) + """
  <p>These 30 forms make up about a third of all the verbs you’ll hear in the subtitles. A hundred forms get you to about half, two hundred to about 60%. To reach 80%, you need around a thousand.</p>
</section>
<section>
  <h2><span class="n">03</span> The form you hear is often not the one in the dictionary</h2>
  <p>The dictionary says sentir, but in the subtitles siento comes up about 11 times as often. Creo is almost 8 times as common as creer. So learn a verb together with the forms people really say:</p>
  """ + table("Spanish verbs and their most common forms", ("Verb", "Most common forms", "Meaning"), [(v, f, en) for v, f, uk, en in SPANISH]) + """
</section>
<section>
  <h2><span class="n">04</span> Quiero or quisiera?</h2>
  <p>In the subtitles, quiero comes up about 19 times as often as quisiera. But rare doesn’t mean useless: quisiera is softer, and it’s just right when you’re asking for something. You don’t have to learn forms like this in advance. It’s enough to recognize the verb when one turns up.</p>
  {shot heard | DuckLarry heard “quisiera cocinar” and found the verbs querer and cocinar}
  <p>That’s where a dictionary that knows every form helps: say what you heard, and you’ll see which verb it comes from.</p>
  {shot forms | The forms of querer in DuckLarry: quiero, quieres, quiere, queremos, queréis, quieren}
</section>
<section>
  <h2><span class="n">05</span> Other languages work the same way</h2>
  <p>We counted Spanish and German separately, and they came out surprisingly alike: in both, the ten most common verbs make up half of all the verb forms you’ll hear. And in both, as in English, first place goes to “to be,” a verb you usually won’t hear in its dictionary form:</p>
  """ + BE_EN + """
  <p>So whichever language comes next for you, you can start the same way: a few verbs and the present tense first, and the other forms when they turn up. We’ve also counted <a href="{articles}german-verb-forms/{lang}">German verb forms</a>.</p>
</section>
<section>
  <h2>How to use this</h2>
  <ol class="steps">
    <li>Start with the present tense and the infinitive.</li>
    <li>Learn a verb in the form you’ll hear most, as part of a phrase.</li>
    <li>Add the rare forms when they turn up: in a lesson, in a movie, in a book.</li>
  </ol>
</section>
<section class="app">
  <div>
    <h2>How DuckLarry does it</h2>
    <p>DuckLarry is your own dictionary, made of your own words.</p>
    <ul>
      <li>Say a word in any form, and DuckLarry finds the verb it comes from.</li>
      <li>Next to the meaning you’ll see every form, and examples that use them.</li>
      <li>Short sprints bring the word back just before you’d forget it.</li>
    </ul>
  </div>
  {phone lesson-words/word | A word in DuckLarry: olvidar, to forget, with example sentences where olvido, olvides and olvidó stand out}
</section>
<section class="small">
  <h2>How we counted</h2>
  <p>Word frequencies come from the <a href=\"""" + FREQ + """\">FrequencyWords</a> lists, made from OpenSubtitles; many of those subtitles are translations. The forms come from DuckLarry’s dictionary, which is based on the English <a href=\"""" + WIKT + """\">Wiktionary</a>. Both sources are available under <a href=\"""" + CC + """\">CC BY-SA 4.0</a>.</p>
  <p>The numbers are approximate. We mostly left out verb forms spelled like another word, such as como, casa, para and hecho, so participles are slightly undercounted. Forms of haber inside a past tense (he, ha) are counted as present, and so are mira and oye, which can also be commands.</p>
</section>
{end Start with a word you heard today}
""",
    },
}

ENGLISH_WORDS = {
    "uk": {
        "title": "Неправильні дієслова англійської: 25 найчастіших",
        "about": "25 найчастіших неправильних дієслів англійської: минулий час, третя форма й значення. Пораховано за субтитрами: десять із них дають майже три чверті неправильних форм.",
        "foot": "Найчастіші неправильні дієслова англійської",
        "h1": "Найчастіші неправильні дієслова англійської",
        "short": "Коротко: неправильних дієслів в англійській понад сто, але десять із них дають майже три чверті всіх неправильних форм, які чути, а двадцять пʼять — близько 90%. Із них і варто починати.",
        "body": """
<section>
  <h2>Навіщо рахувати дієслова</h2>
  <p>Слово часто звучить не так, як стоїть у словнику. Французьке être у розмові стає suis, німецьке gehen — ging, а в іспанського querer у словнику DuckLarry аж 159 форм. Англійська поруч із ними здається легкою, бо її дієслова майже не змінюються. Зате минулий час неправильних дієслів доводиться памʼятати.</p>
  <p>Списки зазвичай складені за абеткою, тож arise, якого майже не почуєш, стоїть там раніше за go. Щоб зʼясувати, з чого справді починати, ми взяли 50 000 найчастіших слів із субтитрів до фільмів і серіалів та зіставили їх зі словником DuckLarry. Знайшлося близько 140 неправильних дієслів, і одні чути незрівнянно частіше за інші.</p>
</section>
<section>
  <h2><span class="n">01</span> Десять дієслів дають майже три чверті</h2>
  <p>Ось яка частина неправильних форм на них припадає:</p>
  <dl class="bars">
    {bar Саме лише be: was, were, been | 33% | 33}
    {bar Перші 10 дієслів | 74% | 74}
    {bar Перші 25 дієслів | 90% | 90}
  </dl>
  <p>Навіть якщо відкласти be, do й have, які ще й допомагають утворювати часи, питання та заперечення, список лишається коротким: десять дієслів дають 60% решти, а двадцять — близько 80%.</p>
</section>
<section>
  <h2><span class="n">02</span> 25 найчастіших</h2>
  <p>Від найчастішого:</p>
  """ + table("25 найчастіших неправильних дієслів англійської", ("Дієслово", "Минулий час, третя форма", "Значення"), [(v, p if pp == p else p + "; " + pp, uk) for v, p, pp, es, uk in ENGLISH]) + """
</section>
<section>
  <h2><span class="n">03</span> У 14 із 25 друга й третя форми однакові</h2>
  <p>Had, said, thought, told, made, left, found, heard, lost, shot, met, brought, sent і felt працюють в обох випадках. Тобто більш ніж у половини списку досить запамʼятати одну форму замість двох.</p>
  <p>Найбільше уваги потребують ті, що змінюються двічі: was і been, did і done, saw і seen, went і gone, took і taken, knew і known, gave і given, broke і broken, forgot і forgotten.</p>
</section>
<section>
  <h2><span class="n">04</span> А форми, яких немає у списку?</h2>
  <p>Учити їх наперед не обовʼязково. Досить упізнати дієслово, коли форма прозвучить. Bought, наприклад, до цих 25 не потрапило, але варто заговорити про покупки, і без нього не обійтися.</p>
  {shot lesson-words/heard | DuckLarry почув «I forgot my keys» і знайшов у фразі два слова: forget і key}
  <p>Тут і допомагає словник, який знає всі форми: кажеш те, що прозвучало, і бачиш, від якого дієслова ця форма.</p>
  {shot lesson-words/forms | Форми forget у DuckLarry: forgets, forgot, forgotten, forgetting}
</section>
<section>
  <h2><span class="n">05</span> В інших мовах так само</h2>
  <p>Ми окремо порахували іспанські й німецькі дієслова і здивувалися: в обох десять найчастіших дієслів дають половину всіх дієслівних форм. А перше місце в них і в англійській посідає «бути», дієслово, яке в розмові здебільшого не схоже на себе зі словника:</p>
  """ + BE_UK + """
  <p>Тож хоч би яка мова була наступною, почати можна однаково: кілька дієслів, теперішній час, а решта форм — коли трапляться. Для <a href="{articles}spanish-verb-forms/{lang}">іспанських</a> і <a href="{articles}german-verb-forms/{lang}">німецьких дієслів</a> є окремі підрахунки.</p>
</section>
<section>
  <h2>Як учити ці дієслова</h2>
  <ol class="steps">
    <li>Почни з перших десяти й рухайся списком згори донизу.</li>
    <li>Учи дієслово у фразі: «I went home» запамʼятовується краще, ніж go, went, gone.</li>
    <li>Решту додавай, коли трапиться: на уроці, у фільмі, у книжці.</li>
  </ol>
</section>
<section class="app">
  <div>
    <h2>Як це робить DuckLarry</h2>
    <p>DuckLarry — особистий словник із твоїх власних слів.</p>
    <ul>
      <li>Скажи слово в будь-якій формі: DuckLarry знайде дієслово, від якого вона утворена.</li>
      <li>Поруч зі значенням будуть усі форми й приклади з ними.</li>
      <li>Короткі спринти повертатимуть слово якраз перед тим, як воно забудеться.</li>
    </ul>
  </div>
  {phone lesson-words/word | Слово в DuckLarry: forget, забувати, з реченнями-прикладами, де виділено форми forgot, forgotten, forget}
</section>
<section class="small">
  <h2>Як ми рахували</h2>
  <p>Частота слів узята зі списків <a href=\"""" + FREQ + """\">FrequencyWords</a>, складених за субтитрами OpenSubtitles. Форми — зі словника DuckLarry, в основі якого англомовний <a href=\"""" + WIKT + """\">Вікісловник</a>. Обидва джерела доступні за ліцензією <a href=\"""" + CC + """\">CC BY-SA 4.0</a>.</p>
  <p>Числа приблизні. Put, cut і read на письмі не відрізнити від теперішнього часу, а won у списках злилося з won’t, тому їх тут немає. Got, left, found, shot і thought мають ще й інші значення.</p>
</section>
{end Почни зі слова, яке прозвучало сьогодні}
""",
    },
    "es": {
        "title": "Verbos irregulares en inglés: los 25 más usados",
        "about": "Los 25 verbos irregulares más usados en inglés, con pasado, participio y significado. Contados en subtítulos: diez suman casi tres cuartas partes de las formas irregulares.",
        "foot": "Los verbos irregulares más usados en inglés",
        "h1": "Los verbos irregulares más usados en inglés",
        "short": "En resumen: hay más de cien verbos irregulares en inglés, pero diez de ellos suponen casi tres cuartas partes de las formas irregulares que oirás, y 25, el 90 %. Empieza por esos.",
        "body": """
<section>
  <h2>Por qué contar los verbos</h2>
  <p>Muchas veces las palabras no se oyen en la forma que trae el diccionario. En una conversación, el francés être se convierte en suis, el alemán gehen en ging, y el español querer tiene 159 formas en el diccionario de DuckLarry. El inglés parece más fácil, porque sus verbos cambian poco, pero el pasado de los irregulares hay que aprendérselo.</p>
  <p>Las listas suelen ir por orden alfabético, así que arise, que casi nunca oirás, aparece antes que go. Para saber por dónde empezar de verdad, tomamos las 50 000 palabras más frecuentes de los subtítulos de películas y series y las comparamos con el diccionario de DuckLarry. Salieron unos 140 verbos irregulares, repartidos de forma muy desigual.</p>
</section>
<section>
  <h2><span class="n">01</span> Diez verbos suman casi tres cuartas partes</h2>
  <p>Esta es la parte de las formas irregulares que cubren:</p>
  <dl class="bars">
    {bar Solo be: was, were, been | 33 % | 33}
    {bar Los 10 primeros verbos | 74 % | 74}
    {bar Los 25 primeros verbos | 90 % | 90}
  </dl>
  <p>Si quitas be, do y have, que además ayudan a formar tiempos, preguntas y negaciones, la lista sigue siendo corta: diez verbos suponen el 60 % del resto, y veinte, cerca del 80 %.</p>
</section>
<section>
  <h2><span class="n">02</span> Los 25 más usados</h2>
  <p>Del más frecuente al menos frecuente:</p>
  """ + table("Los 25 verbos irregulares más usados en inglés", ("Verbo", "Pasado", "Participio", "Significado"), [(v, p, pp, es) for v, p, pp, es, uk in ENGLISH]) + """
</section>
<section>
  <h2><span class="n">03</span> En 14 de los 25, pasado y participio son iguales</h2>
  <p>Had, said, thought, told, made, left, found, heard, lost, shot, met, brought, sent y felt sirven para las dos cosas. Es decir, en más de la mitad de la lista basta con aprender una forma, no dos.</p>
  <p>Los verbos que piden más atención son los que cambian dos veces, como was y been, did y done, saw y seen, went y gone, took y taken, knew y known, gave y given, broke y broken, forgot y forgotten.</p>
</section>
<section>
  <h2><span class="n">04</span> ¿Y las formas que no están en la lista?</h2>
  <p>No hace falta aprenderlas por adelantado. Basta con reconocer el verbo cuando aparezca una. Bought, por ejemplo, no entra en los 25, pero lo oirás en cuanto hables de compras.</p>
  {shot heard | DuckLarry oyó «I bought tickets» y encontró dos palabras: buy y ticket}
  <p>Ahí viene bien un diccionario que conozca todas las formas: dices lo que has oído y ves de qué verbo viene.</p>
  {shot forms | Las formas de buy en DuckLarry: buys, bought y buying}
</section>
<section>
  <h2><span class="n">05</span> En otros idiomas pasa lo mismo</h2>
  <p>Contamos el español y el alemán por separado y nos sorprendió la coincidencia: en los dos, los diez verbos más usados suman la mitad de todas las formas verbales que se oyen. Y en los dos, igual que en inglés, el primer puesto es para «ser», un verbo que la mayoría de las veces no se oye en la forma del diccionario:</p>
  """ + BE_ES + """
  <p>Así que, sea cual sea tu próximo idioma, puedes empezar igual: primero unos pocos verbos en presente y, después, las demás formas según aparezcan. También hemos contado <a href="{articles}german-verb-forms/{lang}">las formas verbales del alemán</a>.</p>
</section>
<section>
  <h2>Cómo aprovecharlo</h2>
  <ol class="steps">
    <li>Empieza por los diez primeros verbos y sigue la lista en orden.</li>
    <li>Aprende cada verbo dentro de una frase: «I went home» se te queda mejor que go, went, gone.</li>
    <li>Añade los demás cuando aparezcan: en una clase, en una película, en un libro.</li>
  </ol>
</section>
<section class="app">
  <div>
    <h2>Cómo lo hace DuckLarry</h2>
    <p>DuckLarry es tu propio diccionario, hecho con tus palabras.</p>
    <ul>
      <li>Di una palabra en cualquier forma y DuckLarry encontrará el verbo del que viene.</li>
      <li>Junto al significado verás todas las formas y frases de ejemplo con ellas.</li>
      <li>Los sprints cortos te traen la palabra justo antes de que se te olvide.</li>
    </ul>
  </div>
  {phone lesson-words/word | Una palabra en DuckLarry: forget, olvidar, con frases de ejemplo donde destacan forgot, forgotten y forget}
</section>
<section class="small">
  <h2>Cómo lo contamos</h2>
  <p>La frecuencia de las palabras viene de las listas <a href=\"""" + FREQ + """\">FrequencyWords</a>, hechas con los subtítulos de OpenSubtitles. Las formas son las del diccionario de DuckLarry, basado en el <a href=\"""" + WIKT + """\">Wiktionary</a> en inglés. Las dos fuentes están disponibles con licencia <a href=\"""" + CC + """\">CC BY-SA 4.0</a>.</p>
  <p>Los números son aproximados. Put, cut o read se escriben igual en pasado que en presente y no se pueden distinguir, y won se confunde en las listas con won’t, así que no están. Got, left, found, shot y thought también tienen otros significados.</p>
</section>
{end Empieza con una palabra que hayas oído hoy}
""",
    },
}

GERMAN_WORDS = {
    "uk": {
        "title": "Найчастіші форми німецьких дієслів: з яких почати",
        "about": "Які форми німецьких дієслів учити першими: девʼять дієслів, що дають 44% усіх дієслівних форм, 30 найчастіших форм, минулий час і würde. Пораховано за субтитрами до фільмів.",
        "foot": "Найчастіші форми німецьких дієслів",
        "h1": "Найчастіші форми німецьких дієслів",
        "short": "Коротко: у німецьких субтитрах до фільмів девʼять дієслів (sein, haben, werden і шість модальних) дають 44% усіх дієслівних форм. Із них і варто починати, а велика таблиця форм почекає.",
        "body": """
<section>
  <h2>Навіщо рахувати форми</h2>
  <p>Слово часто звучить не так, як стоїть у словнику. Французьке être у розмові стає suis, іспанське querer — quisiera. Німецька має власні фокуси: міняє голосну всередині (sehen, sieht, sah), додає ge- (gesehen) або розриває дієслово навпіл, і з anrufen виходить ich rufe an.</p>
  <p>У граматичній таблиці всі ці форми надруковано однаковим шрифтом, ніби вони однаково важливі. Щоб побачити, які з них справді чути, ми взяли 50 000 найчастіших слів із субтитрів до фільмів і серіалів та зіставили їх із німецьким словником, який готуємо для DuckLarry.</p>
</section>
<section>
  <h2><span class="n">01</span> Девʼять дієслів — майже половина дієслівних форм</h2>
  <p>Sein, haben, werden і шість модальних (können, müssen, wollen, sollen, dürfen, mögen) потрібні мало не в кожному реченні: на них тримаються минулий і майбутній час, прохання й бажання. Ось яку частину всіх дієслівних форм вони дають:</p>
  <dl class="bars">
    {bar Саме лише sein | 18% | 18}
    {bar Разом із haben і werden | 34% | 34}
    {bar І ще шість модальних | 44% | 44}
    {bar 50 найчастіших дієслів | 75% | 75}
  </dl>
  <p>А половину дають десять найчастіших дієслів: sein, haben, werden, können, wollen, wissen, sagen, gehen, kommen і machen.</p>
</section>
<section>
  <h2><span class="n">02</span> Теперішній час і форма на -en</h2>
  <p>Так розподілилися форми дієслів у субтитрах. Приклад майже всюди один, machen:</p>
  <dl class="bars">
    {bar Теперішній час, ich mache | близько 48% | 48}
    {bar Форма на -en, machen | 25% | 25}
    {bar Präteritum, machte | 9% | 9}
    {bar Partizip II, gemacht | 9% | 9}
    {bar Наказова форма, mach | 4% | 4}
    {bar Konjunktiv II, würde | 4% | 4}
  </dl>
  <p>Форма на -en стоїть окремо, бо за написанням не видно, інфінітив це, «ми», «вони» чи ввічливе «Ви». Для тих, хто вчить мову, це подарунок: одна форма machen працює відразу за чотирьох.</p>
</section>
<section>
  <h2><span class="n">03</span> 30 форм, які чути найчастіше</h2>
  <p>Від найчастішої:</p>
  """ + forms(TOP_DE) + """
  <p>Ці 30 форм — приблизно 40% усіх дієслів, які чути в субтитрах. Пʼятдесят форм дають половину, двісті — близько 70%, а пʼятсот — понад 80%.</p>
</section>
<section>
  <h2><span class="n">04</span> Про минуле: war, але gesagt</h2>
  <p>Про минуле німецькою можна сказати двома способами: ich machte та ich habe gemacht. У підручнику вони зазвичай стоять поруч як рівні, а в субтитрах поділили між собою роботу. Понад половину форм Präteritum дають ті самі девʼять дієслів, а кожна четверта така форма — це слово war.</p>
  <p>Решту дієслів удвічі частіше чути як Partizip II, тож їх варто вчити саме так: gesagt, gesehen, gemacht, passiert, gehört, getan, gefunden, verstanden, verloren.</p>
</section>
<section>
  <h2><span class="n">05</span> Шість слів для ввічливості</h2>
  <p>Konjunktiv II у підручнику виглядає грізно, а в житті це майже завжди ті самі шість слів: würde, hätte, wäre, könnte, sollte і möchte. Разом із формами для інших осіб вони дають понад 90% таких форм. Цього вистачить, щоб замовити каву, попросити допомоги чи щось порадити: «Ich hätte gern einen Kaffee», «Könnten Sie mir helfen?»</p>
</section>
<section>
  <h2><span class="n">06</span> Коли дієслово не схоже на себе</h2>
  <p>Du siehst походить від sehen, er nimmt — від nehmen, ging — від gehen. А дієслово з відокремлюваним префіксом іще й ділиться: у реченні «Ich rufe dich morgen an» заховане anrufen, і про це дізнаєшся аж з останнього слова.</p>
  <p>Учити всі такі форми наперед не обовʼязково. Досить упізнати дієслово, коли форма прозвучить. Ось 20 найчастіших дієслів у тих формах, які чути найбільше:</p>
  """ + table("Німецькі дієслова та їхні найчастіші форми", ("Дієслово", "Найчастіші форми", "Значення"), [(v, f, uk) for v, f, uk, en, es in GERMAN]) + """
</section>
<section>
  <h2><span class="n">07</span> В інших мовах так само</h2>
  <p>Ми окремо порахували іспанські й німецькі дієслова і здивувалися: в обох десять найчастіших дієслів дають половину всіх дієслівних форм. А перше місце в них і в англійській посідає «бути», дієслово, яке в розмові здебільшого не схоже на себе зі словника:</p>
  """ + BE_UK + """
  <p>Тож хоч би яка мова була наступною, почати можна однаково: кілька дієслів, теперішній час, а решта форм — коли трапляться. Для <a href="{articles}spanish-verb-forms/{lang}">іспанських дієслів</a> і <a href="{articles}english-irregular-verbs/{lang}">неправильних дієслів англійської</a> є окремі підрахунки.</p>
</section>
<section>
  <h2>Як учити ці форми</h2>
  <ol class="steps">
    <li>Почни з sein, haben, werden і модальних у теперішньому часі.</li>
    <li>Для минулого вистачить war, hatte, wollte й konnte, а решту дієслів учи в Partizip II.</li>
    <li>Рідкісні форми додавай, коли вони трапляться: на уроці, у фільмі, у книжці.</li>
  </ol>
</section>
<section class="app">
  <div>
    <h2>Німецька й DuckLarry</h2>
    <p>Німецької в DuckLarry поки що немає, але вона вже на черзі. Зараз у ньому можна вчити англійську та іспанську, і працює це так:</p>
    <ul>
      <li>Скажи слово в будь-якій формі: DuckLarry знайде те, від якого вона утворена.</li>
      <li>Поруч зі значенням будуть усі форми й приклади з ними.</li>
      <li>Короткі спринти повертатимуть слово якраз перед тим, як воно забудеться.</li>
    </ul>
  </div>
  {phone lesson-words/word | Слово в DuckLarry: forget, забувати, з реченнями-прикладами, де виділено форми forgot, forgotten, forget}
</section>
<section class="small">
  <h2>Як ми рахували</h2>
  <p>Частота слів узята зі списків <a href=\"""" + FREQ + """\">FrequencyWords</a>, складених за субтитрами OpenSubtitles; чимало з них — переклади. Форми взято з німецької частини англомовного <a href=\"""" + WIKT + """\">Вікісловника</a>. Обидва джерела доступні за ліцензією <a href=\"""" + CC + """\">CC BY-SA 4.0</a>.</p>
  <p>Числа приблизні. Слова, які пишуться так само, як інше слово (sein, meine, bitte, leben), ми здебільшого не рахували. Дієслова з відокремлюваним префіксом у списках розбиті на частини, тож rufe an враховано як rufen. Weiß буває і кольором, а gehört — формою дієслова gehören. Sollte ми віднесли до Konjunktiv II, а wollte — до Präteritum, хоча обидва слова бувають і тим, і тим.</p>
</section>
{end Почни зі слова, яке прозвучало сьогодні}
""",
    },
    "en": {
        "title": "The most common German verb forms: 30 to learn first",
        "about": "Which German verb forms to learn first: nine verbs that make up 44% of all the verb forms, the 30 most common forms, the past tense and würde. Counted from subtitles.",
        "foot": "The most common German verb forms",
        "h1": "The most common German verb forms",
        "short": "In short: in German subtitles for movies and TV, nine verbs (sein, haben, werden and the six modals) make up 44% of all the verb forms. Start with those, and let the big conjugation table wait.",
        "body": """
<section>
  <h2>Why count forms</h2>
  <p>Words often don’t show up in their dictionary form. In conversation, French être turns into suis, and Spanish querer into quisiera. German has its own tricks: it changes the vowel in the middle (sehen, sieht, sah), adds ge- (gesehen), or splits a verb in two, so that anrufen comes out as ich rufe an.</p>
  <p>A conjugation table prints all of these in the same font, as if they mattered equally. To see which ones you’ll really hear, we took the 50,000 most common words from movie and TV subtitles and matched them with the German dictionary we’re preparing for DuckLarry.</p>
</section>
<section>
  <h2><span class="n">01</span> Nine verbs, almost half of all the verb forms</h2>
  <p>You need sein, haben, werden and the six modals (können, müssen, wollen, sollen, dürfen, mögen) in nearly every sentence. The past, the future, requests and wishes all lean on them. This is their share of all the verb forms:</p>
  <dl class="bars">
    {bar Sein alone | 18% | 18}
    {bar With haben and werden | 34% | 34}
    {bar Plus the six modals | 44% | 44}
    {bar The 50 most common verbs | 75% | 75}
  </dl>
  <p>Ten verbs are enough to reach half: sein, haben, werden, können, wollen, wissen, sagen, gehen, kommen and machen.</p>
</section>
<section>
  <h2><span class="n">02</span> The present tense and the -en form</h2>
  <p>Here’s how the verb forms in the subtitles break down. The example is machen in every line but the last:</p>
  <dl class="bars">
    {bar Present, ich mache | about 48% | 48}
    {bar The -en form, machen | 25% | 25}
    {bar Präteritum, machte | 9% | 9}
    {bar Partizip II, gemacht | 9% | 9}
    {bar Commands, mach | 4% | 4}
    {bar Konjunktiv II, würde | 4% | 4}
  </dl>
  <p>The -en form has its own line because the spelling doesn’t tell you whether it’s the infinitive, “we,” “they” or the polite “you.” For a learner that’s a gift: machen alone covers four jobs.</p>
</section>
<section>
  <h2><span class="n">03</span> The 30 forms you’ll hear most</h2>
  <p>The most common one comes first:</p>
  """ + forms(TOP_DE) + """
  <p>These 30 forms make up about 40% of all the verbs you’ll hear in the subtitles. Fifty forms get you to half, two hundred to about 70%, and five hundred to more than 80%.</p>
</section>
<section>
  <h2><span class="n">04</span> Talking about the past: war, but gesagt</h2>
  <p>German has two ways to talk about the past, ich machte and ich habe gemacht, and textbooks tend to present them as equals. In the subtitles, they split the work. More than half of all the Präteritum forms come from the same nine verbs, and one in four of them is the word war.</p>
  <p>The other verbs turn up as a Partizip II about twice as often as in the Präteritum, so that’s the form to learn: gesagt, gesehen, gemacht, passiert, gehört, getan, gefunden, verstanden, verloren.</p>
</section>
<section>
  <h2><span class="n">05</span> Six words for being polite</h2>
  <p>Konjunktiv II looks scary in a textbook. In real life it’s almost always the same six words: würde, hätte, wäre, könnte, sollte and möchte. With their endings, they make up more than 90% of these forms. That’s enough to order something, ask for help or give advice: “Ich hätte gern einen Kaffee,” “Könnten Sie mir helfen?”</p>
</section>
<section>
  <h2><span class="n">06</span> When a verb doesn’t look like itself</h2>
  <p>Du siehst comes from sehen, er nimmt from nehmen, ging from gehen. And a verb with a separable prefix splits, too: in “Ich rufe dich morgen an,” the verb is anrufen, and you only find out at the very last word.</p>
  <p>You don’t have to learn all of these in advance. It’s enough to recognize the verb when a form turns up. Here are the 20 most common verbs in the forms you’ll hear most:</p>
  """ + table("German verbs and their most common forms", ("Verb", "Most common forms", "Meaning"), [(v, f, en) for v, f, uk, en, es in GERMAN]) + """
</section>
<section>
  <h2><span class="n">07</span> Other languages work the same way</h2>
  <p>We counted Spanish and German separately, and they came out surprisingly alike: in both, the ten most common verbs make up half of all the verb forms you’ll hear. And in both, as in English, first place goes to “to be,” a verb you usually won’t hear in its dictionary form:</p>
  """ + BE_EN + """
  <p>So whichever language comes next for you, you can start the same way: a few verbs and the present tense first, and the other forms when they turn up. We’ve also counted <a href="{articles}spanish-verb-forms/{lang}">Spanish verb forms</a>.</p>
</section>
<section>
  <h2>How to use this</h2>
  <ol class="steps">
    <li>Start with sein, haben, werden and the modals in the present tense.</li>
    <li>For the past, war, hatte, wollte and konnte will take you far. Learn the other verbs as a Partizip II.</li>
    <li>Add the rare forms when they turn up: in a lesson, in a movie, in a book.</li>
  </ol>
</section>
<section class="app">
  <div>
    <h2>German and DuckLarry</h2>
    <p>German isn’t in DuckLarry yet, but it’s next in line. Right now you can learn Spanish and English with him, and this is how it works:</p>
    <ul>
      <li>Say a word in any form, and DuckLarry finds the word it comes from.</li>
      <li>Next to the meaning you’ll see every form, and examples that use them.</li>
      <li>Short sprints bring the word back just before you’d forget it.</li>
    </ul>
  </div>
  {phone lesson-words/word | A word in DuckLarry: olvidar, to forget, with example sentences where olvido, olvides and olvidó stand out}
</section>
<section class="small">
  <h2>How we counted</h2>
  <p>Word frequencies come from the <a href=\"""" + FREQ + """\">FrequencyWords</a> lists, made from OpenSubtitles; many of those subtitles are translations. The forms come from the German part of the English <a href=\"""" + WIKT + """\">Wiktionary</a>. Both sources are available under <a href=\"""" + CC + """\">CC BY-SA 4.0</a>.</p>
  <p>The numbers are approximate. We mostly left out forms spelled like another word (sein, meine, bitte, leben). The lists break up verbs with a separable prefix, so rufe an is counted as rufen. Weiß can also be a color, and gehört can also come from gehören. We counted sollte as Konjunktiv II and wollte as Präteritum, though each can be either.</p>
</section>
{end Start with a word you heard today}
""",
    },
    "es": {
        "title": "Las formas verbales más usadas en alemán: por dónde empezar",
        "about": "Qué formas de los verbos alemanes aprender primero: nueve verbos que suman el 44 % de todas las formas verbales, las 30 formas más usadas, el pasado y würde. Contadas en subtítulos.",
        "foot": "Las formas verbales más usadas en alemán",
        "h1": "Las formas verbales más usadas en alemán",
        "short": "En resumen: en los subtítulos alemanes de películas y series, nueve verbos (sein, haben, werden y los seis modales) suman el 44 % de todas las formas verbales. Empieza por ellos; la gran tabla de conjugación puede esperar.",
        "body": """
<section>
  <h2>Por qué contar las formas</h2>
  <p>Muchas veces las palabras no se oyen en la forma que trae el diccionario. En una conversación, el francés être se convierte en suis y el inglés go, en went. El alemán tiene sus propios trucos: cambia la vocal de dentro (sehen, sieht, sah), añade ge- (gesehen) o parte el verbo en dos, y de anrufen sale ich rufe an.</p>
  <p>En la tabla de conjugación todas esas formas van con la misma letra, como si importaran lo mismo. Para ver cuáles se oyen de verdad, tomamos las 50 000 palabras más frecuentes de los subtítulos de películas y series y las comparamos con el diccionario de alemán que estamos preparando para DuckLarry.</p>
</section>
<section>
  <h2><span class="n">01</span> Nueve verbos, casi la mitad de las formas verbales</h2>
  <p>Sein, haben, werden y los seis modales (können, müssen, wollen, sollen, dürfen, mögen) hacen falta en casi todas las frases: en ellos se apoyan el pasado, el futuro, las peticiones y los deseos. Esta es la parte de todas las formas verbales que cubren:</p>
  <dl class="bars">
    {bar Solo sein | 18 % | 18}
    {bar Con haben y werden | 34 % | 34}
    {bar Y con los seis modales | 44 % | 44}
    {bar Los 50 verbos más usados | 75 % | 75}
  </dl>
  <p>Para llegar a la mitad bastan diez verbos: sein, haben, werden, können, wollen, wissen, sagen, gehen, kommen y machen.</p>
</section>
<section>
  <h2><span class="n">02</span> El presente y la forma en -en</h2>
  <p>Así se reparten las formas verbales en los subtítulos. El ejemplo es casi siempre machen:</p>
  <dl class="bars">
    {bar Presente, ich mache | cerca del 48 % | 48}
    {bar Forma en -en, machen | 25 % | 25}
    {bar Präteritum, machte | 9 % | 9}
    {bar Partizip II, gemacht | 9 % | 9}
    {bar Imperativo, mach | 4 % | 4}
    {bar Konjunktiv II, würde | 4 % | 4}
  </dl>
  <p>La forma en -en va aparte porque por escrito no se sabe si es el infinitivo, «nosotros», «ellos» o el «usted» de cortesía. Para quien aprende es un regalo: con machen ya tienes cuatro usos.</p>
</section>
<section>
  <h2><span class="n">03</span> Las 30 formas que más se oyen</h2>
  <p>De la más frecuente a la menos frecuente:</p>
  """ + forms(TOP_DE) + """
  <p>Estas 30 formas suman cerca del 40 % de todos los verbos que se oyen en los subtítulos. Con cincuenta llegas a la mitad; con doscientas, a cerca del 70 %, y con quinientas, a más del 80 %.</p>
</section>
<section>
  <h2><span class="n">04</span> Para hablar del pasado: war, pero gesagt</h2>
  <p>El alemán tiene dos maneras de hablar del pasado, ich machte e ich habe gemacht, y los libros suelen presentarlas como iguales. En los subtítulos se reparten el trabajo: más de la mitad de las formas de Präteritum vienen de los mismos nueve verbos, y una de cada cuatro es la palabra war.</p>
  <p>Los demás verbos se oyen el doble en Partizip II que en Präteritum, y es así como conviene aprenderlos: gesagt, gesehen, gemacht, passiert, gehört, getan, gefunden, verstanden, verloren.</p>
</section>
<section>
  <h2><span class="n">05</span> Seis palabras para ser amable</h2>
  <p>En los libros, el Konjunktiv II impone. En la vida real son casi siempre las mismas seis palabras: würde, hätte, wäre, könnte, sollte y möchte. Con sus terminaciones suman más del 90 % de estas formas. Bastan para pedir un café, buscar ayuda o dar un consejo: «Ich hätte gern einen Kaffee», «Könnten Sie mir helfen?».</p>
</section>
<section>
  <h2><span class="n">06</span> Cuando el verbo no se parece a sí mismo</h2>
  <p>Du siehst viene de sehen; er nimmt, de nehmen; ging, de gehen. Y los verbos con prefijo separable, además, se parten: en «Ich rufe dich morgen an» se esconde anrufen, y no lo sabes hasta la última palabra.</p>
  <p>No hace falta aprender todas estas formas por adelantado. Basta con reconocer el verbo cuando aparezca una. Aquí tienes los 20 verbos más usados con las formas que más se oyen:</p>
  """ + table("Verbos alemanes y sus formas más usadas", ("Verbo", "Formas más usadas", "Significado"), [(v, f, es) for v, f, uk, en, es in GERMAN]) + """
</section>
<section>
  <h2><span class="n">07</span> En otros idiomas pasa lo mismo</h2>
  <p>Contamos el español y el alemán por separado y nos sorprendió la coincidencia: en los dos, los diez verbos más usados suman la mitad de todas las formas verbales que se oyen. Y en los dos, igual que en inglés, el primer puesto es para «ser», un verbo que la mayoría de las veces no se oye en la forma del diccionario:</p>
  """ + BE_ES + """
  <p>Así que, sea cual sea tu próximo idioma, puedes empezar igual: primero unos pocos verbos en presente y, después, las demás formas según aparezcan. También hemos contado <a href="{articles}english-irregular-verbs/{lang}">los verbos irregulares del inglés</a>.</p>
</section>
<section>
  <h2>Cómo aprovecharlo</h2>
  <ol class="steps">
    <li>Empieza por sein, haben, werden y los modales en presente.</li>
    <li>Para el pasado, con war, hatte, wollte y konnte llegarás lejos. Los demás verbos, apréndelos en Partizip II.</li>
    <li>Añade las formas raras cuando aparezcan: en una clase, en una película, en un libro.</li>
  </ol>
</section>
<section class="app">
  <div>
    <h2>El alemán y DuckLarry</h2>
    <p>DuckLarry todavía no tiene alemán, pero es el siguiente de la lista. Por ahora puedes aprender inglés y español con él, y funciona así:</p>
    <ul>
      <li>Di una palabra en cualquier forma y DuckLarry sabrá de dónde viene.</li>
      <li>Junto al significado verás todas las formas y frases de ejemplo con ellas.</li>
      <li>Los sprints cortos te traen la palabra justo antes de que se te olvide.</li>
    </ul>
  </div>
  {phone lesson-words/word | Una palabra en DuckLarry: forget, olvidar, con frases de ejemplo donde destacan forgot, forgotten y forget}
</section>
<section class="small">
  <h2>Cómo lo contamos</h2>
  <p>La frecuencia de las palabras viene de las listas <a href=\"""" + FREQ + """\">FrequencyWords</a>, hechas con los subtítulos de OpenSubtitles; muchos son traducciones. Las formas salen de la parte alemana del <a href=\"""" + WIKT + """\">Wiktionary</a> en inglés. Las dos fuentes están disponibles con licencia <a href=\"""" + CC + """\">CC BY-SA 4.0</a>.</p>
  <p>Los números son aproximados. Casi todas las formas que se escriben igual que otra palabra (sein, meine, bitte, leben) quedaron fuera. En las listas, los verbos con prefijo separable aparecen partidos, así que rufe an cuenta como rufen. Weiß también es un color, y gehört puede venir de gehören. Contamos sollte como Konjunktiv II y wollte como Präteritum, aunque cada uno puede ser las dos cosas.</p>
</section>
{end Empieza con una palabra que hayas oído hoy}
""",
    },
}
