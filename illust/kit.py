# 手繪風插圖的共用工具（2026-11-13）。
# 全站的插圖都用這套：深咖啡色描邊＋粉彩填色＋可愛臉，
# 再用 feTurbulence/feDisplacementMap 讓線條抖一點，看起來像手畫的。
# 景點不能用別人的照片，所以全部自己畫；角色 IP（吉伊卡哇、寶可夢、哆啦A夢、吉卜力等）不畫角色本人。
import os, math

INK = '#5a3d2b'
RED = '#e4625a'
GREEN = '#6bb38a'
DGREEN = '#3f8a63'
GOLD = '#f4c152'
CREAM = '#fff6e6'
BROWN = '#c48a5c'
DBROWN = '#9a6440'
NAVY = '#34416e'
PINK = '#f6a5ad'
SKY = '#dfeefa'
GRAY = '#cfd8e6'
WHITE = '#ffffff'
BRICK = '#d8705e'

def svg(name, w, h, label, body, bg=CREAM, frame=True, fx=''):
    # fx：會動的小東西（雪、星星、燈泡、眼睛、熱氣）放在手繪濾鏡外面的另一層，
    # 動起來不會每一格都重算 feTurbulence；頁面要加 .ill.fx 才會動（CSS 在 gen.py）。
    fid = f'hd-{name}'
    back = (f'<rect x="3" y="3" width="{w-6}" height="{h-6}" rx="22" fill="{bg}" '
            f'stroke="{INK}" stroke-width="2" stroke-dasharray="1 0"/>' if frame else '')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            + (f'role="img" aria-label="{label}">' if label else 'aria-hidden="true">')
            + f'<defs><filter id="{fid}" x="-5%" y="-5%" width="110%" height="110%">'
            '<feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="7"/>'
            '<feDisplacementMap in="SourceGraphic" scale="2.8"/></filter></defs>'
            f'<g filter="url(#{fid})" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
            f'{back}{body}</g>'
            + (f'<g class="fxl" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{fx}</g>' if fx else '')
            + '</svg>')


def face(x, y, s=1.0, blush=True):
    d = 5 * s
    out = (f'<g class="ey"><circle cx="{x-d}" cy="{y}" r="{2.1*s}" fill="{INK}" stroke="none"/>'
           f'<circle cx="{x+d}" cy="{y}" r="{2.1*s}" fill="{INK}" stroke="none"/></g>'
           f'<path d="M{x-2.6*s},{y+3.4*s} q{2.6*s},{2.8*s} {5.2*s},0" fill="none" stroke-width="{1.8*s}"/>')
    if blush:
        out += (f'<ellipse cx="{x-d-4*s}" cy="{y+3*s}" rx="{3*s}" ry="{1.8*s}" fill="{PINK}" stroke="none" opacity=".8"/>'
                f'<ellipse cx="{x+d+4*s}" cy="{y+3*s}" rx="{3*s}" ry="{1.8*s}" fill="{PINK}" stroke="none" opacity=".8"/>')
    return out


def snow(pts, r=2.4, col=WHITE):
    return ''.join(f'<circle class="sn" cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="none"/>' for x, y in pts)


def star(x, y, r=7, col=GOLD):
    p = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        p.append(f'{x + rr*math.cos(a):.1f},{y + rr*math.sin(a):.1f}')
    return f'<polygon class="tw" points="{" ".join(p)}" fill="{col}" stroke-width="1.6"/>'


def sparkle(x, y, r=5):
    return (f'<path class="tw" d="M{x},{y-r} L{x},{y+r} M{x-r},{y} L{x+r},{y}" stroke="{GOLD}" stroke-width="2"/>')


def tree(x, base, h=70, w=52, smile=True):
    # 三層圓角三角形的聖誕樹，頂上一顆星
    t = ''
    for i, (top, bot, ww) in enumerate([(0, .45, .62), (.25, .72, .82), (.5, 1.0, 1.0)]):
        y1 = base - h + h * top
        y2 = base - h + h * bot
        hw = w / 2 * ww
        t += (f'<path d="M{x},{y1} Q{x+hw*.3},{(y1+y2)/2} {x+hw},{y2} Q{x},{y2+6} {x-hw},{y2} '
              f'Q{x-hw*.3},{(y1+y2)/2} {x},{y1} Z" fill="{GREEN if i % 2 == 0 else DGREEN}"/>')
    t += f'<rect x="{x-6}" y="{base}" width="12" height="10" rx="2" fill="{DBROWN}"/>'
    t += star(x, base - h - 4, 8)
    for ox, oy, c in [(-12, -30, RED), (10, -42, GOLD), (14, -14, RED), (-16, -8, GOLD), (2, -24, WHITE)]:
        t += f'<circle cx="{x+ox}" cy="{base+oy}" r="3.4" fill="{c}" stroke-width="1.4"/>'
    if smile:
        t += face(x, base - 22, .8)
    return t


def hut(x, y, w=70, h=46, roof=RED, label_col=GOLD):
    # 木頭小屋：屋頂有積雪，窗口透出燈光
    t = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{BROWN}"/>'
         + ''.join(f'<path d="M{x+4},{y+10*i} L{x+w-4},{y+10*i}" stroke-width="1.2" opacity=".55"/>' for i in range(1, h // 10))
         + f'<rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h*.42:.0f}" rx="3" fill="{label_col}"/>'
         + f'<rect x="{x+6}" y="{y+h*.62:.0f}" width="{w-12}" height="6" rx="2" fill="{DBROWN}"/>'
         + f'<path d="M{x-8},{y+2} L{x+w/2},{y-30} L{x+w+8},{y+2} Z" fill="{roof}"/>'
         + f'<path d="M{x-6},{y+1} q6,7 12,0 q6,7 12,0 q6,7 12,0 q6,7 12,0 q6,7 12,0 q6,7 12,0 q6,7 12,0" '
           f'fill="{WHITE}" stroke-width="1.6" transform="scale(1)"/>'
         )
    return t


def lights(x1, y1, x2, y2, sag=14, n=7):
    # 一串彎彎的燈泡
    t = f'<path d="M{x1},{y1} Q{(x1+x2)/2},{max(y1,y2)+sag} {x2},{y2}" fill="none" stroke-width="1.6"/>'
    cols = [RED, GOLD, GREEN, PINK, GOLD]
    for i in range(1, n):
        u = i / n
        bx = (1-u)**2*x1 + 2*(1-u)*u*(x1+x2)/2 + u*u*x2
        by = (1-u)**2*y1 + 2*(1-u)*u*(max(y1, y2)+sag) + u*u*y2
        t += f'<ellipse class="bl" cx="{bx:.1f}" cy="{by+5:.1f}" rx="3.2" ry="4.4" fill="{cols[i % len(cols)]}" stroke-width="1.3"/>'
    return t


def mug_steam(x, y, s=1.0):
    return (f'<path class="st" d="M{x+10*s},{y-6*s} q-5,-6 0,-12 q5,-6 0,-12 M{x+22*s},{y-6*s} q-5,-6 0,-12 q5,-6 0,-12" '
            f'fill="none" stroke-width="{1.8*s}" opacity=".6"/>')


def mug(x, y, s=1.0, col=RED, steam=True):
    # steam=False 時熱氣另外用 mug_steam() 放進 fx 層
    return (f'<path d="M{x+30*s},{y+8*s} q14,0 14,12 q0,12 -14,12" fill="none" stroke-width="{3*s}"/>'
            f'<rect x="{x}" y="{y}" width="{32*s}" height="{36*s}" rx="{7*s}" fill="{col}"/>'
            f'<path d="M{x+2*s},{y+6*s} L{x+30*s},{y+6*s}" stroke="{WHITE}" stroke-width="{3*s}"/>'
            + face(x + 16*s, y + 20*s, .8*s)
            + (mug_steam(x, y, s) if steam else ''))


def ground(w, y, col=WHITE):
    return f'<path d="M3,{y} Q{w*.25},{y-12} {w*.5},{y-2} T{w-3},{y-6} L{w-3},{w} L3,{w} Z" fill="{col}"/>'




def sticker(name, label, inner, bg=CREAM, W=180, H=150, dots=True):
    """景點／主題貼紙：180×150、米色圓角框、角落幾點雪花。"""
    return svg(name, W, H, label, inner + (snow([(22, 24), (158, 30), (150, 112)], 2.2, GRAY) if dots else ''), bg=bg)


def save(files, out):
    os.makedirs(out, exist_ok=True)
    for k, v in files.items():
        open(os.path.join(out, k + '.svg'), 'w', encoding='utf-8').write(v)
    return len(files)


SKIN = '#ffe3cc'


def santa_sleigh(x=250, y=22, s=1.15):
    # 聖誕老公公坐雪橇、一頭麋鹿拉著往右飛（約 170×62，左上角在原點）。
    # 外層 g.sa 的 transform 屬性是不動時停的位置；頁面有 .ill.fx 時 CSS 的 transform 會蓋過它，讓整組飛過天空，
    # g.sab 負責上下輕晃。眼睛照樣用 g.ey 眨眼。
    d = (
        # 禮物袋（雪橇後方）
        f'<ellipse cx="14" cy="22" rx="11" ry="12" fill="{GREEN}"/>'
        f'<path d="M8,12 Q14,6 20,12" fill="none" stroke="{GOLD}" stroke-width="2.4"/>'
        # 聖誕老公公身體與手（拉著韁繩）
        f'<ellipse cx="36" cy="24" rx="14" ry="12" fill="{RED}"/>'
        f'<path d="M44,22 L60,27" stroke="{RED}" stroke-width="6"/>'
        f'<circle cx="61" cy="27" r="3.4" fill="{WHITE}"/>'
        # 頭、鬍子、帽子
        f'<circle cx="38" cy="7" r="8" fill="{SKIN}"/>'
        f'<path d="M29,8 Q38,26 47,8 Q38,13 29,8 Z" fill="{WHITE}"/>'
        f'<path d="M30,1 Q35,-13 52,-9 L47,1 Z" fill="{RED}"/>'
        f'<rect x="28" y="-1" width="21" height="5" rx="2.5" fill="{WHITE}"/>'
        f'<circle cx="53" cy="-9" r="3.4" fill="{WHITE}"/>'
        f'<g class="ey"><circle cx="35" cy="6" r="1.3" fill="{INK}" stroke="none"/><circle cx="41" cy="6" r="1.3" fill="{INK}" stroke="none"/></g>'
        f'<ellipse cx="33" cy="9.5" rx="2" ry="1.2" fill="{PINK}" stroke="none"/><ellipse cx="44" cy="9.5" rx="2" ry="1.2" fill="{PINK}" stroke="none"/>'
        # 雪橇
        f'<path d="M4,30 L64,30 Q72,30 70,40 L66,48 L12,48 Q3,48 4,38 Z" fill="{RED}"/>'
        f'<path d="M8,36 L67,36" stroke="{GOLD}" stroke-width="2.4"/>'
        f'<path d="M18,48 L18,56 M52,48 L52,56" fill="none"/>'
        f'<path d="M0,56 L68,56 Q80,56 76,46" fill="none" stroke-width="2.8"/>'
        # 韁繩
        f'<path d="M62,27 Q96,18 140,27" fill="none" stroke-width="1.4"/>'
        # 麋鹿
        f'<path d="M116,40 L109,52 M122,42 L119,55 M136,42 L143,53 M141,39 L150,49" fill="none" stroke-width="2.8"/>'
        f'<circle cx="109" cy="30" r="3.6" fill="{WHITE}"/>'
        f'<ellipse cx="128" cy="34" rx="19" ry="10" fill="{BROWN}"/>'
        f'<path d="M135,28 L146,15 L155,21 L145,35 Z" fill="{BROWN}" stroke="none"/>'
        f'<path d="M137,27 L146,15 M155,21 L145,35" fill="none"/>'
        f'<path d="M146,13 L141,2 M143,7 L137,5 M153,12 L156,1 M155,6 L161,4" fill="none" stroke="{DBROWN}" stroke-width="2.2"/>'
        f'<ellipse cx="151" cy="18" rx="9.5" ry="7" fill="{BROWN}"/>'
        f'<path d="M130,26 Q137,30 141,25" fill="none" stroke="{RED}" stroke-width="3"/>'
        f'<g class="ey"><circle cx="152" cy="16" r="1.4" fill="{INK}" stroke="none"/></g>'
        f'<circle cx="160" cy="19.5" r="3.2" fill="{RED}"/>'
        # 後面的星星粉
        f'<circle cx="-8" cy="44" r="2" fill="{GOLD}" stroke="none" opacity=".9"/>'
        f'<circle cx="-22" cy="40" r="1.6" fill="{GOLD}" stroke="none" opacity=".7"/>'
        f'<circle cx="-36" cy="46" r="1.2" fill="{GOLD}" stroke="none" opacity=".5"/>'
    )
    return (f'<g class="sa" transform="translate({x},{y})"><g class="sab">'
            f'<g transform="scale({s})">{d}</g></g></g>')
