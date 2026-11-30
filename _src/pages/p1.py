from mk import *
NAVB = '''<header style="width: 100%; background: #FFFFFF; border-bottom: 1px solid #111418">
<div style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px">
<a href="NmHome.dc.html" style="display: flex; align-items: center; gap: 10px; color: #111418; font-weight: 800; font-size: 19px; letter-spacing: -0.03em"><span aria-hidden="true" style="width: 26px; height: 26px; border: 3px solid #111418; box-sizing: border-box; position: relative; display: inline-block"><span style="position: absolute; right: 3px; bottom: 3px; width: 8px; height: 8px; background: #0B7A55"></span></span>네모과학</a>
<nav style="display: flex; flex-wrap: wrap; align-items: center; gap: 4px; font-size: 15px">
<sc-for list="{{ links }}" as="l" hint-placeholder-count="6"><a href="{{ l.href }}" style="{{ l.style }}">{{ l.label }}</a></sc-for>
<a href="NmApply.dc.html" style="margin-left: 10px; background: #0B7A55; color: #FFFFFF; font-weight: 700; padding: 12px 20px">상담 신청</a>
</nav>
</div>
</header>'''
NAVJS = '''class Component extends DCLogic {
  renderVals() {
    const a = this.props.active ?? 'home';
    const L = [['home','홈','NmHome.dc.html'],['curriculum','커리큘럼','NmCurriculum.dc.html'],['class','수업 방식','NmClass.dc.html'],['high','고등부 · 입시','NmHigh.dc.html'],['about','원장 소개','NmAbout.dc.html'],['notice','공지','NmNotice.dc.html'],['letter','네모 레터','NmLetter.dc.html']];
    return { links: L.map(([k, label, href]) => ({ label, href, style: 'padding: 10px 12px; ' + (k === a ? 'color: #FFFFFF; font-weight: 700; background: #111418' : 'color: #5D646E') })) };
  }
}'''
build('NmNav','네모과학 — 내비게이션',1440,72,NAVB,NAVJS,{'active':{'editor':'enum','options':['home','curriculum','class','high','about','notice','letter','apply'],'default':'home'}})
FOOTB = '''<footer style="width: 100%; background: #111418; color: #9AA1AB; font-size: 14px">
<div style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 48px 32px; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 32px">
<div style="display: flex; flex-direction: column; gap: 10px"><span style="display: flex; align-items: center; gap: 10px; color: #FFFFFF; font-weight: 800; font-size: 17px"><span aria-hidden="true" style="width: 22px; height: 22px; border: 3px solid #FFFFFF; box-sizing: border-box; position: relative; display: inline-block"><span style="position: absolute; right: 2px; bottom: 2px; width: 6px; height: 6px; background: #3FD39A"></span></span>주광호샘의 네모과학</span><span>대치역 인근 청실종합상가</span></div>
<div style="display: flex; flex-direction: column; gap: 10px"><span style="color: #FFFFFF; font-weight: 700">상담 문의</span><span class="num">010-9577-7469</span></div>
<div style="display: flex; flex-wrap: wrap; gap: 16px; align-content: flex-start"><a href="NmCurriculum.dc.html" style="color: #C7CCD3">커리큘럼</a><a href="NmClass.dc.html" style="color: #C7CCD3">수업 방식</a><a href="NmHigh.dc.html" style="color: #C7CCD3">고등부 · 입시</a><a href="NmLetter.dc.html" style="color: #C7CCD3">네모 레터</a><a href="NmApply.dc.html" style="color: #C7CCD3">상담 신청</a><a href="NmHome.dc.html" style="color: #C7CCD3">개인정보처리방침</a></div>
</div>
</footer>'''
build('NmFooter','네모과학 — 푸터',1440,200,FOOTB,EMPTY_JS)

ARROW = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
HOME = '''
<section style="position: relative; z-index: 10; padding: 16px 12px 0; box-sizing: border-box; background: #F3F4F6">
<div style="max-width: 1376px; margin: 0 auto; display: flex; flex-direction: column; gap: 14px">
<div style="position: relative; z-index: 3">
<div class="shd"><div style="background: #FFFFFF; border: 1px solid #E3E6EA; border-radius: 18px; overflow: hidden">
<div style="display: flex; align-items: stretch; border-bottom: 1px solid #E3E6EA; height: 44px">
<a href="NmHome.dc.html" aria-label="네모과학 홈" style="width: 44px; border-right: 1px solid #E3E6EA; display: flex; align-items: center; justify-content: center"><span aria-hidden="true" style="width: 18px; height: 18px; border: 3px solid #111418; box-sizing: border-box; position: relative"><span style="position: absolute; right: 1px; bottom: 1px; width: 5px; height: 5px; background: #0B7A55"></span></span></a>
<span style="flex: 1; display: flex; align-items: center; padding: 0 16px; font-size: 16px; font-weight: 800; letter-spacing: -0.02em">주광호샘의 네모과학</span>
<a href="tel:01095777469" aria-label="전화 상담 010-9577-7469" style="width: 44px; height: 44px; border-left: 1px solid #E3E6EA; display: flex; align-items: center; justify-content: center; color: #111418"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/></svg></a><a href="NmAbout.dc.html" aria-label="위치 · 대치역 청실종합상가" style="width: 44px; height: 44px; border-left: 1px solid #E3E6EA; display: flex; align-items: center; justify-content: center; color: #111418"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><rect x="10" y="8" width="4" height="4"/></svg></a><a href="NmApply.dc.html" aria-label="상담 신청" style="width: 44px; height: 44px; border-left: 1px solid #E3E6EA; display: flex; align-items: center; justify-content: center; color: #111418"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg></a>
</div>
<nav aria-label="주 메뉴" style="display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); ">
<sc-for list="{{ tabs }}" as="t" hint-placeholder-count="6"><button type="button" aria-expanded="{{ t.open }}" onClick="{{ t.pick }}" style="{{ t.style }}">{{ t.label }}</button></sc-for>
</nav>
</div></div>
<sc-if value="{{ menuOpen }}" hint-placeholder-val="{{ false }}">
<div class="shd" data-nm-menu style="position: absolute; left: 0; right: 0; top: calc(100% + 8px); z-index: 5; animation: drop .25s cubic-bezier(.2,.7,.2,1) both"><div style="background: #FFFFFF; border: 1px solid #E3E6EA; border-radius: 16px; overflow: hidden; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
<div style="{{ menuCol }}">
<sc-for list="{{ menu }}" as="m" hint-placeholder-count="4"><a href="{{ m.href }}" style="display: flex; align-items: center; gap: 10px; padding: 9px 0; font-size: 14px; color: #111418"><span aria-hidden="true" style="width: 5px; height: 5px; background: #111418"></span>{{ m.label }}</a></sc-for>
</div>
</div></div>
</sc-if>
</div>
</div>
</section>

''' + '''
<section style="background: #F3F4F6; padding: 14px 12px 104px; box-sizing: border-box"><div style="max-width: 1376px; margin: 0 auto; display: flex; flex-direction: column; gap: 32px">
<div class="stagger" style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-auto-rows: 236px; gap: 12px">

<div class="shd" style="grid-column: 1 / span 4; grid-row: 1 / span 3; border-radius: 18px">
<div style="position: relative; height: 100%; border-radius: 18px; overflow: hidden; background: #2A2E2C; color: #FFFFFF">
<img src="__IMG__" alt="칠판 앞에서 수업하는 주광호 원장" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 60% 35%">
<div aria-hidden="true" style="position: absolute; inset: 0; background: linear-gradient(0deg, rgba(10,12,14,0.75) 0%, rgba(10,12,14,0.1) 55%, rgba(10,12,14,0.35) 100%)"></div>
<a href="NmNotice.dc.html" aria-label="공지사항" style="position: absolute; top: 20px; left: 20px; right: 20px; max-width: 640px; display: grid; grid-template-columns: auto minmax(0, 1fr) auto; align-items: center; height: 44px; border-radius: 12px; overflow: hidden; background: rgba(11,122,85,0.92); color: #FFFFFF">
<span style="height: 100%; display: flex; align-items: center; gap: 8px; padding: 0 14px; background: #111418; font-size: 13px; font-weight: 700"><span aria-hidden="true" style="width: 8px; height: 8px; border-radius: 2px; background: #3FD39A"></span>공지</span>
<span style="height: 44px; overflow: hidden; padding: 0 14px"><span style="{{ tickerStyle }}"><sc-for list="{{ notices }}" as="n" hint-placeholder-count="3"><span style="height: 44px; display: flex; align-items: center; font-size: 14px; font-weight: 500; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{ n.title }}</span></sc-for></span></span>
<span class="num" style="padding: 0 14px; font-size: 12px; opacity: 0.85">{{ tickerCount }} →</span>
</a>
<div style="position: absolute; left: 32px; right: 32px; bottom: 28px; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 24px">
<div style="display: flex; flex-direction: column; gap: 14px">
<span style="font-size: 14px; font-weight: 600; color: #D7DCD9">중등과학 → 통합과학 → 수능 과탐Ⅰ · 대치동 2010~</span>
<h1 style="margin: 0; font-family: 'Black Han Sans', 'Noto Sans KR', sans-serif; font-weight: 400; font-size: clamp(60px, 8.6vw, 132px); line-height: 0.92; letter-spacing: -0.01em; font-synthesis: none">네모 반듯한<br>과학 공부</h1>
</div>
<a href="NmApply.dc.html" style="display: flex; align-items: center; gap: 10px; background: #FFFFFF; color: #111418; font-weight: 800; font-size: 16px; padding: 16px 22px; border-radius: 12px">초등 고학년 – 고1 상담 신청 →</a>
</div>
</div>
</div>


<a class="shd" href="NmApply.dc.html" style="grid-column: 1 / span 4; grid-row: 4; background: #111418; color: #FFFFFF; border-radius: 18px; padding: 32px 36px; box-sizing: border-box; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px; overflow: hidden">
<span style="display: flex; flex-direction: column; gap: 10px"><span style="display: inline-flex; align-items: center; gap: 8px; font-size: 14px; font-weight: 700; color: #3FD39A"><span aria-hidden="true" style="width: 8px; height: 8px; border-radius: 2px; background: #3FD39A"></span>상담 신청 · 초등 고학년 – 고1</span><strong style="font-size: clamp(26px, 3vw, 40px); font-weight: 800; letter-spacing: -0.04em; line-height: 1.2">지금 단계부터 시작하세요.<br>원장이 직접 상담합니다.</strong></span>
<span style="display: flex; flex-wrap: wrap; gap: 10px; align-items: center"><span style="display: inline-flex; align-items: center; gap: 10px; background: #0B7A55; color: #FFFFFF; font-size: 18px; font-weight: 800; padding: 20px 28px; border-radius: 14px">상담 신청하기 <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" stroke-linecap="square" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span><span class="num" style="display: inline-flex; align-items: center; background: rgba(255,255,255,0.1); color: #FFFFFF; font-size: 16px; font-weight: 700; padding: 20px 22px; border-radius: 14px">010-9577-7469</span></span>
</a>

<div class="shd" style="grid-column: 1 / span 2; grid-row: 5 / span 2; background: #FFFFFF; border: 1px solid #E3E6EA; border-radius: 18px; padding: 28px; box-sizing: border-box; display: flex; flex-direction: column; gap: 16px; overflow: hidden; color: #111418">
<span style="display: flex; justify-content: space-between; align-items: center"><strong style="font-size: 26px; font-weight: 800; letter-spacing: -0.03em">공지사항</strong><a href="NmNotice.dc.html" style="font-size: 14px; font-weight: 700">전체 공지 →</a></span>
<span style="display: flex; flex-direction: column"><span style="display: grid; grid-template-columns: 64px minmax(0, 1fr) auto; align-items: center; gap: 14px; padding: 18px 0; border-top: 1px solid #E3E6EA"><span style="justify-self: start; background: #E3F2EC; color: #0B7A55; font-size: 13px; font-weight: 700; padding: 5px 10px; border-radius: 999px">상담</span><span style="font-size: 17px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">[신규 원생 상담 일정]</span><span style="font-size: 13px; color: #6B7280">학원 확인 후 작성</span></span><span style="display: grid; grid-template-columns: 64px minmax(0, 1fr) auto; align-items: center; gap: 14px; padding: 18px 0; border-top: 1px solid #E3E6EA"><span style="justify-self: start; background: #E4E2F7; color: #4B44B8; font-size: 13px; font-weight: 700; padding: 5px 10px; border-radius: 999px">특강</span><span style="font-size: 17px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">[방학 특강 안내]</span><span style="font-size: 13px; color: #6B7280">학원 확인 후 작성</span></span><span style="display: grid; grid-template-columns: 64px minmax(0, 1fr) auto; align-items: center; gap: 14px; padding: 18px 0; border-top: 1px solid #E3E6EA"><span style="justify-self: start; background: #FBE4D6; color: #B4512A; font-size: 13px; font-weight: 700; padding: 5px 10px; border-radius: 999px">시험</span><span style="font-size: 17px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">[고등부 내신 대비 일정]</span><span style="font-size: 13px; color: #6B7280">학원 확인 후 작성</span></span><span style="display: grid; grid-template-columns: 64px minmax(0, 1fr) auto; align-items: center; gap: 14px; padding: 18px 0; border-top: 1px solid #E3E6EA"><span style="justify-self: start; background: #E6E8EB; color: #3B4047; font-size: 13px; font-weight: 700; padding: 5px 10px; border-radius: 999px">안내</span><span style="font-size: 17px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">[휴원 일정]</span><span style="font-size: 13px; color: #6B7280">학원 확인 후 작성</span></span></span>
</div>

<a class="shd" href="NmCurriculum.dc.html" style="grid-column: 3 / span 2; grid-row: 5 / span 2; background: linear-gradient(160deg, #13915F 0%, #0B7A55 60%, #08603F 100%); border-radius: 18px; padding: 28px; box-sizing: border-box; display: flex; flex-direction: column; gap: 16px; overflow: hidden; color: #111418; color: #FFFFFF">
<span style="display: flex; gap: 14px; align-items: flex-start"><span aria-hidden="true" style="width: 44px; height: 44px; background: #FFFFFF; color: #0B7A55; display: flex; align-items: center; justify-content: center; flex-shrink: 0"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square"><rect x="4" y="12" width="5" height="8"/><rect x="10" y="8" width="5" height="12"/><rect x="16" y="4" width="5" height="16"/></svg></span><span style="display: flex; flex-direction: column; gap: 6px"><strong style="font-size: 24px; font-weight: 800">커리큘럼</strong><span style="font-size: 15px; line-height: 1.6; color: #D6F0E4">학년이 아니라 단계로 배웁니다. 무학년제로, 지금 단계부터 시작합니다.</span></span></span>
<span style="margin-top: auto; display: flex; align-items: stretch; gap: 8px; min-height: 210px"><span style="flex: 1; min-width: 0; background: #FFFFFF; color: #111418; border-radius: 14px; padding: 18px; display: flex; flex-direction: column; gap: 8px"><span class="num" style="font-size: 13px; font-weight: 800; color: #0B7A55">STEP 01</span><strong style="font-size: 22px; font-weight: 800; letter-spacing: -0.03em">중등과학</strong><span style="font-size: 14px; line-height: 1.5; color: #3B4047">과학의 기본 개념과 용어</span><span style="margin-top: auto; font-size: 12px; font-weight: 700; color: #5D646E">초등 고학년부터</span></span><span aria-hidden="true" style="align-self: center; color: #FFFFFF; flex-shrink: 0"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" stroke-linecap="square" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span><span style="flex: 1; min-width: 0; background: #FFFFFF; color: #111418; border-radius: 14px; padding: 18px; display: flex; flex-direction: column; gap: 8px"><span class="num" style="font-size: 13px; font-weight: 800; color: #0B7A55">STEP 02</span><strong style="font-size: 22px; font-weight: 800; letter-spacing: -0.03em">통합과학</strong><span style="font-size: 14px; line-height: 1.5; color: #3B4047">물리·화학·생명·지구를 하나로</span><span style="margin-top: auto; font-size: 12px; font-weight: 700; color: #5D646E">2028 수능 공통 과목</span></span><span aria-hidden="true" style="align-self: center; color: #FFFFFF; flex-shrink: 0"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" stroke-linecap="square" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span><span style="flex: 1; min-width: 0; background: #3FD39A; color: #111418; border-radius: 14px; padding: 18px; display: flex; flex-direction: column; gap: 8px"><span class="num" style="font-size: 13px; font-weight: 800; color: #0B2E21">STEP 03</span><strong style="font-size: 22px; font-weight: 800; letter-spacing: -0.03em">수능 과탐Ⅰ</strong><span style="font-size: 14px; line-height: 1.5; color: #3B4047">물·화·생·지Ⅰ로 마무리</span><span style="margin-top: auto; font-size: 12px; font-weight: 700; color: #5D646E">통합과학을 마친 뒤</span></span></span>
<span style="display: flex; justify-content: space-between; align-items: center; font-size: 14px; font-weight: 700"><span style="color: #D6F0E4">목표: 수능 과학을 초·중등 시기에 마무리</span><span>자세히 →</span></span>
</a>

<a class="shd" href="NmAbout.dc.html" style="grid-column: 1 / span 2; grid-row: 7 / span 2; background: #F5DCE8; border-radius: 18px; box-sizing: border-box; overflow: hidden; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); color: #111418">
<span style="padding: 28px; display: flex; flex-direction: column; gap: 16px"><strong style="font-size: 24px; font-weight: 800">원장 주광호</strong><span style="font-size: 15px; line-height: 1.6; color: #4D3442">통합과학 1세대 강사. 아이의 마음까지 보듬는 서당 같은 학원을 만듭니다.</span><span style="margin-top: auto; display: flex; gap: 28px"><span><strong class="num" style="display: block; font-size: 32px; font-weight: 800; letter-spacing: -0.04em">30년+</strong><span style="font-size: 13px; color: #7A5468">과학 강의</span></span><span><strong class="num" style="display: block; font-size: 32px; font-weight: 800; letter-spacing: -0.04em">2010</strong><span style="font-size: 13px; color: #7A5468">대치동 개원</span></span></span></span>
<span style="position: relative; background: #E6C3D4"><img src="__IMG__" alt="주광호 원장" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 66% 30%"></span>
</a>

<a class="shd" href="NmClass.dc.html" style="grid-column: 3 / span 2; grid-row: 7; background: #FBE4D6; border-radius: 18px; padding: 28px; box-sizing: border-box; display: flex; flex-direction: column; gap: 16px; overflow: hidden; color: #111418">
<span style="display: flex; gap: 14px; align-items: center"><span aria-hidden="true" style="width: 44px; height: 44px; background: #E0663A; color: #FFFFFF; display: flex; align-items: center; justify-content: center; flex-shrink: 0"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square"><rect x="3" y="4" width="18" height="12"/><path d="M8 20h8M12 16v4M7 9h6"/></svg></span><strong style="font-size: 20px; font-weight: 800">수업 방식</strong></span>
<span style="margin-top: auto; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px"><span style="background: rgba(255,255,255,0.7); border-radius: 12px; padding: 14px 12px; display: flex; flex-direction: column; gap: 6px"><span class="num" style="font-size: 12px; font-weight: 800; color: #B4512A">01</span><strong style="font-size: 16px; font-weight: 800">칠판 수업</strong></span><span style="background: rgba(255,255,255,0.7); border-radius: 12px; padding: 14px 12px; display: flex; flex-direction: column; gap: 6px"><span class="num" style="font-size: 12px; font-weight: 800; color: #B4512A">02</span><strong style="font-size: 16px; font-weight: 800">노트 필기</strong></span><span style="background: rgba(255,255,255,0.7); border-radius: 12px; padding: 14px 12px; display: flex; flex-direction: column; gap: 6px"><span class="num" style="font-size: 12px; font-weight: 800; color: #B4512A">03</span><strong style="font-size: 16px; font-weight: 800">숙지</strong></span><span style="background: rgba(255,255,255,0.7); border-radius: 12px; padding: 14px 12px; display: flex; flex-direction: column; gap: 6px"><span class="num" style="font-size: 12px; font-weight: 800; color: #B4512A">04</span><strong style="font-size: 16px; font-weight: 800">질의응답</strong></span></span>
</a>

<a class="shd" href="NmHigh.dc.html" style="grid-column: 3 / span 2; grid-row: 8; background: #DDF3EA; border-radius: 18px; padding: 28px; box-sizing: border-box; display: flex; flex-direction: column; gap: 16px; overflow: hidden; color: #111418">
<span style="display: flex; gap: 14px; align-items: center"><span aria-hidden="true" style="width: 44px; height: 44px; background: #0B7A55; color: #FFFFFF; display: flex; align-items: center; justify-content: center; flex-shrink: 0"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square"><path d="M3 9l9-5 9 5-9 5z"/><path d="M7 11v5c3 2 7 2 10 0v-5"/></svg></span><strong style="font-size: 20px; font-weight: 800">고등부 · 입시</strong></span>
<span style="font-size: 14px; line-height: 1.6; color: #2E4A3E">고2·고3은 선별된 재원생 대상 수능 집중 컨설팅과 수시·정시 입시 컨설팅을 함께 진행합니다.</span>
<span style="margin-top: auto; display: flex; flex-wrap: wrap; gap: 6px"><span style="background: #FFFFFF; border-radius: 999px; padding: 6px 12px; font-size: 13px; font-weight: 600">내신반</span><span style="background: #FFFFFF; border-radius: 999px; padding: 6px 12px; font-size: 13px; font-weight: 600">팀별 수업</span><span style="background: #FFFFFF; border-radius: 999px; padding: 6px 12px; font-size: 13px; font-weight: 600">영재원 · 영재고 대비</span><span style="background: #FFFFFF; border-radius: 999px; padding: 6px 12px; font-size: 13px; font-weight: 600">수능 집중 컨설팅</span><span style="background: #FFFFFF; border-radius: 999px; padding: 6px 12px; font-size: 13px; font-weight: 600">입시 컨설팅</span></span>
</a>

</div>
</div>
</section>
''' + FOOT
HOMEJS = '''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { menu: null, tick: 0 }; }
  componentDidMount() {
    this._iv = setInterval(() => this.setState({ tick: this.state.tick + 1 }), 3800);
    this._out = (e) => { if (this.state.menu && !(e.target.closest && e.target.closest('nav[aria-label="주 메뉴"], [data-nm-menu]'))) this.setState({ menu: null }); };
    this._esc = (e) => { if (e.key === 'Escape' && this.state.menu) this.setState({ menu: null }); };
    document.addEventListener('pointerdown', this._out);
    document.addEventListener('keydown', this._esc);
  }
  componentWillUnmount() { clearInterval(this._iv); document.removeEventListener('pointerdown', this._out); document.removeEventListener('keydown', this._esc); }
  renderVals() {
    const M = [
      ['curriculum', '커리큘럼', 'NmCurriculum.dc.html', [['중등과학', 'NmCurriculum.dc.html'], ['통합과학', 'NmCurriculum.dc.html'], ['수능 과탐Ⅰ', 'NmCurriculum.dc.html'], ['무학년제 안내', 'NmCurriculum.dc.html']]],
      ['class', '수업 방식', 'NmClass.dc.html', [['칠판 수업', 'NmClass.dc.html'], ['노트 필기', 'NmClass.dc.html'], ['숙지 · 질의응답', 'NmClass.dc.html'], ['수업 정원', 'NmClass.dc.html']]],
      ['high', '고등부 · 입시', 'NmHigh.dc.html', [['내신반', 'NmHigh.dc.html'], ['팀별 수업', 'NmHigh.dc.html'], ['영재원 · 영재고 대비', 'NmHigh.dc.html'], ['수능 집중 컨설팅', 'NmHigh.dc.html'], ['입시 컨설팅', 'NmHigh.dc.html']]],
      ['about', '원장 소개', 'NmAbout.dc.html', [['주광호 원장', 'NmAbout.dc.html'], ['걸어온 길', 'NmAbout.dc.html'], ['서당 같은 학원', 'NmAbout.dc.html']]],
      ['notice', '공지', 'NmNotice.dc.html', [['전체 공지', 'NmNotice.dc.html']]],
      ['letter', '네모 레터', 'NmLetter.dc.html', [['최신 글', 'NmLetter.dc.html'], ['뉴스레터 구독', 'NmLetter.dc.html#subscribe']]],
      ['apply', '상담 신청', 'NmApply.dc.html', [['상담 신청서', 'NmApply.dc.html'], ['전화 010-9577-7469', 'tel:01095777469']]]
    ];
    const open = this.state.menu;
    const oi = M.findIndex((m) => m[0] === open);
    const tabs = M.map(([k, label], i) => ({ label, open: open === k ? 'true' : 'false', pick: () => this.setState({ menu: this.state.menu === k ? null : k }),
      style: 'min-height: 44px; border: 0; ' + (i ? 'border-left: 1px solid #E3E6EA; ' : '') + 'font: inherit; font-size: 13px; font-weight: 700; letter-spacing: 0.02em; cursor: pointer; transition: background .2s, color .2s; ' + (open === k ? 'background: #111418; color: #FFFFFF' : 'background: #FFFFFF; color: #111418') }));
    const NT = [['', '[신규 원생 상담 일정 — 학원 확인 후 작성]'], ['', '[방학 특강 안내 — 학원 확인 후 작성]'], ['', '[고등부 내신 대비 일정 — 학원 확인 후 작성]']];
    const ti = this.state.tick % NT.length;
    const ticker = {
      tabs, menuOpen: oi >= 0,
      menu: oi >= 0 ? M[oi][3].map(([label, href]) => ({ label, href })) : [],
      menuCol: 'grid-column: ' + (oi + 1) + ' / span 1; padding: 14px 16px 18px; border-left: ' + (oi > 0 ? '1px solid #E3E6EA' : '0') + '; border-right: 1px solid #E3E6EA',
      notices: NT.map(([date, title]) => ({ date, title })),
      tickerStyle: 'display: flex; flex-direction: column; transition: transform .5s cubic-bezier(.2,.7,.2,1); transform: translateY(-' + (ti * 44) + 'px)',
      tickerCount: (ti + 1) + ' / ' + NT.length
    };
    const S = [['01', '중등과학', '과학의 기본 개념과 용어를 다집니다.', 168], ['02', '통합과학', '물리·화학·생명·지구를 하나로 엮습니다.', 236], ['03', '수능 과탐Ⅰ', '물·화·생·지Ⅰ까지, 수능 과학을 마무리합니다.', 312]];
    return { ...ticker,
      steps: S.map(([n, title, body, size], i) => ({ n, title, body, fs: (18 + i * 6) + 'px', box: 'width: ' + size + 'px; height: ' + size + 'px; box-sizing: border-box; padding: 20px; display: flex; flex-direction: column; justify-content: space-between; ' + (i === 2 ? 'background: #0B7A55; color: #FFFFFF' : i === 1 ? 'background: #111418; color: #FFFFFF' : 'background: #FFFFFF; color: #111418; border: 2px solid #111418') })),
      quick: [
        { n: '01', title: '커리큘럼', body: '무학년제 3단계. 내 단계부터 시작합니다.', href: 'NmCurriculum.dc.html' },
        { n: '02', title: '수업 방식', body: '칠판 수업, 노트 필기, 숙지, 질의응답.', href: 'NmClass.dc.html' },
        { n: '03', title: '고등부 · 입시', body: '내신반, 영재고 대비, 수능 집중 컨설팅.', href: 'NmHigh.dc.html' },
        { n: '04', title: '원장 소개', body: '과학 강의 30여 년, 통합과학 1세대.', href: 'NmAbout.dc.html' }
      ]
    };
  }
}'''
HOME = HOME.replace('__IMG__', IMG)
build('NmHome','주광호샘의 네모과학',1440,2700,HOME,HOMEJS)
