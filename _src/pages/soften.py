import re
SHADOW = '/_blob/8a848b14617252d4f5772e03967995e6'
CSS = ('.shd{position:relative}.shd::before{content:"";position:absolute;inset:-60px;border:0 solid transparent;'
       'border-image:url(' + SHADOW + ') 100 fill / 100px stretch;z-index:-1;pointer-events:none}'
       'section,footer,header,main{isolation:isolate}html,body{overflow-x:clip}')

def match_end(s, start, tag):
    depth = 0; i = start
    pat = re.compile(r'<(/?)' + tag + r'\b[^>]*?(/?)>')
    for m in pat.finditer(s, start):
        if m.group(1): depth -= 1
        elif not m.group(2): depth += 1
        if depth == 0: return m.end()
    raise ValueError('no end')

def wrap_panels(s):
    key = 'background: #111418; border: 1px solid #111418'
    hits = [m for m in re.finditer(r'<(div|ol|section)\b[^>]*style="[^"]*' + re.escape(key) + r'[^"]*"[^>]*>', s)]
    for m in reversed(hits):
        tag = m.group(1); end = match_end(s, m.start(), tag)
        open_tag = m.group(0)
        style = re.search(r'style="([^"]*)"', open_tag).group(1)
        moved = []
        for prop in ['flex: 0 0 100%;', 'flex: 2 1 560px;']:
            if prop in style: style = style.replace(prop, ''); moved.append(prop)
        style = style.replace(key, 'background: #111418; border: 1px solid #111418; border-radius: 18px; overflow: hidden')
        new_open = open_tag.replace(re.search(r'style="([^"]*)"', open_tag).group(1), style.strip())
        wstyle = ' '.join(moved) + (' min-width: 0;' if moved else '')
        inner = s[m.end():end].replace('; border-radius: 16px;', ';')
        s = s[:m.start()] + f'<div class="shd" style="{wstyle.strip()}">' + new_open + inner + '</div>' + s[end:]
    return s

def box_radius(m):
    n = int(m.group(1)); r = 10 if n >= 36 else 6 if n >= 18 else 2
    return m.group(0) + f' border-radius: {r}px;'

def soften(body, script):
    # square/2:1 tiles
    body = re.sub(r'aspect-ratio: (1 / 1|2 / 1);', r'aspect-ratio: \1; border-radius: 16px;', body)
    body = wrap_panels(body)
    # fixed-size boxes (number squares, icons, bullets)
    body = re.sub(r'width: (\d+)px; height: \1px;', box_radius, body)
    body = body.replace('width: 44px; height: 44px; border-radius: 10px; border-left', 'width: 44px; height: 44px; border-left')
    # pill-ish buttons / CTAs
    body = re.sub(r'(background: #(?:0B7A55|111418|E3F2EC); color: #(?:FFFFFF|0B7A55); font-weight: 700; padding: \d+px \d+px)', r'\1; border-radius: 10px', body)
    body = body.replace('style="display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 56px; border: 0; background: #0B7A55;', 'style="display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 56px; border: 0; border-radius: 12px; background: #0B7A55;')
    # tab groups
    body = body.replace('border: 1px solid #111418; align-self: flex-start', 'border: 1px solid #111418; border-radius: 12px; overflow: hidden; align-self: flex-start')
    # form box, CTA bands, quick-link grid
    body = body.replace('<div style="border: 2px solid #111418; padding: 32px; box-sizing: border-box">', '<div class="shd" style="border: 2px solid #111418; border-radius: 20px; background: #FFFFFF; padding: 32px; box-sizing: border-box">')
    body = body.replace('<div style="background: #111418; color: #FFFFFF; padding: 48px;', '<div class="shd" style="background: #111418; color: #FFFFFF; border-radius: 20px; padding: 48px;')
    body = body.replace('grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); border-top: 1px solid #111418; border-left: 1px solid #111418">', 'grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px">')
    body = body.replace('border-right: 1px solid #111418; border-bottom: 1px solid #111418; padding: 28px;', 'border: 1px solid #111418; padding: 28px;')
    body = re.sub(r'<a href="\{\{ q\.href \}\}" style="', '<a class="shd" href="{{ q.href }}" style="', body)
    body = body.replace('<div style="{{ s.box }}">', '<div class="shd" style="{{ s.box }}">')
    # home frame + hero
    body = body.replace('<div style="max-width: 1376px; margin: 0 auto; background: #FFFFFF; border: 1px solid #111418; position: relative">', '<div class="shd" style="max-width: 1376px; margin: 0 auto"><div style="background: #FFFFFF; border: 1px solid #111418; border-radius: 22px; overflow: hidden; position: relative">')
    # photos inside panels keep square crops; give standalone photo images rounded corners
    body = body.replace('object-position: 62% 50%; display: block"', 'object-position: 62% 50%; display: block; border-radius: inherit"')
    # ticker / topic tiles / textbook rows
    body = body.replace('background: #F4F5F7; display: flex; align-items: flex-end; padding: 14px;', 'background: #F4F5F7; border-radius: 12px; display: flex; align-items: flex-end; padding: 14px;')
    # JS style strings
    script = script.replace("'min-height: 52px; box-sizing: border-box; padding: 0 16px;", "'min-height: 52px; box-sizing: border-box; border-radius: 10px; padding: 0 16px;")
    script = script.replace("'min-height: 48px; padding: 0 4px;", "'min-height: 48px; padding: 0 4px; border-radius: 10px;")
    script = script.replace("'width: 40px; height: 40px; display: flex;", "'width: 40px; height: 40px; border-radius: 10px; display: flex;")
    script = script.replace("box: 'width: ' + size + 'px; height: ' + size + 'px; box-sizing: border-box;", "box: 'width: ' + size + 'px; height: ' + size + 'px; border-radius: ' + (14 + i * 4) + 'px; box-sizing: border-box;")
    script = script.replace("{ style: 'aspect-ratio: 1 / 1; transition:", "{ style: 'aspect-ratio: 1 / 1; border-radius: 12px; transition:")
    script = script.replace("dot: 'width: 12px; height: 12px; '", "dot: 'width: 12px; height: 12px; border-radius: 3px; '")
    return body, script
