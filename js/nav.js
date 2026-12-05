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
  document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('[data-nm-drop] a')) set(null); });
  // 주소 끝에 #위치 가 있으면, 화면이 다 그려진 뒤 그 위치로 이동합니다 (내용을 스크립트가 그리므로 브라우저 기본 이동은 너무 이릅니다).
  // 등장 애니메이션(살짝 아래에서 올라옴) 중에도 정확한 자리로 가도록, 움직임과 상관없는 레이아웃 위치로 계산합니다.
  function scrollToEl(el) {
    var y = 0, n = el;
    while (n) { y += n.offsetTop; n = n.offsetParent; }
    window.scrollTo(0, y - (parseFloat(getComputedStyle(el).scrollMarginTop) || 0));
  }
  window.nmScrollTo = scrollToEl;
  function jump() {
    var id = decodeURIComponent(location.hash.slice(1)), el = id && document.getElementById(id);
    if (el) scrollToEl(el);
  }
  window.addEventListener('hashchange', jump);
  document.addEventListener('DOMContentLoaded', function () { setTimeout(jump, 0); });
  window.addEventListener('load', function () { setTimeout(jump, 0); });
})();
}
