# page: /osaka/abeno-harukas/ | Abeno Harukas 300 observatory: tickets, web discount and add-ons | Observation decks and towers
# 阿倍野 HARUKAS 300 展望台英文版。資料同 harukas.json；票價、預售折扣、周遊卡折扣、柯南／こたつ／EDGE 期間沿用中文段算好的
# _hr_door／_hr_adv／_hr_pct／_hr_pass／_hr_cn_on／_hr_kt_on／_hr_ed_on。
# _EHR_OF 是翻譯當時 harukas.json（不含 checked、price、passport、klook 與底線開頭的註記）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 英文頁不放台幣、Klook（含 klook_card）與機票；KKday 只放中文段本來就有的 19513（英文商品頁）。
if 'HRK' in globals() and '_hr_door' in globals():
    _EHR_OF = 'c4900d5f'
    _ehr_src = {k: v for k, v in HRK.items() if k not in ('checked', 'price', 'passport', 'klook') and not k.startswith('_')}
    _ehr_h = hashlib.sha1(json.dumps(_ehr_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ehr_h != _EHR_OF:
        _en_todo.append(f'阿倍野展望台：harukas.json 改過（新雜湊 {_ehr_h}），對照英文更新後改 _EHR_OF')

    def _ehr_md(d, y=False):
        return f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')

    def _ehr_li(label, text):
        return f'<li><b>{html.escape(label)}</b>: {html.escape(text)}' + ('' if text.endswith('.') else '.') + '</li>'

    def _ehr_lc(s):
        return s[0].lower() + s[1:]

    _ehr_age = ('Adults are 15 and over (high school age and up), children are 6 to 14 (elementary and junior high school), and 5 and under are free. '
                'A 6-year-old not yet in elementary school is free, and a 15-year-old still in junior high pays the child price')
    _ehr_old_lab = {'大人（18 歲以上）': 'adults (18 and over)', '國高中生': 'junior high and high school students',
                    '小學生': 'elementary school children', '4 歲以上幼兒': 'children 4 and over'}
    _ehr_old = []
    for n, p in HRK['price_old']:
        if n not in _ehr_old_lab:
            _en_todo.append(f'阿倍野展望台：舊價票種「{n}」沒有英文')
            continue
        _ehr_old.append(f'¥{p:,} for {_ehr_old_lab[n]}')
    _ehr_old = ', '.join(_ehr_old)
    _ehr_no_refund = 'No refunds once bought'
    _ehr_no_reentry = 'no re-entry once you leave'
    _ehr_door_sale = ('The 16th-floor ticket counter sells from 10 minutes before opening until 30 minutes before closing, '
                      'same-day tickets only, first come first served')
    _ehr_crowd = ['When it is busy you may wait a long time to buy a ticket',
                  'When same-day demand is very high, numbered tickets (seiriken, 整理券) are handed out, and once they run out only people holding one can buy',
                  'Depending on the day, same-day sales may be paused or stopped; on days with private events or heavy crowds they may not be sold at all']
    _ehr_pay_door = ('The counter takes credit cards (VISA, JCB, UnionPay and others, single payment only), PayPay, WeChat Pay, Alipay and other QR payments, '
                     'and transport IC cards such as ICOCA')
    _ehr_web = {
        'adv_rule': 'Buy by the day before your visit; on the day you can only buy the full-price web same-day ticket',
        'adv_valid': 'Valid for 30 days from the day after purchase, with no date to choose',
        'entry': 'Scan the QR code on your phone at the 16th-floor entry gate: no exchange and no ticket-counter queue',
        'pay': 'Credit card, Paidy or PayPay',
        'limit': "Online you can't buy group or disability tickets, or use any discount such as the Osaka Amazing Pass",
    }
    _EHR_DISC = {
        '大阪周遊卡': ('Osaka Amazing Pass', '10% off entry when you show it; not combinable with other discounts, and only for same-day tickets at the 16th-floor counter'),
        'KINTETSU RAIL PASS': ('KINTETSU RAIL PASS', "Kintetsu's rail pass for overseas visitors: 10% off when you show it, once per pass"),
        'シニアデー': ('Senior Day (シニアデー)', "On the 15th of each month, people 65 and over pay ¥1,000 for a same-day ticket with ID showing their age; "
                    "the official site doesn't say whether overseas visitors can use it"),
    }
    _ehr_disc = ''
    for n, t in HRK['discounts']:
        e = _EHR_DISC.get(n)
        if not e:
            _en_todo.append(f'阿倍野展望台：折扣「{n}」沒有英文')
            continue
        _ehr_disc += _ehr_li(e[0], e[1])
    _ehr_pp_note = ('unlimited visits for a year from your first entry, and up to 5 people with you can buy same-day tickets at the web advance price')
    _ehr_cn = {
        'name': "Detective Conan collaboration event '衝空の晴天台'",
        'what': ('The exhibition is inside the observatory, with collaboration food on the 58th floor, a collaboration photo service on the 60th floor, '
                 'and merchandise'),
        'ticket_note': ("It's an entry ticket plus a limited A5 clear file, exchanged at the 16th-floor counter, while stocks last; "
                        "the official site doesn't say you need the collaboration ticket to see the exhibition"),
    }
    _ehr_kt = {
        'name': 'Kakomu de Kotatsu (かこむdeこたつ)',
        'what': ('Hot pot at kotatsu (heated low tables) in the 58th-floor Sky Garden, with oden from ¥2,480 (minimum two people); '
                 'observatory admission is extra'),
        'hours': 'weekdays 17:00–21:45, weekends and holidays 11:30–21:45',
    }
    _ehr_ed = {
        'what': ('Walk an outdoor walkway about 60 cm wide and 20 m long at the very top of the 300-metre building, clipped to a safety line. '
                 'Observatory admission is not included, and the price is the same for all ages'),
        'rule': ("Not for anyone 145 cm or shorter or 200 cm or taller; elementary school age and under must be with someone 18 or over; "
                 "not for people with high blood pressure or heart conditions, who are pregnant, or who have been drinking; no phones or cameras"),
        'book': ('Booking is required in principle; same-day sign-ups are taken only if places remain 2 hours before a session; '
                 'free cancellation up to 2 hours before'),
        'weather': 'Cancelled for rain, strong wind or snow, with a full refund',
        'season_days': 'weekends and national holidays',
    }
    _ehr_hp = {
        'what': 'A visit of about 10 minutes to the heliport on the roof, about 25 minutes in all',
        'rule': ("Same price from age 4, and under-4s can't join. Sign up on the day at the 60th-floor service counter after you enter, "
                 'first come first served; no advance booking. Cancelled in bad weather'),
    }
    _ehr_access = ('Walk from JR Tennoji Station (central exit), subway Tennoji Station or Kintetsu Osaka-Abenobashi Station (west exit). '
                   'In the building, take the HARUKAS shuttle elevator from basement level 1 (B1) or the 2nd floor up to the 16th floor, '
                   'where the ticket counter and entry gates are')
    _ehr_kk = {
        'valid': 'See the plan page',
        'cancel': 'See the plan page',
        'entry': 'Show the QR code at the 16th-floor counter to exchange it for a paper ticket',
        'note': 'Not for Japanese nationals',
    }

    _ehr_cn_d = _hr_D(_hr_cn['until'])
    _ehr_cn_txt = (f'{_ehr_cn["name"]} runs until {_ehr_md(_ehr_cn_d)}. {_ehr_cn["what"]}. '
                   f'A limited collaboration ticket costs ¥{_hr_cn["ticket"][0]:,} for adults and ¥{_hr_cn["ticket"][1]:,} for children. '
                   f'{_ehr_cn["ticket_note"]}')
    _ehr_ed_season = (f'This season runs until {_ehr_md(_hr_D(_hr_ed["season_until"]))}, on {_ehr_ed["season_days"]} only'
                      if _hr_ed_on else "This season has ended; the official site will announce the next season's dates")
    _ehr_from = f'{_ehr_md(_hr_from, y=True)}'
    _ehr_chk = _hr_D(HRK['checked'])

    _ehr_kkbox = adbox_tickets(
        [{'provider': 'kkday', 'id': _hr_kk['id'], 'url': f'https://www.kkday.com/en/product/{_hr_kk["id"]}',
          'name': 'Abeno Harukas 300 observatory ticket', 'area': 'Tennoji, Osaka', 'note': 'Exchange at 16F'}],
        'en_osaka-abeno-harukas', 'Harukas 300 tickets on KKday',
        "KKday is listed as a partner travel agency on the observatory's official ticket page in Chinese.",
        "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    _ehr_faq = [
     ('How much is the Abeno Harukas observatory?',
      f'¥{_hr_door[0]:,} for adults (15 and over) and ¥{_hr_door[1]:,} for children (6 to 14); 5 and under are free. '
      f'Advance tickets bought on the official website by the day before are ¥{_hr_adv[0]:,} and ¥{_hr_adv[1]:,}. These prices apply from {_ehr_from}.'),
     ('Do I need to buy Abeno Harukas tickets in advance?',
      f'Not necessarily; the 16th-floor counter sells tickets on the day. Buying ahead has two advantages: it is {_hr_pct}% cheaper if you buy by the day before, '
      'and you scan the QR code on your phone at the 16th-floor entry gate, with no exchange and no ticket-counter queue. At the counter, the official site says {_ehr_lc(_ehr_crowd[0])}, and {_ehr_lc(_ehr_crowd[1])}.'),
     ('Is there a buy-one-get-one-free deal?',
      "The observatory has no buy-one-get-one ticket. Buy-one-get-one offers seen online are occasional limited promotions by booking platforms, "
      f'not a permanent deal. When this site checked on {_ehr_md(_ehr_chk)}, the KKday observatory ticket page had no such plan.'),
     ('Can I use the Osaka Amazing Pass?',
      f"Not for free entry. Show the pass for 10% off, which makes it ¥{_hr_pass:,} for adults. It can't be combined with other discounts "
      'and can only be used when buying a same-day ticket at the 16th-floor counter.'
      + (" That's the same as the official web advance price, so if you know the day before that you're going, just buy the advance ticket and skip the counter."
         if _hr_pass_same else '')),
     ('What are the opening hours and last entry?',
      f'{HRK["hours"].replace("～", "–")}, last entry {HRK["last"]}. {_ehr_no_reentry[0].upper() + _ehr_no_reentry[1:]}.'),
     ('Can I go straight in with a KKday ticket?',
      'No. You first show your voucher at the 16th-floor counter and exchange it for a ticket. Only tickets bought on the official website '
      f'let you scan a QR code straight through the gate. KKday: {_ehr_lc(_ehr_kk["note"])}; validity and cancellation are as on the plan page.'),
     ('How are children charged?', _ehr_age + '.'),
     ('Does EDGE THE HARUKAS cost extra?',
      f'Yes, ¥{_hr_ed["price"]:,} per person, not including observatory admission. {_ehr_ed["rule"]}. {_ehr_ed["book"]}. {_ehr_ed_season}.'),
     ('Can I visit the heliport?',
      f'Yes, on a heliport tour for ¥{_hr_hp["price"]:,} extra. {_ehr_hp["rule"]}.'),
    ]
    if _hr_cn_on:
        _ehr_faq.insert(3, ('Do I need a separate ticket for the Detective Conan event?', _ehr_cn_txt + '.'))
    _ehr_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ehr_faq]},
                         ensure_ascii=False)
    _ehr_op = EN_PAGES.get('/osaka/amazing-pass/')
    _ehr_kyk = EN_PAGES.get('/osaka/kaiyukan/')
    _ehr_kd = EN_PAGES.get('/kansai/observation-decks/')

    write('en/osaka/abeno-harukas/index.html',
      en_head(f'Abeno Harukas Observatory Tickets: ¥{_hr_door[0]:,} at the Door, ¥{_hr_adv[0]:,} Online the Day Before, Amazing Pass and KKday',
              f'HARUKAS 300, the Abeno Harukas observatory, costs ¥{_hr_door[0]:,} for adults, or ¥{_hr_adv[0]:,} if bought online by the day before. '
              'From the official site: prices, whether to buy ahead, queues at the counter, the Osaka Amazing Pass discount, KKday ticket exchange, '
              'EDGE THE HARUKAS and the heliport tour.',
              '/osaka/abeno-harukas/', '<script type="application/ld+json">' + _ehr_ld + '</script>')
      + en_topnav('/osaka/abeno-harukas/')
      + '<h1>Abeno Harukas observatory tickets: should you buy ahead?</h1>'
      + '<p class="lede">Abeno Harukas (あべのハルカス) is a skyscraper at Tennoji in Osaka; its 58th to 60th floors are the observatory, HARUKAS 300. '
        f'Prices and rules below are from the observatory\'s official Japanese site, checked on {HRK["checked"]}.</p>'
      + '<div class="tldr"><ul>'
        f'<li><b>¥{_hr_door[0]:,} for adults, ¥{_hr_door[1]:,} for children</b>, 5 and under free. Prices changed on {_ehr_from}, '
        "and some of the official site's English and Chinese pages still show the old prices.</li>"
        f'<li><b>¥{_hr_adv[0]:,} online by the day before</b> ({_hr_pct}% off): no date to choose, and you scan a QR code straight in. No discount if you buy on the day.</li>'
        '<li><b>10% off with the Osaka Amazing Pass</b>, only at the 16th-floor counter'
        + (f'; that comes to ¥{_hr_pass:,}, the same as the web advance price' if _hr_pass_same else '') + '.</li>'
        "<li><b>No official buy-one-get-one</b>: those are occasional limited promotions by booking platforms.</li>"
        '<li><b>KKday tickets are exchanged at the 16th-floor counter</b>; you can\'t use them at the gate directly.</li>'
        + (f'<li><b>Detective Conan collaboration until {_ehr_md(_ehr_cn_d)}</b>: the exhibition is in the observatory, and the limited collaboration ticket is admission plus a clear file.</li>'
           if _hr_cn_on else '')
        + '</ul></div>'
      + '<h2>Prices</h2>'
      + '<div class="tw"><table><tr><th>Ticket</th><th>Adult (15 and over)</th><th>Child (6 to 14)</th></tr>'
        + ''.join(f'<tr><td class="nm"><b>{n}</b>' + (f'<br><small>{s}</small>' if s else '') + '</td>'
                  f'<td class="nm">¥{p[0]:,}</td><td class="nm">¥{p[1]:,}</td></tr>'
                  for n, s, p in (('16th-floor counter, same day', '', _hr_door),
                                  ('Official web advance ticket', 'Bought by the day before', _hr_adv),
                                  ('Official web same-day ticket', 'Bought on the day', _hr_p['web_day']),
                                  ('Groups', '15 or more people', _hr_p['group'])))
        + '</table></div>'
      + f'<p class="disc">{html.escape(_ehr_age)}. Before {_ehr_from} the old prices were {html.escape(_ehr_old)}; '
        f'older guides online quote these. {_ehr_no_refund}, and {_ehr_no_reentry}.</p>'
      + '<h2>Should you buy ahead?</h2><ul class="lede">'
        + _ehr_li('Web advance ticket', f'{_ehr_web["adv_rule"]}; {_ehr_lc(_ehr_web["adv_valid"])}')
        + _ehr_li('Getting in', _ehr_web['entry'])
        + _ehr_li('Payment', _ehr_web['pay'])
        + _ehr_li("What you can't do online", _ehr_web['limit'])
        + _ehr_li('Buying at the counter', _ehr_door_sale)
        + _ehr_li('Will there be a queue?', 'The official site says: ' + '; '.join(_ehr_lc(x) for x in _ehr_crowd))
        + _ehr_li('Paying at the counter', _ehr_pay_door)
        + '</ul>'
      + '<h2>Official website or KKday</h2>'
      + '<div class="tw"><table><tr><th>Where you buy</th><th>Validity</th><th>Cancelling</th><th>Getting in</th></tr>'
        f'<tr><td class="nm"><b>Official web advance ticket</b></td><td class="nm">{html.escape(_ehr_web["adv_valid"])}</td>'
        '<td class="nm">No refunds</td><td class="nm">Scan the QR code straight through the gate</td></tr>'
        f'<tr><td class="nm"><b>KKday</b></td><td class="nm">{html.escape(_ehr_kk["valid"])}</td>'
        f'<td class="nm">{html.escape(_ehr_kk["cancel"])}</td><td class="nm">{html.escape(_ehr_kk["entry"])}</td></tr>'
        '</table></div>'
      + f'<p class="disc">KKday: {html.escape(_ehr_lc(_ehr_kk["note"]))}. KKday is listed among the partner travel agencies on the observatory\'s '
        'official ticket page in Chinese. Platform prices move with exchange rates and promotions, so compare them with the yen prices above before you book.</p>'
      + '<h2>Where to buy</h2>'
      + f'<a class="cta" href="{html.escape(HRK["src_ticket"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🎫</span><span class="ct"><b>Official observatory ticket page</b>'
        f'<s>In Japanese; ¥{_hr_adv[0]:,} if bought by the day before</s></span><span class="ca">→</span></a>'
      + _ehr_kkbox
      + "<p class=\"disc\">This site earns nothing from the official site. KKday's prices and plans are as shown on KKday.</p>"
      + '<h2>Discounts</h2><ul class="lede">'
        + _ehr_disc
        + _ehr_li('Annual pass', f'¥{HRK["passport"][0]:,} for adults, ¥{HRK["passport"][1]:,} for children; {_ehr_pp_note}')
        + '</ul>'
      + (('<h2>Limited time</h2><ul class="lede">'
          + (_ehr_li('Detective Conan', _ehr_cn_txt) if _hr_cn_on else '')
          + (_ehr_li(_ehr_kt['name'], f'{_ehr_md(_hr_D(_hr_kt["from"]))} to {_ehr_md(_hr_D(_hr_kt["until"]), y=True)}. '
                     f'{_ehr_kt["what"]}. Hours: {_ehr_kt["hours"]}') if _hr_kt_on else '')
          + '</ul>') if (_hr_cn_on or _hr_kt_on) else '')
      + '<h2>Paid extras</h2><ul class="lede">'
        + _ehr_li(f'EDGE THE HARUKAS (¥{_hr_ed["price"]:,})',
                  f'{_ehr_ed["what"]}. {_ehr_ed["rule"]}. {_ehr_ed["book"]}. {_ehr_ed["weather"]}. {_ehr_ed_season}')
        + _ehr_li(f'Heliport tour (¥{_hr_hp["price"]:,})', f'{_ehr_hp["what"]}. {_ehr_hp["rule"]}')
        + '</ul>'
      + '<h2>Opening hours and getting up there</h2><ul class="lede">'
        + _ehr_li('Hours', f'{HRK["hours"].replace("～", "–")}, last entry {HRK["last"]}; the official site lists no regular closing day')
        + _ehr_li('Getting up', _ehr_access)
        + '</ul>'
      + ((('<p class="lede">Related: '
           + ' · '.join(x for x in (
               f'<a href="{U(_ehr_op)}">Osaka Amazing Pass (10% off here)</a>' if _ehr_op else '',
               f'<a href="{U(_ehr_kyk)}">Kaiyukan aquarium tickets</a>' if _ehr_kyk else '',
               f'<a href="{U(_ehr_kd)}">Kansai observation decks compared</a>' if _ehr_kd else '') if x)
           + '.</p>')) if (_ehr_op or _ehr_kyk or _ehr_kd) else '')
      + faq_visible(_ehr_faq, 'FAQ')
      + '<p class="disc">Prices, times and rules are as stated by the official Abeno Harukas 300 observatory site; this summary may miss something. '
        'This page is a summary of public information and has no connection with the observatory.</p>'
      + en_foot(True))
    pages.append(('/en/osaka/abeno-harukas/', 0.6))
