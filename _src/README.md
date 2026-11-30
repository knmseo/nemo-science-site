# 네모과학 site source

Not served (Jekyll skips `_` folders). Run everything from this `_src/` folder.

- `pages/mk.py` – shared page template (fonts, shadow CSS, `HEAD`); `pages/soften.py` – rounded corners + `.shd` panel wrapping.
- `pages/p1.py` NmHome · `p2.py` NmCurriculum, NmClass · `p3.py` NmHigh, NmAbout, NmNotice · `p4.py` NmApply.
  `python3 pages/p1.py` regenerates `dc/NmHome.dc.html` (template-format pages: `{{ }}` holes, `sc-for`, `sc-if`, `dc-import`, a `DCLogic` class).
- `dc/NmNav.dc.html`, `dc/NmFooter.dc.html` – shared nav/footer (hand-edited).
- `site_nemo.py` – turns `dc/*.dc.html` into static pages in `nemo/` via `build.py` (vanilla runtime that patches the DOM in place and handles Korean IME input).
  Then copy `nemo/*.html` to the repo root and push.
- `pages/p5.py` – 네모 레터 (`letter.html`): blog + newsletter signup. Posts live in the `POSTS` array at the top of its script (`## ` starts a subheading, text in `[ ]` renders grey as a placeholder). Each post opens at `letter.html#<id>`; `#subscribe` jumps to the signup box. The signup, like the 상담 신청 form, only shows a success message — it is not connected to a mailing service yet.
- `mobile.py` – mobile layer, applied by `site_nemo.py` at export (desktop templates untouched): `<details>` hamburger in the inner-page header and in the home nav card (replaces the 6-tab row), slim sticky header, and media rules — ≤900px collapses the bento to 1 column and shrinks padding/headings; 601–900px uses a 2-column bento. Hooks are `nm-*` classes added by string replacement (`patch_home` asserts each hook matches once — if a template change breaks one, the build stops).
- `reference/jomath_mobile.py` – the 조경래 수학 original that `mobile.py` was adapted from.
