# page: /hakodate/ropeway/ | Mt. Hakodate Ropeway: hours, fares and night-view times | Observation decks and towers
# 函館山纜車英文版。資料同 hakodate-ropeway.json；營業狀態、時刻、票價、日落表都直接讀 json 或沿用中文段的函式當場算
# （_hkr_sunset、_hkr_season、_hkr_hm、_hkr_in），只有中文說明文字在這個檔翻成英文（_EHR 以 json 欄位名對應）。
# _EHR_OF 是翻譯當時 hakodate-ropeway.json（不含 _ 開頭、checked、src、products 的 Klook）的雜湊。
# 英文頁不放台幣、飛函館的虎航票價、Klook 夜景巴士、刷卡回饋與台灣向的互連；KKday 135031 是中文頁本來就放的特別套票。
if 'HKR' in globals():
    _EHR_OF = '80d96f43'
    _ehr_src = {k: v for k, v in HKR.items() if not k.startswith('_') and k not in ('checked', 'src', 'products')}
    _ehr_src['kkday'] = HKR['products']['kkday']
    _ehr_h = hashlib.sha1(json.dumps(_ehr_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ehr_h != _EHR_OF:
        _en_todo.append(f'函館山纜車：hakodate-ropeway.json 改過（新雜湊 {_ehr_h}），對照 en_pages/hakodate-ropeway.py 更新英文後改 _EHR_OF')

    _EHR = {
     'kids': ('Child fares are for elementary school students. Under-3s ride free, and each adult can bring one preschool child aged 3 or over '
              'for free; from the second child, buy a child ticket'),
     'pay': ("Credit cards, transport IC cards, PayPay, Alipay, WeChat Pay and more are accepted; you can't top up an IC card at the ticket office"),
     'last_change': 'Fares last went up on Apr 1, 2023 (round trip from ¥1,500 to ¥1,800), and nothing newer has been announced',
     'advance': ('The official site sells advance tickets online (Webket: round trip only, registration required, valid for 90 days from purchase), '
                 "and JTB tickets are sold at FamilyMart, but the official site says they aren't discounted, don't give priority boarding and have no "
                 'separate queue'),
     'oneway': "Once you've used one leg of a round-trip ticket, the other leg can't be refunded",
     'hours_note': ('Cars leave every 15 minutes (on the hour, :15, :30 and :45), every 5 to 10 minutes when busy. The ride takes about 3 minutes and '
                    'each car holds 125 people. Ticket checks close 1 minute before departure, and for the last car up you need your ticket 2 minutes '
                    'before it leaves'),
     'hours_change': ('From Apr 20, 2026 the last car up leaves 30 minutes before the last car down instead of 10, so older articles giving winter '
                      'hours to 21:00 with the last car up at 20:50 are out of date'),
     'maint_note': 'the summit observation deck stays open during the shutdown, reached by the mountain road',
     'maint_hist': ('In fiscal 2025 it was closed Oct 9 to Nov 9 (32 days), and in fiscal 2026 Oct 20 to Nov 8 (20 days). The dates change every year: '
                    'the fiscal 2025 dates were announced the December before, and the fiscal 2026 dates only in April that year'),
     'newyear': ("The 2026-27 New Year hours haven't been announced yet. Last year's notice came out on Nov 11: Dec 31 to Jan 3, from 10:00, "
                 'last car up 17:30, last car down 19:00'),
     'weather': ("The official site doesn't publish a wind-speed limit; in strong wind, service is suspended. For the day's status, check "
                 "'operation status' on the official home page or the official X account; it's also announced on FM Iruka radio"),
     'peak': ('Crowds build from about an hour before sunset, are worst around the time the night view appears (about 30 minutes after sunset), '
              'and often stay that way for an hour after'),
     'wait': "when it's busy you queue 30 minutes or more to go up and an hour or more to come down",
     'tip': 'Isaribi Park, to the left as you leave the ropeway, is less crowded',
     'night': 'About 30 minutes after sunset is what the official site calls the time the night view appears',
     'advice': 'The official site recommends going up an hour after the night view appears',
     'road_rule': ('The mountain road is closed for winter from 11:00 on Nov 9, 2026 to 11:00 on Apr 12, 2027. No vehicles can go up (walking is allowed), '
                   "and taxis can only take you to the ropeway's base station"),
     'night_rule': ("While the road is open, private and rental cars can't drive up at night (17:00 to 22:00 from Apr 17 to Sep 30, 2026, and 16:00 to "
                    "21:00 from Oct 1 to Nov 8); taxis and scheduled buses aren't restricted"),
     'snow': ('While the road is closed for winter, the ropeway is the only way up. If snow or ice closes the road before then, '
              'the summit observation deck may close early or all day'),
     'sh_note': ('Leaves from stop 4 in front of Hakodate Station, via Hakodate Asaichi-mae, Hakodate Kokusai Hotel, Meijikan-mae and Jujigai. '
                 "Cash and transport IC cards are accepted, and so is the tram and Hakodate Bus one-day pass. When the ropeway isn't running, "
                 "the shuttle bus doesn't run either"),
     'tz_note': ('Runs from Hakodate Station straight to the summit in about 30 minutes, only while the mountain road is open. In 2026 it ran from '
                 'Apr 13 to Nov 8; for 2027, watch for the announcement after the road opens on Apr 12. The tram and Hakodate Bus pass is not valid'),
     'tr_walk': "from Jujigai it's a 7 to 8 minute walk up the Nanbuzaka slope",
     'tr_pass': ('A one-day tram pass is ¥800 for adults; the combined tram and Hakodate Bus pass is ¥1,600 for one day and ¥2,600 for two '
                 '(sold only in a smartphone app)'),
     'taxi': ("In winter taxis only go as far as the base station. Hakodate Taxi's night-view charter in a small car costs ¥7,760 an hour; "
              'in winter it also drops you at the base station, and ropeway tickets are extra'),
     'yk_rule': ('From Nov 9 to Mar 31 it goes up by ropeway (from Oct 1 to Nov 8 the bus drives up). From Jan 4 to Mar 31 it only runs on Fridays, '
                 'weekends, holidays and the day before a holiday, and not at all Dec 30 to Jan 3. From Dec 1 to Dec 25 it also stops by the '
                 'Christmas Fantasy venue'),
     'yk_fare': '¥3,000 for adults from Hakodate Station, ¥4,000 from Yunokawa Onsen',
     'yk_time': 'Leaves stop 12 in front of Hakodate Station at 19:25 and is back there at 20:40',
     'yk_book': ("Booking required; the flyer says 3 days ahead, by phone or in the Dohna app (card payment only). If no one has booked 3 days before, "
                 "it doesn't run, and there's no refund if bad weather hides the view"),
     'yk_unclear': "the flyer doesn't say whether the winter fare includes the ropeway ticket, so ask before you book",
     'sp_has': '1 ride ticket (exchanged for a one-day tram pass, worth ¥800) plus 12 points tickets',
     'sp_pts': {'函館山纜車往返': 'Mt. Hakodate Ropeway round trip', '五稜郭塔': 'Goryokaku Tower'},
     'sp_voucher': 'At other partner businesses, 1 point counts as ¥250, with no change given',
     'sp_where': ('Sold at the Hakodate City Tourist Information Center inside Hakodate Station (9:00 to 18:00), the domestic arrivals lobby at '
                  'Hakodate Airport, the Tsugaru Kaikyo Ferry shop and elsewhere. If you buy online, you can only exchange it at the '
                  'Hakodate City Tourist Information Center'),
     'sp_refund': ("The official site doesn't say whether unused points can be refunded; the KKday version can't be cancelled or refunded once booked"),
     'genova': ('Restaurant Genova (レストラン ジェノバ) on the 2nd floor at the top: lunch 11:30 to 14:30, dinner 16:00 to 20:30 (last order 20:00). '
                'Window seats can only be reserved with a set course, not on their own'),
     'legato': 'Tea Lounge Legato (ティーラウンジ レガート) on the 3rd floor, 14:00 to 20:20',
     'shop': 'The summit shop is open from 10:00 until the last car up, with tax-free shopping',
     'ap_shuttle': "Hakodate Teisan Bus's airport shuttle meets every flight and takes about 20 minutes to Hakodate Station, ¥700",
     'ap_hb': 'Hakodate Bus route 96 to Hakodate Station costs ¥340 and takes about 32 minutes; the rapid route 8 costs ¥500 and takes about 25 minutes',
     'kk_rule': "can't be cancelled once booked; exchange it at the Hakodate City Tourist Information Center",
    }

    _ehr_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _ehr_D = datetime.date.fromisoformat
    _EHR_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _ehr_d(d, wd=False, y=False):
        return (f'{_EHR_WD[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')

    def _ehr_mmdd(s):
        return f'{_EN_MON[int(s[:2]) - 1]} {int(s[3:])}'

    def _ehr_li(label, text):
        return f'<li><b>{label}</b>: {html.escape(text)}</li>'

    def _ehr_cap(s):
        return s[0].upper() + s[1:]

    _ehr_f, _ehr_cr, _ehr_rd = HKR['fare'], HKR['crowd'], HKR['road']
    _ehr_sh, _ehr_tz, _ehr_tr = HKR['shuttle'], HKR['tozan'], HKR['tram']
    _ehr_sp = HKR['special']

    # 現在的狀態（和中文頁同一套判斷）
    _ehr_mt, _ehr_mn = HKR['maint'], HKR.get('maint_next')
    if _ehr_mn and _hkr_in(_ehr_today, _ehr_mn['from'], _ehr_mn['to']):
        _ehr_now_b, _ehr_now = ('Closed now', f'for annual maintenance, {_ehr_d(_ehr_D(_ehr_mn["from"]))} to {_ehr_d(_ehr_D(_ehr_mn["to"]))}.')
        if _ehr_mn.get('note'):
            _en_todo.append('函館山纜車：maint_next 的 note 沒有英文')
    elif _hkr_in(_ehr_today, _ehr_mt['from'], _ehr_mt['to']):
        _ehr_now_b, _ehr_now = ('Closed now', f'for annual maintenance, {_ehr_d(_ehr_D(_ehr_mt["from"]))} to {_ehr_d(_ehr_D(_ehr_mt["to"]))}; '
                                f'{_EHR["maint_note"]}.')
    else:
        _ehr_now_b = 'Running normally'
        _ehr_now = (f'the {_ehr_D(_ehr_mt["from"]).year} maintenance shutdown ({_ehr_d(_ehr_D(_ehr_mt["from"]))} to {_ehr_d(_ehr_D(_ehr_mt["to"]))}) '
                    'is over; ' + (f'the next one is {_ehr_d(_ehr_D(_ehr_mn["from"]))} to {_ehr_d(_ehr_D(_ehr_mn["to"]))}.' if _ehr_mn
                                   else "the next dates haven't been announced yet."))
    _ehr_now_h = f'<b>{_ehr_now_b}</b>: {html.escape(_ehr_now)}'
    _ehr_road_on = _hkr_in(_ehr_today, _ehr_rd['from'], _ehr_rd['to'])
    _ehr_cur = _hkr_season(_ehr_today)

    # 這兩週的日落與夜景（沿用中文段的公式）
    _ehr_rows = ''
    for _k in range(14):
        _d = _ehr_today + datetime.timedelta(days=_k)
        _hkr_ss = _hkr_sunset(_d)
        _h = _hkr_season(_d)
        _lu = int(_h['last_up'][:2]) * 60 + int(_h['last_up'][3:])
        _go = _hkr_ss + 30 + 60
        _gotxt = 'after ' + _hkr_hm(_go) if _go <= _lu - 15 else '<small>Busy until the last car</small>'
        _shut = ''
        for _m in (_ehr_mt, _ehr_mn):
            if _m and _hkr_in(_d, _m['from'], _m['to']):
                _shut = '<br><small>Maintenance shutdown</small>'
        _lastn = '' if _h is _ehr_cur else f'<br><small>Last car up changes to {_h["last_up"]}</small>'
        _ehr_rows += (f'<tr><td><b>{_ehr_d(_d, True)}</b>{"<br><small>Today</small>" if _k == 0 else ""}{_shut}{_lastn}</td>'
                      f'<td>{_hkr_hm(_hkr_ss)} → <b>{_hkr_hm(_hkr_ss + 30)}</b></td>'
                      f'<td>{_gotxt}</td></tr>')
    _ehr_ss0 = _hkr_sunset(_ehr_today)

    _ehr_shgo = ', '.join(f'{a} (arrives {b})' for a, b in _ehr_sh['go'])
    _ehr_shbk = ', '.join(_ehr_sh['back'])

    # 特別套票（和中文頁同一套算法）
    _ehr_tram1 = 800
    _ehr_pts = []
    for _n, _p, _v in _ehr_sp['pts']:
        _e = _EHR['sp_pts'].get(_n)
        if _e is None:
            _en_todo.append(f'函館山纜車：特別套票「{_n}」沒有英文')
            _e = None
        _ehr_pts.append((_e, _p, _v))
    _ehr_left = 12 - sum(p for _, p, _ in _ehr_sp['pts'])
    _ehr_full = _ehr_tram1 + sum(v for _, _, v in _ehr_sp['pts']) + _ehr_left * 250
    _ehr_rw_only = _ehr_tram1 + _ehr_sp['pts'][0][2]
    _ehr_sp_until = datetime.date(*map(int, _ehr_sp['valid'].split('～')[-1].split('/'))).isoformat()

    _ehr_kd = HKR['products']['kkday'][0] if HKR['products'].get('kkday') else {}
    _ehr_kks = []
    if _ehr_kd.get('id') == '135031':
        _ehr_kks = [{'provider': 'kkday', 'id': '135031', 'url': 'https://www.kkday.com/en/product/135031',
                     'name': 'Hakodate Special Ticket', 'area': 'Hakodate, Hokkaido', 'note': ''}]
    elif _ehr_kd:
        _en_todo.append(f'函館山纜車：KKday 商品換成 {_ehr_kd.get("id")}，英文頁先不放')
    _ehr_ad = (adbox_tickets(_ehr_kks, 'en_hakodate_ropeway', 'The Hakodate Special Ticket on KKday',
                             f'One-day tram pass plus 12 points; the ropeway round trip uses 7. {_ehr_cap(_EHR["kk_rule"])}',
                             "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _ehr_kks else '')

    _ehr_hours_txt = '; '.join(f'{_ehr_mmdd(h["from"])} to {_ehr_mmdd(h["to"])}: first car {h["first"]}, '
                               f'last car up {h["last_up"]}, last car down {h["last_down"]}' for h in HKR['hours'])
    _ehr_faq = [
     ('Is the Mt. Hakodate Ropeway running now?',
      f'{_ehr_now_b}: {_ehr_now} {_EHR["weather"]}.'),
     ('What are the ropeway opening hours?',
      f'{_ehr_hours_txt}. {_EHR["hours_note"]}.'),
     ('How much is the ropeway?',
      f'¥{_ehr_f["adult"][0]:,} round trip and ¥{_ehr_f["adult"][1]:,} one way for adults; ¥{_ehr_f["child"][0]:,} round trip and '
      f'¥{_ehr_f["child"][1]:,} one way for elementary school students. {_EHR["kids"]}. {_EHR["pay"]}.'),
     ('What time is best for the night view?',
      f'{_EHR["night"]}. {_EHR["peak"]}; {_EHR["wait"]}. {_EHR["advice"]}; {_EHR["tip"][0].lower() + _EHR["tip"][1:]}. '
      'The table on this page gives sunset times for the next two weeks and updates every day.'),
     ('Do I need to buy ropeway tickets online in advance?',
      f'No. {_EHR["advance"]}.'),
     ('Can I take a taxi or drive up Mt. Hakodate in winter?',
      f'No. {_EHR["road_rule"]}. {_EHR["night_rule"]}.'),
     ('How do I get from Hakodate Station to the ropeway?',
      f'Take the tram to Jujigai (¥{_ehr_tr["fare"]}, about {_ehr_tr["min"].replace("約", "").strip()} minutes); {_EHR["tr_walk"]}. '
      f'From {_ehr_d(_ehr_D(_ehr_sh["from"]))} to {_ehr_d(_ehr_D(_ehr_sh["to"]))} a shuttle bus also runs from Hakodate Station straight to the ropeway, '
      f'¥{_ehr_sh["fare"][0]} for adults, leaving {_ehr_sh["go"][0][0]} to {_ehr_sh["go"][-1][0]}, with the last one back at {_ehr_sh["back"][-1]}.'),
     ('Is the Hakodate Special Ticket worth it?',
      f'It costs ¥{_ehr_sp["price"]:,}: {_EHR["sp_has"]}. The ropeway round trip uses 7 points and Goryokaku Tower 4; used in full it is worth about '
      f'¥{_ehr_full:,}. The ropeway plus a one-day tram pass alone is ¥{_ehr_rw_only:,}, so for that it isn\'t worth it.'),
     ('Is there a restaurant at the top?',
      f'{_EHR["genova"]}. {_EHR["legato"]}.'),
    ]
    _ehr_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ehr_faq]},
                         ensure_ascii=False)

    _ehr_see = ''.join(
        f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
        for z, t, s in (('/hakodate/christmas-fantasy/', '🎄 Hakodate Christmas Fantasy', 'The Christmas tree by the harbour in December'),
                        ('/sapporo/snow-festival/', '⛄ Sapporo Snow Festival', 'The same Hokkaido trip in February'))
        if z in EN_PAGES)
    _ehr_stat_h = html.escape(HKR['src']['status'])
    _ehr_price_h = html.escape(HKR['src']['price'])

    write('en/hakodate/ropeway/index.html',
      en_head(f'Mt. Hakodate Ropeway: Is It Running, Hours, Fares (¥{_ehr_f["adult"][0]:,} Round Trip), Night-View Times and Getting Up in Winter',
              "Mt. Hakodate Ropeway: whether it's running, the annual maintenance shutdown, hours and last cars by season, fares and payment, "
              'sunset and night-view times for the next two weeks, the busiest times, getting up in winter when the road is closed, '
              'shuttle bus times, and whether the Hakodate Special Ticket is worth it.',
              '/hakodate/ropeway/', '<script type="application/ld+json">' + _ehr_ld + '</script>')
      + en_topnav('/hakodate/ropeway/')
      + '<h1>Mt. Hakodate Ropeway: hours, fares and when to see the night view</h1>'
      + "<p class=\"lede\">You see Hakodate's famous night view from the top of Mt. Hakodate, and the usual way up is the ropeway. Fares, hours and closures "
        'below are from the Mt. Hakodate Ropeway official site (函館山ロープウェイ), and transport from Hakodate Bus and Hakodate City, '
        f'checked on {HKR["checked"]}. Sunset and night-view times are recalculated every day.</p>'
      + '<div class="tldr"><ul>'
        f'<li>{_ehr_now_h}</li>'
        f'<li><b>¥{_ehr_f["adult"][0]:,} round trip for adults</b>, ¥{_ehr_f["adult"][1]:,} one way. From {_ehr_mmdd(_ehr_cur["from"])} to '
        f'{_ehr_mmdd(_ehr_cur["to"])} it runs from {_ehr_cur["first"]}, last car up {_ehr_cur["last_up"]}, last car down {_ehr_cur["last_down"]}.</li>'
        f'<li><b>Sunset today is {_hkr_hm(_ehr_ss0)}, and the night view appears around {_hkr_hm(_ehr_ss0 + 30)}</b>. That is the busiest time; '
        f'the official site recommends going up an hour after the night view appears (around {_hkr_hm(_ehr_ss0 + 90)}).</li>'
        + (f'<li><b>The mountain road is closed now</b> (until {_ehr_d(_ehr_D(_ehr_rd["to"]))}), so taxis and buses can\'t go up and the ropeway is the only way. '
           f'A shuttle bus runs from Hakodate Station to the ropeway; the last one back is at {_ehr_sh["back"][-1]}.</li>' if _ehr_road_on else
           "<li><b>While the road is open</b>, the mountain bus goes straight to the summit; you can't drive up yourself at night.</li>")
        + "<li><b>Advance tickets aren't cheaper and don't skip the queue</b>, so just buy at the station.</li>"
        + '</ul></div>'
      + '<h2>Is it running now?</h2>'
      + f'<p class="lede">{_ehr_now_h}</p>'
      + '<ul class="lede">'
        + _ehr_li('It closes every year', _EHR['maint_hist'])
        + _ehr_li('New Year', _EHR['newyear'])
        + _ehr_li('Weather', _EHR['weather'])
        + _ehr_li('Road closure', _EHR['snow'])
        + '</ul>'
      + f'<p class="lede">For today\'s status, see the <a href="{_ehr_stat_h}" target="_blank" rel="nofollow noopener" hreflang="ja">ropeway\'s official site</a> '
        "(in Japanese), which also posts the day's sunset and night-view times.</p>"
      + '<h2>Hours and fares</h2>'
      + '<div class="tw"><table><tr><th>Period</th><th>First car</th><th>Last car up</th><th>Last car down</th></tr>'
      + ''.join(f'<tr><td class="nm"><b>{_ehr_mmdd(h["from"])} to {_ehr_mmdd(h["to"])}</b>'
                + ('<br><small>Now</small>' if h is _ehr_cur else '') + '</td>'
                f'<td class="nm">{h["first"]}</td><td class="nm"><b>{h["last_up"]}</b></td><td class="nm">{h["last_down"]}</td></tr>'
                for h in HKR['hours'])
      + '</table></div>'
      + f'<p class="disc">{html.escape(_EHR["hours_note"])}. {html.escape(_EHR["hours_change"])}.</p>'
      + '<div class="tw"><table><tr><th></th><th>Round trip</th><th>One way</th></tr>'
        f'<tr><td class="nm"><b>Adults</b><br><small>Junior high and older</small></td><td class="nm"><b>¥{_ehr_f["adult"][0]:,}</b></td>'
        f'<td class="nm">¥{_ehr_f["adult"][1]:,}</td></tr>'
        f'<tr><td class="nm"><b>Children</b><br><small>Elementary school</small></td><td class="nm">¥{_ehr_f["child"][0]:,}</td><td class="nm">¥{_ehr_f["child"][1]:,}</td></tr>'
        f'<tr><td class="nm"><b>Groups of 15 or more</b><br><small>Adults</small></td><td class="nm">¥{_ehr_f["group"][0]:,}</td><td class="nm">¥{_ehr_f["group"][1]:,}</td></tr>'
        '</table></div>'
      + '<ul class="lede">'
        + _ehr_li('Children', _EHR['kids'])
        + _ehr_li('Payment', _EHR['pay'])
        + _ehr_li('Advance tickets', _EHR['advance'])
        + _ehr_li('Unused legs', _EHR['oneway'])
        + _ehr_li('Last fare change', _EHR['last_change'])
        + '</ul>'
      + '<h2>When to go up for the night view</h2>'
      + f'<p class="lede">{html.escape(_EHR["night"])}. Crowds build from about an hour before sunset and stay until about an hour after the night view '
        f'appears; {html.escape(_EHR["wait"])}. Below are the times for each of the next two weeks. "Less crowded" is the official advice of going up an '
        f'hour after the night view appears; the last car up is currently {_ehr_cur["last_up"]}.</p>'
      + '<div class="tw"><table><tr><th>Date</th><th>Sunset → night view</th><th>Less crowded</th></tr>'
      + _ehr_rows + '</table></div>'
      + '<p class="disc">Sunset is calculated with an astronomical formula for ground level in central Hakodate and is within 1 minute of the National '
        "Astronomical Observatory's figures; the ropeway's own daily times may differ by a minute. \"Night view\" is sunset plus 30 minutes, "
        "following the ropeway's official site.</p>"
      + '<ul class="lede">'
        + _ehr_li('A quieter spot', _EHR['tip'])
        + _ehr_li('Coming down', 'The queue to come down is longer than the queue to go up, so leave time if you have a last tram or shuttle bus to catch')
        + '</ul>'
      + '<h2>Getting up the mountain in winter</h2>'
      + f'<p class="lede">{html.escape(_EHR["road_rule"])}.</p>'
      + '<div class="tw"><table><tr><th>How</th><th>Fare (adult)</th><th>Times</th></tr>'
        f'<tr><td class="nm"><b>Ropeway shuttle bus</b><br><small>{_ehr_d(_ehr_D(_ehr_sh["from"]))} to {_ehr_d(_ehr_D(_ehr_sh["to"]))}</small></td>'
        f'<td class="nm">¥{_ehr_sh["fare"][0]}<br><small>¥{_ehr_sh["fare2"][0]} from Meijikan or Jujigai</small></td>'
        f'<td class="nm"><small>From Hakodate Station {html.escape(_ehr_shgo)}; back from the ropeway at {html.escape(_ehr_shbk)}</small></td></tr>'
        f'<tr><td class="nm"><b>Tram and walk</b></td><td class="nm">¥{_ehr_tr["fare"]}</td>'
        f'<td class="nm"><small>Hakodate Ekimae to Jujigai about {_ehr_tr["min"].replace("約", "").strip()} min; {html.escape(_EHR["tr_walk"])}</small></td></tr>'
        f'<tr><td class="nm"><b>Mountain bus</b><br><small>While the road is open</small></td><td class="nm">¥{_ehr_tz["fare"][0]}</td>'
        f'<td class="nm"><small>{html.escape(_EHR["tz_note"])}</small></td></tr>'
        f'<tr><td class="nm"><b>Hakodate Yakei-go sightseeing bus</b><br><small>Booking required</small></td><td class="nm"><small>{html.escape(_EHR["yk_fare"])}</small></td>'
        f'<td class="nm"><small>{html.escape(_EHR["yk_time"])}</small></td></tr>'
        '</table></div>'
      + '<ul class="lede">'
        + _ehr_li('Shuttle bus', _EHR['sh_note'])
        + _ehr_li('Coming back', f'the last shuttle bus leaves the ropeway at {_ehr_sh["back"][-1]}, and the last car down is at {_ehr_cur["last_down"]}; '
                  'if you stay later for the view, walk down to Jujigai and take the tram')
        + _ehr_li('Tram passes', _EHR['tr_pass'])
        + _ehr_li('Taxi', _EHR['taxi'])
        + _ehr_li('When the Yakei-go runs', _EHR['yk_rule'])
        + _ehr_li('Booking the Yakei-go', _EHR['yk_book'] + '; ' + _EHR['yk_unclear'])
        + _ehr_li('Driving', _EHR['night_rule'])
        + '</ul>'
      + '<h2>Is the Hakodate Special Ticket worth it?</h2>'
      + f'<p class="lede">The Hakodate International Tourism and Convention Association sells the Hakodate Special Ticket (はこだてスペシャルチケット) '
        f'for ¥{_ehr_sp["price"]:,}: {html.escape(_EHR["sp_has"])}, valid until {_ehr_d(_ehr_D(_ehr_sp_until), y=True)}.</p>'
      + '<div class="tw"><table><tr><th>Use it for</th><th>Points</th><th>Price if bought separately</th></tr>'
        + f'<tr><td class="nm"><b>One-day tram pass</b></td><td class="nm">Ride ticket</td><td class="nm">¥{_ehr_tram1:,}</td></tr>'
        + ''.join(f'<tr><td class="nm"><b>{html.escape(n)}</b></td><td class="nm">{p}</td><td class="nm">¥{v:,}</td></tr>' for n, p, v in _ehr_pts if n)
        + f'<tr><td class="nm"><b>The other {_ehr_left} points</b></td><td class="nm">{_ehr_left}</td><td class="nm">¥{_ehr_left * 250:,}<br><small>as vouchers at partner businesses</small></td></tr>'
        + f'<tr><td class="nm"><b>Total</b></td><td class="nm">12</td><td class="nm"><b>¥{_ehr_full:,}</b></td></tr>'
        '</table></div>'
      + '<ul class="lede">'
        + _ehr_li('The maths', f"it's only worth it if you use the ropeway, Goryokaku Tower and the one-day tram pass (¥{_ehr_full:,} bought separately against "
                  f'¥{_ehr_sp["price"]:,}); the ropeway and tram pass alone cost ¥{_ehr_rw_only:,}, less than the ticket')
        + _ehr_li('Where to buy', _EHR['sp_where'])
        + _ehr_li('Vouchers', _EHR['sp_voucher'])
        + _ehr_li('Refunds', _EHR['sp_refund'])
        + '</ul>'
      + _ehr_ad
      + '<h2>Food and shops at the top</h2>'
      + '<ul class="lede">'
        + _ehr_li('Restaurant', _EHR['genova'])
        + _ehr_li('Tea lounge', _EHR['legato'])
        + _ehr_li('Shop', _EHR['shop'])
        + '</ul>'
      + '<h2>From the airport to central Hakodate</h2>'
      + '<ul class="lede">'
        + _ehr_li('Airport shuttle', _EHR['ap_shuttle'])
        + _ehr_li('Local bus', _EHR['ap_hb'])
        + '</ul>'
      + faq_visible(_ehr_faq, 'FAQ')
      + (f'<h2>See also</h2><div class="cities">{_ehr_see}</div>' if _ehr_see else '')
      + f'<p class="disc">Fares, hours and rules are as given on each official site, such as the <a href="{_ehr_price_h}" target="_blank" rel="nofollow noopener" '
        'hreflang="ja">ropeway\'s fare page</a> (in Japanese); this summary may miss something. This page is an independent summary of public information and '
        'has no connection with Mt. Hakodate Ropeway, Hakodate Bus, the Hakodate City Transportation Bureau or the Hakodate International Tourism and '
        'Convention Association.</p>'
      + en_foot(bool(_ehr_ad)))
    pages.append(('/en/hakodate/ropeway/', 0.6))
