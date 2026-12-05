// 모든 페이지 공통: 주소 끝의 #위치(예: about.html#location)로 이동합니다.
{
(function () {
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
