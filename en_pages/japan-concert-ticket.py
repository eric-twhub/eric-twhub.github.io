# page: /japan-concert-ticket/ | Concert tickets: phone verification, lotteries and resale law | Shows and entertainment
# 演唱會英文版。資料同 concert.json；英文翻譯放在這個檔，以中文的 name（表格用列名）對應。
# _ECT_OF 是翻譯當時 concert.json（不含 checked、_說明）的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _ECT_OF 換成建置印出的新雜湊。
# 中文頁的「住在台灣的人」改寫成「不住在日本的人」；英文頁不放台灣相關的說法。
# concert.json 的 pay（台新 Richart 卡切哪個方案）是台灣發卡的內容，2026-12-02 使用者決定英文頁不放；雜湊已含 pay，改 pay 也會提醒，看過不用翻就只換雜湊。
if os.path.exists('concert.json'):
    _ECT = json.load(open('concert.json', encoding='utf-8'))
    _ECT_OF = '2e007b76'
    _ect_h = hashlib.sha1(json.dumps({k: v for k, v in _ECT.items() if k not in ('checked', '_說明')}, ensure_ascii=False,
                                     sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ect_h != _ECT_OF:
        _en_todo.append(f'演唱會：concert.json 改過（新雜湊 {_ect_h}），對照 _ECT 更新英文後改 _ECT_OF')

    _ECT_COLS = {'チケットぴあ': 'Ticket Pia (チケットぴあ)', 'ローチケ': 'Lawson Ticket (ローチケ)', 'イープラス（e+）': 'e+ (イープラス)'}
    # 表格：中文列名 → (英文列名, 三格英文)；「官方沒寫」照樣淡色
    _ECT_ROWS = {
        '要不要會員': ('Membership', [
            'Required to buy or apply, with your address registered',
            "Required for lotteries; most general sales don't need it",
            'Required (some sales use separate terms for non-members)']),
        '電話認證': ('Phone verification', [
            "Call a 050 verification number from your registered mobile; phones without a voice-call contract can't make the call",
            'Since Aug 27, 2024: you receive a call from an 03 number and hear the code by voice',
            'Enter your mobile number when registering, then call a verification number']),
        '海外門號能不能認證': ('Can an overseas number be verified?', ['Not stated', 'Not stated', 'Not stated']),
        '海外發行的信用卡': ('Cards issued outside Japan', [
            'Not stated (only card brands are listed)', "Says they 'may not be usable'", 'Not stated (says some cards may not work)']),
        '3D 驗證': ('3D Secure', ['Required (3D Secure 2.0)', 'Required (3D Secure 2.0)', 'Not stated']),
        '取票方式': ('Getting your tickets', [
            'Paper tickets at 7-Eleven or FamilyMart, or e-tickets (MOALA, tixeebox, チケプラ)',
            'E-tickets, Loppi machines at LAWSON / MINISTOP, or delivery by Japan Post',
            'Convenience store pickup, delivery, スマチケ (the e+ app) or QR tickets']),
    }
    _ECT_SRC = {
        'チケットぴあ 電話認證': 'Ticket Pia: phone verification', 'チケットぴあ 信用卡': 'Ticket Pia: credit cards',
        'ローチケ 認證方式變更公告': 'Lawson Ticket: verification change notice', 'ローチケ 付款方式': 'Lawson Ticket: payment',
        'イープラス 使用說明': 'e+: user guide',
    }
    # 清單：中文 name → (英文 name, 英文 text)
    _ECT_TX = {
        # overseas
        '看那場演出有沒有開「海外居住者受付」': ("Check whether the show has an overseas-resident sale (海外居住者受付)",
            "None of the three ticket sites' official guides mentions a permanent ticket site for overseas buyers. But some shows open a separate "
            'overseas sale. Ticket Pia sets up an English sales page for each such show, which says it takes credit cards only and tickets are '
            "collected at a 7-Eleven in Japan, not at the venue. e+'s overseas sale is only for 'overseas residents who can't register as e+ members', "
            'is first come first served rather than a lottery, and you collect tickets at any 7-Eleven in Japan with a 13-digit pickup number. '
            "Whether a show has one is announced by the organizer or on the artist's official site."),
        '粉絲俱樂部與經紀公司的公告': ('Fan club and agency announcements',
            'For example, the overseas ticket notice for HYBE artists on Weverse says tickets can only be collected at specified convenience '
            'stores in Japan. Rules differ, so go by the notice for that show.'),
        # lottery
        '抽選（先行抽選、プレオーダー）': ('Lotteries (先行抽選, pre-orders)',
            "Before the general sale, you apply within an application window, and if there are more applicants than tickets a lottery decides. "
            "It isn't first come first served. Results appear in each site's lottery or application history (抽選履歴, 申込み履歴)."),
        '什麼時候扣款': ("When you're charged",
            'Ticket Pia and Lawson Ticket both say that if you pay by credit card and win, you are charged between the end of the application '
            'window and the results announcement, so keep enough credit available before results come out. Ticket Pia says winning entries '
            "can't be changed or cancelled. e+ doesn't say when it charges."),
        '一般發售': ('General sale', 'Tickets left after the lottery, first come first served.'),
        '票面印會員姓名': ('Your name is printed on the ticket',
            "Ticket Pia says tickets won in a lottery carry the registered member's name. You can't apply more than once in the same lottery "
            'with the same email address, phone number or credit card.'),
        # apps
        'ローチケ電子票 App': ('Lawson Ticket e-ticket app',
            'It uses SMS verification, and your phone must be able to send a domestic Japanese SMS (it switched from international to domestic '
            "SMS in October 2024); if SMS doesn't work you can verify by calling instead. Lawson Ticket also says that once a ticket has been "
            "displayed, changing phones, reinstalling the app, or switching SIM card or eSIM means the ticket won't display again. "
            'Take care if you switch to a travel eSIM after arriving in Japan.'),
        'e+ スマチケ': ('e+ スマチケ (Smachike)',
            'To download tickets, you verify by calling from the phone whose number you registered when applying; if that number has changed, '
            "you can't download them. e+ says some overseas phones may not work with スマチケ depending on the model, and screenshots won't get you in."),
        'チケプラ': ('チケプラ (Tixplus)', 'You need a Plus member ID first, then you verify your mobile number by SMS.'),
        'ぴあ App 與分票給同行者': ('Ticket Pia app, and sharing tickets with companions',
            'Logging in to the app needs verification with your registered phone. Companions who receive shared tickets must also be Ticket Pia '
            'members with phone verification done. Collecting tickets with tixeebox needs a phone with an SMS contract.'),
        'AnyPASS（avex 系）': ('AnyPASS (avex artists)',
            'Needs a phone with SMS service and a voice-call contract; tickets are tied to the phone number registered when applying.'),
        # idcheck
        '入場會不會查證件': ('Will they check ID at the door?',
            "The law only asks organizers to 'make efforts' to confirm that the person entering is the buyer, and leaves the method to them, "
            'so it differs from show to show.'),
        '實例：要帶有照片的證件正本': ('Example: bring an original photo ID',
            "The e+ application page for Tatsuro Yamashita's 2026 concerts, for example, lists valid IDs that include a passport. You must bring "
            "an original that is still valid; copies and photos aren't accepted. If your ID doesn't match, you can't get in, and neither the "
            'ticket price nor the fees are refunded.'),
        '臉部辨識入場': ('Face-recognition entry',
            'e+ has a service where you register a face photo in advance and are matched at the door, but not every sale uses it. '
            'チケプラ also has face-recognition entry done on your phone, used by some tours in 2026.'),
        # law
        '不正轉售是犯罪': ('Unauthorized resale is a crime',
            "Japan's Ticket Resale Prohibition Act (チケット不正転売禁止法) took effect on June 14, 2019. Reselling tickets as a business above "
            "face value without the organizer's consent is unauthorized resale, and buying tickets in order to resell them is banned too. "
            "Penalties are up to 1 year's imprisonment, a fine of up to ¥1 million, or both. It applies only to events held in Japan."),
        '個人也算': ('Individuals count too',
            "The Japanese government's public relations site says it covers not only businesses: an individual who intends to resell repeatedly "
            'above face value is also reselling without authorization.'),
        '轉賣來的票可能進不去': ('A resold ticket may not get you in',
            'If the organizer bans resale, a resold ticket can be declared invalid and you may be refused entry. The government site says '
            'passing on a ticket at face value through an official resale site is fine.'),
        '國民生活センター的提醒': ('Warning from the National Consumer Affairs Center',
            "Its warning of Oct 6, 2026: buy tickets from the organizer, an officially authorized ticket site, the fan club or the artist's official "
            'site. When you search for ticket sites, check whether a result is a resale broker, and read its terms, company address and contact details.'),
        # resale
        'ぴあ リセール': ('Ticket Pia Resale (ぴあ リセール)',
            'Official resale at the original price, first come first served, credit card only; buyers also need phone verification.'),
        'ローチケ リセール': ('Lawson Ticket Resale (ローチケ リセール)',
            'Only for some specified shows; tickets are listed for resale from the e-ticket app.'),
    }
    _ECT_KK = {'581944': ('Private transfers to concert and sports venues', 'Tokyo, Osaka, Nagoya, Fukuoka, Sapporo and more')}
    _ECT_JA = ('t.pia.jp', 'l-tike.com', 'eplus.jp', 'tixplus.jp', 'bunka.go.jp', 'e-gov.go.jp', 'gov-online.go.jp', 'kokusen.go.jp')

    def _ect_lk(u, t='Source'):
        _host = u.split('/')[2] if '//' in u else ''
        ja = any(_host == d or _host.endswith('.' + d) for d in _ECT_JA)
        return (f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener"{" hreflang=ja" if ja else ""}>{html.escape(t)}</a>'
                + (' (in Japanese)' if ja else ''))

    def _ect_list(xs, where):
        out = []
        for x in xs:
            e = _ECT_TX.get(x['name'])
            if not e:
                _en_todo.append(f'演唱會：{where}「{x["name"]}」沒有英文')
                continue
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>'
                       f'<div class="xw">{_ect_lk(x["src"])}' + (f' · {_ect_lk(x["src2"], "Source 2")}' if x.get('src2') else '')
                       + '</div></li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    _ect_v = _ECT['vendors']
    _ect_cell = lambda s: (f'<small style="color:var(--dim)">{html.escape(s)}</small>' if s == 'Not stated' else html.escape(s))
    _ect_trs = ''
    for _r, _cs in _ect_v['rows']:
        _e = _ECT_ROWS.get(_r)
        if not _e or len(_e[1]) != len(_cs):
            _en_todo.append(f'演唱會：售票網表格「{_r}」沒有英文')
            continue
        _ect_trs += f'<tr><td class="nm"><b>{html.escape(_e[0])}</b></td>' + ''.join(f'<td class="nm">{_ect_cell(c)}</td>' for c in _e[1]) + '</tr>'
    _ect_tab = ('<div class="tw"><table><tr><th></th>' + ''.join(f'<th>{html.escape(_ECT_COLS.get(c, c))}</th>' for c in _ect_v['cols']) + '</tr>'
                + _ect_trs + '</table></div>')
    _ect_nosay = sum(1 for r, cs in _ect_v['rows'] for c in cs if c == '官方沒寫')

    _ect_kk = []
    for _it in _ECT.get('kkday') or []:
        if _KK1 and str(_it['id']) in _KK1:
            continue
        _e = _ECT_KK.get(str(_it['id']))
        if not _e:
            _en_todo.append(f'演唱會：KKday 商品 {_it["id"]} 沒有英文名稱')
            continue
        _ect_kk.append({'provider': 'kkday', 'id': _it['id'], 'url': f'https://www.kkday.com/en/product/{_it["id"]}',
                        'name': _e[0], 'area': _e[1], 'note': ''})

    _ect_faq = [
        ('Can I buy concert tickets on Japanese ticket sites if I live abroad?',
         'Ticket Pia, Lawson Ticket and e+ all require you to register as a member and complete phone verification, and none of them says '
         "whether an overseas phone number can be verified. Ticket Pia says phones without a voice-call contract can't make the verification call, "
         "so a data-only travel eSIM won't work. Some shows open a separate overseas-resident sale that takes credit cards and has you collect "
         "tickets at a 7-Eleven in Japan; check the organizer's or artist's official announcement."),
        ('When am I charged if I win a ticket lottery?',
         'Ticket Pia and Lawson Ticket both say that with credit card payment you are charged between the end of the application window and the '
         "results announcement. Ticket Pia says you can't cancel after winning. e+ doesn't say when it charges."),
        ('Will they check my passport at the door?',
         "It's up to the organizer. The law only asks organizers to make efforts to confirm that the person entering is the buyer, and leaves the "
         'method to them. Shows that check list the accepted IDs on the application page; some include a passport, and you must bring the original. '
         "If your ID doesn't match, you can't get in and the ticket isn't refunded."),
        ('Is it illegal to buy from a ticket agent or a resale site?',
         "Japan's Ticket Resale Prohibition Act bans reselling tickets as a business above face value without the organizer's consent, and buying "
         'tickets in order to resell them; individuals who resell repeatedly count too. Penalties are up to 1 year\'s imprisonment or a fine of up '
         'to ¥1 million. If the organizer bans resale, a resold ticket may not get you in. Buying at face value through official resale '
         '(such as Ticket Pia Resale) is fine.'),
        ('Will my e-ticket disappear if I switch to a travel eSIM in Japan?',
         "Lawson Ticket says that once a ticket has been displayed, switching SIM card or eSIM means it won't display again. e+'s スマチケ "
         "verifies with the phone number you registered when applying, so if the number changes you can't download the ticket. "
         "Check that app's rules before you switch."),
    ]
    _ect_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ect_faq]},
                         ensure_ascii=False)
    write('en/japan-concert-ticket/index.html',
      en_head('Concert Tickets in Japan: Phone Verification, Lotteries, Overseas Sales, ID Checks and the Resale Law',
              'How concert tickets work in Japan for people who live abroad: membership and phone verification at Ticket Pia, Lawson Ticket and e+, '
              'overseas cards, overseas-resident sales, when lotteries charge you, e-ticket apps and eSIMs, passport checks at the door, '
              "and Japan's ticket resale law. All from the ticket sites' official guides and Japanese law.",
              '/japan-concert-ticket/', '<script type="application/ld+json">' + _ect_ld + '</script>')
      + en_topnav('/japan-concert-ticket/')
      + '<h1>Concert tickets in Japan: how to buy, and whether you need a Japanese phone number</h1>'
      + '<p class="lede">Most concert tickets in Japan are sold through three ticket sites, Ticket Pia (チケットぴあ), Lawson Ticket (ローチケ) '
        "and e+ (イープラス), or through fan clubs and artists' official sites. Popular shows hold a lottery first and then sell what's left "
        "first come first served. If you don't live in Japan, the usual sticking points are phone verification, credit cards and e-ticket apps. "
        f"Everything below is from the ticket sites' official guides and Japanese law, checked on {_ECT['checked']}; where they say nothing, "
        "this page says 'Not stated'.</p>"
      + '<div class="today"><div class="tday">Check this first</div>'
        "<div class=\"tans\">Does the show have an overseas-resident sale?</div>"
        f'<div class="tsub">All three ticket sites require phone verification, and {_ect_nosay} cells in the table below are not stated in their '
        'official guides, including whether an overseas number can be verified. Overseas sales take credit cards, have you collect tickets at a '
        "7-Eleven in Japan and don't need a Japanese number; whether a show has one is in the organizer's or artist's ticket announcement.</div></div>"
      + '<div class="tldr"><ul>'
        "<li><b>Phone verification:</b> all three sites require it. Ticket Pia says phones without a voice-call contract can't make the call, "
        "so a data-only travel eSIM won't do.</li>"
        "<li><b>E-tickets:</b> the Lawson Ticket app needs a phone that can send a domestic Japanese SMS, and a ticket won't display again "
        'if you switch SIM or eSIM after it has been shown.</li>'
        "<li><b>Don't buy resold tickets:</b> Japanese law bans reselling above face value, and a resold ticket may not get you in. "
        'Official resale at face value is the safe route.</li>'
        '</ul></div>'
      + '<h2>The three ticket sites compared</h2>' + _ect_tab
      + '<p class="disc">' + ', '.join(_ect_lk(u, _ECT_SRC.get(n, 'Source')) for n, u in _ect_v['srcs']) + '.</p>'
      + "<h2>Without a Japanese phone number: overseas-resident sales</h2>" + _ect_list(_ECT['overseas'], '海外受付')
      + "<h2>Lotteries, and when you're charged</h2>" + _ect_list(_ECT['lottery'], '抽選')
      + '<h2>E-ticket apps: phone and SIM limits</h2>' + _ect_list(_ECT['apps'], '電子票')
      + '<h2>Will they check ID at the door?</h2>' + _ect_list(_ECT['idcheck'], '證件')
      + '<h2>Ticket agents and resold tickets: what Japanese law says</h2>' + _ect_list(_ECT['law'], '法律')
      + "<h2>Can't go? Official resale</h2>" + _ect_list(_ECT['resale'], '轉售')
      + (adbox_tickets(_ect_kk, 'en_concert', 'Venue transfers you can book ahead',
                       "Handy when the crowds are big after the show or you'd miss the last train",
                       "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _ect_kk else '')
      + faq_visible(_ect_faq, 'FAQ')
      + f"<p class=\"disc\">Ticket rules as set by each ticket site and each show's announcement, checked on {_ECT['checked']}. "
        "This site doesn't sell tickets and doesn't buy them on anyone's behalf.</p>"
      + en_foot(bool(_ect_kk)))
    pages.append(('/en/japan-concert-ticket/', 0.6))
