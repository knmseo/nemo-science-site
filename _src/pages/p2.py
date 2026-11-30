from mk import *
TABJS = '''const tabStyle = (on) => 'min-height: 48px; padding: 0 20px; border: 0; font: inherit; font-size: 15px; cursor: pointer; ' + (on ? 'background: #111418; color: #FFFFFF; font-weight: 700' : 'background: transparent; color: #5D646E');
    const track = (idx) => 'display: flex; gap: 48px; transition: transform .5s cubic-bezier(.2,.7,.2,1); transform: translateX(calc(' + (-idx * 100) + '% - ' + (idx * 48) + 'px))';'''

# ---------- CURRICULUM ----------
CUR = NAV('curriculum') + HEADER('커리큘럼', '학년이 아니라 단계로 배웁니다', '무학년제로 운영합니다. 학년과 상관없이 지금 단계부터 시작해, 수능 과학을 초·중등 시기에 마무리하는 것이 목표입니다.') + '''
<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 72px 32px; display: flex; flex-direction: column; gap: 32px">
<div role="tablist" aria-label="단계 선택" style="display: flex; flex-wrap: wrap; border: 1px solid #111418; align-self: flex-start">
<sc-for list="{{ tabs }}" as="t" hint-placeholder-count="3"><button type="button" role="tab" aria-selected="{{ t.on }}" onClick="{{ t.pick }}" style="{{ t.style }}">{{ t.label }}</button></sc-for>
</div>
<div style="overflow: hidden"><div style="{{ trackStyle }}">
<sc-for list="{{ stages }}" as="s" hint-placeholder-count="3">
<div aria-hidden="{{ s.hidden }}" style="flex: 0 0 100%; min-width: 0; box-sizing: border-box; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 1px; background: #111418; border: 1px solid #111418">
<div style="{{ s.hero }}">
<span class="num" style="font-size: 15px; font-weight: 700; opacity: 0.8">STEP {{ s.n }}</span>
<strong style="font-size: clamp(40px, 5vw, 64px); font-weight: 800; letter-spacing: -0.05em; line-height: 1">{{ s.title }}</strong>
<span style="font-size: 16px; line-height: 1.6; opacity: 0.85">{{ s.lead }}</span>
</div>
<div style="background: #FFFFFF; padding: 36px; display: flex; flex-direction: column; gap: 20px">
<span style="font-size: 14px; font-weight: 700; color: #5D646E">이 단계에서 다루는 것</span>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">
<sc-for list="{{ s.topics }}" as="tp" hint-placeholder-count="4"><span style="aspect-ratio: 2 / 1; background: #F4F5F7; display: flex; align-items: flex-end; padding: 14px; box-sizing: border-box; font-size: 16px; font-weight: 700">{{ tp }}</span></sc-for>
</div>
<span style="font-size: 15px; line-height: 1.6; color: #5D646E">{{ s.who }}</span>
</div>
</div>
</sc-for>
</div></div>
</section>
<section style="background: #F4F5F7">
<div style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 88px 32px; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 48px; align-items: center">
<h2 style="font-size: clamp(28px, 3.4vw, 40px); font-weight: 800; line-height: 1.2">2028 수능부터,<br>과학은 통합과학입니다</h2>
<p style="font-size: 17px; line-height: 1.75; color: #5D646E">2028학년도 대입 개편으로 수능 과학탐구 선택과목이 없어지고, 모든 학생이 통합과학으로 시험을 봅니다. 중등과학 → 통합과학 → 과탐Ⅰ 순서로 단계를 밟는 것이 더 중요해졌습니다.</p>
</div>
</section>
<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 88px 32px; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 24px">
<h2 style="font-size: 28px; font-weight: 800">우리 아이는 어느 단계일까요?</h2>
<a href="NmApply.dc.html" style="background: #0B7A55; color: #FFFFFF; font-weight: 700; padding: 18px 28px">단계 상담 신청 →</a>
</section>
''' + FOOT
CURJS = '''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { i: 0 }; }
  renderVals() {
    ''' + TABJS + '''
    const S = [
      { n: '01', title: '중등과학', lead: '과학의 언어를 익히는 단계. 개념과 용어를 정확히 다집니다.', topics: ['물질과 에너지', '생명과 지구', '실험과 탐구', '개념 노트'], who: '초등 고학년부터 시작할 수 있습니다.', bg: '#FFFFFF', fg: '#111418' },
      { n: '02', title: '통합과학', lead: '물리·화학·생명·지구를 하나의 흐름으로 엮습니다. 2028 수능 과학의 핵심입니다.', topics: ['물질과 규칙성', '시스템과 상호작용', '변화와 다양성', '환경과 에너지'], who: '중등과학을 마친 학생이 이어서 배웁니다.', bg: '#111418', fg: '#FFFFFF' },
      { n: '03', title: '수능 과탐Ⅰ', lead: '물리학Ⅰ·화학Ⅰ·생명과학Ⅰ·지구과학Ⅰ로 수능 과학을 마무리합니다.', topics: ['물리학Ⅰ', '화학Ⅰ', '생명과학Ⅰ', '지구과학Ⅰ'], who: '통합과학까지 마친 학생의 마지막 단계입니다.', bg: '#0B7A55', fg: '#FFFFFF' }
    ];
    const i = this.state.i;
    return {
      tabs: S.map((s, k) => ({ label: s.n + ' ' + s.title, on: i === k ? 'true' : 'false', style: tabStyle(i === k), pick: () => this.setState({ i: k }) })),
      trackStyle: track(i),
      stages: S.map((s, k) => ({ ...s, hidden: i === k ? 'false' : 'true', hero: 'background: ' + s.bg + '; color: ' + s.fg + '; padding: 36px; min-height: 420px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between; gap: 16px' }))
    };
  }
}'''
build('NmCurriculum','커리큘럼 · 네모과학',1440,2000,CUR,CURJS)

# ---------- CLASS ----------
CLS = NAV('class') + HEADER('수업 방식', '칠판, 노트, 숙지, 질문', '화면 대신 칠판으로 설명하고, 학생은 손으로 정리합니다. 이해할 때까지 묻고 답합니다.') + '''
<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 72px 32px">
<ol class="stagger" style="list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1px; background: #111418; border: 1px solid #111418">
<sc-for list="{{ steps }}" as="s" hint-placeholder-count="4">
<li style="aspect-ratio: 1 / 1; background: #FFFFFF; padding: 28px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between">
<span class="num" style="width: 44px; height: 44px; background: {{ s.c }}; color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-weight: 800">{{ s.n }}</span>
<span style="display: flex; flex-direction: column; gap: 10px"><strong style="font-size: 26px; font-weight: 800; letter-spacing: -0.03em">{{ s.title }}</strong><span style="font-size: 15px; line-height: 1.6; color: #5D646E">{{ s.body }}</span></span>
</li>
</sc-for>
</ol>
</section>
<section style="background: #F4F5F7">
<div style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 88px 32px; display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 56px; align-items: center">
<div style="display: flex; flex-direction: column; gap: 16px"><h2 style="font-size: clamp(28px, 3.4vw, 40px); font-weight: 800; line-height: 1.2">한 반에 한 줄,<br>모두가 보이는 인원</h2><p style="font-size: 17px; line-height: 1.75; color: #5D646E">일반반은 최대 8명. 입시 컨설팅을 함께 하는 고등부는 최대 3명입니다. 칸 하나가 학생 한 명입니다.</p>
<div role="group" aria-label="반 선택" style="display: flex; border: 1px solid #111418; align-self: flex-start; margin-top: 8px"><sc-for list="{{ sizeTabs }}" as="t" hint-placeholder-count="2"><button type="button" aria-pressed="{{ t.on }}" onClick="{{ t.pick }}" style="{{ t.style }}">{{ t.label }}</button></sc-for></div></div>
<div style="display: flex; flex-direction: column; gap: 16px">
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px; max-width: 440px">
<sc-for list="{{ seats }}" as="c" hint-placeholder-count="8"><span style="{{ c.style }}"></span></sc-for>
</div>
<span class="num" style="font-size: 15px; font-weight: 700">{{ seatLabel }}</span>
</div>
</div>
</section>
<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 88px 32px"><div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1px; background: #111418; border: 1px solid #111418">
<div style="background: #FFFFFF; padding: 32px; display: flex; flex-direction: column; gap: 10px"><strong style="font-size: 20px; font-weight: 800">무학년제</strong><p style="font-size: 15px; line-height: 1.65; color: #5D646E">학년이 아니라 현재 단계에 맞춰 반을 정합니다.</p></div>
<div style="background: #FFFFFF; padding: 32px; display: flex; flex-direction: column; gap: 10px"><strong style="font-size: 20px; font-weight: 800">태도와 동기</strong><p style="font-size: 15px; line-height: 1.65; color: #5D646E">공부 자세, 동기부여, 인성까지 함께 지도합니다.</p></div>
<div style="background: #FFFFFF; padding: 32px; display: flex; flex-direction: column; gap: 10px"><strong style="font-size: 20px; font-weight: 800">오래 함께</strong><p style="font-size: 15px; line-height: 1.65; color: #5D646E">재원생은 보통 3~5년을 함께합니다.</p></div>
</div></section>
''' + FOOT
CLSJS = '''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { size: 8 }; }
  renderVals() {
    const steps = [['01', '칠판 수업', '원장이 칠판에 직접 쓰며 개념의 흐름을 설명합니다.', '#111418'], ['02', '노트 필기', '설명을 자기 손으로 정리하며 구조를 잡습니다.', '#111418'], ['03', '숙지', '정리한 내용을 외우고 스스로 설명할 수 있게 만듭니다.', '#111418'], ['04', '질의응답', '모르는 부분은 그 자리에서 묻고 끝까지 해결합니다.', '#0B7A55']].map(([n, title, body, c]) => ({ n, title, body, c }));
    const n = this.state.size;
    const seats = Array.from({ length: 8 }, (_, i) => ({ style: 'aspect-ratio: 1 / 1; transition: background .3s, transform .3s; transition-delay: ' + (i * 0.03) + 's; ' + (i < n ? 'background: ' + (n === 3 ? '#0B7A55' : '#111418') + '; transform: scale(1)' : 'background: transparent; outline: 1px dashed #B8BEC6; outline-offset: -1px; transform: scale(0.9)') }));
    const st = (on) => 'min-height: 44px; padding: 0 18px; border: 0; font: inherit; font-size: 15px; cursor: pointer; ' + (on ? 'background: #111418; color: #FFFFFF; font-weight: 700' : 'background: #FFFFFF; color: #5D646E');
    return { steps, seats, seatLabel: n === 8 ? '일반반 · 최대 8명' : '고등부 입시반 · 최대 3명', sizeTabs: [[8, '일반반'], [3, '고등부 입시반']].map(([v, label]) => ({ label, on: n === v ? 'true' : 'false', style: st(n === v), pick: () => this.setState({ size: v }) })) };
  }
}'''
build('NmClass','수업 방식 · 네모과학',1440,2000,CLS,CLSJS)
