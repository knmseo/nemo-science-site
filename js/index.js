// 홈 페이지 전용
{
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { tick: 0 }; }
  componentDidMount() { this._iv = setInterval(() => this.setState({ tick: this.state.tick + 1 }), 3800); }
  componentWillUnmount() { clearInterval(this._iv); }
  renderVals() {
    const NT = [['', '[신규 원생 상담 일정 — 학원 확인 후 작성]'], ['', '[방학 특강 안내 — 학원 확인 후 작성]'], ['', '[고등부 내신 대비 일정 — 학원 확인 후 작성]']];
    const ti = this.state.tick % NT.length;
    const ticker = {
      notices: NT.map(([date, title]) => ({ date, title })),
      tickerStyle: 'display: flex; flex-direction: column; transition: transform .5s cubic-bezier(.2,.7,.2,1); transform: translateY(-' + (ti * 44) + 'px)',
      tickerCount: (ti + 1) + ' / ' + NT.length
    };
    const S = [['01', '중등과학', '과학의 기본 개념과 용어를 다집니다.', 168], ['02', '통합과학', '물리·화학·생명·지구를 하나로 엮습니다.', 236], ['03', '수능 과탐Ⅰ', '물·화·생·지Ⅰ까지, 수능 과학을 마무리합니다.', 312]];
    return { ...ticker,
      steps: S.map(([n, title, body, size], i) => ({ n, title, body, fs: (18 + i * 6) + 'px', box: 'width: ' + size + 'px; height: ' + size + 'px; border-radius: ' + (14 + i * 4) + 'px; box-sizing: border-box; padding: 20px; display: flex; flex-direction: column; justify-content: space-between; ' + (i === 2 ? 'background: var(--acc); color: var(--bg)' : i === 1 ? 'background: var(--ink); color: var(--bg)' : 'background: var(--bg); color: var(--ink); border: 2px solid var(--ink)') })),
      quick: [
        { n: '01', title: '커리큘럼', body: '무학년제 3단계. 내 단계부터 시작합니다.', href: 'curriculum.html' },
        { n: '02', title: '수업 방식', body: '칠판 수업, 노트 필기, 숙지, 질의응답.', href: 'class.html' },
        { n: '03', title: '고등부 · 입시', body: '내신반, 영재고 대비, 수능 집중 컨설팅.', href: 'high.html' },
        { n: '04', title: '원장 소개', body: '과학 강의 30여 년, 통합과학 1세대.', href: 'about.html' }
      ]
    };
  }
}
window.Component = Component;
}
