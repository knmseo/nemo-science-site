from mk import *
# ---------- LETTER (네모 레터: blog + newsletter) ----------
LOGO_SQ = lambda s, b, d: f'<span aria-hidden="true" style="width: {s}px; height: {s}px; border: {b}px solid #FFFFFF; box-sizing: border-box; position: relative; display: inline-block; flex-shrink: 0"><span style="position: absolute; right: {d}px; bottom: {d}px; width: {s//4}px; height: {s//4}px; background: #3FD39A"></span></span>'

SUB = '''<section id="subscribe" style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 0 32px 104px">
<div style="background: #111418; color: #FFFFFF; padding: 48px; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 32px; align-items: center">
<div style="display: flex; flex-direction: column; gap: 14px"><span style="display: inline-flex; align-items: center; gap: 10px; font-size: 14px; font-weight: 700; color: #3FD39A">''' + SQ(10, '#3FD39A') + '''뉴스레터</span>
<h2 style="font-size: clamp(26px, 3vw, 34px); font-weight: 800; line-height: 1.25">한 달에 한 번,<br>메일로 받아보세요</h2>
<p style="font-size: 16px; line-height: 1.7; color: #B5BCC6">새 글과 학원 소식을 모아 보내드립니다. 언제든 메일 하단에서 구독을 취소할 수 있습니다.</p></div>
<div>
<sc-if value="{{ subDone }}" hint-placeholder-val="{{ false }}">
<div style="background: #FFFFFF; color: #111418; padding: 28px; display: flex; flex-direction: column; gap: 10px; animation: pop .35s cubic-bezier(.2,.7,.2,1) backwards"><strong style="font-size: 20px; font-weight: 800">구독 신청이 접수됐어요</strong><span style="font-size: 15px; line-height: 1.6; color: #5D646E">{{ subDoneText }}</span><button type="button" onClick="{{ subReset }}" style="align-self: flex-start; margin-top: 6px; border: 0; background: none; padding: 0; font: inherit; font-size: 14px; color: #0B7A55; font-weight: 700; cursor: pointer">다른 주소로 신청 →</button></div>
</sc-if>
<sc-if value="{{ subOpen }}" hint-placeholder-val="{{ true }}">
<div style="display: flex; flex-direction: column; gap: 10px">
<label for="n-email" style="font-size: 14px; font-weight: 700; color: #FFFFFF">이메일</label>
<div style="display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 8px">
<input id="n-email" type="email" inputmode="email" autocomplete="email" maxlength="80" value="{{ email }}" onChange="{{ onEmail }}" placeholder="parent@example.com" style="{{ emailStyle }}">
<button type="button" onClick="{{ subscribe }}" style="min-height: 52px; padding: 0 22px; border: 0; background: #0B7A55; color: #FFFFFF; font: inherit; font-size: 16px; font-weight: 800; cursor: pointer">{{ subLabel }}</button>
</div>
<sc-if value="{{ emailErr }}" hint-placeholder-val="{{ false }}"><span role="alert" style="font-size: 14px; color: #FF9A8F">{{ emailErrText }}</span></sc-if>
<span style="font-size: 13px; color: #8A929D">구독 신청 시 이메일 주소를 뉴스레터 발송에만 사용합니다.</span>
</div>
</sc-if>
</div>
</div>
</section>'''

LIST = '''<sc-if value="{{ isList }}" hint-placeholder-val="{{ true }}">
''' + HEADER('네모 레터', '원장이 쓰는 과학 공부 이야기', '단계별 공부법, 수능·입시 변화, 학원 소식을 정리합니다.') + '''
<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 40px 32px 0; display: flex; flex-wrap: wrap; align-items: center; gap: 8px" aria-label="글 분류">
<sc-for list="{{ cats }}" as="c" hint-placeholder-count="4"><button type="button" aria-pressed="{{ c.on }}" onClick="{{ c.pick }}" style="{{ c.style }}">{{ c.label }}<span class="num" style="{{ c.countStyle }}">{{ c.count }}</span></button></sc-for>
</section>
<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 20px 32px 56px; display: flex; flex-direction: column; gap: 12px">
<sc-for list="{{ feat }}" as="f" hint-placeholder-count="1">
<button type="button" onClick="{{ f.open }}" class="nm-feat" style="width: 100%; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); padding: 0; border: 1px solid #111418; background: #FFFFFF; font: inherit; color: #111418; text-align: left; cursor: pointer">
<span style="background: #111418; color: #FFFFFF; min-height: 300px; padding: 32px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between">
<span style="display: flex; justify-content: space-between; align-items: center; font-size: 14px; font-weight: 700; color: #B5BCC6"><span>NEMO LETTER</span>''' + LOGO_SQ(40, 4, 4) + '''</span>
<span class="num" style="font-family: 'Black Han Sans', sans-serif; font-size: clamp(72px, 9vw, 112px); line-height: 0.9; letter-spacing: -0.02em">No.{{ f.no }}</span>
</span>
<span style="padding: 36px; box-sizing: border-box; display: flex; flex-direction: column; gap: 14px; justify-content: center">
<span style="display: flex; align-items: center; gap: 10px; font-size: 14px"><span style="{{ f.catStyle }}">{{ f.cat }}</span><span class="num" style="color: #5D646E">{{ f.date }}</span></span>
<strong style="font-size: clamp(26px, 2.8vw, 34px); font-weight: 800; letter-spacing: -0.035em; line-height: 1.25">{{ f.title }}</strong>
<span style="font-size: 16px; line-height: 1.7; color: #5D646E">{{ f.excerpt }}</span>
<span style="margin-top: 8px; font-size: 15px; font-weight: 800; color: #0B7A55">읽기 · {{ f.mins }}분 →</span>
</span>
</button>
</sc-for>
<div class="stagger" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 12px">
<sc-for list="{{ rest }}" as="p" hint-placeholder-count="3">
<button type="button" onClick="{{ p.open }}" style="min-height: 280px; padding: 28px; box-sizing: border-box; border: 1px solid #111418; background: #FFFFFF; font: inherit; color: #111418; text-align: left; cursor: pointer; display: flex; flex-direction: column; gap: 12px">
<span style="display: flex; align-items: center; justify-content: space-between; gap: 10px; font-size: 13px"><span style="{{ p.catStyle }}">{{ p.cat }}</span><span class="num" style="color: #5D646E">No.{{ p.no }} · {{ p.date }}</span></span>
<strong style="font-size: 21px; font-weight: 800; letter-spacing: -0.03em; line-height: 1.35">{{ p.title }}</strong>
<span style="font-size: 15px; line-height: 1.65; color: #5D646E">{{ p.excerpt }}</span>
<span style="margin-top: auto; font-size: 14px; font-weight: 800; color: #0B7A55">읽기 · {{ p.mins }}분 →</span>
</button>
</sc-for>
</div>
</section>
</sc-if>
'''

POST = '''<sc-if value="{{ isPost }}" hint-placeholder-val="{{ false }}">
<article style="max-width: 760px; margin: 0 auto; box-sizing: border-box; padding: 40px 32px 72px; display: flex; flex-direction: column; gap: 22px">
<button type="button" onClick="{{ back }}" style="align-self: flex-start; border: 0; background: none; padding: 8px 0; font: inherit; font-size: 15px; font-weight: 700; color: #5D646E; cursor: pointer">← 네모 레터 목록</button>
<span style="display: flex; align-items: center; gap: 10px; font-size: 14px"><span style="{{ post.catStyle }}">{{ post.cat }}</span><span class="num" style="color: #5D646E">No.{{ post.no }} · {{ post.date }} · {{ post.mins }}분</span></span>
<h1 style="font-size: clamp(32px, 4.4vw, 48px); line-height: 1.2; font-weight: 800; letter-spacing: -0.045em">{{ post.title }}</h1>
<p style="font-size: 19px; line-height: 1.7; color: #3B4047; padding-bottom: 28px; border-bottom: 1px solid #111418">{{ post.excerpt }}</p>
<div style="display: flex; flex-direction: column; gap: 18px">
<sc-for list="{{ blocks }}" as="b" hint-placeholder-count="5"><p style="{{ b.style }}">{{ b.text }}</p></sc-for>
</div>
<div style="display: flex; align-items: center; gap: 14px; padding-top: 28px; border-top: 1px solid #E3E6EA"><span aria-hidden="true" style="width: 44px; height: 44px; background: #111418; display: flex; align-items: center; justify-content: center">''' + LOGO_SQ(24, 3, 2) + '''</span><span style="display: flex; flex-direction: column; gap: 2px"><strong style="font-size: 16px">주광호 원장</strong><span style="font-size: 14px; color: #5D646E">주광호샘의 네모과학</span></span></div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px; margin-top: 12px">
<sc-for list="{{ nav }}" as="n" hint-placeholder-count="2"><button type="button" onClick="{{ n.open }}" style="padding: 20px 22px; border: 1px solid #111418; background: #FFFFFF; font: inherit; color: #111418; text-align: left; cursor: pointer; display: flex; flex-direction: column; gap: 6px"><span style="font-size: 13px; color: #5D646E">{{ n.dir }}</span><strong style="font-size: 17px; line-height: 1.4; letter-spacing: -0.02em">{{ n.title }}</strong></button></sc-for>
</div>
</article>
</sc-if>
'''

LETTER = NAV('letter') + LIST + POST + SUB + '\n' + FOOT

LETTERJS = r'''const POSTS = [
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
const catStyle = (c) => 'display: inline-flex; align-items: center; height: 26px; padding: 0 10px; font-size: 13px; font-weight: 800; ' + (c === '입시' ? 'background: #111418; color: #FFFFFF' : c === '학원 소식' ? 'background: #F4F5F7; color: #111418' : 'background: #E3F3EC; color: #0B7A55');
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { cat: '전체', post: null, email: '', sub: 'idle', emailErr: '' }; }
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
      style: 'min-height: 42px; display: inline-flex; align-items: center; gap: 8px; padding: 0 16px; font: inherit; font-size: 15px; cursor: pointer; transition: background .2s, color .2s; ' + (s.cat === c ? 'background: #111418; color: #FFFFFF; font-weight: 700; border: 1px solid #111418' : 'background: #FFFFFF; color: #111418; border: 1px solid #C9CED5'),
      countStyle: 'font-size: 12px; font-weight: 700; ' + (s.cat === c ? 'color: #3FD39A' : 'color: #8A929D') }));
    const i = POSTS.findIndex((p) => p.id === s.post);
    const post = i >= 0 ? card(POSTS[i]) : card(POSTS[0]);
    const blocks = post.body.map((t) => t.startsWith('## ')
      ? { text: t.slice(3), style: 'margin-top: 14px; font-size: 22px; font-weight: 800; letter-spacing: -0.03em; line-height: 1.4; color: #111418' }
      : { text: t, style: 'font-size: 17px; line-height: 1.85; color: ' + (t.startsWith('[') ? '#8A929D' : '#2B3036') });
    const nav = [];
    if (i > 0) nav.push({ dir: '← 다음 글', title: POSTS[i - 1].title, open: open(POSTS[i - 1].id) });
    if (i >= 0 && i < POSTS.length - 1) nav.push({ dir: '이전 글 →', title: POSTS[i + 1].title, open: open(POSTS[i + 1].id) });
    const subscribe = () => {
      if (this.state.sub !== 'idle') return;
      const e = (this.state.email || '').trim();
      const err = !e ? '이메일을 입력해 주세요.' : !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e) ? '이메일 형식을 확인해 주세요. 예: parent@example.com' : '';
      if (err) { this.setState({ emailErr: err }); return; }
      this.setState({ sub: 'sending', emailErr: '' });
      setTimeout(() => this.setState({ sub: 'done' }), 1000);
    };
    const field = 'min-height: 52px; min-width: 0; box-sizing: border-box; padding: 0 16px; background: #FFFFFF; color: #111418; font-size: 16px; border: 2px solid ' + (s.emailErr ? '#FF9A8F' : '#FFFFFF');
    return {
      isList: i < 0, isPost: i >= 0, cats,
      feat: list.slice(0, 1).map(card), rest: list.slice(1).map(card),
      post, blocks, nav,
      back: () => { history.pushState('', document.title, location.pathname + location.search); this.setState({ post: null }); window.scrollTo(0, 0); },
      email: s.email, onEmail: (e) => this.setState({ email: e.target.value, emailErr: '' }), emailStyle: field,
      emailErr: !!s.emailErr, emailErrText: s.emailErr,
      subscribe, subLabel: s.sub === 'sending' ? '신청 중…' : '구독하기',
      subDone: s.sub === 'done', subOpen: s.sub !== 'done',
      subDoneText: (s.email || '').trim() + ' 주소로 다음 호부터 보내드립니다.',
      subReset: () => this.setState({ sub: 'idle', email: '' })
    };
  }
}'''
build('NmLetter', '네모 레터 · 네모과학', 1440, 2400, LETTER, LETTERJS)
