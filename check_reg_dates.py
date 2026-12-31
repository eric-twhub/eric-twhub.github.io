"""cards.json 的日期檢查，兩件事：

一、比對發卡行官網的逐月登錄時間和 reg_events（要連網）。
二、檢查每張卡的 period 有沒有過期（純本機日期比對，不連網）。

reg_events 的日期是人工填的。填錯不會有任何錯誤訊息，登錄日曆照樣算得出一個
看起來很合理的日期，讀者就會在錯的那天去登錄，而這些活動多半限量。

2026-10-18 踩過一次：富邦的交通卡加碼被填成每月 19 日，但 19 日其實是另一個
活動（亞洲精選）的開放日，兩者的每月名額同樣是 10,000 名所以被混在一起。
日曆因此在開放當天顯示「今天沒有活動開放登錄」。

失敗條件分兩種，因為這支會跑在每輪票價更新裡：
  抓不到、頁面結構變了、對不到活動段落 → 警告，離開碼 0。
    那代表這次驗不了，不代表資料錯。發卡行網站一抖就讓整輪票價停掉太貴。
  抓到了而且日期對不起來 → 錯誤，離開碼 1。那是真的要修的資料錯誤。
"""

import datetime
import json
import re
import sys
import urllib.request

# 期間快到期的提前警告天數。給自己留時間回查，而不是過期當天才炸。
EXPIRY_WARN_DAYS = 14

# period 的寫法不統一，有「2026/7/1 – 2026/12/31」，也有
# 「秋日遊 2026/10/1 – 2026/11/30；其餘方案依國泰世華公告」這種。
# 所以不去解析格式，改成抓出字串裡所有完整日期、取最晚的那個當結束日。
DATE_RE = re.compile(r'(20\d\d)/(\d{1,2})/(\d{1,2})')

UA = 'Mozilla/5.0 (compatible; eric-twhub-checker/1.0)'

# anchor 是那個活動在官網上的標題片段，用來把頁面切成一段一段。
# 同一頁會有好幾組「幾月：日期」清單，只靠名額或日期分不出是哪一個活動，
# 一定要先用標題切段，這正是上次填錯的原因。
SOURCES = [
    {
        'card': '台北富邦 J 卡',
        'url': ('https://www.fubon.com/banking/Personal/credit_card/'
                'all_card/omiyage/omiyage.htm'),
        'sections': [
            {'what': '日本交通卡加碼 7%', 'anchor': '日本三大交通卡最高'},
            {'what': '亞洲精選加碼 5%', 'anchor': 'J卡亞洲精選最高享'},
            {'what': '日韓泰加碼', 'anchor': '日韓泰加碼3%'},
        ],
    },
    {
        'card': '聯邦吉鶴卡',
        'url': 'https://activity.ubot.com.tw/2026JiHoCard/japan.htm',
        'sections': [
            {'what': '交通卡儲值 1.5%', 'anchor': '日本三大交通卡儲值1.5%-注意事項'},
        ],
    },
]

# 中信的開放時間寫法和富邦不同（「每週二 00:00開放」「每月6號10:00開放登錄」），
# 所以另外一組規則。同一頁有六個「每月6號」，一樣要先用標題切段。
CTBC = {
    'card': '中信 LINE Pay 卡',
    'url': ('https://www.ctbcbank.com/content/dam/minisite/long/'
            'creditcard/LINEPay/page_travel.html'),
    # 2027/1/1 起三檔都改成每月固定號數的中午 12:00；國外實體一個月放兩次（2、20 號）。
    'sections': [
        {'what': '不限國別國外實體店 5%（每月 2 號場）', 'anchor': '不限國別國外實體店'},
        {'what': 'Trip.com 5%、Airbnb 5%（限 Visa 卡）', 'anchor': 'Trip.com享'},
        {'what': '台灣虎航 10%（限 JCB 卡）', 'anchor': '台灣虎航享'},
    ],
}

CTBC_WEEK = re.compile(r'每週([一二三四五六日])開放([\d,]+)名')
CTBC_MONTH = re.compile(
    r'每月(\d{1,2})號(?:、\d{1,2}號)*\s*(上午|中午|下午)?\s*(\d{1,2}):(\d{2})\s*開放登錄')
WD = '一二三四五六日'

# 永豐是每季一次，日期逐季列在頁面上，格式和前兩家都不一樣。
SINOPAC = {
    'card': '永豐現金回饋 JCB 卡',
    'what': '日韓泰每季滿 2 萬加碼 5%',
    'url': ('https://bank.sinopac.com/sinopacBT/personal/credit-card/'
            'introduction/bankcard/cashcardJCB.html'),
}
SINOPAC_RE = re.compile(
    r'\[(20\d\d)第([一二三四])季\]\s*(20\d\d)/(\d{1,2})/(\d{1,2})\s*'
    r'(上午|下午)?(\d{1,2}):(\d{2})開放登錄')

# 年份三碼是民國年（聯邦這樣寫），四碼是西元年（富邦這樣寫）。
MONTH_RE = re.compile(
    r'(\d{1,2})月：\s*(\d{3,4})/(\d{1,2})/(\d{1,2})\s*(\d{1,2}):(\d{2})\s*起')


def fetch_text(url):
    # 預設就會跟隨轉址，但這一點要寫出來：中信那頁回 302，之前沒跟就拿到
    # 空的內容，因此被誤判成「要開瀏覽器才讀得到」。實際上跟完轉址就有，
    # 而且連燈箱裡的活動條款都在靜態 HTML 裡。
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read().decode('utf-8', 'replace')
    t = re.sub(r'<script.*?</script>', ' ', raw, flags=re.S)
    t = re.sub(r'<style.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = (t.replace('&nbsp;', ' ').replace('&amp;', '&')
          .replace('&lt;', '<').replace('&gt;', '>'))
    return re.sub(r'\s+', ' ', t)


def section_slices(text, sections):
    """把頁面切成 {what: 那一段的文字}。對不到的 anchor 回報出來。"""
    found, missing = [], []
    for s in sections:
        i = text.find(s['anchor'])
        if i < 0:
            missing.append(s)
        else:
            found.append((i, s))
    found.sort()
    out = {}
    for n, (i, s) in enumerate(found):
        end = found[n + 1][0] if n + 1 < len(found) else len(text)
        out[s['what']] = text[i:end]
    return out, missing


def read_schedule(chunk):
    """從一段文字裡讀出逐月的登錄日與時間。

    回傳 (day, time, 月份數)。各月的日期要一致才算得出一個「每月幾號」，
    不一致就回 None，因為本站的資料模型只存得下一個固定的日子。
    """
    hits = MONTH_RE.findall(chunk)
    if not hits:
        return None
    days = {int(d) for _, _, _, d, _, _ in hits}
    times = {f'{int(h):02d}:{mi}' for _, _, _, _, h, mi in hits}
    if len(days) != 1 or len(times) != 1:
        return None
    return days.pop(), times.pop(), len(hits)


def check_periods(cards, today):
    """每張卡的 period 有沒有過期。

    2026-10-20 踩到：中信 LINE Pay 卡的 period 還停在 2026/7/1 到 9/30，
    已經過了三週，而比較表那一欄照樣顯示。登錄日期有人驗，活動期間沒有，
    是做別的事時偶然翻到的。

    這一段不連網，所以官網抓不到也不影響它。
    """
    bad, warn = [], []
    for c in cards['cards']:
        p = c.get('period') or ''
        ds = [datetime.date(int(y), int(m), int(d))
              for y, m, d in DATE_RE.findall(p)]
        if not ds:
            warn.append(f"{c['name']}：period 裡讀不出完整日期（{p or '空的'}），驗不了")
            continue
        end = max(ds)
        left = (end - today).days
        if left < 0:
            bad.append(f"{c['name']}：活動期間寫到 {end}，已經過了 {-left} 天。"
                       f"原文「{p}」")
        elif left <= EXPIRY_WARN_DAYS:
            warn.append(f"{c['name']}：活動期間 {end} 到期，剩 {left} 天，該回查了")
        else:
            print(f'  期間還在　{c["name"]}：到 {end}，剩 {left} 天')
    return bad, warn


def check_ctbc(card):
    """中信：週檔看星期幾，月檔看幾號。回傳 (problems, notes)。"""
    bad, note = [], []
    try:
        text = fetch_text(CTBC['url'])
    except Exception as e:
        return [], [f"{CTBC['card']}：抓不到官網（{type(e).__name__}），這次驗不了"]
    chunks, missing = section_slices(text, CTBC['sections'])
    for s in missing:
        note.append(f"{CTBC['card']}：頁面上找不到「{s['anchor']}」，"
                    f"可能改版了，「{s['what']}」這次驗不了")
    events = {e['what']: e for e in (card.get('reg_events') or [])}
    for sec in CTBC['sections']:
        chunk = chunks.get(sec['what'])
        ev = events.get(sec['what'])
        if chunk is None or ev is None:
            if chunk is not None and ev is None:
                note.append(f"{CTBC['card']}／{sec['what']}：官網有，cards.json 沒有")
            continue
        if 'weekday' in sec:
            m = CTBC_WEEK.search(chunk)
            if not m:
                note.append(f"{CTBC['card']}／{sec['what']}：讀不出每週開放的星期與名額")
                continue
            wd = WD.index(m.group(1))
            quota = int(m.group(2).replace(',', ''))
            if ev.get('weekday') != wd:
                bad.append(f"{CTBC['card']}／{sec['what']}：官網是每週{m.group(1)}，"
                           f"cards.json 寫的是每週{WD[ev.get('weekday', 0)]}")
            elif ev.get('quota') != quota:
                bad.append(f"{CTBC['card']}／{sec['what']}：官網每週 {quota:,} 名，"
                           f"cards.json 寫的是 {ev.get('quota'):,} 名")
            else:
                print(f"  對得上　{CTBC['card']}／{sec['what']}："
                      f"每週{m.group(1)}，{quota:,} 名")
            # 開放時刻印在卡片標題之前，切段後不在這一段裡，所以這一項驗不到。
            note.append(f"{CTBC['card']}／{sec['what']}：開放時刻（cards.json 記 "
                        f"{ev.get('time')}）印在標題之前，切段後讀不到，這一項沒驗")
        else:
            m = CTBC_MONTH.search(chunk)
            if not m:
                note.append(f"{CTBC['card']}／{sec['what']}：讀不出每月開放時間")
                continue
            h = int(m.group(3))
            # 官網寫「下午1:00」，要換算成 24 小時制才比得了
            if m.group(2) == '下午' and h < 12:
                h += 12
            day, t_ = int(m.group(1)), f'{h:02d}:{m.group(4)}'
            if ev.get('day') != day or ev.get('time') != t_:
                bad.append(f"{CTBC['card']}／{sec['what']}：官網是每月 {day} 號 {t_}，"
                           f"cards.json 寫的是每月 {ev.get('day')} 號 {ev.get('time')}")
            else:
                print(f"  對得上　{CTBC['card']}／{sec['what']}：每月 {day} 號 {t_}")
    return bad, note


def check_sinopac(card):
    """永豐：每季一次，逐季列在頁面上，比對 reg_events 的 dates 陣列。"""
    try:
        text = fetch_text(SINOPAC['url'])
    except Exception as e:
        return [], [f"{SINOPAC['card']}：抓不到官網（{type(e).__name__}），這次驗不了"]
    found = {}
    for m in SINOPAC_RE.finditer(text):
        found[f'{m.group(1)}-{m.group(4):0>2}-{m.group(5):0>2}'] = m.group(0)
    if not found:
        return [], [f"{SINOPAC['card']}：頁面上讀不出任何季度開放日期，可能改版了"]
    ev = next((e for e in (card.get('reg_events') or [])
               if e['what'] == SINOPAC['what']), None)
    if ev is None:
        return [], [f"{SINOPAC['card']}：cards.json 沒有「{SINOPAC['what']}」這一筆"]
    ours = {x['open'] for x in (ev.get('dates') or [])}
    miss = sorted(set(found) - ours)
    if miss:
        return [], [f"{SINOPAC['card']}：官網有這幾季但 cards.json 沒記："
                    + '、'.join(miss)]
    print(f"  對得上　{SINOPAC['card']}／{SINOPAC['what']}："
          f"官網列的 {len(found)} 季都在 cards.json 裡")
    return [], []


def main():
    cards = json.load(open('cards.json', encoding='utf-8'))
    # 已經排好下一期的欄位（_from）先套上再比對，不然會拿舊的一期去對官網
    for _c in cards['cards']:
        for _f in sorted(_c.get('_from', []), key=lambda x: x['date']):
            _c.update(_f['set'])
    today = datetime.date.today()
    bad_period, warn_period = check_periods(cards, today)
    by_name = {c['name']: c for c in cards['cards']}
    problems, notes = [], []

    for src in SOURCES:
        card = by_name.get(src['card'])
        if card is None:
            notes.append(f"cards.json 裡沒有「{src['card']}」，略過")
            continue
        try:
            text = fetch_text(src['url'])
        except Exception as e:
            notes.append(f"{src['card']}：抓不到官網（{type(e).__name__}），這次驗不了")
            continue

        chunks, missing = section_slices(text, src['sections'])
        for s in missing:
            notes.append(f"{src['card']}：頁面上找不到「{s['anchor']}」，"
                         f"可能改版了，「{s['what']}」這次驗不了")

        events = {e['what']: e for e in (card.get('reg_events') or [])}
        for s in src['sections']:
            chunk = chunks.get(s['what'])
            if chunk is None:
                continue
            got = read_schedule(chunk)
            if got is None:
                notes.append(f"{src['card']}／{s['what']}："
                             f"讀不出一致的逐月登錄時間，這次驗不了")
                continue
            day, time_, months = got
            ev = events.get(s['what'])
            if ev is None:
                notes.append(f"{src['card']}／{s['what']}：官網寫每月 {day} 日 {time_}"
                             f"（{months} 個月份），但 cards.json 沒有這一筆")
                continue
            if ev.get('day') != day or ev.get('time') != time_:
                problems.append(
                    f"{src['card']}／{s['what']}：官網是每月 {day} 日 {time_}"
                    f"（{months} 個月份都一致），cards.json 寫的是"
                    f"每月 {ev.get('day')} 日 {ev.get('time')}")
            else:
                print(f"  對得上　{src['card']}／{s['what']}：每月 {day} 日 {time_}")

    for getter, nm in ((check_ctbc, CTBC['card']), (check_sinopac, SINOPAC['card'])):
        card = by_name.get(nm)
        if card is None:
            notes.append(f'cards.json 裡沒有「{nm}」，略過')
            continue
        b2, n2 = getter(card)
        problems += b2
        notes += n2

    for n in notes:
        print(f'::warning::登錄日期比對：{n}')
    for n in warn_period:
        print(f'::warning::活動期間：{n}')
    for p in problems:
        print(f'::error::登錄日期對不起來：{p}')
    # 2026-12-07 起過期只警告、不擋建置：gen.py 的 load_cards 會把 period 過了的卡移出比較與推薦，
    # 卡片頁標「這一期已結束」。原本擋建置是怕舊費率繼續被拿來排名；那件事網站自己處理了，
    # 而 12/31 有十幾張卡同時到期，擋下來會讓整站（票價、到期自動下架的區塊）停在 12/31。
    for p in bad_period:
        print(f'::warning::活動期間已過期，網站已改標上一期、移出比較：{p}')

    if problems:
        print('\n修正 cards.json 的 reg_events 之後再推。'
              '同一頁常有好幾個活動的登錄日清單，確認你改的是對的那一個。')
    if bad_period:
        print('\n過期的卡要去發卡行官網查現行期間，把 cards.json 的 period 更新。'
              '順便看回饋率、上限與名額有沒有一起改，換檔期時那幾項常常一起動。')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
