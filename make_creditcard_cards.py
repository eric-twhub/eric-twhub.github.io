# -*- coding: utf-8 -*-
"""旅日信用卡的分享圖卡（1080×1350，4:5）。

和 make_picks_cards.py 同一套做法：Chrome headless 算繪 HTML，版面高度用量的不是目測的。
**不掛在每日 workflow 上**，卡片條件變動時在本機重跑。

這裡的回饋計算刻意和 gen.py 的 _back／_hit／_maxrate 同一套公式（gen.py 約 1010 行起）。
兩邊各有一份是重複，但 gen.py 一 import 就會跑完整個網站，沒辦法只借那幾個函式。
改動任一邊時兩邊都要改，數字有沒有對上可以拿線上的比較表核對
（「加碼刷到多少到頂」那一欄）。

用法：python3 make_creditcard_cards.py
輸出：japan-credit-card/cards/jp-card-01.png … -08.png
"""
import json, os, re, sys, shutil, subprocess, tempfile, hashlib
import html as htm
from cards_asof import asof, ease

W, H = 1080, 1350
OUT = os.path.join('japan-credit-card', 'cards')
E = htm.escape

# 用來試算的消費金額。¥50,000 剛好落在多數加碼上限開始咬人的位置，
# 帳面和實際的差距在這裡最看得出來。
DEMO_JPY = 50000
# store_scope 存的是 slug，圖卡上要印店名
_SHOPNAME = {
    'bic-camera': 'Bic Camera', 'matsukiyo': '松本清', 'don-quijote': '唐吉訶德',
    'daikoku': '大國藥妝', 'uniqlo': 'UNIQLO', 'alpen': 'Alpen', 'muji': '無印良品',
    'loft': 'Loft', 'abc-mart': 'ABC-MART', '3coins': '3COINS',
    'pokemon-center': '寶可夢中心', 'sanrio': 'SANRIO', 'kiddy-land': 'KIDDY LAND',
}
LADDER = (10000, 30000, 50000, 100000, 200000)
# 判斷這一層是不是只有新戶拿得到
NEW = re.compile(r'新戶|核卡')


def fingerprint(CD):
    CD = asof(CD)
    """圖卡真正用到的欄位的指紋。用途同 make_picks_cards.fingerprint。"""
    pay = [[c.get(k) for k in ('name', 'plan', 'base', 'total', 'reg_level',
                               'reg_monthly')]
           + [[t['label'], t['rate'], t['cap'], t['scope'], t.get('cond', ''),
               t.get('no_base')]
              for t in c['tiers']]
           + [[t['label'], t['rate'], t['cap'], t['over_ntd'], t.get('end')]
              for t in c.get('over_tiers') or []]
           + [c.get('base_cap'), c.get('transit_no')]
           for c in CD['cards']]
    pay.append([CD['fx_fee']['typical'], CD['checked']])
    return hashlib.sha1(json.dumps(pay, ensure_ascii=False,
                                   sort_keys=True).encode('utf-8')).hexdigest()[:12]


def over_back(c, b, scope='shop'):
    """門檻式加碼（over_tiers）：單月台幣帳單超過 over_ntd 的那段才給。
    和 gen.py 的 over_back 同一條公式，兩邊要一起改。"""
    import datetime
    today = datetime.date.today().isoformat()
    v, capped = 0, False
    for t in c.get('over_tiers') or []:
        if (t['scope'] not in (scope, 'any') or t.get('sold_out')
                or (t.get('end') and t['end'] < today)):
            continue
        x = t['rate'] / 100 * max(0, b - t['over_ntd'])
        if t['cap'] and x > t['cap']:
            x, capped = t['cap'], True
        v += x
    return v, capped


def base_back(c, b):
    """基本回饋金額，含 base_cap（基本回饋本身的上限，例：上海商銀小小兵回饋卡每期 NT$1,000）。
    和 gen.py 的 base_back 同一條公式，兩邊要一起改。回傳 (金額, 是否觸頂)。"""
    v = c['base'] / 100 * b
    cap = c.get('base_cap') or 0
    if cap and v > cap:
        return cap, True
    return v, False


def _chrome():
    c = os.environ.get('CHROME')
    if c and os.path.exists(c):
        return c
    mac = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    if os.path.exists(mac):
        return mac
    for n in ('google-chrome', 'google-chrome-stable', 'chromium-browser', 'chromium'):
        p = shutil.which(n)
        if p:
            return p
    sys.exit('找不到 Chrome，請設定 CHROME 環境變數')


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;overflow:hidden;
 font-family:"Noto Sans CJK TC","Noto Sans TC","PingFang TC","Hiragino Sans",
 "Heiti TC",sans-serif;
 background:#f7f7f5;color:#1a1a1a;-webkit-font-smoothing:antialiased}
.card{width:1080px;height:1350px;padding:58px 64px 0;display:flex;flex-direction:column;
 background:#f7f7f5}
.kick{font-size:26px;color:#c2410c;font-weight:700;letter-spacing:.06em;margin-bottom:14px}
h1{font-size:58px;line-height:1.24;font-weight:800;letter-spacing:-.01em}
h1 em{font-style:normal;color:#c2410c}
.sub{font-size:27px;line-height:1.7;color:#63605c;margin-top:16px}
.legend{font-size:21px;color:#63605c;margin-top:9px;line-height:1.6}
.list{margin-top:26px;flex:1 1 auto;min-height:0}
.hd{display:flex;gap:12px;align-items:flex-end;padding:0 0 9px;
 font-size:20px;color:#8a847c;border-bottom:2px solid #1a1a1a}
.row{display:flex;gap:12px;align-items:baseline;padding:15px 0;
 border-bottom:1px solid #e5e3de}
.row:last-child{border-bottom:0}
.num{flex:0 0 44px;font-size:23px;font-weight:700;color:#c2410c;
 font-variant-numeric:tabular-nums}
.nm{flex:1 1 auto;font-size:31px;font-weight:700;line-height:1.28;letter-spacing:-.01em}
.nm s{display:block;text-decoration:none;font-size:20px;font-weight:500;color:#8a847c;
 margin-top:4px;letter-spacing:0}
.c1{flex:0 0 108px;text-align:right;font-size:26px;color:#63605c;
 font-variant-numeric:tabular-nums;white-space:nowrap}
.c2{flex:0 0 132px;text-align:right;font-size:28px;font-weight:700;color:#c2410c;
 font-variant-numeric:tabular-nums;white-space:nowrap}
.c3{flex:0 0 152px;text-align:right;font-size:23px;color:#63605c;
 font-variant-numeric:tabular-nums;white-space:nowrap}
.c2 small,.c1 small{font-size:18px;font-weight:500;color:#8a847c;margin-left:2px}
.c2 s{display:block;text-decoration:none;font-size:19px;font-weight:600;margin-top:4px}
.warn{color:#c4563a}
/* 排行一頁超過 8 張時改密排：2026-12 收到 19 張卡，後段 11 列放不下 */
.dense .sub{font-size:24px;margin-top:10px}.dense .legend{font-size:19px}
.dense .list{margin-top:16px}.dense .row{padding:9px 0}
.dense .nm{font-size:27px;line-height:1.22}.dense .nm s{font-size:18px;margin-top:2px}
.dense .c1{font-size:24px}.dense .c2{font-size:26px}.dense .c3{font-size:21px}
.foot{flex:0 0 auto;padding:24px 0 42px;border-top:3px solid #1a1a1a;
 display:flex;justify-content:space-between;align-items:flex-end;margin-top:18px}
.foot b{font-size:28px;font-weight:800;display:block}
.foot span{font-size:22px;color:#63605c;display:block;margin-top:6px}
.pg{font-size:24px;color:#63605c;font-weight:700}
.cover{justify-content:center}
.cover .list{flex:0 0 auto;margin-top:0}
.stat{display:flex;gap:14px;margin-top:36px}
.stat div{flex:1;background:#fff;border:1px solid #e5e3de;border-radius:16px;padding:22px 20px}
.stat b{display:block;font-size:46px;font-weight:800;color:#c2410c;line-height:1.1;
 font-variant-numeric:tabular-nums}
.stat span{display:block;font-size:22px;color:#63605c;margin-top:8px;line-height:1.5}
.note{margin-top:34px;background:#fff;border:1px solid #e5e3de;border-left:7px solid #c2410c;
 border-radius:14px;padding:26px 28px;font-size:25px;line-height:1.75}
.grp{padding:16px 0;border-bottom:1px solid #e5e3de}
.grp:last-child{border-bottom:0}
.grp b{display:block;font-size:30px;font-weight:700;margin-bottom:7px}
.grp b i{font-style:normal;color:#c2410c;margin-left:8px;font-size:25px}
.grp s{display:block;text-decoration:none;font-size:23px;color:#63605c;line-height:1.65}
.step{padding:15px 0;border-bottom:1px solid #e5e3de;display:flex;gap:16px}
.step:last-child{border-bottom:0}
.step i{font-style:normal;flex:0 0 44px;font-size:24px;font-weight:800;color:#c2410c}
.step div{flex:1 1 auto}
.step b{display:block;font-size:29px;margin-bottom:5px}
.step span{display:block;font-size:23px;color:#63605c;line-height:1.65}
"""


def page(inner, cls=''):
    return ('<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">'
            f'<style>{CSS}</style></head><body><div class="card {cls}">{inner}</div>'
            '</body></html>')


def foot(i, n, note='條件逐張查證，各附發卡行官方來源'):
    return ('<div class="foot"><div><b>jptripcard.com</b>'
            f'<span>{E(note)}</span></div>'
            f'<div class="pg">{i} / {n}</div></div>')


# ── 回饋計算（與 gen.py 同一套公式）────────────────────────────
def soldout(c):
    return [t for t in c['tiers'] if t.get('sold_out')]


def facerate(c):
    """現在拿得到的帳面％：官方公告的 total 扣掉名額已滿的層。

    和 gen.py 的 nowmax() 同一個算法，兩邊不可以各算各的。"""
    return round(c['total'] - sum(t['rate'] for t in soldout(c)), 2)


def make_math(CD, mid, fee):
    def bill(jpy):
        return jpy * mid * (1 + fee / 100)

    def tiers(c, scope, newbie=True):
        out = []
        for t in c['tiers']:
            if t['scope'] not in (scope, 'any'):
                continue
            if not newbie and NEW.search(t['label'] + t.get('cond', '')):
                continue
            # 名額已滿的層這一期登錄不到。gen.py 的比較表、卡片頁、回饋計算機
            # 與小抄都已經扣掉它，圖卡不扣的話排行榜就是假的：永豐現金回饋 JCB
            # 會以一個拿不到的 5% 排到第 2 名，實際上是第 13 名。
            if t.get('sold_out'):
                continue
            out.append(t)
        return out

    def back(c, jpy, scope='shop', newbie=True):
        b = bill(jpy)
        ts = tiers(c, scope, newbie)
        # 標了 no_base 的加碼層不疊基本回饋（例如交通卡儲值不算一般消費）；
        # transit_no 是官方寫明交通卡儲值不給回饋
        nb = (any(t.get('no_base') for t in ts)
              or (scope == 'transit' and c.get('transit_no')))
        v, capped = (0, False) if nb else base_back(c, b)
        for t in ts:
            x = t['rate'] / 100 * b
            if t['cap'] and x > t['cap']:
                x = t['cap']
                capped = True
            v += x
        ov, oc = over_back(c, b, scope)
        return v + ov, capped or oc

    def maxrate(c, scope='shop', newbie=True):
        ts = tiers(c, scope, newbie)
        base = 0 if any(t.get('no_base') for t in ts) else c['base']
        return round(base + sum(t['rate'] for t in ts), 2)

    def hit(c, scope='shop', newbie=True):
        ts = [t for t in tiers(c, scope, newbie) if t['cap']]
        return round(min(t['cap'] / (t['rate'] / 100) for t in ts)) if ts else 0

    return bill, tiers, back, maxrate, hit


def build(CD, mid, fee, rate_note):
    bill, tiers, back, maxrate, hit = make_math(CD, mid, fee)
    cards = CD['cards']
    n = 9
    demo_bill = bill(DEMO_JPY)
    out = []

    def rate_txt(v):
        return f'{v:g}%'

    def cats(t):
        """這一層挑不挑店家：回傳它成立的類別標籤，到處都成立就回空的。

        兩種挑法要一起擋。store_scope 是逐家店的名單（熊本熊的指定店家），
        cat_scope 是消費類別（滙豐只認餐飲購物娛樂的 MCC，藥妝與超市不算）。
        只擋前者的話，滙豐 5.88% 與 iLEO 3% 會印在「走進任何一家店」那一欄，
        而它們自己的官方條款就寫明藥妝店只有 0.88%。"""
        if t.get('cat_scope'):
            return list(t['cat_scope'])
        return ['指定通路'] if t.get('store_scope') else []

    def plain_ts(c):
        """到處都能拿到的加碼層：排除新戶層、名額已滿的層、以及挑店家的層。

        挑店家的那幾層只有在特定通路或特定類別才成立，和不挑的層排在同一欄
        比大小，等於假設讀者剛好都在那幾家消費。六張卡因此被高估。"""
        return [t for t in tiers(c, 'shop', newbie=False) if not cats(t)]

    def plain_rate(c):
        ts = plain_ts(c)
        b = 0 if any(t.get('no_base') for t in ts) else c['base']
        return round(b + sum(t['rate'] for t in ts), 2)

    def plain_back(c, jpy=DEMO_JPY):
        b = bill(jpy)
        ts = plain_ts(c)
        v, capped = (0, False) if any(t.get('no_base') for t in ts) else base_back(c, b)
        for t in ts:
            x = t['rate'] / 100 * b
            if t['cap'] and x > t['cap']:
                x, capped = t['cap'], True
            v += x
        ov, oc = over_back(c, b)
        return v + ov, capped or oc

    def plain_hit(c):
        ts = [t for t in plain_ts(c) if t['cap']]
        return round(min(t['cap'] / (t['rate'] / 100) for t in ts)) if ts else 0

    def cat_clause(c):
        """挑對店家才拿得到的那個數字，寫成一句話；不挑店家的卡回空字串。

        同一張卡的各層覆蓋範圍不一定一樣（滙豐的 3% 認餐飲購物娛樂、
        1% 只認餐飲），所以逐個類別算，再取最高的那一組。印最高那一組
        是因為帳面數字就是從那裡來的，要講清楚它要在哪裡才成立。"""
        st = [t for t in tiers(c, 'shop', newbie=False) if cats(t)]
        if not st:
            return ''
        base = plain_rate(c)
        tags = []
        for t in st:
            for x in cats(t):
                if x not in tags:
                    tags.append(x)
        best, top = [], base
        for x in tags:
            r = round(base + sum(t['rate'] for t in st if x in cats(t)), 2)
            if r > top:
                best, top = [x], r
            elif r == top:
                best.append(x)
        if not best:
            return ''
        return f'{"／".join(best)}才有 {top:g}%'

    REG = {'none': '免登錄', 'reg': '要登錄', 'setup': '要先設定或切 App',
           'race': '要搶限量登錄'}

    def reg_txt(c):
        lv = c.get('reg_level')
        # reg_level 是整張卡的，但有 reg_monthly 的卡只有它指名的那一層要搶，
        # 吉鶴要搶的是交通卡儲值，不在這個排行的數字裡，標「要搶」會嚇錯人。
        if lv == 'race' and c.get('reg_monthly'):
            return '要登錄'
        return REG.get(lv, '')

    # 依「刷 DEMO_JPY 實際拿到多少」排序，而且一律以既有卡友計算。
    # 新戶加碼是核卡後一次性的，15 張裡只有 3 張有，算進去會讓整個排行偏高，
    # 而多數讀者手上的卡早就不是新辦的。新戶的數字留在第 4 張單獨講。
    ranked = sorted(cards, key=lambda c: (-round(plain_back(c)[0]), ease(c)))
    newbie_gap = [c for c in cards if maxrate(c) != maxrate(c, newbie=False)]

    # ── 1 封面 ──
    top_paper = max(cards, key=facerate)
    top_real = ranked[0]
    n_top = sum(round(plain_back(c)[0]) == round(plain_back(top_real)[0]) for c in cards)
    cover = ('<div class="kick">旅日信用卡</div>'
             f'<h1>帳面最高 {facerate(top_paper):g}%，<br><em>實際刷下去不是</em></h1>'
             f'<div class="sub">{len(cards)} 張卡逐張查發卡行官方條件。'
             f'帳面數字幾乎都是多層加碼疊出來的，<br>而每一層都有自己的上限與門檻。</div>'
             '<div class="stat">'
             f'<div><b>{len(cards)}</b><span>張卡<br>逐張查證</span></div>'
             f'<div><b>{facerate(top_paper):g}%</b><span>帳面最高<br>（{E(top_paper["name"])}）</span></div>'
             f'<div><b>{maxrate(top_paper, newbie=False):g}%</b>'
             f'<span>同一張卡<br>老客戶只有</span></div>'
             f'<div><b>{len(newbie_gap)}</b><span>張的帳面<br>含新戶限定</span></div></div>'
             f'<div class="note">既有卡友、不挑店家，實際刷 ¥{DEMO_JPY:,}'
             f'（帳單約 NT${demo_bill:,.0f}）'
             + (f'回饋最高的是<b>{E(top_real["name"])}</b>，'
                f'拿得到 NT${plain_back(top_real)[0]:,.0f}。' if n_top == 1 else
                f'回饋最高的有 {n_top} 張，都是 NT${plain_back(top_real)[0]:,.0f}，'
                f'其中<b>{E(top_real["name"])}</b>最省事。')
             + ('帳面第一名不是它。' if top_real is not top_paper else '')
             + '</div>' + foot(1, n))
    out.append(('jp-card-01.png', page(cover, 'cover')))

    # ── 2、3 帳面 vs 實際 ──
    def rank_card(idx, part, items, start):
        rows = ('<div class="hd"><div class="num"></div><div class="nm">卡片</div>'
                '<div class="c1">既有卡友</div>'
                f'<div class="c2">刷 ¥{DEMO_JPY // 1000}K 實拿</div>'
                '<div class="c3">加碼到頂</div></div>')
        for j, c in enumerate(items, start):
            v, capped = plain_back(c)
            h = plain_hit(c)
            # 沒有加碼、但基本回饋本身有上限的卡（上海商銀小小兵）不能寫「無上限」
            if not h and c.get('base_cap'):
                h = int(c['base_cap'] / (c['base'] / 100))
            nb = round(maxrate(c, 'shop') - maxrate(c, 'shop', newbie=False), 2)
            # 卡名底下那行改放條件。原本放的是方案名稱（日本旅遊祭之類），
            # 那是裝飾；小抄上有，這裡的空間要留給「拿不到的理由」。
            cond = [x for x in (
                reg_txt(c),
                cat_clause(c),
                f'新戶另有 +{nb:g}%' if nb else '',
                f'官方 {c["total"]:g}%，一層現在拿不到' if soldout(c) else '',
            ) if x]
            rows += (f'<div class="row"><div class="num">{j:02}</div>'
                     f'<div class="nm">{E(c["name"])}<s>{E("・".join(cond))}</s></div>'
                     f'<div class="c1">{rate_txt(plain_rate(c))}</div>'
                     f'<div class="c2">{v:,.0f}<small>元</small></div>'
                     f'<div class="c3{" warn" if capped else ""}">'
                     + (f'NT${h:,}' if h else '無上限') + '</div></div>')
        return ('<div class="kick">旅日信用卡</div>'
                f'<h1>實拿排行 <em>{part}</em></h1>'
                f'<div class="sub">以<em>既有卡友</em>、<em>不挑店家</em>計算：'
                f'走進任何一家日本實體店就拿得到的數字。</div>'
                '<div class="legend">只在指定店家或指定消費類別成立的加碼不算'
                '進來，那幾張在卡名下面標出「在哪裡才有幾％」。「加碼到頂」是'
                '加碼額度用完的台幣帳單金額，超過之後只剩基本回饋。'
                + ''.join(f'{E(c["name"])}沒有加碼，那個金額是基本回饋的上限。'
                          for c in items if c.get('base_cap') and not plain_hit(c))
                + '</div>'
                f'<div class="list">{rows}</div>' + foot(idx, n))

    # 兩張排行圖平分全部的卡（前段多一張），超過 8 張就密排
    half = (len(ranked) + 1) // 2
    out.append(('jp-card-02.png', page(rank_card(2, '①', ranked[:half], 1),
                                       'dense' if half > 8 else '')))
    out.append(('jp-card-03.png', page(rank_card(3, '②', ranked[half:], half + 1),
                                       'dense' if len(ranked) - half > 8 else '')))

    # ── 4 新戶加碼 ──
    rows = ''
    for c in sorted(newbie_gap, key=lambda c: -(maxrate(c) - maxrate(c, newbie=False))):
        old = maxrate(c, newbie=False)
        nb = [t for t in c['tiers'] if NEW.search(t['label'] + t.get('cond', ''))]
        cond = nb[0].get('cond', '') if nb else ''
        rows += ('<div class="grp">'
                 f'<b>{E(c["name"])}<i>{rate_txt(facerate(c))} → {rate_txt(old)}</i></b>'
                 f'<s>{E(cond[:80])}</s></div>')
    inner = ('<div class="kick">帳面數字裡的陷阱</div>'
             '<h1>有 <em>{}</em> 張的帳面<br>算進了新戶加碼'.format(len(newbie_gap)) + '</h1>'
             '<div class="sub">新戶加碼是核卡後一段期間內的一次性優惠。'
             '已經有這張卡的人，帳面數字要先扣掉這一層。</div>'
             f'<div class="list">{rows}</div>' + foot(4, n))
    out.append(('jp-card-04.png', page(inner)))

    # ── 5 刷多少決定用哪張 ──
    rows = ('<div class="hd"><div class="num"></div><div class="nm">日幣消費</div>'
            '<div class="c2">回饋最高的卡</div><div class="c3">有效回饋率</div></div>')
    # 2026-11-22 改用 plain_back：原本用 back() 會把挑店家的層（吉鶴「11 大人氣
    # 通路」3%）算進去，第一名變成只有在那 11 家刷才成立的數字，和第 2、3 張
    # 「挑店家的加碼不算」的排法互相矛盾。同額並列的卡一起列出。
    for y in LADDER:
        v = max(plain_back(c, y)[0] for c in cards)
        tops = [c for c in cards if round(plain_back(c, y)[0]) == round(v)]
        tops.sort(key=ease)
        b = bill(y)
        # 第一名常常帶條件，不標出來會看起來像人人有獎。
        # 「含新戶加碼」這個標籤拿掉了，因為這一張現在整個以既有卡友計算。
        tag = []
        # reg_level 是整張卡的，但有 reg_monthly 的卡只有它指名的那一層要搶，
        # 第 6 張標的就是「只有◯◯那層」。這一張算的是日幣實體消費，
        # 吉鶴要搶的是交通卡儲值，不在這個數字裡面，標上去會讓人以為
        # 那 11% 也要去搶登錄。
        _race = [c for c in tops if c.get('reg_level') == 'race' and not c.get('reg_monthly')]
        if _race:
            # 並列時要講清楚是哪一張要搶，不然像兩張都要
            tag.append('要搶登錄' if len(tops) == 1 else
                       '、'.join(re.sub(r'^\S+\s+', '', c['name']) for c in _race) + '要搶登錄')
        rows += ('<div class="row"><div class="num"></div>'
                 f'<div class="nm">¥{y:,}<s>帳單約 NT${b:,.0f}</s></div>'
                 f'<div class="c2" style="flex-basis:330px">{"／".join(E(c["name"]) for c in (tops if len(tops) < 3 else tops[:1]))}'
                 + (f'<s>同額還有 {len(tops) - 1} 張</s>' if len(tops) > 2 else '')
                 + (f'<s class="warn">{E("、".join(tag))}</s>' if tag else '')
                 + '</div>'
                 f'<div class="c3">{v / b * 100:.1f}%<small> NT${v:,.0f}</small></div></div>')
    inner = ('<div class="kick">同一張卡，刷越多越不划算</div>'
             '<h1>刷多少，<em>決定該用哪張</em></h1>'
             '<div class="sub">加碼有上限，所以「最划算的卡」會隨金額換人，'
             '有效回饋率也一路往下掉。</div>'
             '<div class="legend">有效回饋率＝實拿回饋 ÷ 台幣帳單，以既有卡友、'
             '走進任何一家店計算：只在指定店家或指定消費類別成立的加碼不算進來。'
             '金額越大越接近基本回饋。</div>'
             f'<div class="list">{rows}</div>' + foot(5, n))
    out.append(('jp-card-05.png', page(inner)))

    # ── 6 登錄門檻 ──
    LV = [('race', '要搶限量登錄', '每月或每季定期開放，額滿為止。沒搶到就只有基本回饋。'),
          ('reg', '要登錄，但不限量', '活動期間內登錄一次即可，不用跟人搶。'),
          ('setup', '要在 App 切換或設定', '多數是消費當日就要在正確的狀態，事後補切沒有用。'),
          ('none', '不用登錄', '直接刷就算。')]
    # 填了清單外的值，那張卡會整張從這頁消失（2027 吉鶴填成 once 就漏過）
    bad = [c['name'] for c in cards if c.get('reg_level') not in {k for k, _, _ in LV}]
    if bad:
        sys.exit(f'cards.json 的 reg_level 不在四類裡：{bad}')
    rows = ''
    for k, lab, why in LV:
        # 有 reg_monthly 的卡是「只有某一層要搶」，不是整張卡都要搶，標出來
        ns = [c['name'] + ('（只有' + c['reg_monthly']['what'] + '那層）'
                           if k == 'race' and c.get('reg_monthly') else '')
              for c in cards if c.get('reg_level') == k]
        if not ns:
            continue
        rows += ('<div class="grp">'
                 f'<b>{E(lab)}<i>{len(ns)} 張</i></b>'
                 f'<s>{E("、".join(ns))}<br>{E(why)}</s></div>')
    inner = ('<div class="kick">拿不到回饋，多半是卡在這</div>'
             '<h1>哪幾張<em>要先登錄</em></h1>'
             '<div class="sub">回饋條件寫得再好，沒登錄就是只有基本回饋。</div>'
             f'<div class="list">{rows}</div>' + foot(6, n))
    out.append(('jp-card-06.png', page(inner)))

    # ── 7 交通卡儲值 ──
    # transit_in_base：官方把儲值列在方案的指定消費裡（CUBE 趣旅行），沒有另外的加碼層，和 gen.py 同一個判準
    tr = [(c, maxrate(c, 'transit')) for c in cards
          if tiers(c, 'transit') or c.get('transit_in_base')]
    tr.sort(key=lambda x: -x[1])
    rows = ('<div class="hd"><div class="num"></div><div class="nm">卡片</div>'
            '<div class="c2">儲值回饋</div></div>')
    for j, (c, r) in enumerate(tr, 1):
        lbl = '／'.join(t['label'] for t in tiers(c, 'transit')) or c.get('reg_short_transit') or ''
        ro = maxrate(c, 'transit', newbie=False)
        # 新戶那層 scope 是 any，會被算進儲值回饋。不標出來，老客戶會以為自己也有。
        note = f'{E(lbl[:30])}' + (f'　老客戶 {rate_txt(ro)}' if ro != r else '')
        rows += (f'<div class="row"><div class="num">{j:02}</div>'
                 f'<div class="nm">{E(c["name"])}<s>{note}</s></div>'
                 f'<div class="c2">{rate_txt(r)}</div></div>')
    inner = ('<div class="kick">Suica、PASMO、ICOCA</div>'
             f'<h1>官方寫明儲值也算的<br><em>有 {len(tr)} 張</em></h1>'
             '<div class="sub">多數卡的海外加碼只認實體消費，交通卡儲值不算。'
             '這幾張把儲值也列進回饋。</div>'
             '<div class="legend">儲值加碼多半另有單筆金額門檻與登錄限量，'
             '刷之前先看該卡的活動頁。</div>'
             f'<div class="list">{rows}</div>' + foot(7, n))
    out.append(('jp-card-07.png', page(inner)))

    # ── 8 五個關鍵動作 ──
    STEPS = [
        ('先確認這個月登錄了沒',
         '需要搶登錄的卡每月固定時間開放，額滿為止，沒登錄到就只有基本回饋。'),
        ('該切換的當天就要切',
         '在 App 切換權益方案的卡，看的是消費當日的狀態，事後補切沒有用。'),
        ('結帳一律選日圓',
         '選台幣是 DCC，匯率通常差 3 到 5%，而且多數銀行的海外加碼要求以外幣結帳。'),
        ('要面對面刷',
         '多數海外加碼限定當地實體商店的面對面交易，海外訂房平台、網購、訂閱常被排除。'),
        ('把加碼額度留給貴的東西',
         '加碼上限換算下來通常是一萬多元台幣，先刷小額會把額度用在回饋最少的地方。'),
    ]
    rows = ''.join(f'<div class="step"><i>{i:02}</i><div><b>{E(t)}</b>'
                   f'<span>{E(s)}</span></div></div>'
                   for i, (t, s) in enumerate(STEPS, 1))
    inner = ('<div class="kick">照著做卻拿不到，通常是這五件</div>'
             '<h1>怎麼<em>真的拿到</em>這些回饋</h1>'
             f'<div class="list">{rows}</div>'
             + foot(8, n, rate_note))
    out.append(('jp-card-08.png', page(inner)))

    # ── 9 六張卡的刷卡順序 ──
    # 社群上傳最廣的那種「先刷 A 再刷 B」清單，站上有 cap 可以把金額門檻補上去。
    # 綁定名單的加碼層（store_scope）不能算進一般消費的順序裡，那是另一條路徑。
    SIX = ['ctbc-uniopen', 'esun-kumamon', 'fubon-j',
           'ctbc-linepay', 'cathay-cube', 'esun-unicard']

    def gen_ts(c):
        """一般實體消費真正用得到的加碼層：排除新戶層與綁定店家名單的層。"""
        return [t for t in tiers(c, 'shop', newbie=False) if not t.get('store_scope')]

    def gen_rate(c):
        ts = gen_ts(c)
        base = 0 if any(t.get('no_base') for t in ts) else c['base']
        return round(base + sum(t['rate'] for t in ts), 2)

    def gen_hit(c):
        ts = [t for t in gen_ts(c) if t['cap']]
        return round(min(t['cap'] / (t['rate'] / 100) for t in ts)) if ts else 0

    def gen_floor(c):
        """加碼上限用完之後剩下的費率：只留沒有上限的那幾層。"""
        ts = [t for t in gen_ts(c) if not t['cap']]
        base = 0 if any(t.get('no_base') for t in ts) else c['base']
        return round(base + sum(t['rate'] for t in ts), 2)

    # 這一期已結束的卡不在 cards 裡，缺的名額用後面幾張補滿六張
    six = [x for sg in SIX + ['sinopac-dual', 'dbs-aov', 'hsbc-liveplus']
           for x in cards if x['slug'] == sg][:6]
    six.sort(key=lambda c: (-gen_rate(c), ease(c)))

    rows = ('<div class="hd"><div class="num"></div><div class="nm">卡片</div>'
            '<div class="c1">回饋</div><div class="c2">刷到這個金額就滿</div>'
            '<div class="c3">之後剩</div></div>')
    for j, c in enumerate(six, 1):
        h = gen_hit(c)
        fl = gen_floor(c)
        # 三種狀況要分開講：有上限就給金額；有加碼但官方沒寫上限；
        # 根本沒有加碼可以用完（這一欄全部是基本回饋）。第三種印成
        # 「官方沒寫上限」會變成斷言一件官方根本沒被問到的事。
        if h:
            lim = f'NT${h:,}'
        elif gen_ts(c):
            lim = '<small>官方沒寫上限</small>'
        else:
            lim = '<small>沒有加碼可以用完</small>'
        rows += (f'<div class="row"><div class="num">{j:02}</div>'
                 f'<div class="nm">{E(c["name"])}</div>'
                 f'<div class="c1">{rate_txt(gen_rate(c))}</div>'
                 f'<div class="c2">{lim}</div>'
                 f'<div class="c3">{rate_txt(fl)}</div></div>')

    # 綁名單的加碼：只有「贏得過一般順序第二名」的那幾張才會真的改變順序。
    # 第一名反正會先刷滿，所以門檻抓第二名。沒入選的不是沒有，是排不進來，
    # 要在卡上說出來，不能默默拿掉一列。
    second = gen_rate(six[1]) if len(six) > 1 else 0
    ex, ex_out = '', []
    for c in six:
        st = [t for t in tiers(c, 'shop', newbie=False) if t.get('store_scope')]
        if not st:
            continue
        r = round(c['base'] + sum(t['rate'] for t in st), 2)
        if r <= second:
            ex_out.append(f'{c["name"]}在它的指定店家是 {rate_txt(r)}，'
                          f'低於{six[1]["name"]}的 {rate_txt(second)}，排不進來')
            continue
        caps = [t['cap'] / (t['rate'] / 100) for t in st if t['cap']]
        lim = f'刷到 NT${round(min(caps)):,}' if caps else '官方沒寫上限'
        names = '・'.join(_SHOPNAME.get(x, x) for t in st for x in t['store_scope'])
        ex += ('<div class="grp">'
               f'<b>{E(c["name"])} {rate_txt(r)}<i>{lim}</i></b>'
               f'<s>{E(names)}<br>'
               + (f'這幾家先刷這張，{rate_txt(r)} 高過{E(six[0]["name"])}的 '
                  f'{rate_txt(gen_rate(six[0]))}，刷滿再照上面的順序'
                  if r > gen_rate(six[0]) else
                  f'{rate_txt(r)}沒有高過{E(six[0]["name"])}的 '
                  f'{rate_txt(gen_rate(six[0]))}，所以先把那張刷到上限，'
                  f'之後在這幾家才換過來')
               + '</s></div>')

    # 交通卡儲值是另一個 scope，上限也是分開的
    tr = ''
    for c in six:
        # 這裡要的是真的綁交通卡儲值的層。tiers() 會把 scope=any 的層一起回傳，
        # 熊本熊的指定商店加碼就是 any，不擋掉它會被誤印成交通卡那一類。
        if not any(t['scope'] == 'transit'
                   for t in tiers(c, 'transit', newbie=False)):
            continue
        tr += ('<div class="grp">'
               f'<b>{E(c["name"])} {rate_txt(maxrate(c, "transit", newbie=False))}'
               f'<i>刷到 NT${hit(c, "transit"):,}</i></b>'
               '<s>儲值和實體消費的上限分開算，兩層不疊在同一筆</s></div>')

    inner = ('<div class="kick">加碼有上限，順序才有意義</div>'
             '<h1>這六張，<em>照什麼順序刷</em></h1>'
             '<div class="sub">金額是台幣帳單，刷到那個數字加碼就用完，該換下一張。'
             '以既有卡友、日本一般實體消費計算。</div>'
             f'<div class="list">{rows}</div>'
             + ('<div class="legend">下面的情況跳出上面的順序。</div>' if ex or tr else '')
             + f'<div class="list">{ex}{tr}</div>'
             + (f'<div class="legend">{E("；".join(ex_out))}。</div>' if ex_out else '')
             + foot(9, n, rate_note))
    out.append(('jp-card-09.png', page(inner)))
    return out


def check(chrome, tmp, name, src):
    """量最後一列的底部有沒有超過頁尾頂端。被切掉的圖用看的不一定看得出來。"""
    probe = os.path.join(tmp, 'probe.html')
    open(probe, 'w', encoding='utf-8').write(src.replace(
        '</body>',
        '<script>document.title=JSON.stringify((()=>{'
        'const f=document.querySelector(".foot").getBoundingClientRect().top;'
        'const it=[...document.querySelectorAll(".row,.grp,.step,.note,.stat,.hd")];'
        'const b=it.length?Math.max(...it.map(e=>e.getBoundingClientRect().bottom)):0;'
        'return{gap:Math.round(f-b)}})())</script></body>'))
    r = subprocess.run([chrome, '--headless', '--disable-gpu', '--dump-dom',
                        '--virtual-time-budget=1500', f'file://{os.path.abspath(probe)}'],
                       capture_output=True, text=True, timeout=60)
    m = re.search(r'<title>(\{.*?\})</title>', r.stdout)
    if not m:
        print(f'   ! {name} 量不到版面，略過檢查')
        return
    gap = json.loads(htm.unescape(m.group(1)))['gap']
    if gap < 0:
        sys.exit(f'{name}：內容超出頁尾 {-gap}px，會被切掉。請減少筆數或縮小字級')
    print(f'   {name}  底部餘裕 {gap}px')


def main():
    CD = asof(json.load(open('cards.json', encoding='utf-8')))
    ap = json.load(open('apple.json', encoding='utf-8')) if os.path.exists('apple.json') else {}
    mid = (ap.get('rate', {}).get('jpy_twd_mid')
           or ap.get('rate', {}).get('jpy_twd') or 0.205)
    fee = CD['fx_fee']['typical']
    rate_note = f'匯率 {mid} ＋ 國外交易手續費 {fee:g}%　條件查證於 {CD["checked"]}'
    chrome = _chrome()
    os.makedirs(OUT, exist_ok=True)
    cards = build(CD, mid, fee, rate_note)
    with tempfile.TemporaryDirectory() as tmp:
        for name, src in cards:
            check(chrome, tmp, name, src)
            f = os.path.join(tmp, name + '.html')
            open(f, 'w', encoding='utf-8').write(src)
            png = os.path.join(OUT, name)
            subprocess.run([chrome, '--headless', '--disable-gpu', '--hide-scrollbars',
                            '--force-device-scale-factor=1', f'--window-size={W},{H}',
                            f'--screenshot={os.path.abspath(png)}',
                            f'file://{os.path.abspath(f)}'],
                           capture_output=True, timeout=90)
            if not os.path.exists(png):
                sys.exit(f'{name} 沒有產生出來')
    open(os.path.join(OUT, 'stamp.txt'), 'w').write(fingerprint(CD))
    print(f'完成 {len(cards)} 張，輸出到 {OUT}/')


if __name__ == '__main__':
    main()
