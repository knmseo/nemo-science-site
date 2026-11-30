import json
IMG = '/_blob/e203d5612b047ae2e1921088771a5e58'
HEAD = '''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Noto+Sans+KR:wght@400;500;700;800&family=Black+Han+Sans&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#FFFFFF;color:#111418;font-family:Inter,"Noto Sans KR",system-ui,sans-serif;word-break:keep-all;-webkit-font-smoothing:antialiased}}
h1,h2,h3{{text-wrap:balance;margin:0;letter-spacing:-0.035em}}
p{{text-wrap:pretty;margin:0}}
a{{color:#0B7A55;text-decoration:none}}a:hover{{color:#08603F}}
input,select{{font:inherit}}
input:focus,select:focus,button:focus-visible{{outline:2px solid #0B7A55;outline-offset:2px}}
nav[aria-label="주 메뉴"] button{{outline:none!important}}
.num{{font-variant-numeric:tabular-nums}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes rise{{from{{opacity:0;transform:translateY(18px)}}to{{opacity:1;transform:none}}}}
@keyframes drop{{from{{opacity:0;transform:translateY(-8px)}}to{{opacity:1;transform:none}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.6)}}to{{opacity:1;transform:none}}}}
.enter>*{{animation:rise .6s cubic-bezier(.2,.7,.2,1) backwards}}
.enter>*:nth-child(2){{animation-delay:.08s}}.enter>*:nth-child(3){{animation-delay:.16s}}.enter>*:nth-child(n+4){{animation-delay:.24s}}
.stagger>*{{animation:rise .45s cubic-bezier(.2,.7,.2,1) backwards}}
.stagger>*:nth-child(2){{animation-delay:.05s}}.stagger>*:nth-child(3){{animation-delay:.1s}}.stagger>*:nth-child(4){{animation-delay:.15s}}.stagger>*:nth-child(n+5){{animation-delay:.2s}}
{SHDCSS}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important;transition:none!important}}}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
{script}
</script>
</body>
</html>
'''
NAV = lambda k: f'<dc-import name="NmNav" active="{k}" hint-size="100%,72px"></dc-import>'
FOOT = '<dc-import name="NmFooter" hint-size="100%,200px"></dc-import>'
SQ = lambda size=10, color='#0B7A55': f'<span aria-hidden="true" style="display: inline-block; width: {size}px; height: {size}px; background: {color}; flex-shrink: 0"></span>'
def HEADER(kicker, title, sub, right=''):
    return f'''<section style="max-width: 1200px; margin: 0 auto; box-sizing: border-box; padding: 72px 32px 48px; display: grid; grid-template-columns: repeat(auto-fit, minmax(360px, 1fr)); gap: 32px; align-items: end; border-bottom: 1px solid #E3E6EA">
<div style="display: flex; flex-direction: column; gap: 16px"><span style="display: inline-flex; align-items: center; gap: 10px; font-size: 14px; font-weight: 700; color: #0B7A55">{SQ()}{kicker}</span>
<h1 style="font-size: clamp(40px, 5vw, 60px); line-height: 1.1; font-weight: 800; letter-spacing: -0.045em">{title}</h1></div>
<div style="display: flex; flex-direction: column; gap: 16px"><p style="font-size: 18px; line-height: 1.7; color: #5D646E">{sub}</p>{right}</div>
</section>'''
def build(name, title, w, h, body, script, extra=None):
    import re
    body = re.sub(r'(?<!\{)\{ ([\w$.]+) \}(?!\})', r'{{ \1 }}', body)
    if '<dc-import name="NmNav"' in body and '<dc-import name="NmFooter"' in body:
        a = body.index('</dc-import>') + len('</dc-import>'); b = body.rindex('<dc-import name="NmFooter"')
        body = body[:a] + '\n<main class="enter">' + body[a:b] + '</main>\n' + body[b:]
    from soften import soften, CSS
    body, script = soften(body, script)
    props = dict(extra or {}); props['$preview'] = {'width': w, 'height': h}
    p = json.dumps(props, ensure_ascii=False).replace("'", "&#39;")
    open(f'dc/{name}.dc.html', 'w').write(HEAD.format(title=title, body=body, props=p, script=script, SHDCSS=CSS))
EMPTY_JS = 'class Component extends DCLogic {\n  renderVals() { return {}; }\n}'
