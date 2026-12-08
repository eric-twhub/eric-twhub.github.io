"""在日本刷到多少該換卡（12 月版）短影音（直式 1080×1920、手繪貼紙＋原創破關風配樂）。

數字以社群圖卡 換卡12月/out/01.png 為準（cards.json 12/8 算：排除新戶、名額已滿、只限指定店家／類別的加碼層，
刷到多少換＝加碼上限 ÷ 加碼 %），算繪前逐列和線上 /japan-credit-card/「加碼刷到多少到頂」欄核對，對不上就停。
吉鶴線上那欄含只限 Bic、唐吉訶德的 3%（store_scope），所以改和 cards.json 的兩層加碼核對。
畫面算繪、合成與配樂沿用 make_transit_video_v2，樣式沿用 make_roam_video。
用法：python3 make_cardswitch_video.py [輸出資料夾]
"""
import html as htm
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request

OUT = sys.argv[1] if len(sys.argv) > 1 else 'cards/threads/換卡12月/video'
sys.argv = sys.argv[:1]
import make_transit_video_v2 as V  # noqa: E402
import make_roam_video as RV  # noqa: E402

URL = 'https://jptripcard.com/japan-credit-card/'
W, H, FPS = V.W, V.H, V.FPS
BEAT = V.BEAT
T2 = 8 * BEAT
_txt = RV._txt

# key：線上表「卡片」欄的開頭；pct／amt／after 照圖卡；note 是畫面第三行
ROWS = [
    dict(key='中信 uniopen 聯名卡', name='中信 uniopen', pct='11%', amt=6250, after='3%', note='免登錄・每月重算'),
    dict(key='上海商銀小小兵回饋卡', name='上海商銀小小兵卡', pct='7.23%', amt=6000, after='2.23%', note='只限 Apple Pay・每月重算'),
    dict(key='台北富邦 J 卡', name='富邦 J 卡', pct='6%', amt=33333, after='3%', note='每季要搶登錄・每季重算'),
    dict(key='中信 LINE Pay 卡', name='中信 LINE Pay 卡', pct='5%', amt=20455, after='2.8%', note='每週二搶登錄・10～12 月合計'),
    dict(key='聯邦吉鶴卡', name='聯邦吉鶴卡', pct='5%', amt=40000, after='2.5%', note='前月帳單滿 3 萬・刷到 2 萬先降 4%'),
]
NOCAP = [dict(key='台新 Richart 卡', name='台新 Richart', pct='3.3%', note='自扣＋當天切玩旅刷'),
         dict(key='國泰世華 CUBE 卡', name='國泰 CUBE', pct='2～3.3%', note='趣旅行・看權益等級')]


def check():
    s = urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8')
    s = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    live = None
    for tb in re.findall(r'<table.*?</table>', s, re.S):
        rows = [[_txt(c) for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, re.S)] for r in re.findall(r'<tr[^>]*>(.*?)</tr>', tb, re.S)]
        if rows and '加碼刷到多少到頂' in rows[0]:
            k = rows[0].index('加碼刷到多少到頂')
            live = {r[0]: r[k] for r in rows[1:]}
            break
    if not live:
        sys.exit('線上找不到「加碼刷到多少到頂」欄，請先看頁面')

    def cell(key):
        v = next((v for c, v in live.items() if c.startswith(key)), None)
        if v is None:
            sys.exit(f'線上表找不到「{key}」')
        return v
    for r in ROWS:
        if r['key'] == '聯邦吉鶴卡':
            continue
        want = f'NT${r["amt"]:,} 超過只剩 {r["after"]}'
        if cell(r['key']) != want:
            sys.exit(f'{r["name"]}：線上是「{cell(r["key"])}」，畫面寫「{want}」')
    for r in NOCAP:
        if cell(r['key']) != '無加碼上限':
            sys.exit(f'{r["name"]}：線上是「{cell(r["key"])}」，不是無上限')
    cs = json.load(open('cards.json', encoding='utf-8'))
    cs = cs['cards'] if isinstance(cs, dict) else cs
    jh = next(c for c in cs if '吉鶴' in json.dumps(c, ensure_ascii=False)[:300])
    t = {x['label']: (x['rate'], x['cap']) for x in jh['tiers']}
    if t.get('行動支付加碼') != (1.5, 600) or t.get('前月帳單滿額加碼') != (1.0, 200):
        sys.exit(f'吉鶴 cards.json 加碼層變了：{t}')
    upd = re.search(r'最後更新 (?:<!--lm-->)?(\d{4}-\d\d-\d\d)', s)
    return {'checked_live': upd.group(1) if upd else None, 'rows': ROWS, 'nocap': NOCAP}


CSS = RV.CSS + r"""
#k1{top:250px}
#st1{left:340px;top:390px;width:400px}
#h1{top:760px;font-size:96px;line-height:1.2}
#sub1{top:1030px}
#q1{top:1160px}
#t2{font-size:66px}
.cr{left:75px;width:855px;height:200px}
.cr .nm{display:inline-block;font-size:46px;font-weight:800;white-space:nowrap}
.cr .pc{position:absolute;right:0;top:-8px;font-size:78px;color:#e8553e;line-height:1}
.cr .am{font-size:40px;font-weight:800;margin-top:8px;white-space:nowrap}
.cr .am b{font-family:"Huninn",sans-serif;font-weight:400;font-size:58px;background:#ffe48a;border-radius:14px;padding:0 12px;margin:0 6px}
.cr .am span{font-size:32px;color:#8a6a55;margin-left:10px}
.cr .nt{font-size:30px;font-weight:700;color:#8a6a55;margin-top:6px;white-space:nowrap}
.cr:after{content:"";position:absolute;left:0;right:0;bottom:-6px;border-bottom:4px dashed #e3cfb4}
#foot2{left:75px;width:855px;font-size:30px;font-weight:700;color:#8a6a55;line-height:1.45}
#crown{left:0;top:0}
.bx h3 em{font-size:64px}
#q3{left:0;width:1080px;top:1160px;text-align:center}
#q3 span{display:inline-block;background:#ffe48a;border:5px solid #5a3d2b;border-radius:26px;padding:12px 36px;font-size:50px;transform:rotate(-2deg)}
#srch{top:1060px}
#cta{left:0;width:1080px;top:1160px;text-align:center}
#cta span{display:inline-block;background:#ffe48a;border:5px solid #5a3d2b;border-radius:26px;padding:12px 36px;font-size:46px;font-weight:800;transform:rotate(-2deg)}
#tiny{top:1300px}
"""

JS = r"""
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const eo=x=>1-Math.pow(1-cl(x),3);
const eb=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
function tf(el,x,y,s,r,o){el.style.transform=`translate(${x}px,${y}px) scale(${s}) rotate(${r||0}deg)`;if(o!==undefined)el.style.opacity=o}
function scene(id,a,b,t){const el=$(id);const i=eo((t-a)/.3),o=b<99?1-eo((t-b+.05)/.28):1;
 const v=t<a-.01||t>b+.3?0:Math.min(i,o);el.style.opacity=v;
 el.style.transform=`translateY(${(1-i)*50}px) scale(${1-(1-o)*.06})`;}
function render(t){
 $('bg').style.transform=`translate(${-(t*6)%60}px,${-(t*4)%60}px)`;
 scene('s1',0,D.T2,t);scene('s2',D.T2,D.T3,t);scene('s3',D.T3,D.T4,t);scene('s4',D.T4,99,t);
 tf($('k1'),0,(1-eb(t/.5))*-60,1,0,cl(t/.3));
 tf($('st1'),0,(1-eb((t-.15)/.6))*-120+Math.sin(t*2.4)*8,1,Math.sin(t*1.7)*3,cl((t-.15)/.2));
 tf($('h1'),0,(1-eo((t-.45)/.4))*40,1,0,cl((t-.45)/.3));
 tf($('sub1'),0,(1-eo((t-D.LAND)/.4))*30,1,0,cl((t-D.LAND)/.3));
 tf($('q1'),0,0,eb((t-D.LAND-.35)/.5),0,cl((t-D.LAND-.35)/.2));
 tf($('t2'),(1-eo((t-D.T2)/.4))*-80,0,1,0,cl((t-D.T2)/.3));
 D.R.forEach((R,i)=>{
  const r=$('r'+i), a=eo((t-R)/.35);
  tf(r,(1-a)*-140,0,1,0,cl((t-R)/.2));
  tf(r.querySelector('.pc'),0,0,eb((t-R-.15)/.4),0,cl((t-R-.15)/.15));
 });
 const C=D.R[0]+.45;
 if(D.CX===null)D.CX=75+$('r0').querySelector('.nm').scrollWidth+22;
 tf($('crown'),D.CX,D.CY,eb((t-C)/.4),0,cl((t-C)/.15));
 tf($('foot2'),0,0,1,0,cl((t-D.R[0]-.8)/.3));
 tf($('stamp'),0,0,1+.6*(1-eb((t-D.T3)/.35)),-3,cl((t-D.T3)/.12));
 ['b0','b1'].forEach((id,k)=>tf($(id),(1-eo((t-D.T3-.45-k*.3)/.4))*(k%2?900:-900),0,1,k%2?1:-1,1));
 tf($('q3'),0,0,eb((t-D.T3-1.3)/.45),0,cl((t-D.T3-1.3)/.2));
 tf($('st4'),0,(1-eb((t-D.T4)/.6))*-100+Math.sin(t*2)*8,1,0,cl((t-D.T4)/.2));
 tf($('brand'),0,0,eb((t-D.T4-.15)/.4),0,cl((t-D.T4-.15)/.2));
 tf($('url'),0,0,eb((t-D.T4-.3)/.45),-2,cl((t-D.T4-.3)/.2));
 tf($('srch'),0,(1-eo((t-D.T4-.45)/.4))*30,1,0,cl((t-D.T4-.45)/.3));
 tf($('cta'),0,0,eb((t-D.T4-.7)/.45),0,cl((t-D.T4-.7)/.2));
 tf($('tiny'),0,0,1,0,cl((t-D.T4-.9)/.3));
}
"""


def build_html(d):
    e = htm.escape
    rs = d['rows']
    n = len(rs)
    R = [0.0] * n
    for k in range(n):               # 由下往上揭曉，最後出現的 index 0（回饋最高）
        R[n - 1 - k] = T2 + BEAT * (2 + 3 * k)
    T3 = T2 + BEAT * (2 + 3 * n + 6)
    T4 = T3 + 9 * BEAT
    DUR = T4 + 9 * BEAT
    V.T_RANK, V.T_CAP, V.T_END, V.T_LAND, V.DUR = T2, T3, T4, 4 * BEAT, DUR
    top0, rh = 390, 214
    rows = ''.join(
        f'<div id="r{i}" class="ab cr" style="top:{top0 + i * rh}px"><div class="nm">{e(r["name"])}</div>'
        f'<div class="pc hn">{e(r["pct"])}</div>'
        f'<div class="am">刷到<b>NT${r["amt"]:,}</b>就換<span>之後剩 {e(r["after"])}</span></div>'
        f'<div class="nt">{e(r["note"])}</div></div>' for i, r in enumerate(rs))
    s1 = (f'<div id="s1" class="sc"><div id="k1" class="ab"><span class="pill hn">日本刷卡・12 月版</span></div>'
          f'<div id="st1" class="ab stk sh">{V._svg("card")}</div>'
          f'<div id="h1" class="ab hn">刷到多少<br>該換下一張？</div>'
          f'<div id="sub1" class="ab">加碼刷到上限，回饋就變少</div>'
          f'<div id="q1" class="ab"><span class="hn">換卡點看這裡</span></div></div>')
    s2 = (f'<div id="s2" class="sc"><div id="t2" class="ab hn">刷到多少換下一張<small>加碼上限 ÷ 加碼 %・不含新戶、名額已滿、指定店家</small></div>'
          f'{rows}<div id="foot2" class="ab" style="top:{top0 + n * rh + 4}px">永豐 DAWHO、幣倍 6% 要資產門檻，沒放進來</div>'
          f'<div id="crown" class="ab"><span class="hn">最高</span></div></div>')
    bx = ''.join(f'<div id="b{k}" class="ab bx" style="top:{520 + k * 300}px"><h3>{e(r["name"])} <em>{e(r["pct"])}</em></h3>'
                 f'<p>沒有加碼上限<small>{e(r["note"])}</small></p></div>' for k, r in enumerate(d['nocap']))
    s3 = (f'<div id="s3" class="sc"><div id="stamp" class="ab"><span class="hn">刷到最後沒上限</span></div>{bx}'
          f'<div id="q3" class="ab"><span class="hn">前面刷到頂，可以接這兩張</span></div></div>')
    tiny = ['官網條件查證於 11/24～12/6', '以官方公告為準']
    s4 = (f'<div id="s4" class="sc"><div id="st4" class="ab stk sh">{V._svg("card")}</div>'
          f'<div id="brand" class="ab hn">日本旅遊小卡</div>'
          f'<div id="url" class="ab"><span class="hn">jptripcard.com</span></div>'
          f'<div id="srch" class="ab">加碼多數到 12/31，先收藏</div>'
          f'<div id="cta" class="ab"><span>留言「換卡」拿 11 張比較表</span></div>'
          f'<div id="tiny" class="ab">{"<br>".join(e(x) for x in tiny)}</div></div>')
    D = {'T2': T2, 'T3': T3, 'T4': T4, 'LAND': 4 * BEAT, 'R': R, 'CX': None, 'CY': top0 - 16}
    page = ('<!doctype html><html><head><meta charset="utf-8">'
            '<link rel="preconnect" href="https://fonts.googleapis.com">'
            '<link href="https://fonts.googleapis.com/css2?family=Huninn&display=swap" rel="stylesheet">'
            f'<style>{CSS}</style></head><body><div id="bg"></div>{s1}{s2}{s3}{s4}'
            f'<script>window.D={json.dumps(D)};{JS}</script></body></html>')
    return page, R, DUR


def main():
    from playwright.sync_api import sync_playwright
    d = check()
    os.makedirs(OUT, exist_ok=True)
    json.dump(d, open(os.path.join(OUT, 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    src, R, DUR = build_html(d)
    keep = os.environ.get('KEEP_FRAMES')
    mp4 = os.path.join(OUT, 'cardswitch-game.mp4')
    with tempfile.TemporaryDirectory() as tmp:
        hf = os.path.join(tmp, 'v.html')
        open(hf, 'w', encoding='utf-8').write(src)
        wav = os.path.join(tmp, 'm.wav')
        V.make_music_game(wav, R, len(d['nocap']))
        ff = subprocess.Popen(
            ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS),
             '-c:v', 'png', '-i', '-', '-i', wav, '-map', '0:v', '-map', '1:a',
             '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
             '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', mp4],
            stdin=subprocess.PIPE)
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=V.base._chrome())
            pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
            pg.goto('file://' + hf)
            pg.evaluate('document.fonts.ready')
            if not pg.evaluate('document.fonts.check(\'40px "Huninn"\')'):
                sys.exit('Huninn 字型沒有載入（需要網路連到 Google Fonts）')
            for f in range(int(DUR * FPS)):
                t = f / FPS
                pg.evaluate(f'render({t})')
                png = pg.screenshot(type='png')
                ff.stdin.write(png)
                if keep and any(abs(t - float(x)) < .5 / FPS for x in keep.split(',')):
                    open(os.path.join(V.keep_dir(), f'{t:05.2f}.png'), 'wb').write(png)
            b.close()
        ff.stdin.close()
        if ff.wait() != 0:
            sys.exit('ffmpeg 合成失敗')
    print(mp4, f'{DUR:.1f}s')


if __name__ == '__main__':
    main()
