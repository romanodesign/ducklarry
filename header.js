// The header's list of languages closes as a menu does: at a press anywhere
// else, at Escape, and when the focus leaves it.
(function () {
  var list = document.querySelector('.nav .lang');
  if (!list) return;
  document.addEventListener('pointerdown', function (x) { if (!list.contains(x.target)) list.open = false; });
  document.addEventListener('keydown', function (x) {
    if (x.key !== 'Escape' || !list.open) return;
    list.open = false;
    list.querySelector('summary').focus();
  });
  list.addEventListener('focusout', function (x) { if (x.relatedTarget && !list.contains(x.relatedTarget)) list.open = false; });
  list.addEventListener('click', function (x) { if (x.target.closest('a')) list.open = false; });
})();
