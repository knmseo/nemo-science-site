// 커리큘럼 페이지 전용
{
const STEP_IDS = ['middle', 'integrated', 'csat'];  // 메뉴 링크 curriculum.html#middle 등이 여는 단계 (순서 = 단계 순서)
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { i: Math.max(0, STEP_IDS.indexOf(location.hash.slice(1))) }; }
  componentDidMount() {
    this._hash = () => {
      const k = STEP_IDS.indexOf(location.hash.slice(1));
      if (k < 0) return;
      this.setState({ i: k });
      const el = document.getElementById('steps'); if (el) (window.nmScrollTo || ((e) => e.scrollIntoView()))(el);
    };
    window.addEventListener('hashchange', this._hash);
    if (STEP_IDS.indexOf(location.hash.slice(1)) >= 0) setTimeout(this._hash, 0);
  }
  componentWillUnmount() { window.removeEventListener('hashchange', this._hash); }
  renderVals() {
    const tabStyle = (on) => 'min-height: 48px; padding: 0 20px; border: 0; font: inherit; font-size: 15px; cursor: pointer; ' + (on ? 'background: var(--ink); color: var(--bg); font-weight: 700' : 'background: transparent; color: var(--mute)');
    const track = (idx) => 'display: flex; gap: 48px; transition: transform .5s cubic-bezier(.2,.7,.2,1); transform: translateX(calc(' + (-idx * 100) + '% - ' + (idx * 48) + 'px))';
    const S = [
      { n: '01', title: '중등과학', lead: '과학의 언어를 익히는 단계. 개념과 용어를 정확히 다집니다.', topics: ['물질과 에너지', '생명과 지구', '실험과 탐구', '개념 노트'], who: '초등 고학년부터 시작할 수 있습니다.', bg: 'var(--bg)', fg: 'var(--ink)' },
      { n: '02', title: '통합과학', lead: '물리·화학·생명·지구를 하나의 흐름으로 엮습니다. 2028 수능 과학의 핵심입니다.', topics: ['물질과 규칙성', '시스템과 상호작용', '변화와 다양성', '환경과 에너지'], who: '중등과학을 마친 학생이 이어서 배웁니다.', bg: 'var(--ink)', fg: 'var(--bg)' },
      { n: '03', title: '수능 과탐Ⅰ', lead: '물리학Ⅰ·화학Ⅰ·생명과학Ⅰ·지구과학Ⅰ로 수능 과학을 마무리합니다.', topics: ['물리학Ⅰ', '화학Ⅰ', '생명과학Ⅰ', '지구과학Ⅰ'], who: '통합과학까지 마친 학생의 마지막 단계입니다.', bg: 'var(--acc)', fg: 'var(--bg)' }
    ];
    const i = this.state.i;
    return {
      tabs: S.map((s, k) => ({ label: s.n + ' ' + s.title, on: i === k ? 'true' : 'false', style: tabStyle(i === k), pick: () => this.setState({ i: k }) })),
      trackStyle: track(i),
      stages: S.map((s, k) => ({ ...s, hidden: i === k ? 'false' : 'true', hero: 'background: ' + s.bg + '; color: ' + s.fg + '; padding: 36px; min-height: 420px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between; gap: 16px' }))
    };
  }
}
window.Component = Component;
}
