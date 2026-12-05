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
    const S = [
      { n: '01', title: '중등과학', sub: '초등 고학년부터', lead: '과학의 언어를 익히는 단계. 개념과 용어를 정확히 다집니다.', topics: ['물질과 에너지', '생명과 지구', '실험과 탐구', '개념 노트'], who: '초등 고학년부터 시작할 수 있습니다.' },
      { n: '02', title: '통합과학', sub: '중등과학을 마친 뒤', lead: '물리·화학·생명·지구를 하나의 흐름으로 엮습니다. 2028 수능 과학의 핵심입니다.', topics: ['물질과 규칙성', '시스템과 상호작용', '변화와 다양성', '환경과 에너지'], who: '중등과학을 마친 학생이 이어서 배웁니다.' },
      { n: '03', title: '수능 과탐Ⅰ', sub: '통합과학을 마친 뒤', lead: '물리학Ⅰ·화학Ⅰ·생명과학Ⅰ·지구과학Ⅰ로 수능 과학을 마무리합니다.', topics: ['물리학Ⅰ', '화학Ⅰ', '생명과학Ⅰ', '지구과학Ⅰ'], who: '통합과학까지 마친 학생의 마지막 단계입니다.' }
    ];
    const i = this.state.i, last = S.length - 1;
    return {
      roadCount: S.length + '단계 중 ' + (i + 1) + '단계',
      steps: S.map((s, k) => ({ ...s, on: i === k ? 'true' : 'false', isOn: i === k, pick: () => this.setState({ i: k }),
        dot: 'position: absolute; left: 0; top: 2px; pointer-events: none; width: 24px; height: 24px; border-radius: 50%; box-sizing: border-box; transition: background .25s, border-color .25s; '
          + (i === k ? 'background: var(--acc-bright); border: 2px solid var(--acc-bright)' : 'background: var(--ink); border: 2px solid var(--mute-3)'),
        line: k === last ? 'display: none' : 'position: absolute; left: 11px; top: 26px; bottom: 0; width: 2px; background: var(--ink-3); pointer-events: none',
        titleStyle: 'font-size: 21px; font-weight: 700; letter-spacing: -0.02em; transition: color .25s; color: ' + (i === k ? 'var(--acc-bright)' : 'var(--bg)'),
        track: 'display: block; margin-top: 8px; height: 4px; border-radius: 2px; background: var(--ink-3); overflow: hidden; transition: opacity .25s; opacity: ' + (i === k ? 1 : 0),
        bar: 'display: block; height: 100%; border-radius: 2px; background: var(--acc-bright); width: ' + Math.round((k + 1) / S.length * 100) + '%' })),
      // 세 단계를 같은 칸에 겹쳐 두고 선택된 것만 보이게: 카드 높이가 가장 긴 단계에 맞춰 고정됩니다.
      details: S.map((s, k) => ({ ...s, hidden: k === i ? false : 'true',
        style: 'grid-area: 1 / 1; display: flex; flex-direction: column; gap: 20px; visibility: ' + (k === i ? 'visible' : 'hidden') }))
    };
  }
}
window.Component = Component;
}
