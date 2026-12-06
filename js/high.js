// 수업 소개 페이지 전용 (맨 위 주간 시간표 + 고등부 · 입시 목록)
{
// 메뉴 링크 high.html#naesin 등은 아래 목록 맨 앞의 id로 그 항목을 펼칩니다.
const IDS = () => ['naesin', 'team', 'gifted', 'csat', 'consult'];
class Component extends DCLogic {
  constructor(p) { super(p); const k = IDS().indexOf(location.hash.slice(1)); this.state = { open: k >= 0 ? k : 0, tile: null }; }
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
    // 주간 시간표 (예시): [요일 0=월 … 5=토, 시작, 끝, 반 이름, 종류]. 시간은 '16:00' 처럼, 14:00~22:00 사이 30분 단위.
    //   원장님 인터뷰 후 실제 반·시간으로 바꾸면 됩니다.
    const TT = [
      [0, '16:00', '18:00', '중등과학', 'mid'], [2, '16:00', '18:00', '중등과학', 'mid'], [4, '16:00', '18:00', '중등과학', 'mid'],
      [1, '16:00', '18:00', '통합과학', 'int'], [3, '16:00', '18:00', '통합과학', 'int'],
      [0, '19:00', '21:30', '수능 과탐Ⅰ', 'csat'], [2, '19:00', '21:30', '수능 과탐Ⅰ', 'csat'],
      [1, '19:00', '21:00', '고등부 내신반', 'high'], [3, '19:00', '21:00', '고등부 내신반', 'high'],
      [5, '14:00', '17:00', '영재원 · 영재고 대비', 'gifted']
    ];
    const KIND = {
      mid: ['중등과학', 'background: var(--acc-soft-4); color: var(--acc)'],
      int: ['통합과학', 'background: var(--acc); color: var(--bg)'],
      csat: ['수능 과탐Ⅰ', 'background: var(--ink); color: var(--bg)'],
      high: ['고등부', 'background: var(--bg); color: var(--ink); box-shadow: inset 0 0 0 1.5px var(--ink)'],
      gifted: ['영재 대비', 'background: var(--panel); color: var(--ink); box-shadow: inset 0 0 0 1.5px var(--line)']
    };
    const DAYS = ['월', '화', '수', '목', '금', '토'], H0 = 14, H1 = 22;
    const row = (t) => { const [h, m] = t.split(':').map(Number); return (h - H0) * 2 + (m >= 30 ? 1 : 0) + 2; };
    // 신규 원생(0) / 고2·고3(1) 중 하나를 고르면 그 대상의 반만 시간표에서 진하게, 나머지는 흐리게.
    //   어느 반이 누구 대상인지: 인터뷰 후 원장님 확인 필요 (지금은 예시)
    const FOR = { mid: [0], int: [0], gifted: [0], high: [0, 1], csat: [1] };
    const sel = this.state.tile;
    const dim = (kind) => sel === null || FOR[kind].includes(sel) ? '' : '; opacity: 0.18';
    const tt = {
      ttDays: DAYS.map((name, d) => ({ name, style: 'grid-column: ' + (d + 2) + '; grid-row: 1; display: flex; align-items: center; justify-content: center; font-size: 15px; font-weight: 800; border-bottom: 1px solid var(--ink)' + (d ? '; border-left: 1px solid var(--line)' : '') + (d === 5 ? '; color: var(--acc)' : '') })),
      ttHours: Array.from({ length: H1 - H0 }, (_, k) => ({ label: (H0 + k) + ':00',
        style: 'grid-column: 1; grid-row: ' + (k * 2 + 2) + ' / span 2; padding: 4px 10px 0 0; text-align: right; font-size: 12px; color: var(--mute)' })),
      ttCells: DAYS.flatMap((_, d) => Array.from({ length: H1 - H0 }, (_, k) =>
        'grid-column: ' + (d + 2) + '; grid-row: ' + (k * 2 + 2) + ' / span 2; border-left: 1px solid var(--line)' + (k ? '; border-top: 1px dashed var(--line)' : ''))),
      ttBlocks: TT.map(([d, a, z, title, kind]) => ({ title, time: a + '–' + z,
        style: 'grid-column: ' + (d + 2) + '; grid-row: ' + row(a) + ' / ' + row(z) + '; margin: 3px 4px; padding: 8px 10px; border-radius: 10px; box-sizing: border-box; display: flex; flex-direction: column; gap: 4px; overflow: hidden; z-index: 1; transition: opacity .3s; ' + KIND[kind][1] + dim(kind) })),
      // 휴대폰용 목록형 시간표: 요일별로 반과 시간
      ttByDay: DAYS.map((name, d) => ({ name, style: 'font-size: 16px; font-weight: 800; line-height: 22px' + (d === 5 ? '; color: var(--acc)' : ''),
        items: TT.filter((t) => t[0] === d).map(([, a, z, title, kind]) => ({ title, time: a + '–' + z, row: 'display: flex; align-items: center; gap: 10px; transition: opacity .3s' + dim(kind), swatch: 'width: 14px; height: 14px; border-radius: 4px; flex-shrink: 0; ' + KIND[kind][1] })) })),
      ttKinds: Object.keys(KIND).map((k) => ({ name: KIND[k][0], swatch: 'width: 14px; height: 14px; border-radius: 4px; display: inline-block; ' + KIND[k][1] }))
    };
    // 신규 원생 / 고2·고3 상자: 누르면 초록이 되고 위 시간표에서 그 대상의 반만 진하게. 다시 누르면 전체 보기.
    const tile = (k) => { const on = this.state.tile === k; return { on: on ? 'true' : 'false', pick: () => { const next = this.state.tile === k ? null : k; this.setState({ tile: next });
        // 시간표가 화면 밖(위)에 있으면 바뀐 시간표가 보이게 올려 줍니다
        const g = document.getElementById('timetable'); if (next !== null && g && g.getBoundingClientRect().top < -120 && window.nmScrollTo) window.nmScrollTo(g); },
      box: 'width: 100%; border: 0; font: inherit; text-align: left; aspect-ratio: 2 / 1; padding: 28px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between; '
        + (on ? 'background: var(--acc); color: var(--bg)' : 'background: var(--bg); color: var(--ink)'),
      label: 'font-size: 14px; transition: color .3s; color: ' + (on ? 'var(--acc-soft-2)' : 'var(--mute)') }; };
    tt.tiles = { a: tile(0), b: tile(1) };
    const o = this.state.open;
    return { ...tt, items: N.map(([id, k, title, meta, body], i) => ({ id, k, title, meta, body, isOpen: o === i, open: o === i ? 'true' : 'false',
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
