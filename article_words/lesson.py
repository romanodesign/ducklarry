"""How to keep the words from a lesson: articles/lesson-words/."""
WORDS = {
    "uk": {
        "title": "Як не губити нові слова з уроку: пʼять кроків",
        "about": "Як запамʼятати слова з уроку англійської чи іспанської: що робити на уроці, того ж дня, завтра й через місяць. Працює і в зошиті, і в застосунку.",
        "foot": "Як не губити слова з уроку",
        "h1": "Як не губити нові слова з уроку",
        "short": "Коротко: тримай нові слова в одному місці, того ж дня додавай значення й форми, а далі не перечитуй, а згадуй: завтра, через три дні, через тиждень і через місяць.",
        "body": """
<section>
  <h2>Чому слова губляться</h2>
  <p>На уроці слово розібрали, записали, навіть склали з ним речення. А за тиждень воно знову незнайоме: щось лишилося в зошиті, щось у чаті, щось на фото дошки.</p>
  <p>Чотири роки я вчу мови, і за цей час у мене було десять викладачів. Після уроків я сідав переписувати нові слова в Notion, дієслова одразу з усіма їхніми формами, а потім ще вирішував, до якої теми кожне покласти. Вчити слова важко, але доглядати за ними, як виявилося, ще важче. Тому нижче лише пʼять кроків, без яких справді не обійтися. Вони працюють і в зошиті, і в застосунку.</p>
</section>
<section>
  <h2><span class="n">01</span> На уроці: лови слово разом із фразою</h2>
  <p>Не спиняйся на перекладі й таблицях. Запиши слово так, як воно прозвучало, разом із фразою. «I forgot my keys» скаже більше, ніж «forget»: видно і форму, і як слово вживають.</p>
  <p>Місце має бути одне. Зошит, чат уроку й фото дошки зручні окремо, а разом у них нічого не знайти.</p>
  <p>Усе записувати не треба. Бери слова, на яких спинилася твоя розповідь, і ті, що повторюються з уроку в урок.</p>
  {shot heard | DuckLarry почув «I forgot my keys» і знайшов у фразі два слова: forget і key}
</section>
<section>
  <h2><span class="n">02</span> Того ж дня: додай значення й форми</h2>
  <p>Поки памʼятаєш, про що йшлося, допиши значення саме з тієї фрази: у словнику їх часто кілька. До дієслова додай форми: forget, forgot, forgotten. Без них знайоме слово легко не впізнати, коли воно прозвучить інакше.</p>
  <p>І познач тему: дорога, їжа, робота. Перед поїздкою чи зустріччю буде що повторити.</p>
  {shot forms | Форми слова forget у DuckLarry: forgets, forgot, forgotten, forgetting}
</section>
<section>
  <h2><span class="n">03</span> Завтра: згадуй, а не перечитуй</h2>
  <p>Закрий слово й спробуй згадати його за перекладом. Не вийшло? Подивись і спробуй ще раз трохи згодом.</p>
  {shot ask | Питання спринту в DuckLarry: яке слово означає «забувати»? Варіанти: forget, waiter, horse}
  <p>Перечитувати легше, але вже знайоме слово від цього майже не закріплюється. У <a href="https://doi.org/10.1126/science.1152408">дослідженні 2008 року</a> студенти вчили 40 слів мовою суахілі. Одні щоразу перевіряли себе, інші — лише доти, доки слово не згадалося, а далі тільки перечитували його. Ось скільки слів вони згадали через тиждень:</p>
  <dl class="bars">
    {bar Перевіряли себе щоразу | близько 80% | 80}
    {bar Згадали раз і далі перечитували | 36% | 36}
  </dl>
</section>
<section>
  <h2><span class="n">04</span> Далі: через три дні, тиждень і місяць</h2>
  <p>Повторювати щодня не треба. Що довше хочеш памʼятати слово, то довшою має бути пауза. В <a href="https://doi.org/10.1111/j.1467-9280.2008.02209.x">експерименті, де взяли участь понад 1350 людей</a>, щоб памʼятати вивчене тиждень, найкраще спрацювала пауза приблизно в один–три дні, а щоб цілий рік — у три–пʼять тижнів. Там учили факти, а не слова, тож сприймай ці паузи як орієнтир.</p>
  <p>Простий розклад: завтра, через три дні, через тиждень, через місяць. Слово, яке не згадалося, повертай на початок.</p>
  {shot review | Повторення слова forget у DuckLarry: з англійської через 3 тижні, з української через 2 місяці}
</section>
<section>
  <h2><span class="n">05</span> На наступному уроці: скажи слово вголос</h2>
  <p>Прийди з двома-трьома реченнями, у яких є нові слова, і почни урок з них. Викладач одразу почує, якщо щось не так, і слово нарешті прозвучить у розмові, а не лишиться тільки в записах.</p>
</section>
<section>
  <h2>Що вийшло в перших учнів DuckLarry</h2>
  <p>У тестовій групі було пʼятеро людей. Ми взяли 61 складне слово, тобто такі, у яких першого ж дня хоч раз помилилися. З першої спроби того дня згадали 18. DuckLarry повертав ці слова знову й знову, і останнього разу згадали вже 57. Група мала, тож це приклад, а не доказ.</p>
</section>
<section class="app">
  <div>
    <h2>Як це робить DuckLarry</h2>
    <p>Усі ці кроки можна робити вручну. Щоб не витрачати на них час після кожного уроку, я створив DuckLarry, особистий словник із твоїх власних слів.</p>
    <ul>
      <li>На уроці скажи слово або ціле речення вголос, у будь-якій формі. Можна й ввести.</li>
      <li>DuckLarry додасть значення, усі форми й тему.</li>
      <li>Короткі спринти повертатимуть кожне слово якраз перед тим, як воно забудеться.</li>
    </ul>
    <p>Скоро буде <a href="{mac}">DuckLarry для Mac</a>: він сам вибиратиме нові слова з онлайн-уроку, не записуючи звук.</p>
  </div>
  {phone word | Слово в DuckLarry: forget, забувати, з трьома реченнями-прикладами й темами}
  {window | DuckLarry для Mac після уроку: нові слова зі значеннями, готові до надсилання на телефон}
</section>
{end Почни з наступного уроку}
""",
    },
    "en": {
        "title": "How to remember the words from your lessons: five steps",
        "about": "How to keep the new words from a Spanish or English lesson: what to do during the lesson, the same day, the next day and a month later. Works with a notebook or an app.",
        "foot": "How to keep words from your lessons",
        "h1": "How to hold on to the new words from your lessons",
        "short": "In short: keep new words in one place, add the meaning and the forms the same day, and after that, test yourself instead of rereading: tomorrow, in three days, in a week and in a month.",
        "body": """
<section>
  <h2>Why words get lost</h2>
  <p>In the lesson you went over a word, wrote it down, even put it in a sentence. A week later it looks new again, and your notes are all over the place: some in a notebook, some in the chat, some in a photo of the board.</p>
  <p>Over the past four years, I’ve studied languages with ten tutors, and after my lessons I’d sit down and copy the new words into Notion, verbs along with all their forms, and then decide which topic each one belonged to. That gets old fast, so here are just the five steps you really can’t do without. They work with a notebook and with an app.</p>
</section>
<section>
  <h2><span class="n">01</span> In the lesson: catch the word in its phrase</h2>
  <p>Don’t stop for translations or tables. Write the word down the way you heard it, phrase and all. “Olvidé las llaves” tells you more than “olvidar”: you see the form, and you see how people use it.</p>
  <p>Keep everything in one place. A notebook, the lesson chat and photos of the board are each handy on their own. Use all three at once, and words go missing.</p>
  <p>You don’t need every word. Take the ones that stopped you mid-story, and the ones that keep coming up lesson after lesson.</p>
  {shot heard | DuckLarry heard “Olvidé las llaves” and found two words in it: olvidar and la llave}
</section>
<section>
  <h2><span class="n">02</span> The same day: add the meaning and the forms</h2>
  <p>While you still remember what you were talking about, add the meaning the word had in that phrase. A dictionary often lists several. For a verb, add its forms: olvido, olvidé, olvidaba. Without them, a word you know is easy to miss when it sounds different.</p>
  <p>Give it a topic, too: travel, food, work. Before a trip or a meeting you’ll know what to go over.</p>
  {shot forms | The forms of olvidar in DuckLarry: the dictionary form and the present tense}
</section>
<section>
  <h2><span class="n">03</span> The next day: recall, don’t reread</h2>
  <p>Cover the word and try to recall it from the translation. Nothing? Look, then try again a little later.</p>
  {shot ask | A sprint question in DuckLarry: which word means “to forget”? The choices are mesa, olvidar and amigo}
  <p>Rereading is easier, but it barely helps with a word you already know. In <a href="https://doi.org/10.1126/science.1152408">a 2008 study</a>, students learned 40 Swahili words. Some kept testing themselves on every word. Others stopped testing a word once they’d gotten it right, and only reread it. Here’s how much they remembered a week later:</p>
  <dl class="bars">
    {bar Kept testing themselves | about 80% | 80}
    {bar Got it right once, then only reread | 36% | 36}
  </dl>
</section>
<section>
  <h2><span class="n">04</span> After that: three days, a week, a month</h2>
  <p>You don’t have to review every day. The longer you want to keep a word, the longer the break should be. In <a href="https://doi.org/10.1111/j.1467-9280.2008.02209.x">an experiment with more than 1,350 people</a>, a break of about one to three days worked best for remembering something a week later, and a break of three to five weeks for remembering it a year later. They were learning facts, not words, so treat these numbers as a rough guide.</p>
  <p>A simple schedule: tomorrow, in three days, in a week, in a month. If a word doesn’t come back to you, start it over.</p>
  {shot review | Reviews of olvidar in DuckLarry: from Spanish in 3 weeks, from English in 3 months}
</section>
<section>
  <h2><span class="n">05</span> At the next lesson: say it out loud</h2>
  <p>Show up with two or three sentences that use your new words, and start the lesson with them. Your tutor will hear right away if something is off, and the words will finally be in your conversations, not just in your notes.</p>
</section>
<section>
  <h2>How it went for DuckLarry’s first students</h2>
  <p>There were five people in our test group. We took 61 tricky words, the ones they got wrong at least once on day one. That day, they got 18 right on the first try. DuckLarry kept bringing the words back, and the last time around, they got 57 right. The group is small, so this is an example, not proof.</p>
</section>
<section class="app">
  <div>
    <h2>How DuckLarry does it</h2>
    <p>You can do all of this by hand. I built DuckLarry to get that time back after every lesson. DuckLarry is your own dictionary, made of your own words.</p>
    <ul>
      <li>In the lesson, say a word or a whole sentence out loud, in any form. You can type it, too.</li>
      <li>DuckLarry adds the meaning, every form and the topic.</li>
      <li>Short sprints bring each word back just before you’d forget it.</li>
    </ul>
    <p><a href="{mac}">DuckLarry for Mac</a> is coming soon: he’ll pick out the new words from an online lesson for you, without recording any audio.</p>
  </div>
  {phone word | A word in DuckLarry: olvidar, to forget, with three example sentences and its topic}
  {window | DuckLarry for Mac after a lesson: the new words with their meanings, ready to send to the phone}
</section>
{end Start with your next lesson}
""",
    },
    "es": {
        "title": "Cómo no olvidar las palabras nuevas de clase: cinco pasos",
        "about": "Cómo recordar las palabras de tus clases de inglés o español: qué hacer en clase, ese mismo día, al día siguiente y un mes después. Sirve con un cuaderno o con una app.",
        "foot": "Cómo no perder las palabras de clase",
        "h1": "Cómo no perder las palabras nuevas de tus clases",
        "short": "En resumen: guarda las palabras nuevas en un solo sitio, añade el significado y las formas ese mismo día y, después, en lugar de releerlas, intenta recordarlas: al día siguiente, a los tres días, a la semana y al mes.",
        "body": """
<section>
  <h2>Por qué se pierden las palabras</h2>
  <p>En clase visteis una palabra, la apuntaste y hasta hiciste una frase con ella. Una semana después vuelve a parecer nueva: unas notas están en el cuaderno, otras en el chat y otras en una foto de la pizarra.</p>
  <p>En cuatro años he estudiado idiomas con diez profesores, y después de clase me sentaba a copiar las palabras nuevas en Notion, los verbos con todas sus formas, y luego a decidir en qué tema iba cada una. Aprender palabras cuesta, pero tenerlas en orden, por lo visto, cuesta todavía más. Por eso aquí solo hay cinco pasos, los que de verdad hacen falta. Sirven tanto con un cuaderno como con una app.</p>
</section>
<section>
  <h2><span class="n">01</span> En clase: apunta la palabra con su frase</h2>
  <p>No te pares a traducir ni a hacer tablas. Escribe la palabra tal como sonó, con su frase. «I forgot my keys» dice más que «forget»: ves la forma y ves cómo se usa.</p>
  <p>Usa un solo sitio. El cuaderno, el chat de la clase y las fotos de la pizarra son útiles por separado, pero entre los tres no hay quien encuentre nada.</p>
  <p>No hace falta apuntarlo todo. Quédate con las palabras en las que te atascaste al hablar y con las que vuelven clase tras clase.</p>
  {shot heard | DuckLarry oyó «I forgot my keys» y encontró dos palabras en la frase: forget y key}
</section>
<section>
  <h2><span class="n">02</span> Ese mismo día: añade el significado y las formas</h2>
  <p>Mientras aún te acuerdas de qué hablabais, añade el significado que tenía en esa frase, porque en el diccionario suele haber varios. Si es un verbo, añade sus formas: forget, forgot, forgotten. Sin ellas es fácil no reconocer una palabra que ya sabes cuando suena distinta.</p>
  <p>Y ponle un tema: viajes, comida, trabajo. Antes de un viaje o de una reunión sabrás qué repasar.</p>
  {shot forms | Las formas de forget en DuckLarry: forgets, forgot, forgotten, forgetting}
</section>
<section>
  <h2><span class="n">03</span> Al día siguiente: recuerda, no releas</h2>
  <p>Tapa la palabra e intenta recordarla a partir de la traducción. ¿No te sale? Mírala y vuelve a intentarlo un poco más tarde.</p>
  {shot ask | Una pregunta de un sprint en DuckLarry: ¿qué palabra significa «olvidar»? Opciones: forget, bill y train}
  <p>Releer es más cómodo, pero apenas ayuda con una palabra que ya te sabes. En <a href="https://doi.org/10.1126/science.1152408">un estudio de 2008</a>, unos estudiantes aprendieron 40 palabras en suajili. Unos se ponían a prueba con todas en cada vuelta; otros, en cuanto acertaban una palabra, ya solo la releían. Esto es lo que recordaban una semana después:</p>
  <dl class="bars">
    {bar Se ponían a prueba | cerca del 80 % | 80}
    {bar Acertaban una vez y luego solo releían | 36 % | 36}
  </dl>
</section>
<section>
  <h2><span class="n">04</span> Después: a los tres días, a la semana y al mes</h2>
  <p>No hace falta repasar cada día. Cuanto más tiempo quieras recordar una palabra, más larga debe ser la pausa. En <a href="https://doi.org/10.1111/j.1467-9280.2008.02209.x">un experimento con más de 1350 personas</a>, para recordar algo una semana después funcionó mejor una pausa de entre uno y tres días, y para recordarlo un año después, de entre tres y cinco semanas. Aprendían datos, no palabras, así que toma estas pausas como orientación.</p>
  <p>Un calendario sencillo: al día siguiente, a los tres días, a la semana y al mes. Si una palabra no te sale, empieza otra vez con ella.</p>
  {shot review | Los repasos de forget en DuckLarry: del inglés, dentro de 3 semanas; del español, dentro de 2 meses}
</section>
<section>
  <h2><span class="n">05</span> En la siguiente clase: dila en voz alta</h2>
  <p>Llega con dos o tres frases que lleven palabras nuevas y empieza la clase con ellas. Tu profe notará enseguida si algo no suena bien, y la palabra saldrá por fin de tus apuntes.</p>
</section>
<section>
  <h2>Cómo les fue a los primeros alumnos de DuckLarry</h2>
  <p>En el grupo de prueba había cinco personas. Tomamos 61 palabras difíciles, las que fallaron al menos una vez el primer día. Ese día acertaron 18 a la primera. DuckLarry las volvió a preguntar una y otra vez y, en el último repaso, acertaron 57. Es un grupo pequeño: vale como ejemplo, pero no demuestra nada.</p>
</section>
<section class="app">
  <div>
    <h2>Cómo lo hace DuckLarry</h2>
    <p>Todo esto se puede hacer a mano. Creé DuckLarry para que eso no te quite tiempo después de cada clase: es tu propio diccionario, hecho con tus palabras.</p>
    <ul>
      <li>En clase, di una palabra o una frase entera en voz alta, en cualquier forma. También puedes escribirla.</li>
      <li>DuckLarry añade el significado, todas las formas y el tema.</li>
      <li>Los sprints cortos te traen cada palabra justo antes de que se te olvide.</li>
    </ul>
    <p>Pronto llegará <a href="{mac}">DuckLarry para Mac</a>: elegirá por ti las palabras nuevas de una clase en línea, sin grabar el sonido.</p>
  </div>
  {phone word | Una palabra en DuckLarry: forget, olvidar, con tres frases de ejemplo y sus temas}
  {window | DuckLarry para Mac después de una clase: las palabras nuevas con sus significados, listas para enviar al teléfono}
</section>
{end Empieza con tu próxima clase}
""",
    },
}
