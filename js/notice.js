// 공지 페이지 전용
{
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { open: 0 }; }
  renderVals() {
    const N = (window.SITE.notices || []).map((n) => [n.tag, n.title, n.date, n.body]);  // 공지 목록은 js/site.js의 NOTICES
    const o = this.state.open;
    return { items: N.map(([k, title, meta, body], i) => ({ k, title, meta, body, isOpen: o === i, open: o === i ? 'true' : 'false',
      toggle: () => this.setState({ open: this.state.open === i ? -1 : i }),
      boxStyle: 'width: 40px; height: 40px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 800; transition: background .25s, color .25s; ' + (o === i ? 'background: var(--acc); color: var(--bg)' : 'background: var(--panel-2); color: var(--ink)'),
      icon: 'display: flex; justify-content: center; transition: transform .3s cubic-bezier(.2,.7,.2,1); transform: rotate(' + (o === i ? 45 : 0) + 'deg)' })) };
  }
}
window.Component = Component;
}
