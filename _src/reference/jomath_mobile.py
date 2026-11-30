CSS = '''<style>
.jn{position:sticky;top:0;z-index:40;background:rgba(255,255,255,0.94);backdrop-filter:saturate(180%) blur(12px);-webkit-backdrop-filter:saturate(180%) blur(12px);border-bottom:1px solid #ECECEF}
.jn-in{max-width:1200px;margin:0 auto;box-sizing:border-box;padding:10px 24px;display:flex;align-items:center;gap:12px}
.jn-logo{font-weight:800;font-size:17px;letter-spacing:-0.03em;color:#0A0A0B;margin-right:auto}
.jn-links{display:flex;align-items:center;gap:2px;font-size:14px}
.jn-links a{padding:8px 11px;border-radius:999px;color:#6B6B73}
.jn-links a[aria-current]{color:#0A0A0B;font-weight:700;background:#F4F4F6}
.jn-right{display:flex;align-items:center;gap:6px}
.jn-cta{background:#3355FF;color:#FFFFFF!important;font-weight:700;font-size:14px;padding:9px 16px;border-radius:999px}
.jn-m{display:none;position:relative}
.cm-season{display:none}
@keyframes growy{from{transform:scaleY(0)}}
.jn-m summary{list-style:none;width:40px;height:40px;border-radius:12px;display:flex;align-items:center;justify-content:center;cursor:pointer;background:#F4F4F6}
.jn-m summary::-webkit-details-marker{display:none}
.jn-panel{position:absolute;right:0;top:48px;width:min(280px,calc(100vw - 32px));background:#FFFFFF;border-radius:18px;box-shadow:0 18px 48px rgba(10,10,11,0.18);padding:8px;display:flex;flex-direction:column;animation:rise .25s cubic-bezier(.2,.7,.2,1) both}
.jn-panel a{padding:13px 14px;border-radius:12px;font-size:16px;color:#0A0A0B}
.jn-panel a[aria-current]{background:#F4F4F6;font-weight:700}
.jn-panel .jn-cta{margin-top:6px;text-align:center;font-size:16px;padding:14px}
@media (max-width: 900px){
 .jn-links,.jn-right>.jn-cta{display:none}
 .jn-m{display:block}
 .jn-in{padding:8px 16px}
 .jn-right [data-name]{display:none}
 [style*="padding: 72px 32px"],[style*="padding: 88px 32px"],[style*="padding: 96px 32px"],[style*="padding: 104px 32px"],[style*="padding: 64px 32px"]{padding:40px 18px!important}
 [style*="padding: 40px 32px"]{padding:24px 18px 16px!important}
 [style*="padding: 0 32px 104px"],[style*="padding: 0 32px 72px"],[style*="padding: 0 32px 96px"]{padding:0 18px 48px!important}
 [style*="padding: 0 32px 24px"]{padding:0 18px 16px!important}
 [style*="padding: 72px 32px 40px"],[style*="padding: 72px 32px 56px"]{padding:32px 18px 20px!important}
 [style*="padding: 56px"],[style*="padding: 48px"]{padding:24px!important}
 [style*="padding: 32px 32px"]{padding:20px!important}
 [style*="gap: 64px"],[style*="gap: 72px"],[style*="gap: 56px"],[style*="gap: 48px"]:not([style*="transition"]){gap:28px!important}
 [style*="minmax(3"],[style*="minmax(4"]{grid-template-columns:1fr!important}
 [style*="repeat(4, minmax(0, 1fr)); gap: 8px"]{grid-template-columns:repeat(2,minmax(0,1fr))!important}
 div:has(> [style*="min-width: 900px"]){display:none!important}
 [style*="min-width: 880px"]{min-width:0!important}
 [style*="flex: 1 1"],[style*="flex: 2 1"],[style*="flex: 3 1"]{min-width:0!important}
 table{table-layout:fixed} td,th{padding-left:10px!important;padding-right:10px!important;font-size:14px!important;word-break:keep-all}
 h1{font-size:clamp(30px,8.5vw,40px)!important;line-height:1.15!important}
 h2{font-size:clamp(22px,6vw,28px)!important}
 p{font-size:15px!important}
 [style*="minmax(250px, 1fr)"]{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:8px!important}
 a[style*="min-height: 180px"]{min-height:0!important;padding:16px!important;gap:6px!important;border-radius:16px!important}
 a[style*="min-height: 180px"]>span:nth-child(2){font-size:16px!important}
 a[style*="min-height: 180px"]>span:nth-child(3),a[style*="min-height: 180px"]>span:nth-child(4){display:none!important}
 a[style*="min-height: 180px"]>span:nth-child(1){font-size:12px!important}
 a[href*="youtube"]{gap:8px!important}
 button[aria-expanded][style*="grid-template-columns: 84px"]{grid-template-columns:auto minmax(0,1fr) 20px!important;gap:10px!important}
 button[aria-expanded][style*="grid-template-columns: 84px"]>span:nth-child(3){display:none}
 button[aria-expanded][style*="grid-template-columns: 72px"]{grid-template-columns:auto minmax(0,1fr) 20px!important;gap:10px!important}
 button[aria-expanded][style*="grid-template-columns: 72px"]>span:nth-child(3){display:none}
 [style*="padding: 0 0 24px 98px"],[style*="padding: 0 0 28px 88px"]{padding:0 0 20px!important}
 [style*="width: 240px; max-width: 100%"]{width:100%!important}
 footer [style*="padding: 24px 32px"],footer [style*="padding: 40px 32px"]{padding:28px 18px!important}
 .cm-panel{display:grid!important;grid-template-columns:6px minmax(0,1fr);grid-template-rows:repeat(4,auto);column-gap:12px!important;row-gap:8px!important}
 .cm-bars{grid-column:1;grid-row:1 / 5;display:grid!important;grid-template-rows:subgrid;grid-template-columns:1fr!important}
 .cm-bars>div{display:flex!important;gap:0!important}
 .cm-bars>div>div:first-child{display:none!important}
 .cm-bars>div>div:last-child{flex:1;width:6px;height:auto!important;transform-origin:top!important;animation-name:growy!important}
 .cm-cards{grid-column:2;grid-row:1 / 5;display:grid!important;grid-template-rows:subgrid;grid-template-columns:1fr!important}
 .cm-cards>li{position:relative;padding:14px 16px!important;gap:8px!important;border-radius:14px!important}
 .cm-cards>li>p{display:none}
 .cm-cards>li>h3{font-size:17px!important;padding-right:84px}
 .cm-cards>li>h3 br{display:none}
 .cm-cards>li>span:not(.cm-season){position:absolute;top:12px;right:12px;font-size:11px!important;padding:4px 8px!important}
 .cm-season{display:flex;gap:6px;align-items:baseline;font-size:12px;font-weight:700;opacity:.6}
 .cm-season>span{font-weight:500}
 .cm-cards>li>div span{font-size:12px!important;padding:4px 9px!important}
}
</style>'''
def nav_html(active, L, auth):
    links = ''.join(f'<a href="{h}"' + (' aria-current="page"' if k == active else '') + f'>{lab}</a>' for k, lab, h in L)
    burger = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#0A0A0B" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
    return (CSS + '<header class="jn"><div class="jn-in"><a class="jn-logo" href="JoHome.dc.html">조경래 수학</a>'
            f'<nav class="jn-links" aria-label="주 메뉴">{links}</nav>'
            f'<div class="jn-right">{auth}<a class="jn-cta" href="JoApply.dc.html">수강 신청</a>'
            f'<details class="jn-m"><summary aria-label="메뉴 열기">{burger}</summary><nav class="jn-panel" aria-label="모바일 메뉴">{links}<a class="jn-cta" href="JoApply.dc.html">수강 신청</a></nav></details>'
            '</div></div></header>')
