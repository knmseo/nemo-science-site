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
  // 네이버 지도 키 (네이버 클라우드 플랫폼 > Maps > Application 의 Client ID).
  //   Application 등록 때 'Dynamic Map'과 'Geocoding'을 고르고, Web 서비스 URL에 https://knmseo.github.io 를 넣으세요.
  //   비워 두면 지도 자리에 '네이버 지도에서 보기' 카드가 나옵니다.
  const NAVER_MAP_KEY = '';

  // 상단 메뉴 탭: 누르면 바로 그 페이지로 갑니다. { 탭 이름, 링크, 이 탭에 속한 페이지 }
  //   cta: true 는 초록 버튼 탭(상담 신청). 탭은 몇 개든 넣을 수 있고, 칸 수는 자동으로 맞춰집니다.
  const MENU = [
    { tab: '홈', link: 'index.html', pages: ['index'] },
    { tab: '학원 소개', link: 'about.html', pages: ['about'] },
    { tab: '커리큘럼', link: 'curriculum.html', pages: ['curriculum'] },
    { tab: '수업 방식', link: 'class.html', pages: ['class'] },
    { tab: '고등부 · 입시', link: 'high.html', pages: ['high'] },
    { tab: '소식', link: 'notice.html', pages: ['notice', 'letter'] },
    { tab: '상담 신청', link: 'apply.html', pages: ['apply'], cta: true }
  ];

  // 휴대폰 메뉴(☰) 목록: ['페이지', '이름', '링크']  (상담 신청 버튼과 전화번호는 목록 아래에 따로 있습니다)
  const PAGES = [
    ['index', '홈', 'index.html'], ['about', '원장 소개', 'about.html'], ['curriculum', '커리큘럼', 'curriculum.html'],
    ['class', '수업 방식', 'class.html'], ['high', '고등부 · 입시', 'high.html'], ['notice', '공지사항', 'notice.html'], ['letter', '네모 레터', 'letter.html'],
    ['location', '오시는 길', 'about.html#location']
  ];

  // 공지: ['분류', '제목', '날짜', '내용']. 홈 오른쪽 공지사항(위에서 4개)과 공지 페이지가 같이 씁니다.
  //   분류 색: 상담·특강·시험·안내 (그 외 분류는 회색)
  const NOTICES = [
    ['상담', '[신규 원생 상담 일정]', '—', '[내용 — 학원 확인 후 작성]'],
    ['특강', '[방학 특강 안내]', '—', '[내용 — 학원 확인 후 작성]'],
    ['시험', '[고등부 내신 대비 일정]', '—', '[내용 — 학원 확인 후 작성]'],
    ['안내', '[휴원 일정]', '—', '[내용 — 학원 확인 후 작성]']
  ];

  // ---- 아래는 고칠 필요 없습니다 ----
  const TAG = { '상담': 'background: var(--acc-soft-4); color: var(--acc)', '특강': 'background: var(--violet-soft); color: var(--violet)',
    '시험': 'background: var(--warn-soft); color: var(--warn)', '안내': 'background: var(--line-2); color: var(--ink-4)' };
  const here = location.pathname.split('/').pop().replace(/\.html$/, '') || 'index';
  window.SITE = {
    name: NAME, phone: PHONE, tel: PHONE.replace(/-/g, ''), place: PLACE, address: ADDRESS,
    road: ROAD, building: BUILDING, subway: SUBWAY,
    naverKey: NAVER_MAP_KEY,
    naverMap: 'https://map.naver.com/p/search/' + encodeURIComponent(ROAD),
    kakaoMap: 'https://map.kakao.com/link/search/' + encodeURIComponent(ROAD),
    menu: MENU.map((m) => ({ label: m.tab, link: m.link, cls: m.cta ? 'nm-tab nm-tab-cta' : 'nm-tab',
      current: m.pages.includes(here) ? 'page' : false })),
    cols: MENU.length,
    pages: PAGES.map(([key, label, href]) => ({ key, label, href, current: key === here ? 'page' : false }))
  };
  window.SITE.notices = NOTICES.map(([tag, title, date, body]) => ({ tag, title, date, body,
    tagStyle: 'justify-self: start; font-size: 13px; font-weight: 700; padding: 5px 10px; border-radius: 999px; ' + (TAG[tag] || 'background: var(--line-2); color: var(--ink-4)') }));
}
