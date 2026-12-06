# page: /japan-park-ticket/ | Tokyo Disney and USJ tickets: which days are cheaper | Tickets and attractions
# 日本樂園門票英文版。資料同 park-ticket.json；逐日票價的月份、星期統計沿用中文段算好的 _pt_days／_pt_by_m／_pt_wd／_pt_full 等。
# _EPT_OF 是翻譯當時 park-ticket.json（不含 days、checked、頂層底線說明欄）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 英文頁不放台幣、Klook（USJ 授權旅行社名單只寫 KKday、Trip.com）、台灣旅行社與「刷卡算國內還是國外」那段；
# KKday 只放中文段本來就有的 18618（USJ 門票＋快速通關，英文商品頁）。
if 'PT' in globals() and '_pt_by_m' in globals():
    _EPT_OF = 'e71ea59d'
    _ept_src = {k: v for k, v in PT.items() if k not in ('days', 'checked') and not k.startswith('_')}
    _ept_h = hashlib.sha1(json.dumps(_ept_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ept_h != _EPT_OF:
        _en_todo.append(f'樂園門票：park-ticket.json 改過（新雜湊 {_ept_h}），對照英文更新後改 _EPT_OF')

    _ept_wdn = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')
    _ept_wd3 = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    _ept_sm = '<br><small style="color:var(--dim)">'

    def _ept_dlist(ds, n=6):
        out = ', '.join(f'{_ept_wd3[d.weekday()]} {_EN_MON[d.month - 1]} {d.day}' for d in ds[:n])
        return out + (' and others' if len(ds) > n else '')

    _ept_mrows = ''
    for _k, _v in _pt_by_m.items():
        _ps = [x[1] for x in _v]
        _y, _m = _k.split('-')
        _full = len(_v) >= 28
        _why = ("the official site doesn't sell past dates" if _k == _pt_mkeys[0] else "the official calendar only goes this far")
        _ept_mrows += (
            f'<tr><td><b>{_EN_MONTH[int(_m) - 1]} {int(_y)}</b></td>'
            f'<td>{len(_v)} days{"" if _full else f"{_ept_sm}{_why}</small>"}</td>'
            + (f'<td><b>¥{round(statistics.mean(_ps)):,}</b></td>' if _full
               else '<td class="nm">Less than a full month; no average</td>')
            + f'<td class="win">¥{min(_ps):,}</td><td class="lose">¥{max(_ps):,}</td></tr>')

    _ept_wrows = ''
    for _i, _ps in _pt_wd.items():
        if not _ps:
            continue
        _avg = statistics.mean(_ps)
        _cls = ('win' if _avg == _pt_wmin else 'lose' if _avg == _pt_wmax else '')
        _ept_wrows += (f'<tr><td><b>{_ept_wdn[_i]}</b></td><td>{len(_ps)} days</td>'
                       f'<td class="{_cls}"><b>¥{round(_avg):,}</b></td>'
                       f'<td>¥{min(_ps):,} – ¥{max(_ps):,}</td></tr>')

    _ept_u = PT['usj']
    _EPT_USJ = {'1 日券（1デイ・スタジオ・パス）': '1-day ticket (1 Day Studio Pass)', '1.5 日券': '1.5-day ticket', '2 日券': '2-day ticket'}
    _ept_urows = ''
    for _x in _ept_u['prices']:
        if _x['n'] not in _EPT_USJ:
            _en_todo.append(f'樂園門票：USJ 票種「{_x["n"]}」沒有英文')
            continue
        _ept_urows += f'<tr><td><b>{html.escape(_EPT_USJ[_x["n"]])}</b></td><td>From ¥{_x["from"]:,}</td></tr>'
    _ept_usj_note = ("USJ also uses variable pricing, but its daily prices sit behind a queue system (queue-it) and the ticket pages are a Japanese "
                     "JavaScript interface, so this page can't get each day's price; it lists only the starting prices shown on the official site. "
                     "There's also a limited-time Holiday Kids Free Pass (ホリデー・キッズフリー・パス) for visits from Nov 13 to Dec 30, 2026: "
                     'each adult can bring one child free, adults from ¥8,400.')

    # ---- 快速通關 ----
    _ept_px = PT.get('express') or {}
    _ept_px_html = ''
    if _ept_px:
        _ept_dpa = EN_PAGES.get('/japan-disney-dpa/')
        _ept_dpa_a = (f'<a href="{U(_ept_dpa)}">Disney Premier Access</a>' if _ept_dpa else 'Disney Premier Access')
        _ept_pxu = _ept_px['usj']
        _ept_rules = [
            "Park entry is a separate ticket; the Express Pass doesn't include admission",
            "Numbers are limited, and the official site itself suggests deciding early",
            "No cancellations after purchase (except where the law says otherwise)",
            "Resale is prohibited, and resold passes can't be used in the park",
            "Your group should buy together; if you buy separately you may not get the same ride times",
        ]
        _ept_types = ['Super Nintendo World guaranteed entry (5 attractions)', 'shorter waits on popular rides', 'family bundles', 'a 3-hour guided tour']
        if len(_ept_pxu['rules']) != len(_ept_rules) or len(_ept_pxu['types']) != len(_ept_types):
            _en_todo.append('樂園門票：USJ 快速通關的 rules／types 條數和英文對不上')
        _ept_kk_items = []
        for _it in _ept_px['channel']['items']:
            if str(_it['id']) == '18618':
                _ept_kk_items.append({'provider': 'kkday', 'id': _it['id'], 'url': f'https://www.kkday.com/en/product/{_it["id"]}',
                                      'name': 'Universal Studios Japan ticket with Express Pass', 'area': 'Osaka', 'note': ''})
            else:
                _en_todo.append(f'樂園門票：快速通關商品 {_it["id"]} 沒有英文')
        _ept_kk = adbox_tickets(
            _ept_kk_items, 'en_japan-park-ticket', 'USJ ticket and Express Pass bundles on KKday',
            "Plans differ by the number of Express attractions; these are KKday's prices, not the park's own.",
            "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)
        _ept_px_html = (
          '<h2>How much is an Express Pass?</h2>'
          f'<p class="lede">The official Tokyo Disney site lists a price for each {_ept_dpa_a} attraction or show. '
          "USJ's official site has no public price list, so this section covers the rules that are published; for USJ prices you have to look at what sellers offer.</p>"
          '<div class="tw"><table><thead><tr><th>　</th><th>Tokyo Disney</th><th>USJ</th></tr></thead><tbody>'
          '<tr><td><b>Name</b></td><td class="nm">Disney Premier Access</td><td class="nm">Universal Express Pass (エクスプレス・パス)</td></tr>'
          '<tr><td><b>Official price list</b></td><td class="nm">Yes, item by item</td><td class="nm lose">None published</td></tr>'
          '<tr><td><b>Details</b></td>'
          '<td class="nm">The official Premier Access page (in Japanese and Chinese) lists the price for each attraction and show, which varies; '
          'seasonal shows have set periods. You can only buy it once inside the park, and it can sell out.</td>'
          '<td class="nm">The ticket page shows what you can buy and the prices only after you choose a date and number of tickets, behind a queue system. '
          "It's variable like the 1-day ticket, but the public pages don't even give a starting price.</td></tr>"
          '<tr><td><b>Where to buy</b></td><td class="nm">In the official Tokyo Disney Resort app, after you enter the park</td>'
          '<td class="nm">USJ WEB Ticket Store (in Japanese, behind a queue system)</td></tr>'
          '</tbody></table></div>'
          '<h3>Rules on the USJ official site</h3>'
          '<div class="tldr"><ul>' + ''.join(f'<li>{html.escape(x)}.</li>' for x in _ept_rules) + '</ul></div>'
          + f'<p class="disc">From the <a href="{html.escape(_ept_pxu["src"])}" target="_blank" rel="nofollow noopener" hreflang="ja">'
            f'USJ WEB Ticket Store Express Pass page</a> (in Japanese), checked on {PT["checked"]}. Types include '
          + ', '.join(html.escape(x) for x in _ept_types[:-1]) + ' and ' + html.escape(_ept_types[-1])
          + "; what you can buy depends on the date.</p>"
          + '<h3>What sellers offer</h3>'
          + "<p class=\"lede\">These are sellers' products, not sold by the park, and they bundle a park ticket with an Express Pass rather than selling the Express Pass alone.</p>"
          + _ept_kk
          + "<p class=\"disc\">This site hasn't compared these products with the park's official prices.</p>")

    # ---- 其他樂園 ----
    _ept_hp = EN_PAGES.get('/japan-harry-potter-tokyo/')
    _ept_pp = EN_PAGES.get('/japan-pokepark-kanto/')
    _ept_ot = PT.get('others') or {}
    _ept_ot_html = ''
    if _ept_ot:
        _EPT_OT = {
            '華納兄弟哈利波特影城 東京': {
                'name': 'Warner Bros. Studio Tour Tokyo – The Making of Harry Potter', 'place': 'Nerima, Tokyo (the former Toshimaen site)',
                'how': 'Book directly on the official site; variable prices', 'apply': '',
                'note': ('Prices change by date; the official site gives starting prices. There are also packages with a meal (adults from ¥14,000 and from ¥16,500) '
                         'and a limited-time dinner event (adults ¥58,000). Nerima residents have their own ticket for entry after 13:00 (adults ¥5,000), '
                         'which ordinary visitors can\'t use.'),
                'src_name': 'Official Studio Tour Tokyo ticket page', 'lang': 'in Japanese', 'src2_name': '', 'en': _ept_hp},
            'PokéPark KANTO': {
                'name': 'PokéPark KANTO', 'place': 'Inagi, Tokyo (inside Yomiuriland)',
                'how': 'By application (lottery), not first come, first served',
                'apply': ('Applications are taken three months ahead, from the 1st to the 12th of each month: for visits from May 1 to 31, for example, '
                          'you apply from Feb 1 to 12. Results come at the end of the month (only winners are told), and winners pay by the end of that month. '
                          'Since October 2026, applications open at 19:00 Japan time on the 1st (previously 20:00). If winners don\'t pay in time or cancel after paying, '
                          "and some applicants lost, the official site says there may be another draw; it isn't announced, and winners are told by email."),
                'note': ('Overseas visitors and residents of Japan buy through different channels. Overseas visitors use the official authorised ticket site in English '
                         '(run by JTRWeb LTD); residents of Japan use the lottery on the official site, which needs SMS verification with a Japanese mobile number. '
                         "There are three passes (Ace Trainer's Pass, Trainer's Pass and Town Pass), with prices that vary by visit date and show only once you pick a date. "
                         'Every pass includes entry to Yomiuriland.'),
                'src_name': 'PokéPark KANTO official ticket info', 'lang': 'in Chinese; the ticket site is in English',
                'src2_name': 'PokéPark KANTO overseas ticket site (in English)', 'en': _ept_pp},
        }
        _ept_ot_rows = ''
        for _x in _ept_ot['items']:
            _e = _EPT_OT.get(_x['name'])
            if not _e:
                _en_todo.append(f'樂園門票：其他樂園「{_x["name"]}」沒有英文')
                continue
            _pr = ''
            for _q in _x.get('prices') or []:
                _pr = (f'Adult ¥{_q["adult"]:,}{" and up" if _q.get("from") else ""}'
                       f'{_ept_sm}teen ¥{_q["mid"]:,}, child ¥{_q["child"]:,}</small>')
            if not _pr:
                _pr = '<span class="nm">Shown only after you choose a date</span>'
            _ept_ot_rows += (
              f'<tr><td><b>{html.escape(_e["name"])}</b>{_ept_sm}{html.escape(_x["jp"])}<br>{html.escape(_e["place"])}</small>'
              + (f'{_ept_sm}<a href="{U(_e["en"])}">Our guide</a></small>' if _e['en'] else '') + '</td>'
              f'<td class="nm"><b>{html.escape(_e["how"])}</b>'
              + (f'{_ept_sm}{html.escape(_e["apply"])}</small>' if _x.get('apply') and _e['apply'] else '')
              + f'</td><td class="nm">{_pr}</td>'
                f'<td class="nm">{html.escape(_e["note"])}'
                f'{_ept_sm}Source: <a href="{html.escape(_x["src"])}" target="_blank" rel="nofollow noopener">'
                f'{html.escape(_e["src_name"])}</a> ({html.escape(_e["lang"])})'
              + (f'; <a href="{html.escape(_x["src2"])}" target="_blank" rel="nofollow noopener">{html.escape(_e["src2_name"])}</a>'
                 if _x.get('src2') and _e['src2_name'] else '')
              + '</small></td></tr>')
        _ept_ot_html = (
          '<h2>Harry Potter Studio Tour and PokéPark KANTO</h2>'
          '<p class="lede">Two newer parks besides Disney and USJ. They are bought in completely different ways, and PokéPark KANTO in particular '
          "isn't something you can simply buy when you want to.</p>"
          '<div class="tw"><table><thead><tr><th>Park</th><th>How to buy</th><th>Price</th><th>Notes and sources</th></tr></thead><tbody>'
          + _ept_ot_rows + '</tbody></table></div>'
          + '<div class="tldr"><ul>'
            '<li><b>For PokéPark KANTO, ask first whether you can get a ticket, then whether it is cheap.</b> '
            "It's by application three months ahead, from the 1st to the 12th of each month, with results at the end of the month. "
            "If your trip is already fixed when you find out you didn't win, there's no fallback; this is the only official route.</li>"
            "<li><b>Overseas visitors shouldn't use the Japanese official site.</b> The route for residents needs SMS verification with a Japanese mobile number, "
            'which visitors from abroad can\'t pass. There is a separate official English ticket site for overseas visitors.</li>'
            '<li><b>The Harry Potter Studio Tour can be bought normally.</b> Book on the official site at variable prices; '
            'as with Disney, check the price calendar early to pick a cheaper day.</li>'
            '</ul></div>')

    _ept_faq = [
      ('Which day is cheapest for Tokyo Disney tickets?',
       f'Over the {len(_pt_days)} days in this data, the lowest price is ¥{_pt_lo:,}, on {_ept_dlist(_pt_lodays)}; '
       f'the highest is ¥{_pt_hi:,}. The same 1-Day Passport varies by ¥{_pt_hi - _pt_lo:,}.'),
      ('How much more are weekends than weekdays?',
       f'Weekdays average ¥{round(statistics.mean(_pt_wkday)):,} and weekends ¥{round(statistics.mean(_pt_wkend)):,}, a difference of ¥{_pt_gap:,}. '
       'Saturday is usually the most expensive day of the week, more than Sunday.'),
      ('How far ahead can I buy?',
       'The official site says tickets for the date two months ahead go on sale every day from 14:00, so you can only buy about two months ahead, '
       "not six months. The calendar shows prices further out than you can buy; the official site says you can see prices for dates not yet on sale, "
       "but you can't buy them yet. This page is not a full-year forecast."),
      ('Is it cheaper to buy from an agent such as KKday?',
       "It depends on the date. The official price changes by day, while agents mostly charge a fixed price, so on peak days an agent may be cheaper "
       'and on quiet days the official site may be. The two parks treat agents differently: USJ\'s official site lists KKday among its authorised travel agencies; '
       "Tokyo Disney has no public list. Its official site only says 'some travel agencies and convenience stores also sell tickets', and another page says "
       'tickets from unofficial sellers may be judged invalid, with no entry and no refund.'),
      ('How do I buy tickets for the Harry Potter Studio Tour and PokéPark KANTO?',
       'In completely different ways. The Harry Potter Studio Tour (Nerima) is booked directly on the official site at variable prices, standard adult tickets from ¥6,600. '
       'PokéPark KANTO (inside Yomiuriland) is by application: three months ahead, from the 1st to the 12th of each month, with winners told at the end of the month. '
       'Overseas visitors use the official authorised English ticket site; the route for residents of Japan needs SMS verification with a Japanese mobile number, '
       "which visitors from abroad can't pass."),
      ('How much is an Express Pass?',
       'The official Disney Premier Access page lists a price for each attraction and show; you can only buy it in the official app or at sales points after you enter. '
       "USJ's Express Pass has no public price list; you see what you can buy and the prices only after choosing a date. "
       "Sellers offer 'park ticket + Express Pass' bundles, but those are the sellers' prices, not the park's."),
      ('What do I need to buy on the official sites?',
       'Tokyo Disney\'s online ticket site is in English only; you register a MyDisney Account first, can buy up to 10 tickets at a time, '
       "and can't cancel or get a refund for personal reasons. USJ's official site has a queue system first, and the ticket pages are in Japanese."),
    ]
    _ept_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ept_faq]},
                         ensure_ascii=False)

    write('en/japan-park-ticket/index.html',
      en_head(f'Japan Theme Park Tickets: {len(_pt_days)} Days of Tokyo Disney Prices, USJ, Harry Potter Studio Tour and PokéPark KANTO',
              f'Tokyo Disney\'s 1-Day Passport has variable prices. {len(_pt_days)} days of official prices side by side: lowest ¥{_pt_lo:,}, '
              f'highest ¥{_pt_hi:,}, weekdays vs weekends ¥{_pt_gap:,} apart. Plus how to buy USJ, Harry Potter Studio Tour and PokéPark KANTO tickets, '
              'and what Express Passes cost.',
              '/japan-park-ticket/', '<script type="application/ld+json">' + _ept_ld + '</script>')
      + en_topnav('/japan-park-ticket/')
      + '<h1>Japan theme park tickets: which days are cheaper?</h1>'
      + "<p class=\"lede\">Tokyo Disney's 1-Day Passport uses variable pricing, so the same ticket costs very different amounts on different days. "
        'This page lays out the official price for every day, so you can see the pattern before choosing when to go.</p>'
      + f'<div class="today"><div class="tday">Prices from the <a href="{html.escape(PT["src"])}" target="_blank" rel="nofollow noopener">'
        f'Tokyo Disney Resort official ticket page</a> (Chinese version), checked on {PT["checked"]}</div>'
        f'<div class="tans">Over {len(_pt_days)} days: lowest <b>¥{_pt_lo:,}</b>, highest <b>¥{_pt_hi:,}</b></div>'
        f'<div class="tsub">A difference of ¥{_pt_hi - _pt_lo:,}. The lowest price falls on {_ept_dlist(_pt_lodays, 4)}.</div>'
        '<div class="tbuf">The official site says tickets go on sale every day from 14:00 for the same date <b>two months later</b>, '
        "so you can only buy about two months ahead. The calendar shows prices further out than that; you can see those prices, but they aren't on sale yet. "
        'This page is not a full-year forecast.</div></div>'
      + '<h2>Prices by month</h2>'
      + '<div class="tw"><table><thead><tr><th>Month</th><th>Days</th><th>Average</th><th>Lowest</th><th>Highest</th></tr></thead><tbody>'
      + _ept_mrows + '</tbody></table></div>'
      + '<p class="disc">Averages only cover months with a full month of data; the first and last months are incomplete and would skew the figure.</p>'
      + '<h2>Which day of the week is cheaper</h2>'
      + f'<p class="lede">Based only on the {len(_pt_full)} months with complete data.</p>'
      + '<div class="tw"><table><thead><tr><th>Day</th><th>Days</th><th>Average</th><th>Range</th></tr></thead><tbody>'
      + _ept_wrows + '</tbody></table></div>'
      + '<div class="tldr"><ul>'
        f'<li><b>Saturday is the most expensive.</b> On average ¥{_pt_gap:,} more than weekdays, and more than Sunday.</li>'
        '<li><b>Weekdays barely differ.</b> Monday to Friday average almost the same; the real gaps come from holidays and event periods, not the day of the week.</li>'
        f'<li><b>To save, avoid Saturdays and the end of the year.</b> The highest price, ¥{_pt_hi:,}, falls on {_ept_dlist(_pt_hidays, 5)}.</li>'
        '</ul></div>'
      + '<h2>USJ prices</h2>'
      + f'<p class="lede">{html.escape(_ept_usj_note)}</p>'
      + '<div class="tw"><table><thead><tr><th>Ticket</th><th>Official starting price</th></tr></thead><tbody>' + _ept_urows + '</tbody></table></div>'
      + f'<p class="disc">From the <a href="{html.escape(_ept_u["src"])}" target="_blank" rel="nofollow noopener" hreflang="ja">USJ WEB Ticket Store</a> '
        f'(in Japanese), checked on {PT["checked"]}.</p>'
      + '<h2>Official site or an agent</h2>'
      + '<div class="tw"><table><thead><tr><th>　</th><th>Tokyo Disney</th><th>USJ</th></tr></thead><tbody>'
        '<tr><td><b>Agents the park recognises</b></td>'
        "<td class=\"nm\">No public list. The official site only says 'some travel agencies and convenience stores also sell tickets', and another page says tickets "
        'from unofficial sellers, resale sites, auction sites or discount ticket shops <b>may be judged invalid</b>, with no entry and no refund.</td>'
        "<td class=\"nm win\">The official site's list of authorised travel agencies (on its Chinese pages) names KKday and Trip.com, among others.</td></tr>"
        '<tr><td><b>Buying on the official site</b></td>'
        "<td class=\"nm\">English only; register a MyDisney Account first, up to 10 tickets per purchase, no refunds for personal reasons.</td>"
        '<td class="nm">A queue system first, and the ticket pages are in Japanese.</td></tr>'
        '<tr><td><b>Pricing</b></td><td class="nm">Variable, published day by day</td>'
        '<td class="nm">Variable, but daily prices are only visible inside the ticket system</td></tr>'
        '</tbody></table></div>'
      + '<p class="disc">Tokyo Disney column: <a href="https://www.tokyodisneyresort.jp/tc/ticket/purchase.html" target="_blank" rel="nofollow noopener">'
        'how to buy online</a> (in Chinese) and <a href="https://www.tokyodisneyresort.jp/ticket_info/ticket_resale.html" target="_blank" rel="nofollow noopener">'
        'measures against ticket resale</a> (in Japanese). USJ column: '
        f'<a href="{html.escape(_ept_u["agency_src"])}" target="_blank" rel="nofollow noopener">authorised travel agencies</a> (in Chinese). '
        f'Checked on {PT["checked"]}.</p>'
      + _ept_ot_html
      + _ept_px_html
      + faq_visible(_ept_faq, 'FAQ')
      + f'<p class="disc">Prices are from each park\'s official site, checked on {PT["checked"]}; the official sites say prices may change without notice, '
        "so check the official page before you buy. This site doesn't sell tickets and has no connection with either park.</p>"
      + en_foot(bool(_ept_px)))
    pages.append(('/en/japan-park-ticket/', 0.6))
