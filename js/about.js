// 원장 소개 페이지 전용
{
class Component extends DCLogic {
  renderVals() {
    const T = [['2003', '미래탐구에서 통합과학 강의. 수능 초창기 재수종합반을 가르친 통합과학 1세대'], ['—', '대성학원 · 종로학원 강의'], ['2005–2006', '서울대 · 연세대 부설 영재원에 다수 학생 진학 지도'], ['2010', '대치동에 주광호샘의 네모과학 개원'], ['[확인 필요]', '충북혁신도시 네모학원 (수학 · 과학 · 국어)']];
    return { timeline: T.map(([year, text], i) => ({ year, text, dot: 'width: 12px; height: 12px; border-radius: 3px; ' + (i === 3 ? 'background: var(--acc)' : 'background: var(--ink)') })) };
  }
}
window.Component = Component;
}
