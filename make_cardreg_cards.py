# -*- coding: utf-8 -*-
"""旅日信用卡登錄日曆的分享圖卡（1080×1350，4:5）。骨架見 cardkit.py。

資料同 /japan-card-register/（cards.json 的 reg_events），不另外維護一份。
日期是算出來的：月曆那張按建置當月產生，所以每個月重跑就會換成當月。

輸出：japan-card-register/cards/reg-01.png …
"""
import sys, json, calendar, datetime
import cardkit as K
from cards_asof import asof, today as _today

E = K.E
WD = ['一', '二', '三', '四', '五', '六', '日']
OUT = 'japan-card-register/cards'

CSS = """
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:7px;margin-top:22px}
.ch{font-size:20px;color:#8a847c;text-align:center;padding:2px 0}
.cc{min-height:122px;border:1px solid #e5e3de;border-radius:9px;padding:8px 9px;
 background:#fff}
.cc.pad{border:none;background:none}
.cc u{display:block;font-size:23px;color:#8a847c;text-decoration:none;font-weight:700}
.cc s{display:block;text-decoration:none;font-size:16px;line-height:1.3;
 margin-top:5px;color:#3f3b37;word-break:keep-all}
.cc s i{font-style:normal;display:block;font-size:14px;color:#8a847c;margin-top:1px}
.cc.has{border:3px solid #c2410c}
.cc.has u{color:#c2410c}
.cc.past{opacity:.4}
.lg{font-size:21px;color:#63605c;margin-top:16px}
.lg i{font-style:normal;display:inline-block;width:17px;height:17px;border:3px solid #c2410c;
 border-radius:4px;margin-right:7px;vertical-align:-2px}
.r5 .v{flex:0 0 250px}
.r5 .v small{line-height:1.5}
"""


def events(d):
    out = []
    for c in d['cards']:
        for e in c.get('reg_events', []):
            out.append((c, e))
    return out


def cyc_zh(e):
    """多久要登錄一次，和 gen.py 的 _rg_cycle_zh 同一套判斷。
    看的是資格（valid）而不是開放週期：每週二放名額不等於每週要重登。"""
    v = e.get('valid') or ''
    if e['cycle'] == 'once':
        return '期間內一次'
    if '當季' in v or e['cycle'] == 'quarterly':
        return '每季一次'
    if '期間內登錄一次' in v:
        return '期間內一次'
    if e['cycle'] == 'weekly':
        return '每週要重登'
    if '每月都要' in v or e['cycle'] == 'monthly':
        return '每月要重登'
    return '官網未寫'


def when(e):
    t = e.get('time', '')
    if e['cycle'] == 'monthly':
        s = f'每月 {e["day"]} 號'
        return s + (f' {t}' if t else '')
    if e['cycle'] == 'weekly':
        return f'每週{WD[e["weekday"]]}' + (f' {t}' if t else '')
    if e['cycle'] == 'quarterly':
        return '每季一次'
    if e['cycle'] == 'once':
        return '期間內一次'
    return '官網沒寫'


def build(d):
    d = asof(d)
    today = _today()
    y, m = today.year, today.month
    ev = events(d)
    note = f'登錄時間查證於 {d["checked"]}'
    out = []
    # 同一張卡不同檔期那張（第 5 類）只替有補上顯示欄位的卡產生
    multi = {}
    for c, e in ev:
        if e.get('rate_txt'):
            multi.setdefault(c['name'], []).append(e)
    for nm, es in list(multi.items()):
        if len(es) < 2:
            del multi[nm]

    # ── 1 封面 ──
    # 第 3 張放要定期重登的（每月、每週、每季），第 4 張放整個活動期間登一次就好的。
    # 分組看資格不看開放週期：中信 LINE Pay 國外實體每週二放名額，但登一次整季有效。
    RECUR = ('每月要重登', '每週要重登', '每季一次')
    recur = [(c, e) for c, e in ev if cyc_zh(e) in RECUR]
    # 同一個活動掛在好幾張卡上（2026-12 聯邦吉鶴、M、賴點共用同一檔海外加碼、
    # 同一個 1,350 名），圖上併成一列，名額才不會看起來像各自 1,350
    groups = {}
    for c, e in recur:
        k = (c['slug'].split('-')[0], e['what'], e['cycle'], e.get('day'),
             e.get('time'), e.get('quota'))
        groups.setdefault(k, []).append((c, e))
    rgroups = list(groups.values())
    # 登錄一次就好的：一頁放不下 5 檔以上（2026-12 加到 8 檔，超出頁尾 394px），
    # 超過就平分成兩頁
    once = [(c, e) for c, e in ev if (c, e) not in recur]
    if len(once) > 5:
        h = (len(once) + 1) // 2
        once_pages = [once[:h], once[h:]]
    else:
        once_pages = [once]
    n = 3 + len(once_pages) + (1 if multi else 0)
    LB[:] = [('reg-01.png', '加碼要先登錄', '而且各家不同天'),
             ('reg-02.png', '這個月要登錄的日子', '月曆一眼看完'),
             ('reg-03.png', '每月或每季要重登的', '錯過等下一期')]
    days = sorted({e['day'] for c, e in ev if e['cycle'] == 'monthly'})
    cover = ('<div class="kick">旅日信用卡</div>'
             f'<h1>加碼要先登錄<br><em>而且各家不同天</em></h1>'
             f'<div class="sub">沒登錄就是只剩基本回饋，而且多數活動'
             f'不能回溯到登錄前的消費。</div>'
             '<div class="stat">'
             f'<div><b>{len(ev)}</b><span>個加碼活動<br>要登錄</span></div>'
             f'<div><b>{len(rgroups)}</b><span>個要定期<br>重新登錄</span></div>'
             f'<div><b>{len(days)}</b><span>個不同的<br>開放日期</span></div>'
             f'<div><b>{len(set(c["slug"] for c, e in ev))}</b>'
             f'<span>張卡<br>逐張查證</span></div></div>'
             f'<div class="note">每月固定的日子：'
             + '、'.join(f'{x} 號' for x in days)
             + '。'
             + ('另有每週固定開放的。' if any(e['cycle'] == 'weekly' for c, e in ev) else '')
             + ('另有每季才一次的。' if any(e['cycle'] == 'quarterly' for c, e in ev) else '')
             + '</div>'
             + K.foot(1, n, note))
    out.append(('reg-01.png', K.page(cover, 'cover')))

    # ── 2 當月月曆 ──
    # 同一天同一張卡可能有好幾個活動（中信 6 號就有兩個，還疊到每週二），
    # 卡名重複印三次只是把格子塞滿，所以一張卡一行，時間併在後面。
    mark = {}

    def put(dd, c, tag):
        mark.setdefault(dd, {}).setdefault(c['name'], []).append(tag)

    last = calendar.monthrange(y, m)[1]
    for c, e in ev:
        if e['cycle'] == 'monthly':
            put(min(e['day'], last), c, e.get('time', ''))
        elif e['cycle'] == 'weekly':
            for dd in range(1, last + 1):
                if datetime.date(y, m, dd).weekday() == e['weekday']:
                    put(dd, c, e.get('time', ''))
        elif e['cycle'] in ('quarterly', 'once'):
            # once 也可能分批放名額（兆豐好評加碼），和 gen.py 的日曆一樣標在開放那天
            for x in e.get('dates', []):
                yy, mm, dd = map(int, x['open'].split('-'))
                if (yy, mm) == (y, m):
                    put(dd, c, '已額滿' if x.get('full') else e.get('time', ''))
    cells = '<div class="cc pad"></div>' * datetime.date(y, m, 1).weekday()
    for dd in range(1, last + 1):
        who = mark.get(dd, {})
        cls = 'cc' + (' has' if who else '') + (' past' if dd < today.day else '')
        body = ''
        for nm, tags in who.items():
            ts = [t for t in dict.fromkeys(tags) if t]
            body += f'<s>{E(nm)}<i>{E(" / ".join(ts))}</i></s>'
        cells += f'<div class="{cls}"><u>{dd}</u>{body}</div>'
    inner = ('<div class="kick">這個月</div>'
             f'<h1>{y} 年 {m} 月<br><em>要登錄的日子</em></h1>'
             '<div class="cal">'
             + ''.join(f'<div class="ch">{w}</div>' for w in WD)
             + cells + '</div>'
             '<div class="lg"><i></i>橘框就是那天開放登錄。淡掉的是已經過去的日子。</div>'
             + K.foot(2, n, note))
    out.append(('reg-02.png', K.page(inner, extra_css=CSS)))

    # ── 3 每月／每週要重登的 ──
    rows = ('<div class="hd"><div class="no"></div><div class="nm">卡片與加碼</div>'
            '<div class="v">開放時間</div></div>')
    for i, g in enumerate(sorted(rgroups, key=lambda g: (
            g[0][1].get('day', 99), g[0][1].get('time', ''))), 1):
        c, e = g[0]
        q = (f'{e["quota"]:,} 名' if e.get('quota') else e.get('quota_unit', ''))
        nm = '、'.join(x[0]['name'] for x in g)
        if len(g) > 1:
            q += f'（{len(g)} 張卡共用）'
        rows += (f'<div class="row"><div class="no">{i:02}</div>'
                 f'<div class="nm">{E(nm)}<s>{E(e["what"])}　·　{E(cyc_zh(e))}　·　{E(q)}</s></div>'
                 f'<div class="v">{E(when(e))}</div></div>')
    inner = ('<div class="kick">錯過就要等下一期</div>'
             '<h1>每月或每季<br><em>要重新登錄的</em></h1>'
             '<div class="sub">這幾個登錄一次不夠，時間到了要再登一次。</div>'
             f'<div class="list">{rows}</div>' + K.foot(3, n, note))
    # 每月要重登的檔數變多時（2026-11 聯邦海外加碼加進來變成 8 檔）列距收一點，
    # 不然最後一列會壓到頁尾
    out.append(('reg-03.png', K.page(
        inner, extra_css='.row{padding:11px 0}' if len(rgroups) >= 8 else '')))

    # ── 4 登錄一次就好的，與限量提醒 ──
    pg = 4
    for k, part in enumerate(once_pages):
        rows = ''
        for c, e in part:
            tail = ''
            for x in e.get('dates', []):
                tail += f'{x["label"]}：{x["open"]} 開放'
                tail += (f'，{x["full"]} 額滿。' if x.get('full') else
                         f'（{x["note"]}）。' if x.get('note') else '。')
            rows += (f'<div class="blk"><b>{E(c["name"])}'
                     f'<span class="tag">{E(when(e))}</span></b>'
                     f'<s>{E(e["what"])}。{E(e.get("valid", ""))}'
                     + (f'<br>{E(tail)}' if tail else '') + '</s></div>')
        mark = (f' {"①②③"[k]}' if len(once_pages) > 1 else '')
        inner = ('<div class="kick">這幾個不用一直搶</div>'
                 f'<h1>登錄一次就好的{mark}<br><em>整個活動期間有效</em></h1>'
                 '<div class="sub">活動期間內登錄成功一次就有資格。有些會分批放名額，'
                 '那是給還沒登到的人，登過的不用再登。</div>'
                 f'<div class="list">{rows}</div>' + K.foot(pg, n, note))
        fn = f'reg-{pg:02}.png'
        out.append((fn, K.page(inner)))
        LB.append((fn, '登錄一次就好的' + mark, '整個活動期間有效'))
        pg += 1

    # ── 5 同一張卡的不同檔期 ──
    # 連著幾天開放的那幾檔最容易被當成同一套規則，但登錄週期、上限、
    # 適用地區全都不一樣。只替有補上顯示欄位的卡產生，沒補的不硬湊。
    if multi:
        blocks = ''
        for nm, es in multi.items():
            es = sorted(es, key=lambda x: (x.get('day', 99), x.get('time', '')))
            for e in es:
                cyc = ('每月要重登' if '每月都要' in (e.get('valid') or '')
                       else '每季一次' if '當季' in (e.get('valid') or '')
                       else when(e))
                q = f'{e["quota"]:,} 名／{e.get("quota_unit", "")}' if e.get('quota') else ''
                big, _, rest = e['rate_txt'].partition('（')
                blocks += (
                    f'<div class="row"><div class="no">{e["day"]}</div>'
                    f'<div class="nm">{E(e["what"])}'
                    f'<s>{E(e.get("time", ""))} 開放　·　{E(cyc)}'
                    + (f'　·　{E(q)}' if q else '') + '</s></div>'
                    f'<div class="v">{E(big.strip())}'
                    f'<small>{E(rest.rstrip("）"))}<br>上限 {E(e["cap_txt"])}</small>'
                    '</div></div>')
        _nm = '、'.join(multi)
        # 檔數與日期照當期資料寫：2027/1/1 起富邦 J 的亞洲精選結束，只剩兩檔
        _k = max(len(v) for v in multi.values())
        _K = '兩三四五'[_k - 2] if 2 <= _k <= 5 else str(_k)
        _ds = '、'.join(f'{x} 日' for x in sorted({e['day'] for v in multi.values()
                                                 for e in v if e.get('day')}))
        _asia = any('亞洲精選' in e['what'] for v in multi.values() for e in v)
        _pd = next(iter(next(iter(multi.values()))))['period']
        inner = ('<div class="kick">日期很近，規則卻不一樣</div>'
                 f'<h1>同一張卡<br><em>{_K}檔{_K}種規則</em></h1>'
                 f'<div class="sub">{E(_nm)}。開放日分別是每月 {_ds}，'
                 f'名額與回饋上限也不同，最容易記錯的是這裡。</div>'
                 f'<div class="list r5">{blocks}</div>'
                 f'<div class="note">使用期間（消費要落在這段）：{E(_pd)}。'
                 f'{_K}檔的登錄都到月底 23:59。'
                 + ('亞洲精選的適用地區是中港澳星馬越，不含日本。' if _asia else '')
                 + '</div>'
                 + K.foot(pg, n, note))
        fn = f'reg-{pg:02}.png'
        out.append((fn, K.page(inner, extra_css=CSS)))
        LB.append((fn, f'同一張卡{_K}檔{_K}種規則', '開放日與上限都不同'))
    return out


# 圖卡清單（檔名、標題、副標），build() 依實際產生的頁數填，寫進 index.json 給 gen.py
LB = []


def payload(d):
    d = asof(d)
    return [[c['name'], c.get('reg_events')] for c in d['cards']
            if c.get('reg_events')] + [d['checked']]


def fingerprint(d):
    return K.digest(payload(d))


if __name__ == '__main__':
    K.run('cards.json', OUT, build, payload)
    import os
    json.dump([{'file': f, 'title': t, 'sub': s} for f, t, s in LB],
              open(os.path.join(OUT, 'index.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
