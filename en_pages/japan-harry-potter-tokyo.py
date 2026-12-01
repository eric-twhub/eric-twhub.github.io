# page: /japan-harry-potter-tokyo/ | Warner Bros. Studio Tour Tokyo (Harry Potter): tickets and rules | Tickets and attractions
# 東京哈利波特影城英文版。資料同 harry-potter-tokyo.json；開放範圍、休館日、停車新制沿用中文段算好的 _hp_jst／_hp_until／_hp_next／_hp_pk。
# _EHP_OF 是翻譯當時 harry-potter-tokyo.json（不含 checked、sale_until、closed、_回查）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 英文頁不放台幣、Klook、台灣旅行社；代理名單只列 agents_platform 裡 Klook 以外的；KKday 只放中文段本來就有的 144383（英文商品頁）。
if 'HP' in globals() and '_hp_until' in globals():
    _EHP_OF = '9ee4b8f9'
    _ehp_src = {k: v for k, v in HP.items() if k not in ('checked', 'sale_until', 'closed', '_回查')}
    _ehp_h = hashlib.sha1(json.dumps(_ehp_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ehp_h != _EHP_OF:
        _en_todo.append(f'哈利波特影城：harry-potter-tokyo.json 改過（新雜湊 {_ehp_h}），對照英文更新後改 _EHP_OF')

    _ehp_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _ehp_md(d, y=False):
        return f'{_ehp_wd[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')

    _ehp_pr = HP['price']
    if _hp_jst <= _hp_until:
        _ehp_tans = f'The official site is selling tickets for visits up to {_ehp_md(_hp_until, _hp_until.year != _hp_jst.year)}'
        _ehp_tsub = (f'{(_hp_until - _hp_jst).days} days until that last date. Later dates aren\'t on sale yet; '
                     'the official social media accounts announce when they are.')
    else:
        _ehp_tans = 'Check the official site for the latest dates on sale'
        _ehp_tsub = (f'When this page was checked, the official site was selling tickets up to {_ehp_md(_hp_until, True)}. '
                     'For later dates, see the official booking page.')
    _ehp_cl = ''
    if _hp_next:
        _ehp_cl = ('<div class="tbuf"><b>Next closing days</b>: '
                   + '; '.join(_ehp_md(d, d.year != _hp_jst.year) for d in _hp_next) + '.</div>')
    _ehp_pk_note = ''
    if _hp_jst < _hp_pk:
        _ehp_pk_note = (f'<div class="tbuf"><b>Driving?</b> For visits up to Dec 31, {_hp_pk.year - 1}, book a parking ticket in advance; '
                        f'for visit dates from Jan 1, {_hp_pk.year}, parking tickets are no longer sold in advance.</div>')
    _ehp_pk_txt = (f'For visits up to Dec 31, {_hp_pk.year - 1}, book a parking ticket in advance; from Jan 1, {_hp_pk.year}, parking tickets are no longer sold in advance.'
                   if _hp_jst < _hp_pk else
                   f'From Jan 1, {_hp_pk.year}, parking tickets are no longer sold in advance; see the official parking page for details.')

    _ehp_price = (
        f'<tr><td class="nm"><b>Adult</b></td><td class="nm">18 and over</td><td class="nm">From ¥{_ehp_pr["adult"]:,}</td></tr>'
        f'<tr><td class="nm"><b>Teen</b></td><td class="nm">Junior high to the end of high school</td><td class="nm">From ¥{_ehp_pr["teen"]:,}</td></tr>'
        f'<tr><td class="nm"><b>Child</b></td><td class="nm">Age 4 to the end of elementary school</td><td class="nm">From ¥{_ehp_pr["child"]:,}</td></tr>'
        '<tr><td class="nm"><b>Infant</b></td><td class="nm">3 and under</td><td class="nm">Free (choose the infant ticket)</td></tr>')
    _ehp_price_note = ("The official site gives starting prices; the actual price depends on the date and time slot, as shown when you book. "
                       'Children 3 and under are free, but you need to select the free infant ticket.')
    _ehp_age = ("Ticket type depends on the child's school year on the day: Child is age 4 to the end of elementary school (6th grade), Teen is the first year of junior high "
                "to the end of high school, and Adult is 18 and over. Japan's school year starts on April 1, so a 12-year-old in 6th grade buys a Child ticket "
                'and an 18-year-old in the last year of high school buys a Teen ticket.')
    _ehp_pay = ('Credit cards (Visa, Mastercard, JCB, Amex, UnionPay, Diners, Discover, and Apple Pay or Google Pay linked to them). '
                "Payment fails if your card doesn't have 3D Secure turned on. The ticket counter on site takes cash.")
    _ehp_eticket = "Your e-ticket is the QR code in the confirmation email; show it on your phone, no need to print."
    _ehp_refund = 'No refunds.'
    _ehp_change = ('Before your original booked entry time, you can change the date through the official site\'s customer service chat, for ¥1,500 per change. '
                   "After that time, it can't be changed.")
    _ehp_change_agent = "Tickets bought from agents such as KKday must be changed through the platform you bought from; the studio won't handle them."
    _ehp_late = ('Enter within 30 minutes of your booked entry time. If you\'re late, staff will place you in the next slot with space that day; '
                 "if you miss the day's last group, you may not have time to see everything, or may not get in.")
    _ehp_duration = 'The official site suggests allowing 3 to 4 hours. There is no time limit inside.'
    _ehp_reentry = "You can't go back in once you leave."
    _ehp_locker = 'There are paid lockers indoors and outdoors; large suitcases are best left in the outdoor lockers.'
    _ehp_guide = 'A digital guide costs ¥1,480, in Japanese, English, Chinese, Korean and Traditional Chinese.'
    _ehp_address = '1-1-7 Kasugacho, Nerima-ku, Tokyo'
    _ehp_train = [
        'Seibu Ikebukuro Line (Toshima Line): direct from Seibu Ikebukuro Station to Toshimaen Station, about 17 minutes',
        'Toei Oedo Line: direct from Shinjuku Station to Toshimaen Station, about 20 minutes',
        '2 minutes on foot from Toshimaen Station',
    ]
    _ehp_bus = ("Since March 2026, the airport limousine bus from Haneda Airport towards Hikarigaoka and Nerima has a stop at the studio, right by the entrance.")
    _ehp_parking = 'Parking is ¥2,000 a day, and the official site recommends coming by train.'
    _ehp_agents = [a for a in HP['agents_platform'] if a.lower() != 'klook']
    _ehp_ag = ', '.join(_ehp_agents[:-1]) + (' and ' + _ehp_agents[-1] if len(_ehp_agents) > 1 else (_ehp_agents[0] if _ehp_agents else ''))

    _ehp_kk = adbox_tickets(
        [{'provider': 'kkday', 'id': HP['kkday']['id'], 'url': f'https://www.kkday.com/en/product/{HP["kkday"]["id"]}',
          'name': 'Warner Bros. Studio Tour Tokyo admission ticket', 'area': 'Nerima, Tokyo', 'note': ''}],
        'en_japan-harry-potter-tokyo', 'Studio tour tickets on KKday',
        'KKday is on the official list of authorised distributors.',
        "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    _ehp_faq = [
     ('How much are tickets for the Harry Potter studio tour in Tokyo?',
      f'On the official site, adults from ¥{_ehp_pr["adult"]:,}, teens (junior high to the end of high school) from ¥{_ehp_pr["teen"]:,}, '
      f'children (age 4 to the end of elementary school) from ¥{_ehp_pr["child"]:,}, and 3 and under free. '
      'The official site gives starting prices; the actual price depends on the date and time slot.'),
     ('How far ahead can I buy tickets?',
      (f'The official site is currently selling tickets up to {_ehp_md(_hp_until, True)}. ' if _hp_jst <= _hp_until
       else f'When this page was checked, the official site was selling up to {_ehp_md(_hp_until, True)}; for later dates, see the official site. ')
      + 'The official site says it will announce later dates on its social media accounts.'),
     ('Are tickets from KKday and other agents valid?',
      f'Yes, from agents on the official list of authorised distributors, which includes {_ehp_ag}, among others. '
      "Only tickets sold directly by the official site or a listed agent get you in; tickets resold on auction sites or by other third parties don't."),
     ('Can I get a refund or change the date?', _ehp_refund + ' ' + _ehp_change + ' ' + _ehp_change_agent),
     ('How long does a visit take?', _ehp_duration + ' ' + _ehp_reentry),
     ("Can I still get in if I'm late?", _ehp_late),
     ('Which ticket do children need?', _ehp_age),
     ('Is there an audio guide?', _ehp_guide),
     ('Can I bring a suitcase?', _ehp_locker),
     ('How do I get there?',
      'From Seibu Ikebukuro Station, the Seibu Ikebukuro Line (Toshima Line) runs direct to Toshimaen Station in about 17 minutes; from Shinjuku Station, '
      "the Toei Oedo Line takes about 20 minutes direct. It's 2 minutes on foot from the station. " + _ehp_bus),
     ('When is it closed?',
      ('The next closing days are ' + '; '.join(_ehp_md(d, True) for d in _hp_next) + '. ' if _hp_next else '')
      + 'Opening hours change from day to day, so check the official operating calendar before you go.'),
    ]
    _ehp_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ehp_faq]},
                         ensure_ascii=False)

    write('en/japan-harry-potter-tokyo/index.html',
      en_head('Harry Potter Studio Tour Tokyo Tickets: Prices, How Far Ahead You Can Book, Authorised Sellers and Getting There',
              'Warner Bros. Studio Tour Tokyo (The Making of Harry Potter) tickets are for a set entry time and often sell out. '
              f'Official prices (adults from ¥{_ehp_pr["adult"]:,}), how far ahead tickets are on sale, closing days, authorised sellers, '
              'refund and date-change rules, and how to get to Toshimaen Station.',
              '/japan-harry-potter-tokyo/', '<script type="application/ld+json">' + _ehp_ld + '</script>')
      + en_topnav('/japan-harry-potter-tokyo/')
      + '<h1>Harry Potter studio tour in Tokyo: how to get tickets</h1>'
      + '<p class="lede">The studio tour is next to Toshimaen Station in Nerima, Tokyo; its full name is Warner Bros. Studio Tour Tokyo – The Making of Harry Potter. '
        'Tickets are for a set date and entry time, and each slot has a cap on numbers. The prices and rules below are from the official site, '
        f'checked on {HP["checked"]}.</p>'
      + '<div class="today">'
        f'<div class="tday">Japan time, {_ehp_md(_hp_jst)}</div>'
        f'<div class="tans">{_ehp_tans}</div>'
        f'<div class="tsub">{_ehp_tsub}</div>'
        + _ehp_cl + _ehp_pk_note + '</div>'
      + '<div class="tldr"><ul>'
        '<li><b>Buy online first</b>: the ticket counter on site sells tickets too, but the slot you want is often sold out.</li>'
        "<li><b>No refunds</b>: tickets from the official site can be moved to another date before your original entry time, for ¥1,500 each time.</li>"
        "<li><b>Allow 3 to 4 hours</b>: there's no time limit inside, but you can't go back in once you leave.</li>"
        '</ul></div>'
      + '<h2>Prices</h2>'
      + '<div class="tw narrow"><table><tr><th>Ticket</th><th>Who</th><th>Official starting price (incl. tax)</th></tr>'
      + _ehp_price + '</table></div>'
      + f'<p class="disc">{html.escape(_ehp_price_note)}</p>'
      + f'<p class="lede">{html.escape(_ehp_age)}</p>'
      + '<h2>Where to buy</h2>'
      + '<p class="lede">The official site says only tickets sold directly by the official site or an authorised distributor get you in; '
        f'tickets resold on auction sites or by other third parties don\'t. The list of authorised distributors includes {html.escape(_ehp_ag)}, among others.</p>'
      + f'<a class="cta" href="{html.escape(HP["_來源"]["tickets"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🏰</span><span class="ct"><b>Book on the official site</b>'
        '<s>Japanese and English, at the official yen price</s></span><span class="ca">→</span></a>'
      + _ehp_kk
      + "<p class=\"disc\">This site earns nothing from the official site. KKday's prices and cancellation rules haven't been checked by this site; see the KKday page.</p>"
      + f'<p class="lede"><b>Paying on the official site</b>: {html.escape(_ehp_pay)} {html.escape(_ehp_eticket)}</p>'
      + '<h2>Refunds, date changes and arriving late</h2>'
      + '<ul class="lede">'
        f'<li><b>Refunds</b>: {html.escape(_ehp_refund)}</li>'
        f'<li><b>Date changes</b>: {html.escape(_ehp_change)}</li>'
        f'<li><b>Agent tickets</b>: {html.escape(_ehp_change_agent)}</li>'
        f'<li><b>Arriving late</b>: {html.escape(_ehp_late)}</li></ul>'
      + '<h2>Good to know on the day</h2>'
      + '<ul class="lede">'
        f'<li><b>Time</b>: {html.escape(_ehp_duration)} {html.escape(_ehp_reentry)}</li>'
        f'<li><b>Luggage</b>: {html.escape(_ehp_locker)}</li>'
        f'<li><b>Guide</b>: {html.escape(_ehp_guide)}</li>'
        '<li><b>Opening hours</b>: these change from day to day; check the official operating calendar before you go.</li></ul>'
      + '<h2>Getting there</h2>'
      + f'<p class="lede">Address: {html.escape(_ehp_address)}.</p>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _ehp_train)
      + f'<li>{html.escape(_ehp_bus)}</li><li>{html.escape(_ehp_parking + " " + _ehp_pk_txt)}</li></ul>'
      + faq_visible(_ehp_faq, 'FAQ')
      + '<p class="disc">Prices, dates on sale and rules are as stated by the official studio tour site. '
        'This page has no connection with Warner Bros. or the studio tour.</p>'
      + en_foot(True))
    pages.append(('/en/japan-harry-potter-tokyo/', 0.6))
