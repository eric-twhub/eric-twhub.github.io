# page: /miyazaki/takachiho-gorge/ | Takachiho Gorge boats: booking, prices and getting there | Tickets and attractions
# 高千穗峽划船英文版。資料同 takachiho.json；開放日、每日價格、完全預約制日、取消費都直接讀 json 或沿用中文段的函式當場算
# （_tkb_full、_tkb_price），只有中文說明文字在這個檔翻成英文（_ETK 以 json 欄位名對應、_ETK_PL 以中文地名對應）。
# _ETK_OF 是翻譯當時 takachiho.json（不含 _ 開頭、checked、src、calendar、calendar_at、full_days、products 的 Klook）的雜湊。
# 英文頁一律只寫日本時間；不放台幣、飛宮崎／熊本／福岡的虎航票價、Klook 一日遊與台灣向的互連。
# KKday 只放中文頁本來就放的 554155（266452 沒有英文名稱，不放）。
if 'TKB' in globals():
    _ETK_OF = '79f9e29f'
    _etk_src = {k: v for k, v in TKB.items()
                if not k.startswith('_') and k not in ('checked', 'src', 'calendar', 'calendar_at', 'full_days', 'products')}
    _etk_src['kkday'] = TKB['products']['kkday']
    _etk_src['pnote'] = TKB['products']['note']
    _etk_h = hashlib.sha1(json.dumps(_etk_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _etk_h != _ETK_OF:
        _en_todo.append(f'高千穗峽：takachiho.json 改過（新雜湊 {_etk_h}），對照 en_pages/miyazaki-takachiho-gorge.py 更新英文後改 _ETK_OF')

    _ETK = {
     'over': 'Each extra 10 minutes costs ¥1,000, paid in cash on site',
     'kids': ("Elementary school children and older count as adults. Only junior high school students and older may row, and staff don't row for you, "
              'so at least one person in each boat must be junior high age or older'),
     'kids_cap': 'with preschool children, up to 4 per boat',
     'last_note': "when there's a queue, reception closes earlier",
     'where': 'The boat reception (貸しボート受付) is inside the No. 1 Oshioi car park; after checking in, you walk to the boarding point',
     'rain': "If the river isn't high, the boats run as normal, and whoever rows must wear a raincoat (sold on site for ¥200, size L only, cash)",
     'no': ("No pets or large luggage on board. Don't stand up or change places in the boat, and don't row into the spot where Manai Falls "
            'hits the water'),
     'vest': ('The life jacket inflates automatically if it gets wet; if it inflates, on purpose or by accident, you pay ¥3,000 for the gas cylinder'),
     'inspect_rule': ("Every January, April, July and October the boats close for one full day for a safety inspection; the date is only announced once it's set"),
     'stop': ('The boats stop when the river is high (even on sunny days) or when Takachiho has an earthquake of seismic intensity 3 or more; '
              'for typhoons, the decision is usually made the day before'),
     'stop_notice': ("If boats are cancelled you're told by email (not by phone), and the tourism association's website updates its operating status "
                     'at about 8:00 Japan time each morning'),
     'stop_refund': 'If the boats are closed for a disaster or an inspection, you get a full refund',
     'full_note': ('On fully reserved days there are no on-site tickets once online sales sell out. On other days, any boats not sold online '
                   'are sold on site from opening time, with no choice of time slot'),
     'walkin_info': ("Whether there are on-site tickets is posted on the tourism association's website after online booking closes (9:00, 2 days before)"),
     'site': 'The official eipro.jp booking system, in Japanese, with a Google Translate menu on the page',
     'hold': "Picking a slot holds it for 15 minutes; if you haven't paid within 15 minutes it times out and the slot is released straight away",
     'pay': 'Prepaid online by card only (Visa, Mastercard, Amex, JCB, Diners, Discover), and the card must have 3-D Secure set up',
     'one': ("One booking is for 1 boat only. For a second boat, book again under another lead person's name, each with their own email, "
             'phone number, address and date of birth'),
     'member': 'You can book without registering as a member',
     'done': "You only have a boat once the 8-digit booking number appears on screen and you receive the confirmation email",
     'rush': ('The official site says thousands of people connect at once when booking opens and it sells out immediately; there is no waiting list'),
     'change': "You can't change the date; cancel and book again",
     'phone': 'No bookings by phone or email',
     'cancel_old': 'For boat dates up to Nov 30: free to cancel until 9:00 two days before, then 100%',
     'cancel_rain': 'Not going because of rain counts as a normal cancellation',
     'bus_plan_name': "Kyushu Sanko's Takachiho free-plan bus tickets",
     'bus_plan': ('The free plans on the Takachiho-go from Kumamoto and the Asochiho-go from Aso let you add a boat: 10 boats a day at fixed times '
                  '(Kumamoto route 14:00 to 14:30, Aso route 12:30 to 13:00). Booking closes 10 business days before, and the boat fee is extra'),
     'walk': ("There's a walking path of about 1 km along the gorge, and you can see Manai Falls from its viewpoint without a boat; parts are closed "
              'for work, with a detour'),
     'parking_note': ("There's no car park just for the boats and you can't reserve a space; the official site says even the No. 2 car park is often full "
                      'all year round. The No. 3 and No. 4 car parks have charged since Apr 1, 2026'),
     'taxi': ("The town's shared taxi loops between the No. 4 Oshikata car park, the No. 3 Ohashi car park, the Takachiho Gorge stop and the No. 2 Araragi "
              'car park, every 20 minutes from 9:00, last at 17:00, ¥300 for adults'),
     'k_name': 'Takachiho-go limited express bus (Kyushu Sanko)',
     'k_book': 'Reservations required, opening a month ahead, on Highway Bus.com (ハイウェイバスドットコム) or by phone on 0570-09-3533',
     'k_note': ("There's only this 1 round trip a day (Miyazaki Kotsu's other run is suspended); at Kumamoto Airport you can only board on the way "
                'there and only get off on the way back'),
     'f_name': 'Gokase-go highway bus (Nishitetsu and Miyazaki Kotsu)',
     'f_book': 'Reservations required, opening at 8:00 on the same date a month before; fares come in five levels depending on the date',
     'f_note': '4 round trips a day; only the ones that work for a day trip are listed here',
     'm_name': 'JR limited express to Nobeoka, then a Miyazaki Kotsu bus',
     'm_jr_note': ("The limited expresses Nichirin and Hyuga mostly start from Miyazaki Airport station, so you don't need to go to Miyazaki Station first; "
                   "the Kyushu Net Kippu is JR Kyushu's online ticket"),
     'm_bus_note': ("No reservation needed, 14 buses a day, about 1 hour 20 to 30 minutes. The ¥1,940 fare is worked out from Miyazaki Kotsu's "
                    "Oct 1 fare table, as the company doesn't publish this section on its own"),
     'm_note': 'The direct highway bus from Miyazaki to Takachiho has been suspended since May 7, 2024',
     'last_mile': ("Takachiho Bus Center is about 2 km from the gorge. The tourism association says it's under 30 minutes on foot, downhill on the way "
                   "there and uphill on the way back. There's no scheduled bus, and the official site doesn't give a taxi fare"),
     'kg_kids': 'free for elementary school age and under',
     'kg_web': '230 seats can be booked online, from 10:00 Japan time 30 days ahead until 17:00 on the day, paid by card in advance',
     'kg_door': '50 to 60 seats at the door, sold from 19:30 at the Kaguraden window',
     'kg_off': 'No performances on Dec 31 and Jan 1, or on Nov 22 and 23 during the Yokagura festival',
     'kg_cancel': '10% from booking until 2 days before, 50% the day before, 100% on the day',
     'kg_seat': 'A tatami-floored hall with no chairs; seats go in order of check-in',
     'kg_park': "Takachiho Shrine's car park has about 100 spaces and is free",
     'p_note': ("Several tour companies say outright that the boat ticket system sometimes can't get tickets, so a boat plan doesn't guarantee "
                "you'll get on the water"),
     'kk_route': 'Takachiho Gorge, Daikanbo and Kurokawa Onsen',
     'kk_boat': 'there is a plan that includes the boat (about 30 minutes)',
     'kk_fail': 'free cancellation up to 4 days before',
    }
    _ETK_PL = {
     '熊本站前': 'Kumamoto Station', '熊本櫻町巴士總站': 'Kumamoto Sakuramachi Bus Terminal', '阿蘇熊本機場': 'Aso Kumamoto Airport',
     '天神': 'Tenjin', '博多': 'Hakata', '福岡機場': 'Fukuoka Airport',
     '宮崎機場': 'Miyazaki Airport', '延岡': 'Nobeoka', '延岡站巴士': 'Nobeoka Station (bus)', '高千穗巴士中心': 'Takachiho Bus Center',
     '延岡發 JR': 'Nobeoka (JR)', '熊本': 'Kumamoto', '熊本機場': 'Kumamoto Airport',
     '第 1 御塩井': 'No. 1 Oshioi', '第 2 あららぎ': 'No. 2 Araragi', '第 3 大橋': 'No. 3 Ohashi', '第 4 押方': 'No. 4 Oshikata',
     '受理處就在裡面': 'The boat reception is inside', '走約 15 分鐘': 'About 15 min on foot', '走約 20 分鐘': 'About 20 min on foot',
     '走約 25 分鐘': 'About 25 min on foot',
    }

    def _etk_pl(zh):
        e = _ETK_PL.get(zh)
        if e is None:
            _en_todo.append(f'高千穗峽：「{zh}」沒有英文')
            return None
        return e

    _etk_jst = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9)))
    _etk_today = _etk_jst.date()
    _etk_D = datetime.date.fromisoformat
    _ETK_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _etk_d(d, wd=True, y=False):
        return (f'{_ETK_WD[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')

    def _etk_t(t):
        return t.lstrip('0') if t[:1] == '0' and t[1:2] != ':' else t

    def _etk_li(label, text):
        return f'<li><b>{label}</b>: {html.escape(text)}</li>'

    _etk_b, _etk_r, _etk_a = TKB['boat'], TKB['reserve'], TKB['access']
    _etk_cal = TKB['calendar']
    _etk_open = _etk_r['open_days']
    _etk_ot = _etk_t(_etk_r['open_time'])
    _etk_inspect = set(_etk_b['inspect'])

    # 接下來 7 個開放日（和中文頁同一套）
    _etk_past = _etk_jst.strftime('%H:%M') >= _etk_r['open_time']
    _etk_rows = ''
    for _k in range(7):
        _o = _etk_today + datetime.timedelta(days=_k)
        _bd = _o + datetime.timedelta(days=_etk_open)
        _p = _tkb_price(_bd)
        _f = _tkb_full(_bd)
        if _bd.isoformat() in _etk_inspect:
            _pc = '<small>Closed for inspection</small>'
        elif _p:
            _pc = f'¥{_p:,}'
        else:
            _pc = '<small style="color:var(--dim)">Not announced yet</small>'
        _fc = ('No on-site tickets' if _f else 'On-site tickets only if online sales don\'t sell out' if _f is False
               else '<span style="color:var(--dim)">Not announced yet</span>')
        _oc = ('Today' + (' (already open)' if _etk_past else '') if _k == 0 else 'Tomorrow' if _k == 1 else _etk_d(_o))
        _etk_rows += (f'<tr><td class="nm"><b>{_oc}</b></td>'
                      f'<td class="nm"><b>{_etk_d(_bd)}</b></td><td class="nm">{_pc}</td>'
                      f'<td class="nm"><small>{_fc}</small></td></tr>')
    _etk_first = _etk_today + datetime.timedelta(days=_etk_open)

    def _etk_ranges(days):
        out, a, prev = [], None, None
        for d in days:
            if prev and (d - prev).days == 1:
                prev = d
                continue
            if a:
                out.append(f'{a.day}' if a == prev else f'{a.day}-{prev.day}')
            a = prev = d
        if a:
            out.append(f'{a.day}' if a == prev else f'{a.day}-{prev.day}')
        return ', '.join(out)

    _etk_months = {}
    for _s, _p in _etk_cal.items():
        _d = _etk_D(_s)
        if _d >= _etk_today:
            _etk_months.setdefault((_d.year, _d.month), []).append((_d, _p))
    _etk_mrows = ''
    for (_y, _m), _v in sorted(_etk_months.items()):
        _lo = [d for d, p in sorted(_v) if p == _etk_b['price'][0]]
        _etk_mrows += (f'<tr><td class="nm"><b>{_EN_MONTH[_m - 1]}{"" if _y == _etk_today.year else f" {_y}"}</b></td>'
                       f'<td class="nm">{_etk_ranges(_lo) if _lo else "None"}</td>'
                       f'<td class="nm">{len(_lo)} of {len(_v)}</td></tr>')
    _etk_cal_last = _etk_D(max(_etk_cal))

    _etk_newc = _etk_D(TKB['cancel_new_from'])
    _etk_cancel_txt = ', '.join(f'{p}% from 9:00 {d} days before' for d, p in TKB['cancel_new'])

    _ek, _ef, _em = _etk_a['kumamoto'], _etk_a['fukuoka'], _etk_a['miyazaki']
    _etk_kg = TKB['kagura']

    def _etk_seq(xs, sep=' → '):
        out = []
        for a, t in xs:
            e = _etk_pl(a)
            if e is None:
                return None
            out.append(f'{e} {_etk_t(t)}')
        return sep.join(out)

    _etk_kd = (TKB['products'].get('kkday') or [{}])[0]
    _etk_kks = []
    if _etk_kd.get('id') == '554155':
        _etk_kks = [{'provider': 'kkday', 'id': '554155', 'url': 'https://www.kkday.com/en/product/554155',
                     'name': 'Day trip from Kumamoto: Takachiho Gorge, Aso Daikanbo and Kurokawa Onsen', 'area': 'Kumamoto, Kyushu', 'note': ''}]
    elif _etk_kd:
        _en_todo.append(f'高千穗峽：KKday 商品換成 {_etk_kd.get("id")}，英文頁先不放')
    _etk_ad = (adbox_tickets(_etk_kks, 'en_takachiho', 'A day tour from Kumamoto on KKday',
                             f'{_ETK["kk_route"]}; {_ETK["kk_boat"]}; {_ETK["kk_fail"]}',
                             "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _etk_kks else '')

    _etk_k_go = _etk_seq(_ek['go'], '<br>') or ''
    _etk_k_back = _etk_seq(_ek['back'], '<br>') or ''
    _etk_f_go = '<br>'.join(f'{_etk_pl(a) or a} {_etk_t(t1)} / {_etk_t(t2)}' for a, t1, t2 in _ef['go'])
    _etk_m_easy = _etk_seq(_em['easy']) or ''
    _etk_m_back = _etk_seq(_em['back']) or ''
    _etk_m_early = _etk_seq(_em['early']) or ''

    _etk_tldr = (
        f'<li><b>Online booking only, opening at {_etk_ot} Japan time {_etk_open} days before the boat date</b>. The official site says thousands of people '
        f'connect at once and it sells out immediately. Today, booking opens for {_etk_d(_etk_first)}.</li>'
        f'<li><b>The price is per boat, not per person</b>: ¥{_etk_b["price"][0]:,} or ¥{_etk_b["price"][1]:,} for 30 minutes depending on the date, '
        f'with up to {_etk_b["cap"]} people per boat.</li>'
        + (f'<li><b>New cancellation fees for boat dates from {_etk_d(_etk_newc, False)}</b>: {_etk_cancel_txt}. Before, it was free until 2 days ahead.</li>'
           if _etk_today < _etk_newc + datetime.timedelta(days=60) else '')
        + "<li><b>No boat? You can still see the falls</b>: Manai Falls is visible from the viewpoint on the gorge walking path.</li>"
        '<li><b>A day trip by public transport works</b>: one bus a day each way from Kumamoto, highway buses from Fukuoka, and JR to Nobeoka plus a bus from Miyazaki.</li>')

    _etk_faq = [
     ('How do I book a boat at Takachiho Gorge?',
      f'Only online, through the official booking site; no phone bookings. Booking opens at {_etk_ot} Japan time {_etk_open} days before the boat date '
      f'and closes at 9:00 {_etk_r["close_days"]} days before. {_ETK["hold"]}. {_ETK["pay"]}. {_ETK["member"]}.'),
     ('How much is a boat?',
      f'¥{_etk_b["price"][0]:,} or ¥{_etk_b["price"][1]:,} per boat for 30 minutes, tax included, depending on the date. On the official calendar '
      f'Tuesdays to Thursdays are mostly ¥{_etk_b["price"][0]:,}, and other days and holidays ¥{_etk_b["price"][1]:,}. {_ETK["over"]}.'),
     ('How many people fit in a boat? Can children row?',
      f'Up to {_etk_b["cap"]} people, {_ETK["kids_cap"]}, with a total weight of about {_etk_b["kg"]} kg. {_ETK["kids"]}.'),
     ("I couldn't book online. Can I buy on the day?",
      f'It depends on the date. {_ETK["full_note"]}. {_ETK["walkin_info"]}.'),
     ('Is there a cancellation fee?',
      f'{_ETK["cancel_old"]}. For boat dates from {_etk_d(_etk_newc, False)}: {_etk_cancel_txt}. {_ETK["cancel_rain"]}; '
      f'{_ETK["stop_refund"][0].lower() + _ETK["stop_refund"][1:]}.'),
     ('Do the boats run in the rain?',
      f'{_ETK["rain"]}. {_ETK["stop"]}. {_ETK["stop_notice"]}.'),
     ('Do day tours include the boat?',
      f"Many tours from Kumamoto and Fukuoka offer a plan with the boat, but {_ETK['p_note'][0].lower() + _ETK['p_note'][1:]}; "
      "if they can't get one, most refund ¥2,000 per person for the boat. Boat plans usually put 2 to 3 people in a boat, so if you join alone "
      'you share with other people on the tour.'),
     ('How do I get there from Kumamoto, Fukuoka or Miyazaki?',
      f'Kumamoto: the {_ETK["k_name"]} leaves Kumamoto Station at {_etk_t(_ek["go"][0][1])} and reaches Takachiho at {_ek["arr"]}; it comes back at '
      f'{_ek["back_dep"]}, and that is the only round trip of the day. Fukuoka: the {_ETK["f_name"]} leaves Hakata at {_etk_t(_ef["go"][1][1])} and arrives '
      f'at {_ef["arr"][0]}, ¥{_ef["fare"][0]:,} to ¥{_ef["fare"][1]:,}. Miyazaki: take the JR limited express from Miyazaki Airport to Nobeoka, then a bus '
      'of about 1 hour 20 to 30 minutes. From Takachiho Bus Center it is still about 2 km to the gorge.'),
     ('Do I need to book the Takachiho Kagura in the evening?',
      f'No. It is every night, {_etk_kg["time"].replace("～", " to ")}, ¥{_etk_kg["fare"]:,}, {_ETK["kg_kids"]}. {_ETK["kg_web"]}; '
      f'{_ETK["kg_door"][0].lower() + _ETK["kg_door"][1:]}. {_ETK["kg_off"]}.'),
    ]
    _etk_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _etk_faq]},
                         ensure_ascii=False)

    _etk_park = ''
    for _n, _p, _w in TKB['parking']:
        _en, _ew = _etk_pl(_n), _etk_pl(_w)
        if _en and _ew:
            _etk_park += f'<tr><td class="nm"><b>{_en}</b></td><td class="nm">¥{_p:,}</td><td class="nm">{_ew}</td></tr>'
    _etk_res_h = html.escape(TKB['src']['reserve'])
    _etk_boat_h = html.escape(TKB['src']['boat'])
    _etk_tx_until = _etk_D(TKB['taxi']['until'])

    write('en/miyazaki/takachiho-gorge/index.html',
      en_head(f'Takachiho Gorge Boat Booking: Opens {_etk_open} Days Ahead at {_etk_ot} Japan Time, ¥{_etk_b["price"][0]:,} to ¥{_etk_b["price"][1]:,} a Boat, and What If It Sells Out',
              'How to book the rowing boats at Takachiho Gorge: when booking opens, which date opens today, the price for each day, the new cancellation fees, '
              'on-site tickets, how many fit in a boat and the rules for children, getting there from Kumamoto, Fukuoka and Miyazaki, and the evening kagura.',
              '/miyazaki/takachiho-gorge/', '<script type="application/ld+json">' + _etk_ld + '</script>')
      + en_topnav('/miyazaki/takachiho-gorge/')
      + '<h1>Takachiho Gorge boats: how to book</h1>'
      + '<p class="lede">Takachiho Gorge is in the north of Miyazaki Prefecture. Rowing a small boat to the foot of Manai Falls is the best-known thing to do '
        "here, and the hardest to book. Rules and prices below are from the Takachiho Town Tourist Association and the official booking site, checked on "
        f'{TKB["checked"]}. Booking dates are recalculated every day, and all times are Japan time.</p>'
      + '<div class="tldr"><ul>' + _etk_tldr + '</ul></div>'
      + '<h2>Which boat date opens today</h2>'
      + f'<p class="lede">Booking opens at {_etk_ot} Japan time, {_etk_open} days before the boat date. Dates from '
        f'{_etk_d(_etk_today + datetime.timedelta(days=_etk_r["close_days"]))} to {_etk_d(_etk_first - datetime.timedelta(days=1))} have already opened, '
        'and the popular ones are mostly sold out.</p>'
      + f'<div class="tw"><table><tr><th>Booking opens<br><small>{_etk_ot} Japan time</small></th><th>Boat date you can book</th><th>One boat, 30 min</th><th>On-site tickets</th></tr>'
      + _etk_rows + '</table></div>'
      + f'<p class="disc">Prices and fully reserved days follow the tourist association\'s price calendar (version of {TKB["calendar_at"]} Japan time); '
        f'it only covers about three months at a time. {html.escape(_ETK["inspect_rule"])}.</p>'
      + '<h2>How much a boat costs</h2>'
      + f'<p class="lede">A boat for 30 minutes has only two prices: ¥{_etk_b["price"][0]:,} or ¥{_etk_b["price"][1]:,} (tax included), with up to '
        f'{_etk_b["cap"]} people per boat, so three people pay about ¥{_etk_b["price"][0] // 3:,} to ¥{_etk_b["price"][1] // 3:,} each. '
        f'These are the cheaper ¥{_etk_b["price"][0]:,} days; every other day is ¥{_etk_b["price"][1]:,}.</p>'
      + '<div class="tw"><table><tr><th>Month</th><th>' + f'¥{_etk_b["price"][0]:,} days' + '</th><th>Days</th></tr>'
      + _etk_mrows + '</table></div>'
      + f'<p class="disc">Prices from {_EN_MONTH[(_etk_cal_last + datetime.timedelta(days=1)).month - 1]} on haven\'t been announced yet. {html.escape(_ETK["over"])}.</p>'
      + '<h2>What you need to book</h2>'
      + '<ul class="lede">'
        + _etk_li('Booking site', _ETK['site'])
        + _etk_li('Payment', _ETK['pay'])
        + _etk_li('15 minutes', _ETK['hold'])
        + _etk_li('One boat per booking', _ETK['one'])
        + _etk_li('Membership', _ETK['member'])
        + _etk_li('Is it booked?', _ETK['done'])
        + _etk_li('Changing the date', _ETK['change'])
        + '</ul>'
      + "<p class=\"disc\">The official site doesn't say whether an overseas phone number or address is accepted; the form asks for the lead person's "
        'email, phone number, address and date of birth.</p>'
      + "<h2>If you can't get a boat</h2>"
      + '<ul class="lede">'
        + _etk_li('On-site tickets', _ETK['full_note'] + '. ' + _ETK['walkin_info'])
        + _etk_li(_ETK['bus_plan_name'], _ETK['bus_plan'])
        + _etk_li('Day tours', _ETK['p_note'] + "; if they can't get one, most refund ¥2,000 per person for the boat")
        + _etk_li('Skip the boat', _ETK['walk'])
        + '</ul>'
      + '<h2>Cancellations, rain and closures</h2>'
      + '<div class="tw"><table><tr><th>Boat date</th><th>Cancellation fee</th></tr>'
        f'<tr><td class="nm"><b>Before {_etk_d(_etk_newc, False)}</b></td><td class="nm">Free until 9:00 two days before, then 100%</td></tr>'
        f'<tr><td class="nm"><b>From {_etk_d(_etk_newc, False)}</b></td><td class="nm">'
        + '<br>'.join(f'{p}% from 9:00, {d} days before' for d, p in TKB['cancel_new']) + '</td></tr></table></div>'
      + "<p class=\"disc\">The new rules are only in the notice on the booking site's top page; the site's FAQ page still has the old wording. "
        'Go by the top-page notice.</p>'
      + '<ul class="lede">'
        + _etk_li('Rain', _ETK['rain'] + '; ' + _ETK['cancel_rain'][0].lower() + _ETK['cancel_rain'][1:])
        + _etk_li('Closures', _ETK['stop'])
        + _etk_li('How you find out', _ETK['stop_notice'])
        + _etk_li('Refunds', _ETK['stop_refund'])
        + '</ul>'
      + '<h2>Rules on the boat</h2>'
      + '<ul class="lede">'
        + _etk_li('How many', f'up to {_etk_b["cap"]} people per boat, {_ETK["kids_cap"]}, about {_etk_b["kg"]} kg in total')
        + _etk_li('Who can row', _ETK['kids'])
        + _etk_li('Hours', f'{_etk_b["hours"].replace("～", " to ")}, last reception {_etk_b["last"]}; {_ETK["last_note"]}')
        + _etk_li('Check-in', _ETK['where'])
        + _etk_li("Don'ts", _ETK['no'])
        + _etk_li('Life jackets', _ETK['vest'])
        + '</ul>'
      + '<h2>Getting there from Kumamoto, Fukuoka or Miyazaki</h2>'
      + '<div class="tw"><table><tr><th>From</th><th>Outbound</th><th>Return</th><th>Fare (adult, one way)</th></tr>'
        f'<tr><td class="nm"><b>Kumamoto</b><br><small>{html.escape(_ETK["k_name"])}</small></td>'
        f'<td class="nm">{_etk_k_go}<br>→ Takachiho {_ek["arr"]}</td>'
        f'<td class="nm">Takachiho {_ek["back_dep"]}<br>→ {_etk_k_back}</td>'
        f'<td class="nm">' + '<br>'.join(f'{_etk_pl(a) or a} ¥{p:,}' for a, p in _ek['fare']) + '</td></tr>'
        f'<tr><td class="nm"><b>Fukuoka</b><br><small>{html.escape(_ETK["f_name"])}</small></td>'
        f'<td class="nm">{_etk_f_go}<br>→ Takachiho {_ef["arr"][0]} / {_ef["arr"][1]}</td>'
        f'<td class="nm">Takachiho {_ef["back_dep"][0]} / {_ef["back_dep"][1]}<br>→ Hakata {_ef["back_arr"][0]} / {_ef["back_arr"][1]}</td>'
        f'<td class="nm">¥{_ef["fare"][0]:,} to ¥{_ef["fare"][1]:,}<br><small>by date</small></td></tr>'
        f'<tr><td class="nm"><b>Miyazaki</b><br><small>{html.escape(_ETK["m_name"])}</small></td>'
        f'<td class="nm">{_etk_m_easy}</td>'
        f'<td class="nm">{_etk_m_back}</td>'
        f'<td class="nm">JR ¥{_em["jr"]["free"]:,} (online ticket ¥{_em["jr"]["net"]:,})<br>plus bus about ¥{_em["bus"]:,}</td></tr>'
        '</table></div>'
      + '<ul class="lede">'
        + _etk_li('Kumamoto', f'{_ETK["k_note"]}; {_ETK["k_book"][0].lower() + _ETK["k_book"][1:]} (times as of {_ek["rev"]})')
        + _etk_li('Fukuoka', f'{_ETK["f_note"]}; {_ETK["f_book"][0].lower() + _ETK["f_book"][1:]}')
        + _etk_li('Miyazaki', f'{_ETK["m_jr_note"]}. The earliest option is {_etk_m_early}. {_ETK["m_bus_note"]}. {_ETK["m_note"]}')
        + _etk_li('The last 2 km', _ETK['last_mile'])
        + _etk_li('Driving', _ETK['parking_note'])
        + _etk_li('Shared taxi', f'until {_etk_d(_etk_tx_until, False)}: {_ETK["taxi"][0].lower() + _ETK["taxi"][1:]}')
        + '</ul>'
      + '<div class="tw"><table><tr><th>Car park</th><th>Per visit</th><th>To the boat reception</th></tr>'
        + _etk_park + '</table></div>'
      + '<h2>In the evening: Takachiho Kagura</h2>'
      + f'<p class="lede">If you stay in Takachiho, you can watch kagura (sacred dance) at Takachiho Shrine every night, '
        f'{_etk_kg["time"].replace("～", " to ")}, ¥{_etk_kg["fare"]:,} for adults, {_ETK["kg_kids"]}.</p>'
      + '<ul class="lede">'
        + _etk_li('Online booking', _ETK['kg_web'])
        + _etk_li('At the door', _ETK['kg_door'])
        + _etk_li('No performance', _ETK['kg_off'])
        + _etk_li('Cancellation fees', _ETK['kg_cancel'])
        + _etk_li('Seating', _ETK['kg_seat'] + '. ' + _ETK['kg_park'])
        + '</ul>'
      + (('<h2>Day tours from Kumamoto</h2>'
          f'<p class="lede">Some day tours offer a plan with the boat, so you don\'t have to fight for a booking yourself. But '
          f'{html.escape(_ETK["p_note"][0].lower() + _ETK["p_note"][1:])}, so check what happens if they can\'t get one before you book. '
          'The prices, plans and inclusions on booking platforms can change; the booking page is what counts.</p>' + _etk_ad) if _etk_ad else '')
      + f'<p class="lede">To book a boat yourself, use the <a href="{_etk_res_h}" target="_blank" rel="nofollow noopener" hreflang="ja">official booking site</a> '
        '(in Japanese).</p>'
      + faq_visible(_etk_faq, 'FAQ')
      + f'<p class="disc">Prices, times and rules are as given on each official site, such as the <a href="{_etk_boat_h}" target="_blank" rel="nofollow noopener" '
        'hreflang="ja">Takachiho Town Tourist Association</a> (in Japanese); this summary may miss something. This page is an independent summary of public '
        'information and has no connection with the Takachiho Town Tourist Association, Kyushu Sanko, Nishitetsu, Miyazaki Kotsu or JR Kyushu.</p>'
      + en_foot(bool(_etk_ad)))
    pages.append(('/en/miyazaki/takachiho-gorge/', 0.6))
