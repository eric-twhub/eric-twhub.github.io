# page: /japan-burton-rental/ | Burton snowboard rental: STEP ON sets delivered to your hotel | Winter and seasonal events
# Burton 日本官網租借英文版。資料同 burton-rental.json；今天的狀態（早鳥、收貨期間）與「滑幾天比較划算」照中文區塊同一個算法在這裡重算。
# 英文翻譯以中文原句（套組名、步驟、規定）對應；_EBR_OF 是翻譯當時 burton-rental.json（不含 _ 開頭的說明欄與 checked）的雜湊，
# 中文改了建置會印「英文版待更新」，對不到的項目英文頁先不放。
# 不放：「台灣發行的信用卡能不能刷」那條待查、飛札幌／東京／新潟的機票、雪具託運互連。中文頁沒有商品，英文也不放。
if 'BR' in globals():
    _EBR_OF = '7335db66'
    _ebr_h = hashlib.sha1(json.dumps({k: v for k, v in BR.items() if not k.startswith('_') and k != 'checked'}, ensure_ascii=False,
                                     sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ebr_h != _EBR_OF:
        _en_todo.append(f'Burton 租借：burton-rental.json 改過（新雜湊 {_ebr_h}），對照英文模組更新後改 _EBR_OF')

    def _ebr_miss(what):
        _en_todo.append(f'Burton 租借：「{what[:20]}」沒有英文')

    _EBR_T = {
     # 套組：名稱、適合誰、尺寸
     '入門 Cultivator ＋ STEP ON': 'Beginner: Cultivator + STEP ON', '初學': 'Beginners',
     '女款板 140／145／150／155 cm、鞋 23.5～25.5 cm；男款板 150／155／160 cm、鞋 25.5～29.0 cm':
        "Women's boards 140/145/150/155 cm, boots 23.5 to 25.5 cm; men's boards 150/155/160 cm, boots 25.5 to 29.0 cm",
     'Family Tree Hometown Hero ＋ STEP ON': 'Family Tree Hometown Hero + STEP ON', '全山滑行': 'All-mountain',
     '板 144～160 cm；鞋女款 23.5～25.5 cm、男款 25.5～28.5 cm': "Boards 144 to 160 cm; boots: women's 23.5 to 25.5 cm, men's 25.5 to 28.5 cm",
     'Custom（男款）／Feelgood（女款）＋ STEP ON': "Custom (men's) / Feelgood (women's) + STEP ON", '公園與自由滑': 'Park and freestyle',
     'Custom 板 150／154／158／162 cm、Feelgood 板 142／146／149 cm': 'Custom boards 150/154/158/162 cm, Feelgood boards 142/146/149 cm',
     '只租 STEP ON 鞋＋固定器': 'STEP ON boots and bindings only', '自己有板、想試 STEP ON': 'You have a board and want to try STEP ON',
     '女款 23.5～25.5 cm、男款 25.5～28.5 cm': "Women's 23.5 to 25.5 cm, men's 25.5 to 28.5 cm",
     '試乘板 Family Tree（Full Nelson、Time Thief、Smooth Operator）': 'Demo board: Family Tree (Full Nelson, Time Thief, Smooth Operator)',
     '只有板，30 天': 'Board only, 30 days', '依款式 144～164 cm': '144 to 164 cm, depending on the model',
     'Anon 安全帽（Merak WaveCel）': 'Anon helmet (Merak WaveCel)', '加租': 'Add-on', 'M／L': 'M / L',
     'A 組（約 5～8 歲）': 'Set A (about 5 to 8 years old)', '板＋鞋＋固定器': 'Board, boots and bindings',
     '板 90／110 cm、鞋 17.5～20.5 cm': 'Boards 90/110 cm, boots 17.5 to 20.5 cm',
     'B 組（約 8～12 歲）': 'Set B (about 8 to 12 years old)', '板 110／130 cm、鞋 21～23 cm': 'Boards 110/130 cm, boots 21 to 23 cm',
     '雪衣上下一套': 'Snow jacket and pants', 'XS～L': 'XS to L',
     # 其他
     'Custom 套組商品頁標的參考價：板 107,800 円、固定器 42,900 円、鞋 71,500 円（含稅）。':
        "Reference prices on the Custom set's product page: board ¥107,800, bindings ¥42,900, boots ¥71,500 (tax included).",
     '白馬五竜雪場直營的租借店': 'the rental shop run by the Hakuba Goryu ski resort',
     '雪場官網 2026–2027 試算器的大人整套（板＋鞋）逐日價，第 8 天起每天 3,500 円。雪板是 Burton 的入門款，官網寫標準提供 STEP ON 但數量有限、不能預約，沒有庫存時會換一般綁帶固定器；可以前一天下午先領。':
        "Daily prices for an adult full set (board and boots) from the resort's 2026-27 price calculator; from day 8 it's ¥3,500 a day. "
        "The boards are Burton entry-level models. The resort's site says STEP ON is standard but limited in number and can't be reserved; "
        "when none are left you get regular strap bindings. You can pick up the afternoon before.",
     '在 Burton 日本官網的租借頁選套組，按預約按鈕會連到租借網站 Kauriru（右上角可以切英文）。':
        "On the rental page of Burton Japan's site, choose a set. The booking button takes you to the rental site Kauriru (you can switch to English at the top right).",
     '註冊 Kauriru 會員：要信用卡和身分證件，不住日本的人用護照。':
        "Register as a Kauriru member. You need a credit card and ID; if you don't live in Japan, use your passport.",
     '選收貨日（就是租借開始日）、天數、板長、鞋子尺寸、站姿（regular 或 goofy）。官方建議收貨日選滑雪的前一天，因為可能下午以後才送到。':
        'Choose the delivery date (which is the first day of the rental), the number of days, board length, boot size and stance (regular or goofy). '
        'Burton recommends the day before you ski as the delivery date, because deliveries may arrive in the afternoon or later.',
     '填收貨地址：可以填飯店，不能選便利商店取貨；沖繩和離島不送。要改地址最晚在租借開始日一週前聯絡。':
        "Enter the delivery address. A hotel is fine, but convenience store pickup isn't available, and there's no delivery to Okinawa or remote islands. "
        'To change the address, contact them at least a week before the rental starts.',
     '送出後是「暫時預約」，確認有庫存才算訂好。': "Once you submit, it's a provisional booking; it's confirmed after stock is checked.",
     '三件組裝在 Burton 板袋裡宅配送來，回寄用的運費到付單已經放在裡面。收到後 24 小時內沒反應有問題，就當作東西正常，之後不再受理。':
        "The three items come by courier in a Burton board bag, with a cash-on-delivery return slip already inside. If you don't report a problem "
        'within 24 hours of receiving them, everything is treated as being in order, and later claims are not accepted.',
     '照收到時的樣子裝回板袋，填好附的回寄單，在租借最後一天之內交給回寄單上的那家物流；交出去那天就算還了。改用別家物流寄回，運費要自己付。可以上網約物流到府取件，有日文和英文的預約頁。':
        'Pack everything back in the board bag as you received it, fill in the return slip, and hand it to the courier named on the slip by the last '
        'day of the rental; the day you hand it over counts as the return. If you use a different courier, you pay the shipping. '
        'You can book a pickup online, and there are booking pages in Japanese and English.',
     '只能刷信用卡，金融卡和預付型的卡不能用，也不能貨到付款或轉帳。':
        "Credit card only: debit and prepaid cards aren't accepted, and neither are cash on delivery or bank transfers.",
     '天數只有 7、15、30 天三種，只滑 3 天也要付 7 天的錢；提早還不退差額，訂好後不能延長或改天數。':
        'Only 7, 15 or 30 days: if you ski 3 days you still pay for 7. Returning early gets no partial refund, and once booked you '
        "can't extend or change the number of days.",
     '逾期從還件日隔天起每天 3,000 円，一直算到他們確認收到為止。':
        "Late returns cost ¥3,000 a day from the day after the return date, until they confirm they've received it.",
     '不能在 Burton 門市領或還，只能宅配。': "You can't pick up or return at Burton stores; it's delivery only.",
     '鞋子或安全帽尺寸不合可以換，來回運費自己付。': "If the boots or helmet don't fit, you can exchange them, paying shipping both ways.",
     '不能轉借給別人用。': "You can't lend the gear to anyone else.",
     '租借開始日 4 天以前取消免費，3 天前到前一天收租金的 50%，當天以後收 100%。':
        'Free until 4 days before the rental starts; 50% of the rental fee from 3 days before to the day before; 100% from the start day on.',
     '壞了或弄髒，他們看過還回來的東西再報處理方式和費用；遺失或被偷，收同款或同等級新品的價錢。被偷要先報警，把受理號碼告訴客服。':
        "If something is damaged or dirty, they inspect it when it comes back and then tell you how they'll handle it and what it costs. "
        'If it is lost or stolen, you pay the price of the same or an equivalent new item. If it is stolen, report it to the police first and give '
        'the report number to customer support.',
     'Burton 官網另外列了 12 個可以現場租 STEP ON 的雪場：二世谷東急 Grand Hirafu、札幌手稻、猪苗代、星野 Nekoma Mountain、神立、Hunter Mountain 鹽原、玉原、白馬五竜、勝山 Ski Jam、Wing Hills 白鳥、琵琶湖 Valley、九重森林公園。':
        "Burton's site also lists 12 ski resorts where you can rent STEP ON on site: Niseko Tokyu Grand Hirafu, Sapporo Teine, Inawashiro, "
        'Hoshino Resorts Nekoma Mountain, Kandatsu, Hunter Mountain Shiobara, Tambara, Hakuba Goryu, Katsuyama Ski Jam, Wing Hills Shirotori, '
        'Biwako Valley and Kuju Forest Park.',
    }
    # 待查：中文開頭 → 英文（None 表示英文頁不放）
    _EBR_UNV = [
     ('註冊 Kauriru 要不要日本的手機號碼', "Whether registering on Kauriru needs a Japanese phone number: this wasn't checked by actually registering."),
     ('台灣發行的信用卡能不能刷', None),
     ('寄到飯店要寫誰的名字', "Whose name to put on a delivery to a hotel, and whether the hotel will accept it before you check in: the official sites "
                     "don't say, so ask the hotel before you book."),
     ('規約寫寄送地「原則上」', "The terms say the delivery address is 'as a rule' the address on your ID, but the FAQs on both Burton's site and Kauriru "
                      'say it can be somewhere other than your home, including a hotel. The two say different things.'),
     ('Burton 官網的雪場現場租借頁', "On Nov 10, Burton's page on renting at ski resorts still showed the 2025-26 operating periods. Whether each resort "
                          "has STEP ON this season depends on the resort's own notices (Hakuba Goryu's site says it does)."),
    ]

    def _ebr_t(s):
        e = _EBR_T.get(s)
        if e is None:
            _ebr_miss(s)
        return e

    def _ebr_tt(s):
        return html.escape(_ebr_t(s) or '')

    _ebr_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _ebr_iso = _ebr_today.isoformat()
    _EBR_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _ebr_md(s):
        d = datetime.date.fromisoformat(s) if isinstance(s, str) else s
        return f'{_EBR_WD[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _ebr_lk(u, t, ja=False):
        return (f'<a href="{html.escape(u)}" rel="nofollow noopener" target="_blank">{html.escape(t)}</a>'
                + (' (in Japanese)' if ja else ''))

    def _ebr_plan(p, days):
        for lim, price in zip((7, 15, 30), p):
            if price is not None and days <= lim:
                return price, lim
        return None, None

    def _ebr_site(daily, days):
        return sum(daily[:days]) + daily[-1] * max(0, days - len(daily))

    _ebr_season = BR['season'].replace('–', '-')
    if _ebr_iso <= BR['early_until']:
        _n = (datetime.date.fromisoformat(BR['early_until']) - _ebr_today).days
        _ebr_ans = (f'10% early-bird discount until {_ebr_md(BR["early_until"])}: today is the last day' if _n == 0
                    else f'10% early-bird discount until {_ebr_md(BR["early_until"])}, {_n} day{"s" if _n != 1 else ""} left')
        _ebr_sub = (f'For the {_ebr_season} season, delivery dates start on {_ebr_md(BR["start"])} and can be chosen up to '
                    f'{_ebr_md(BR["last_receive"])}.')
    elif _ebr_iso < BR['start']:
        _ebr_ans = f'The early-bird discount has ended; deliveries start on {_ebr_md(BR["start"])}'
        _ebr_sub = f'Delivery dates can be chosen up to {_ebr_md(BR["last_receive"])}.'
    elif _ebr_iso <= BR['last_receive']:
        _ebr_ans = f'Rentals for the {_ebr_season} season are on; delivery dates can be chosen up to {_ebr_md(BR["last_receive"])}'
        _ebr_sub = 'Burton recommends the day before you ski as the delivery date. Read the cancellation rules below before you book.'
    else:
        _ebr_ans = f'Delivery dates for the {_ebr_season} season ended on {_ebr_md(BR["last_receive"])}'
        _ebr_sub = "Next season's plans will be announced on Burton's site."

    def _ebr_yen(n):
        return '<small>Not offered</small>' if n is None else f'¥{n:,}'

    _ebr_set_rows = ''
    for _g, _ge in (('大人', 'Adult'), ('小孩', 'Child')):
        for _s in [x for x in BR['sets'] if x['g'] == _g]:
            _a, _b, _c = _EBR_T.get(_s['name']), _EBR_T.get(_s['for']), _EBR_T.get(_s['size'])
            if not (_a and _b and _c):
                _ebr_miss(_s['name'])
                continue
            _ebr_set_rows += (f'<tr><td>{_ge}</td><td><b>{html.escape(_a)}</b><br><small>{html.escape(_b)}</small></td>'
                              f'<td>{html.escape(_c)}</td>' + ''.join(f'<td>{_ebr_yen(x)}</td>' for x in _s['p']) + '</tr>')

    _ebr_cheap = BR['sets'][0]['p']
    _ebr_mid = BR['sets'][2]['p']
    _ebr_gd = BR['goryu']['set_daily']
    _ebr_cmp = ''
    for _d in (3, 5, 7, 10, 15):
        _c, _cl = _ebr_plan(_ebr_cheap, _d)
        _m, _ml = _ebr_plan(_ebr_mid, _d)
        _g = _ebr_site(_ebr_gd, _d)
        _lo = min(_c, _g)
        _ebr_cmp += (f'<tr><td>{_d} days</td>'
                     f'<td>{"<b>" if _g == _lo else ""}¥{_g:,}{"</b>" if _g == _lo else ""}</td>'
                     f'<td>{"<b>" if _c == _lo else ""}¥{_c:,}{"</b>" if _c == _lo else ""}<br><small>{_cl}-day plan</small></td>'
                     f'<td>¥{_m:,}<br><small>{_ml}-day plan</small></td></tr>')
    _ebr_cross = next((d for d in range(1, 31) if _ebr_plan(_ebr_cheap, d)[0] < _ebr_site(_ebr_gd, d)), None)
    _ebr_cross_txt = (f'With the cheapest beginner set, Burton delivery is cheaper if you ski {_ebr_cross} days or more, and renting on site at '
                      f'Hakuba Goryu is cheaper for {_ebr_cross - 1} days or fewer' if _ebr_cross
                      else 'With the beginner set, renting on site is cheaper for anything up to 30 days')
    _ebr_early = int(_ebr_cheap[0] * 0.9)
    _ebr_early_txt = (f'Book by {_ebr_md(BR["early_until"])} for 10% off everything (the beginner set for 7 days is then ¥{_ebr_early:,}).'
                      if _ebr_iso <= BR['early_until'] else
                      f'Bookings made by {_ebr_md(BR["early_until"])} got 10% off everything (the beginner set for 7 days was ¥{_ebr_early:,}).')

    _ebr_steps = ''.join(f'<li>{html.escape(e)}</li>' for e in (_ebr_t(x) for x in BR['steps']) if e)
    _ebr_rules = ''.join(f'<li>{html.escape(e)}</li>' for e in (_ebr_t(x) for x in BR['rules']) if e)
    _ebr_unv = ''
    for _x in BR['unverified']:
        _hit = [e for p, e in _EBR_UNV if _x.startswith(p)]
        if not _hit:
            _ebr_miss(_x)
            continue
        if _hit[0]:
            _ebr_unv += f'<li>{html.escape(_hit[0])}</li>'

    _ebr_s3, _ebr_s4 = BR['sets'][3]['p'], BR['sets'][4]['p']
    _ebr_faq = [
     ("Can you rent a snowboard from Burton Japan's website?",
      "Yes. Burton Japan's site has online rental: a board, bindings and boots (the bindings and boots are all STEP ON) delivered to the address you "
      f'choose, with plans of 7, 15 or 30 days only. The beginner set starts at ¥{_ebr_cheap[0]:,} for 7 days, with shipping both ways included.'),
     ("Can visitors who don't live in Japan rent?",
      "Yes. Burton says to use your passport as ID. Payment is by credit card only; debit and prepaid cards aren't accepted."),
     ('Can it be delivered to my hotel in Japan?',
      "Yes: enter the hotel as the delivery address when you apply. Convenience store pickup isn't available, and there's no delivery to Okinawa "
      'or remote islands. To change the address, contact them at least a week before the rental starts.'),
     ('How do I return it?', _ebr_t(BR['return']) or ''),
     ('Can I rent for just 3 days?',
      f"Yes, but the shortest plan is 7 days, so 3 days costs the same as 7, and returning early doesn't get you a partial refund. {_ebr_cross_txt}."),
     ('Can I cancel a Burton rental?', _ebr_t(BR['cancel']) or ''),
     ('What if I return it late?',
      "Late returns cost ¥3,000 a day from the day after the return date, until they confirm they've received it. You can't extend the rental once it's booked."),
     ('Can I pick it up at a Burton store or a ski resort?',
      "Online rentals are delivery only; you can't pick up or return at a store. Separately, some ski resort rental shops rent STEP ON on site; "
      "those are the resorts' own rentals, with their own prices and rules."),
     ('Will someone come to the hotel to collect it?',
      'Not automatically. The return slip is already in the board bag (cash on delivery), and you hand the bag to the courier on the slip by the last '
      "day: you can book a pickup online, and Burton links booking pages in Japanese and English. Whether the hotel front desk can hand it over for "
      "you isn't stated; ask the hotel."),
     ('I only need part of the gear. Can I rent just that?',
      f'You can rent just STEP ON boots and bindings (15 days ¥{_ebr_s3[1]:,}, 30 days ¥{_ebr_s3[2]:,}; no 7-day plan). For a board only, the one option '
      f"listed is a Family Tree demo board (30 days ¥{_ebr_s4[2]:,}). Children's boots go up to 23 cm; for bigger sizes, rent a women's set."),
     ('Can it be sent to a hotel in Hokkaido, such as in Furano or Niseko?',
      'Yes; only Okinawa and remote islands are excluded. Burton notes deliveries may arrive in the afternoon or later, so choose the day before '
      "you ski as the delivery date. Whether the hotel will accept it before you check in isn't stated; ask the hotel before you book."),
     ('Is renting from Burton really cheaper?',
      f'It depends on how many days you ski. {_ebr_cross_txt}. This compares against one resort, Hakuba Goryu, and rental prices differ at every '
      'resort; for short trips, the 7-day minimum makes Burton more expensive.'),
    ]
    _ebr_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ebr_faq]},
                         ensure_ascii=False)

    _ebr_ck = datetime.date.fromisoformat(BR['checked'])
    _ebr_html = (
      en_head(f'Burton Japan Snowboard Rental {_ebr_season}: STEP ON Sets Delivered to Your Hotel, Prices, Returns, and Renting at the Resort Instead',
              "Burton Japan's online rental: a board with STEP ON bindings and boots, on 7, 15 or 30-day plans, delivered to your hotel and handed to "
              'a courier when you are done. Prices, how visitors can rent, return and late rules, and how it compares with renting at the resort.',
              '/japan-burton-rental/', '<script type="application/ld+json">' + _ebr_ld + '</script>')
      + en_topnav('/japan-burton-rental/')
      + '<h1>Renting a snowboard from Burton Japan: delivered to your hotel, sent back after</h1>'
      + "<p class=\"lede\">Burton Japan's website has online rental: a board, bindings and boots packed in a board bag and delivered to the address you "
        "give, which can be a hotel. When you're done, pack it back up as it came and hand it to the courier. All the bindings and boots are STEP ON "
        "(step in to lock, pull up the lever at the heel to release). If you don't live in Japan, you can rent with your passport.</p>"
      + '<div class="today">'
        f'<div class="tday">{_ebr_md(_ebr_today)} (Japan time)</div>'
        f'<div class="tans">{html.escape(_ebr_ans)}</div>'
        f'<div class="tsub">{html.escape(_ebr_sub)}</div></div>'
      + '<div class="tldr"><ul>'
        "<li><b>Only 7, 15 or 30-day plans</b>: 3 days on the snow still costs 7 days, and you can't extend once booked.</li>"
        f"<li><b>Short trips aren't always cheaper</b>: {html.escape(_ebr_cross_txt)} (see the table below).</li>"
        '<li><b>Hand it to the courier by the last day</b>: use the return slip inside; late returns cost ¥3,000 a day.</li>'
        "<li><b>Credit card only</b>: debit and prepaid cards aren't accepted.</li>"
        '</ul></div>'
      + '<h2>Prices</h2>'
      + f'<p class="lede">Tax and shipping both ways included. {_ebr_early_txt}</p>'
      + '<div class="tw"><table><thead><tr><th>For</th><th>Set</th><th>Sizes</th><th>7 days</th><th>15 days</th><th>30 days</th>'
        '</tr></thead><tbody>' + _ebr_set_rows + '</tbody></table></div>'
      + "<p class=\"disc\">Children's boots go up to 23 cm; for bigger feet, rent a women's set (children's boots can't be paired with women's boards). "
        'The product page recommends boots 0.5 to 1 cm bigger than your usual shoes.</p>'
      + '<h2>Renting at the resort instead</h2>'
      + f'<p class="lede">Take {_ebr_lk(BR["goryu"]["src"], _ebr_t(BR["goryu"]["name"]) or "Hakuba Goryu", True)} as an example: its boards are '
        'Burton too, and it also offers STEP ON. Rental prices differ at every resort; this is just one.</p>'
      + '<div class="tw"><table><thead><tr><th>Days</th><th>Hakuba Goryu on site</th><th>Burton beginner set</th><th>Burton Custom/Feelgood</th>'
        '</tr></thead><tbody>' + _ebr_cmp + '</tbody></table></div>'
      + f'<p class="disc">{_ebr_tt(BR["goryu"]["note"])} Bold marks the cheaper option in each row; Burton prices here leave out the early-bird 10% off.</p>'
      + '<h2>How to rent</h2>'
      + f'<ol class="lede">{_ebr_steps}</ol>'
      + f'<p class="lede">Start from {_ebr_lk(BR["src"], "the rental page on Burton Japan" + chr(39) + "s site", True)} and choose a set.</p>'
      + '<h2>Receiving and returning</h2>'
      + f'<p class="lede">{_ebr_tt(BR["receive"])}</p>'
      + f'<p class="lede">{_ebr_tt(BR["return"])} ({_ebr_lk(BR["src_sagawa_en"], "pickup booking page in English")})</p>'
      + '<h2>Rules to watch</h2>'
      + '<div class="tldr"><ul>' + _ebr_rules + '</ul></div>'
      + f'<p class="lede"><b>Cancellation</b>: {_ebr_tt(BR["cancel"])}</p>'
      + f'<p class="lede"><b>Damage or loss</b>: {_ebr_tt(BR["damage"])} {_ebr_tt(BR["loss_ref"])}</p>'
      + f'<p class="disc">Sources: {_ebr_lk(BR["src_terms"], "rental terms")}, {_ebr_lk(BR["src_cancel"], "cancellation policy")}, '
        f'{_ebr_lk(BR["src_faq"], "FAQ")} (Kauriru).</p>'
      + '<h2>Renting STEP ON at a ski resort</h2>'
      + f'<p class="lede">{_ebr_tt(BR["resorts"])} This is {_ebr_lk(BR["src_resort"], "Burton" + chr(39) + "s list of resorts", True)}; prices '
        "and whether you can book depend on each resort's own rental shop.</p>"
      + "<h2>What this page couldn't confirm</h2>"
      + '<div class="tldr"><ul>' + _ebr_unv + '</ul></div>')
    _ebr_see = [(u, t, s) for u, t, s in (
        ('/japan-ski-resort/', '🏔 Official on-site lift prices', "Early-bird lift tickets aren't always cheaper"),
        ('/japan-ski-lift-ticket/', '🎟️ Early-bird lift tickets', 'Discounts and deadlines'),
        ('/japan-ginzan-onsen/', '♨️ Ginzan Onsen in winter', 'Snow scenery on the same winter trip'),
        ) if EN_PAGES.get(u)]
    if _ebr_see:
        _ebr_html += ('<h2>See also</h2><div class="cities">'
                      + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{t}</b><s>{s}</s></a>' for u, t, s in _ebr_see) + '</div>')
    _ebr_html += (faq_visible(_ebr_faq, 'FAQ')
                  + f"<p class=\"disc\">Rules are as given on Burton Japan's site and the rental site, and this summary may have gaps. Checked on "
                    f'{_EN_MON[_ebr_ck.month - 1]} {_ebr_ck.day}, {_ebr_ck.year}. This page is not affiliated with Burton.</p>'
                  + en_foot())
    write('en/japan-burton-rental/index.html', _ebr_html)
    pages.append(('/en/japan-burton-rental/', 0.6))
