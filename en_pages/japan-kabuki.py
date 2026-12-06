# page: /japan-kabuki/ | Kabuki-za: single-act seats, tickets and subtitles | Shows and entertainment
# 歌舞伎英文版。資料同 kabuki.json；英文翻譯放在這個檔，以中文的名稱對應。
# 注意：gen.py 的賽馬區塊也用 KB 這個變數名（keiba.json 會蓋掉 kabuki.json），所以這裡自己讀 kabuki.json，不用 KB。
# _EKB_OF 是翻譯當時 kabuki.json（不含 checked、_說明）的雜湊：中文改了會在建置時印「英文版待更新」。
# 演目、其他劇場、字幕項目對不上的那一項英文頁先不放；其他固定文字（一幕見席規定、購票方式）改了也要對照更新。
# 英文頁不放台幣換算。
if os.path.exists('kabuki.json'):
    _EKB = json.load(open('kabuki.json', encoding='utf-8'))
    _EKB_OF = '6fb86301'
    _ekb_h = hashlib.sha1(json.dumps({k: v for k, v in _EKB.items() if k not in ('checked', '_說明')}, ensure_ascii=False,
                                     sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ekb_h != _EKB_OF:
        _en_todo.append(f'歌舞伎：kabuki.json 改過（新雜湊 {_ekb_h}），對照英文（演目、一幕見席、購票、字幕、其他劇場）更新後改 _EKB_OF')

    # 中文公演名 → (英文名, 日文原名, 英文備註)
    _EKB_PROG = {
        '十二月大歌舞伎': ('December Grand Kabuki', '十二月大歌舞伎', ''),
        '壽 初春大歌舞伎': ('New Year Grand Kabuki', '壽 初春大歌舞伎',
                       'January 24 is Kimono Day. The box office starts selling on December 16.'),
    }
    _EKB_PART = {'第一部': 'Part 1', '第二部': 'Part 2', '第三部': 'Part 3',
                 '晝之部': 'Matinee', '夜之部': 'Evening'}
    _EKB_SEAT = {
        '特等席': 'Special seats (tokuto-seki)', '1 等席': '1st class', '2 等 A 席': '2nd class A', '2 等 B 席': '2nd class B',
        '2 等 C 席': '2nd class C', '3 階 A 席': '3rd floor A', '3 階 B 席': '3rd floor B',
        '1 樓桟敷席': '1st-floor box seats (sajiki-seki, 桟敷席)',
    }
    # 其他劇場：中文 name → (英文名, 城市, 時間, 票價, 備註)
    _EKB_VEN = {
        '京都南座 吉例顔見世興行': ('Kaomise at Minamiza, Kyoto (吉例顔見世興行)', 'Kyoto',
            'Matinee 10:30, evening 16:00; no shows on Dec 9 and Dec 17', '¥6,000 (4th class) to ¥28,000 (special seats)',
            'The once-a-year kaomise, with actors from both east and west Japan on one stage. English subtitles are for the evening '
            'shows only. The matinees on Dec 12, 19 and 20 and the evening show on Dec 18 are sold out as private bookings.'),
        '新橋演舞場 初春大歌舞伎': ('New Year Grand Kabuki at Shinbashi Enbujo (新橋演舞場)', 'Tokyo',
            'Matinee 11:00, evening 16:00; no shows on Jan 7, 14 and 21', '¥3,000 (3rd floor B) to ¥16,000 (1st class)',
            'On sale from Nov 25. The multilingual ticketing site says this run has no English support.'),
        '淺草公會堂 新春淺草歌舞伎': ('New Year Asakusa Kabuki at Asakusa Kokaido (淺草公會堂)', 'Tokyo',
            'Part 1 11:00, Part 2 15:00', '¥3,500 (3rd class) to ¥10,000 (1st class) on the multilingual ticketing site',
            'Already on sale.'),
        '國立劇場 初春歌舞伎（在新國立劇場中劇場）': ("National Theatre New Year Kabuki (at the New National Theatre's Playhouse)", 'Tokyo',
            'Starts 12:00, ends about 16:30; no show on Jan 15', '¥4,000 (3rd class) to ¥20,000 (seats facing the hanamichi)',
            "The National Theatre's own building is closed for rebuilding, so its productions are staged at other theatres. "
            'The program is the full-length play 鬼一法眼三略巻 (Kiichi Hogen Sanryaku no Maki). On sale Dec 13 at 10:00; '
            'the program booklet is in Japanese and English.'),
        '大阪新歌舞伎座 壽 初春歌舞伎特別公演': ('New Year Kabuki special at Shin Kabukiza, Osaka (新歌舞伎座)', 'Osaka',
            'Matinee 11:00, evening 16:30; no show on Jan 15', '¥5,000 (3rd class) to ¥18,000 (special seats)',
            'Already on sale. People aged 30 and under get half price on 1st to 3rd class seats (limited number, advance sales). '
            'This is Shin Kabukiza in Uehommachi, not Osaka Shochikuza in Dotonbori '
            '(closed since May 27, 2026).'),
    }
    # 字幕與導覽：中文 name → (英文名, 英文說明)
    _EKB_AID = {
        '字幕機（英文、簡體中文）': ('Subtitle device (English, Simplified Chinese)',
            'A tablet shows subtitles in time with the stage. ¥1,500 for regular seats and ¥1,000 for single-act seats '
            '(rented on the 4th floor), cash only. The Chinese is Simplified only, and Shochiku notes that it is translated with an AI tool. '
            'Very short acts may have no subtitles.'),
        '語音導覽（イヤホンガイド）': ('Audio guide (イヤホンガイド, "Earphone Guide")',
            'Commentary in Japanese only. Regular seats: ¥700 if booked ahead (plus a 2% fee), ¥800 on the day; single-act seats ¥500.'),
        '節目單的英文大綱': ('English synopsis in the program',
            'The program booklet on sale (sujigaki, 筋書) has a detailed English synopsis at the back.'),
    }
    # KKday 商品：id → (英文名, 地區)
    _EKB_KK = {
        '930135': ('Kabuki workshop with a kabuki actor', 'Ginza, Tokyo'),
        '161962': ('Kabuki costume experience at Kabuki-za', 'Ginza, Tokyo'),
    }

    _EKB_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    _ekb_today = datetime.date.fromisoformat(TODAY)
    _ekb_mdw = lambda s: f'{_en_md(s)} ({_EKB_WD[datetime.date.fromisoformat(s).weekday()]})'
    _ekb_and = lambda xs: xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]
    _ekb_live = lambda x: not x.get('until') or TODAY <= x['until']
    _ekb_days = lambda n: '1 day' if n == 1 else f'{n} days'

    def _ekb_lk(u, t='Source'):
        en = 'kabukiweb.net' in u or '/en/' in u
        return (f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{"en" if en else "ja"}">{html.escape(t)}</a>'
                + ('' if en else ' (in Japanese)'))

    def _ekb_end(e):
        m = re.match(r'約\s*(\d{1,2}:\d{2})$', e or '')
        return f'ends about {m.group(1)}' if m else ''

    # 演目：英文對不上的那一檔不放
    _ekb_progs = []
    for _p in sorted([p for p in _EKB['programs'] if _ekb_live(p)], key=lambda p: p['from']):
        _e = _EKB_PROG.get(_p['name'])
        _miss = [pt['part'] for pt in _p['parts'] if pt['part'] not in _EKB_PART] + [c for c, _ in _p['price'] if c not in _EKB_SEAT]
        if not _e or _miss:
            _en_todo.append(f'歌舞伎：公演「{_p["name"]}」沒有英文' + (f'（缺 {"、".join(_miss)}）' if _miss else ''))
            continue
        _ekb_progs.append((_p, _e))
    _ekb_now = next(((p, e) for p, e in _ekb_progs if p['from'] <= TODAY), None)
    _ekb_next_sale = next(((p, e) for p, e in sorted(_ekb_progs, key=lambda x: x[0]['sale']) if p['sale'] >= TODAY), None)

    _ekb_ans = []
    if _ekb_now:
        _ekb_ans.append(f'Now playing: <b>{html.escape(_ekb_now[1][0])}</b> (until {_en_md(_ekb_now[0]["until"])})')
    elif _ekb_progs:
        _ekb_ans.append(f'Next: <b>{html.escape(_ekb_progs[0][1][0])}</b>, from {_en_md(_ekb_progs[0][0]["from"])}')
    if _ekb_next_sale:
        _left = (datetime.date.fromisoformat(_ekb_next_sale[0]['sale']) - _ekb_today).days
        _ekb_ans.append(f'{html.escape(_ekb_next_sale[1][0])} goes on sale {_ekb_mdw(_ekb_next_sale[0]["sale"])} at 10:00'
                        + (', today' if _left == 0 else f', in {_ekb_days(_left)}'))

    _ekb_rows = ''
    for _p, _e in _ekb_progs:
        _ekb_rows += (f'<h3>{html.escape(_e[0])} ({html.escape(_e[1])}): {_en_md(_p["from"])} to {_en_md(_p["until"])}</h3>'
                      f'<p class="lede">No shows on {_ekb_and([_ekb_mdw(d) for d in _p["off"]])}. '
                      + (html.escape(_e[2]) + ' ' if _e[2] else '') + f'{_ekb_lk(_p["src"], "Official page")}</p>'
                      '<div class="tw"><table><tr><th>Part</th><th>Starts</th><th>Plays (Japanese titles)</th></tr>'
                      + ''.join(f'<tr><td class="nm"><b>{_EKB_PART[pt["part"]]}</b></td>'
                                f'<td class="nm">{pt["start"]}'
                                + (f'<br><small style="color:var(--dim)">{_ekb_end(pt["end"])}</small>' if _ekb_end(pt['end']) else '')
                                + '</td><td class="nm">'
                                + '<br>'.join(html.escape(a).replace('（新作）', ' (new play)') for a in pt['acts']) + '</td></tr>'
                                for pt in _p['parts'])
                      + '</table></div>')
    _ekb_ptab = ''
    if _ekb_progs:
        _ekb_cls = [c for c, _ in _ekb_progs[0][0]['price']]
        _ekb_ptab = ('<div class="tw"><table><tr><th>Seat class</th>'
                     + ''.join(f'<th>{html.escape(e[0])}</th>' for p, e in _ekb_progs) + '</tr>'
                     + ''.join('<tr><td class="nm"><b>' + html.escape(_EKB_SEAT[c]) + '</b></td>'
                               + ''.join(f'<td class="nm">¥{dict(p["price"]).get(c, 0):,}</td>' for p, e in _ekb_progs) + '</tr>'
                               for c in _ekb_cls)
                     + '<tr><td class="nm"><b>On sale</b></td>'
                     + ''.join(f'<td class="nm">{"On sale now" if p["sale"] < TODAY else _ekb_mdw(p["sale"]) + ", 10:00"}</td>'
                               for p, e in _ekb_progs)
                     + '</tr></table></div>')

    def _ekb_li(name, text, src, badge=''):
        return (f'<li><div class="xh"><span class="xn">{html.escape(name)}</span>{badge}</div>'
                f'<div class="xt">{html.escape(text)}</div><div class="xw">{_ekb_lk(src)}</div></li>')

    _ekb_venues = ''
    for _v in [v for v in _EKB['venues'] if _ekb_live(v)]:
        _e = _EKB_VEN.get(_v['name'])
        if not _e:
            _en_todo.append(f'歌舞伎：其他劇場「{_v["name"]}」沒有英文')
            continue
        _ekb_venues += (f'<li><div class="xh"><span class="xn">{html.escape(_e[0])}</span>'
                        f'<span class="xbadge">{_e[1]} · {_en_md(_v["from"])} to {_en_md(_v["until"])}</span></div>'
                        f'<div class="xt">{html.escape(_e[4])}</div>'
                        f'<div class="xw"><b>Times</b> {html.escape(_e[2])} · <b>Prices</b> {html.escape(_e[3])}</div>'
                        f'<div class="xw">{_ekb_lk(_v["src"])}</div></li>')

    _ekb_aids = ''
    for _a in _EKB['aids']:
        _e = _EKB_AID.get(_a['name'])
        if not _e:
            _en_todo.append(f'歌舞伎：字幕導覽「{_a["name"]}」沒有英文')
            continue
        _ekb_aids += _ekb_li(_e[0], _e[1], _a['src'])

    _ekb_kk = []
    for _it in _EKB.get('kkday') or []:
        if not _ekb_live(_it) or (_KK1 and str(_it['id']) in _KK1):
            continue
        _e = _EKB_KK.get(str(_it['id']))
        if not _e:
            _en_todo.append(f'歌舞伎：KKday 商品 {_it["id"]} 沒有英文名稱')
            continue
        _ekb_kk.append({'provider': 'kkday', 'id': _it['id'], 'url': f'https://www.kkday.com/en/product/{_it["id"]}',
                        'name': _e[0], 'area': _e[1], 'note': ''})

    _ekb_mk = _EKB['makumi']
    _ekb_fu = _EKB['full']
    _ekb_fr = _EKB['free']
    _ekb_ks = _EKB['kabukiza']
    _ekb_gclose = (f', and closed from {_en_md(_ekb_fr["until_closed"][0])}, {_ekb_fr["until_closed"][0][:4]} to '
                   f'{_en_md(_ekb_fr["until_closed"][1])}, {_ekb_fr["until_closed"][1][:4]}'
                   if _ekb_fr.get('until_closed') and TODAY <= _ekb_fr['until_closed'][1] else '')
    _ekb_free_txt = ('An exhibition space you can visit without a show ticket; Shochiku says it is meant for people who have never seen kabuki '
                     f'and for overseas visitors. Free, 10:30 to 18:00, closed on irregular days{_ekb_gclose}. You go up by a dedicated elevator. '
                     'Next to it is a rooftop garden, and the Goemon staircase leads down to the 4th-floor corridor with models of past '
                     "Kabuki-za buildings. The official site doesn't say whether the rooftop garden charges or when it's open.")
    _ekb_prange = (f'Published prices for the current and upcoming programs run from ¥{min(x for p, e in _ekb_progs for _, x in p["price"]):,} '
                   f'to ¥{max(x for p, e in _ekb_progs for _, x in p["price"]):,}. ' if _ekb_progs else '')
    _ekb_mkprice = ("Shochiku's English page says ¥500 to ¥3,500 per act on the 4th floor, varying by month and by act; "
                    'in December it is actually ¥1,500 to ¥4,000 per act')

    _ekb_faq = [
        ('Can foreign visitors buy Kabuki-za tickets themselves?',
         "Yes. Shochiku runs a multilingual ticketing site for overseas visitors (English and Simplified Chinese) with no registration and no booking fee; "
         "you get in with a QR code. It only sells the tickets allocated to it, and sales for Kabuki-za stop the day before the show. "
         'You can also call the English line, +81-3-6745-0888 (10:00 to 17:00 Japan time).'),
        ('What are single-act seats and how do I buy them?',
         'They are cheap 4th-floor seats for just one act. About 70 are sold online from 12:00 noon the day before, until each act starts, '
         'only on the dedicated single-act site; credit card only with 3D Secure 2, plus ¥110 per ticket. About 20 more are sold on the day '
         'at the single-act window on the 1st floor, for cash or credit card.'),
        ('How much are single-act seats?', _ekb_mkprice + ". Each month's prices are published before the first day of the month."),
        ('Does Kabuki-za have English subtitles?',
         'Yes. You can rent a subtitle tablet in English or Simplified Chinese (Shochiku notes the Chinese is translated with an AI tool): '
         '¥1,500 for regular seats, ¥1,000 for single-act seats, cash only. The audio guide is in Japanese only.'),
    ]
    if _ekb_progs:
        _p, _e = _ekb_now or _ekb_progs[0]
        _ends = [pt for pt in _p['parts'] if _ekb_end(pt['end'])]
        _ekb_faq.append(('How long is a kabuki show?',
                         f'{_e[0]} is split into {len(_p["parts"])} parts, each with its own ticket. '
                         + ('; '.join(f'{_EKB_PART[pt["part"]]} starts at {pt["start"]} and {_ekb_end(pt["end"])}' for pt in _ends) + '. '
                            if _ends else
                            'Start times: ' + ', '.join(f'{_EKB_PART[pt["part"]]} {pt["start"]}' for pt in _p['parts'])
                            + "; end times aren't on the official site yet. ")
                         + 'To see just one act, buy a single-act seat.'))
    _ekb_faq.append(('Can I look inside Kabuki-za without a ticket?',
                     'You can visit the Kabukiza Gallery on the 5th floor: free, 10:30 to 18:00. Shochiku says it is meant for people who have '
                     f'never seen kabuki and for overseas visitors{_ekb_gclose.replace(", and closed", ". It is closed")}.'))
    _ekb_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ekb_faq]},
                         ensure_ascii=False)

    write('en/japan-kabuki/index.html',
      en_head('Kabuki-za Tickets: Single-Act Seats, Prices, English Subtitles and This Month\'s Program',
              'How to see kabuki at Kabuki-za in Ginza, Tokyo: single-act seats (online from noon the day before, or at the window on the day), '
              "full-part ticket prices and release dates, Shochiku's multilingual ticketing site, subtitle devices, current programs, "
              'and kabuki at other theatres. All from official Shochiku sources.',
              '/japan-kabuki/', '<script type="application/ld+json">' + _ekb_ld + '</script>')
      + en_topnav('/japan-kabuki/')
      + '<h1>Kabuki-za: single-act seats, tickets and subtitles</h1>'
      + '<p class="lede">Kabuki-za (歌舞伎座) in Ginza, Tokyo splits each day into two or three parts, and each part has its own ticket. '
        + _ekb_prange
        + 'If you only want a taste, you can buy a seat for a single act (hitomakumi-seki, 一幕見席). '
        f'Dates, prices and rules below are from official Shochiku sources, checked on {_EKB["checked"]}.</p>'
      + '<div class="today"><div class="tday">Kabuki-za, from Shochiku\'s official site</div>'
        f'<div class="tans">{"; ".join(_ekb_ans) or "The next program has not been announced yet"}</div>'
        '<div class="tsub">Just one act? Single-act seats are sold online from 12:00 noon the day before, '
        'and about 20 more at a 1st-floor window from 10:00 on the day.</div></div>'
      + '<div class="tldr"><ul>'
        '<li><b>One act is the cheapest way in.</b> Single-act seats are on the 4th floor, sold online from 12:00 noon the day before on a '
        'dedicated site, with a few more at the window on the day.</li>'
        "<li><b>Full-part tickets for overseas visitors:</b> use Shochiku's multilingual online ticketing. No registration and no booking fee, "
        'but Kabuki-za sales there stop the day before the show.</li>'
        '<li><b>Subtitles:</b> English and Simplified Chinese subtitle tablets, cash only.</li>'
        '</ul></div>'
      + ('<h2>Current and upcoming programs</h2>' + _ekb_rows
         + '<p class="disc">Each part is ticketed separately. Plays and times as listed on Shochiku\'s official site.</p>' if _ekb_progs else '')
      + '<h2>How to buy single-act seats</h2>'
      + '<p class="lede">On the 4th floor, entered through the dedicated single-act entrance on the left side of the theatre\'s front. '
        "You can't go to floors 1 to 3, and the 4th floor has no shops or restaurants, only drink vending machines. "
        f'Prices: {_ekb_mkprice} ({_ekb_lk(_ekb_mk["price_src"], "official English page")}).</p>'
      + '<div class="tw"><table><tr><th></th><th>Online</th><th>Window on the day</th></tr>'
        '<tr><td class="nm"><b>Seats</b></td><td class="nm">About 70</td><td class="nm">About 20</td></tr>'
        '<tr><td class="nm"><b>When</b></td><td class="nm">From 12:00 noon the day before, until each act starts</td>'
        '<td class="nm">On the day, 10:00 to 18:00 (may close earlier for some shows)</td></tr>'
        f'<tr><td class="nm"><b>Where</b></td><td class="nm"><a href="{html.escape(_ekb_mk["web"]["site_en"])}" target="_blank" rel="nofollow noopener">'
        'Single-act ticket site</a> (English version)</td><td class="nm">Single-act window on the 1st floor</td></tr>'
        f'<tr><td class="nm"><b>Payment</b></td><td class="nm">Credit card only (VISA, MASTER, JCB, AMEX), set up for 3D Secure 2; '
        f'plus ¥{_ekb_mk["web"]["fee"]} per ticket</td><td class="nm">Cash or credit card (no transit IC cards or QR payments)</td></tr>'
        f'<tr><td class="nm"><b>Tickets and seats</b></td><td class="nm">Up to {_ekb_mk["web"]["max"]} per person</td>'
        '<td class="nm">1 per person per act; you pick your seat at the window</td></tr>'
        '<tr><td class="nm"><b>Getting in</b></td><td class="nm">Show the QR code on your phone to 4th-floor staff, or print it</td>'
        '<td class="nm">Use the ticket from the window</td></tr>'
        '</table></div>'
      + "<p class=\"disc\">Online single-act tickets are sold only on this dedicated site: not through Ticket Web Shochiku, by phone, or at the B2 box office, "
        "and Ticket Web Shochiku accounts don't work there. Once bought, tickets can't be changed or refunded. "
        f'Rules: {_ekb_lk(_ekb_mk["src"], "Shochiku single-act guide")}, {_ekb_lk(_ekb_mk["news_src"], "October 2026 change notice")}.</p>'
      + '<ul class="lede">'
        '<li>Each act is a full changeover: after an act, go out to the 4th-floor lobby, then enter again with your ticket for the next act.</li>'
        '<li>To step out during an act, get a re-entry pass from staff and show it when you come back.</li>'
        '<li>The space around the seats is tight, so Shochiku asks you to use the coin lockers (¥200 large, ¥100 small).</li>'
        '<li>The 4th floor is farthest from the stage; you may not see part of the stage and the hanamichi walkway.</li>'
        '<li>Everyone aged 4 and over needs their own ticket.</li>'
        '<li>No photos, audio or video recording during the performance.</li>'
        '</ul>'
      + "<p class=\"lede\">Shochiku's English site also lists '2nd floor upgrade' single-act seats: 23 seats on the right side of the 2nd floor, "
        '¥4,000 to ¥15,000, sold online from 12:00 the day before, up to 6 per person, entered through the main entrance, and not available every day. '
        f"The Japanese site doesn't mention this seat type. ({_ekb_lk(_ekb_mk['upgrade']['src'], 'official English page')})</p>"
      + '<h2>How to buy tickets for a full part</h2>'
      + '<ul class="xl">'
        + _ekb_li('Shochiku multilingual online ticketing',
                  'English and Simplified Chinese interface, no registration and no booking fee; you get in with a QR code. It only sells the tickets '
                  "allocated to this site. Kabuki-za sales stop the day before the show, and 1st-floor box seats aren't sold online. "
                  'You can pick a ticket that includes a subtitle device (¥1,500 extra).', _ekb_fu['multi']['src'])
        + _ekb_li('English phone booking',
                  "+81-3-6745-0888, 10:00 to 17:00 Japan time, with English-speaking staff. Same-day tickets can't be booked by phone.", _ekb_fu['phone']['src'])
        + _ekb_li('Ticket Web Shochiku (チケットWeb松竹, in Japanese)',
                  'You need to register as a member first. Credit card only, open 24 hours, from 10:00 on the release day.', _ekb_fu['web']['src'])
        + _ekb_li('Box office on B2, and same-day tickets',
                  'The box office is in Kobikicho Hiroba on the second basement floor. If seats are left, you can buy at the window before the show '
                  'starts, and even after it has started.', _ekb_fu['door']['src'])
        + _ekb_li('Half price on the day if you are 30 or under',
                  'If you are 30 or under, every seat class is half price on the day when seats are still available.', _ekb_fu['u30']['src'])
      + '</ul>'
      + (('<h2>Ticket prices</h2>' + _ekb_ptab
          + '<p class="disc">Including tax. 1st-floor box seats aren\'t sold on the multilingual site. Everyone aged 4 and over needs a ticket.</p>')
         if _ekb_ptab else '')
      + '<h2>Subtitles and audio guide</h2>'
      + '<ul class="xl">' + _ekb_aids + '</ul>'
      + '<h2>Visiting without a ticket</h2>'
      + '<ul class="xl">' + _ekb_li('Kabukiza Gallery (5th floor)', _ekb_free_txt, _ekb_fr['src']) + '</ul>'
      + '<p class="lede">Getting there: directly connected to exit 3 of Higashi-Ginza Station (Tokyo Metro Hibiya Line, Toei Asakusa Line); '
        f'5 minutes\' walk from exit A7 of Ginza Station ({_ekb_lk(_ekb_ks["station_src"])}). Address: 4-12-15 Ginza, Chuo-ku, Tokyo.</p>'
      + (('<h2>Kabuki at other theatres</h2><ul class="xl">' + _ekb_venues + '</ul>') if _ekb_venues else '')
      + (adbox_tickets(_ekb_kk, 'en_kabuki', 'Kabuki experiences you can book ahead', 'These are not show tickets',
                       "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _ekb_kk else '')
      + faq_visible(_ekb_faq, 'FAQ')
      + f'<p class="disc">Programs, prices and ticket rules as on Shochiku\'s official sites, checked on {_EKB["checked"]}. '
        'Experience products are as described on KKday.</p>'
      + en_foot(bool(_ekb_kk)))
    pages.append(('/en/japan-kabuki/', 0.6))
