// 공지 페이지 전용
{
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { open: 0 }; }
  renderVals() {
    const N = [
      ['상담', '[신규 원생 상담 일정]', '—', '[내용 — 학원 확인 후 작성]'],
      ['특강', '[방학 특강 안내]', '—', '[내용 — 학원 확인 후 작성]'],
      ['시험', '[고등부 내신 대비 일정]', '—', '[내용 — 학원 확인 후 작성]'],
      ['안내', '[휴원 일정]', '—', '[내용 — 학원 확인 후 작성]']
    ];
    const o = this.state.open;
    return { items: N.map(([k, title, meta, body], i) => ({ k, title, meta, body, isOpen: o === i, open: o === i ? 'true' : 'false',
      toggle: () => this.setState({ open: this.state.open === i ? -1 : i }),
      boxStyle: 'width: 40px; height: 40px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 800; transition: background .25s, color .25s; ' + (o === i ? 'background: var(--acc); color: var(--bg)' : 'background: var(--panel-2); color: var(--ink)'),
      icon: 'display: flex; justify-content: center; transition: transform .3s cubic-bezier(.2,.7,.2,1); transform: rotate(' + (o === i ? 45 : 0) + 'deg)' })) };
  }
}
window.Component = Component;
}
