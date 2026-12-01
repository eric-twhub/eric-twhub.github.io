# page: /japan-sumo/ | Grand sumo tickets: dates, sale days and prices | Shows and entertainment
# 大相撲門票英文版。資料同 sumo.json；場所日期、開賣倒數沿用中文頁算好的 _sm_up、_sm_next、_sm_now。
# _ESM_OF 是翻譯當時 sumo.json 的 price、buy、day、shows 的雜湊：這幾段的英文直接寫在這個檔，
# 中文改了會在建置時印「英文版待更新」。改完英文後把 _ESM_OF 換成建置印出的新雜湊。
# 場所的城市、場館、狀態用對照表翻；對不上的那一列英文頁先不放。
# 英文頁不放：虎航機票欄與各城市機票連結、台幣換算、「台灣 9:00」。
# KKday：中文頁本來就有五個相撲秀商品（不是本場所門票），英文頁改連 kkday.com/en/；本場所觀賽團照中文頁不放。
if 'SM' in globals():
    _ESM_OF = '80ce880a'

    _ESM_CITY = {'東京': 'Tokyo', '大阪': 'Osaka', '名古屋': 'Nagoya', '福岡': 'Fukuoka', '京都': 'Kyoto'}
    _ESM_VENUE = {'兩國國技館': 'Ryogoku Kokugikan',
                  'EDION Arena 大阪（大阪府立體育會館）': 'EDION Arena Osaka (Osaka Prefectural Gymnasium)',
                  'IG Arena': 'IG Arena',
                  '福岡國際中心': 'Fukuoka Kokusai Center'}
    _ESM_STATUS = {'英文站寫全部日期已售完，當天也不賣票（2026-11-09 查）':
                   'The English site says every day is sold out, with no tickets on the day (checked Nov 9, 2026)'}
    _ESM_ZHMON = {'一月': 1, '三月': 3, '五月': 5, '七月': 7, '九月': 9, '十一月': 11}

    def _esm_d(s, wd=True):
        d = datetime.date.fromisoformat(s)
        return (f'{"Mon Tue Wed Thu Fri Sat Sun".split()[d.weekday()]}, ' if wd else '') + _en_md(s)

    def _esm_ymd(s):
        d = datetime.date.fromisoformat(s)
        return f'{_EN_MONTH[d.month - 1]} {d.day}, {d.year}'

    def _esm_name(b):
        return f'{_EN_MONTH[b["m"] - 1]} {b["first"][:4]} tournament'

    def _esm_ok(b):
        ok = b['city'] in _ESM_CITY and b['venue'] in _ESM_VENUE and (not b.get('status') or b['status'] in _ESM_STATUS)
        if not ok:
            _en_todo.append(f'大相撲：{b["first"][:4]} {b["name"]}的城市、場館或狀態沒有英文')
        return ok

    # 中文席種名 → 英文
    _ESM_SEAT = {'椅子席 S': 'Chair seat S', '椅子席 A': 'Chair seat A', '椅子席 B': 'Chair seat B', '椅子席 C': 'Chair seat C',
                 '椅子席 D（大人）': 'Chair seat D (adult)',
                 '4 人枡席 S': '4-person box S', '4 人枡席 A': '4-person box A', '4 人枡席 B': '4-person box B', '4 人枡席 C': '4-person box C',
                 '1 人枡席 B': '1-person box B', '1 人枡席 C': '1-person box C', '溜席（土俵旁）': 'Ringside (tamari-seki, 溜席)'}
    _ESM_COLS = {'平日': 'Weekdays', '週末與假日': 'Weekends and holidays', '第 14 天與最後一天': 'Day 14 and final day'}

    # 相撲秀：KKday 商品 id → 英文
    _ESM_SHOW = {
     '162108': {'city': 'Tokyo', 'name': 'Asakusa: sumo show with chicken chanko hot pot',
                'where': 'Asakusa, Tokyo (2 min walk from Asakusa Station on the Tsukuba Express)',
                'what': 'About 2 hours: first a chicken chanko hot pot (the wrestlers\' stew) and Japanese dishes, then a show by former wrestlers where '
                        'audience members can step up and challenge, ending with photos and a souvenir. Sessions at 12:00, 15:00, 18:00 and 20:30.',
                'watch': 'Hosting and commentary are mainly in English and Japanese. Free cancellation up to the day before.',
                'kk': ('Asakusa sumo show with chicken chanko lunch', 'Asakusa, Tokyo')},
     '579665': {'city': 'Tokyo', 'name': 'Ginza: THE SUMO LIVE RESTAURANT Nyorakuza, sumo show with kaiseki meal',
                'where': 'Ginza, Tokyo',
                'what': 'About 2 hours of sumo performance with a kaiseki meal, on a stage with lighting and sound effects. '
                        'Sessions at 12:00, 17:00 or 20:30, depending on the plan.',
                'watch': 'Service language listed as English. Free cancellation only 21 days or more ahead; 50% is charged from 7 to 20 days before.',
                'kk': ('Ginza sumo show at Nyorakuza with kaiseki meal', 'Ginza, Tokyo')},
     '579666': {'city': 'Osaka', 'name': 'Osaka: THE SUMO HALL Nyorakuza, sumo show or sumo experience',
                'where': 'Osaka',
                'what': 'Two plans. The sumo show is about 2 hours at 17:00 or 20:00, with a bento before it starts; the sumo experience workshop '
                        'admits at 13:00, lasts about 70 minutes, lets you step onto the ring, and ends with chicken chanko hot pot.',
                'watch': 'Service language listed as English. Who gets to challenge a wrestler on stage is decided by lottery. '
                         'Free cancellation only 21 days or more ahead; 50% is charged from 7 to 20 days before.',
                'kk': ('THE SUMO HALL Nyorakuza sumo show', 'Osaka')},
     '574916': {'city': 'Kyoto', 'name': 'Kyoto: KYOTO SUMO CLUB, show and chanko hot pot',
                'where': 'Nakagyo Ward, Kyoto',
                'what': 'About 2 hours: watch former wrestlers bout on the ring, with English commentary on technique and ritual, and all-you-can-eat '
                        'chicken chanko hot pot, fried chicken, inari sushi and drinks. It opens with a geisha dance.',
                'watch': 'Confirmed only within 3 days of booking. Free cancellation 21 days or more ahead.',
                'kk': ('Kyoto Sumo Club show with chicken chanko hot pot', 'Kyoto')},
     '765543': {'city': 'Fukuoka', 'name': 'Hakata: sumo stable visit with chanko hot pot lunch',
                'where': 'Shime, Kasuya District, Fukuoka Prefecture (not in central Hakata)',
                'what': 'First, eat chanko hot pot made by retired wrestlers; then watch a demonstration of basic moves, training and bouts. '
                        'You can put on a sumo outfit and step onto the ring (limited places, first come, first served), and it ends with photos.',
                'watch': 'You make your own way to Shime. The listing gives a minimum group size of 20. Free cancellation 8 days or more ahead.',
                'kk': ('Hakata sumo stable experience', 'Shime, Fukuoka')},
    }

    _esm_src = {k: SM[k] for k in ('price', 'buy', 'day', 'shows')}
    _esm_h = hashlib.sha1(json.dumps(_esm_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _esm_h != _ESM_OF:
        _en_todo.append(f'大相撲：sumo.json 的 price／buy／day／shows 改過（新雜湊 {_esm_h}），對照英文更新後改 _ESM_OF')

    _esm_pr = SM['price']
    _ebu = SM['buy']['en']
    _esm_fee = f'¥{_ebu["fee"]:,}'
    _ESM_TXT = {
     'pay': 'credit cards only',
     'pickup': 'tickets can only be printed at 7-Eleven stores in Japan',
     'refund': "once bought, tickets can't be changed or refunded, and you can't get in if you lose your ticket",
     'seats': '4-person boxes A, B and C, and chair seats S, A, B and C. Ringside seats and 4-person box S are sold only on the Japanese site.',
     'lottery': ('For the November 2026 tournament the English site ran an overseas advance lottery, with ¥550 extra per ticket for winners; '
                 f'as of {SM["checked"]} the English site only says the January tournament goes on sale on Dec 5, with no mention of a lottery.'),
     'jp': ('has more seat types (1-person boxes, chair seat D, child and senior seats), and you need to register as a Ticket Oozumo '
            '(チケット大相撲) member first. Before general sales there is also an advance lottery for the official fan club; for the January '
            'tournament the first lottery took applications from 11:00 on Nov 14 to 23:00 on Nov 17, only for paid members of certain tiers.'),
     'soldout': 'If tickets sell out, none are sold on the day (from the English site, for the January tournament).',
     'resale': ("Reselling or transferring tickets without the organizer's permission is prohibited, and tickets obtained for resale, including "
                'through unauthorized group tours or packages, may be refused entry.'),
     'open': 'Doors open at 8:45 (10:30 on days 13 and 14, 10:00 on the final day)',
     'top': 'the top-division (makuuchi, 幕内) wrestlers start around 14:00 and finish around 18:00',
     'reentry': ('allows only one re-entry, and you must be back before 17:00 (for the November tournament in Fukuoka, '
                 'the site says you can go in and out multiple times)'),
     'kids': "Everyone aged 4 and over needs a ticket. Apart from chair seat D, there are no children's prices.",
     'tamari': 'Ringside seats are for ages 16 and over, with no photos, phone use, eating or drinking in those seats.',
    }

    # 場所日期表
    _esm_rows = ''
    for b in _sm_up:
        if not _esm_ok(b):
            continue
        _sale_past = datetime.date.fromisoformat(b['sale']) < _sm_today
        _esm_rows += (
            f'<tr><td class="nm"><b>{_esm_name(b)}</b>'
            f'<br><small style="color:var(--dim)">{_ESM_CITY[b["city"]]} · {html.escape(_ESM_VENUE[b["venue"]])}</small></td>'
            f'<td class="nm">{_esm_d(b["first"])}<br>to {_esm_d(b["last"])}</td>'
            f'<td class="nm">{"On sale now" if _sale_past else _esm_d(b["sale"]) + ", 10:00"}'
            + (f'<br><small style="color:var(--dim)">{html.escape(_ESM_STATUS[b["status"]])}</small>' if b.get('status') else '')
            + '</td></tr>')

    # 票價表
    _esm_m = re.match(r'(\d{4}) (\S+)場所', _esm_pr['basho'])
    _esm_basho = (f'{_EN_MONTH[_ESM_ZHMON[_esm_m.group(2)] - 1]} {_esm_m.group(1)} tournament'
                  if _esm_m and _esm_m.group(2) in _ESM_ZHMON else None)
    if not _esm_basho:
        _en_todo.append(f'大相撲：票價的場所名「{_esm_pr["basho"]}」沒有英文')
        _esm_basho = 'January tournament'

    def _esm_prow(r):
        n = _ESM_SEAT.get(r['n'])
        if not n:
            _en_todo.append(f'大相撲：席種「{r["n"]}」沒有英文')
            return ''
        return (f'<tr><td class="nm"><b>{html.escape(n)}</b>'
                + ('<br><small style="color:var(--dim)">Japanese site only</small>' if r.get('jp_only') else '')
                + '</td>' + ''.join(f'<td class="nm">¥{p:,}</td>' for p in r['p']) + '</tr>')

    _esm_ptab = ('<div class="tw"><table><tr><th>Seat</th>'
                 + ''.join(f'<th>{html.escape(_ESM_COLS.get(c, c))}</th>' for c in _esm_pr['cols']) + '</tr>'
                 + '<tr><td colspan="4" class="nm"><b>Chair seats (isu-seki, 椅子席), per person</b></td></tr>'
                 + ''.join(_esm_prow(r) for r in _esm_pr['chair'])
                 + '<tr><td colspan="4" class="nm"><b>Box seats (masu-seki, 枡席): you sit on the floor, and the price is for the whole box</b></td></tr>'
                 + ''.join(_esm_prow(r) for r in _esm_pr['box4'] + _esm_pr['box1'])
                 + '<tr><td colspan="4" class="nm"><b>Ringside seats</b></td></tr>'
                 + _esm_prow(_esm_pr['tamari'])
                 + '</table></div>')
    _esm_cp = {r['n']: r['p'][0] for r in _esm_pr['chair']}
    _esm_c = _esm_cp.get('椅子席 C')
    _esm_dd = _esm_cp.get('椅子席 D（大人）')

    # 相撲秀
    _esm_shows, _esm_kk = [], []
    for it in SM['shows']:
        e = _ESM_SHOW.get(str(it['id']))
        if not e:
            _en_todo.append(f'大相撲：相撲秀 {it["id"]} 沒有英文')
            continue
        _esm_shows.append(f'<li><div class="xh"><span class="xn">{html.escape(e["name"])}</span></div>'
                          f'<div class="xt">{html.escape(e["where"])}. {html.escape(e["what"])}</div>'
                          f'<div class="xt"><b>Note:</b> {html.escape(e["watch"])}</div></li>')
        _esm_kk.append({'provider': 'kkday', 'id': it['id'], 'url': f'https://www.kkday.com/en/product/{it["id"]}',
                        'name': e['kk'][0], 'area': e['kk'][1], 'note': ''})

    _esm_nx = _sm_next if (_sm_next and _sm_next['city'] in _ESM_CITY and _sm_next['venue'] in _ESM_VENUE) else None
    _esm_faq = [
     ('Can foreigners buy grand sumo tickets themselves?',
      f'Yes. The official English ticket site, Ticket Oozumo English (sumo.pia.jp/en), takes {_ESM_TXT["pay"]}, plus a {_esm_fee} fee per ticket, '
      f'and {_ESM_TXT["pickup"]}. Also, {_ESM_TXT["refund"]}.'),
     ('When do grand sumo tickets go on sale?',
      'Each tournament goes on sale about one to two months before it starts, at 10:00 Japan time. '
      + (f'The next to go on sale is the {_esm_name(_esm_nx)} ({_ESM_CITY[_esm_nx["city"]]}), on {_esm_ymd(_esm_nx["sale"])}. ' if _esm_nx else '')
      + 'Before that there is an advance lottery for paid members of the official fan club.'),
     ('How much is the cheapest seat?',
      (f'For the {_esm_basho}, the cheapest seat on the English site is chair seat C at ¥{_esm_c:,} on weekdays, plus the {_esm_fee} fee per ticket. '
       if _esm_c else '')
      + (f'The Japanese site also sells chair seat D at ¥{_esm_dd:,} for adults. ' if _esm_dd else '')
      + 'Other venues have different prices.'),
     ('If tickets are sold out, can I buy one on the day?',
      f'{_ESM_TXT["soldout"]} For the November 2026 tournament in Fukuoka, the English site already said on Nov 9 that every day was sold out, '
      'with no tickets on the day.'),
     ('Can I buy a sumo tour on KKday or from a travel agency?',
      f'The official ticket site states: {_ESM_TXT["resale"]} This page couldn\'t find whether those tours are authorized by the organizer, '
      "so it doesn't list them. If you want an alternative with no entry risk, look at sumo shows or sumo stable experiences; "
      "those aren't tournament tickets."),
     ('How long can I stay with one ticket?',
      f'All day. {_ESM_TXT["open"]}, and {_ESM_TXT["top"]}. Ryogoku Kokugikan {_ESM_TXT["reentry"]}.'),
    ]
    _esm_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _esm_faq]},
                         ensure_ascii=False)

    if _esm_nx:
        _esm_left = (datetime.date.fromisoformat(_esm_nx['sale']) - _sm_today).days
        _esm_tans = (f'Next on sale: <b>{_esm_name(_esm_nx)} ({_ESM_CITY[_esm_nx["city"]]})</b>, {_esm_d(_esm_nx["sale"])} 10:00, '
                     + ('today' if _esm_left == 0 else f'in {_esm_left} day' + ('' if _esm_left == 1 else 's')))
        _esm_tsub = (f'The tournament runs {_esm_d(_esm_nx["first"])} to {_esm_d(_esm_nx["last"])} '
                     f'at {html.escape(_ESM_VENUE[_esm_nx["venue"]])}.')
    else:
        _esm_tans, _esm_tsub = "This year's tournaments are all on sale already", ''
    if _sm_now and _sm_now.get('status') in _ESM_STATUS:
        _esm_tsub += f' Tournament under way, the {_esm_name(_sm_now)}: {html.escape(_ESM_STATUS[_sm_now["status"]])}.'

    write('en/japan-sumo/index.html',
      en_head('How to Buy Grand Sumo Tickets in Japan: Tournament Dates, Sale Dates, Prices and Buying From Abroad',
              'Grand sumo has six tournaments a year, in Tokyo, Osaka, Nagoya and Fukuoka. When each goes on sale, how to buy on the official '
              'English site, the fee per ticket, seat prices in yen, and sumo shows if you can\'t get tickets. All from official sources.',
              '/japan-sumo/', '<script type="application/ld+json">' + _esm_ld + '</script>')
      + en_topnav('/japan-sumo/')
      + '<h1>How to buy grand sumo tickets</h1>'
      + '<p class="lede">Grand sumo (ozumo, 大相撲) has six tournaments (basho, 場所) a year, each running for 15 days in a row: January, May and '
        'September in Tokyo, March in Osaka, July in Nagoya and November in Fukuoka. Tickets go on sale on the official ticket site, and popular days '
        f'sell out fast. Dates, prices and rules below are all from official sources, checked on {SM["checked"]}.</p>'
      + '<div class="today">'
        f'<div class="tday">From the official ticket site, checked on {SM["checked"]}</div>'
        f'<div class="tans">{_esm_tans}</div>'
        + (f'<div class="tsub">{_esm_tsub.strip()}</div>' if _esm_tsub.strip() else '')
        + '</div>'
      + '<div class="tldr"><ul>'
        f'<li><b>Foreigners can buy tickets directly.</b> The official English site takes {_ESM_TXT["pay"]} and charges {_esm_fee} extra per ticket, '
        f'and {_ESM_TXT["pickup"]}.</li>'
        f'<li><b>No refunds.</b> {_ESM_TXT["refund"][0].upper() + _ESM_TXT["refund"][1:]}.</li>'
        "<li><b>Don't buy tickets of unknown origin.</b> The official site says resold tickets and tickets from unauthorized tours may be refused entry.</li>"
        '</ul></div>'
      + '<h2>Tournament dates and sale dates</h2>'
      + '<div class="tw"><table><tr><th>Tournament</th><th>Dates</th><th>On sale (Japan time)</th></tr>' + _esm_rows + '</table></div>'
      + "<p class=\"disc\">Dates are from the Japan Sumo Association's annual schedule on its English site.</p>"
      + '<h2>Buying on the official English site</h2>'
      + '<ol>'
        '<li><b>When sales open</b>: 10:00 Japan time.</li>'
        f'<li><b>Seats you can buy</b>: {html.escape(_ESM_TXT["seats"])}</li>'
        f'<li><b>Payment and fees</b>: {_ESM_TXT["pay"]}, plus {_esm_fee} per ticket.</li>'
        f'<li><b>Getting your tickets</b>: {_ESM_TXT["pickup"]}, and you only see your seat number when you print.</li>'
        f'<li><b>Advance lottery</b>: {html.escape(_ESM_TXT["lottery"])}</li>'
        '</ol>'
      + f'<p class="lede">Official English site: <a href="{_ebu["site"]}" rel="nofollow noopener" target="_blank" hreflang="en">sumo.pia.jp/en</a>. '
        f'The Japanese site {html.escape(_ESM_TXT["jp"])}</p>'
      + '<h2>Ticket prices in Tokyo</h2>'
      + f'<p>Prices for the {_esm_basho} at Ryogoku Kokugikan, in yen, tax included.</p>'
      + _esm_ptab
      + f'<p class="disc">{html.escape(_ESM_TXT["kids"])} {html.escape(_ESM_TXT["tamari"])} These are January prices at Ryogoku Kokugikan; '
        'prices in Osaka, Nagoya and Fukuoka are different, and tickets bought on the English site cost the fee on top.</p>'
      + '<h2>On the day</h2>'
      + '<ul class="lede">'
        f'<li>{html.escape(_ESM_TXT["open"])}, and one ticket lets you watch from morning to evening.</li>'
        f'<li>{html.escape(_ESM_TXT["top"][0].upper() + _ESM_TXT["top"][1:])}, so if you mainly want to see the yokozuna and ozeki, going in the afternoon is enough.</li>'
        f'<li>Ryogoku Kokugikan {html.escape(_ESM_TXT["reentry"])}.</li>'
        '</ul>'
      + "<h2>If you can't get tickets: sumo shows and stable visits</h2>"
      + "<p class=\"lede\">These aren't tournament tickets. They're shows by retired wrestlers, sumo stable visits or hands-on experiences, held all "
        'year round, often with a chance to step onto the ring and take photos with wrestlers. Most are in English.</p>'
      + '<ul class="xl">' + ''.join(_esm_shows) + '</ul>'
      + adbox_tickets(_esm_kk, 'en_sumo', 'Sumo shows and experiences', 'Not tournament tickets: shows and stable visits in Tokyo, Osaka, Kyoto and Fukuoka',
                      "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)
      + faq_visible(_esm_faq, 'FAQ')
      + '<p class="disc">Dates, prices and ticket rules are as on the official ticket site, Ticket Oozumo; show details, prices and sessions are as on '
        'the KKday listings.</p>'
      + en_foot(bool(_esm_kk)))
    pages.append(('/en/japan-sumo/', 0.6))
