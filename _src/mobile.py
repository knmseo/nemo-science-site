# Mobile layer for 네모과학 — applied in site_nemo.py at export time (desktop templates untouched).
# Adapted from reference/jomath_mobile.py: <details> hamburger + media rules at <=900px.

LINKS = [('home', '홈', 'NmHome.dc.html'), ('curriculum', '커리큘럼', 'NmCurriculum.dc.html'), ('class', '수업 방식', 'NmClass.dc.html'),
         ('high', '고등부 · 입시', 'NmHigh.dc.html'), ('about', '원장 소개', 'NmAbout.dc.html'), ('notice', '공지', 'NmNotice.dc.html'), ('letter', '네모 레터', 'NmLetter.dc.html')]

BURGER_SVG = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" '
              'stroke-linecap="square" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>')


def burger(active, cls=''):
    links = ''.join(f'<a href="{h}"' + (' aria-current="page"' if k == active else '') +
                    f'><span aria-hidden="true"></span>{lab}</a>' for k, lab, h in LINKS)
    return (f'<details class="nm-m {cls}"><summary aria-label="메뉴 열기">{BURGER_SVG}</summary>'
            f'<nav class="nm-panel shd" aria-label="모바일 메뉴"><div class="nm-panel-in">{links}'
            '<a class="nm-panel-cta" href="NmApply.dc.html">상담 신청 →</a>'
            '<a class="nm-panel-tel num" href="tel:01095777469">전화 010-9577-7469</a></div></nav></details>')


def patch_nav(nav_t):
    """Shared NmNav header (inner pages): hooks + hamburger."""
    nav_t = nav_t.replace('<header style=', '<header class="nm-top" style=', 1)
    nav_t = nav_t.replace('<nav style=', '<nav class="nm-links" style=', 1)
    i = nav_t.rindex('</div>\n</header>')
    return nav_t[:i] + '@@BURGER@@' + nav_t[i:]


def patch_home(s):
    """Home page: hooks on the nav card and bento boxes + hamburger in the nav card's top row."""
    R = [
        ('<section style="position: relative; z-index: 10; padding: 16px 12px 0; box-sizing: border-box; background: #F3F4F6">',
         '<section class="nm-homenav" style="position: relative; z-index: 10; padding: 16px 12px 0; box-sizing: border-box; background: #F3F4F6">'),
        ('<div class="shd"><div style="background: #FFFFFF; border: 1px solid #E3E6EA; border-radius: 18px; overflow: hidden">',
         '<div class="shd"><div class="nm-navcard" style="background: #FFFFFF; border: 1px solid #E3E6EA; border-radius: 18px; overflow: hidden">'),
        ('<div class="stagger" style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-auto-rows: 236px',
         '<div class="stagger nm-bento" style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-auto-rows: 236px'),
        ('<div class="shd" style="grid-column: 1 / span 4; grid-row: 1 / span 3;', '<div class="shd nm-hero" style="grid-column: 1 / span 4; grid-row: 1 / span 3;'),
        ('<a class="shd" href="NmApply.dc.html" style="grid-column: 1 / span 4; grid-row: 4;', '<a class="shd nm-cta" href="NmApply.dc.html" style="grid-column: 1 / span 4; grid-row: 4;'),
        ('<div class="shd" style="grid-column: 1 / span 2; grid-row: 5 / span 2;', '<div class="shd nm-notice" style="grid-column: 1 / span 2; grid-row: 5 / span 2;'),
        ('<a class="shd" href="NmCurriculum.dc.html" style="grid-column: 3', '<a class="shd nm-cur" href="NmCurriculum.dc.html" style="grid-column: 3'),
        ('<a class="shd" href="NmAbout.dc.html" style="grid-column: 1', '<a class="shd nm-about" href="NmAbout.dc.html" style="grid-column: 1'),
        ('<a class="shd" href="NmClass.dc.html" style="grid-column: 3', '<a class="shd nm-class" href="NmClass.dc.html" style="grid-column: 3'),
        ('<a class="shd" href="NmHigh.dc.html" style="grid-column: 3', '<a class="shd nm-high" href="NmHigh.dc.html" style="grid-column: 3'),
    ]
    for a, b in R:
        assert s.count(a) == 1, ('home hook not found', a[:80])
        s = s.replace(a, b)
    a = '</svg></a>\n</div>\n<nav aria-label="주 메뉴"'
    assert s.count(a) == 1, 'home nav row not found'
    return s.replace(a, '</svg></a>' + burger('home', 'nm-m-home') + '\n</div>\n<nav class="nm-tabs" aria-label="주 메뉴"')


CSS = '''<style>
.nm-m{display:none;position:relative}
.nm-m summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#111418}
.nm-m summary::-webkit-details-marker{display:none}
.nm-m:not(.nm-m-home) summary{width:42px;height:42px;border-radius:10px;border:1px solid #111418;box-sizing:border-box}
.nm-m[open]:not(.nm-m-home) summary{background:#111418;color:#FFFFFF}
.nm-m-home summary{width:44px;height:44px;border-left:1px solid #E3E6EA;box-sizing:border-box}
.nm-m-home[open] summary{background:#111418;color:#FFFFFF}
.nm-panel{position:absolute;right:0;top:calc(100% + 10px);z-index:50;width:min(300px,calc(100vw - 24px));animation:drop .22s cubic-bezier(.2,.7,.2,1) backwards}
.nm-panel-in{box-sizing:border-box;background:#FFFFFF;border:1px solid #E3E6EA;border-radius:16px;padding:8px;display:flex;flex-direction:column}
.nm-m-home .nm-panel{right:-1px}
.nm-panel a{display:flex;align-items:center;gap:12px;padding:13px 12px;border-radius:10px;font-size:16px;font-weight:600;color:#111418}
.nm-panel a>span{width:6px;height:6px;border-radius:2px;background:#C9CED5;flex-shrink:0}
.nm-panel a[aria-current]{background:#F3F4F6;font-weight:800}
.nm-panel a[aria-current]>span{background:#0B7A55}
.nm-panel .nm-panel-cta{margin-top:6px;justify-content:center;background:#0B7A55;color:#FFFFFF;font-weight:800;padding:15px}
.nm-panel .nm-panel-tel{justify-content:center;font-size:14px;color:#5D646E;padding:11px}
@media (max-width: 900px){
 /* inner-page header: slim + sticky, links into hamburger */
 .nm-top{position:sticky;top:0;z-index:40;background:rgba(255,255,255,0.96)!important;-webkit-backdrop-filter:saturate(180%) blur(12px);backdrop-filter:saturate(180%) blur(12px)}
 .nm-top>div{padding:10px 16px!important;flex-wrap:nowrap!important}
 .nm-links{display:none!important}
 .nm-m{display:block}
 /* home nav card */
 .nm-homenav{position:sticky!important;top:0;z-index:40!important;padding:8px 12px 0!important}
 .nm-navcard{overflow:visible!important}
 .nm-navcard>div:first-child{border-bottom:0!important}
 .nm-navcard>div:first-child>a:first-child{border-radius:17px 0 0 17px}
 .nm-navcard>div:first-child>a[aria-label="상담 신청"]{display:none!important}
 .nm-navcard>div:first-child>span{font-size:15px!important;padding:0 12px!important}
 .nm-tabs,.nm-homenav [style*="top: calc(100% + 8px)"]{display:none!important}
 /* home bento -> single column */
 .nm-bento{grid-template-columns:minmax(0,1fr)!important;grid-auto-rows:auto!important;gap:12px!important}
 .nm-bento>*{grid-column:1 / -1!important;grid-row:auto!important}
 [style*="padding: 14px 12px 104px"]{padding:12px 12px 56px!important}
 .nm-hero{height:min(560px,calc(100svh - 80px))}
 .nm-hero a[aria-label="공지사항"]{top:12px!important;left:12px!important;right:12px!important}
 .nm-hero [style*="left: 32px; right: 32px; bottom: 28px"]{left:20px!important;right:20px!important;bottom:20px!important;gap:18px!important}
 .nm-hero h1{font-size:clamp(48px,15vw,68px)!important}
 .nm-hero [style*="left: 32px"] > a{width:100%;justify-content:center;box-sizing:border-box}
 .nm-cta{padding:24px 20px!important;gap:20px!important}
 .nm-cta strong{font-size:24px!important}
 .nm-cta>span:last-child{width:100%;display:grid!important;grid-template-columns:minmax(0,1fr);gap:8px!important}
 .nm-cta>span:last-child>span{justify-content:center;padding:16px!important;font-size:16px!important}
 .nm-notice,.nm-cur,.nm-class,.nm-high{padding:22px 20px!important}
 .nm-notice strong{font-size:22px!important}
 .nm-notice [style*="grid-template-columns: 64px"]{grid-template-columns:auto minmax(0,1fr)!important;gap:12px!important;padding:15px 0!important}
 .nm-notice [style*="grid-template-columns: 64px"]>span:nth-child(3){display:none}
 .nm-notice [style*="grid-template-columns: 64px"]>span:nth-child(2){font-size:16px!important}
 .nm-cur strong[style*="font-size: 24px"]{font-size:22px!important}
 .nm-cur [style*="min-height: 210px"]{flex-direction:column!important;min-height:0!important;gap:6px!important}
 .nm-cur [style*="min-height: 210px"]>span:not([aria-hidden]){padding:14px 16px!important;gap:4px!important;display:grid!important;grid-template-columns:minmax(0,1fr) auto;column-gap:12px!important;align-items:baseline}
 .nm-cur [style*="min-height: 210px"]>span:not([aria-hidden])>:nth-child(1){grid-column:1 / -1}
 .nm-cur [style*="min-height: 210px"]>span:not([aria-hidden])>strong{font-size:20px!important}
 .nm-cur [style*="min-height: 210px"]>span:not([aria-hidden])>:nth-child(3){grid-column:1 / -1;grid-row:3}
 .nm-cur [style*="min-height: 210px"]>span:not([aria-hidden])>:nth-child(4){margin:0!important;grid-row:2;grid-column:2;text-align:right}
 .nm-cur [style*="min-height: 210px"]>span[aria-hidden]{transform:rotate(90deg);height:20px}
 .nm-cur>span:last-child{flex-wrap:wrap;gap:8px}
 .nm-about{grid-template-columns:minmax(0,1fr)!important}
 .nm-about>span:last-child{order:-1;height:260px}
 .nm-about>span:first-child{padding:22px 20px!important}
 .nm-about>span:first-child>span:last-child{margin-top:8px!important}
 .nm-class [style*="repeat(4, minmax(0, 1fr)); gap: 8px"]{grid-template-columns:repeat(2,minmax(0,1fr))!important}
 /* inner pages */
 [style*="padding: 72px 32px 48px"]{padding:36px 20px 28px!important;gap:18px!important}
 [style*="padding: 72px 32px;"],[style*="padding: 88px 32px;"],[style*="padding: 72px 32px\\""]{padding:44px 20px!important}
 [style*="padding: 72px 32px 104px"],[style*="padding: 56px 32px 104px"],[style*="padding: 56px 32px 88px"]{padding:36px 20px 56px!important}
 [style*="padding: 0 32px 88px"]{padding:0 20px 48px!important}
 [style*="minmax(360px, 1fr)"],[style*="minmax(340px, 1fr)"],[style*="minmax(320px, 1fr)"],[style*="minmax(300px, 1fr)"]{grid-template-columns:minmax(0,1fr)!important}
 [style*="gap: 48px"],[style*="gap: 56px"]{gap:28px!important}
 main [style*="padding: 48px;"],main [style*="padding: 36px;"],main [style*="padding: 32px;"]{padding:22px 20px!important}
 main [style*="padding: 48px\\""],main [style*="padding: 36px\\""],main [style*="padding: 32px\\""]{padding:22px 20px!important}
 main [style*="padding: 18px 28px"]{padding:16px 18px!important}
 main [style*="padding: 0 0 28px 72px"]{padding:0 0 20px 18px!important}
 main [style*="grid-template-columns: 24px 120px"]{grid-template-columns:16px 84px minmax(0,1fr)!important}
 main [style*="min-height: 420px"]{min-height:0!important}
 main [style*="aspect-ratio: 1 / 1"][style*="padding"]:not([style*="padding: 20px"]){aspect-ratio:auto!important;min-height:200px}
 main h1:not([style*="Black Han"]){font-size:clamp(30px,8.6vw,38px)!important}
 main h2{font-size:clamp(24px,6.6vw,30px)!important}
 main p[style*="font-size: 18px"]{font-size:16px!important}
 main [role="tablist"]{align-self:stretch!important;display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))}
 main [role="tablist"]>button{padding-left:6px!important;padding-right:6px!important;font-size:14px!important;text-align:center;justify-content:center}
 main strong.num[style*="font-size: 44px"]{white-space:nowrap;font-size:38px!important}
 [style*="padding: 40px 32px 0"]{padding:28px 20px 0!important}
 [style*="padding: 20px 32px 56px"]{padding:16px 20px 40px!important}
 [style*="padding: 0 32px 104px"]{padding:0 20px 56px!important}
 [style*="padding: 40px 32px 72px"]{padding:24px 20px 48px!important}
 main [style*="min-height: 280px"]{min-height:0!important;padding:22px 20px!important}
 .nm-feat>span:first-child{min-height:190px!important;padding:22px 20px!important}
 .nm-feat>span:last-child{padding:22px 20px!important}
 footer>div{padding:32px 20px!important;gap:24px!important}
}
@media (min-width: 601px) and (max-width: 900px){
 .nm-bento{grid-template-columns:repeat(2,minmax(0,1fr))!important}
 .nm-hero,.nm-cta,.nm-about{grid-column:1 / -1!important}
 .nm-bento>.nm-notice,.nm-bento>.nm-cur,.nm-bento>.nm-class,.nm-bento>.nm-high{grid-column:auto!important}
 .nm-cta>span:last-child{width:auto;display:flex!important}
 .nm-about{grid-template-columns:minmax(0,1fr) minmax(0,1fr)!important}
 .nm-about>span:last-child{order:0;height:auto;min-height:280px}
}
</style>'''
