// The film plays on its own, without sound, unless the reader asks for less
// motion, and rests while it is off the screen. One key turns the sound on,
// the other stops it. A key's words are in its data-off and data-on.
document.querySelectorAll('.film').forEach(function (box) {
  var film = box.querySelector('video'), run = box.querySelector('.run'), sound = box.querySelector('.sound');
  var wanted = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  function show() {
    box.classList.toggle('paused', film.paused);
    box.classList.toggle('sounding', !film.muted);
    run.setAttribute('aria-label', film.paused ? run.dataset.off : run.dataset.on);
    sound.setAttribute('aria-label', film.muted ? sound.dataset.off : sound.dataset.on);
  }
  function play() {
    var p = film.play();
    // A browser may refuse a film with sound that starts by itself: then it goes on without.
    if (p) p.catch(function (why) {
      if (why.name === 'NotAllowedError' && !film.muted) { film.muted = true; play(); } else show();
    });
  }
  ['play', 'pause', 'volumechange'].forEach(function (x) { film.addEventListener(x, show); });
  run.addEventListener('click', function () { wanted = film.paused; wanted ? play() : film.pause(); });
  sound.addEventListener('click', function () {
    film.muted = !film.muted;
    if (!film.muted && film.paused) { wanted = true; play(); }
  });
  new IntersectionObserver(function (seen) {
    if (!seen[seen.length - 1].isIntersecting) film.pause(); else if (wanted) play();
  }, { threshold: .1 }).observe(box);
  show();
});
