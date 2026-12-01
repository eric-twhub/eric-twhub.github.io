# page: /tokyo/yakatabune/ | Yakatabune: Tokyo dinner cruises you can book for two | Shows and entertainment
# 東京屋形船英文版。資料同 yakatabune.json；英文翻譯放在這個檔，以中文的項目名稱／船宿名稱對應。
# _EYK_OF 是翻譯當時 yakatabune.json（不含 checked、kkday）的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _EYK_OF 換成建置印出的新雜湊。
# 12 月台場花火的倒數與剩下場次沿用中文頁算好的 _yk_fw、_yk_live，不另外算。
# KKday 版位：中文頁本來就有屋形船商品，英文頁改連 kkday.com/en/，英文名稱放在 _EYK_KK。
if 'YK' in globals():
    _EYK_OF = 'ade2c05a'

    def _eyk_lk(u, t):
        if '/en/' in u or '/english/' in u or '_e.html' in u:
            lang, note = 'en', ''
        elif '_t.html' in u:
            lang, note = 'zh', ' (in Chinese)'
        else:
            lang, note = 'ja', ' (in Japanese)'
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    _eyk_md = lambda s: f'{"Mon Tue Wed Thu Fri Sat Sun".split()[_yk_d(s).weekday()]}, {_en_md(s)}'

    # 中文項目名稱 → (英文名稱, 英文內文, src_t, src2_t)
    _EYK = {
     # basics
     '價格含吃喝': ('Food and drink are included',
        'The Tokyo Yakatabune Association gives a base price from ¥13,000 per person (tax included), the same for charters and shared boats, '
        'including tempura and other dishes plus all-you-can-drink. Tempura fried on board is the signature dish.',
        'Association guide', None),
     '繞 2～2.5 小時': ('About 2 to 2.5 hours',
        'A typical cruise lasts about 2 hours to 2 hours 30 minutes. Routes include Odaiba, Tokyo Skytree, Odaiba plus Skytree, '
        'and Maihama with Kasai Rinkai Park.', 'Association home page', 'Routes and piers'),
     '併船（乘合）2 人就能訂': ('Shared boats (noriai) from 2 people',
        "About 10 of the association's 33 operators run shared boats, from 2 people. They run on no fixed schedule, and charters come first: "
        "on days a boat is fully chartered, there's no shared boat. Departures are around 18:30 or 19:00 on weekdays and 17:30 to 18:00 on weekends; "
        'about 3 operators run daytime shared boats.', 'Association home page', None),
     '包船（貸切）人數': ('Charters (kashikiri): group size',
        "The association's guide says charters need at least 15 adults Monday to Thursday and 20 Friday to Sunday, up to 100, "
        "with a departure time of your choice between 11:00 and 20:00; the association's home page says 10 to 120 people instead, "
        'so go by what the operator tells you when you book. On a charter you can sing karaoke as you like.', 'Association guide', None),
     '小孩怎麼算': ('Children',
        'The association says elementary school children pay from about 50% of the adult price, junior high school age and older count as adults, '
        'and younger children are by arrangement. Operators differ: at Harumiya, for example, under-19s pay 80% of the food price.',
        'Association guide', 'Harumiya prices'),
     # fireworks
     '12 月每週六 19:00': ('Every Saturday in December, 19:00',
        'The association says that in December 2026 fireworks are planned every Saturday from 19:00 for about 10 minutes, and yakatabune charge '
        'their usual prices. Amitatsu says you watch for about 5 minutes at Odaiba. The two give different lengths; go by what happens on the day.',
        'Association fireworks page', 'Amitatsu shared boats'),
     'あみ達 花火併船': ('Amitatsu fireworks shared boats',
        'Shared boats on Dec 5, 12, 19 and 26 go to Odaiba for the fireworks: adults ¥14,800, ages 10 to 12 ¥11,300, ages 4 to 9 ¥9,300 (tax included). '
        "Dec 19 is the 'Music Fireworks' (ミュージック花火), set to music.", 'Amitatsu shared boats', None),
     '船清 12/26 花火特別併船': ('Funasei special fireworks boat, Dec 26',
        "Saturday, Dec 26: departs 17:30, fireworks from 19:00, no surcharge. This is Funasei's only Saturday shared boat in December; "
        'the other Saturdays are fully chartered.', 'Funasei notice', None),
     # seasons
     '賞櫻（お花見）': ('Cherry blossoms (ohanami, お花見)',
        'Every year from late March to early April there are daytime and evening boats. The association lists charters from ¥13,000 with at least '
        '20 adults. Miuraya adds 12:00 shared boats on weekends during the blossom season, and Amisei keeps its usual prices.',
        'Association cherry blossom page', None),
     '夏天的花火大會': ('Summer fireworks festivals',
        'For boats on fireworks festival days (the Sumida River, Koto City and Tokyo Bay fireworks, among others), the association lists '
        '¥33,000 to ¥100,000 per person, and charters also pay ¥50,000 to ¥100,000 for an entry flag and registration. Charters cancelled from '
        '4 months before cost 30%, and shared boats charge from the moment you book. The whole outing can run close to 6 hours, so it is not '
        'recommended for small children. On the day of the Sumida River fireworks open flames are banned at the venue, so no tempura is fried on board.',
        'Association fireworks page', None),
     # rules
     '上船要脫鞋': ('Shoes off on board',
        'The cabin has tatami floors, so you take your shoes off; some boats have chairs.', 'Association guide (English)', None),
     '航行中不能走出座敷': ('Stay in the cabin while the boat is moving',
        "Because of the risk of falling overboard, don't leave the seating area while the boat is moving. The roof deck is open only when the boat "
        'is stopped, and no eating or drinking on deck.', 'Association guide', None),
     '不能開車來': ("Don't come by car",
        "To prevent drink-driving, operators don't accept guests who drive there, unless a dedicated driver waits with the vehicle (buses, hired cars).",
        'Association guide', None),
     '只有天婦羅能打包': ('Only tempura can be taken away',
        'Apart from tempura, nothing (drinks, sashimi and so on) can be taken home.', 'Association guide', None),
     '公共碼頭可能另收費': ('Public piers may cost extra',
        "Boarding at the operator's own pier is free; boarding at a public pier may cost an extra pier fee of about ¥5,500 one way.",
        'Association home page', None),
     '不是無障礙': ('Not barrier-free',
        'The boats are narrow and not barrier-free. Some can take wheelchairs; ask when you book.', 'Association home page', None),
     '取消費很早就開始收': ('Cancellation fees start early',
        'Association rules: 10% from 30 days before, 30% from 29 to 15 days, 50% from 14 to 7 days, 70% from 6 to 2 days, and 100% the day before '
        "and on the day. Operators' rules differ slightly. If the operator cancels because of bad weather, you get a full refund (association English page).",
        'Association guide', 'Association cancellation policy (English)'),
     # foreign
     '組合可以代找船': ('The association can find a boat for you',
        "The association's website has English and Chinese pages, and overseas guests can ask the association to choose a boat, "
        "then pay by link once it's confirmed.", 'Association FAQ (English)', None),
     '晴海屋有繁中網站': ('Harumiya has sites in several languages',
        'Harumiya has English, Simplified Chinese, Traditional Chinese and Korean websites and can arrange crew who speak other languages. '
        'It can do vegetarian food, but not halal.', 'Harumiya (Traditional Chinese)', 'Harumiya FAQ (English)'),
     'あみ達 英文預約要等確認信': ('Amitatsu: wait for the confirmation email',
        "The English page uses a booking form, so the booking isn't instant; it's only confirmed once you get the confirmation email. "
        "Children's prices on the English page differ from the Japanese page; the Japanese page is what counts.", 'Amitatsu (English)', None),
    }
    # 船宿名稱 → 英文欄位
    _EYK_SH = {
     '晴海屋': {'en': 'Harumiya', 'where': 'Ryogoku pier (3 min walk from JR Ryogoku Station)', 'price': 'From ¥13,200',
              'time': 'About 2.5 hours', 'when': 'Weekdays 19:00; weekends and holidays lunch 11:30, dinner 18:00',
              'book': 'Online on the official site (English available)'},
     'あみ達': {'en': 'Amitatsu', 'where': 'Azumabashi (Asakusa) or Harumi, depending on the date', 'price': '¥13,800',
              'time': '2.5 to 3 hours', 'when': 'Set departure dates; bookings open 3 months ahead',
              'book': 'Online on the official site, paid by card; sails only with at least 15 people'},
     '三浦屋': {'en': 'Miuraya', 'where': 'Asakusabashi (2 min walk from the east exit of JR Asakusabashi Station)', 'price': '¥13,200',
              'time': 'About 2.5 hours', 'when': 'Fridays 19:00, Saturdays 18:00, Sundays and holidays 17:30',
              'book': "By the morning of the day; the official site doesn't mention paying online"},
     'あみ清': {'en': 'Amisei', 'where': 'Near Kaminarimon, Asakusa', 'price': '¥12,000 (¥13,000 with sashimi)',
              'time': 'Not stated officially', 'when': 'Sails only once 10 people have booked; if not full, you can book up to 3 hours ahead',
              'book': 'Online on the official site; pay by bank transfer or card a week ahead'},
     '船清': {'en': 'Funasei', 'where': 'Shinagawa (10 min walk from Keikyu Kita-Shinagawa Station)', 'price': '¥14,000 to ¥23,900 (depending on the boat)',
             'time': '2 hours 45 minutes',
             'when': 'No fixed schedule; released in batches about a month ahead depending on availability '
                     '(boats for February 2027 open around 15:00 on Dec 6)',
             'book': 'Official site'},
    }
    _EYK_FWNAME = {'台場彩虹花火': 'Odaiba Rainbow Fireworks'}
    _EYK_UNK = {'跨年夜和元旦看日出的特別航班：組合和晴海屋、あみ達、三浦屋、船清、あみ清 的官網都沒寫。':
                "Special boats for New Year's Eve or for the first sunrise on New Year's Day: neither the association nor the official sites of "
                'Harumiya, Amitatsu, Miuraya, Funasei and Amisei mention them.'}
    _EYK_NOTE = {'價格是大人一人含稅，含料理和喝到飽。': 'Prices are per adult, tax included, with food and all-you-can-drink.'}
    # KKday 商品 id → (英文名稱, 英文地區)；名稱依 KKday 英文站標題改寫
    _EYK_KK = {
     2890: ('Asakusa yakatabune with meal and drinks', 'Asakusa and Honjo, Tokyo'),
     589649: ('Tokyo Bay yakatabune dinner with sukiyaki and live shamisen', 'Etchujima pier, Tokyo'),
     135732: ('Edomae yakatabune Tokyo Bay cruise with monjayaki', 'Shinkiba pier, Tokyo'),
     569896: ('Private yakatabune charter, Tokyo Bay night cruise', 'Tokyo Bay'),
    }

    _eyk_src = {k: v for k, v in YK.items() if k not in ('checked', 'kkday')}
    _eyk_h = hashlib.sha1(json.dumps(_eyk_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eyk_h != _EYK_OF:
        _en_todo.append(f'屋形船：yakatabune.json 改過（新雜湊 {_eyk_h}），對照英文更新後改 _EYK_OF')

    def _eyk_list(xs):
        out = []
        for x in xs:
            e = _EYK.get(x['name'])
            if not e:
                _en_todo.append(f'屋形船：「{x["name"]}」沒有英文')
                continue
            w = ''
            if x.get('src'):
                w = _eyk_lk(x['src'], e[2] or 'Source') + (' · ' + _eyk_lk(x['src2'], e[3] or 'Source 2') if x.get('src2') else '')
                w = f'<div class="xw">{w}</div>'
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>{w}</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    _eyk_sh = []
    for s in YK['shared']:
        e = _EYK_SH.get(s['name'])
        if not e:
            _en_todo.append(f'屋形船：船宿「{s["name"]}」沒有英文')
            continue
        _eyk_sh.append((s, e))
    _eyk_tbl = ('<div class="tw"><table><thead><tr><th>Operator</th><th>Where you board</th><th>Adult price</th><th>Duration</th>'
                '<th>Departures</th><th>Booking</th></tr></thead><tbody>'
                + ''.join(f'<tr><td><a href="{html.escape(s["src"])}" target="_blank" rel="nofollow noopener" hreflang="ja">{html.escape(e["en"])}</a>'
                          f'<br><small>{html.escape(s["name"])}</small></td><td>{html.escape(e["where"])}</td><td>{html.escape(e["price"])}</td>'
                          f'<td>{html.escape(e["time"])}</td><td>{html.escape(e["when"])}</td><td>{html.escape(e["book"])}</td></tr>'
                          for s, e in _eyk_sh)
                + '</tbody></table></div>')
    _eyk_note = _EYK_NOTE.get(YK['shared_note'])
    if _eyk_note is None:
        _en_todo.append('屋形船：shared_note 沒有英文')
        _eyk_note = ''
    _eyk_unk = _EYK_UNK.get(YK['unknown'])
    if _eyk_unk is None:
        _en_todo.append('屋形船：unknown 沒有英文')

    _eyk_base = f'¥{YK["base_price"]:,}'
    _eyk_fwn = _EYK_FWNAME.get(YK['fireworks']['name'])
    if _eyk_fwn is None:
        _en_todo.append(f'屋形船：花火名稱「{YK["fireworks"]["name"]}」沒有英文')
        _eyk_fwn = 'December fireworks'
    if _yk_fw:
        _eyk_n = (_yk_d(_yk_fw[0]) - _yk_today).days
        _eyk_tday = _eyk_fwn
        _eyk_tans = f'Next: {_eyk_md(_yk_fw[0])}' + (', today' if _eyk_n == 0 else f', in {_eyk_n} day' + ('' if _eyk_n == 1 else 's'))
        _eyk_tsub = (f'{len(_yk_fw)} left: ' + '; '.join(_eyk_md(d) for d in _yk_fw)
                     + '. Fired over Odaiba from 19:00; from a yakatabune you watch from the water.')
    else:
        _eyk_tday = 'First time'
        _eyk_tans = f'Shared boats from 2 people, from {_eyk_base} per person'
        _eyk_tsub = 'Includes tempura and other dishes plus all-you-can-drink, cruising Tokyo Bay or the Sumida River for 2 to 2.5 hours.'

    _eyk_kk = []
    for it in YK.get('kkday') or []:
        e = _EYK_KK.get(it['id'])
        if not e:
            _en_todo.append(f'屋形船：KKday 商品 {it["id"]} 沒有英文名稱')
            continue
        _eyk_kk.append({'provider': 'kkday', 'id': it['id'], 'url': f'https://www.kkday.com/en/product/{it["id"]}',
                        'name': e[0], 'area': e[1], 'note': ''})

    _eyk_faq = [
        ('How much does a yakatabune cruise in Tokyo cost?',
         f'The Tokyo Yakatabune Association gives a base price from {_eyk_base} per person (tax included), including tempura and other dishes plus '
         "all-you-can-drink. Shared boats at individual operators are about ¥12,000 to ¥14,000 per adult, up to ¥23,900 for Funasei's higher-grade boats. "
         'Boats on fireworks festival days cost ¥33,000 to ¥100,000 per person.'),
        ('Can just two people take a yakatabune?',
         "Yes, on a shared boat (noriai, 乗合), from 2 people, sharing the boat with other guests. About 10 of the association's 33 operators run them; "
         "they don't sail every day, and not on days the boat is fully chartered."),
        ('How long is a yakatabune cruise?',
         'Usually 2 hours to 2 hours 30 minutes; shared boats list 2.5 to 3 hours depending on the operator. Most depart in the evening: '
         'around 18:30 or 19:00 on weekdays and 17:30 to 18:00 on weekends.'),
        ('Can I watch fireworks from a yakatabune in December?',
         f'The association says the {_eyk_fwn} are held every Saturday in December 2026 from 19:00; '
         + ('the remaining dates are ' + ', '.join(_eyk_md(d) for d in _yk_fw) + '. ' if _yk_fw else "this year's dates are over. ")
         + 'Amitatsu runs fireworks shared boats (adults ¥14,800), and Funasei has a special fireworks shared boat on Dec 26.'),
        ('Is there a cancellation fee?',
         'Under association rules, cancelling 30 days ahead costs 10%, and the day before or on the day 100%; operators differ slightly. '
         'Fireworks festival boats are stricter: charters cost 30% from 4 months before. If the operator cancels because of bad weather, you get a full refund.'),
        ('How do I book without speaking Japanese?',
         "The association's website has English and Chinese pages, and the association can choose a boat for you. Harumiya has an English site "
         "and takes online bookings for shared boats; Amitatsu's English page uses a form, so wait for the confirmation email."),
    ]
    _eyk_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _eyk_faq]},
                         ensure_ascii=False)
    write('en/tokyo/yakatabune/index.html',
      en_head(f'Yakatabune in Tokyo: Shared Dinner Cruises for Two, {len(_eyk_sh)} Operators Compared, from {_eyk_base} per Person'
              + (', Plus December Odaiba Fireworks' if _yk_fw else ''),
              f'Tokyo yakatabune (dinner cruises on the Sumida River and Tokyo Bay): from {_eyk_base} per person with tempura and all-you-can-drink, '
              f'{len(_eyk_sh)} operators with shared boats you can book for two, departure times, piers, December fireworks at Odaiba, '
              'cancellation fees and house rules. All from the association and operators\' official sites.',
              '/tokyo/yakatabune/', '<script type="application/ld+json">' + _eyk_ld + '</script>')
      + en_topnav('/tokyo/yakatabune/')
      + '<h1>Yakatabune in Tokyo: dinner cruises you can book for two</h1>'
      + '<p class="lede">A yakatabune (屋形船) is a traditional Japanese boat with a tatami-floored cabin. You eat freshly fried tempura and drink as much '
        'as you like while cruising Tokyo Bay or the Sumida River for the night views; a trip takes about 2 to 2.5 hours. They were mostly chartered '
        'for company parties, but some operators (funayado, 船宿) run shared boats (noriai, 乗合) you can book for just two people. '
        'Below are prices and rules from the Tokyo Yakatabune Association (屋形船東京都協同組合) and the operators\' official sites, '
        f'checked on {YK["checked"]}.</p>'
      + f'<div class="today"><div class="tday">{html.escape(_eyk_tday)}</div><div class="tans">{html.escape(_eyk_tans)}</div>'
        f'<div class="tsub">{html.escape(_eyk_tsub)}</div></div>'
      + '<div class="tldr"><ul>'
        f'<li><b>From {_eyk_base} per person.</b> Food and all-you-can-drink are included; nothing more to pay on board.</li>'
        '<li><b>Two people can join a shared boat.</b> A charter needs 15 to 20 people.</li>'
        "<li><b>Cancellation fees start early.</b> The association's rules charge 10% from 30 days before.</li>"
        '</ul></div>'
      + '<h2>What a yakatabune is like</h2>' + _eyk_list(YK['basics'])
      + '<h2>Shared boats you can book for two</h2>' + _eyk_tbl
      + f'<p class="disc">{html.escape(_eyk_note)} Click an operator\'s name for its official site (in Japanese).</p>'
      + (f'<h2>December: {html.escape(_eyk_fwn)}</h2>' + _eyk_list(_yk_live(YK['fireworks']['items'])) if _yk_fw else '')
      + '<h2>Cherry blossoms and fireworks festivals</h2>' + _eyk_list(YK['seasons'])
      + '<h2>Rules to know before you board</h2>' + _eyk_list(YK['rules'])
      + '<h2>Booking without Japanese</h2>' + _eyk_list(YK['foreign'])
      + (f"<h2>What official sources don't say</h2><p>{html.escape(_eyk_unk)}</p>" if _eyk_unk else '')
      + adbox_tickets(_eyk_kk, 'en_yakatabune', 'Yakatabune cruises', 'Shared boats and charters',
                      "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)
      + faq_visible(_eyk_faq, 'FAQ')
      + f'<p class="disc">Prices and rules are as on the official sites of the association and each operator, checked on {YK["checked"]}.</p>'
      + en_foot(bool(_eyk_kk)))
    pages.append(('/en/tokyo/yakatabune/', 0.6))
