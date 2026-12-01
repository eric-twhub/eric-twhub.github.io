# page: /japan-ginzan-onsen/ | Ginzan Onsen in winter: booking the shuttle bus | Winter and seasonal events
# 銀山溫泉冬季接駁巴士英文版。資料同 ginzan.json；英文翻譯放在 _EGZ_T（中文原句 → 英文），對不到的那一句英文頁先不放。
# _EGZ_OF 是翻譯當時 ginzan.json（不含 _ 開頭的說明欄與 checked）的雜湊。
# 不放：台灣時間、飛仙台的機票、台灣請假攻略。
if 'GZ' in globals():
    _EGZ_OF = '6c348b81'
    _egz_src = {k: v for k, v in GZ.items() if not k.startswith('_') and k != 'checked'}
    _egz_h = hashlib.sha1(json.dumps(_egz_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _egz_h != _EGZ_OF:
        _en_todo.append(f'銀山溫泉：ginzan.json 改過（新雜湊 {_egz_h}），對照 _EGZ_T 更新英文後改 _EGZ_OF')

    _EGZ_T = {
     # sales
     '9:00～13:40 出發的班次（整個期間）與 12/19～12/31 的 14:00～18:00 班次':
        'Runs leaving 9:00 to 13:40 for the whole season, plus runs leaving 14:00 to 18:00 from Dec 19 to Dec 31',
     '1 月的 14:00～18:00 班次': 'Runs leaving 14:00 to 18:00 in January',
     '2/1～3/7 的 14:00～18:00 班次': 'Runs leaving 14:00 to 18:00 from Feb 1 to Mar 7',
     # fares
     '9:00～10:40 出發': 'Leaving 9:00 to 10:40',
     '11:00～13:40 出發': 'Leaving 11:00 to 13:40',
     '14:00～18:00 出發': 'Leaving 14:00 to 18:00',
     # text
     '去程從大正ろまん館發車，每小時 00、20、40 分，首班 9:00、末班 18:00；回程從銀山溫泉發車，每小時 10、30、50 分，首班 9:10、末班 19:30。每個時段 70 個位子。':
        'Buses to the onsen leave Taisho Roman-kan at :00, :20 and :40 past each hour, first 9:00 and last 18:00. Buses back leave Ginzan Onsen at :10, :30 and '
        ':50 past each hour, first 9:10 and last 19:30. Each run has 70 seats.',
     '回程是指定班次：去程出發 90 分鐘後那一班優先上車（例如 9:00 去、10:30 回），售票頁每個時段都列出來。想早點回去，有空位就照順序上車；錯過指定班次就沒有優先權，要排隊等空位。11:00～13:40 出發的人，回程在 15:30 以前照順序上車。':
        'Your return is a set run: you get priority on the bus leaving 90 minutes after your outbound departure (for example, in at 9:00, back at 10:30), and '
        'the ticket page lists it for every slot. To leave earlier, you board in order if there are seats; miss your set run and you lose priority and have to '
        'queue for a seat. If you went in between 11:00 and 13:40, you board in order for the return any time before 15:30.',
     '預約到乘車前一天 17:00（日本時間）。網路預約只能刷卡，每筆另收 165 円系統手續費，要收電子郵件驗證碼。小學生以下免費，人數上限是同組大人的人數。訂了不能加人，要加人得另外訂。當天只有還有空位時，才在大正ろまん館的售票機賣指定時段的票。不含溫泉街的日歸泡湯。':
        'Booking closes at 17:00 (Japan time) the day before you travel. Online booking is by credit card only, with a ¥165 system fee per booking, and you '
        'need to receive a verification code by email. Children of elementary school age and younger ride free, up to the number of adults in the group. '
        "You can't add people to a booking; make a separate one. On the day, tickets for a set time are sold from the machine at Taisho Roman-kan only if "
        'seats are left. The ticket does not include a day-use bath in the onsen town.',
     '乘車日 8～20 天前取消收 20%，2～7 天前收 30%，前一天收 50%，當天收 100%。':
        'Cancelling 8 to 20 days before costs 20%, 2 to 7 days before 30%, the day before 50%, and on the day 100%.',
     '對象是開車或搭車當天來回的人：私家車不能直接開進溫泉街，要停在大正ろまん館換接駁巴士。住在溫泉街旅館的人照旅館的交通說明。':
        "It's for day visitors coming by car or by bus. Private cars can't drive into the onsen town; park at Taisho Roman-kan and change to the shuttle bus. "
        "If you're staying at an inn in the onsen town, follow the inn's directions instead.",
     # rules
     '不要從大正ろまん館走路到溫泉街。約 2 公里，但冬天人行道沒有除雪，只能走車道，遇到暴風雪會看不到前面。官方寫等再久都不要走。':
        "Don't walk from Taisho Roman-kan to the onsen town. It's about 2 km, but the sidewalk isn't cleared in winter, so you'd be walking in the road, "
        "and in a blizzard you can't see ahead. The official site says not to walk however long you have to wait.",
     '溫泉街靠建築物那一半會有屋頂落雪，要走路中間菱形標記靠河的那一側。':
        'Snow slides off the roofs onto the half of the street next to the buildings, so walk on the river side of the diamond markers down the middle.',
     '官方寫越接近傍晚越要等，過去曾經等到 3 個小時；比預約時間晚到的人，會依序安排到之後有位子的班次。':
        'The official site says waits get longer toward evening, and have reached 3 hours in the past. If you arrive later than your booked time, '
        "you're put on the next run with seats, in order.",
     '搭往銀山溫泉的路線巴士：官方寫預定讓沒有事先入場預約的人在大正ろまん館下車轉接駁巴士；就算到了溫泉街，也可能先讓接駁巴士的人進去。':
        'On the regular bus to Ginzan Onsen: the official plan is for passengers without a booking to get off at Taisho Roman-kan and change to the shuttle bus. '
        'Even at the onsen town, shuttle bus passengers may be let in first.',
     '旅行社與包車一樣受管制，官方特別寫「不是晚上或沒有工作人員的時候就能進」。':
        "Tour groups and chartered cars are restricted too; the official site specifically says it's not the case that you can get in at night or when no staff are around.",
     '官方提醒小心白牌車與沒有許可的接送，號稱可以避開管制的接送不要搭。':
        "The official site warns against unlicensed taxis and unauthorized transfers; don't take any ride that claims it can get around the restrictions.",
     # seats
     '12/19（六）': 'Sat, Dec 19', '12/26（六）': 'Sat, Dec 26', '12/30（三）': 'Wed, Dec 30', '1/16（六）': 'Sat, Jan 16',
     '9:20 剩 7、16:00 剩 4，其他時段大多還有 20 個以上': '9:20: 7 left; 16:00: 4 left; most other runs had 20 or more',
     '15:20 剩 19，其他時段大多還有 30 個以上': '15:20: 19 left; most other runs had 30 or more',
     '9:40 賣完、9:20 剩 5、15:20 剩 9、10:00 剩 13': '9:40: sold out; 9:20: 5 left; 15:20: 9 left; 10:00: 13 left',
     '下午時段 12/1 才開賣；上午 9:20 剩 18、10:20 剩 25': 'Afternoon runs not on sale yet (they went on sale Dec 1); 9:20: 18 left; 10:20: 25 left',
     # unverified
     '冬天從 JR 大石田站搭路線巴士的實際安排：官網寫「預定」在大正ろまん館轉車，本站沒查到路線巴士公司的冬季公告。':
        "How the regular bus from JR Oishida Station actually works in winter: the official site says the plan is to change at Taisho Roman-kan, "
        "and we haven't found a winter notice from the bus company.",
     'KKday、Klook 的銀山溫泉一日遊有沒有處理接駁巴士或入場：官網寫旅行社也受管制，本站沒有逐一查證各商品，所以這頁不放行程。':
        "Whether Ginzan Onsen day tours sold online take care of the shuttle bus or entry: the official site says tour groups are restricted too, and we "
        "haven't checked each tour, so this page doesn't list any.",
     '海外發行的信用卡能不能在售票頁刷：售票頁只寫刷卡付款，沒寫卡別。':
        'Whether cards issued outside Japan work on the ticket site: it only says payment is by credit card, without listing card brands.',
    }

    def _egz_t(s):
        e = _EGZ_T.get(s)
        if e is None:
            _en_todo.append(f'銀山溫泉：「{s[:20]}」沒有英文')
        return e

    _EGZ_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _egz_md(s, wd=True):
        d = datetime.date.fromisoformat(s) if isinstance(s, str) else s
        return (f'{_EGZ_WD[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}'

    def _egz_ymd(s):
        d = datetime.date.fromisoformat(s) if isinstance(s, str) else s
        return f'{_EGZ_WD[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}, {d.year}'

    def _egz_when(d, t):
        h, m = (int(x) for x in t.split(':'))
        return f'{_egz_md(d)}, {h}:{m:02d} Japan time'

    def _egz_lk(u, t, note=' (in Japanese)'):
        return f'<a href="{html.escape(u)}" rel="nofollow noopener" target="_blank">{html.escape(t)}</a>{note}'

    def _egz_yen(s):
        return re.sub(r'([\d,]+) 円', r'¥\1', s)

    _egz_period = f'{_egz_ymd(GZ["from"])} to {_egz_ymd(GZ["to"])}'
    if _gz_iso < GZ['from']:
        _egz_ans = f'Winter restrictions start {_egz_md(GZ["from"])}, in {(datetime.date.fromisoformat(GZ["from"]) - _gz_today).days} days'
    elif _gz_iso <= GZ['to']:
        _egz_ans = f'Winter restrictions are on (until {_egz_md(GZ["to"])}); day visitors must book the shuttle bus'
    else:
        _egz_ans = f'This winter\'s restrictions ended on {_egz_md(GZ["to"])}'
    _egz_up = [x for x in GZ['sales'] if x[0] >= _gz_iso and _EGZ_T.get(x[2])]
    if _egz_up:
        _d0, _t0, _w0 = _egz_up[0]
        _h0, _m0 = (int(x) for x in _t0.split(':'))
        _w1 = _egz_t(_w0)
        _egz_next = (f'On sale today from {_h0}:{_m0:02d} Japan time: {_w1[:1].lower() + _w1[1:]}.'
                     if _d0 == _gz_iso else f'Next tickets on sale: {_egz_when(_d0, _t0)}. {_w1}.')
    elif _gz_iso <= GZ['to']:
        _egz_next = 'All runs are on sale now; booking closes at 17:00 (Japan time) the day before you travel.'
    else:
        _egz_next = "Next winter's arrangements will be announced on the official site."

    _egz_sale_rows = ''.join(f'<tr><td>{html.escape(_egz_when(d, t))}</td><td>{html.escape(_egz_t(w))}</td></tr>'
                             for d, t, w in GZ['sales'] if _egz_t(w))
    _egz_fare_rows = ''.join(f'<tr><td>{html.escape(_egz_t(a))}</td><td>{_egz_yen(b)}</td><td>{_egz_yen(c)}</td></tr>'
                             for a, b, c in GZ['fares'] if _egz_t(a))
    _egz_seat_rows = ''.join(f'<tr><td>{html.escape(_egz_t(a))}</td><td>{html.escape(_egz_t(b))}</td></tr>'
                             for a, b in GZ['seats'] if _egz_t(a) and _egz_t(b))
    _egz_rules = ''.join(f'<li>{html.escape(_egz_t(x))}</li>' for x in GZ['rules'] if _egz_t(x))
    _egz_unv = ''.join(f'<li>{html.escape(_egz_t(x))}</li>' for x in GZ['unverified'] if _egz_t(x))
    _egz_sc = datetime.date.fromisoformat(GZ['seats_checked'])
    _egz_ck = datetime.date.fromisoformat(GZ['checked'])

    _egz_faq = [
     ('Do I need to book to visit Ginzan Onsen in winter?',
      f'Yes, if you are visiting for the day. From {_egz_period}, private cars can\'t drive into the onsen town; you park at Taisho Roman-kan and change '
      "to a shuttle bus booked in advance. If you're staying at an inn in the onsen town, follow the inn's directions."),
     ('How do I book the Ginzan Onsen shuttle bus?',
      'Pick a date on the booking calendar on the Ginzan Onsen official site. It takes you to the ticket site run by Zenryokyo, where you choose your '
      f'outbound time and number of people and pay by card. {_egz_t(GZ["buy"]) or ""}'),
     ('When do shuttle bus tickets go on sale?',
      'Runs leaving 9:00 to 13:40 went on sale for the whole season at 9:00 on Nov 1, 2026. The late-afternoon runs (leaving 14:00 to 18:00) go on sale '
      'month by month: December on Nov 1, January at 0:00 on Dec 1, and February to Mar 7 at 0:00 on Jan 1 (all Japan time).'),
     ('How much is the shuttle bus?',
      'The round-trip fare depends on your outbound time: '
      + '; '.join(f'{(_egz_t(a) or a).lower()}, {_egz_yen(b)} in advance or {_egz_yen(c)} on the day' for a, b, c in GZ['fares'] if _EGZ_T.get(a))
      + '. Online bookings add a ¥165 fee each, and children of elementary school age and younger ride free (up to the number of adults in the group).'),
     ('Can I cancel a shuttle bus booking?', _egz_t(GZ['cancel']) or ''),
     ('Which bus do I take back?', _egz_t(GZ['back']) or ''),
     ('Can I walk from Taisho Roman-kan to Ginzan Onsen?',
      "The official site clearly says no. It's about 2 km, but the sidewalk isn't cleared in winter, so you'd be walking in the road, and in a blizzard "
      "you can't see ahead. Don't walk, however long the wait."),
     ('Can I go without booking?',
      'Only if seats are left: on the day, tickets for a set time are sold from the machine at Taisho Roman-kan. The official site says late-afternoon '
      'waits have reached 3 hours in the past.'),
    ]
    _egz_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _egz_faq]},
                         ensure_ascii=False)

    _egz_html = (
      en_head(f'Ginzan Onsen in Winter {GZ["from"][:4]} to {GZ["to"][:4]}: Booking the Shuttle Bus, When Tickets Go on Sale, Fares and Return Runs',
              f'Ginzan Onsen winter restrictions, {_egz_md(GZ["from"], False)}, {GZ["from"][:4]} to {_egz_md(GZ["to"], False)}, {GZ["to"][:4]}: '
              'day visitors park at Taisho Roman-kan and book a shuttle bus in advance. How to book, when each month\'s late-afternoon runs go on sale, '
              'fares, the return run, cancellation and the official safety warnings.',
              '/japan-ginzan-onsen/', '<script type="application/ld+json">' + _egz_ld + '</script>')
      + en_topnav('/japan-ginzan-onsen/')
      + '<h1>Ginzan Onsen in winter: how to book the shuttle bus, and when tickets go on sale</h1>'
      + f'<p class="lede">Ginzan Onsen, a small hot spring town in Yamagata Prefecture, has winter restrictions from {_egz_period}. '
        "Day visitors can't drive or walk into the onsen town; they change at Taisho Roman-kan (大正ろまん館) to a shuttle bus booked in advance, "
        'and each run has a set number of seats. The rules below are from the Ginzan Onsen official site and its ticket site, '
        f'checked on {_egz_md(_egz_ck, False)}, {_egz_ck.year}.</p>'
      + '<div class="today">'
        f'<div class="tday">Japan time: {_egz_md(_gz_today)}</div>'
        f'<div class="tans">{html.escape(_egz_ans)}</div>'
        f'<div class="tsub">{html.escape(_egz_next)}</div></div>'
      + '<div class="tldr"><ul>'
        '<li><b>Day visitors must book the shuttle bus</b>: park at Taisho Roman-kan and ride in at your booked time. You get priority on the bus back '
        '90 minutes after your outbound departure.</li>'
        '<li><b>Late-afternoon runs go on sale month by month</b>: January\'s 14:00 to 18:00 runs at 0:00 on Dec 1 (Japan time), and February onward on Jan 1.</li>'
        "<li><b>Don't walk in</b>: it's about 2 km, but in winter you'd be walking in the road, and the official site says not to however long you wait.</li>"
        '</ul></div>'
      + '<h2>Who needs to book</h2>'
      + f'<p class="lede">{html.escape(_egz_t(GZ["who"]) or "")}</p>'
      + '<h2>When tickets go on sale</h2>'
      + '<div class="tw"><table><thead><tr><th>On sale</th><th>Which runs</th></tr></thead><tbody>'
      + _egz_sale_rows + '</tbody></table></div>'
      + '<h2>Fares (round trip)</h2>'
      + '<div class="tw"><table><thead><tr><th>Outbound time</th><th>Booked in advance</th><th>Bought on the day</th></tr></thead><tbody>'
      + _egz_fare_rows + '</tbody></table></div>'
      + f'<p class="lede">{html.escape(_egz_t(GZ["bus"]) or "")}</p>'
      + '<h2>How to book</h2>'
      + f'<p class="lede">Pick a date on the {_egz_lk(GZ["src_cal"], "booking calendar on the Ginzan Onsen official site", "")} (in Japanese). '
        'It takes you to the ticket site run by Zenryokyo, where you choose your outbound time and number of people and pay by card. '
        f'{html.escape(_egz_t(GZ["buy"]) or "")}</p>'
      + f'<p class="lede"><b>Coming back</b>: {html.escape(_egz_t(GZ["back"]) or "")}</p>'
      + f'<p class="lede"><b>Cancelling</b>: {html.escape(_egz_t(GZ["cancel"]) or "")}</p>'
      + (('<h2>Are there seats left?</h2>'
          + f'<p class="lede">Each run has 70 seats. Below is what the ticket site showed on {_egz_md(_egz_sc, False)}. It changes all the time, '
            'so check the ticket site before you book.</p>'
          + '<div class="tw"><table><thead><tr><th>Date</th><th>Seats left</th></tr></thead><tbody>'
          + _egz_seat_rows + '</tbody></table></div>') if _egz_seat_rows else '')
      + '<h2>Official safety warnings</h2>'
      + '<div class="tldr"><ul>' + _egz_rules + '</ul></div>'
      + f'<p class="disc">Source: {_egz_lk(GZ["src"], "2026 to 2027 winter access guide", "")} (in Japanese; '
        f'the official site also has a {_egz_lk(GZ["src_zh"], "Simplified Chinese version", "")}).</p>'
      + ("<h2>What we couldn't confirm</h2><div class=\"tldr\"><ul>" + _egz_unv + '</ul></div>' if _egz_unv else ''))
    _egz_see = [(u, t, s) for u, t, s in (
        ('/japan-zao-juhyo/', '🌲 Zao snow monsters', 'Ropeway, light-up nights and snowcats'),
        ('/japan-shirakawago-lightup/', '🏮 Shirakawa-go light-up', 'Another winter view you must book ahead'),
        ) if EN_PAGES.get(u)]
    if _egz_see:
        _egz_html += ('<h2>See also</h2><div class="cities">'
                      + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{t}</b><s>{s}</s></a>' for u, t, s in _egz_see) + '</div>')
    _egz_html += (faq_visible(_egz_faq, 'FAQ')
                  + f'<p class="disc">The rules on the Ginzan Onsen official site and ticket site take precedence, and this summary may have gaps. '
                    f'Checked on {_egz_md(_egz_ck, False)}, {_egz_ck.year}.</p>'
                  + en_foot())
    write('en/japan-ginzan-onsen/index.html', _egz_html)
    pages.append(('/en/japan-ginzan-onsen/', 0.6))
