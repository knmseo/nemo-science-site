// 상담 신청 페이지 전용
{
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { name: '', phone: '', grade: '중2', stage: '모름', form: 'idle', nameErr: false, phoneErr: '', agree: false, agreeErr: false }; }
  renderVals() {
    const s = this.state;
    const opt = (on) => 'min-height: 48px; padding: 0 4px; border-radius: 10px; font: inherit; font-size: 15px; cursor: pointer; transition: background .2s, color .2s; ' + (on ? 'background: var(--ink); color: var(--bg); font-weight: 700; border: 1px solid var(--ink)' : 'background: var(--bg); color: var(--ink); border: 1px solid var(--line-3)');
    const field = (err) => 'min-height: 52px; box-sizing: border-box; border-radius: 10px; padding: 0 16px; background: var(--bg); color: var(--ink); font-size: 16px; border: 1px solid ' + (err ? 'var(--error)' : 'var(--line-3)');
    const grades = ['초5', '초6', '중1', '중2', '중3', '고1'].map((g) => ({ label: g, on: s.grade === g ? 'true' : 'false', style: opt(s.grade === g), pick: () => this.setState({ grade: g }) }));
    const stages = ['모름', '중등과학', '통합과학', '과탐Ⅰ'].map((g) => ({ label: g, on: s.stage === g ? 'true' : 'false', style: opt(s.stage === g), pick: () => this.setState({ stage: g }) }));
    const submit = () => {
      if (this.state.form !== 'idle') return;
      const nm = (this.state.name || '').trim();
      const d = (this.state.phone || '').replace(/\D/g, '');
      const phoneErr = d.length === 0 ? '연락처를 입력해 주세요.' : d.length < 10 ? '번호가 짧아요. 010으로 시작하는 11자리인지 확인해 주세요.' : '';
      const agreeErr = !this.state.agree;
      if (!nm || phoneErr || agreeErr) { this.setState({ nameErr: !nm, phoneErr, agreeErr }); return; }
      this.setState({ form: 'sending', nameErr: false, phoneErr: '', agreeErr: false });
      setTimeout(() => this.setState({ form: 'done' }), 1200);
    };
    const sending = s.form === 'sending'; const nm = (s.name || '').trim();
    return {
      grades, stages, name: s.name, phone: s.phone,
      onName: (e) => this.setState({ name: e.target.value, nameErr: false }),
      onPhone: (e) => { const d = e.target.value.replace(/\D/g, '').slice(0, 11); const f = d.length < 4 ? d : d.length < 8 ? d.slice(0, 3) + '-' + d.slice(3) : d.slice(0, 3) + '-' + d.slice(3, 7) + '-' + d.slice(7); this.setState({ phone: f, phoneErr: '' }); },
      nameErr: s.nameErr, nameStyle: field(s.nameErr), phoneErr: !!s.phoneErr, phoneErrText: s.phoneErr, phoneStyle: field(!!s.phoneErr),
      agree: s.agree, agreeErr: s.agreeErr, onAgree: (e) => this.setState({ agree: e.target.checked, agreeErr: false }),
      agreeBox: 'display: flex; flex-direction: column; gap: 10px; padding: 16px 18px; border-radius: 12px; background: var(--panel); border: 1px solid ' + (s.agreeErr ? 'var(--error)' : 'var(--line)'),
      submit, sending, submitLabel: sending ? '신청하는 중…' : '상담 신청하기',
      done: s.form === 'done', open: s.form !== 'done',
      doneTitle: (nm || '학생') + ' 학생 상담 신청이 접수됐어요',
      doneBody: s.grade + ' · ' + (s.stage === '모름' ? '단계는 상담 때 확인' : s.stage + '까지 학습') + '으로 접수했습니다. ' + s.phone + ' 번호로 원장이 직접 연락드립니다.',
      reset: () => this.setState({ form: 'idle', name: '', phone: '', agree: false })
    };
  }
}
window.Component = Component;
}
