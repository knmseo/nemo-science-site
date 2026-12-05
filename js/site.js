// 사이트 공통 정보: 여기 값만 바꾸면 모든 페이지(상단 메뉴, 휴대폰 메뉴, 푸터)에 반영됩니다.
// 바꾼 뒤에는 모든 html 파일의 ?v= 숫자를 하나 올려 주세요.
{
  const NAME = '주광호샘의 네모과학';
  const PHONE = '010-9577-7469';
  const PLACE = '대치역 청실종합상가';        // 상단 위치 아이콘 설명
  const ADDRESS = '대치역 인근 청실종합상가';  // 푸터 주소
  // 오시는 길 (원장 소개 페이지 맨 아래, 지도는 ROAD 주소로 찾습니다)
  const ROAD = '서울특별시 강남구 남부순환로 2917';
  const BUILDING = '청실종합상가 [층·호수 확인 필요]';
  const SUBWAY = '3호선 대치역 인근';

  // 상단 메뉴. 탭 하나에 { 탭 이름, 이 탭에 속한 페이지, 펼침 항목 } 하나씩입니다.
  //   items: [['항목 이름', '링크'], ...]  링크 끝의 #이름 은 그 페이지 안의 위치로 바로 이동합니다.
  //   items 대신 link를 쓰면 펼침 없이 바로 이동하는 초록 버튼 탭이 됩니다 (상담 신청).
  //   탭은 10개까지 넣을 수 있고, 칸 수는 자동으로 맞춰집니다.
  const MENU = [
    { tab: '커리큘럼', pages: ['curriculum'], items: [
      ['무학년제 안내', 'curriculum.html'], ['중등과학', 'curriculum.html#middle'], ['통합과학', 'curriculum.html#integrated'],
      ['수능 과탐Ⅰ', 'curriculum.html#csat'], ['2028 수능 변화', 'curriculum.html#sat2028']] },
    { tab: '수업 방식', pages: ['class'], items: [
      ['수업 4단계', 'class.html#steps'], ['수업 정원', 'class.html#size']] },
    { tab: '고등부 · 입시', pages: ['high'], items: [
      ['내신반', 'high.html#naesin'], ['팀별 수업', 'high.html#team'], ['영재원 · 영재고 대비', 'high.html#gifted'],
      ['수능 · 입시 컨설팅', 'high.html#csat']] },
    { tab: '학원 소개', pages: ['about'], items: [
      ['주광호 원장', 'about.html'], ['걸어온 길', 'about.html#career'], ['교육 철학', 'about.html#philosophy'], ['오시는 길', 'about.html#location']] },
    { tab: '소식', pages: ['notice', 'letter'], items: [
      ['공지사항', 'notice.html'], ['네모 레터', 'letter.html'], ['뉴스레터 구독', 'letter.html#subscribe']] },
    { tab: '상담 신청', pages: ['apply'], link: 'apply.html' }
  ];

  // 휴대폰 메뉴(☰) 목록: ['페이지', '이름', '링크']  (상담 신청 버튼과 전화번호는 목록 아래에 따로 있습니다)
  const PAGES = [
    ['index', '홈', 'index.html'], ['curriculum', '커리큘럼', 'curriculum.html'], ['class', '수업 방식', 'class.html'],
    ['high', '고등부 · 입시', 'high.html'], ['about', '원장 소개', 'about.html'], ['notice', '공지사항', 'notice.html'], ['letter', '네모 레터', 'letter.html'],
    ['location', '오시는 길', 'about.html#location']
  ];

  // ---- 아래는 고칠 필요 없습니다 ----
  const here = location.pathname.split('/').pop().replace(/\.html$/, '') || 'index';
  window.SITE = {
    name: NAME, phone: PHONE, tel: PHONE.replace(/-/g, ''), place: PLACE, address: ADDRESS,
    road: ROAD, building: BUILDING, subway: SUBWAY,
    mapEmbed: 'https://maps.google.com/maps?q=' + encodeURIComponent(ROAD) + '&z=17&hl=ko&output=embed',
    naverMap: 'https://map.naver.com/p/search/' + encodeURIComponent(ROAD),
    kakaoMap: 'https://map.kakao.com/link/search/' + encodeURIComponent(ROAD),
    menu: MENU.map((m, i) => ({ key: 't' + i, label: m.tab, n: i + 1, first: i === 0,
      current: m.pages.includes(here) ? 'page' : false, drop: !!m.items, link: m.link || false,
      items: (m.items || []).map(([label, href]) => ({ label, href })) })),
    cols: MENU.length,
    pages: PAGES.map(([key, label, href]) => ({ key, label, href, current: key === here ? 'page' : false }))
  };
  window.SITE.drops = window.SITE.menu.filter((m) => m.drop);
}
