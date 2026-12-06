# 주광호샘의 네모과학

대치동 네모과학 학원 웹사이트입니다. 빌드 과정 없이 이 저장소 그대로 GitHub Pages(main 브랜치)로 배포됩니다.
`[대괄호]` 안의 내용은 학원 확인 후 채울 자리입니다.

## 파일 구성

| 파일 | 내용 |
|---|---|
| `index.html` | 홈 |
| `curriculum.html` | 커리큘럼 (중등과학 → 통합과학 → 수능 과탐Ⅰ) |
| `class.html` | 수업 방식 |
| `high.html` | 수업 소개 (맨 위 주간 시간표, 고등부 · 입시) |
| `about.html` | 원장 소개, 맨 아래 오시는 길(지도) |
| `notice.html` | 공지 |
| `letter.html` | 네모 레터 (글 목록 + 뉴스레터 구독) |
| `apply.html` | 상담 신청 (개인정보 수집·이용 동의 포함) |
| `privacy.html` | 개인정보처리방침 |
| `css/style.css` | 모든 페이지의 스타일. 맨 위 `:root`에 색 변수 |
| `js/site.js` | 모든 페이지 공통 정보: 학원 이름, 전화번호, 주소, 상단 메뉴와 휴대폰 메뉴 |
| `js/nav.js` | 상단 메뉴 탭을 누르면 펼침 메뉴를 열고 닫는 동작 |
| `js/<페이지>.js` | 그 페이지의 목록 데이터와 동작 (예: `js/notice.js` = 공지 목록, `js/letter.js` = 네모 레터 글) |
| `js/runtime.js` | 페이지를 그려 주는 엔진. 고칠 일이 없는 파일입니다 |
| `images/` | 원장 사진(`jkh.png`), 상자 그림자(`shadow.png`) |

html 파일에는 화면 구조와 문구만 있습니다. 글자를 고칠 때는 html 파일에서 해당 문장을 찾아 바꾸면 됩니다.
`{{ 이름 }}` 모양의 자리는 js 파일의 데이터가 들어가는 곳이니 그대로 두세요.

## 자주 고치는 것

- **전화번호, 주소, 학원 이름**: `js/site.js` 맨 위 (상단 메뉴, 휴대폰 메뉴, 푸터에 한 번에 반영)
- **오시는 길 주소와 지도**: `js/site.js`의 `ROAD`(도로명 주소, 지도가 이 주소로 찾음), `BUILDING`(건물·층·호수), `SUBWAY`
- **네이버 지도 키**: `js/site.js`의 `NAVER_MAP_KEY`. 네이버 클라우드 플랫폼 > Maps > Application 등록(Dynamic Map + Geocoding 선택, Web 서비스 URL `https://knmseo.github.io`) 후 받은 Client ID를 넣으면 지도가 나옵니다. 비어 있으면 '네이버 지도에서 보기' 카드가 대신 나옵니다.
- **개인정보처리방침**: `privacy.html`에서 문장을 바로 고칩니다. 상담 신청서의 동의 문구는 `apply.html`에 있습니다
- **상단 메뉴 탭**: `js/site.js`의 `MENU`. 탭을 누르면 바로 그 페이지로 갑니다 (펼침 메뉴 없음). `cta: true`는 초록 버튼 탭입니다
  - 페이지 안 위치로 바로 가는 주소도 쓸 수 있습니다: `curriculum.html#middle`·`#integrated`·`#csat`(그 단계가 선택됨),
    `high.html#naesin`·`#team`·`#gifted`·`#csat`·`#consult`(그 항목이 펼쳐짐), `about.html#career`·`#philosophy`·`#location`, `letter.html#subscribe`
- **원장 사진(인용 카드의 동그란 사진)**: 지금은 빈 자리 그림 `images/profile-placeholder.svg`입니다. 사진이 생기면 `about.html`과 `index.html`의 `profile-placeholder.svg`를 사진 파일 이름으로 바꾸면 됩니다
- **커리큘럼 로드맵(단계 이름, 설명, 다루는 내용)**: `js/curriculum.js`의 `S`
- **휴대폰 메뉴(☰) 목록**: 위 탭 메뉴(`js/site.js`의 `MENU`)를 그대로 씁니다
- **색**: `css/style.css` 맨 위 `:root`. 예를 들어 `--acc`(포인트 초록)를 바꾸면 버튼·링크·선택 표시가 모두 바뀝니다
- **공지 목록**: `js/site.js`의 `NOTICES` 한 곳. 홈 오른쪽 공지사항(위에서 4개)과 공지 페이지에 같이 나옵니다
- **네모 레터 글**: `js/letter.js`의 `POSTS`. `## `로 시작하는 줄은 소제목, `[ ]` 안의 글은 회색 안내 문구로 보입니다.
  글 하나는 `letter.html#글-id` 주소로 바로 열립니다
- **원장 약력**: `js/about.js`의 `T`
- **푸터의 링크**: 각 html 파일 (모든 페이지에 같은 코드가 있으니 함께 고쳐 주세요)

## 고친 뒤 꼭 할 일: `?v=` 숫자 올리기

`css/` 또는 `js/` 안의 파일을 고쳤다면, **모든 html 파일**의 `?v=` 숫자를 하나 올려 주세요 (예: `?v=30` → `?v=30`).
VS Code에서 `Cmd+Shift+H`(전체 바꾸기)로 `?v=30`을 `?v=30`로 바꾸면 한 번에 됩니다.
이 숫자를 올리지 않으면 방문자 브라우저에 예전 파일이 남아 있어 바뀐 내용이 안 보일 수 있습니다.
html 파일만 고쳤다면 올리지 않아도 됩니다.

## 아직 연결되지 않은 것

- 상담 신청서와 뉴스레터 구독은 화면에 "접수" 안내만 보여 주고, 실제로 어디에도 보내지 않습니다.
  메일 서비스(예: 스티비)나 구글 설문을 연결해야 실제로 받을 수 있습니다.

## 배포

main 브랜치에 push하면 1~2분 뒤 https://knmseo.github.io/nemo-science-site/ 에 반영됩니다.
예전 `_src/` 빌드 폴더는 2026-12-05에 정리하면서 없앴습니다 (필요하면 git 기록의 0b98af3 커밋에 남아 있습니다).
