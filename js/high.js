// 고등부 · 입시 페이지 전용
{
// 메뉴 링크 high.html#naesin 등은 아래 목록 맨 앞의 id로 그 항목을 펼칩니다.
const IDS = () => ['naesin', 'team', 'gifted', 'csat', 'consult'];
class Component extends DCLogic {
  constructor(p) { super(p); const k = IDS().indexOf(location.hash.slice(1)); this.state = { open: k >= 0 ? k : 0 }; }
  componentDidMount() {
    this._hash = () => { const k = IDS().indexOf(location.hash.slice(1)); if (k >= 0) this.setState({ open: k }); };
    window.addEventListener('hashchange', this._hash);
  }
  componentWillUnmount() { window.removeEventListener('hashchange', this._hash); }
  renderVals() {
    const N = [
      ['naesin', '01', '내신반', '고등부', '학교별 내신 대비 수업입니다.\n[반 구성과 시간 — 학원 확인 후 작성]'],
      ['team', '02', '팀별 수업', '고등부', '비슷한 단계의 학생끼리 팀을 꾸려 진행합니다.\n[팀 구성 기준 — 학원 확인 후 작성]'],
      ['gifted', '03', '영재원 · 영재고 대비', '테마 수업', '영재원·영재고를 준비하는 학생을 위한 테마 수업입니다.'],
      ['csat', '04', '수능 집중 컨설팅', '고2 · 고3', '선별된 재원생을 대상으로 수능 과학을 집중 관리합니다.'],
      ['consult', '05', '입시 컨설팅', '재원생', '수시와 정시를 아우르는 입시 컨설팅을 함께 제공합니다.']
    ];
    const o = this.state.open;
    return { items: N.map(([id, k, title, meta, body], i) => ({ id, k, title, meta, body, isOpen: o === i, open: o === i ? 'true' : 'false',
      toggle: () => this.setState({ open: this.state.open === i ? -1 : i }),
      boxStyle: 'width: 40px; height: 40px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 800; transition: background .25s, color .25s; ' + (o === i ? 'background: var(--acc); color: var(--bg)' : 'background: var(--panel-2); color: var(--ink)'),
      icon: 'display: flex; justify-content: center; transition: transform .3s cubic-bezier(.2,.7,.2,1); transform: rotate(' + (o === i ? 45 : 0) + 'deg)' })) };
  }
}
window.Component = Component;
}
