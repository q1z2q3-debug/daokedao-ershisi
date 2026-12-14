import os, subprocess
D = '/home/user/Doubao/chats/38458672900327170/daokedao-ershisi/docs/fig'
PAPER='#F7F4EE'; PAPER2='#F1ECE0'; INK='#25211D'; INK2='#5A5348'; RED='#994433'; LINE='#D6CEBE'

def frame():
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="540" viewBox="0 0 760 540" '
            'font-family="Songti SC,Noto Serif CJK SC,STSong,serif">\n'
            f'<rect width="760" height="540" fill="{PAPER}"/>\n'
            f'<rect x="10" y="16" width="740" height="508" fill="none" stroke="{LINE}" stroke-width="1.2"/>\n'
            f'<rect x="22" y="28" width="716" height="484" fill="none" stroke="{LINE}" stroke-width="0.8"/>\n')

def head(t, s):
    p = frame()
    p += f'<text x="380.0" y="56" font-size="19" fill="{INK}" text-anchor="middle" letter-spacing="2">{t}</text>\n'
    p += f'<text x="380.0" y="76" font-size="11.5" fill="{INK2}" text-anchor="middle" letter-spacing="1">{s}</text>\n'
    p += f'<line x1="60" y1="88" x2="700" y2="88" stroke="{RED}" stroke-width="1.1"/>\n'
    return p

def rows(items, top=104, rh=68, lab=96):
    p = ''
    for i, (k, txt) in enumerate(items):
        y = top + i * rh
        p += f'<rect x="60" y="{y}" width="{lab}" height="54" fill="{PAPER2}" stroke="{LINE}" stroke-width="0.6"/>\n'
        p += f'<text x="{60+lab/2}" y="{y+33}" font-size="14" fill="{RED}" text-anchor="middle" letter-spacing="2">{k}</text>\n'
        p += f'<text x="{60+lab+16}" y="{y+32}" font-size="12.5" fill="{INK}">{txt}</text>\n'
    return p

def three(cells, top=104, rh=214):
    p = ''
    n = len(cells); w = 640.0 / n
    for i, (k, lines) in enumerate(cells):
        x = 60 + i * w
        p += f'<rect x="{x}" y="{top}" width="{w-3}" height="{rh}" fill="none" stroke="{LINE}" stroke-width="1"/>\n'
        p += f'<text x="{x+(w-3)/2}" y="{top+26}" font-size="13" fill="{RED}" text-anchor="middle" letter-spacing="1">{k}</text>\n'
        p += f'<line x1="{x+20}" y1="{top+36}" x2="{x+w-23}" y2="{top+36}" stroke="{LINE}" stroke-width="0.6"/>\n'
        for j, l in enumerate(lines):
            p += f'<text x="{x+12}" y="{top+62+j*30}" font-size="11.6" fill="{INK}">{l}</text>\n'
    return p

def foot(p, f):
    p += f'<line x1="60" y1="466" x2="700" y2="466" stroke="{LINE}" stroke-width="0.8" stroke-dasharray="4 5"/>\n'
    p += f'<text x="380.0" y="486" font-size="11" fill="{RED}" text-anchor="middle" letter-spacing="1">{f}</text>\n'
    return p + '</svg>\n'

def save(name, _, svg):
    sp = os.path.join(D, name + '.svg')
    open(sp, 'w', encoding='utf-8').write(svg)
    subprocess.run(['python3', '-c',
        f'import cairosvg;cairosvg.svg2png(url="{sp}",write_to="{os.path.join(D,name+".png")}",output_width=760)'],
        check=True)
    print('ok', name)
