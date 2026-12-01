# page: /japan-takayama-shirakawago-bus/ | Takayama to Shirakawa-go bus: booking and timetable | Trains and getting around
# 高山⇄白川鄉巴士英文版。資料同 skg-bus.json；12/1 前後切換的票價、班次數、哪幾班不用預約、點燈日，全部沿用中文版算好的變數（_sb_*），不另外寫死。
# 時刻表備註以中文原文對應 _ESB_NOTE，查不到的事以原句對應 _ESB_UNV，沒有英文的會印「英文版待更新」。
# _ESB_OF 是翻譯當時 skg-bus.json（不含 checked 與 _ 開頭的說明欄）的雜湊：中文改了建置會印「英文版待更新」，改完英文後換成新雜湊。
# 中文版「延伸閱讀」的台灣出發機票卡片、兌換機「可以用台幣換」不放；中文版沒有商品版位，英文版也不放。
if 'SB' in globals() and '_sb_go' in globals():
    _ESB_OF = '28640011'
    _ESB_NOTE = {
     '': '', '12/1 起新增': 'New from Dec 1', '中途多停幾站，車程約 1 小時': 'More stops on the way; about 1 hour',
     '只有平日開（週末、國定假日、12/29～1/3 停駛）': 'Weekdays only (no service on weekends, public holidays and Dec 29 to Jan 3)',
     '富山開來': 'From Toyama', '平瀨溫泉方向開來': 'Comes from the Hirase Onsen direction', '往富山': 'Continues to Toyama',
     '往砺波、高岡': 'Continues to Tonami and Takaoka', '往金澤': 'Continues to Kanazawa', '往高岡': 'Continues to Takaoka',
     '從白川鄉發車': 'Starts at Shirakawa-go', '金澤開來': 'From Kanazawa', '高岡開來': 'From Takaoka',
    }
    _ESB_UNV = {
     '預約班次的取消手續費是多少：Japan Bus Online 寫依路線不同，要訂了之後在「管理我的預訂」裡才看得到。':
        "The cancellation fee for reservation-only buses: Japan Bus Online says it depends on the route and is only shown under 'Manage my booking' after you book.",
     '民家園套票能不能搭要預約的班次：官網只寫「白川郷線」，沒寫限不限不用預約的班次。':
        "Whether the Minkaen set ticket can be used on reservation-only buses: the official site only says 'Shirakawa-go line' and doesn't say whether it is limited to buses that need no reservation.",
     '不用預約的班次能不能上車再付錢：濃飛的常見問題寫路線巴士車上只收現金，但白川郷線的頁面沒有寫，本站不確定這條線適不適用。':
        "Whether you can pay on board on buses that need no reservation: Nohi's FAQ says route buses take only cash on board, but the Shirakawa-go line page "
        "doesn't say so, and this site isn't sure it applies to this line.",
     '12/1 起行動車票的價格：11/16 看的時候還是 2,800 円，官方公告的改價日是 12/1。':
        'The mobile ticket price from December 1: on November 16 it was still ¥2,800, and the official fare change date is December 1.',
     '每一班預約車的空位：訂位網站要點進每一班才看得到，本站沒有逐班查。':
        "Seats left on each reservation-only bus: the booking site shows this only when you click into each bus, and this site didn't check them one by one.",
    }

    _esb_src = {k: v for k, v in SB.items() if k != 'checked' and not k.startswith('_')}
    _esb_h = hashlib.sha1(json.dumps(_esb_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _esb_h != _ESB_OF:
        _en_todo.append(f'高山白川鄉巴士：skg-bus.json 改過（新雜湊 {_esb_h}），對照 _ESB_NOTE、_ESB_UNV 與本檔的段落更新英文後改 _ESB_OF')

    _esb_ymd = lambda s: f'{_EN_MONTH[int(s[5:7]) - 1]} {int(s[8:10])}, {s[:4]}'
    _esb_md = lambda s: f'{_EN_MONTH[int(s[5:7]) - 1]} {int(s[8:10])}'
    _esb_y = lambda n: f'¥{n:,}'
    _esb_df = _esb_md(SB['dia_from'])

    def _esb_a(u, t):
        # 周遊券官網有英文版（2026-12-01 確認名稱與價格同中文版），英文頁直接連英文版
        u = u.replace('touristpass.jp/zh-tw/takayama_hokuriku/', 'touristpass.jp/en/takayama_hokuriku/')
        lang, note = (('zh', ' (the link opens the Chinese version)') if 'zh-tw' in u else ('ja', ' (in Japanese)'))
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{t}</a>{note}'

    def _esb_note(s):
        if s not in _ESB_NOTE:
            _en_todo.append(f'高山白川鄉巴士：時刻表備註「{s}」沒有英文')
            return ''
        return _ESB_NOTE[s]

    def _esb_tbl(rows):
        return ('<div class="tw qk" style="max-width:600px"><table><thead><tr>'
                '<th>Departs</th><th>Arrives</th><th>Booking</th><th>Notes</th></tr></thead><tbody>'
                + ''.join(f'<tr><td>{r[0]}</td><td>{r[1]}</td>'
                          + ('<td class="xpay" style="white-space:nowrap">Reservation required</td>' if r[2] else '<td style="white-space:nowrap">No reservation</td>')
                          + f'<td>{html.escape("; ".join(x for x in (_esb_note(y) for y in ([r[3]] + ([r[4]] if len(r) > 4 and not _sb_new else []))) if x))}</td></tr>'
                          for r in rows)
                + '</tbody></table></div>')

    _esb_free_go = ', '.join(r[0] for r in _sb_go if not r[2])
    _esb_free_bk = ', '.join(r[0] for r in _sb_back if not r[2])
    _esb_from = '' if _sb_new else f'From {_esb_df}, '
    _esb_later = '' if _sb_new else f' ({_esb_y(SB["fare_new"])} from {_esb_df})'
    _esb_lu_url = EN_PAGES.get('/japan-shirakawago-lightup/')

    if _sb_new:
        _esb_now = (f'Times and fares from {_esb_df}: {_esb_y(_sb_fare)} one way, {_sb_n_go} buses a day from Takayama, '
                    f'{_sb_r_go} of which need a reservation.')
    else:
        _esb_now = (f'Today the fare is still {_esb_y(SB["fare_old"])} one way; from {_esb_df} it rises to {_esb_y(SB["fare_new"])}, '
                    'and a 9:50 bus from Takayama is added (reservation required). The timetables below are already the new version.')

    _esb_faq = [
     ('Do I need to book the bus from Takayama to Shirakawa-go?',
      f'For some buses, yes. {_esb_from}there are {_sb_n_go} buses a day from the Takayama Nohi Bus Center; {_sb_r_go} need a reservation, '
      f"and the other {_sb_n_go - _sb_r_go} ({_esb_free_go}) don't: you queue at the stop and board in order."),
     ('How much is the bus from Takayama to Shirakawa-go?',
      f'{_esb_y(_sb_fare)} one way for adults{_esb_later}, half price for primary school children. A return is simply twice the one-way fare; '
      'neither the official site nor mobile tickets offer a return discount.'),
     ('When does booking open for the Takayama to Shirakawa-go bus?',
      'At 9:30 (Japan time) on the same day one month before travel. Online booking closes 30 minutes before the bus leaves its first stop.'),
     ("What if I can't get a seat on a bus that needs a reservation?",
      "Take a bus that needs no reservation and queue early. Nohi's FAQ says extra buses are added when it's busy and you may have to use a fold-down seat; "
      f'if the extra bus is full too, you wait for the next one. Return buses that need no reservation: {_esb_free_bk}; the 13:15 and 15:15 start at Shirakawa-go.'),
     ('Can I take a suitcase on the bus?',
      'Yes, in the hold under the bus, but the official site says space is limited and very large items may be refused. '
      'At Shirakawa-go there are coin lockers in the bus terminal and luggage storage nearby.'),
     ('Can I take the route bus to Shirakawa-go on a light-up day?',
      "During the day, yes, but from 15:30 a gate is set up at the village entrance and people without an entry ticket can't get in; "
      'the official advice is to take a route bus that arrives at Shirakawa-go before 15:20. There is no route bus back after the light-up, '
      "so to see it at night you need a bus company's light-up tour."),
    ]
    _esb_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _esb_faq]},
                         ensure_ascii=False)

    _esb_lu_tip = ''
    if _sb_lu:
        _esb_lu_tip = ('<div class="tip"><b>On light-up days</b>'
            f'<p>On the days of the Shirakawa-go winter light-up ({", ".join(_esb_md(d) for d in _sb_lu)}), from 15:30 a gate is set up at the village entrance '
            "and people without an entry ticket can't get in; the official advice is that if you come by route bus during the day, take one that arrives at "
            'Shirakawa-go before 15:20. After the light-up there is no route bus back to Takayama, so to see it at night you need a light-up tour'
            + (f', covered in <a href="{U(_esb_lu_url)}">booking the Shirakawa-go light-up</a>' if _esb_lu_url else '') + '.</p></div>')

    _esb_set_full = _sb_fare * 2 + SB['minkaen']
    write('en/japan-takayama-shirakawago-bus/index.html',
      en_head(f'Takayama to Shirakawa-go Bus: Which Buses Need Booking, {_esb_y(_sb_fare)} One Way, and How to Plan a Day Trip',
              f'The bus from the Takayama Nohi Bus Center to Shirakawa-go takes about 50 minutes. {_esb_from}{_sb_n_go} buses a day leave Takayama: '
              f'{_sb_r_go} need a reservation and {_sb_n_go - _sb_r_go} are first come, first served. {_esb_y(_sb_fare)} one way{_esb_later}; '
              'booking opens one month ahead at 9:30. Luggage, snow boots and light-up day rules too.',
              '/japan-takayama-shirakawago-bus/', '<script type="application/ld+json">' + _esb_ld + '</script>')
      + en_topnav('/japan-takayama-shirakawago-bus/')
      + '<article class="art">'
      + '<h1>Takayama to Shirakawa-go by bus: which buses need booking, and planning a day trip</h1>'
      + f'<p class="by">Updated {_esb_ymd(SB["checked"])} · times and rules from Nohi Bus and other official sources</p>'
      + '<p class="ap">The usual way from Takayama to the gassho-zukuri village of Shirakawa-go is the Nohi Bus, about 50 minutes. '
        'The tricky part: <b>some buses on this route need a reservation and some don\'t</b>, and five bus companies run it, so the booking pages look confusing.</p>'
        f'<p class="ap">The short answer: {_esb_from}{_sb_n_go} buses a day leave Takayama, and <mark>{_sb_r_go} need a reservation, {_sb_n_go - _sb_r_go} don\'t</mark>. '
        f'Adults pay {_esb_y(_sb_fare)} one way. If you want a guaranteed seat, book one month ahead; if not, take a bus that needs no reservation and queue early.</p>'
      + f'<p class="sticky">{html.escape(_esb_now)}</p>'
      + '<nav class="atoc"><b>On this page</b><ol>'
        '<li><a href="#go">Takayama to Shirakawa-go timetable</a></li>'
        '<li><a href="#back">Shirakawa-go to Takayama timetable</a></li>'
        '<li><a href="#book">Booking the reservation-only buses</a></li>'
        '<li><a href="#free">Riding the buses that need no reservation</a></li>'
        '<li><a href="#plan">Planning a day trip</a></li>'
        '<li><a href="#bag">Luggage, snow boots and money</a></li>'
        '<li><a href="#faq">FAQ</a></li></ol></nav>'
      + '<h2 id="go">Takayama to Shirakawa-go timetable</h2>'
      + '<p class="ap">Buses leave from the Takayama Nohi Bus Center and arrive at the Shirakawa-go (Ogimachi) bus terminal. '
        'Buses to Kanazawa, Toyama and Takaoka stop at Shirakawa-go first, so you can take them and get off there.</p>'
      + _esb_tbl(_sb_go)
      + f"<p class=\"disc\">Times from {_esb_df}. On weekends, public holidays and December 29 to January 3, these buses skip the intermediate stops at Iijima and Hatogaya, "
        "which makes no difference if you're going to Shirakawa-go.</p>"
      + '<h2 id="back">Shirakawa-go to Takayama timetable</h2>'
      + _esb_tbl(_sb_back)
      + '<p class="disc">Most return buses that need a reservation start in Kanazawa, Toyama or Takaoka, so their seats may be booked from the start; '
        'if you only decide at Shirakawa-go, there may be no seats left.</p>'
      + '<div class="memo"><b class="mt">Takayama ⇄ Shirakawa-go bus</b><dl>'
        '<dt>Journey</dt><dd>About 50 minutes (about 1 hour on buses with more stops)</dd>'
        f'<dt>One way</dt><dd>Adults {_esb_y(_sb_fare)}, primary school children half price{_esb_later}</dd>'
        '<dt>Return</dt><dd>Twice the one-way fare; no return discount</dd>'
        f'<dt>On to Kanazawa</dt><dd>Takayama to Kanazawa {_esb_y(_sb_kz)}'
        + ('' if _sb_new else f' ({_esb_y(SB["fare_kanazawa_new"])} from {_esb_df})') + '</dd>'
        '<dt>Where to board</dt><dd>Takayama Nohi Bus Center; at Shirakawa-go, the Shirakawa-go bus terminal</dd></dl>'
        f'<p class="lk">{_esb_a(SB["src"], "Nohi Bus official timetable")}</p></div>'
      + '<h2 id="book">Booking the reservation-only buses</h2>'
      + '<ul class="pick">'
        '<li><b>When booking opens:</b> 9:30 (Japan time) on the same day one month before travel. Online booking closes 30 minutes before the bus leaves its first stop.</li>'
        f'<li><b>Booking site:</b> {_esb_a(SB["src_jbo"], "Japan Bus Online")} has this route. You pay by card when you book; '
        'it takes VISA, Mastercard, JCB, AMEX and Diners.</li>'
        '<li><b>Japanese version:</b> the Japanese version of the same system is Hassha Orai Net (発車オーライネット). It takes cards, PayPay and d-barai, '
        'or you can book and then buy the ticket at a counter.</li>'
        '<li><b>At the counter:</b> the Takayama Nohi Bus Center takes cards. If a reservation-only bus still has seats, the counter sells them until 10 minutes before departure.</li>'
        "<li><b>Cancelling:</b> online bookings are cancelled under 'Manage my booking', for a fee that varies by route and is only shown after you book. "
        'Tickets bought at a counter must be cancelled at the same counter before departure. Once the bus has left, the ticket is void and not refunded.</li>'
        "<li><b>Be on time:</b> the official rules say that if a ticket holder isn't at the stop before departure, the seat may be given to someone else.</li>"
        '</ul>'
      + '<div class="tip"><b>Five companies run this route</b>'
        '<p>Some of the reservation-only buses in the timetable are run by Nohi itself, others by Hokuriku Railroad, Toyama Chiho Railway, Kaetsuno Bus and Iruka Kotsu, '
        'and booking sites show them under different companies and route names. It is the same route and the same stop; just check the departure time.</p></div>'
      + '<h2 id="free">Riding the buses that need no reservation</h2>'
      + f'<p class="ap">From Takayama, the {_esb_free_go} buses, and from Shirakawa-go, the {_esb_free_bk} buses need no reservation.</p>'
      + '<ul class="pick">'
        "<li><b>Board in queue order:</b> Nohi's FAQ says extra buses are added when it's busy, and you may have to use a fold-down seat; "
        "if the extra bus is full too, you wait for the next one. The official advice is to queue at the stop early.</li>"
        "<li><b>Tickets:</b> buy them at the Takayama Nohi Bus Center counter (cards accepted) or on Nohi's mobile ticket site. "
        'Mobile tickets are for the same day only, and only for buses that need no reservation.</li>'
        "<li><b>For the return, pick a bus that starts at Shirakawa-go:</b> the 13:15 and 15:15 start there, so they are empty when you board; "
        'the other no-reservation return buses come from the Hirase Onsen direction.</li>'
        '</ul>'
      + '<h2 id="plan">Planning a day trip</h2>'
      + '<ul class="pick">'
        "<li><b>If you don't want to book:</b> take the 8:50 (arrives 9:40), and come back on the 13:15 or 15:15. None of these need a reservation, "
        "and both return buses start at Shirakawa-go, so if you're near the front of the queue you'll get a seat.</li>"
        f'<li><b>If you want a guaranteed seat:</b> book the 9:35 or 9:50 out (the 9:50 is new from {_esb_df}) and the 13:30 or 14:45 back. '
        'To see how many seats are left on each bus, click into it on the booking site.</li>'
        '<li><b>Continuing to Kanazawa:</b> buy Takayama to Shirakawa-go and Shirakawa-go to Kanazawa separately and stop off in between. '
        f'Your luggage goes under the bus, and you can leave it in storage at Shirakawa-go. Takayama straight to Kanazawa is {_esb_y(_sb_kz)}, '
        f'and from {_esb_df} there is also a 9:10 direct bus from Takayama to Kanazawa that doesn\'t stop at Shirakawa-go.</li>'
        '<li><b>In winter:</b> the Gassho-zukuri Minkaen open-air museum is open 9:00 to 16:00 from December to February and closed on Thursdays from December to March '
        '(the day before, if the Thursday is a public holiday). The Shirakawa-go Tourist Association also asks visitors to come between 8:00 and 17:00, '
        'since the village is where people live.</li>'
        '</ul>'
      + '<div class="tip"><b>Winter delays</b>'
        '<p>Nohi says queues for the Shirakawa-go car parks, snow and expressway closures can delay buses by 2 hours or more even with detours, '
        "and not just arrivals: departures run late too. Delays aren't refunded. If you have a train or flight to catch from Takayama, leave plenty of time.</p></div>"
      + _esb_lu_tip
      + '<h3>Is the Minkaen set ticket worth it?</h3>'
      + f'<p class="ap">Nohi sells a Minkaen set ticket: a Takayama to Shirakawa-go return plus entry to the Minkaen, {_esb_y(_sb_set)} for adults'
        + ('' if _sb_new else f' ({_esb_y(SB["set_new"])} from {_esb_df})')
        + f'. Bought separately it is {_esb_y(_sb_fare)} × 2 plus {_esb_y(SB["minkaen"])} entry, or {_esb_y(_esb_set_full)}, '
        f'so the set saves {_esb_y(_esb_set_full - _sb_set)}. It is sold only at the Takayama Nohi Bus Center and on the mobile ticket site, is valid for 10 days, '
        "and can't be used on Thursdays from December to March, when the Minkaen is closed.</p>"
      + '<h3>If you have a rail pass</h3>'
      + "<p class=\"ap\">JR's Takayama-Hokuriku Area Tourist Pass (5 consecutive days, adults ¥19,800, children 6 to 11 ¥9,900) covers the buses from the "
        'Takayama Nohi Bus Center via Shirakawa-go to Kanazawa or Toyama, and from Takayama via Shirakawa-go to Shin-Takaoka. Reservation-only buses still need booking, '
        "and pass holders have to phone the bus company's reservation center (Nohi in Japanese only; Hokutetsu in Japanese or English). "
        "For a simple return trip to Shirakawa-go it doesn't pay off; it's worth comparing if you take JR from Nagoya or Osaka to Takayama, "
        f'then the bus via Shirakawa-go to Kanazawa. ({_esb_a(_P["src"], "Pass website")})</p>'
      + '<h2 id="bag">Luggage, snow boots and money</h2>'
      + '<ul class="pick">'
        '<li><b>On the bus:</b> on Nohi-run buses you can bring luggage up to 10 kg and 1 m long free of charge. Suitcases go in the hold under the bus, '
        'which has limited space, so very large items may be refused. Buses run by other companies follow their own rules.</li>'
        '<li><b>Storage at Shirakawa-go:</b> there are coin lockers in the bus terminal and luggage storage nearby. If they are full, the Shirakawa-go Tourist Association '
        'also takes luggage, 8:00 to 17:00, from ¥500 for small and medium items and from ¥1,000 for large ones, same-day pickup only.</li>'
        '<li><b>Snow boots:</b> in winter the bus terminal rents tall snow boots, 3 pairs in each size from 23 to 27 cm, 8:30 to 17:00, ¥1,000 for the day or ¥1,500 for two days. '
        "No reservations, and they aren't rented out on light-up days.</li>"
        '<li><b>Changing money:</b> the bus terminal has an automatic foreign currency exchange machine.</li>'
        '</ul>'
      + '<div id="faq"></div>' + faq_visible(_esb_faq, 'FAQ')
      + "<details class=\"more\"><summary>What this page couldn't confirm</summary><ul>"
      + ''.join(f'<li>{html.escape(_ESB_UNV[x])}</li>' for x in SB['unverified'] if x in _ESB_UNV) + '</ul></details>'
      + '<details class="more"><summary>Sources</summary><ul>'
        f'<li>Timetable, fares and which buses need a reservation: {_esb_a(SB["src"], "Nohi Bus, Shirakawa-go line")}</li>'
        f'<li>Fare change from {_esb_df}: {_esb_a(SB["src_fare"], "fare change notice")}; timetable change: {_esb_a(SB["src_dia"], "timetable change notice")}</li>'
        f'<li>Booking opening times, counters and cancellation: {_esb_a(SB["src_jbus"], "Nohi boarding guide on the booking site")}, {_esb_a(SB["src_hw"], "Nohi highway bus guide")}</li>'
        f'<li>Queues, extra buses, payment and luggage limits: {_esb_a(SB["src_faq"], "Nohi FAQ")}</li>'
        f'<li>Mobile tickets: {_esb_a(SB["src_mobile"], "Nohi mobile ticket site")}; Minkaen set ticket: {_esb_a(SB["src_ticket"], "Nohi discount tickets")}</li>'
        f'<li>Japan Bus Online payment and cancellation: {_esb_a(SB["src_jbo_faq"], "FAQ")}</li>'
        f'<li>Luggage storage, snow boots, exchange machine: {_esb_a(SB["src_sg_faq"], "Shirakawa-go Tourist Association FAQ")}</li>'
        f'<li>Minkaen entry and closing days: {_esb_a(SB["src_minkaen"], "Minkaen website")}</li>'
        f'<li>Rail pass: {_esb_a(_P["src"], "pass website")}, {_esb_a(_P["src_pdf"], "bus booking guide")}</li></ul></details>'
      + (f'<h2>Related</h2><div class="cities"><a class="ct" href="{U(_esb_lu_url)}"><b>🏮 Booking the Shirakawa-go light-up</b></a></div>' if _esb_lu_url else '')
      + f'<p class="disc">Official sources are what count, and this summary may miss things. Checked on {_esb_ymd(SB["checked"])}; '
        'if the official sources change later, this page may not keep up.</p>'
      + '</article>'
      + en_foot())
    pages.append(('/en/japan-takayama-shirakawago-bus/', 0.6))
    for _x in SB['unverified']:
        if _x not in _ESB_UNV:
            _en_todo.append(f'高山白川鄉巴士：查不到的「{_x}」沒有英文')
