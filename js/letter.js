// 네모 레터 페이지 전용
{
const POSTS = [
  { id: 'p-stage', no: '04', cat: '공부법', date: '2026.11', mins: 3, title: '학년이 아니라 단계로 배우는 이유',
    excerpt: '같은 중2라도 서 있는 자리는 다릅니다. 네모과학이 학년 대신 단계로 반을 나누는 이유를 적어 봅니다.',
    body: ['학년은 나이를 알려 줄 뿐, 아이가 과학의 어디까지 와 있는지는 알려 주지 않습니다. 같은 중2 교실에도 개념이 탄탄한 아이와 용어부터 다시 잡아야 하는 아이가 함께 앉아 있습니다.',
      '## 단계는 아이의 현재 위치입니다',
      '네모과학은 무학년제로 운영합니다. 중등과학, 통합과학, 수능 과탐Ⅰ의 세 단계 가운데 지금 아이가 있는 단계에서 시작합니다. 앞 단계가 단단해야 다음 단계가 쉬워지기 때문입니다.',
      '## 빨리 가는 것보다 끊기지 않는 것',
      '단계로 배우면 진도가 학교 일정에 끌려다니지 않습니다. 잘하는 아이는 앞으로 나아가고, 흔들리는 아이는 그 자리를 다시 다집니다. 목표는 수능 과학을 초·중등 시기에 끊김 없이 마무리하는 것입니다.'] },
  { id: 'p-2028', no: '03', cat: '입시', date: '2026.10', mins: 4, title: '2028 수능부터, 과학은 통합과학입니다',
    excerpt: '선택과목이 사라지고 모든 학생이 같은 과학 시험을 봅니다. 지금 무엇을 준비해야 하는지 정리했습니다.',
    body: ['2028학년도 대입 개편으로 수능 과학탐구의 선택과목이 없어집니다. 모든 학생이 통합과학으로 시험을 봅니다.',
      '## 무엇이 달라지나',
      '물리·화학·생명과학·지구과학 가운데 골라 보던 방식에서, 네 영역을 하나로 묶은 통합과학을 모두가 치르는 방식으로 바뀝니다. 특정 과목만 깊게 하는 전략은 더 이상 통하지 않습니다.',
      '## 그래서 순서가 더 중요합니다',
      '통합과학은 중등과학의 개념 위에 세워집니다. 중등과학 → 통합과학 → 과탐Ⅰ 순서로 단계를 밟아 두면, 바뀐 시험에서도 흔들리지 않습니다.',
      '[세부 일정과 출제 범위는 교육부 발표 기준으로 상담 때 다시 안내드립니다.]'] },
  { id: 'p-board', no: '02', cat: '공부법', date: '2026.09', mins: 3, title: '칠판과 노트, 손으로 하는 과학',
    excerpt: '화면 대신 칠판으로 설명하고, 학생은 손으로 정리합니다. 왜 아직도 칠판인지 이야기합니다.',
    body: ['네모과학 수업에는 화면이 거의 등장하지 않습니다. 원장이 칠판에 개념이 이어지는 흐름을 직접 쓰고, 학생은 그 흐름을 자기 손으로 노트에 옮깁니다.',
      '## 쓰는 속도가 이해의 속도입니다',
      '화면은 빠르게 넘어가지만, 칠판은 생각하는 속도로 쓰입니다. 개념 사이의 연결이 한 장 위에 남기 때문에 아이가 어디서 막혔는지도 같은 자리에서 다시 짚을 수 있습니다.',
      '## 노트는 아이의 두 번째 교과서',
      '설명을 자기 손으로 정리한 노트는 시험 기간에 가장 먼저 펼치는 책이 됩니다. 숙지와 질의응답도 이 노트를 바탕으로 진행합니다.'] },
  { id: 'p-question', no: '01', cat: '공부법', date: '2026.08', mins: 2, title: '질문을 잘하는 아이가 오래 갑니다',
    excerpt: '모르는 부분을 그 자리에서 묻는 습관. 숙지와 질의응답 시간을 따로 두는 이유입니다.',
    body: ['과학은 모르는 부분을 넘기면 다음 단원에서 반드시 다시 만납니다. 그래서 수업 안에 숙지와 질의응답 시간을 따로 둡니다.',
      '## 설명할 수 있어야 아는 것',
      '배운 내용을 외우고, 스스로 설명해 보고, 막히는 곳을 묻습니다. 질문이 구체적일수록 아이가 무엇을 알고 무엇을 모르는지 분명해집니다.',
      '## 작은 반이어야 가능한 일',
      '모두의 질문을 받으려면 한 반이 너무 커서는 안 됩니다. 한 명 한 명의 노트와 질문이 보이는 인원으로 수업합니다.'] },
  { id: 'p-news', no: '00', cat: '학원 소식', date: '[날짜]', mins: 1, title: '[학원 소식 — 학원 확인 후 작성]',
    excerpt: '[방학 특강, 상담 일정 등 학원 소식이 이곳에 올라옵니다.]',
    body: ['[내용 — 학원 확인 후 작성]'] }
];
const CATS = ['전체', '공부법', '입시', '학원 소식'];
const catStyle = (c) => 'display: inline-flex; align-items: center; height: 26px; padding: 0 10px; font-size: 13px; font-weight: 800; ' + (c === '입시' ? 'background: var(--ink); color: var(--bg)' : c === '학원 소식' ? 'background: var(--panel-2); color: var(--ink)' : 'background: var(--acc-soft-3); color: var(--acc)');
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { cat: '전체', post: null, email: '', sub: 'idle', emailErr: '', nlAgree: false }; }
  componentDidMount() {
    this._hash = () => { const h = location.hash.slice(1); const hit = POSTS.find((x) => x.id === h); this.setState({ post: hit ? h : null }); };
    window.addEventListener('hashchange', this._hash);
    this._hash();
    if (location.hash === '#subscribe') setTimeout(() => { const el = document.getElementById('subscribe'); if (el) el.scrollIntoView(); }, 50);
  }
  componentWillUnmount() { window.removeEventListener('hashchange', this._hash); }
  renderVals() {
    const s = this.state;
    const open = (id) => () => { location.hash = id; window.scrollTo(0, 0); };
    const card = (p) => ({ ...p, catStyle: catStyle(p.cat), open: open(p.id) });
    const list = POSTS.filter((p) => s.cat === '전체' || p.cat === s.cat);
    const cats = CATS.map((c) => ({ label: c, on: s.cat === c ? 'true' : 'false', count: c === '전체' ? POSTS.length : POSTS.filter((p) => p.cat === c).length,
      pick: () => this.setState({ cat: c }),
      style: 'min-height: 42px; display: inline-flex; align-items: center; gap: 8px; padding: 0 16px; font: inherit; font-size: 15px; cursor: pointer; transition: background .2s, color .2s; ' + (s.cat === c ? 'background: var(--ink); color: var(--bg); font-weight: 700; border: 1px solid var(--ink)' : 'background: var(--bg); color: var(--ink); border: 1px solid var(--line-3)'),
      countStyle: 'font-size: 12px; font-weight: 700; ' + (s.cat === c ? 'color: var(--acc-bright)' : 'color: var(--mute-3)') }));
    const i = POSTS.findIndex((p) => p.id === s.post);
    const post = i >= 0 ? card(POSTS[i]) : card(POSTS[0]);
    const blocks = post.body.map((t) => t.startsWith('## ')
      ? { text: t.slice(3), style: 'margin-top: 14px; font-size: 22px; font-weight: 800; letter-spacing: -0.03em; line-height: 1.4; color: var(--ink)' }
      : { text: t, style: 'font-size: 17px; line-height: 1.85; color: ' + (t.startsWith('[') ? 'var(--mute-3)' : 'var(--ink-2)') });
    const nav = [];
    if (i > 0) nav.push({ dir: '← 다음 글', title: POSTS[i - 1].title, open: open(POSTS[i - 1].id) });
    if (i >= 0 && i < POSTS.length - 1) nav.push({ dir: '이전 글 →', title: POSTS[i + 1].title, open: open(POSTS[i + 1].id) });
    const subscribe = () => {
      if (this.state.sub !== 'idle') return;
      const e = (this.state.email || '').trim();
      const err = !e ? '이메일을 입력해 주세요.' : !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e) ? '이메일 형식을 확인해 주세요. 예: parent@example.com' : '';
      const err2 = err || (this.state.nlAgree ? '' : '이메일 수집·이용에 동의해 주세요.');
      if (err2) { this.setState({ emailErr: err2 }); return; }
      this.setState({ sub: 'sending', emailErr: '' });
      setTimeout(() => this.setState({ sub: 'done' }), 1000);
    };
    const field = 'min-height: 52px; min-width: 0; box-sizing: border-box; padding: 0 16px; background: var(--bg); color: var(--ink); font-size: 16px; border: 2px solid ' + (s.emailErr ? 'var(--error-light)' : 'var(--bg)');
    return {
      isList: i < 0, isPost: i >= 0, cats,
      feat: list.slice(0, 1).map(card), rest: list.slice(1).map(card),
      post, blocks, nav,
      back: () => { history.pushState('', document.title, location.pathname + location.search); this.setState({ post: null }); window.scrollTo(0, 0); },
      email: s.email, onEmail: (e) => this.setState({ email: e.target.value, emailErr: '' }), emailStyle: field,
      emailErr: !!s.emailErr, emailErrText: s.emailErr,
      nlAgree: s.nlAgree, onNlAgree: (e) => this.setState({ nlAgree: e.target.checked, emailErr: '' }),
      subscribe, subLabel: s.sub === 'sending' ? '신청 중…' : '구독하기',
      subDone: s.sub === 'done', subOpen: s.sub !== 'done',
      subDoneText: (s.email || '').trim() + ' 주소로 다음 호부터 보내드립니다.',
      subReset: () => this.setState({ sub: 'idle', email: '' })
    };
  }
}
window.Component = Component;
}
