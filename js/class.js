// 수업 방식 페이지 전용
{
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { size: 8 }; }
  renderVals() {
    // 설명 글의 \n 은 줄바꿈입니다.
    const steps = [['01', '칠판 수업', '칠판에 직접 쓰며\n개념의 흐름을 설명합니다.', 'var(--ink)'], ['02', '노트 필기', '설명을 학생 스스로 정리하며\n구조를 잡습니다.', 'var(--ink)'], ['03', '숙지', '정리한 내용을 외우고\n스스로 설명할 수 있게 만듭니다.', 'var(--ink)'], ['04', '질의응답', '모르는 부분은 그 자리에서 묻고 끝까지 해결합니다.', 'var(--acc)']].map(([n, title, body, c]) => ({ n, title, body, c }));
    const n = this.state.size;
    const seats = Array.from({ length: 8 }, (_, i) => ({ style: 'aspect-ratio: 1 / 1; border-radius: 12px; transition: background .3s, transform .3s; transition-delay: ' + (i * 0.03) + 's; ' + (i < n ? 'background: ' + (n === 3 ? 'var(--acc)' : 'var(--ink)') + '; transform: scale(1)' : 'background: transparent; outline: 1px dashed var(--mute-6); outline-offset: -1px; transform: scale(0.9)') }));
    const st = (on) => 'min-height: 44px; padding: 0 18px; border: 0; font: inherit; font-size: 15px; cursor: pointer; ' + (on ? 'background: var(--ink); color: var(--bg); font-weight: 700' : 'background: var(--bg); color: var(--mute)');
    return { steps, seats, seatLabel: n === 8 ? '일반반 · 최대 8명' : '고등부 입시반 · 최대 3명', sizeTabs: [[8, '일반반'], [3, '고등부 입시반']].map(([v, label]) => ({ label, on: n === v ? 'true' : 'false', style: st(n === v), pick: () => this.setState({ size: v }) })) };
  }
}
window.Component = Component;
}
