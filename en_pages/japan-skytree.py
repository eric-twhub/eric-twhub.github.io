# page: /japan-skytree/ | Tokyo Skytree tickets: daily prices, hours, time slots and cancellations | Observation decks and towers
# 晴空塔門票英文版。資料同 skytree.json（STR）：每日票價與營業時間照中文頁一樣當場算，只翻規定文字。
# _ESTR_OF 是翻譯當時 skytree.json 文字欄位的雜湊（不含逐日 price／hours、booking_until、checked、example 與 _ 開頭的說明）；
# 中文改了會印「英文版待更新」，改完英文後換成建置印出的新雜湊。
# 英文頁不放台幣、不放 Klook；KKday 只放中文區塊本來就有的 10759（英文商品頁）。
if 'STR' in globals():
    _ESTR_OF = 'bc3f5d26'
    _estr_src = {k: v for k, v in json.load(open('skytree.json', encoding='utf-8')).items()
                if not k.startswith('_') and k not in ('price', 'hours', 'booking_until', 'checked', 'example')}
    _estr_h = hashlib.sha1(json.dumps(_estr_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _estr_h != _ESTR_OF:
        _en_todo.append(f'晴空塔：skytree.json 改過（新雜湊 {_estr_h}），對照英文後改 en_pages/japan-skytree.py 的 _ESTR_OF')

    _estr_e = html.escape
    _estr_jst = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _ESTR_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    _ESTR_CJK = re.compile(r'[　-ヿ㐀-鿿＀-￯]')

    def _estr_md(d, y=False):
        return f'{_ESTR_WD[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')

    def _estr_hr(v):
        # 營業時間頁的時段，例如 ['10:00～22:00']；有沒看過的中文就不放
        t = ', '.join(re.sub(r'(\d{1,2}:\d{2}) ?[～〜] ?(\d{1,2}:\d{2})', r'\1–\2', x) for x in v)
        if _ESTR_CJK.search(t):
            _en_todo.append(f'晴空塔：營業時間「{"、".join(v)}」沒有英文')
            return None
        return t

    _estr_pr = {datetime.date.fromisoformat(k): v for k, v in STR['price'].items()}
    _estr_hrs = {}
    for _estr_k, _estr_v in STR['hours'].items():
        _estr_t = _estr_hr(_estr_v)
        if _estr_t:
            _estr_hrs[datetime.date.fromisoformat(_estr_k)] = _estr_t
    _estr_until = datetime.date.fromisoformat(STR['booking_until'])
    _estr_fr, _estr_ex = STR['from'], STR['example']
    _estr_ex_d = datetime.date.fromisoformat(_estr_ex['date'])
    _estr_ex_md = f'{_EN_MON[_estr_ex_d.month - 1]} {_estr_ex_d.day}'
    _estr_fee = STR['counter_fee']
    _estr_gal = STR['galleria']

    # 接下來 14 天，價格與營業時間都一樣的連續日期併成一列（同中文頁）
    _estr_days = [d for d in (_estr_jst + datetime.timedelta(days=k) for k in range(14)) if d in _estr_pr and d in _estr_hrs]
    _estr_grp = []
    for _estr_d in _estr_days:
        _estr_key = (_estr_pr[_estr_d], _estr_hrs[_estr_d])
        if _estr_grp and _estr_grp[-1]['key'] == _estr_key and (_estr_d - _estr_grp[-1]['to']).days == 1:
            _estr_grp[-1]['to'] = _estr_d
        else:
            _estr_grp.append({'from': _estr_d, 'to': _estr_d, 'key': _estr_key})
    _estr_rows = ''.join(
        f'<tr><td class="nm"><b>{_estr_md(g["from"])}' + ('' if g['to'] == g['from'] else ' to ' + _estr_md(g['to'])) + '</b></td>'
        f'<td class="nm">{g["key"][1]}</td><td class="nm">¥{g["key"][0]:,}</td></tr>'
        for g in _estr_grp)

    _estr_future = {d: p for d, p in _estr_pr.items() if d >= _estr_jst}
    _estr_lo = min(_estr_future.values()) if _estr_future else None
    _estr_hi = max(_estr_future.values()) if _estr_future else None

    def _estr_ranges(ds):
        out, run = [], []
        for d in ds:
            if run and (d - run[-1]).days == 1:
                run.append(d)
            else:
                if run:
                    out.append(run)
                run = [d]
        if run:
            out.append(run)
        return '; '.join(_estr_md(r[0]) + ('' if len(r) == 1 else ' to ' + _estr_md(r[-1])) for r in out)

    if _estr_jst in _estr_pr and _estr_jst in _estr_hrs:
        _estr_tans = f'Today: Tembo Deck adult ¥{_estr_pr[_estr_jst]:,}, open {_estr_hrs[_estr_jst]}'
    else:
        _estr_tans = "Check the official site for today's price and hours"
    if _estr_jst <= _estr_until:
        _estr_tsub = (f'When we checked, the official booking site was selling tickets for visits up to '
                     f'{_estr_md(_estr_until, _estr_until.year != _estr_jst.year)}. '
                     f'Buying online costs ¥{_estr_fee} less per ticket than buying at the counter on the day.')
    else:
        _estr_tsub = (f'When we checked, the official booking site was selling up to {_estr_md(_estr_until, True)}; '
                     'for later dates and prices, check the official site.')
    _estr_lohi = ''
    if _estr_future and _estr_lo != _estr_hi:
        _estr_lohi = (f'<div class="tbuf"><b>Cheapest of the dates on sale: ¥{_estr_lo:,}</b> on '
                     f'{_estr_ranges([d for d in sorted(_estr_future) if _estr_future[d] == _estr_lo])}. '
                     f'Most expensive: ¥{_estr_hi:,} on {_estr_ranges([d for d in sorted(_estr_future) if _estr_future[d] == _estr_hi])}.</div>')

    # 規定文字（skytree.json 對應欄位的英文）
    _ESTR = {
        'last_entry': 'Last entry is 1 hour before closing.',
        'slot': 'Online tickets are for a set date and a 30-minute entry slot. There is no ticket without a date and time.',
        'late': "You can only get in on the date of your ticket, by joining the back of the queue, which can mean a long wait when it's busy. "
                "If you're late because a train was delayed, talk to the staff or customer service.",
        'cancel': ['Cancel 31 or more days before your visit: free',
                   'From 30 days before your visit until your entry slot starts: 20% fee',
                   'Once your entry slot has started: 100%, no cancellation',
                   'Cancel within 59 minutes of buying: free'],
        'change': "Once bought, you can't change the date, time slot or ticket type; cancel and buy again (the fees above apply). "
                  'To reduce the number of people, go to the ticket counter on the 4th floor: there is a ¥300 fee per ticket and the difference is refunded.',
        'agent': "Tickets bought from a travel agency or hotel must be cancelled where you bought them; Skytree won't handle it.",
        'counter': 'On the day, you can buy at the ticket counter or ticket machines on the 4th floor, with a ¥500 counter issuing fee per ticket. '
                   'On busy days the counter may stop selling.',
        'pay': 'The official booking site takes Visa, Mastercard, JCB, Amex and Diners, as well as PayPay, WeChat Pay and Alipay; no cash. '
               'Up to 8 people per booking. A screenshot of the QR code also gets you in.',
        'age': "Children 5 and under are free, and so are 6-year-olds who haven't started elementary school yet. "
               'Up to junior high school, buy a child ticket; from high school, an adult ticket.',
        'galleria_note': "If you only buy the Tembo Deck (350 m), you can add the Tembo Galleria (450 m) at the ticket machines on floor 350 once you're up. "
                         "There's no counter fee for this, but it may stop selling when it's busy. With a combo ticket you don't need to queue to add it.",
        'galleria_combo': "With a combo ticket you don't need to queue to add it.",
        'stay': "There's no time limit once you're up, but once you come out you can't go back in, and you can't re-enter the Tembo Galleria either.",
        'bag': "There's a security check at the entrance. Bags over 60 cm on any side, tripods that don't fold, drones and drinks without a lid "
               "aren't allowed up. There are paid lockers on the 4th floor and in Tokyo Solamachi.",
        'train': ['Tokyo Skytree Station on the Tobu Skytree Line, and Oshiage (Skytree-mae) Station on the Hanzomon, Toei Asakusa and Keisei lines, '
                  'both connect directly to Skytree',
                  'From Asakusa Station, about 3 minutes on the Tobu Skytree Line',
                  'From Tokyo Station, about 8 minutes on the JR Sobu Line (Rapid) to Kinshicho, then about 3 minutes on the Hanzomon Line',
                  'From Haneda Airport, about 39 minutes to Oshiage on the Keikyu Line, which runs through onto the Toei Asakusa Line',
                  'From Narita Airport, about 49 minutes to Oshiage on the Keisei Narita Sky Access Line'],
        'address': '1-1-2 Oshiage, Sumida-ku, Tokyo',
    }

    _estr_faq = [
        ('How much is a Tokyo Skytree ticket?',
         f'The price changes by date. The official site lists the Tembo Deck from ¥{_estr_fr["deck"]:,} for adults, and the Tembo Deck plus '
         f'Tembo Galleria from ¥{_estr_fr["combo"]:,}. '
         + (f"When we checked, the official booking site's upcoming dates ranged from ¥{_estr_lo:,} to ¥{_estr_hi:,} (Tembo Deck, adult). " if _estr_future else '')
         + f'For example, on {_estr_ex_md} the Tembo Deck was ¥{_estr_ex["deck"]:,} for adults and ¥{_estr_ex["deck_child"]:,} for children, '
           f'and the combo ticket ¥{_estr_ex["combo"]:,} and ¥{_estr_ex["combo_child"]:,}. Buying at the counter on the day costs ¥{_estr_fee} more per ticket.'),
        ('Do tickets have a set entry time?', _ESTR['slot']),
        ("Can I still get in if I'm late?", _ESTR['late']),
        ('What are the opening hours?',
         (f'Today ({_estr_md(_estr_jst)}, Japan time) it is open {_estr_hrs[_estr_jst]}. ' if _estr_jst in _estr_hrs else '')
         + 'Hours differ between weekdays and weekends or holidays; the table on this page covers the next two weeks. ' + _ESTR['last_entry']),
        ("What's the difference between buying online and at the counter?",
         _ESTR['counter'] + ' With an online ticket you choose your slot in advance and go straight in through the entrance for advance tickets.'),
        ('Can I cancel or change my ticket?', '; '.join(_ESTR['cancel']) + '. ' + _ESTR['change']),
        ('Do I need a separate ticket for the Tembo Galleria?',
         f"You can buy a combo ticket, or buy the Tembo Deck first and add the Tembo Galleria once you're up "
         f'(adults ¥{_estr_gal["adult"]:,}, children ¥{_estr_gal["child"]:,}). ' + _ESTR['galleria_combo']),
        ('How do I cancel a ticket bought through a booking platform?',
         _ESTR['agent'] + " The platform's own cancellation rules apply, as shown on its page."),
        ('Do children need a ticket?', _ESTR['age']),
        ('Can I take a suitcase up?', _ESTR['bag']),
        ('Can I leave and come back in?', _ESTR['stay']),
        ('How do I get there?', _ESTR['train'][0] + '. ' + '; '.join(_ESTR['train'][1:]) + '.'),
    ]
    _estr_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _estr_faq]}, ensure_ascii=False)

    _estr_table = ''
    if _estr_rows:
        _estr_table = ('<h2>Prices and opening hours for the next two weeks</h2>'
                      '<div class="tw narrow"><table><tr><th>Date</th><th>Hours</th><th>Tembo Deck, adult</th></tr>'
                      + _estr_rows + '</table></div>'
                      f'<p class="disc">Prices are the online prices on the official booking site, checked on {STR["checked"]}. '
                      f'They may change, so go by what the booking screen shows. {_ESTR["last_entry"]}</p>')

    # KKday：中文區塊本來就放的商品（STR['kkday']），英文名依 KKday 英文商品頁標題
    _ESTR_KK = {'10759': ('Tokyo Skytree tickets: Tembo Deck and Tembo Galleria', 'Oshiage, Tokyo')}
    _estr_kid = str(STR['kkday']['id'])
    _estr_ad = ''
    if _estr_kid in _ESTR_KK:
        _estr_ad = adbox_tickets([{'provider': 'kkday', 'id': _estr_kid, 'url': f'https://www.kkday.com/en/product/{_estr_kid}',
                                  'name': _ESTR_KK[_estr_kid][0], 'area': _ESTR_KK[_estr_kid][1], 'note': ''}],
                                'en_japan-skytree', 'Tokyo Skytree tickets on KKday',
                                "Another way to book. This site hasn't checked KKday's prices, ticket types or cancellation rules; go by the KKday page.",
                                "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)
    else:
        _en_todo.append(f'晴空塔：KKday 商品 {_estr_kid} 沒有英文名稱')

    _estr_decks = EN_PAGES.get('/tokyo/observation-decks/')
    write('en/japan-skytree/index.html',
      en_head('Tokyo Skytree Tickets: Daily Prices and Hours, Time Slots, Late Arrival and Cancellation Rules',
              'Tokyo Skytree ticket prices change by date, online tickets are for a 30-minute entry slot, and buying at the counter on the day '
              f'costs ¥{_estr_fee} more. Daily Tembo Deck prices and opening hours for the next two weeks, the cheapest days, what happens if '
              "you're late, cancellation fees, and whether to add the Tembo Galleria.",
              '/japan-skytree/', '<script type="application/ld+json">' + _estr_ld + '</script>')
      + en_topnav('/japan-skytree/')
      + '<h1>Tokyo Skytree tickets: prices, time slots and cancellations</h1>'
      + '<p class="lede">Tokyo Skytree has two observation decks: the Tembo Deck at 350 m and the Tembo Galleria at 450 m. '
        'Ticket prices change by date, and online tickets are for a set date and entry slot. The rules below are from the official Tokyo Skytree site; '
        f'daily prices and opening hours come from the official booking site and opening-hours page, checked on {STR["checked"]} '
        'and updated on this page every day.</p>'
      + '<div class="today">'
        f'<div class="tday">Japan time: {_estr_md(_estr_jst)}</div>'
        f'<div class="tans">{_estr_e(_estr_tans)}</div>'
        f'<div class="tsub">{_estr_e(_estr_tsub)}</div>'
        + _estr_lohi + '</div>'
      + '<div class="tldr"><ul>'
        f'<li><b>Online is ¥{_estr_fee} cheaper.</b> Buying at the counter on the day adds a counter issuing fee per ticket, and on busy days the counter may stop selling.</li>'
        "<li><b>You pick a 30-minute entry slot.</b> If you're late, you can only join the back of the queue that day.</li>"
        '<li><b>Free cancellation up to 31 days before.</b> After that it costs 20%, and once your slot has started you can\'t cancel.</li>'
        '</ul></div>'
      + _estr_table
      + '<h2>Ticket types</h2>'
      + '<div class="tw narrow"><table><tr><th>Ticket</th><th>Official "from" price, adult</th><th>Official "from" price, child</th></tr>'
        f'<tr><td class="nm"><b>Tembo Deck (350 m)</b></td><td class="nm">¥{_estr_fr["deck"]:,}</td><td class="nm">¥{_estr_fr["deck_child"]:,}</td></tr>'
        f'<tr><td class="nm"><b>Tembo Deck + Tembo Galleria</b></td><td class="nm">¥{_estr_fr["combo"]:,}</td><td class="nm">¥{_estr_fr["combo_child"]:,}</td></tr>'
        f'<tr><td class="nm"><b>Tembo Galleria add-on, bought up on the deck</b></td><td class="nm">¥{_estr_gal["adult"]:,}</td><td class="nm">¥{_estr_gal["child"]:,}</td></tr>'
        '</table></div>'
      + f'<p class="disc">The official site gives "from" prices; the real price depends on the date. For example, on {_estr_ex_md} the combo ticket was '
        f'¥{_estr_ex["combo"]:,} for adults and ¥{_estr_ex["combo_child"]:,} for children. Child tickets are for ages 6 to 14 (up to junior high school).</p>'
      + f'<p class="lede">{_estr_e(_ESTR["age"])} {_estr_e(_ESTR["galleria_note"])}</p>'
      + '<h2>Where to buy</h2>'
      + f'<p class="lede">The <a href="{_estr_e(STR["_來源"]["ticket"])}" target="_blank" rel="nofollow noopener" hreflang="ja">official Tokyo Skytree ticket page</a> '
        '(in Japanese) links to the official booking site, which sells at the original yen price. This site earns nothing from it.</p>'
      + _estr_ad
      + f'<p class="lede"><b>Paying on the official site.</b> {_estr_e(_ESTR["pay"])}</p>'
      + '<h2>Cancelling, changing and arriving late</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{_estr_e(x)}</li>' for x in _ESTR['cancel'])
        + f'<li><b>Changes.</b> {_estr_e(_ESTR["change"])}</li>'
        f'<li><b>Travel agency or platform tickets.</b> {_estr_e(_ESTR["agent"])}</li>'
        f'<li><b>Arriving late.</b> {_estr_e(_ESTR["late"])}</li></ul>'
      + '<h2>Good to know on the day</h2>'
      + '<ul class="lede">'
        f'<li><b>How long you can stay.</b> {_estr_e(_ESTR["stay"])}</li>'
        f'<li><b>Bags.</b> {_estr_e(_ESTR["bag"])}</li>'
        f'<li><b>Buying on site.</b> {_estr_e(_ESTR["counter"])}</li></ul>'
      + '<h2>Getting there</h2>'
      + f'<p class="lede">Address: {_estr_e(_ESTR["address"])}. {_estr_e(_ESTR["train"][0])}.</p>'
      + '<ul class="lede">' + ''.join(f'<li>{_estr_e(x)}</li>' for x in _ESTR['train'][1:]) + '</ul>'
      + (f'<p class="lede">Comparing other observation decks? Our <a href="{U(_estr_decks)}">Tokyo observation decks guide</a> '
         'puts Skytree, Tokyo Tower, SHIBUYA SKY, Roppongi Hills, Sunshine 60 and free ones such as the Tokyo Metropolitan Government Building '
         'side by side, with opening hours and prices.</p>' if _estr_decks else '')
      + faq_visible(_estr_faq, 'FAQ')
      + '<p class="disc">Prices, opening hours and rules are as given by the official Tokyo Skytree site; this summary may have gaps. '
        'This page is an independent summary of public information and has no connection with Tokyo Skytree.</p>'
      + en_foot(bool(_estr_ad)))
    pages.append(('/en/japan-skytree/', 0.6))
