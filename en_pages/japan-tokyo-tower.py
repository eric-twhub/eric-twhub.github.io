# page: /japan-tokyo-tower/ | Tokyo Tower tickets: Main Deck and Top Deck, prices and tonight's lighting | Observation decks and towers
# 東京鐵塔門票英文版。資料同 tokyo-tower.json（TTW）：今天與接下來一週的點燈照中文頁的規則當場算，只翻文字。
# _ETT_OF 是翻譯當時 tokyo-tower.json 的雜湊（不含 specials、lightup_until、checked 與 _ 開頭的說明）；
# 特別點燈（specials）逐日在 _ETT_SP 翻，沒有英文的那天寫「特別點燈，看官網」並列進待更新。
# 英文頁不放台幣、不放 Klook；KKday 只放中文區塊本來就有的 12271（英文商品頁）。
if 'TTW' in globals():
    _ETT_OF = '321db860'
    _ett_src = {k: v for k, v in json.load(open('tokyo-tower.json', encoding='utf-8')).items()
                if not k.startswith('_') and k not in ('specials', 'lightup_until', 'checked')}
    _ett_h = hashlib.sha1(json.dumps(_ett_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ett_h != _ETT_OF:
        _en_todo.append(f'東京鐵塔：tokyo-tower.json 改過（新雜湊 {_ett_h}），對照英文後改 en_pages/japan-tokyo-tower.py 的 _ETT_OF')

    _ett_e = html.escape
    _ett_jst = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _ETT_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _ett_md(d):
        return f'{_ETT_WD[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _ett_t(s):
        return re.sub(r'(\d{1,2}:\d{2}) ?[～〜] ?(\d{1,2}:\d{2})', r'\1–\2', s)

    _ETT = {
        'age': ['Adult (university and older)', 'High school', 'Child (elementary and junior high)', 'Young child (4 and over)'],
        'age_note': 'Under 4s are free.',
        'main_web': 'Main Deck online tickets need no booking and have no set time. They are valid for 60 days after purchase and cost the same as at the counter. '
                    "Once sold, they can't be cancelled or refunded.",
        'top_web': 'The Top Deck Tour must be booked in advance for a set entry slot (every 15 minutes; the first is 9:00–9:15 and the last 22:00–22:15). '
                   'Online is ¥200 cheaper per ticket than at the counter. Cancelling from 2 days before your visit costs 100%.',
        'top_late': 'If you arrive after your Top Deck slot, the booking is void with no refund, but you can still visit the Main Deck.',
        'top_weather': 'The Top Deck Tour and the Diamond Tour may stop because of bad weather or other reasons; when the Main Deck is busy, last entry may be earlier.',
        'diamond': 'The TOKYO DIAMOND TOUR is limited to 70 people a day, with a departure every hour from 12:00 to 18:00. '
                   'It includes the Top Deck and a private lounge, and buying online guarantees entry.',
        'oneday': 'The 1DAY Pass is sold only at the ticket counter on the 1st floor (9:00–19:30) and lets you go up to the Main Deck as many times as you like that day; '
                  "your hand is stamped as you go in and out. Some days it isn't sold, and it isn't sold for the New Year's Day sunrise.",
        'reentry': "Regular tickets are good for one entry: once you come out, you can't go back in. There's no time limit; "
                   'you can stay on the Main Deck until 23:00 and the Top Deck until 22:45.',
        'tripod': "Tripods aren't allowed on the Top Deck; they're fine on the Main Deck.",
        'pay': 'Official online tickets (sold through Asoview) take credit cards (Visa, Mastercard, JCB, Amex, Diners), Paidy and PayPay. '
               'Cash only at the ticket counter on the 1st floor. No bookings by phone.',
        'stairs': 'Outdoor stairs (about 600 steps, up to the Main Deck at 150 m): going up is open only on Saturdays, Sundays and holidays, 9:00–16:00; '
                  'going down, every day 9:00–20:00. You need a regular observation deck ticket, and the stairs may close in the rain.',
        'entry': 'Show your ticket or QR code at the elevator entrance on the 1st floor of Foot Town to go up; a phone screenshot works too.',
        'address': '4-2-8 Shibakoen, Minato-ku, Tokyo',
        'landmark': 'Landmark Light from sunset to midnight',
        'landmark_summer': 'Every year from the evening of July 7 the Landmark Light changes to its white summer version, '
                           'and from early October back to the orange winter version',
        'veil_rule': "Every Monday and Thursday from 20:00 to 22:00, the Infinity Diamond Veil is lit in that month's color, alternating between two patterns every 30 minutes",
        'chime': 'From sunset to midnight there are 2 minutes of pure white light on the hour (possibly not on special lighting nights)',
    }
    # 官網的每月顏色名（日文的傳統色名）
    _ETT_COL = {'1': 'gold', '2': 'plum-blossom red (kobai-iro)', '3': 'cherry-blossom color (sakura-iro)', '4': 'fresh green (shinryoku)',
                '5': 'sky blue (sora-iro)', '6': 'wisteria (fuji-iro)', '7': 'sea color (umi-iro)', '8': 'mountain green (yama-iro)',
                '9': 'autumn-grass purple (akikusa-iro)', '10': 'madder orange (akane-iro)', '11': 'autumn-leaf color (momiji-iro)',
                '12': 'evergreen (tokiwa-iro)'}
    # 特別點燈：日期 → (名稱, 時間)
    _ETT_SP = {
        '2026-11-11': ("Special lighting for the Tokyo Chamber of Commerce and Industry, honoring its first chairman, Shibusawa Eiichi",
                       'from about 17:30 to midnight'),
        '2026-11-24': ('Full-moon Diamond Veil', 'sunset to 22:00, then Landmark Light until midnight'),
    }
    # 交通：中文車站名 → (英文車站, 英文出口)；分鐘數照 json
    _ETT_ACC = {
        '都營大江戶線 赤羽橋站': ('Akabanebashi Station (Toei Oedo Line)', 'Akabanebashi exit'),
        '日比谷線 神谷町站': ('Kamiyacho Station (Hibiya Line)', 'Exit 1'),
        '都營三田線 御成門站': ('Onarimon Station (Toei Mita Line)', 'Exit A1'),
        '都營三田線 芝公園站': ('Shibakoen Station (Toei Mita Line)', 'Exit A4'),
        '都營淺草線 大門站': ('Daimon Station (Toei Asakusa Line)', 'Exit A6'),
        'JR 濱松町站': ('JR Hamamatsucho Station', 'North exit'),
    }

    _ett_until = datetime.date.fromisoformat(TTW['lightup_until'])
    _ett_sp = {datetime.date.fromisoformat(k): v for k, v in TTW['specials'].items()}

    def _ett_light(d):
        """(說明, 是否特別點燈, 是否已在官網日曆公布)；規則同中文頁 _ttw_light"""
        if d in _ett_sp:
            e = _ETT_SP.get(d.isoformat())
            if not e:
                if d >= _ett_jst:
                    _en_todo.append(f'東京鐵塔：{d.isoformat()} 的特別點燈「{_ett_sp[d]["name"]}」沒有英文')
                return 'Special lighting: see the official lighting calendar for details', True, True
            return f'Special lighting: {e[0]} ({e[1]})', True, True
        col = _ETT_COL.get(str(d.month), "that month's color")
        if d.weekday() in (0, 3):
            txt = f'Sunset to 20:00 Landmark Light; 20:00–22:00 Diamond Veil in {col}; 22:00 to midnight Landmark Light'
        else:
            txt = 'Landmark Light from sunset to midnight'
        return txt, False, d <= _ett_until

    _ett_rows = ''
    for _ett_k in range(7):
        _ett_d = _ett_jst + datetime.timedelta(days=_ett_k)
        _ett_txt, _ett_sp1, _ett_known = _ett_light(_ett_d)
        _ett_ss1 = _ttw_sunset(_ett_d)
        _ett_rows += (f'<tr><td class="nm"><b>{_ett_md(_ett_d)}</b></td><td class="nm">{_ett_ss1 or "–"}</td>'
                      f'<td class="nm">{"<b>" if _ett_sp1 else ""}{_ett_e(_ett_txt)}{"</b>" if _ett_sp1 else ""}'
                      + ('' if _ett_known else "<br><small style=\"color:var(--dim)\">Not on the official calendar yet; this is the regular schedule</small>")
                      + '</td></tr>')

    _ett_t0, _ett_tsp, _ett_tknown = _ett_light(_ett_jst)
    _ett_ss = _ttw_sunset(_ett_jst)
    _ett_next = [d for d in sorted(_ett_sp) if d > _ett_jst]
    for _ett_d in _ett_next:
        if _ett_d.isoformat() not in _ETT_SP:
            _en_todo.append(f'東京鐵塔：{_ett_d.isoformat()} 的特別點燈「{_ett_sp[_ett_d]["name"]}」沒有英文')
    _ett_next = [d for d in _ett_next if d.isoformat() in _ETT_SP]
    _ett_spbuf = ''
    if _ett_next:
        _ett_spbuf = ('<div class="tbuf"><b>Coming special lighting</b>: '
                      + '; '.join(f'{_ett_md(d)}: {_ett_e(_ETT_SP[d.isoformat()][0])}' for d in _ett_next) + '.</div>')

    _ett_p = TTW['price']

    def _ett_row(name, ps):
        return f'<tr><td class="nm"><b>{name}</b></td>' + ''.join(f'<td class="nm">¥{p:,}</td>' for p in ps) + '</tr>'

    _ett_price = (_ett_row('Main Deck (150 m)', _ett_p['main'])
                  + _ett_row('Top Deck Tour (online)', _ett_p['top_web'])
                  + _ett_row('Top Deck Tour (at the counter)', _ett_p['top_counter'])
                  + _ett_row('TOKYO DIAMOND TOUR', _ett_p['diamond'])
                  + _ett_row('1DAY Pass (counter only)', _ett_p['oneday']))
    _ett_hdr = '<tr><th>Ticket</th>' + ''.join(f'<th>{a}</th>' for a in _ETT['age']) + '</tr>'
    _ett_acc = ''
    for _ett_a, _ett_b, _ett_m in TTW['access']:
        if _ett_a in _ETT_ACC:
            _ett_acc += f'<li>{_ETT_ACC[_ett_a][0]} ({_ETT_ACC[_ett_a][1]}): about {_ett_m} minutes on foot</li>'
        else:
            _en_todo.append(f'東京鐵塔：交通「{_ett_a}」沒有英文')
    _ett_hours, _ett_top_hours = _ett_t(TTW['hours']), _ett_t(TTW['top_hours'])

    _ett_faq = [
        ('How much is a Tokyo Tower ticket?',
         f'Main Deck (150 m): adults ¥{_ett_p["main"][0]:,}, high school students ¥{_ett_p["main"][1]:,}, elementary and junior high ¥{_ett_p["main"][2]:,}, '
         f'children 4 and over ¥{_ett_p["main"][3]:,}, the same online and at the counter. Top Deck Tour (150 m and 250 m): adults ¥{_ett_p["top_web"][0]:,} online, '
         f'¥{_ett_p["top_counter"][0]:,} at the counter. ' + _ETT['age_note']),
        ("What's the difference between the Main Deck and the Top Deck?",
         'The Main Deck is a two-floor observation deck at 150 m with no booking needed. The Top Deck Tour is a guided tour up to 250 m that includes '
         'the Main Deck and needs a set entry slot. ' + _ETT['tripod']),
        ('Do Main Deck online tickets need a booking?', _ETT['main_web']),
        ('Can I cancel a Top Deck booking?', _ETT['top_web'] + ' ' + _ETT['top_late']),
        ('What are the opening hours?',
         f'{_ett_hours}, last Main Deck entry {TTW["main_last"]}; Top Deck Tour {_ett_top_hours}, last tour {TTW["top_last"]}. ' + _ETT['top_weather']),
        ('What time is Tokyo Tower lit up?',
         f'{_ETT["landmark"]}; {_ETT["veil_rule"]}; {_ETT["chime"]}. On special lighting nights these are replaced; the official lighting calendar has the details.'),
        ("What's the lighting at Tokyo Tower today?",
         f'{_ett_md(_ett_jst)} (Japan time): {_ett_t0}' + (f'; sunset around {_ett_ss}' if _ett_ss else '') + '.'
         + ('' if _ett_tknown else " This day isn't on the official calendar yet, so this follows the regular schedule.")),
        ('Can I leave and come back in?', _ETT['reentry'] + ' ' + _ETT['oneday']),
        ('Can I walk up the stairs?', _ETT['stairs']),
        ('Which ticket do you get on KKday?',
         "The platform's ticket type, how to use it and its cancellation rules are as shown on its page. Before booking, check whether it is the Main Deck only "
         'or includes the Top Deck.'),
        ('How do I get there?',
         'The nearest station is Akabanebashi on the Toei Oedo Line (Akabanebashi exit), about 5 minutes on foot. '
         'Kamiyacho on the Hibiya Line is about 7 minutes and JR Hamamatsucho about 15 minutes.'),
    ]
    _ett_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _ett_faq]}, ensure_ascii=False)

    def _ett_li(label, text):
        return f'<li><b>{label}.</b> {_ett_e(text)}</li>'

    _ETT_KK = {'12271': ('Tokyo Tower Main Observatory ticket', 'Shibakoen, Tokyo')}
    _ett_kid = str(TTW['kkday']['id'])
    _ett_ad = ''
    if _ett_kid in _ETT_KK:
        _ett_ad = adbox_tickets([{'provider': 'kkday', 'id': _ett_kid, 'url': f'https://www.kkday.com/en/product/{_ett_kid}',
                                  'name': _ETT_KK[_ett_kid][0], 'area': _ETT_KK[_ett_kid][1], 'note': ''}],
                                'en_japan-tokyo-tower', 'Tokyo Tower tickets on KKday',
                                "Another way to book. This site hasn't checked KKday's ticket type, prices or cancellation rules; go by the KKday page.",
                                "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)
    else:
        _en_todo.append(f'東京鐵塔：KKday 商品 {_ett_kid} 沒有英文名稱')

    _ett_decks = EN_PAGES.get('/tokyo/observation-decks/')
    _ett_save = _ett_p['top_counter'][0] - _ett_p['top_web'][0]
    write('en/japan-tokyo-tower/index.html',
      en_head("Tokyo Tower Tickets: Main Deck and Top Deck Prices, Today's Lighting, Cancellation and Access",
              f'Tokyo Tower Main Deck (150 m) online tickets need no booking and are valid for 60 days; the Top Deck Tour (250 m) needs a time slot and is '
              f'¥{_ett_save} cheaper online. Official prices, opening hours and cancellation rules, plus the lighting for today and the coming week '
              '(Landmark Light, the Monday and Thursday Diamond Veil, and special lighting), updated daily.',
              '/japan-tokyo-tower/', '<script type="application/ld+json">' + _ett_ld + '</script>')
      + en_topnav('/japan-tokyo-tower/')
      + '<h1>Tokyo Tower tickets: Main Deck, Top Deck and tonight\'s lighting</h1>'
      + '<p class="lede">Tokyo Tower has two observation decks: the Main Deck at 150 m and the Top Deck at 250 m. '
        'Prices and rules below are from the official Tokyo Tower site and the booking pages it links to, and the lighting from the official lighting calendar, '
        f'checked on {TTW["checked"]} and updated on this page every day.</p>'
      + '<div class="today">'
        f'<div class="tday">Japan time: {_ett_md(_ett_jst)}</div>'
        f'<div class="tans">Tonight\'s lighting: {_ett_e(_ett_t0)}</div>'
        '<div class="tsub">' + (f'Sunset in Tokyo around {_ett_ss}. ' if _ett_ss else '')
        + f'The observation decks are open {_ett_hours}; last Main Deck entry {TTW["main_last"]}.'
        + ('' if _ett_tknown else " This day isn't on the official lighting calendar yet, so this follows the regular schedule.") + '</div>'
        + _ett_spbuf + '</div>'
      + '<div class="tldr"><ul>'
        "<li><b>Main Deck only.</b> Online tickets need no booking and are valid for 60 days, but can't be cancelled; the price is the same as at the counter, you just skip the queue.</li>"
        f'<li><b>Going up to the Top Deck.</b> Book a slot online first: ¥{_ett_save} cheaper per ticket than at the counter. If you miss your slot, the booking is void.</li>'
        '<li><b>Day and night.</b> The 1DAY Pass lets you go up to the Main Deck as often as you like that day; it\'s only sold at the counter.</li>'
        '</ul></div>'
      + '<h2>Prices</h2>'
      + '<div class="tw"><table>' + _ett_hdr + _ett_price + '</table></div>'
      + f'<p class="disc">Prices include tax, from the official price page. {_ETT["age_note"]} The Top Deck Tour includes the Main Deck.</p>'
      + '<h2>Main Deck or Top Deck?</h2>'
      + '<ul class="lede">'
        + _ett_li('Main Deck', _ETT['main_web']) + _ett_li('Top Deck Tour', _ETT['top_web'] + ' ' + _ETT['top_late'])
        + _ett_li('TOKYO DIAMOND TOUR', _ETT['diamond']) + _ett_li('1DAY Pass', _ETT['oneday']) + '</ul>'
      + '<h2>Lighting for the coming week</h2>'
      + '<div class="tw narrow"><table><tr><th>Date</th><th>Sunset</th><th>Lighting</th></tr>' + _ett_rows + '</table></div>'
      + f'<p class="disc">Sunset is the Tokyo time worked out with an astronomical formula. {_ett_e(_ETT["chime"])}. '
        f'{_ett_e(_ETT["landmark_summer"])}. Lighting can change at short notice; the official lighting calendar has the final word.</p>'
      + '<h2>Where to buy</h2>'
      + f'<p class="lede">The <a href="{_ett_e(TTW["_來源"]["ticket"])}" target="_blank" rel="nofollow noopener" hreflang="ja">official Tokyo Tower ticket page</a> '
        '(in Japanese) links to Asoview for online tickets at the original yen price. This site earns nothing from it.</p>'
      + _ett_ad
      + f'<p class="lede"><b>Paying on the official site.</b> {_ett_e(_ETT["pay"])}</p>'
      + '<h2>Good to know on the day</h2>'
      + '<ul class="lede">'
        + _ett_li('Getting in', _ETT['entry']) + _ett_li('Re-entry', _ETT['reentry']) + _ett_li('Tripods', _ETT['tripod'])
        + _ett_li('Outdoor stairs', _ETT['stairs']) + _ett_li('Weather', _ETT['top_weather']) + '</ul>'
      + '<h2>Getting there</h2>'
      + f'<p class="lede">Address: {_ett_e(_ETT["address"])}.</p>'
      + '<ul class="lede">' + _ett_acc + '</ul>'
      + (f'<p class="lede">Comparing other observation decks? Our <a href="{U(_ett_decks)}">Tokyo observation decks guide</a> '
         'puts Skytree, Tokyo Tower, SHIBUYA SKY, Roppongi Hills, Sunshine 60 and free ones such as the Tokyo Metropolitan Government Building '
         'side by side, with opening hours and prices.</p>' if _ett_decks else '')
      + faq_visible(_ett_faq, 'FAQ')
      + '<p class="disc">Prices, opening hours and lighting are as given by the official Tokyo Tower site; this summary may have gaps. '
        'This page is an independent summary of public information and has no connection with Tokyo Tower.</p>'
      + en_foot(bool(_ett_ad)))
    pages.append(('/en/japan-tokyo-tower/', 0.6))
