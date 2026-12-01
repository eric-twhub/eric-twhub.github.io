# page: /japan-ski-lift-ticket/ | Early-bird ski lift tickets: discounts, deadlines and the snow forecast | Winter and seasonal events
# 雪票早鳥英文版。資料同 ski-ticket.json；截止日相關（下一道截止日、已截止幾個）在這裡用同一個算法重算，
# 不沿用中文區塊的 _st_next（那個名字後面被別的區塊蓋掉了）。
# 英文翻譯以中文的 key（雪場日文名、日期、題目）對應；_ESL_OF 是翻譯當時整份 ski-ticket.json（不含 checked）的雜湊，
# 中文改了建置會印「英文版待更新」，對不到的項目英文頁先不放。
# 不放：台幣價格（完美行的價格改寫成折扣與比例）、Klook／KKday 那一張通路卡、台灣地址與台幣匯率兩條待查、
# 分享圖卡（圖上是中文）、台灣飛雪場門戶的機票、雪具託運互連（台灣航空的規定）。
# 中文 calendar 最後一列 12/1 已改成「12/22 那份等不到」，英文只寫 11/24 那份。
if 'ST' in globals():
    _ESL_OF = '1f69ab2a'
    _esl_h = hashlib.sha1(json.dumps({k: v for k, v in ST.items() if k != 'checked'}, ensure_ascii=False,
                                     sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _esl_h != _ESL_OF:
        _en_todo.append(f'雪票早鳥：ski-ticket.json 改過（新雜湊 {_esl_h}），對照英文模組更新後改 _ESL_OF')

    def _esl_miss(what):
        _en_todo.append(f'雪票早鳥：「{what[:20]}」沒有英文')

    def _esl_ymd(s):
        d = datetime.date.fromisoformat(s[:10])
        return f'{_EN_MON[d.month - 1]} {d.day}, {d.year}'

    def _esl_ts(s):
        # '2026-09-18 14:00' → 'Sep 18, 2026, 14:00'
        return _esl_ymd(s) + (f', {s[11:]}' if len(s) > 10 else '')

    def _esl_lk(u, t, lang=''):
        return (f'<a href="{html.escape(u)}" rel="nofollow noopener" target="_blank">{html.escape(t)}</a>'
                + (f' (in {lang})' if lang else ''))

    def _esl_pct(lo, mid, hi):
        return ('<span class="stb">'
                f'<i style="width:{lo}%;background:#e07a3f">{lo}</i>'
                f'<i style="width:{mid}%;background:var(--line);color:var(--fg)">{mid}</i>'
                f'<i style="width:{hi}%;background:#3f7ae0">{hi}</i></span>')

    _esl_J = ST['jma']
    _esl_M3 = _esl_J['m3']
    _esl_JR = _esl_J['rules']
    _esl_sm = '<br><small style="color:var(--dim)">'

    _ESL_PREF = {'岩手': 'Iwate', '群馬': 'Gunma', '岐阜': 'Gifu', '新潟': 'Niigata', '長野': 'Nagano', '宮城': 'Miyagi',
                 '富山': 'Toyama', '山形': 'Yamagata', '福島': 'Fukushima', '福井': 'Fukui', '広島': 'Hiroshima', '北海道': 'Hokkaido'}
    # 雪場日文名 → (英文名, 英文備註)
    _ESL_TK = {
     '網張温泉スキー場': ('Amihari Onsen', ''),
     'パルコール嬬恋リゾート': ('Palcall Tsumagoi Resort',
        'Elementary school ticket ¥3,500 → ¥1,000, the deepest discount on this site, with a deadline of Nov 30'),
     'めいほうスキー場': ('Meiho', ''),
     '池の平温泉アルペンブリックスキー場': ('Ikenotaira Onsen Alpen Blick', ''),
     '軽井沢スノーパーク': ('Karuizawa Snow Park', "Separate weekday, weekend-and-holiday and peak-day prices; you can't switch if you buy the wrong one"),
     '赤倉観光リゾートスキー場': ('Akakura Kanko Resort', 'Paper tickets already marked as limited stock'),
     '富士見パノラマリゾート': ('Fujimi Panorama Resort', 'Also a set ticket, ¥8,000 → ¥7,300, on sale until Feb 28, 2027'),
     '佐久スキーガーデン「パラダ」': ('Saku Ski Garden Parada (north and south)', ''),
     'みやぎ蔵王えぼしリゾート': ('Miyagi Zao Eboshi Resort', ''),
     'つがいけマウンテンリゾート': ('Tsugaike Mountain Resort', 'The highest list price in this table'),
     '立山山麓スキー場': ('Tateyama Sanroku', 'Paper only, and already sold out'),
     '天元台高原': ('Tengendai Kogen', ''),
     'White Resort 白馬さのさか': ('White Resort Hakuba Sanosaka', ''),
     '石打丸山スキー場': ('Ishiuchi Maruyama', 'An 8.5-hour flex-time ticket, not a full-day ticket'),
     'ニノックススノーパーク': ('Ninox Snow Park', ''),
     'ノルンみなかみスキー場': ('Norn Minakami', ''),
     '会津高原だいくら・南郷スキー場': ('Aizu Kogen Daikura and Nango', 'Valid at both resorts'),
     '舞子スノーリゾート': ('Maiko Snow Resort', 'Also valid for night skiing'),
     'キューピットバレイ': ('Cupid Valley', ''),
     '竜王スキーパーク': ('Ryuoo Ski Park', 'Also a book of 3 tickets, ¥18,000 → ¥12,900'),
     '爺ガ岳スキー場': ('Jiigatake', ''),
     '福井和泉スキー場': ('Fukui Izumi', ''),
     '恐羅漢スノーパーク': ('Osorakan Snow Park', '9-hour ticket'),
     'ホワイトピアたかす': ('Whitepia Takasu', 'The latest deadline of all'),
    }
    _ESL_FORM = {'p': 'Paper only', 'e': 'E-ticket only', 'pe': 'Paper or e-ticket'}

    # 誤解：中文題目 → (英文題目, 英文內文 HTML, 出處名稱)
    _ESL_MYTH = {
     '早鳥票會把我的日期綁死': ("Early-bird tickets lock me into dates",
        "They don't. Maiko Snow Resort's early-bird 1-day pass, for example, says on its product page that it's valid for the 2026-27 season "
        "(利用期間：2026-27シーズン有効) with no blackout dates (利用不可日：なし), so you can use it any day of the season, peak days included. "
        "What you lock in is the <b>resort</b>, not the date. (A few products are exceptions: Karuizawa Snow Park, for one, has separate weekday, "
        "weekend-and-holiday and peak-day prices, and you can't switch if you buy the wrong one.)",
        'SURF&SNOW: Maiko Snow Resort early-bird 1-day pass'),
     '反正沒去就退掉': ("If I don't go, I'll just cancel",
        "You can't. Article 4 of SURF&SNOW's terms says you can cancel by telling the office before 23:59 on the day you order. After that deadline, "
        "it 'will not accept any replacement, change or cancellation of lift tickets, for any reason whatsoever'. You can't change the quantity or "
        'ticket type either; the only way is to cancel the whole order and buy again.',
        'SURF&SNOW lift ticket terms, Article 4'),
     '雪場沒開的話應該會賠': ("If the resort doesn't open, they'll compensate me",
        "They won't. The product page itself says the lift ticket doesn't guarantee the resort's operating period or hours, and asks buyers to accept "
        'in advance that the season may be shortened by weather, snow conditions or other reasons. If the season is cut short for lack of snow, '
        'the risk is on the buyer. Put this together with the rule above and you have the real cost of an early-bird ticket.',
        'SURF&SNOW product page: notes before buying'),
     '共通券就是「安全版的早鳥票」': ("A multi-resort pass is the 'safe' early-bird ticket",
        "A multi-resort pass solves 'which resort', not 'can I get my money back'. WAmazing's 22-resort 1-day pass says on its product page "
        "'You can't cancel this item'. And it's priced for the expensive resorts: on the same site, a single ticket for Fujimi Panorama in Nagano "
        'costs two-thirds of the 22-resort pass. If you were going to a cheaper resort anyway, the extra buys you options, not insurance.',
        'WAmazing Snow: 22-resort 1-day pass'),
    }

    # 時間表：日期 → (英文標題, 英文說明)
    _ESL_CAL = {
     '2026-09-18': ('JMA issues its cold-season forecast',
        '50% chance of below-normal snowfall on the Sea of Japan side of eastern and western Japan; 40% against 40% on the northern side.'),
     '2026-09-30': ('First batch of early-bird deadlines',
        'The September prices for five resorts end on this day: Amihari Onsen, Palcall Tsumagoi, Meiho, Karuizawa Snow Park and Ikenotaira Onsen. '
        'This batch has to be decided before any forecast revision.'),
     '2026-10-20': ('Cold-season forecast reviewed: no change',
        'JMA issued the 3-month forecast for November to January on this day and reviewed the cold-season forecast at the same time. '
        'Its conclusion: after considering new forecast data, there is no change to the cold-season forecast issued on September 18. '
        'So the September 18 snowfall probabilities stand. Checked on Oct 22, 2026.'),
     '2026-10-30': ('Second batch of deadlines',
        'Akakura Kanko, the first round of Fujimi Panorama, Saku Parada and Karuizawa Prince (early season) ended on Oct 30 or 31. '
        'This batch could wait for the Oct 20 review, but since nothing changed, buyers had exactly the same information as the September batch.'),
     '2026-11-15': ('The 1-month forecast starts including snowfall for northern and eastern Japan',
        "JMA's note 1: snowfall for northern and eastern Japan only appears in 1-month forecasts issued between Nov 15 and Mar 1, and for western Japan "
        'between Dec 1 and Feb 14. The 1-month forecast comes out every Thursday at 14:30. This is the rule for the 1-month forecast; '
        'the 3-month forecast follows a different one (see below).'),
     '2026-11-21': ('The 22-resort pass becomes valid', "WAmazing's multi-resort pass is valid from Nov 21, 2026 to May 16, 2027."),
     '2026-11-24': ('3-month forecast (Dec to Feb): first snowfall figures for eastern and western Japan',
        "JMA's note 2: in the 3-month forecast, snowfall for eastern and western Japan only appears in the November and December issues. "
        'So the updated season snowfall outlook for the Sea of Japan side of Honshu comes with this one. JMA also says that from the November '
        '3-month forecast on, you should use the latest 3-month forecast for winter instead of the cold-season forecast. '
        'This date comes before the Nov 30 and Dec 18 deadlines.'),
     '2026-11-30': ('Third batch of deadlines',
        'Miyagi Zao Eboshi, Tsugaike, Tateyama Sanroku, Togakushi, Kiso Fukushima and Mineyama Kogen end on this day.'),
     '2026-12-10': ('22-resort pass sales end', 'Limited to 5,000 and ends early if sold out. On sale since Aug 1, 2026.'),
     '2026-12-18': ('The biggest batch of deadlines',
        'Maiko, Ishiuchi Maruyama (Dec 15), Ninox (Dec 16), Norn Minakami (Dec 17), Daikura and Nango, Cupid Valley, Ryuoo, Jiigatake, Fukui Izumi '
        'and the Smile Resort 5-resort pass. This batch has the best information: by then the Nov 24 3-month forecast has been issued, '
        'with the season snowfall outlook for the Sea of Japan side of eastern and western Japan.'),
    }
    _ESL_KIND = {'jma': ('Forecast', '#3f7ae0'), 'cut': ('Deadline', '#e07a3f'), 'use': ('Valid from', 'var(--dim)')}

    # 気象庁 的分區
    _ESL_REG = {
     '北日本日本海側': 'Sea of Japan side, northern Japan', '東日本日本海側': 'Sea of Japan side, eastern Japan',
     '西日本日本海側': 'Sea of Japan side, western Japan',
     '北日本': 'Northern Japan', '東日本': 'Eastern Japan', '西日本': 'Western Japan', '沖繩・奄美': 'Okinawa and Amami',
     '北海道、東北': 'Hokkaido, Tohoku', '新潟、長野、群馬北部': 'Niigata, Nagano, northern Gunma', '不含九州北部': 'excluding northern Kyushu',
     '關東甲信、東海、北陸': 'Kanto-Koshin, Tokai, Hokuriku', '近畿以西': 'Kinki and further west', '': '',
     '對半。這是三個分區裡唯一沒有偏向偏少的': "Even. The only one of the three regions not tilted toward below normal",
     '偏少的機率最高': 'Below normal is the most likely',
     '和寒候期予報 給同一個分區的數字一樣': 'The same as the cold-season forecast for this region',
    }

    def _esl_reg(s):
        e = _ESL_REG.get(s)
        if e is None:
            _esl_miss(s)
            return ''
        return e

    def _esl_snow(rows):
        return ''.join(f'<tr><td><b>{_esl_reg(r[0])}</b>{_esl_sm}{_esl_reg(r[1])}</small></td>'
                       f'<td>{_esl_pct(r[2], r[3], r[4])}</td><td>{_esl_reg(r[5])}</td></tr>' for r in rows)

    def _esl_temp(rows):
        return ''.join(f'<tr><td><b>{_esl_reg(r[0])}</b>' + (f'{_esl_sm}{_esl_reg(r[1])}</small>' if r[1] else '')
                       + f'</td><td>{_esl_pct(r[2], r[3], r[4])}</td></tr>' for r in rows)

    _ESL_RULE_DOC = {
     '3 か月予報': ('3-month forecast (3か月予報)',
        'Northern Japan: only the forecasts issued from October to January. Eastern and western Japan: only the two issued in November and December.'),
     '1 か月予報': ('1-month forecast (1か月予報)',
        'Northern and eastern Japan: only forecasts issued between Nov 15 and Mar 1. Western Japan: only those issued between Dec 1 and Feb 14. '
        'The 1-month forecast comes out every Thursday at 14:30.'),
    }

    # 共通券：中文名 → dict
    _ESL_COMMON = {
     '22 座雪場共通 1 日券': {
        'n': '22-resort 1-day pass', 'who': 'WAmazing Snow', 'price': '34% off its list price',
        'cut': 'Dec 10, 2026; limited to 5,000, ends early if sold out', 'valid': 'Nov 21, 2026 to May 16, 2027',
        'pick': "No need to choose a resort or date when you buy; exchange it at the resort",
        'cancel': "Can't be cancelled. The product page says 'You can't cancel this item'",
        'resorts': 'Furano, Shizukuishi, Manza Onsen, Shiga Kogen Yakebitaiyama, Naeba, Kagura, Muikamachi Hakkaisan, Hunter Mountain Shiobara, '
                   'Tambara, Tangram, Tateshina Tokyu, JAM Fukui Katsuyama, Fujimi Panorama, Tsugaike Kogen, Sugadaira Kogen, Meiho, Kawaba, '
                   'Hakuba Iwatake, Ryuoo, Miyagi Zao Eboshi, Oguna Hotaka, Kashimayari',
        'note': "The only way on this page to get an early-bird ticket for Furano. But it's priced for expensive resorts like Naeba and Furano: "
                'on the same site, a single ticket for Fujimi Panorama in Nagano costs two-thirds of this pass. The extra buys 22 options, not a refund.',
        'lang': ''},
     '白馬 2 場共通 1 日券': {
        'n': 'Hakuba 2-resort 1-day pass', 'who': 'WAmazing Snow', 'price': '15% off its list price', 'cut': 'Dec 11, 2026',
        'valid': 'See the product page', 'pick': 'Either Hakuba Cortina or Hakuba Norikura Onsen',
        'cancel': "Per the product page's cancellation policy", 'resorts': 'Hakuba Valley Hakuba Cortina, Hakuba Valley Hakuba Norikura Onsen',
        'note': "Only 15% off, and the two resorts are next to each other, so it doesn't spread the risk much.", 'lang': 'Traditional Chinese'},
     'スマイルリゾート 5 雪場共通 1 日券': {
        'n': 'Smile Resort 5-resort 1-day pass (スマイルリゾート)', 'who': 'SURF&SNOW', 'price': '¥4,700 (list ¥7,300, 35% off)',
        'cut': 'Dec 18, 2026', 'valid': '2026-27 season', 'pick': 'Any of the five; there is an e-ticket version (no shipping fee)',
        'cancel': 'Can be cancelled until 23:59 on the day you order, not after',
        'resorts': 'Maiko, Yuzawa Nakazato, Muikamachi (Muika), Ninox, Cupid Valley',
        'note': "All five are in Niigata, on the Sea of Japan side of eastern Japan, so it hedges which resort has more snow, not the snow across the "
                'whole region. A single Maiko ticket is ¥4,600, so ¥100 more gets you four more choices; the premium here is far smaller than on the 22-resort pass.',
        'lang': 'Japanese'},
    }

    # 通路：中文名 → dict（cur 為 None 的那一列不放）
    _ESL_CH = {
     'SURF&SNOW': {
        'n': 'SURF&SNOW', 'lang': 'Japanese only', 'cur': 'Yen', 'pay': 'VISA, Mastercard, JCB, AMEX, Diners; single payment only',
        'deliver': "Two options. Paper tickets go by Yamato Transport for a flat ¥660 anywhere in Japan, and orders placed from September to November "
                   "only ship 'from late October, once stock is in'. E-tickets (Smart Lift, スマリフ) have no shipping fee and are issued from "
                   'your member page after purchase.',
        'need': "For e-tickets you must register as a SURF&SNOW member, and on site you have to get the ticket verified at a counter "
                "(the product page says it isn't 'direct-in'). The site also asks you to check that your phone is a supported model before buying.",
        'cancel': 'Can be cancelled until 23:59 on the day you order; after that, not accepted for any reason',
        'good': 'The most products, and the source for the resorts on this page. E-tickets have no shipping fee and need no delivery address in Japan.',
        'bad': "All in Japanese. In practice, paper tickets can only be sent within Japan. Customer support is by email only and doesn't reply on "
               'weekends or Japanese holidays.',
        'src_lang': 'Japanese'},
     '完美行 WAmazing Snow': {
        'n': 'WAmazing Snow', 'lang': 'Checked on its Traditional Chinese site', 'cur': None, 'pay': 'Online by credit card',
        'deliver': 'E-voucher, exchanged at a counter or ticket machine at the resort',
        'need': 'No Japanese address needed. Some resorts exchange by QR code, which needs an internet connection at the time.',
        'cancel': "Varies by item. Many single-resort tickets are marked 'free cancellation', but the 22-resort pass clearly can't be cancelled.",
        'good': "E-tickets, and some items can be cancelled free of charge, which SURF&SNOW doesn't offer.",
        'bad': 'Fewer products than SURF&SNOW.',
        'src_lang': 'Traditional Chinese'},
     'Klook、KKday': None,
    }

    _ESL_RULES = {
     '轉賣會被停權': ('Resale gets the ticket cancelled',
        "SURF&SNOW's product pages say resale of early-bird lift tickets and e-tickets (Smart Lift) is prohibited for any reason, and that if resale "
        "is found, the ticket will be invalidated without notice, even if it has gone back to the original buyer. That's the risk of buying second-hand lift tickets."),
     '電子票要先確認手機': ('Check your phone before buying an e-ticket',
        'In its notes before purchase, SURF&SNOW asks you to check that your smartphone is a supported model before buying an e-ticket (Smart Lift), '
        "and the site has a test page for this. Article 7 of the terms also says it 'will not compensate at all' for losses caused by phone settings or display problems."),
     '紙本與電子票混在同一筆訂單，運費照收': ('Mixing paper and e-tickets in one order means paying shipping',
        'SURF&SNOW charges shipping on orders that mix e-tickets and paper tickets. To save the ¥660, place two orders, or buy only e-tickets.'),
     '票不會補發': ("Tickets aren't reissued",
        "'As a rule, lift tickets are not reissued', and the company 'is not responsible for theft, loss or destruction of lift tickets'. "
        "Lose a paper ticket and it's gone."),
    }

    # 待查：中文開頭 → 英文（None 表示英文頁不放）
    _ESL_UNV = [
     ('電子票結帳時仍會要求填', "E-ticket checkout still asks for a delivery address (お届け先), even if you only buy e-tickets. Whether an address outside "
                         "Japan is accepted isn't stated; for your first purchase, try a small order first."),
     ('紙本票的運費寫', "Paper ticket shipping is a flat ¥660 within Japan, by Yamato Transport only, but no page says outright that they don't ship abroad. "
                   'If you want them sent outside Japan, ask customer support before ordering.'),
     ('完美行的台幣價', None),
     ('Klook 與 KKday', None),
     ('北海道主要雪場', "The big Hokkaido resorts (Niseko, Rusutsu, Kiroro, Tomamu) have to be checked on their own sites for early-bird tickets. "
                   'What this page confirmed is that SURF&SNOW and WAmazing have none.'),
    ]

    # 今天的狀態：用中文區塊同一個算法重算
    _esl_n = len(ST['tickets'])
    _esl_max = max(round((t['was'] - t['now']) / t['was'] * 100) for t in ST['tickets'])
    _esl_today = datetime.date.today()
    _esl_next = next((c for c in sorted({t['cut'] for t in ST['tickets']}) if datetime.date.fromisoformat(c) >= _esl_today), None)
    _esl_next_n = sum(1 for t in ST['tickets'] if t['cut'] == _esl_next)
    _esl_gone = [t for t in ST['tickets'] if datetime.date.fromisoformat(t['cut']) < _esl_today]

    def _esl_pl(n, one, many):
        return f'{n} {one if n == 1 else many}'

    # 誤解
    _esl_myths = ''
    _i = 0
    for _m in ST['myths']:
        _e = _ESL_MYTH.get(_m['q'])
        if not _e:
            _esl_miss(_m['q'])
            continue
        _i += 1
        _esl_myths += (f'<h3>{_i}. "{html.escape(_e[0])}"</h3><p class="lede">{_e[1]}</p>'
                       f'<p class="disc">Source: {_esl_lk(_m["src"], _e[2], "Japanese" if "surfsnow" in _m["src"] else "")}, '
                       f'checked on {_esl_ymd(ST["checked"])}.</p>')

    # 時間表
    _esl_cal = ''
    for _c in ST['calendar']:
        _e = _ESL_CAL.get(_c['d'])
        if not _e:
            _esl_miss(_c['d'] + _c['w'])
            continue
        _lb, _col = _ESL_KIND[_c['k']]
        _esl_cal += (f'<div class="stc"><div class="stcd" style="color:{_col}"><b>{_en_md(_c["d"])}</b>{_esl_sm}{_lb}</small></div>'
                     f'<div class="stcb"><b>{html.escape(_e[0])}</b><span>{html.escape(_e[1])}</span></div></div>')

    # 早鳥價表
    _esl_tk = ''
    _cut_prev = None
    for _t in ST['tickets']:
        _e = _ESL_TK.get(_t['jp'])
        _pf = _ESL_PREF.get(_t['pref'])
        if not _e or not _pf:
            _esl_miss(_t['jp'])
            continue
        _off = round((_t['was'] - _t['now']) / _t['was'] * 100)
        if _t['cut'] != _cut_prev:
            _esl_tk += f'<tr class="stgrp"><th colspan="5">Deadline {_esl_ymd(_t["cut"])}</th></tr>'
            _cut_prev = _t['cut']
        _esl_tk += (f'<tr><td><b>{html.escape(_e[0])}</b>{_esl_sm}{_pf} · {html.escape(_t["jp"])}</small></td>'
                    f'<td><b>¥{_t["now"]:,}</b>{_esl_sm}List ¥{_t["was"]:,}</small></td>'
                    f'<td class="{"win" if _off >= 35 else ""}"><b>{_off}%</b> off</td>'
                    f'<td>{_ESL_FORM[_t["form"]]}</td><td>{html.escape(_e[1])}</td></tr>')

    # 共通券
    _esl_cm = ''
    for _c in ST['common']:
        _e = _ESL_COMMON.get(_c['n'])
        if not _e:
            _esl_miss(_c['n'])
            continue
        _esl_cm += ('<div class="stk">'
                    f'<h3>{html.escape(_e["n"])}<span class="tag">{html.escape(_e["who"])}</span></h3>'
                    '<table class="stkt"><tbody>'
                    f'<tr><th>Price</th><td><b>{html.escape(_e["price"])}</b></td></tr>'
                    f'<tr><th>Deadline</th><td>{html.escape(_e["cut"])}</td></tr>'
                    f'<tr><th>Valid</th><td>{html.escape(_e["valid"])}</td></tr>'
                    f'<tr><th>Choosing a resort</th><td>{html.escape(_e["pick"])}</td></tr>'
                    f'<tr><th>Cancellation</th><td>{html.escape(_e["cancel"])}</td></tr>'
                    f'<tr><th>Resorts</th><td>{html.escape(_e["resorts"])}</td></tr>'
                    '</tbody></table>'
                    f'<p class="lede">{html.escape(_e["note"])}</p>'
                    f'<p class="disc">{_esl_lk(_c["src"], "Product page →", _e["lang"])}</p></div>')

    # 通路
    _esl_chs = ''
    for _c in ST['channels']:
        if _c['n'] not in _ESL_CH:
            _esl_miss(_c['n'])
            continue
        _e = _ESL_CH[_c['n']]
        if not _e:
            continue
        _esl_chs += ('<div class="stk">'
                     f'<h3>{html.escape(_e["n"])}<span class="tag">{html.escape(_e["lang"])}</span></h3>'
                     '<table class="stkt"><tbody>'
                     + (f'<tr><th>Currency</th><td>{html.escape(_e["cur"])}</td></tr>' if _e['cur'] else '')
                     + f'<tr><th>Payment</th><td>{html.escape(_e["pay"])}</td></tr>'
                     f'<tr><th>Getting the ticket</th><td>{html.escape(_e["deliver"])}</td></tr>'
                     f'<tr><th>Conditions</th><td>{html.escape(_e["need"])}</td></tr>'
                     f'<tr><th>Cancellation</th><td>{html.escape(_e["cancel"])}</td></tr>'
                     f'<tr><th class="stok">Pros</th><td>{html.escape(_e["good"])}</td></tr>'
                     f'<tr><th class="stng">Cons</th><td>{html.escape(_e["bad"])}</td></tr>'
                     '</tbody></table>'
                     f'<p class="disc">{_esl_lk(_c["src"], _e["n"] + " →", _e["src_lang"])}</p></div>')

    _esl_rules = ''
    for _r in ST['rules']:
        _e = _ESL_RULES.get(_r['t'])
        if not _e:
            _esl_miss(_r['t'])
            continue
        _esl_rules += f'<h3>{html.escape(_e[0])}</h3><p class="lede">{html.escape(_e[1])}</p>'

    _esl_unv = ''
    for _x in ST['unverified']:
        _hit = [e for p, e in _ESL_UNV if _x.startswith(p)]
        if not _hit:
            _esl_miss(_x)
            continue
        if _hit[0]:
            _esl_unv += f'<li>{html.escape(_hit[0])}</li>'

    _esl_rd = _esl_J['review']['date']
    _esl_faq = [
     ('Are early-bird lift tickets tied to a date?',
      "Most aren't. Maiko Snow Resort's early-bird 1-day pass, for example, says on its product page that it's valid for the 2026-27 season with "
      "no blackout dates, so you can use it any day of the season. You're locking in the resort, not the date. There are exceptions: Karuizawa Snow Park "
      "splits tickets into weekday, weekend-and-holiday and peak-day prices, and you can't switch types after buying. Fujimi Panorama also has a set "
      'ticket sold until the end of February 2027, at only 8% off.'),
     ("Can I get a refund if I don't go?",
      "No. SURF&SNOW's terms say you can cancel by telling the office before 23:59 on the day you order; after that, replacements, changes and "
      "cancellations are not accepted 'for any reason whatsoever', and you can't change the quantity or ticket type. Some single-resort tickets on "
      "WAmazing are marked 'free cancellation', but its 22-resort pass clearly can't be cancelled. If you want flexibility, choose products marked as "
      'free cancellation rather than counting on sorting it out later.'),
     ("What happens to my ticket if the resort doesn't open for lack of snow?",
      "The risk is yours. The product page says the lift ticket doesn't guarantee the resort's operating period or hours, and asks buyers to accept "
      'in advance that the season may be shortened by weather or snow conditions. This year that is worth noting: JMA\'s Sep 18 cold-season forecast '
      'gave the Sea of Japan side of eastern and western Japan a 50% chance of below-normal snowfall.'),
     ('So should I buy early-bird tickets this year?',
      'The key is the gap between each deadline and the forecast updates. The five resorts with a Sep 30 deadline had to be decided before JMA reviewed '
      'its cold-season forecast on Oct 20, with no new information. The batch with mid-December deadlines can wait for the Oct 20 review and for the '
      'forecasts that start including snowfall from mid-November. If the discounts are similar, a resort with a later deadline works in your favor.'),
     ("Does El Niño mean there won't be snow this year?",
      "No, and you need to keep two documents apart. JMA's El Niño Outlook said the August sea surface temperature in the monitoring region was "
      '+3.4°C above normal, the highest for August since 1949, and put the chance of it lasting into winter at 100%. But that outlook didn\'t say '
      "Japan would be warm this year; on Japan's weather in August it said the typical features 'were not clearly seen'. Winter is covered by a "
      'different document, the cold-season forecast: on the Sea of Japan side of eastern and western Japan, snowfall below normal 50%, near normal 30%, '
      'above normal 20%. The flip side of 50% below normal is 50% near or above normal.'),
     ('Can I buy them from outside Japan?',
      "Yes, but choose e-tickets. SURF&SNOW's paper tickets go by Yamato Transport at a flat ¥660 within Japan, and orders placed from September to "
      'November only ship from late October. E-tickets (Smart Lift) have no shipping fee and are issued from your member page, with no Japanese address '
      'needed, but you have to register as a member first, check that your phone is supported, and get the ticket verified at a counter at the resort. '
      'WAmazing sells e-vouchers that you exchange at the resort, with no Japanese address needed.'),
     ('Why are there so few Hokkaido resorts?',
      "Because these two retailers have almost none. All three Hokkaido areas on SURF&SNOW show 'not currently on sale', and so do Aomori and Akita. "
      "WAmazing's only single-resort early-bird ticket in Hokkaido is Canmore Ski Village near Sapporo; for Furano you need the 22-resort pass. "
      "Put next to the forecast, there's some irony: the Sea of Japan side of northern Japan is the only region not tilted toward less snow, and it's "
      "exactly where early-bird tickets are hardest to buy. This page didn't check the big Hokkaido resorts' own sites for early-bird tickets."),
    ]
    _esl_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _esl_faq]}, ensure_ascii=False)

    _esl_sr = EN_PAGES.get('/japan-ski-resort/')
    _esl_sr_lk = (f'<a href="{U(_esl_sr)}">the page comparing official on-site prices</a>' if _esl_sr else
                  f'<a href="{U("/japan-ski-resort/")}">the page comparing official on-site prices</a> (in Chinese)')

    _esl_html = (
      en_head(f'Early-bird Ski Lift Tickets in Japan {ST["season"]}: Discounts and Deadlines at {_esl_n} Resorts, Against JMA\'s Snowfall Forecast',
              "Early-bird (hayawari, 早割) lift tickets for the 2026-27 season from SURF&SNOW and WAmazing, resort by resort: list price, discount, "
              "deadline and refund rules. They tie you to a resort, not a date, and can't be cancelled after the day you order. "
              "JMA's Sep 18 cold-season forecast: 50% chance of below-normal snowfall on the Sea of Japan side of eastern and western Japan.",
              '/japan-ski-lift-ticket/', '<script type="application/ld+json">' + _esl_ld + '</script>')
      + en_topnav('/japan-ski-lift-ticket/')
      + "<h1>Early-bird ski lift tickets in Japan: how much you save, when they close, and whether you can cancel</h1>"
      + '<p class="lede">Early-bird lift tickets (hayawari, 早割リフト券) can be as much as 44% off, but most people misunderstand what they tie you to. '
        "It isn't a date; it's a resort. And the cold-season forecast the Japan Meteorological Agency (JMA, 気象庁) issued on Sep 18, 2026 put the chance "
        'of below-normal snowfall on the Sea of Japan side of Honshu this winter at 50%.</p>'
      + _st_css
      + f'<div class="today"><div class="tday">Prices and deadlines for {_esl_n} resorts, copied from the product pages and checked on {_esl_ymd(ST["checked"])}</div>'
        '<div class="tans">An early-bird ticket ties you to a <b>resort</b>, not a date</div>'
        "<div class=\"tsub\">The product page for Maiko Snow Resort's early-bird ticket says it's valid for the whole 2026-27 season with no blackout dates "
        "(利用不可日：なし), so you can use it any day of the season. The risk isn't being locked into dates; it's that you've bet on one resort, and the "
        "same page says the lift ticket doesn't guarantee the resort's operating period or hours.</div>"
        f'<div class="tbuf">The deepest adult discount is <b>{_esl_max}%</b> off, but after 23:59 on the day you order, cancellations aren\'t accepted '
        "'for any reason'. JMA's Sep 18 cold-season forecast gave a <b>50%</b> chance of below-normal snowfall on the Sea of Japan side of eastern and "
        'western Japan, and 40% against 40% on the northern side. '
        + (f'The next deadline is <b>{_esl_ymd(_esl_next)}</b>, for {_esl_pl(_esl_next_n, "resort", "resorts")}. ' if _esl_next
           else 'All the early-bird deadlines on this page have passed. ')
        + (f'Early-bird sales for {_esl_pl(len(_esl_gone), "resort have", "resorts have")} already closed; the table below keeps their list prices '
           'and discounts as a reference for next season.' if _esl_gone else '')
        + '</div></div>'

      + '<h2>Four misconceptions</h2>' + _esl_myths

      + '<h2>Deadlines against forecast updates</h2>'
      + '<p class="lede">Read this table for the order of two kinds of dates. The Sep 30 batch had to be decided before the Oct 20 review, with no new '
        "information; and since that review changed nothing, the late-October batch had the same information as September's. The real dividing line is "
        'Nov 24: that is when snowfall for the Sea of Japan side of eastern and western Japan first appears in a 3-month forecast, and both the Nov 30 '
        "and Dec 18 batches come after it. Same kind of product, two months' difference in what you know. If you're unsure about the snow, start with "
        'resorts whose deadlines are later.</p>'
      + '<div class="stk" style="padding:6px 18px">' + _esl_cal + '</div>'

      + '<h2>Cold-season forecast (December to February)</h2>'
      + f'<p class="lede">JMA issued it on {_esl_ts(_esl_J["issued"])}. These are the official probabilities: orange on the left is <b>below normal</b>, '
        'grey in the middle <b>near normal</b>, blue on the right <b>above normal</b>, in percent.</p>'
      + '<h3>Snowfall (Sea of Japan side)</h3>'
      + '<div class="tw"><table><thead><tr><th>Region</th><th>Below · near · above normal</th><th>How to read it</th></tr></thead><tbody>'
      + _esl_snow(_esl_J['snow']) + '</tbody></table></div>'
      + '<h3>Average temperature</h3>'
      + '<div class="tw"><table><thead><tr><th>Region</th><th>Below · near · above normal</th></tr></thead><tbody>'
      + _esl_temp(_esl_J['temp']) + '</tbody></table></div>'
      + "<p class=\"lede\">JMA describes the weather like this: on the Sea of Japan side of northern Japan, 'as usual, many cloudy or snowy days'; "
        "of eastern Japan, 'as usual, many cloudy days with snow or rain'; only for western Japan does it say 'more cloudy days with snow or rain than usual'. "
        "Note that for northern and eastern Japan it says 'as usual', not 'fewer than usual'. The number of cloudy or snowy days and the amount of snow "
        'are two different things.</p>'
      + "<p class=\"lede\">This forecast is about the probability of total snowfall from December to February compared with normal. It isn't about "
        'whether it will snow on a given day, or about snow quality. A 50% chance of below normal also means a 50% chance of near or above normal '
        "combined; it doesn't mean no snow this year.</p>"
      + f'<p class="disc">Source: {_esl_lk(_esl_J["src"], "JMA seasonal forecast (cold-season forecast)", "Japanese")}. JMA said the cold-season '
        'forecast would be reviewed alongside the October 3-month forecast (due Oct 20) and revised if anything changed. That review was completed on '
        'Oct 20, 2026, with no revision. JMA also states that from the November 3-month forecast (Nov 24, 2026, 14:00) onward, the latest 3-month '
        'forecast should be used for winter instead of the cold-season forecast.</p>'

      + f'<h3>The {_en_md(_esl_rd)} review: JMA decided not to revise it</h3>'
      + f'<p class="lede">On {_esl_ymd(_esl_rd)}, at 14:00, JMA issued the 3-month forecast for November to January and reviewed the cold-season forecast '
        "at the same time. The result is written in the 'next issue' section (次回発表予定等) of that 3-month forecast:</p>"
      + "<blockquote class=\"q\">After considering new forecast data, we reviewed the weather for the cold season, but there is no change to the "
        'cold-season forecast issued on September 18.'
        f'<cite>JMA 3-month forecast, next-issue section, checked on {_esl_ymd(_esl_J["review"]["checked"])}</cite></blockquote>'
      + f'<p class="disc">Original: 「{html.escape(_esl_J["review"]["quote"])}」</p>'
      + "<div class=\"tldr\"><ul><li><b>So the three snowfall rows above stood after the Oct 20 review; they aren't simply out of date. That makes "
        'this page\'s conclusion a little firmer than in September: new forecast data came in, JMA looked at it, and changed nothing.</b></li></ul></div>'

      + '<h3>What the Oct 20 3-month forecast (November to January) says</h3>'
      + f'<p class="lede">JMA issued it on {_esl_ts(_esl_M3["issued"])}, covering November to January. This is a different document from the one above, '
        "covering a different period (November to January, not December to February), so you can't subtract one set of numbers from the other. "
        'It is here because it was the latest official data when this page was checked.</p>'
      + '<h4>Snowfall (only one region)</h4>'
      + '<div class="tw"><table><thead><tr><th>Region</th><th>Below · near · above normal</th><th>How to read it</th></tr></thead><tbody>'
      + _esl_snow(_esl_M3['snow']) + '</tbody></table></div>'
      + '<div class="tldr"><ul><li><b>This 3-month forecast lists snowfall only for the Sea of Japan side of northern Japan; eastern and western Japan '
        "have no figures. That's because of JMA's rules on when snowfall is published: in the 3-month forecast, eastern and western Japan only get "
        "snowfall in the November and December issues. So the blank means 'this document doesn't include it by rule', not 'no snow' or 'normal snow'. "
        'For those two regions, the figure to use was still the 50% in the cold-season forecast above, until the next update on Nov 24.</b></li></ul></div>'
      + '<h4>Average temperature (November to January)</h4>'
      + '<div class="tw"><table><thead><tr><th>Region</th><th>Below · near · above normal</th></tr></thead><tbody>'
      + _esl_temp(_esl_M3['temp']) + '</tbody></table></div>'
      + '<p class="lede">In this forecast the chance of above-normal temperatures in northern Japan is 50%, against 40% in the cold-season forecast '
        "(December to February). The periods differ, and including November pulls the figure toward above normal, so this can't be read as "
        "'the forecast has got warmer'.</p>"
      + f'<p class="disc">Source: {_esl_lk(_esl_M3["src"], "JMA seasonal forecast (3-month forecast)", "Japanese")}.</p>'

      + '<h3>Which forecast includes snowfall, and when</h3>'
      + '<p class="lede">Not every seasonal forecast includes snowfall. JMA sets a publishing window for each product, and the rule goes by the date '
        'of issue, not by which months the forecast covers.</p>'
      + '<div class="tw"><table><thead><tr><th>Document</th><th>Original (Japanese)</th><th>Meaning</th></tr></thead><tbody>'
      + ''.join(f'<tr><td class="nm">{html.escape(_ESL_RULE_DOC[r["doc"]][0])}</td><td class="jq">{html.escape(r["jp"])}</td>'
                f'<td>{html.escape(_ESL_RULE_DOC[r["doc"]][1])}</td></tr>' for r in _esl_JR['rows'] if r['doc'] in _ESL_RULE_DOC)
      + '</tbody></table></div>'
      + '<p class="lede">That explains why the Oct 20 3-month forecast had only one snowfall row, for the Sea of Japan side of northern Japan: an October '
        'issue falls inside the window for northern Japan, but not inside the window for eastern and western Japan (November and December).</p>'
      + '<div class="tldr"><ul><li><b>For early-bird buyers, the key date was Nov 24: the November 3-month forecast, and the first time snowfall for '
        'the Sea of Japan side of eastern and western Japan appears. Most Honshu early-bird deadlines fall after it, in the Nov 30 and Dec 18 batches.'
        '</b></li></ul></div>'
      + "<p class=\"disc\">The cold-season forecast has no similar note on when snowfall is published, and it only says 'Sea of Japan side' without "
        "listing which regions; the official page doesn't spell it out. "
        f'Source: {_esl_lk(_esl_JR["src"], "JMA: types and contents of seasonal forecasts", "Japanese")}.</p>'

      + "<h2>El Niño: what JMA said, and what it didn't</h2>"
      + '<h3>August sea surface temperature in the El Niño monitoring region: +3.4°C above normal</h3>'
      + '<p class="lede">JMA El Niño Outlook No. 408 (issued Sep 9, 2026). The same document says this beat the +3.0°C of 1997, the previous highest '
        'for August since 1949, making it the strongest August on record.</p>'
      + '<h3>A 100% chance it continues into winter</h3>'
      + '<p class="lede">The same outlook says El Niño is expected to continue into winter (100%).</p>'
      + "<h3>What it didn't say</h3>"
      + "<p class=\"lede\">The outlook did <b>not</b> say Japan will have a warm winter. On Japan's weather in August, it said the typical El Niño features "
        "'were not clearly seen', and it points readers to the latest seasonal forecast. So the reasoning 'super El Niño = warm winter = risky snow' "
        "only holds through the cold-season forecast above; the El Niño outlook can't be used as evidence for it. They are two different documents.</p>"
      + f'<p class="disc">Source: {_esl_lk(ST["nino"]["src"], "JMA El Niño Outlook", "Japanese")}, checked on {_esl_ymd(ST["checked"])}.</p>'

      + f'<h2>Early-bird prices at {_esl_n} resorts</h2>'
      + '<div class="tw"><table><thead><tr><th>Resort</th><th>Early-bird price</th><th>Discount</th><th>Ticket type</th><th>Notes</th></tr></thead><tbody>'
      + _esl_tk + '</tbody></table></div>'
      + '<p class="disc">For each resort, this table takes the cheapest adult 1-day ticket on SURF&amp;SNOW, sorted by deadline. Many resorts have both '
        "paper and e-tickets at the same price. The list price is the site's suggested retail price (希望小売価格). Discounts are calculated from the list "
        'and early-bird prices, not taken from the percentages the site shows. Discounts of 35% or more are in green. '
        f'Source: {_esl_lk(ST["tickets_src"], "SURF&SNOW: 2026-2027 early-bird lift tickets", "Japanese")}, checked on {_esl_ymd(ST["checked"])}. '
        "Tickets sell out, so this table doesn't mean they're still available.</p>"
      + "<div class=\"tldr\"><ul><li><b>Read these discounts together with another page.</b> The list price above is the retailer's 'suggested retail "
        "price', and which box in the resort's own price list it matches differs from resort to resort. On Oct 22, 2026, the official sites of 33 resorts "
        'were read one by one, and at least four sold early-bird tickets that cost more than some of the resort\'s own tickets. '
        f'The comparison is on {_esl_sr_lk}.</li></ul></div>'

      + "<h2>Avoiding the snow risk in Hokkaido? That's where early-bird tickets aren't sold</h2>"
      + "<p class=\"lede\">In JMA's cold-season forecast, the Sea of Japan side of northern Japan is the only region not tilted toward below-normal "
        'snowfall (40% below, 40% near normal). On Honshu, the Sea of Japan side of both eastern and western Japan is 50% below normal. By those numbers, '
        'Hokkaido is the safer bet. The problem is that early-bird tickets are almost all for Honshu. All three Hokkaido areas on SURF&amp;SNOW (Dohoku, '
        "Doto, Do-o and Donan) show 'lift tickets for this area are not currently on sale', with not a single ticket; Aomori and Akita are the same. "
        "WAmazing's only single-resort early-bird ticket in Hokkaido is for Canmore Ski Village, a small resort near Sapporo; for Furano you need the "
        '22-resort pass.</p>'
      + "<p class=\"lede\">So this winter's real choice isn't 'cheap but risky snow' against 'expensive but safe'. It's 'discounts on Honshu, where "
        "below-normal snow is more likely' against 'Hokkaido, where the odds are a bit better but there are no early-bird tickets to buy'. These aren't "
        "two ends of one scale; they're two different markets.</p>"

      + '<h2>Putting off the choice of resort</h2>'
      + "<p class=\"lede\">A multi-resort pass lets you pay now and pick the resort on the day. But what it buys is choice, not a refund, and it's "
        'priced for the expensive resorts it covers.</p>'
      + _esl_cm

      + '<h2>Where to buy</h2>' + _esl_chs

      + '<h2>Four more things to know before you buy</h2>' + _esl_rules

      + faq_visible(_esl_faq, 'FAQ')

      + "<h2>Still unconfirmed</h2>"
      + f'<ul class="lede">{_esl_unv}</ul>')
    _esl_see = [(u, t, s) for u, t, s in (
        ('/japan-ski-resort/', '🏔 Official on-site lift prices', "Early-bird isn't always cheaper: 33 resorts checked"),
        ('/japan-burton-rental/', '🏂 Burton snowboard rental by delivery', 'Sent to your hotel, sent back after'),
        ) if EN_PAGES.get(u)]
    if _esl_see:
        _esl_html += ('<h2>See also</h2><div class="cities">'
                      + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{t}</b><s>{s}</s></a>' for u, t, s in _esl_see) + '</div>')
    _esl_html += (f'<p class="disc">Prices, discounts and deadlines on this page were checked on {_esl_ymd(ST["checked"])}. Early-bird tickets end early '
                  'when sold out; check the product page before buying. JMA reviewed its cold-season forecast on '
                  f'{_esl_ymd(_esl_rd)} and decided not to revise it (checked on {_esl_ymd(_esl_J["review"]["checked"])}); the snowfall probabilities are as of '
                  "that date. Prices, discounts and deadlines were copied from each retailer's product pages, snowfall and temperature probabilities from "
                  "the original text of JMA's cold-season forecast, and the El Niño figures from the El Niño Outlook. Discounts were calculated from the list "
                  'and early-bird prices. This site has no relationship with any retailer mentioned, and this page has no affiliate links.</p>'
                  + en_foot())
    write('en/japan-ski-lift-ticket/index.html', _esl_html)
    pages.append(('/en/japan-ski-lift-ticket/', 0.6))
