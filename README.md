# DuckLarry — ducklarry.com

The public pages of the DuckLarry app, served by GitHub Pages at
https://ducklarry.com/.

- `privacy/` — the privacy policy, in English, Ukrainian and Spanish, one
  after another on one page. Generated, not edited here: it is made from
  `docs/privacy-policy.md` in the app's own repository by
  `tools/privacy-page.py`.
- `index.html` — the start page, also the App Store support address: what
  DuckLarry does, with the app's own screens, film, medals and farm, and the
  App Store badge. Its pictures are in `img/`, its films in `video/`, the
  badge in `badges/`: Apple's black one, and Apple's white one for the dark
  theme on screen. In Ukrainian it is `uk/`, in Spanish `es/`.
- `mac/` — DuckLarry for Mac, before it is in the App Store: what it does in
  a lesson, and the form to hear when it is out. The form is a Google Form;
  the privacy policy describes it. In Ukrainian it is `mac/uk/`, in Spanish
  `mac/es/`.
- `uk/`, `es/`, `mac/uk/`, `mac/es/` — made, not edited: `languages.py` takes
  the English page and puts the words of the other language in. Change the
  English page, change the same words in `languages.py`, run
  `python3 -I parts.py`; a sentence with no translation stops it and is
  named. Pictures and clips of the app in a language stand in a folder of its
  name beside the English ones (`img/uk/word.jpg` beside `img/word.jpg`;
  the laptop's frames are the same render with the screen's picture replaced).
  On the start and teachers' pages the Ukrainian and English pictures show
  Spanish learned, the Spanish ones English learned, and the sprint question
  on the teachers' page is a verb form in a tense in every language.
- `partners/` — the offer for language teachers and schools, in English
  (`partners/`), Ukrainian (`partners/uk/`) and Spanish (`partners/es/`), each
  with the same offer as a PDF: one partner programme with two codes. The
  early-bird button opens a Google Form, one in English for every language of
  the page (it asks which language the teacher teaches); the privacy policy
  describes it.
- `beta/` — the page for beta testers (16–30 November 2026), in English and
  Ukrainian: what DuckLarry is, how to install it through TestFlight's public
  link, and how to send feedback. Not indexed by search engines.
- `confirmed/` — where the link in the email that confirms an address leads
  (Supabase's Site URL), in the browser's language, English, Ukrainian or
  Spanish, at the one address: the address is confirmed, go back to the app and sign in; or, when Supabase reports an
  error, that the link did not work. It drops the fragment Supabase adds, so
  the sign-in tokens do not stay in the address bar. Not indexed by search
  engines.
  A link for a new password that comes here — when the server is not told
  where else to go — is passed on to `reset/`.
- `reset/` — where the link in the email that resets a password leads, in
  the browser's language, the same three: a field for the new password, with an eye to show it. The link
  carries a one-time code in the fragment (`#token_hash=…&type=recovery`),
  which never reaches this site's server and is dropped from the address bar
  at once. Opening the page uses nothing up — mail services that open links
  before the reader does leave it working; the code is traded for a session
  (`/auth/v1/verify`) only when the password is saved, the password sent
  (`PUT /auth/v1/user`), and the session ended, here alone, then or when the
  page is left. Supabase's own link, with the session in the fragment, works
  too. When the link was no good, it says so and how to get a new one. Not
  indexed by search engines.
- `parts.py` — the header and the film's player, the same on every page: change
  them there and run `python3 -I parts.py`, which makes the pages of
  `languages.py`, writes the parts between their marks in each page and
  stamps the styles' addresses. Their look is `header.css` and `film.css`,
  written into each page so that it waits for no style file; their behaviour
  is `header.js` and `film.js`. It also writes each page's
  address and its other languages for search engines, and the few lines by
  which an English address sends a reader whose browser is in Ukrainian or
  Spanish to that language; a language chosen in the header is kept. Its
  `COUNTER` is the site's code from Cloudflare Web Analytics, which counts
  visits without cookies; empty, no page has the counter. It is never on
  `privacy/`, `reset/` or `confirmed/`, as the privacy policy says.
- `google05fa48f86ac2607f.html` — proves to Google Search Console that the site is
  ours. Search Console stops working for the site if it goes.
- `sitemap.xml` — the pages search engines should find. Add a new page here;
  leave out the ones marked "not indexed".
- `fonts/` — the app's face, as every page is set: Rubik for all the words.
  Made by `tools/web-fonts.py` in the app's own repository from the font the
  app ships, never by hand: Rubik as it is, packed as woff2. It also checks
  that no page names a system font. Run it again after the app's fonts are cut
  anew or a page is added. The OFL text is beside it. The start page's title
  is a drawing, `img/ducklarry.svg`, made from Rubik Spray Paint's outlines,
  so the site no longer carries that face.
