import re, subprocess, os
import mobile, sharednav
P = 'dc/'
MAP = {'NmHome':'index','NmCurriculum':'curriculum','NmClass':'class','NmHigh':'high','NmAbout':'about','NmNotice':'notice','NmLetter':'letter','NmApply':'apply'}
T = {'NmHome':'주광호샘의 네모과학','NmCurriculum':'커리큘럼 · 네모과학','NmClass':'수업 방식 · 네모과학','NmHigh':'고등부 · 입시 · 네모과학','NmAbout':'원장 소개 · 네모과학','NmNotice':'공지 · 네모과학','NmLetter':'네모 레터 · 네모과학','NmApply':'상담 신청 · 네모과학'}
def body_of(name):
    s = open(P+name+'.dc.html').read()
    return re.sub(r'<helmet>.*?</helmet>', '', re.search(r'<x-dc>(.*)</x-dc>', s, re.S).group(1), flags=re.S)
nav_t = mobile.patch_nav(body_of('NmNav')); foot = body_of('NmFooter')
L = [('home','홈','NmHome.dc.html'),('curriculum','커리큘럼','NmCurriculum.dc.html'),('class','수업 방식','NmClass.dc.html'),('high','고등부 · 입시','NmHigh.dc.html'),('about','원장 소개','NmAbout.dc.html'),('notice','공지','NmNotice.dc.html'),('letter','네모 레터','NmLetter.dc.html')]
def nav(a):
    links = ''.join(f'<a href="{h}" style="padding: 10px 12px; ' + ('color: #FFFFFF; font-weight: 700; background: #111418' if k == a else 'color: #5D646E') + '"' + (' aria-current="page"' if k == a else '') + f'>{lab}</a>' for k, lab, h in L)
    return re.sub(r'<sc-for list="\{\{ links \}\}".*?</sc-for>', links, nav_t, flags=re.S).replace('@@BURGER@@', mobile.burger(a))
os.makedirs('nemo', exist_ok=True)
for name in MAP:
    s = open(P+name+'.dc.html').read()
    if name == 'NmHome': s = mobile.patch_home(s)
    s = s.replace('</helmet>', mobile.CSS + '\n</helmet>', 1)
    if name != 'NmHome': s = s.replace('</helmet>', sharednav.css() + '\n</helmet>', 1)
    s = re.sub(r'<dc-import name="NmNav" active="(\w+)"[^>]*></dc-import>', lambda m: sharednav.card(m.group(1)), s)
    s = re.sub(r'<dc-import name="NmFooter"[^>]*></dc-import>', foot, s)
    s = s.replace('/_blob/e203d5612b047ae2e1921088771a5e58', 'images/jkh.png').replace('/_blob/8a848b14617252d4f5772e03967995e6', 'images/shadow.png')
    for k, v in MAP.items(): s = s.replace(k + '.dc.html', v + '.html')
    tmp = f'/tmp/{name}.dc.html'; open(tmp, 'w').write(s)
    subprocess.run(['python3', 'build.py', tmp, f'nemo/{MAP[name]}.html', T[name]], check=True, stdout=subprocess.DEVNULL)
    if name != 'NmHome':
        o = f'nemo/{MAP[name]}.html'; h = open(o).read(); assert h.count('</body>') == 1
        open(o, 'w').write(h.replace('</body>', sharednav.SCRIPT + '\n</body>'))
print(sorted(os.listdir('nemo')))
