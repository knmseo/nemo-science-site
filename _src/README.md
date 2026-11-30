# 네모과학 site source

Not served (Jekyll skips `_` folders). Run everything from this `_src/` folder.

- `pages/mk.py` – shared page template (fonts, shadow CSS, `HEAD`); `pages/soften.py` – rounded corners + `.shd` panel wrapping.
- `pages/p1.py` NmHome · `p2.py` NmCurriculum, NmClass · `p3.py` NmHigh, NmAbout, NmNotice · `p4.py` NmApply.
  `python3 pages/p1.py` regenerates `dc/NmHome.dc.html` (template-format pages: `{{ }}` holes, `sc-for`, `sc-if`, `dc-import`, a `DCLogic` class).
- `dc/NmNav.dc.html`, `dc/NmFooter.dc.html` – shared nav/footer (hand-edited).
- `site_nemo.py` – turns `dc/*.dc.html` into static pages in `nemo/` via `build.py` (vanilla runtime that patches the DOM in place and handles Korean IME input).
  Then copy `nemo/*.html` to the repo root and push.
- `reference/jomath_mobile.py` – the mobile CSS + hamburger nav used on the 조경래 수학 site, as a starting point if 네모과학 gets the same treatment.
