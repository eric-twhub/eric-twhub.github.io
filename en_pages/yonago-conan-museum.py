# page: /yonago/conan-museum/ | Gosho Aoyama Manga Factory (Conan museum): last days, tickets and access | Tickets and attractions
# 青山剛昌故鄉館英文版。資料同 gosho-museum.json；舊館開到哪天、提早閉館日、休館日沿用中文段算好的 _gmf_open／_gmf_left／_gmf_sp／_gmf_cl。
# _EGMF_OF 是翻譯當時 gosho-museum.json（不含 checked、avail、products.klook 與底線開頭的註記）的雜湊：中文改了會印「英文版待更新」，
# 改完英文後換成新雜湊。售票狀況（avail）與提早閉館原因以中文字串對應英文，對不上的只放狀態、不放說明。
# 英文頁不放虎航機票表、台灣航班接駁巴士、Klook、eSIM 與信用卡；KKday 只放中文段本來就有的 609140（英文商品頁）。
if 'GMF' in globals() and '_gmf_open' in globals():
    _EGMF_OF = '8dbf108a'
    _egmf_src = {k: v for k, v in GMF.items() if k not in ('checked', 'avail', 'products') and not k.startswith('_')}
    _egmf_src['products'] = {'kkday': GMF['products']['kkday']}
    _egmf_h = hashlib.sha1(json.dumps(_egmf_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _egmf_h != _EGMF_OF:
        _en_todo.append(f'青山剛昌故鄉館：gosho-museum.json 改過（新雜湊 {_egmf_h}），對照英文更新後改 _EGMF_OF')

    _egmf_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _egmf_md(d, wd=False, y=False):
        return ((f'{_egmf_wd[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}'
                + (f', {d.year}' if y else ''))

    def _egmf_li(label, text):
        return f'<li><b>{html.escape(label)}</b>: {html.escape(text)}' + ('' if text.endswith('.') else '.') + '</li>'

    def _egmf_lc(s):
        return s[0].lower() + s[1:]

    _egmf_name = 'Gosho Aoyama Manga Factory'
    _egmf_shop = 'Conan Tanteisha, the shop next to the museum (コナン探偵社 ふるさと館店)'
    _egmf_new = {
        'when': 'spring 2027',
        'where': ('On the empty lot next to Conan House Beika Shopping Street (コナンの家 米花商店街), about 8 minutes on foot '
                  'from Conan Station (JR Yura Station) along Conan-dori, so closer to the station than the old museum'),
        'unknown': "The opening date, prices and whether you'll need to book haven't been announced",
    }
    _egmf_closed_note = ("The official list of 2026 closing days only runs to Nov 30, and no closing days have been announced for December to Jan 11; "
                         'unscheduled closures are announced on the official site and official X account. It stays open over New Year')
    _EGMF_WHY = {
        '2027-01-02': 'Gosho Aoyama is back in Hokuei for a signing event that day (30 people chosen by lottery; applications have closed)',
    }
    _egmf_fare = {
        'free': ('Children below elementary school age are free with a paying visitor of elementary school age or older; '
                 "it's also free on your birthday with official ID showing your date of birth"),
        'foreign': ('¥100 off per person if you show a passport, residence card or JR-WEST RAIL PASS; online, choose the overseas traveller ticket '
                    '(海外旅行者) and show your passport at entry'),
        'pay': 'The counter takes credit cards and e-money, but may take cash only when busy',
        'reentry': ('You can re-enter the same day with your ticket. The official FAQ says re-entry isn\'t allowed during busy periods when advance tickets '
                    "are being sold, and doesn't say whether that applies now"),
        'discount_end': "The 'special discount tickets' (特別割引券) can be used until Jan 11, 2027",
    }
    _egmf_ad = {
        'rule': ('With crowds growing before the old museum closes, the museum asks visitors to buy an online advance ticket (オンラインチケット) before coming. '
                 "Same-day tickets are only what's left from advance sales, so if advance tickets sell out there are no same-day tickets, "
                 'and without one you may not get in'),
        'cutoff': '23:45 the day before your visit (since Nov 17; before that it was 16:45 on the day)',
        'sale': 'Tickets for the next month go on sale at 10:00 on the 1st of each month',
        'date_only': ('You choose a date only, not a time. An advance ticket guarantees entry, not earlier entry; '
                      'on weekends and holidays, advance-ticket holders and same-day buyers queue separately at opening'),
        'pay': ('VISA, Mastercard, JCB or AMEX credit card (3D Secure required) or d払い (d-barai), with no fee; show the QR code on your phone to enter. '
                "If you choose to pay and collect at 7-Eleven, it's ¥150 extra per ticket plus ¥220 per order, and you can't cancel"),
        'cancel': 'Barcode tickets bought by credit card can be cancelled free until 23:59 the day before your visit; cancellation is per order',
        'qr': 'Each person has their own QR code; show one per person at entry',
        'lang': 'The ticket site is in Japanese and English',
        'group': "Tour groups can't use online advance tickets and must contact the museum by email or fax",
    }
    _EGMF_AV = {'all': 'Available', 'notyet': 'Not on sale yet', 'some': 'Some dates sold out', 'out': 'Sold out'}
    _EGMF_AV_TXT = {
        '12 月每天都還有票': 'Tickets were still available for every day in December',
        '1/1～1/11 還沒開賣，12/1 10:00 開賣': 'Jan 1 to 11 were not on sale yet; sales open at 10:00 on Dec 1',
    }
    _egmf_visit = {
        'time': 'Allow 30 minutes to an hour',
        'photo': ('No photos of original artwork, in principle; reproductions of artwork and the displays can be photographed. '
                  'No live streaming'),
        'food': "No eating or drinking in the exhibition areas, and there's no restaurant in the museum",
        'luggage': 'Visitors can leave luggage free, with limited space on long weekends, school holidays and over New Year',
        'wheel': "There's no elevator; a wheelchair stair lift goes to the 2nd floor, and it's smoother if you book it ahead",
        'exhibit': 'From Oct 1, 2026 to Jan 11, 2027 there\'s a special display looking back at souvenirs and limited goods since the museum opened',
        'parking': ('Free parking for about 100 cars between Michi-no-Eki Daiei (道の駅大栄) and the museum. The Beika Shopping Street car park '
                    'has been closed since May 18, 2026 for construction of the new museum'),
        'kids': "Children of elementary school age and up can visit on their own; the museum can't make announcements to find people",
    }
    _egmf_beika = {
        'where': 'About 10 minutes on foot from the old museum',
        'shops': ("four shops: Cafe Poirot (喫茶ポアロ), CONAN GELATO, CONAN'S Kitchen and Conan Department Store (コナン百貨店); "
                  'opening hours and closing days vary by shop'),
        'note': "The gate, nameplate and intercom of the Kudo house are set up as a photo spot",
    }
    _egmf_ac = {
        'walk': 'Conan Station (JR Yura Station) to the old museum is about 1.4 km, about 20 minutes on foot',
        'taxi': 'Yura Taxi waits in front of the station; about 5 minutes to the old museum',
        'bus': ("The Nikko Bus Kurayoshi-area Hojo line stop 'Yura-eki' is in front of the station; the Hinomaru Bus Akasaki line stop "
                "'Yura-eki-iriguchi' is in front of Yura Post Office, not the station"),
        'car': ('About 1 hour 10 minutes by car from Yonago Kitaro Airport, or about 40 minutes from Tottori Sand Dunes Conan Airport; '
                "from December to February, check Tottori Prefecture's snowy road information before driving"),
    }
    _EGMF_RAIL = {
        '米子': ('From Yonago', 'JR San\'in Line direct to Conan Station', 'About 1 hour'),
        '倉吉': ('From Kurayoshi', 'JR San\'in Line', 'About 10 minutes'),
        '大阪': ('From Osaka', 'Limited express Super Hakuto to Kurayoshi, then JR', 'About 3 hours 10 minutes to Kurayoshi'),
        '岡山': ('From Okayama', 'Limited express Yakumo to Yonago, then JR', 'About 2 hours to Yonago'),
    }
    # 機場到米子駅：台灣航班接駁巴士只服務台灣航班，英文頁刻意不放（None）
    _EGMF_AIR = {
        '台灣航班接駁巴士': None,
        '空港連絡巴士': ('Airport bus (空港連絡バス)', '¥640, about 25 minutes'),
        'JR 境線': ('JR Sakai Line', 'From Yonago-kuko Station, ¥240'),
    }
    _egmf_kk = {
        'name': 'Tottori Sand Dunes, Gosho Aoyama Manga Factory and fruit picking day tour from Okayama',
        'what': 'A bus day tour meeting at Okayama Station at 7:50; museum entry is included, with about 1 hour 40 minutes at the museum',
        'rule': ('Runs with at least 15 people; if not, it is cancelled with notice 4 days before departure. '
                 'Free cancellation up to 4 days before'),
    }

    _egmf_air = []
    for a, b in _gmf_ac['airport']:
        if a not in _EGMF_AIR:
            _en_todo.append(f'青山剛昌故鄉館：機場交通「{a}」沒有英文')
            continue
        if _EGMF_AIR[a]:
            _egmf_air.append(_EGMF_AIR[a])
    _egmf_rail = []
    for a, b, c in _gmf_ac['rail']:
        if a not in _EGMF_RAIL:
            _en_todo.append(f'青山剛昌故鄉館：鐵路「{a}」沒有英文')
            continue
        _egmf_rail.append(_EGMF_RAIL[a])

    _egmf_final = _gmf_final
    if _gmf_open:
        _egmf_now = (f'<b>The old museum is open until {_egmf_md(_egmf_final, wd=True, y=True)}</b>, '
                     + ('and today is the last day' if _gmf_left == 0 else f'{_gmf_left} days from now')
                     + f'; the new museum is due to open in {_egmf_new["when"]}.')
    elif _gmf_today <= _gmf_shop_to:
        _egmf_now = (f'<b>The old museum closed on {_egmf_md(_egmf_final, wd=True, y=True)}</b>. '
                     f'{html.escape(_egmf_shop)} stays open until {_egmf_md(_gmf_shop_to)}, and the new museum is due to open in {_egmf_new["when"]}.')
    else:
        _egmf_now = f'<b>The old museum closed on {_egmf_md(_egmf_final, wd=True, y=True)}</b>; the new museum is due to open in {_egmf_new["when"]}.'
    _egmf_now_txt = re.sub(r'<[^>]+>', '', _egmf_now)

    _egmf_avail_rows = ''
    for ym, st, txt in GMF['avail']['months']:
        _y, _m = int(ym[:4]), int(ym[5:])
        _lab = _EGMF_AV.get(st, '')
        _note = _EGMF_AV_TXT.get(txt)
        if _note is None:
            _en_todo.append(f'青山剛昌故鄉館：售票狀況「{txt}」沒有英文')
            _note = ''
        _egmf_avail_rows += (f'<tr><td><b>{_EN_MONTH[_m - 1]} {_y}</b></td><td>{_lab}</td>'
                             f'<td class="nm"><small>{html.escape(_note)}</small></td></tr>')
    _egmf_ach = _gmf_D(GMF['avail']['checked'])

    _egmf_hours_rows = (
        f'<tr><td><b>Usual hours</b></td><td>{_gmf_h["open"]}–{_gmf_h["close"]}</td><td>{_gmf_h["last"]}</td></tr>'
        + ''.join(r for _, r in sorted(
            [(_gmf_D(s['date']), f'<tr><td><b>{_egmf_md(_gmf_D(s["date"]), wd=True)}</b></td><td>{_gmf_h["open"]}–{s["close"]}</td><td>{s["last"]}</td></tr>')
             for s in _gmf_sp]
            + [(d, f'<tr><td><b>{_egmf_md(d, wd=True)}</b></td><td colspan="2">Closed</td></tr>') for d in _gmf_cl])))

    _egmf_why = ''
    for s in _gmf_sp:
        w = _EGMF_WHY.get(s['date'])
        if not w:
            _en_todo.append(f'青山剛昌故鄉館：{s["date"]} 提早閉館原因沒有英文')
            continue
        _egmf_why += _egmf_li(f'Why it closes early on {_egmf_md(_gmf_D(s["date"]))}', w)

    _egmf_tldr = (
        f'<li>{_egmf_now}</li>'
        + ('<li><b>Buy an online ticket before you go</b>: sales close at 23:45 the day before, and if they sell out there are no same-day tickets. '
           f'{html.escape(_egmf_ad["sale"])}.</li>' if _gmf_open else '')
        + (f'<li><b>Adults ¥{_gmf_f["adult"][0]}</b>, or ¥{_gmf_f["adult"][1]} with a passport; open {_gmf_h["open"]}–{_gmf_h["close"]}, '
           f'last entry {_gmf_h["last"]}.</li>' if _gmf_open else '')
        + ''.join(f'<li><b>Closes early on {_egmf_md(_gmf_D(s["date"]), wd=True)}</b>: last entry {s["last"]}, closing {s["close"]}.</li>'
                  for s in _gmf_sp if _gmf_open)
        + '<li><b>From Yonago</b>, about 1 hour by JR to Conan Station (Yura Station), then a 20-minute walk or a 5-minute taxi ride.</li>')

    _egmf_kd = GMF['products']['kkday'][0]
    _egmf_kkbox = adbox_tickets(
        [{'provider': 'kkday', 'id': _egmf_kd['id'], 'url': f'https://www.kkday.com/en/product/{_egmf_kd["id"]}',
          'name': 'Tottori Sand Dunes and Gosho Aoyama Manga Factory day tour', 'area': 'From Okayama', 'note': 'Museum entry included'}],
        'en_yonago-conan-museum', 'Day tour from Okayama on KKday',
        "The KKday page lists museum entry as included. It doesn't say whether the tour will switch to the new museum after the old one closes.",
        "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _gmf_open else ''

    _egmf_air_faq = ' or '.join(f'the {a.split(" (")[0].replace("Airport bus", "airport bus")} ({_egmf_lc(b)})' for a, b in _egmf_air)

    _egmf_faq = [
     ('When does the Gosho Aoyama Manga Factory close?',
      _egmf_now_txt + f' {_egmf_shop} stays open from {_egmf_md(_gmf_D(_gmf_sh["from"]))} to {_egmf_md(_gmf_shop_to)}. '
      f'The new museum will be {_egmf_lc(_egmf_new["where"])}. {_egmf_new["unknown"]}.'),
     ('Do I need to book the Gosho Aoyama Manga Factory?',
      f'Yes. {_egmf_ad["rule"]}. Online sales close at {_egmf_ad["cutoff"]}, and {_egmf_lc(_egmf_ad["sale"])}.'),
     ('How much is a ticket?',
      f'¥{_gmf_f["adult"][0]} for adults, ¥{_gmf_f["teen"][0]} for junior high and high school students, and ¥{_gmf_f["child"][0]} for elementary school children; '
      f'{_egmf_lc(_egmf_fare["foreign"])}. {_egmf_fare["free"]}.'),
     ('How do I pay online? Can I cancel?', f'{_egmf_ad["pay"]}. {_egmf_ad["cancel"]}. {_egmf_ad["lang"]}.'),
     ('What are the opening hours?',
      f'{_gmf_h["open"]}–{_gmf_h["close"]}, last entry {_gmf_h["last"]}. '
      + ''.join(f'On {_egmf_md(_gmf_D(s["date"]), y=True)}, last entry is {s["last"]} and it closes at {s["close"]}. ' for s in GMF['special_days'])
      + f'{_egmf_closed_note}.'),
     ('How do I get to Conan Town from Yonago Airport?',
      (f'First get to Yonago Station: take {_egmf_air_faq}. ' if _egmf_air_faq else 'First get to Yonago Station. ')
      + f'From Yonago Station, the JR San\'in Line takes about 1 hour to Conan Station (Yura Station). {_egmf_ac["walk"]}. {_egmf_ac["taxi"]}.'),
     ('Can I take photos inside?', f'{_egmf_visit["photo"]}. {_egmf_visit["time"]}.'),
     ('Is there a day tour that goes there?',
      'There is a bus day tour from Okayama, and the KKday page says museum entry is included. '
      f"The page doesn't say whether the tour will go to the new museum after the old one closes on {_egmf_md(_egmf_final)}."),
    ]
    _egmf_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                           'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _egmf_faq]},
                          ensure_ascii=False)

    _egmf_open_html = ''
    if _gmf_open:
        _egmf_open_html = (
            '<h2>How to buy online tickets</h2>'
            + f'<p class="lede">{html.escape(_egmf_ad["rule"])}.</p>'
            + '<ul class="lede">'
              + _egmf_li('Sales close', _egmf_ad['cutoff'])
              + _egmf_li('Sales open', _egmf_ad['sale'])
              + _egmf_li('Ticket type', _egmf_ad['date_only'])
              + _egmf_li('Passport discount', _egmf_fare['foreign'])
              + _egmf_li('Payment', _egmf_ad['pay'])
              + _egmf_li('Cancelling', _egmf_ad['cancel'])
              + _egmf_li('Entry', _egmf_ad['qr'])
              + _egmf_li('Groups', _egmf_ad['group'])
              + '</ul>'
            + f'<div class="tw"><table><tr><th>Visit month</th><th>Availability</th><th>Note</th></tr>{_egmf_avail_rows}</table></div>'
            + f'<p class="disc">Availability as seen on the official ticket site on {_egmf_md(_egmf_ach, y=True)}. Tickets get harder to buy in the last few weeks; '
              'the ticket site is what counts.</p>'
            + f'<a class="cta" href="{html.escape(GMF["src"]["etix_en"])}" target="_blank" rel="nofollow noopener">'
              '<span class="ci">🎫</span><span class="ct"><b>Official online tickets (e-tix), English version</b>'
              '<s>Choose a date, pay by credit card, show the QR code on your phone</s></span><span class="ca">→</span></a>'
            + f'<a class="cta" href="{html.escape(GMF["src"]["etix"])}" target="_blank" rel="nofollow noopener">'
              '<span class="ci">🌐</span><span class="ct"><b>The same ticket site in Japanese</b>'
              '<s>The original version</s></span><span class="ca">→</span></a>'
            + '<h2>Opening hours and closing days</h2>'
            + '<div class="tw"><table><tr><th>Day</th><th>Open</th><th>Last entry</th></tr>' + _egmf_hours_rows + '</table></div>'
            + f'<p class="disc">{html.escape(_egmf_closed_note)}.</p>'
            + (f'<ul class="lede">{_egmf_why}</ul>' if _egmf_why else '')
            + '<h2>Ticket prices</h2>'
            + '<div class="tw"><table><tr><th></th><th>Standard</th><th>With passport</th></tr>'
              f'<tr><td><b>Adult</b></td><td>¥{_gmf_f["adult"][0]}</td><td><b>¥{_gmf_f["adult"][1]}</b></td></tr>'
              f'<tr><td><b>Junior high and high school</b></td><td>¥{_gmf_f["teen"][0]}</td><td>¥{_gmf_f["teen"][1]}</td></tr>'
              f'<tr><td><b>Elementary school</b></td><td>¥{_gmf_f["child"][0]}</td><td>¥{_gmf_f["child"][1]}</td></tr>'
              '</table></div>'
            + '<ul class="lede">'
              + _egmf_li('Free', _egmf_fare['free'])
              + _egmf_li('Paying at the counter', _egmf_fare['pay'])
              + _egmf_li('Re-entry', _egmf_fare['reentry'])
              + '</ul>')

    write('en/yonago/conan-museum/index.html',
      en_head(f'Gosho Aoyama Manga Factory (Conan Museum): Old Museum Closes {_egmf_md(_egmf_final, y=True)}, Online Tickets, ¥{_gmf_f["adult"][0]} Entry, Getting There',
              'The Gosho Aoyama Manga Factory in Hokuei, Tottori (Conan Town): the old museum closes on Jan 11, 2027 and the new one is due in spring 2027; '
              'you need an online advance ticket (sales close the day before, no same-day tickets once sold out); opening hours, early closing days, '
              'prices and the passport discount, and how to get there from Yonago.',
              '/yonago/conan-museum/', '<script type="application/ld+json">' + _egmf_ld + '</script>')
      + en_topnav('/yonago/conan-museum/')
      + f'<h1>{_egmf_name} (Conan museum)</h1>'
      + f'<p class="lede">The {_egmf_name} (青山剛昌ふるさと館), the museum of Gosho Aoyama, creator of Detective Conan, is in Hokuei, Tottori Prefecture. '
        'The road from Conan Station (JR Yura Station) is lined with Conan statues and decorations, and the area is often called Conan Town. '
        f'Times, prices and rules below are from the official museum site and its official ticket site, checked on {GMF["checked"]}.</p>'
      + '<div class="tldr"><ul>' + _egmf_tldr + '</ul></div>'
      + '<h2>How long the old museum stays open</h2>'
      + f'<p class="lede">{_egmf_now}</p>'
      + '<ul class="lede">'
        + _egmf_li('Shop', f'{_egmf_shop} stays open from {_egmf_md(_gmf_D(_gmf_sh["from"]))} to {_egmf_md(_gmf_shop_to)}')
        + _egmf_li('Where the new museum is', _egmf_new['where'])
        + _egmf_li('Not yet known', _egmf_new['unknown'])
        + (_egmf_li('Final special display', _egmf_visit['exhibit']) if _gmf_open else '')
        + (_egmf_li('Special discount tickets', _egmf_fare['discount_end']) if _gmf_open else '')
        + '</ul>'
      + _egmf_open_html
      + '<h2>Getting there</h2>'
      + "<p class=\"lede\">The nearest station is Yura Station on the JR San'in Line, also called Conan Station. "
        'From Yonago Kitaro Airport, first get to Yonago Station, then take JR.</p>'
      + '<div class="tw"><table><tr><th>From</th><th>How</th><th>Time</th></tr>'
        + ''.join(f'<tr><td class="nm"><b>{html.escape(a)}</b><br><small>From Yonago Kitaro Airport</small></td>'
                  f'<td class="nm">To Yonago Station</td><td class="nm"><small>{html.escape(b)}</small></td></tr>'
                  for a, b in _egmf_air)
        + ''.join(f'<tr><td class="nm"><b>{html.escape(a)}</b></td><td class="nm">{html.escape(b)}</td>'
                  f'<td class="nm">{html.escape(c)}</td></tr>' for a, b, c in _egmf_rail)
        + '</table></div>'
      + '<ul class="lede">'
        + _egmf_li('Station to the old museum', _egmf_ac['walk'])
        + _egmf_li('Taxi', _egmf_ac['taxi'])
        + _egmf_li('Buses', _egmf_ac['bus'])
        + _egmf_li('By car', _egmf_ac['car'])
        + _egmf_li('Parking', _egmf_visit['parking'])
        + '</ul>'
      + '<h2>Inside the museum and around town</h2>'
      + '<ul class="lede">'
        + _egmf_li('How long', _egmf_visit['time'])
        + _egmf_li('Photos', _egmf_visit['photo'])
        + _egmf_li('Luggage', _egmf_visit['luggage'])
        + _egmf_li('Food', _egmf_visit['food'] + '. ' + _egmf_beika['where'] + ", Conan House Beika Shopping Street has " + _egmf_beika['shops'])
        + _egmf_li('Photo spot', _egmf_beika['note'])
        + _egmf_li('Wheelchairs', _egmf_visit['wheel'])
        + _egmf_li('Children', _egmf_visit['kids'])
        + '</ul>'
      + (('<h2>Day tour from Okayama</h2>'
          '<p class="lede">Tickets are only sold on the official ticket site; there are no entry-only tickets on booking platforms. '
          "If you'd rather not change trains yourself, there's a bus day tour from Okayama that also visits the Tottori Sand Dunes.</p>"
          + '<div class="tw"><table><tr><th>Tour</th><th>What it is</th><th>Note</th></tr>'
            f'<tr><td class="nm"><b>KKday {_egmf_kd["id"]}</b><br><small>{html.escape(_egmf_kk["name"])}</small></td>'
            f'<td class="nm">{html.escape(_egmf_kk["what"])}</td><td class="nm"><small>{html.escape(_egmf_kk["rule"])}</small></td></tr>'
            '</table></div>'
          + "<p class=\"disc\">Prices, plans, departure dates and inclusions can change at any time; the booking page is what counts.</p>"
          + _egmf_kkbox) if _gmf_open else '')
      + faq_visible(_egmf_faq, 'FAQ')
      + '<p class="disc">Times, prices and rules are as stated by the official Gosho Aoyama Manga Factory site; this summary may miss something. '
        'This page is a summary of public information and has no connection with the museum, Hokuei Town or Shogakukan.</p>'
      + en_foot(_gmf_open))
    pages.append(('/en/yonago/conan-museum/', 0.6))
