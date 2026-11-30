# Shared nav card: inner pages get the same nav card as home (top row, 7 tabs, dropdowns, phone hamburger).
# Built at export from home's own template so the two can't drift. Dropdowns on inner pages are driven by a
# small script that only sets <html data-nm-open="..."> — the runtime never patches <html>, so state survives re-renders.
import re, json
import mobile


def _home():
    return open('dc/NmHome.dc.html').read()


def _menu():
    s = _home()
    m = re.search(r'const M = (\[.*?\n    \]);', s, re.S)
    return json.loads(m.group(1).replace("'", '"'))


def _top_row():
    s = _home()
    a = s.index('<div style="display: flex; align-items: stretch; border-bottom: 1px solid #E3E6EA; height: 44px">')
    b = s.index('</div>\n<nav aria-label="주 메뉴"', a)
    return s[a:b]  # without the closing </div>, so the burger can go in


TAB = ('min-height: 44px; border: 0; {bl}font: inherit; font-size: 13px; font-weight: 700; letter-spacing: 0.02em; cursor: pointer; '
       'transition: background .2s, color .2s; background: #FFFFFF; color: #111418{cur}')
CUR = '; box-shadow: inset 0 -3px 0 #0B7A55'


def card(active):
    M = _menu()
    tabs = ''.join(
        f'<button type="button" data-nm-tab="{k}" aria-expanded="false"' + (' aria-current="page"' if k == active else '') +
        f' style="{TAB.format(bl="border-left: 1px solid #E3E6EA; " if i else "", cur=CUR if k == active else "")}">{label}</button>'
        for i, (k, label, href, sub) in enumerate(M))
    drops = ''
    for i, (k, label, href, sub) in enumerate(M):
        links = ''.join(f'<a href="{h}" style="display: flex; align-items: center; gap: 10px; padding: 9px 0; font-size: 14px; color: #111418">'
                        f'<span aria-hidden="true" style="width: 5px; height: 5px; background: #111418"></span>{lab}</a>' for lab, h in sub)
        col = (f'grid-column: {i + 1} / span 1; padding: 14px 16px 18px; border-left: {"1px solid #E3E6EA" if i else "0"}; '
               'border-right: 1px solid #E3E6EA')
        drops += (f'<div class="shd" data-nm-drop="{k}" style="position: absolute; left: 0; right: 0; top: calc(100% + 8px); z-index: 5">'
                  '<div style="background: #FFFFFF; border: 1px solid #E3E6EA; border-radius: 16px; overflow: hidden; display: grid; '
                  f'grid-template-columns: repeat(7, minmax(0, 1fr))"><div style="{col}">{links}</div></div></div>')
    return ('<section class="nm-homenav" style="position: relative; z-index: 10; padding: 16px 12px 0; box-sizing: border-box; background: #FFFFFF">\n'
            '<div style="max-width: 1376px; margin: 0 auto; display: flex; flex-direction: column; gap: 14px">\n'
            '<div style="position: relative; z-index: 3">\n'
            '<div class="shd"><div class="nm-navcard" style="background: #FFFFFF; border: 1px solid #E3E6EA; border-radius: 18px; overflow: hidden">\n'
            + _top_row() + mobile.burger(active, 'nm-m-home') + '\n</div>\n'
            '<nav class="nm-tabs" aria-label="주 메뉴" style="display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">'
            + tabs + '</nav>\n</div></div>\n' + drops + '\n</div>\n</div>\n</section>')


def css():
    M = _menu()
    on = ','.join(f'html[data-nm-open="{k}"] [data-nm-tab="{k}"]' for k, *_ in M)
    show = ','.join(f'html[data-nm-open="{k}"] [data-nm-drop="{k}"]' for k, *_ in M)
    return ('<style>[data-nm-drop]{display:none}' + show + '{display:block;animation:drop .25s cubic-bezier(.2,.7,.2,1) backwards}'
            + on + '{background:#111418!important;color:#FFFFFF!important}'
            'nav[aria-label="주 메뉴"] button{outline:none!important}</style>')


SCRIPT = '''<script>
(function () {
  var H = document.documentElement;
  function set(k) {
    if (k) H.setAttribute('data-nm-open', k); else H.removeAttribute('data-nm-open');
    var b = document.querySelectorAll('[data-nm-tab]');
    for (var i = 0; i < b.length; i++) b[i].setAttribute('aria-expanded', b[i].getAttribute('data-nm-tab') === k ? 'true' : 'false');
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-nm-tab]');
    if (!t) return;
    var k = t.getAttribute('data-nm-tab');
    set(H.getAttribute('data-nm-open') === k ? null : k);
  });
  document.addEventListener('pointerdown', function (e) {
    if (H.hasAttribute('data-nm-open') && !(e.target.closest && e.target.closest('[data-nm-tab], [data-nm-drop]'))) set(null);
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(null); });
})();
</script>'''
