# page: /tokyo/teamlab/ | teamLab Planets vs Borderless: which one, prices and how to book | Tickets and attractions
# teamLab 兩館英文版。資料同 teamlab.json（_tlb 麻布台無界、_tlp 豊洲 Planets 沿用中文段）；英文翻譯放在這個檔。
# _ETL_OF 是翻譯當時 teamlab.json（不含 checked、klook）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 票種、改期例外、查不到的事項用中文對應英文，對不上的先不放。休館日從 json 的「月/日」解析，已經過的不列。
# 英文頁不放 Klook：中文頁的 Klook 按鈕與「官方把 KLOOK 列為正式通路」改寫成「官方頁另外點名一個合作平台」，只連兩館官方售票頁。
# 中文段沒有 KKday 商品，英文頁也沒有版位。官方頁網址是繁中版，照標語言。
if 'TL' in globals() and '_tlb' in globals():
    _ETL_OF = '8ce1b883'
    _etl_src = {k: v for k, v in TL.items() if k not in ('checked', 'klook')}
    _etl_h = hashlib.sha1(json.dumps(_etl_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _etl_h != _ETL_OF:
        _en_todo.append(f'teamLab：teamlab.json 改過（新雜湊 {_etl_h}），對照英文更新後改 _ETL_OF')

    _ETL_NAME = {'borderless': 'teamLab Borderless', 'planets': 'teamLab Planets TOKYO'}
    _ETL_AREA = {'borderless': 'Azabudai', 'planets': 'Toyosu'}

    def _etl_n(h):
        return f'{_ETL_NAME[h["slug"]]} ({_ETL_AREA[h["slug"]]})'

    def _etl_closed(h):
        """'10/20（二）、11/24（二）' → 還沒過的日期；年份照查證日推（月份比查證月早就算隔年）"""
        cy, cm = int(TL['checked'][:4]), int(TL['checked'][5:7])
        out = []
        for m, d in re.findall(r'(\d{1,2})/(\d{1,2})', h['closed']):
            m, d = int(m), int(d)
            dt = datetime.date(cy + (1 if m < cm else 0), m, d)
            if dt.isoformat() >= TODAY:
                out.append(f'{_EN_MON[m - 1]} {d}')
        return ', '.join(out) if out else 'None listed for the coming weeks; see the official page'

    _ETL = {
     'borderless': {
        'run': 'Since February 9, 2024; permanent, with no end date',
        'adult': f'¥{_tlb["tickets"][0]["yen"]:,} (dynamic pricing, varies by date)',
        'onsite': 'Yes, for ¥200 more',
        'channel': 'Its official ticket website, plus one partner platform the official page names',
        'change': 'Up to 3 times; at least 2 hours before your entry time (for the Flexible Pass, 2 hours before last entry)',
        'reentry': 'No re-entry',
        'station': 'Kamiyacho Station (Tokyo Metro Hibiya Line), 2 minutes via exit 5, connected underground',
        'addr': 'Azabudai Hills Garden Plaza B, B1, 1-2-4 Azabudai, Minato-ku, Tokyo',
        'access': ['Kamiyacho Station (Tokyo Metro Hibiya Line): connected underground, 2 minutes on foot via exit 5',
                   'Roppongi-itchome Station (Tokyo Metro Namboku Line): connected underground, 6 minutes on foot via exit 4'],
        'access_note': "The official page specifically says: don't go up to street level; follow the underground passage.",
        'quirks': [
            "There's deliberately no map. The official page says Borderless is a 'museum without a map' made of art without boundaries, "
            "and provides no map so that you feel the museum's concept with your body.",
            'There are two rest rooms for resting, but no nursing room.',
            'Photos and video are allowed, including posting on social media, but monopods, tripods and selfie sticks over 30 cm, and flash, are not.',
            "There's no dedicated parking. Use the Azabudai Hills P6 car park and take lift D to B1. If your online ticket comes with a parking discount, "
            'show your parking ticket at the information desk.',
        ],
        'tickets': {
            '成人（18 歲以上）': ('Adults (18 and over)', ''),
            '13～17 歲': ('Ages 13 to 17', ''),
            '兒童（4～12 歲）': ('Children (4 to 12)', ''),
            '3 歲以下': ('3 and under', ''),
            '身障折扣': ('Disability discount', 'For disability certificate holders and up to one companion; each person buys a ticket'),
            '彈性通行券（不限進場時間）': ('Flexible Pass (any entry time)', 'For a set date with no fixed entry time; last entry one hour before closing'),
        },
     },
     'planets': {
        'run': 'July 7, 2018 to the end of 2027',
        'adult': f'¥{_tlp["tickets"][0]["yen"]:,} (fixed)',
        'onsite': 'No tickets sold on site',
        'channel': 'Its official ticket website (run by DMM)',
        'change': "Up to 3 times, at least 2 hours before your entry time that day; only for e-tickets from the official ticket website",
        'reentry': "No re-entry after leaving, and no refunds once you've entered",
        'station': 'Shin-Toyosu Station (Yurikamome), 1 minute from the north exit',
        'addr': '6-1-16 Toyosu, Koto-ku, Tokyo',
        'access': ['Shin-Toyosu Station (Yurikamome): 1 minute on foot from the north exit',
                   'Shijo-mae Station (Yurikamome) and Toyosu Market: 5 minutes on foot',
                   'Toyosu Station (Tokyo Metro Yurakucho Line): 10 minutes on foot from exit 7'],
        'access_note': 'The official page warns that Toei buses from Tokyo Station, Ginza and Tsukiji towards Shin-Toyosu are very crowded, and suggests other public transport. '
                       "There's also a paid shuttle bus to and from Ginza (GINZA SIX), sold online.",
        'quirks': [
            "You go barefoot. The official page says to enter barefoot, taking off all shoes and socks first.",
            'Even adults may get wet up to the knee. The water works use sodium hypochlorite at a controlled concentration.',
            'Some floors are mirrors, so skirts or wide-leg trousers may show what\'s underneath. Free shorts are lent inside, sizes XS to 6L, returned when you leave.',
            "In sandals that don't hold your heel, or high heels, you can't experience some works; free shoes are lent.",
            'Free lockers are 23 cm wide, 34 cm deep and 37 cm high. Suitcases too big for them are kept, locked, in the stroller area.',
            'Children under 13 can\'t enter alone and must come with a guardian aged 18 or over; one guardian can bring up to 3.',
            "Pregnant visitors can't experience some works.",
            "In the work 'Drawing on the Water Surface Created by the Dance of Koi and People', people whose inside-leg height is under 40 cm can't take part on their own, "
            'but can if a guardian aged 18 or over carries them in a carrier or in their arms.',
        ],
        'pay_note': "Payment on the official ticket site depends on how you buy: as a DMM member, VISA, JCB, AMEX or Diners (no DMM points); as a guest, VISA, MASTER, JCB, AMEX, Diners, PayPay or UnionPay. "
                    'No instalments on credit or UnionPay cards; you pay in full.',
        'tickets': {
            '成人（18 歲以上）': ('Adults (18 and over)', ''),
            '國中生・高中生': ('Junior high and high school students', 'Show student ID and photo ID at entry'),
            '兒童（4～12 歲）': ('Children (4 to 12)', ''),
            '3 歲以下': ('3 and under', ''),
            '身障人士優惠票': ('Disability discount', ''),
            '尊享票 Premium Pass（不指定入場時間、優先入場）': ('Premium Pass (no set entry time, priority entry)', 'Ages 4 and up; same price for adults and children'),
        },
     },
    }
    _ETL_CHG_NO = {
     '一次購入多張票時只改其中部分': 'Changing only some of the tickets bought together',
     '分配後尚未全部收回的門票': "Tickets you've shared with others and haven't all taken back",
     '使用優惠券購買的門票': 'Tickets bought with a coupon',
     '想改到的日期時段已售罄': 'The date and time you want are sold out',
     '想改到的日期不在官方發售期間內': "The date you want isn't on sale yet on the official site",
    }
    _ETL_UNK = {
     '兩館的中文頁與日文頁有沒有內容不一致':
        ('Whether the official pages differ between languages',
         "This page is based on the official Traditional Chinese pages; they haven't been compared line by line with the Japanese versions."),
     '第三方平台（KKday、Klook、KKday 以外）的實際售價與官方價的差距':
        ("How third-party platforms' prices compare with the official price",
         "Platform prices change by date, and Borderless's adult price is itself dynamic, so comparing a single day would mislead."),
     '麻布台那一館延長到 22:00 的日期，10 月之後還有沒有':
        ('Which other dates Borderless stays open until 22:00',
         'The official page lists only some dates from October to December, with no rule, so other months can\'t be worked out.'),
    }
    _etl_hours = {'borderless': 'Opening hours 8:30–21:00; on some dates (listed day by day on the official page) it stays open until 22:00. Last entry one hour before closing.',
                  'planets': 'Opening hours 8:00–22:00; December 31 is 8:00–20:00. Last entry one hour before closing.'}

    def _etl_tk(h):
        tr = _ETL[h['slug']]['tickets']
        out = ''
        for t in h['tickets']:
            e = tr.get(t['who'])
            if not e:
                _en_todo.append(f'teamLab：{h["name"]} 票種「{t["who"]}」沒有英文')
                continue
            out += (f'<tr><td>{html.escape(e[0])}' + (f'{SMALL}{html.escape(e[1])}</small>' if e[1] else '') + '</td><td>'
                    + ('<b>Free</b>' if t['yen'] == 0 else f'<b>¥{t["yen"]:,}</b>')
                    + ('<b class="warn">  Dynamic</b>' if t.get('float') else '') + '</td></tr>')
        return out

    def _etl_li(xs):
        return '<ul>' + ''.join(f'<li>{html.escape(x)}</li>' for x in xs) + '</ul>'

    _etl_b, _etl_p = _ETL['borderless'], _ETL['planets']
    _etl_cmp = [
        ('Run', _etl_b['run'], _etl_p['run']),
        ('Adult ticket', _etl_b['adult'], _etl_p['adult']),
        ('Tickets on site?', _etl_b['onsite'], _etl_p['onsite']),
        ('Official sales channels', _etl_b['channel'], _etl_p['channel']),
        ('Date changes', _etl_b['change'], _etl_p['change']),
        ('Re-entry', _etl_b['reentry'], _etl_p['reentry']),
        ('Upcoming closed days', _etl_closed(_tlb), _etl_closed(_tlp)),
        ('Nearest station', _etl_b['station'], _etl_p['station']),
    ]
    _etl_rows = ''.join(
        f'<tr><td class="nm"><b>{html.escape(k)}</b></td>'
        f'<td data-l="Borderless (Azabudai)">{html.escape(a)}</td>'
        f'<td data-l="Planets (Toyosu)">{html.escape(b)}</td></tr>'
        for k, a, b in _etl_cmp)

    _etl_chg_no = []
    for x in _tlp['change_no']:
        e = _ETL_CHG_NO.get(x)
        if not e:
            _en_todo.append(f'teamLab：改期例外「{x}」沒有英文')
            continue
        _etl_chg_no.append(e)
    _etl_unk = ''
    for u in TL['unverified']:
        e = _ETL_UNK.get(u['what'])
        if not e:
            _en_todo.append(f'teamLab：查不到的事項「{u["what"][:20]}」沒有英文')
            continue
        _etl_unk += f'<li><b>{html.escape(e[0])}</b><br>{html.escape(e[1])}</li>'

    _etl_late_planets = ("The official page says that if you arrive later than your booked time, you can still enter during that day's opening hours, "
                         'but entry stops one hour before closing.')
    _etl_late_borderless = "Not found on the official page: its FAQ doesn't say what happens if you're late."
    _etl_late_so = ("Planets says outright that you can still get in when late, the opposite of what many people assume. Borderless doesn't say, "
                    "so don't assume the Planets rule applies there.")

    _etl_faq = [
     ("What's the difference between the two teamLab museums?",
      "teamLab Borderless in Azabudai is permanent; teamLab Planets in Toyosu officially runs until the end of 2027. "
      f"Pricing differs too: Borderless's adult ticket is dynamic and varies by date, while Planets is a fixed ¥{_tlp['tickets'][0]['yen']:,}. "
      'And on-site sales differ: Borderless sells tickets on site for ¥200 more, while Planets sells none on site.'),
     ('Can I get a refund on teamLab tickets?',
      "As a rule, neither museum gives refunds. But e-tickets bought on the official ticket websites can change date and time up to three times, "
      'at least 2 hours before the entry time. Tickets bought through travel agencies, convenience stores or other platforms are handled by whoever sold them, not by teamLab.'),
     ('Can I buy teamLab tickets on third-party platforms?',
      "The two museums say different things. Borderless's official page says official tickets are sold only on its official ticket website and one partner platform it names. "
      "Planets' official page groups tickets from other platforms (such as Ctrip and HIS GO) as 'other tickets', with a separate desk even for the parking discount. "
      'Wherever you buy, only official tickets can change date and time.'),
     ('What should I know before going to teamLab Planets?',
      "You go barefoot, taking off shoes and socks before you enter. Even adults may get wet up to the knee, so bring a change of clothes. "
      "Some floors are mirrors, so skirts or wide-leg trousers may show what's underneath; free shorts are lent inside, sizes XS to 6L. "
      "In sandals that don't hold your heel, or high heels, you can't experience some works; free shoes are lent."),
     ("Can I still get in if I'm late?", f"At Planets: {_etl_late_planets} At Borderless, the official FAQ doesn't say what happens if you're late. {_etl_late_so}"),
    ]
    _etl_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _etl_faq]},
                         ensure_ascii=False)

    _etl_buy = (
        f'<div class="card"><h3>{html.escape(_etl_n(_tlb))}</h3>'
        f'<a class="cta" href="{html.escape(_tlb["ticket_src"])}" target="_blank" rel="nofollow noopener" hreflang="zh-Hant">'
        '<span class="ci">🎟️</span><span class="ct"><b>Official Borderless page (in Traditional Chinese)</b>'
        '<s>Links to the official ticket website; tickets can be changed up to 3 times</s></span><span class="ca">→</span></a></div>'
        f'<div class="card"><h3>{html.escape(_etl_n(_tlp))}</h3>'
        f'<a class="cta" href="{html.escape(_tlp["ticket_src"])}" target="_blank" rel="nofollow noopener" hreflang="zh-Hant">'
        '<span class="ci">🎟️</span><span class="ct"><b>Official Planets ticket site (in Traditional Chinese)</b>'
        "<s>Run by DMM. No tickets on site, and only tickets bought here can change date</s></span><span class=\"ca\">→</span></a></div>"
        '<p class="disc">Both are official ticket pages; this site earns nothing from them.</p>')

    write('en/tokyo/teamlab/index.html',
      en_head('teamLab Tokyo Tickets: Planets (Toyosu) vs Borderless (Azabudai), Prices, Where to Book and Date Changes',
              'Tokyo has two teamLab museums with separate tickets and different rules, and the most common mistake is booking the wrong one. '
              'How their run, pricing, on-site sales, official sales channels and late arrival rules differ, from the official pages.',
              '/tokyo/teamlab/', '<script type="application/ld+json">' + _etl_ld + '</script>')
      + en_topnav('/tokyo/teamlab/')
      + '<h1>teamLab tickets in Tokyo: Planets or Borderless, and how to book</h1>'
      + '<p class="lede">Tokyo has two teamLab museums. The names are similar, the tickets are sold separately, the rules differ, '
        "and if you book the wrong one you can't get a refund. This page lists the differences that matter when you choose, "
        f'all from the official teamLab pages, checked on {TL["checked"]}.</p>'
      + f'<div class="today"><div class="tday">Checked on {TL["checked"]}</div>'
        '<div class="tans">teamLab Planets in Toyosu runs only until the end of 2027</div>'
        f'<div class="tsub">teamLab Borderless in Azabudai is permanent, with no end date on the official page; Planets officially runs from {html.escape(_etl_p["run"])}. '
        "If you want to see Planets, plan around that date.</div>"
        "<div class=\"tbuf\">Neither museum gives refunds. If you want the option to change dates, only e-tickets from the official ticket websites allow it.</div></div>"
      + '<h2>The two museums compared</h2>'
      + '<div class="tw cmpw"><table class="cmp2"><thead><tr><th></th>'
        f'<th>{html.escape(_etl_n(_tlb))}</th><th>{html.escape(_etl_n(_tlp))}</th>'
        '</tr></thead><tbody>' + _etl_rows + '</tbody></table></div>'
      + '<h2>Prices</h2>'
      + "<p class=\"lede\">The two museums name their tickets differently, so they're listed separately. "
        "Tickets marked Dynamic vary by date, as the official page says; the figure shown is the base price on the official page when checked.</p>"
      + f'<h3>{html.escape(_etl_n(_tlb))}</h3>'
      + '<div class="tw"><table class="wrapt"><thead><tr><th>Ticket</th><th>Price</th></tr></thead><tbody>'
      + _etl_tk(_tlb) + '</tbody></table></div>'
      + '<p class="lede">The official page says adult and disability discount tickets use dynamic pricing, so the amount varies by date, '
        'and that tickets bought on site cost ¥200 more than these prices.</p>'
      + f'<h3>{html.escape(_etl_n(_tlp))}</h3>'
      + '<div class="tw"><table class="wrapt"><thead><tr><th>Ticket</th><th>Price</th></tr></thead><tbody>'
      + _etl_tk(_tlp) + '</tbody></table></div>'
      + "<p class=\"lede\">The official page says tickets are not sold on site.</p>"
      + '<h2>Where to book: the two museums say different things</h2>'
      + "<p class=\"lede\">Borderless's official page says official tickets are sold only on its official ticket website and one partner platform it names. "
        "Planets' official ticket site is run by DMM (teamlabplanets.dmm.com), a different system from Borderless.</p>"
      + '<div class="tldr"><ul>'
        "<li><b>On weekdays, showing that day's ticket at LaLaport Toyosu gets you a 1-hour free parking voucher, but the desk depends on where you bought: "
        'official and convenience-store tickets at the 3F counter in LaLaport 1; tickets from Ctrip, HIS GO and other platforms at the 1F information center.</b></li>'
        "<li>The official page says date and time changes are only for e-tickets bought on teamLab Planets TOKYO's official ticket website. "
        "Tickets bought elsewhere can't be changed through teamLab.</li></ul></div>"
      + _etl_buy
      + '<h2>Date changes and refunds</h2>'
      + '<p class="lede">The rule is the same at both: no refunds as a rule, but e-tickets from the official ticket websites can change date and time up to three times. '
        "Planets also lists five cases where you can't change:</p>"
      + _etl_li(_etl_chg_no)
      + "<p class=\"lede\">Also, teamLab Planets TOKYO's official notes say tickets may not be resold, resold tickets can't be used for entry, "
        "and the museum takes no responsibility in that case. In other words, second-hand tickets get stopped at the door, and the museum won't help.</p>"
      + "<h2>If you're late: the two museums say different things</h2>"
      + '<div class="tldr"><ul>'
        f'<li><b>{_ETL_NAME["planets"]}</b>: {html.escape(_etl_late_planets)}</li>'
        f'<li><b>{_ETL_NAME["borderless"]}</b>: {html.escape(_etl_late_borderless)}</li>'
        f'<li>{html.escape(_etl_late_so)}</li></ul></div>'
      + '<h2>Planets in Toyosu has far more rules</h2>'
      + '<p class="lede">You go barefoot, walk through water and cross mirrored floors, so there are many more rules than at Borderless, '
        'and they affect what to wear on the day.</p>'
      + _etl_li(_etl_p['quirks'])
      + f'<p class="lede">{html.escape(_etl_p["pay_note"])}</p>'
      + "<h2>What's different about Borderless in Azabudai</h2>"
      + _etl_li(_etl_b['quirks'])
      + '<h2>Getting there</h2>'
      + f'<h3>{_ETL_NAME["borderless"]}</h3>'
      + f'<p class="lede">{html.escape(_etl_b["addr"])}. {html.escape(_etl_hours["borderless"])}</p>'
      + _etl_li(_etl_b['access'])
      + f'<p class="lede"><b>{html.escape(_etl_b["access_note"])}</b></p>'
      + f'<h3>{_ETL_NAME["planets"]}</h3>'
      + f'<p class="lede">{html.escape(_etl_p["addr"])}. {html.escape(_etl_hours["planets"])}</p>'
      + _etl_li(_etl_p['access'])
      + f'<p class="lede">{html.escape(_etl_p["access_note"])}</p>'
      + ("<h2>What this page couldn't confirm</h2><div class=\"tldr\"><ul>" + _etl_unk + '</ul></div>' if _etl_unk else '')
      + faq_visible(_etl_faq, 'FAQ')
      + f'<p class="disc">Checked on {TL["checked"]}. Prices, opening hours, closed days and rules are from the two museums\' official pages, '
        'which can change at any time; check the official pages and ticket sites before you go. This page doesn\'t sell tickets and has no affiliate links.</p>'
      + en_foot())
    pages.append(('/en/tokyo/teamlab/', 0.6))
