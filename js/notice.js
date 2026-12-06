// 공지 페이지 전용
{
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { open: 0 }; }
  renderVals() {
    const N = (window.SITE.notices || []).map((n) => [n.tag, n.title, n.date, n.body]);  // 공지 목록은 js/site.js의 NOTICES
    const o = this.state.open;
    return { items: N.map(([k, title, meta, body], i) => ({ k, title, meta, body, isOpen: o === i, open: o === i ? 'true' : 'false',
      toggle: () => this.setState({ open: this.state.open === i ? -1 : i }),
      // 펼침: 높이를 0 → 내용 높이로 부드럽게 (아래 줄들도 같이 미끄러지듯 내려갑니다)
      hidden: o === i ? false : 'true',
      panel: 'display: grid; transition: grid-template-rows .45s cubic-bezier(.2,.7,.2,1), opacity .35s ease, visibility .45s; ' + (o === i ? 'grid-template-rows: 1fr; opacity: 1; visibility: visible' : 'grid-template-rows: 0fr; opacity: 0; visibility: hidden'),
      boxStyle: 'width: 40px; height: 40px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 800; transition: background .25s, color .25s; ' + (o === i ? 'background: var(--acc); color: var(--bg)' : 'background: var(--panel-2); color: var(--ink)'),
      icon: 'display: flex; justify-content: center; transition: transform .3s cubic-bezier(.2,.7,.2,1); transform: rotate(' + (o === i ? 45 : 0) + 'deg)' })) };
  }
}
window.Component = Component;
}
