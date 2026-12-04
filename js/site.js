// 사이트 공통 정보: 여기 값만 바꾸면 모든 페이지(상단 메뉴, 휴대폰 메뉴, 푸터)에 반영됩니다.
// 바꾼 뒤에는 모든 html 파일의 ?v= 숫자를 하나 올려 주세요.
{
  const NAME = '주광호샘의 네모과학';
  const PHONE = '010-9577-7469';
  const PLACE = '대치역 청실종합상가';        // 상단 위치 아이콘 설명
  const ADDRESS = '대치역 인근 청실종합상가';  // 푸터 주소

  // 상단 메뉴 탭과 펼침 메뉴: ['키', '탭 이름', [['항목 이름', '링크'], ...]]
  const MENU = [
    ['curriculum', '커리큘럼', [['중등과학', 'curriculum.html'], ['통합과학', 'curriculum.html'], ['수능 과탐Ⅰ', 'curriculum.html'], ['무학년제 안내', 'curriculum.html']]],
    ['class', '수업 방식', [['칠판 수업', 'class.html'], ['노트 필기', 'class.html'], ['숙지 · 질의응답', 'class.html'], ['수업 정원', 'class.html']]],
    ['high', '고등부 · 입시', [['내신반', 'high.html'], ['팀별 수업', 'high.html'], ['영재원 · 영재고 대비', 'high.html'], ['수능 집중 컨설팅', 'high.html'], ['입시 컨설팅', 'high.html']]],
    ['about', '원장 소개', [['주광호 원장', 'about.html'], ['걸어온 길', 'about.html'], ['서당 같은 학원', 'about.html']]],
    ['notice', '공지', [['전체 공지', 'notice.html']]],
    ['letter', '네모 레터', [['최신 글', 'letter.html'], ['뉴스레터 구독', 'letter.html#subscribe']]],
    ['apply', '상담 신청', [['상담 신청서', 'apply.html'], ['전화 ' + PHONE, 'tel:' + PHONE.replace(/-/g, '')]]]
  ];

  // 휴대폰 메뉴(☰) 목록: ['키', '이름', '링크']
  const PAGES = [
    ['index', '홈', 'index.html'], ['curriculum', '커리큘럼', 'curriculum.html'], ['class', '수업 방식', 'class.html'],
    ['high', '고등부 · 입시', 'high.html'], ['about', '원장 소개', 'about.html'], ['notice', '공지', 'notice.html'], ['letter', '네모 레터', 'letter.html']
  ];

  // ---- 아래는 고칠 필요 없습니다 ----
  const here = location.pathname.split('/').pop().replace(/\.html$/, '') || 'index';
  window.SITE = {
    name: NAME, phone: PHONE, tel: PHONE.replace(/-/g, ''), place: PLACE, address: ADDRESS,
    menu: MENU.map(([key, label, items], i) => ({ key, label, n: i + 1, first: i === 0, current: key === here ? 'page' : false,
      items: items.map(([label, href]) => ({ label, href })) })),
    pages: PAGES.map(([key, label, href]) => ({ key, label, href, current: key === here ? 'page' : false }))
  };
}
