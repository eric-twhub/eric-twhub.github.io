# page: /japan-asahiyama-zoo/ | Asahiyama Zoo: penguin walk times, winter hours and buses | Winter and seasonal events
# 旭山動物園英文版。資料同 asahiyama.json；日期、時間、票價、巴士班次都直接讀 json 當場算，
# 只有中文的說明文字在這個檔翻成英文（_EAS 以 json 欄位名對應、_EAS_WIN／_EAS_WHY 以中文字串對應）。
# _EAS_OF 是翻譯當時 asahiyama.json（不含 _ 開頭的註解與 checked）的雜湊：中文改了會印「英文版待更新」。
# 英文頁不放台幣、不放台灣出發的機票、不放 eSIM 與 /japan-bogo/ 的連結；KKday 22061 是中文頁本來就放的官方網路票。
if 'ASA' in globals():
    _EAS_OF = '782240cb'
    _eas_src = {k: v for k, v in ASA.items() if not k.startswith('_') and k != 'checked'}
    _eas_h = hashlib.sha1(json.dumps(_eas_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eas_h != _EAS_OF:
        _en_todo.append(f'旭山動物園：asahiyama.json 改過（新雜湊 {_eas_h}），對照 en_pages/japan-asahiyama-zoo.py 更新英文後改 _EAS_OF')

    _EAS = {
     'march': 'In March only the 11:00 walk runs, because the penguins start moulting',
     'season': "It only runs in the snowy season, from late December to mid-March, and starts once there's enough snow to make the path",
     'route': 'A round trip of about 500 m along the path between the penguin house and the area near the event hall, closest to the West Gate',
     'cancel': ("It can be cancelled or rerouted at short notice because of the weather, the snow, the penguins' condition or the state of the path. "
                'It may also be stopped if too many spectators break the rules'),
     'rules': ("No flash. Don't step onto the path, touch the penguins or throw snowballs. The penguins walk inside the red lines on the ground. "
               "No tripods where it's crowded"),
     'tip': ("Around the penguin house it gets very crowded just before and after the walk, "
             'which makes that a good time for the polar bear house and the other buildings'),
     'end_note': {'因為動物園 10 公里內發生高病原性禽流感提早結束':
                  'it ended early, on {d}, because of a highly pathogenic bird flu case within 10 km of the zoo'},
     'mogumogu': ('Feeding-time talks (mogumogu time, もぐもぐタイム) are only scheduled each morning; '
                  'the times are posted at each gate and in front of the information center'),
     'child_free': 'free for junior high school students and younger',
     'price_note': ("The ¥700 resident price is only for people who live in Asahikawa City, with ID; there's no discount for other Hokkaido residents. "
                    'There is no re-entry once you leave'),
     'omotenashi': ("If you're staying at a hotel or inn in Asahikawa City, you can buy an 'omotenashi ticket' (おもてなし券) for ¥1,000. "
                    "It's valid from noon on the first day to noon the next day, so you can go in on both days; show proof of your stay"),
     'pay': 'The ticket windows and machines take credit cards (including UnionPay), transport IC cards, Alipay and WeChat Pay',
     'web_what': "The zoo's official online ticket is sold through KKday, adult tickets only, ¥1,000",
     'web_note': ("It works the same as a regular admission ticket: it isn't a timed reservation and doesn't give priority entry. "
                  'You just walk straight to the ticket gate without queuing at the ticket window'),
     'web_together': "If you buy several, they can't be split up: everyone has to enter together on the same day",
     'web_gate': "Online tickets can't be used at the connecting gate from the Asahiyama Miura Garden",
     'web_refund': 'As a rule there are no cancellations, changes or refunds',
     'kk_use': 'QR code entry',
     'bus_stop': 'Stop 6 in front of Asahikawa Station',
     'bus_time': 'about 40 minutes',
     'bus_ic': ("The only IC cards accepted are the local Asaca and DoCARD; Suica, ICOCA and other nationwide transport IC cards don't work. "
                'You can tap a credit card (except on a few buses) or pay cash'),
     'bus_diff': 'Route 41 goes via 4-jo-dori and route 47 via 10-jo-dori, both to the zoo; route 42 is an express',
     'ap_line': 'Route 78 direct bus',
     'ap_days': ('In winter it only runs on weekends and national holidays when the zoo is open, '
                 'and every day during the Yuki-akari no Dobutsuen evening opening'),
     'ap_note': "no reservation needed, and it isn't timed to meet flights",
     'ap_taxi': 'A taxi takes about 25 minutes and costs about ¥6,000',
     'sp_jr': 'The JR limited express Lilac (ライラック) takes about 1 hour 30 minutes from Sapporo to Asahikawa; all seats are reserved',
     'sp_bus': ('The Highway Asahikawa bus (高速あさひかわ号) costs ¥2,500 one way for adults from Sapporo to Asahikawa and takes about '
                '2 hours 25 minutes in winter. You pay when you get off and can tap a card'),
     'sp_tour_name': "Hokkaido Chuo Bus's sightseeing tour, the Winter Asahiyama Zoo Day Course (冬の旭山動物園日帰りコース)",
     'sp_tour': 'It leaves Sapporo Station at 9:00 and is back in Sapporo at 18:56, with 12:25 to 15:30 at the zoo; ¥6,900 for adults, including admission',
     'sp_tour_note': ("It only reaches the zoo at 12:25, so you'll only see the 14:30 penguin walk, and in March, when only the morning walk runs, "
                      "you won't see one at all. It doesn't run when the expressway is closed by snow"),
     'sp_tour_off': 'no service Dec 30 to Jan 1',
    }
    _EAS_WHY = {'年底年初休園': 'New Year closure', '春季整備休園': 'spring maintenance closure'}
    _EAS_NIGHT = {'雪あかりの動物園': 'Yuki-akari no Dobutsuen (雪あかりの動物園, the zoo by snow light)'}
    _EAS_ROUTE = {'41': '41', '47': '47', '42 急行': '42 Express'}
    _EAS_ONLY = {'週末假日': 'weekends and holidays only'}
    _EAS_PLACE = {'旭川機場': 'Asahikawa Airport', '動物園': 'the zoo'}
    _EAS_WIN = {
     '防滑鞋': ('Non-slip shoes', 'The zoo is on a hillside with a lot of slopes, and it asks visitors to wear shoes with good grip'),
     '嬰兒車': ('Strollers', "Strollers aren't lent out in winter (only in summer), so bring your own"),
     '雪橇': ('Sleds', "Sleds aren't allowed into the zoo"),
     '冬天看不到的': ("What you can't see in winter",
                  "The zoo map marks the giraffe, flamingo, monkey and peafowl houses, among others, as closed in winter, and both children's play areas close for the winter"),
     '逛多久': ('How long to allow', 'The zoo says about 3 hours. It is all on a slope, so with breaks it takes longer; going round counterclockwise is the easiest route'),
     '吃東西': ('Food', "You can eat your own food in the rest areas or outdoors. The official site doesn't give the restaurants' winter hours"),
    }

    _eas_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _eas_D = datetime.date.fromisoformat
    _EAS_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _eas_d(d, wd=True, y=True):
        return (f'{_EAS_WD[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')

    def _eas_min(t):
        h, m = t.split(':')
        return int(h) * 60 + int(m)

    def _eas_t(t):
        # 08:40 → 8:40
        return t.lstrip('0') if t[:1] == '0' and t[1:2] != ':' else t

    def _eas_hrs(s):
        return s.replace('～', ' to ')

    def _eas_li(label, text):
        return f'<li><b>{label}</b>: {html.escape(text)}</li>'

    def _eas_range(s):
        # '2026-11-11～2027-04-07' → 'Nov 11, 2026 to Apr 7, 2027'
        a, b = s.split('～')
        return f'{_eas_d(_eas_D(a), False)} to {_eas_d(_eas_D(b), False)}'

    _eas_s = ASA['season']
    _eas_s_from, _eas_s_to = _eas_D(_eas_s['from']), _eas_D(_eas_s['until'])
    _eas_in_season = _eas_today <= _eas_s_to
    _eas_pg = ASA['penguin']
    _eas_t1, _eas_t2 = _eas_pg['times']
    _eas_start = _eas_D(_eas_pg['start']) if _eas_pg['start'] else None
    _eas_past = list(_eas_pg['past'])

    _eas_past_txt = ' and '.join(f'{_eas_d(_eas_D(p["start"]))} in the {p["season"].replace("～", "-")} season' for p in _eas_past)
    if _eas_start and _eas_start <= _eas_today:
        _eas_start_txt = f"This season's penguin walk started on {_eas_d(_eas_start)}"
    elif _eas_start:
        _eas_start_txt = f"The zoo has announced that this season's penguin walk starts on {_eas_d(_eas_start)}"
    else:
        _eas_start_txt = ("The zoo hasn't announced this season's start date yet; the official site says it will post it on its official social media "
                          f'once it is decided. It has to wait for enough snow: it started on {_eas_past_txt}')

    def _eas_endnote(p):
        if not p['end']:
            return ''
        n = _EAS['end_note'].get(p['end_note'], None) if p['end_note'] else ''
        if n is None:
            _en_todo.append(f'旭山動物園：企鵝散步 end_note「{p["end_note"]}」沒有英文')
            return f'; it ended on {_eas_d(_eas_D(p["end"]))}'
        return '; ' + n.format(d=_eas_d(_eas_D(p['end']))) if n else f'; it ended on {_eas_d(_eas_D(p["end"]))}'

    _eas_closed = []
    for _eas_c in ASA['closed']:
        if _eas_D(_eas_c['until']) < _eas_today:
            continue
        if _eas_c['why'] not in _EAS_WHY:
            _en_todo.append(f'旭山動物園：休園原因「{_eas_c["why"]}」沒有英文')
            continue
        _eas_closed.append(_eas_c)
    _eas_closed_txt = '; '.join(f'{_eas_d(_eas_D(c["from"]), True, False)} to {_eas_d(_eas_D(c["until"]), True, False)} ({_EAS_WHY[c["why"]]})'
                                for c in _eas_closed)
    _eas_n = ASA['night']
    _eas_night_on = _eas_D(_eas_n['until']) >= _eas_today and _eas_n['name'] in _EAS_NIGHT
    if _eas_n['name'] not in _EAS_NIGHT:
        _en_todo.append(f'旭山動物園：夜間開園「{_eas_n["name"]}」沒有英文')
    _eas_night_txt = (f'{_eas_d(_eas_D(_eas_n["from"]))} to {_eas_d(_eas_D(_eas_n["until"]))}: the {_EAS_NIGHT.get(_eas_n["name"], "")} '
                      f'evening opening, until {_eas_n["hours"].split("～")[1]} (last entry {_eas_n["last"]})')

    _eas_pr = ASA['price']
    _eas_new = ASA['price_new']
    _eas_new_on = _eas_today < _eas_D(_eas_new['from'])
    _eas_adult = _eas_pr['adult'] if _eas_new_on else _eas_new['adult']
    _eas_new_txt = (f'From {_eas_d(_eas_D(_eas_new["from"]), False)}, when the summer season opens, adult admission goes up to ¥{_eas_new["adult"]:,}'
                    if _eas_new_on else '')
    _eas_w = ASA['web']
    _eas_b = ASA['bus']
    _eas_ap = ASA['airport']
    _eas_sp = ASA['sapporo']

    # 中文頁同一套：抵達比散步早 20 分鐘以上、每天都有的最後一班
    def _eas_catch(t):
        ok = [r for r in _eas_b['out'] if _eas_min(r[2]) <= _eas_min(t) - 20 and not r[3]]
        return ok[-1] if ok else None
    _eas_c1 = _eas_catch(_eas_t1)
    _eas_c2 = _eas_catch(_eas_t2)
    _eas_lastback = _eas_b['back'][-1]

    def _eas_rt(r):
        e = _EAS_ROUTE.get(r)
        if e is None:
            _en_todo.append(f'旭山動物園：巴士路線「{r}」沒有英文')
            return r
        return e

    def _eas_bus_rows(rows):
        out = ''
        for r in rows:
            only = ''
            if r[3]:
                if r[3] not in _EAS_ONLY:
                    _en_todo.append(f'旭山動物園：巴士註記「{r[3]}」沒有英文')
                    continue
                only = f'<br><small>{_EAS_ONLY[r[3]]}</small>'
            out += f'<tr><td>{html.escape(_eas_rt(r[0]))}{only}</td><td>{_eas_t(r[1])}</td><td>{_eas_t(r[2])}</td></tr>'
        return out

    _eas_win = []
    for _eas_a, _eas_bb in ASA['winter']:
        if _eas_a not in _EAS_WIN:
            _en_todo.append(f'旭山動物園：冬天注意「{_eas_a}」沒有英文')
            continue
        _eas_win.append(_EAS_WIN[_eas_a])
    _eas_wd = {a: _EAS_WIN[a] for a, _ in ASA['winter'] if a in _EAS_WIN}

    _eas_kk = []
    if ASA.get('kkday', {}).get('id') == '22061':
        _eas_kk = [{'provider': 'kkday', 'id': '22061', 'url': 'https://www.kkday.com/en/product/22061',
                    'name': 'Asahiyama Zoo admission ticket', 'area': 'Asahikawa, Hokkaido', 'note': ''}]
    elif ASA.get('kkday'):
        _en_todo.append(f'旭山動物園：KKday 商品換成 {ASA["kkday"].get("id")}，英文頁先不放')
    _eas_ad = (adbox_tickets(_eas_kk, 'en_asahiyama', "The zoo's online ticket on KKday",
                             f"The zoo's own online ticket is sold by KKday; {_EAS['kk_use']}, no refunds",
                             "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _eas_kk else '')

    _eas_ap_t = _eas_ap['times']
    _eas_faq = [
     ('What time is the penguin walk at Asahiyama Zoo?',
      f'Twice a day, at {_eas_t1} and {_eas_t2}. {_EAS["march"]}. {_EAS["season"]}. {_EAS["cancel"]}.'),
     ('When does the penguin walk start this winter?',
      f'{_eas_start_txt}.'),
     ('What are the winter opening hours?',
      f'The winter season runs from {_eas_d(_eas_s_from)} to {_eas_d(_eas_s_to)}, {_eas_hrs(_eas_s["hours"])}, last entry {_eas_s["last"]}.'
      + (f' Closed {_eas_closed_txt}.' if _eas_closed else '')
      + (f' {_eas_night_txt}.' if _eas_night_on else '')),
     ('How much is admission, and do I need to buy ahead?',
      f'¥{_eas_adult:,} for adults, {_EAS["child_free"]}.' + (f' {_eas_new_txt}.' if _eas_new_on else '')
      + f' No need to buy ahead: {_EAS["web_what"][0].lower() + _EAS["web_what"][1:]}. {_EAS["web_note"]}. {_EAS["web_refund"]}.'),
     ('How do I get there from Asahikawa Station? Can I use Suica?',
      f'Take route 41 or 47 (or the route 42 express) from {_EAS["bus_stop"]}; it takes {_EAS["bus_time"]} and costs ¥{_eas_b["fare"][0]} for adults. '
      f'{_EAS["bus_ic"]}.'),
     ('Can I go straight from Asahikawa Airport?',
      f'The {_EAS["ap_line"]}: {_EAS["ap_days"][0].lower() + _EAS["ap_days"][1:]}. It leaves the airport at {_eas_t(_eas_ap_t[0][1])} and reaches the zoo at {_eas_t(_eas_ap_t[0][3])}; '
      f'the return leaves the zoo at {_eas_t(_eas_ap_t[1][1])}. ¥{_eas_ap["fare"][0]} for adults, {_EAS["ap_note"]}. {_EAS["ap_taxi"]}.'),
     ('Can I do it as a day trip from Sapporo?',
      f'Yes. {_EAS["sp_jr"]}. {_EAS["sp_bus"]}. There is also {_EAS["sp_tour_name"]}: '
      f'{_EAS["sp_tour"][0].lower() + _EAS["sp_tour"][1:]}. But {_EAS["sp_tour_note"][0].lower() + _EAS["sp_tour_note"][1:]}.'),
     ('What should I know for a winter visit?',
      ' '.join(f'{a}: {b}.' for a, b in _eas_win[:3])),
    ]
    if '逛多久' in _eas_wd:
        _eas_faq.append(('How long should I allow?', _eas_wd['逛多久'][1] + '.'))
    _eas_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _eas_faq]},
                         ensure_ascii=False)

    _eas_y = f'{_eas_s_from.year}-{str(_eas_s_to.year)[2:]}'
    _eas_tour_h = html.escape(_eas_sp['tour_url'])
    _eas_bus_h = html.escape(ASA['src_bus'])
    _eas_of_h = html.escape(ASA['src_winter'])
    _eas_see = ''.join(
        f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
        for z, t, s in (('/hakodate/christmas-fantasy/', '🎄 Hakodate Christmas Fantasy', 'The same Hokkaido trip in December'),
                        ('/sapporo/snow-festival/', '❄️ Sapporo Snow Festival', 'The same Hokkaido trip in February'),
                        ('/japan-ryuhyo-monogatari/', '🧊 Ryuhyo Monogatari drift-ice train', 'Further east from Asahikawa, to Abashiri'))
        if z in EN_PAGES)

    write('en/japan-asahiyama-zoo/index.html',
      en_head(f'Asahiyama Zoo Penguin Walk {_eas_y}: Times ({_eas_t1} and {_eas_t2}), Winter Hours, Buses from Asahikawa and Tickets',
              f'Asahiyama Zoo\'s penguin walk runs at {_eas_t1} and {_eas_t2} daily in the snowy season, late December to mid-March. '
              'Winter opening hours and closures, the start date, admission, bus times from Asahikawa Station and the airport, '
              'getting there from Sapporo, and winter tips, from official sources.',
              '/japan-asahiyama-zoo/', '<script type="application/ld+json">' + _eas_ld + '</script>')
      + en_topnav('/japan-asahiyama-zoo/')
      + f'<h1>Asahiyama Zoo penguin walk {_eas_y}: times, winter hours and buses</h1>'
      + '<p class="lede">Asahiyama Zoo is in Asahikawa, Hokkaido. Its best-known winter sight is the penguin walk, when king penguins '
        'march in a line across the snow. Times and prices below are from the zoo\'s official site (run by Asahikawa City), and bus times from '
        f'the Asahikawa Denkikido winter timetable, checked on {ASA["checked"]}. Dates update every day.</p>'
      + '<div class="tldr"><ul>'
        f'<li><b>Penguin walk daily at {_eas_t1} and {_eas_t2}</b>: {html.escape(_EAS["march"][0].lower() + _EAS["march"][1:])}. {html.escape(_eas_start_txt)}.</li>'
        + (f'<li><b>Winter hours {_eas_hrs(_eas_s["hours"])}</b>: last entry {_eas_s["last"]}, {_eas_d(_eas_s_from, False, False)} to {_eas_d(_eas_s_to, False, False)}.'
           + (f' Closed {html.escape(_eas_closed_txt)}.' if _eas_closed else '') + '</li>' if _eas_in_season else
           "<li><b>This winter season has ended.</b> Check the official site for next season's dates.</li>")
        + f'<li><b>Adults ¥{_eas_adult:,}</b>, {_EAS["child_free"]}. No booking needed; you can buy at the gate.</li>'
        + (f'<li><b>About 40 minutes by bus from Asahikawa Station</b>: for the {_eas_t1} walk, the last bus to take is the {_eas_t(_eas_c1[1])} '
           f'route {html.escape(_eas_rt(_eas_c1[0]))} (arrives {_eas_t(_eas_c1[2])}). Suica doesn\'t work; pay cash or tap a card.</li>' if _eas_c1 else '')
        + (f'<li><b>{html.escape(_eas_night_txt)}</b>.</li>' if _eas_night_on else '')
        + '</ul></div>'
      + '<h2>The penguin walk</h2><ul class="lede">'
        + _eas_li('Times', f'Daily at {_eas_t1} and {_eas_t2}; {_EAS["march"][0].lower() + _EAS["march"][1:]}')
        + _eas_li('Season', _EAS['season'])
        + _eas_li('This season', _eas_start_txt)
        + ''.join(_eas_li(f'{p["season"].replace("～", "-")} season', f'Started on {_eas_d(_eas_D(p["start"]))}' + _eas_endnote(p)) for p in _eas_past)
        + _eas_li('Route', _EAS['route'])
        + _eas_li('When it is cancelled', _EAS['cancel'])
        + _eas_li('Watching rules', _EAS['rules'])
        + _eas_li('Tip', _EAS['tip'])
        + '</ul>'
      + f'<p class="disc">{html.escape(_EAS["mogumogu"])}.</p>'
      + '<h2>Winter opening hours and closures</h2><ul class="lede">'
        + _eas_li('Winter season', f'{_eas_d(_eas_s_from)} to {_eas_d(_eas_s_to)}, {_eas_hrs(_eas_s["hours"])}, last entry {_eas_s["last"]}')
        + ''.join(_eas_li('Closed', f'{_eas_d(_eas_D(c["from"]))} to {_eas_d(_eas_D(c["until"]))} ({_EAS_WHY[c["why"]]})') for c in _eas_closed)
        + (_eas_li('Evening opening', _eas_night_txt) if _eas_night_on else '')
        + '</ul>'
      + '<h2>Tickets</h2><ul class="lede">'
        + f'<li><b>Adults ¥{_eas_adult:,}</b>, {_EAS["child_free"]}.' + (f' {html.escape(_eas_new_txt)}.' if _eas_new_on else '') + '</li>'
        + _eas_li('Other tickets', _EAS['price_note'])
        + _eas_li('Staying in Asahikawa', _EAS['omotenashi'])
        + _eas_li('Payment', _EAS['pay'])
        + _eas_li('Online ticket', f'{_EAS["web_what"]}. {_EAS["web_note"]}')
        + _eas_li('Online ticket limits', f'{_EAS["web_together"]}. {_EAS["web_gate"]}. {_EAS["web_refund"]}')
        + '</ul>'
      + '<p class="disc">Buying at the gate costs the same as the online ticket; the online ticket only saves you the queue at the ticket window.</p>'
      + _eas_ad
      + '<h2>By bus from Asahikawa Station</h2><ul class="lede">'
        + _eas_li('Bus stop', f'{_EAS["bus_stop"]}, {_EAS["bus_time"]}, ¥{_eas_b["fare"][0]} for adults and ¥{_eas_b["fare"][1]} for children')
        + _eas_li('Payment', _EAS['bus_ic'])
        + _eas_li('Routes', _EAS['bus_diff'])
        + (_eas_li(f'For the {_eas_t1} walk', f'the last bus to take is the {_eas_t(_eas_c1[1])} route {_eas_rt(_eas_c1[0])}, arriving {_eas_t(_eas_c1[2])}') if _eas_c1 else '')
        + (_eas_li(f'For the {_eas_t2} walk', f'the last bus to take is the {_eas_t(_eas_c2[1])} route {_eas_rt(_eas_c2[0])}, arriving {_eas_t(_eas_c2[2])}') if _eas_c2 else '')
        + _eas_li('Last bus back', f'route {_eas_rt(_eas_lastback[0])} leaving the zoo at {_eas_t(_eas_lastback[1])}, reaching Asahikawa Station at {_eas_t(_eas_lastback[2])}')
        + '</ul>'
      + '<p class="disc">"The last bus to take" gets you there at least 20 minutes before the walk starts, to leave time to buy a ticket and walk '
        'to the penguin house. Only buses that run every day are counted.</p>'
      + '<h3>Outbound (Asahikawa Station to the zoo)</h3>'
      + '<div class="tw narrow"><table><tr><th>Route</th><th>Leaves the station</th><th>Arrives at the zoo</th></tr>'
        + _eas_bus_rows(_eas_b['out']) + '</table></div>'
      + '<h3>Return (the zoo to Asahikawa Station)</h3>'
      + '<div class="tw narrow"><table><tr><th>Route</th><th>Leaves the zoo</th><th>Arrives at the station</th></tr>'
        + _eas_bus_rows(_eas_b['back']) + '</table></div>'
      + f'<p class="disc">Buses with no note run every day. The timetable is valid {_eas_range(_eas_b["valid"])}. Source: '
        f'<a href="{_eas_bus_h}" target="_blank" rel="nofollow noopener" hreflang="ja">Asahikawa Denkikido</a> (in Japanese). '
        'The 9:35 route 42 express starts from 7-jo Showa-dori at 9:25. Route 42 doesn\'t run on days the zoo is closed.</p>'
      + '<h2>Direct from Asahikawa Airport</h2><ul class="lede">'
        + _eas_li(_EAS['ap_line'], _EAS['ap_days'])
        + ''.join(_eas_li(f'Leaves {_EAS_PLACE.get(a, a)} at {_eas_t(b)}', f'arrives at {_EAS_PLACE.get(c, c)} at {_eas_t(d)}') for a, b, c, d in _eas_ap_t)
        + _eas_li('Fare', f'¥{_eas_ap["fare"][0]} for adults and ¥{_eas_ap["fare"][1]} for children; {_EAS["ap_note"]}')
        + _eas_li('Taxi', _EAS['ap_taxi'])
        + '</ul>'
      + '<h2>From Sapporo</h2><ul class="lede">'
        + _eas_li('JR', _EAS['sp_jr'] + '. Then take the bus above')
        + _eas_li('Highway bus', _EAS['sp_bus'])
        + f'<li><b>Day-trip bus tour</b>: {html.escape(_EAS["sp_tour_name"])}. {html.escape(_EAS["sp_tour"])}. '
          f'{html.escape(_EAS["sp_tour_note"])}. It runs {_eas_range(_eas_sp["tour_period"].split("，")[0])}, {_EAS["sp_tour_off"]}. '
          f'<a href="{_eas_tour_h}" target="_blank" rel="nofollow noopener" hreflang="ja">Chuo Bus official site</a> (in Japanese)</li>'
        + '</ul>'
      + '<h2>Winter tips</h2><ul class="lede">'
        + ''.join(_eas_li(a, b) for a, b in _eas_win)
        + '</ul>'
      + faq_visible(_eas_faq, 'FAQ')
      + (f'<h2>See also</h2><div class="cities">{_eas_see}</div>' if _eas_see else '')
      + f'<p class="disc">Times, prices and rules are as given on the <a href="{_eas_of_h}" target="_blank" rel="nofollow noopener" hreflang="ja">'
        'Asahiyama Zoo official site</a> (in Japanese); this summary may miss something. This page is an independent summary of public information '
        'and has no connection with the zoo.</p>'
      + en_foot(bool(_eas_ad)))
    pages.append(('/en/japan-asahiyama-zoo/', 0.6))
