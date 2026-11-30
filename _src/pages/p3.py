from mk import *
CHEV = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#111418" stroke-width="2" stroke-linecap="square" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'
def ACC(listname):
    return '''<div style="border-top: 1px solid #111418">
<sc-for list="{{ LIST }}" as="n" hint-placeholder-count="5">
<div style="border-bottom: 1px solid #E3E6EA">
<button type="button" onClick="{{ n.toggle }}" aria-expanded="{{ n.open }}" style="width: 100%; min-height: 76px; display: grid; grid-template-columns: 56px minmax(0, 1fr) auto 28px; align-items: center; gap: 16px; padding: 18px 0; border: 0; background: none; font: inherit; color: #111418; text-align: left; cursor: pointer">
<span style="{{ n.boxStyle }}">{{ n.k }}</span>
<span style="font-size: 19px; font-weight: 700; letter-spacing: -0.02em">{{ n.title }}</span>
<span style="font-size: 14px; color: #5D646E">{{ n.meta }}</span>
<span style="{{ n.icon }}">''' .replace('LIST', listname) + CHEV + '''</span>
</button>
<sc-if value="{{ n.isOpen }}" hint-placeholder-val="{{ false }}">
<div style="padding: 0 0 28px 72px; font-size: 16px; line-height: 1.75; color: #3B4047; white-space: pre-line; animation: drop .35s cubic-bezier(.2,.7,.2,1) both">{{ n.body }}</div>
</sc-if>
</div>
</sc-for>
</div>'''
ACCJS = lambda data, key: '''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { open: 0 }; }
  renderVals() {
    const N = ''' + data + ''';
    const o = this.state.open;
    return { ''' + key + ''': N.map(([k, title, meta, body], i) => ({ k, title, meta, body, isOpen: o === i, open: o === i ? 'true' : 'false',
      toggle: () => this.setState({ open: this.state.open === i ? -1 : i }),
      boxStyle: 'width: 40px; height: 40px; display: flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 800; transition: background .25s, color .25s; ' + (o === i ? 'background: #0B7A55; color: #FFFFFF' : 'background: #F4F5F7; color: #111418'),
      icon: 'display: flex; justify-content: center; transition: transform .3s cubic-bezier(.2,.7,.2,1); transform: rotate(' + (o === i ? 45 : 0) + 'deg)' })) };
  }
}'''
# ---------- HIGH ----------
HIGH = NAV('high') + HEADER('고등부 · 입시', '과학 수업에서 대학 진학까지', '고등부는 내신과 수능, 그리고 입시 컨설팅을 함께 봅니다. 재원생의 대학 진학이 목표입니다.') + '''
<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 72px 32px; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 56px; align-items: start">
<div style="display: flex; flex-direction: column; gap: 1px; background: #111418; border: 1px solid #111418">
<div style="background: #0B7A55; color: #FFFFFF; aspect-ratio: 2 / 1; padding: 28px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between"><span style="font-size: 14px; color: #CFEBDF">신규 원생</span><strong style="font-size: 32px; font-weight: 800; letter-spacing: -0.04em">초등 고학년 – 고1</strong></div>
<div style="background: #FFFFFF; aspect-ratio: 2 / 1; padding: 28px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between"><span style="font-size: 14px; color: #5D646E">고2 · 고3</span><strong style="font-size: 26px; font-weight: 800; letter-spacing: -0.04em; line-height: 1.3">선별된 재원생 대상<br>수능 집중 컨설팅</strong></div>
</div>
<div>''' + ACC('items') + '''</div>
</section>
<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 0 32px 88px">
<div style="background: #111418; color: #FFFFFF; padding: 48px; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 24px">
<h2 style="font-size: 28px; font-weight: 800">고1까지 신규 등록할 수 있습니다</h2>
<a href="NmApply.dc.html" style="background: #0B7A55; color: #FFFFFF; font-weight: 700; padding: 18px 28px">상담 신청 →</a>
</div>
</section>
''' + FOOT
HIGHJS = ACCJS('''[
      ['01', '내신반', '고등부', '학교별 내신 대비 수업입니다.\\n[반 구성과 시간 — 학원 확인 후 작성]'],
      ['02', '팀별 수업', '고등부', '비슷한 단계의 학생끼리 팀을 꾸려 진행합니다.\\n[팀 구성 기준 — 학원 확인 후 작성]'],
      ['03', '영재원 · 영재고 대비', '테마 수업', '영재원·영재고를 준비하는 학생을 위한 테마 수업입니다.'],
      ['04', '수능 집중 컨설팅', '고2 · 고3', '선별된 재원생을 대상으로 수능 과학을 집중 관리합니다.'],
      ['05', '입시 컨설팅', '재원생', '수시와 정시를 아우르는 입시 컨설팅을 함께 제공합니다.']
    ]''', 'items')
build('NmHigh','고등부 · 입시 · 네모과학',1440,1700,HIGH,HIGHJS)

# ---------- ABOUT ----------
ABOUT = NAV('about') + '''
<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 56px 32px 88px"><div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 1px; background: #111418; border: 1px solid #111418">
<div style="aspect-ratio: 1 / 1; overflow: hidden; background: #DDE2E0"><img src="''' + IMG + '''" alt="주광호 원장" style="width: 100%; height: 100%; object-fit: cover; object-position: 62% 50%; display: block"></div>
<div style="background: #FFFFFF; padding: 48px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between; gap: 32px">
<div style="display: flex; flex-direction: column; gap: 16px"><span style="display: inline-flex; align-items: center; gap: 10px; font-size: 14px; font-weight: 700; color: #0B7A55">''' + SQ() + '''원장 소개</span>
<h1 style="font-size: clamp(40px, 5vw, 60px); line-height: 1.1; font-weight: 800; letter-spacing: -0.045em">주광호</h1>
<p style="font-size: 18px; line-height: 1.75; color: #3B4047">과학만 가르치는 강사가 아니라, 아이와 부모와 신뢰를 쌓고 아이의 마음까지 보듬는 선생님이 되고 싶어 네모과학을 열었습니다.</p></div>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">
<div style="aspect-ratio: 1 / 1; background: #F4F5F7; padding: 20px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between"><span style="font-size: 14px; color: #5D646E">과학 강의</span><strong class="num" style="font-size: 44px; font-weight: 800; letter-spacing: -0.05em">30년+</strong></div>
<div style="aspect-ratio: 1 / 1; background: #0B7A55; color: #FFFFFF; padding: 20px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between"><span style="font-size: 14px; color: #CFEBDF">네모과학 개원</span><strong class="num" style="font-size: 44px; font-weight: 800; letter-spacing: -0.05em">2010</strong></div>
</div>
</div>
</div></section>
<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 0 32px 88px; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 48px">
<h2 style="font-size: clamp(28px, 3.4vw, 40px); font-weight: 800">걸어온 길</h2>
<ol class="stagger" style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column">
<sc-for list="{{ timeline }}" as="t" hint-placeholder-count="5"><li style="display: grid; grid-template-columns: 24px 120px minmax(0, 1fr); gap: 16px; align-items: baseline; padding: 20px 0; border-top: 1px solid #E3E6EA"><span style="{{ t.dot }}"></span><span class="num" style="font-size: 15px; font-weight: 700">{{ t.year }}</span><span style="font-size: 16px; line-height: 1.6">{{ t.text }}</span></li></sc-for>
</ol>
</section>
<section style="background: #F4F5F7">
<div style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 88px 32px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 16px">
<span aria-hidden="true" style="width: 48px; height: 48px; border: 4px solid #111418; box-sizing: border-box; position: relative"><span style="position: absolute; right: 5px; bottom: 5px; width: 12px; height: 12px; background: #0B7A55"></span></span>
<h2 style="font-size: clamp(28px, 3.4vw, 40px); font-weight: 800">서당 같은 학원</h2>
<p style="font-size: 17px; line-height: 1.75; color: #5D646E; max-width: 560px">아이들이 힘들지 않게, 아픈 곳까지 감싸 안으며 함께 크는 곳. 네모과학의 모토입니다.</p>
</div>
</section>
''' + FOOT
ABOUTJS = '''class Component extends DCLogic {
  renderVals() {
    const T = [['2003', '미래탐구에서 통합과학 강의. 수능 초창기 재수종합반을 가르친 통합과학 1세대'], ['—', '대성학원 · 종로학원 강의'], ['2005–2006', '서울대 · 연세대 부설 영재원에 다수 학생 진학 지도'], ['2010', '대치동에 주광호샘의 네모과학 개원'], ['[확인 필요]', '충북혁신도시 네모학원 (수학 · 과학 · 국어)']];
    return { timeline: T.map(([year, text], i) => ({ year, text, dot: 'width: 12px; height: 12px; ' + (i === 3 ? 'background: #0B7A55' : 'background: #111418') })) };
  }
}'''
build('NmAbout','원장 소개 · 네모과학',1440,2000,ABOUT,ABOUTJS)

# ---------- NOTICE ----------
NOT = NAV('notice') + HEADER('공지', '학원 소식', '상담 일정, 특강, 시험 대비 일정을 알려드립니다.') + '''
<section style="max-width: 960px; margin: 0 auto; box-sizing: border-box; padding: 56px 32px 104px">''' + ACC('items') + '''</section>
''' + FOOT
NOTJS = ACCJS('''[
      ['상담', '[신규 원생 상담 일정]', '—', '[내용 — 학원 확인 후 작성]'],
      ['특강', '[방학 특강 안내]', '—', '[내용 — 학원 확인 후 작성]'],
      ['시험', '[고등부 내신 대비 일정]', '—', '[내용 — 학원 확인 후 작성]'],
      ['안내', '[휴원 일정]', '—', '[내용 — 학원 확인 후 작성]']
    ]''', 'items')
build('NmNotice','공지 · 네모과학',1440,1200,NOT,NOTJS)
