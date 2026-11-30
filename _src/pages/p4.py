from mk import *
APPLY = NAV('apply') + HEADER('상담 신청', '지금 단계부터 시작합니다', '신청하시면 원장이 직접 연락드려 현재 단계와 목표를 듣고 반을 정합니다.', '<span class="num" style="font-size: 15px; color: #111418; font-weight: 700">전화 상담 010-9577-7469</span>') + '''
<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 72px 32px 104px; display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 56px; align-items: start">
<ol class="stagger" style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 1px; background: #111418; border: 1px solid #111418">
<li style="background: #FFFFFF; padding: 24px; display: grid; grid-template-columns: 48px minmax(0, 1fr); gap: 16px; align-items: start"><span class="num" style="width: 48px; height: 48px; background: #111418; color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-weight: 800">01</span><span style="display: flex; flex-direction: column; gap: 6px"><strong style="font-size: 19px">신청서 작성</strong><span style="font-size: 15px; line-height: 1.6; color: #5D646E">학생 이름, 학년, 학부모님 연락처.</span></span></li>
<li style="background: #FFFFFF; padding: 24px; display: grid; grid-template-columns: 48px minmax(0, 1fr); gap: 16px; align-items: start"><span class="num" style="width: 48px; height: 48px; background: #111418; color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-weight: 800">02</span><span style="display: flex; flex-direction: column; gap: 6px"><strong style="font-size: 19px">원장 상담</strong><span style="font-size: 15px; line-height: 1.6; color: #5D646E">지금 배운 범위와 목표를 듣고 단계를 정합니다.</span></span></li>
<li style="background: #FFFFFF; padding: 24px; display: grid; grid-template-columns: 48px minmax(0, 1fr); gap: 16px; align-items: start"><span class="num" style="width: 48px; height: 48px; background: #0B7A55; color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-weight: 800">03</span><span style="display: flex; flex-direction: column; gap: 6px"><strong style="font-size: 19px">반 배정</strong><span style="font-size: 15px; line-height: 1.6; color: #5D646E">무학년제 반에서 첫 수업을 시작합니다.</span></span></li>
</ol>
<div style="border: 2px solid #111418; padding: 32px; box-sizing: border-box">
<sc-if value="{{ done }}" hint-placeholder-val="{{ false }}">
<div role="status" style="display: flex; flex-direction: column; gap: 14px; min-height: 420px; justify-content: center; animation: rise .5s cubic-bezier(.2,.7,.2,1) both">
<span aria-hidden="true" style="width: 48px; height: 48px; background: #0B7A55; display: flex; align-items: center; justify-content: center; animation: pop .4s cubic-bezier(.2,.7,.2,1) both"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="square"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>
<h2 style="font-size: 26px; font-weight: 800">{{ doneTitle }}</h2>
<p style="font-size: 16px; line-height: 1.7; color: #5D646E">{{ doneBody }}</p>
<button type="button" onClick="{{ reset }}" style="align-self: flex-start; min-height: 44px; padding: 0; background: none; border: 0; border-bottom: 2px solid #111418; font: inherit; font-size: 15px; font-weight: 700; cursor: pointer">다른 학생 신청하기</button>
</div>
</sc-if>
<sc-if value="{{ open }}" hint-placeholder-val="{{ true }}">
<div style="display: flex; flex-direction: column; gap: 22px">
<div style="display: flex; flex-direction: column; gap: 8px"><label for="n-name" style="font-size: 14px; font-weight: 600">학생 이름</label><input id="n-name" maxlength="20" autocomplete="name" value="{{ name }}" onChange="{{ onName }}" placeholder="홍길동" style="{{ nameStyle }}"><sc-if value="{{ nameErr }}" hint-placeholder-val="{{ false }}"><span role="alert" style="font-size: 13px; color: #B3261E">학생 이름을 입력해 주세요.</span></sc-if></div>
<fieldset style="border: 0; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 8px"><legend style="font-size: 14px; font-weight: 600; padding: 0; margin-bottom: 8px">현재 학년</legend>
<div style="display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 6px">
<sc-for list="{{ grades }}" as="g" hint-placeholder-count="6"><button type="button" aria-pressed="{{ g.on }}" onClick="{{ g.pick }}" style="{{ g.style }}">{{ g.label }}</button></sc-for>
</div>
<span style="font-size: 13px; color: #5D646E">고2 · 고3은 재원생 대상으로만 운영합니다.</span>
</fieldset>
<fieldset style="border: 0; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 8px"><legend style="font-size: 14px; font-weight: 600; padding: 0; margin-bottom: 8px">지금까지 배운 단계 <span style="font-weight: 400; color: #5D646E">(선택)</span></legend>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 6px">
<sc-for list="{{ stages }}" as="g" hint-placeholder-count="4"><button type="button" aria-pressed="{{ g.on }}" onClick="{{ g.pick }}" style="{{ g.style }}">{{ g.label }}</button></sc-for>
</div>
</fieldset>
<div style="display: flex; flex-direction: column; gap: 8px"><label for="n-phone" style="font-size: 14px; font-weight: 600">학부모님 연락처</label><input id="n-phone" class="num" inputmode="tel" maxlength="13" autocomplete="tel" value="{{ phone }}" onChange="{{ onPhone }}" placeholder="010-0000-0000" style="{{ phoneStyle }}"><sc-if value="{{ phoneErr }}" hint-placeholder-val="{{ false }}"><span role="alert" style="font-size: 13px; color: #B3261E">{{ phoneErrText }}</span></sc-if></div>
<button type="button" onClick="{{ submit }}" disabled="{{ sending }}" style="display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 56px; border: 0; background: #0B7A55; color: #FFFFFF; font: inherit; font-size: 17px; font-weight: 700; cursor: pointer">
<sc-if value="{{ sending }}" hint-placeholder-val="{{ false }}"><span aria-hidden="true" style="width: 16px; height: 16px; border: 2px solid rgba(255,255,255,0.4); border-top-color: #FFFFFF; animation: spin 0.8s linear infinite; box-sizing: border-box"></span></sc-if>
{{ submitLabel }}
</button>
</div>
</sc-if>
</div>
</section>
''' + FOOT
APPLYJS = '''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { name: '', phone: '', grade: '중2', stage: '모름', form: 'idle', nameErr: false, phoneErr: '' }; }
  renderVals() {
    const s = this.state;
    const opt = (on) => 'min-height: 48px; padding: 0 4px; font: inherit; font-size: 15px; cursor: pointer; transition: background .2s, color .2s; ' + (on ? 'background: #111418; color: #FFFFFF; font-weight: 700; border: 1px solid #111418' : 'background: #FFFFFF; color: #111418; border: 1px solid #C9CED5');
    const field = (err) => 'min-height: 52px; box-sizing: border-box; padding: 0 16px; background: #FFFFFF; color: #111418; font-size: 16px; border: 1px solid ' + (err ? '#B3261E' : '#C9CED5');
    const grades = ['초5', '초6', '중1', '중2', '중3', '고1'].map((g) => ({ label: g, on: s.grade === g ? 'true' : 'false', style: opt(s.grade === g), pick: () => this.setState({ grade: g }) }));
    const stages = ['모름', '중등과학', '통합과학', '과탐Ⅰ'].map((g) => ({ label: g, on: s.stage === g ? 'true' : 'false', style: opt(s.stage === g), pick: () => this.setState({ stage: g }) }));
    const submit = () => {
      if (this.state.form !== 'idle') return;
      const nm = (this.state.name || '').trim();
      const d = (this.state.phone || '').replace(/\\D/g, '');
      const phoneErr = d.length === 0 ? '연락처를 입력해 주세요.' : d.length < 10 ? '번호가 짧아요. 010으로 시작하는 11자리인지 확인해 주세요.' : '';
      if (!nm || phoneErr) { this.setState({ nameErr: !nm, phoneErr }); return; }
      this.setState({ form: 'sending', nameErr: false, phoneErr: '' });
      setTimeout(() => this.setState({ form: 'done' }), 1200);
    };
    const sending = s.form === 'sending'; const nm = (s.name || '').trim();
    return {
      grades, stages, name: s.name, phone: s.phone,
      onName: (e) => this.setState({ name: e.target.value, nameErr: false }),
      onPhone: (e) => { const d = e.target.value.replace(/\\D/g, '').slice(0, 11); const f = d.length < 4 ? d : d.length < 8 ? d.slice(0, 3) + '-' + d.slice(3) : d.slice(0, 3) + '-' + d.slice(3, 7) + '-' + d.slice(7); this.setState({ phone: f, phoneErr: '' }); },
      nameErr: s.nameErr, nameStyle: field(s.nameErr), phoneErr: !!s.phoneErr, phoneErrText: s.phoneErr, phoneStyle: field(!!s.phoneErr),
      submit, sending, submitLabel: sending ? '신청하는 중…' : '상담 신청하기',
      done: s.form === 'done', open: s.form !== 'done',
      doneTitle: (nm || '학생') + ' 학생 상담 신청이 접수됐어요',
      doneBody: s.grade + ' · ' + (s.stage === '모름' ? '단계는 상담 때 확인' : s.stage + '까지 학습') + '으로 접수했습니다. ' + s.phone + ' 번호로 원장이 직접 연락드립니다.',
      reset: () => this.setState({ form: 'idle', name: '', phone: '' })
    };
  }
}'''
build('NmApply','상담 신청 · 네모과학',1440,1500,APPLY,APPLYJS)
