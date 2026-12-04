// 상단 메뉴 탭: 누르면 펼침 메뉴를 열고 닫습니다 (바깥을 누르거나 Esc를 누르면 닫힘). 모든 페이지 공통.
{
(function () {
  var H = document.documentElement;
  function set(k) {
    if (k) H.setAttribute('data-nm-open', k); else H.removeAttribute('data-nm-open');
    var b = document.querySelectorAll('[data-nm-tab]');
    for (var i = 0; i < b.length; i++) b[i].setAttribute('aria-expanded', b[i].getAttribute('data-nm-tab') === k ? 'true' : 'false');
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-nm-tab]');
    if (!t) return;
    var k = t.getAttribute('data-nm-tab');
    set(H.getAttribute('data-nm-open') === k ? null : k);
  });
  document.addEventListener('pointerdown', function (e) {
    if (H.hasAttribute('data-nm-open') && !(e.target.closest && e.target.closest('[data-nm-tab], [data-nm-drop]'))) set(null);
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(null); });
})();
}
