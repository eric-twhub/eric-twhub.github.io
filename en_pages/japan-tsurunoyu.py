# page: /japan-tsurunoyu/ | Tsurunoyu Onsen: booking, room prices and getting there | Tickets and attractions
# 乳頭溫泉鄉鶴之湯英文版。資料同 tsurunoyu.json；房價、空房快照日期、巴士時刻、湯めぐり號時刻表都直接讀 json，
# 只有中文說明文字在這個檔翻成英文（_ETS 以 json 欄位名對應、_ETS_ROOM／_ETS_N 以中文名對應）。
# _ETS_OF 是翻譯當時 tsurunoyu.json（不含 _ 開頭、checked、src_*、official）的雜湊。
# 英文頁不放台灣時間、台幣、雄獅（台灣旅行社）、飛秋田／花卷的機票與台灣向的互連；中文頁本來就沒有平台商品。
if os.path.exists('tsurunoyu.json'):
    # gen.py 後面的東洋ショー段也用 TS 這個名字（toyo-show.json），跑到這裡時 TS 已經被蓋掉，所以自己讀一次
    _ets_T = json.load(open('tsurunoyu.json', encoding='utf-8'))
    _ETS_OF = '8ef39f2c'
    _ets_src = {k: v for k, v in _ets_T.items() if not k.startswith('_') and not k.startswith('src_') and k not in ('checked', 'official')}
    _ets_h = hashlib.sha1(json.dumps(_ets_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ets_h != _ETS_OF:
        _en_todo.append(f'鶴之湯：tsurunoyu.json 改過（新雜湊 {_ets_h}），對照 en_pages/japan-tsurunoyu.py 更新英文後改 _ETS_OF')

    _ETS_ROOM = {
     '二號館、三號館': ('Buildings No. 2 and No. 3', 'the long-stay toji wing',
                   'Winter plan ¥12,210 per person for 2, ¥14,740 for 1 person',
                   'One 6-tatami room, shared toilet and washbasin; breakfast and dinner in the Honjin dining room'),
     '本陣 1～5 番': ('Honjin rooms 1 to 5', 'the thatched-roof row house',
                  'Winter plan from ¥16,060 per person for 2',
                  "Dinner by the irori hearth in your room, breakfast in the dining room; can't be booked for one person"),
     '一號館': ('Building No. 1', '',
              'No online plan in winter; summer plans from April 2027 from ¥17,930',
              'All 3 rooms are on the 2nd floor, including a large room; meals in the large hall; the online plan page says the rooms have been '
              'refitted with a toilet and washbasin'),
     '新本陣、東本陣': ('Shin-Honjin and Higashi-Honjin', '',
                  'Winter plan from ¥18,260 per person for 2; summer plans from April 2027 from ¥17,600',
                  'Shin-Honjin No. 5 and Higashi-Honjin Nos. 1 and 5 have an irori hearth, with dinner in the room; Shin-Honjin Nos. 1 to 4 and '
                  'Higashi-Honjin Nos. 2 and 3 eat in the large hall'),
    }
    _ETS_N = {
     # 源泉
     '白湯': ('Shiro-yu (白湯)', "the spring that feeds the mixed outdoor bath; the official site calls it the 'beauty bath'"),
     '黑湯': ('Kuro-yu (黒湯)', "the official site calls it the 'bath for fertility'"),
     '中之湯': ('Naka-no-yu (中の湯)', "the official site calls it the 'bath for the eyes'"),
     '瀧之湯': ('Taki-no-yu (滝の湯)', 'an utase-yu, where hot water pours down on you from above'),
     # 山之宿房型
     '古民家移築的房子': ('A relocated old farmhouse', 'a bedroom plus two connected tatami rooms'),
     '本地雜木蓋的房子': ('Built from local mixed timber', 'has a kotatsu (heated table)'),
     # 取消費期間
     '7～5 天前': ('7 to 5 days before', None), '4～3 天前': ('4 to 3 days before', None),
     '2 天前到前一天': ('2 days before to the day before', None), '當天': ('on the day', None),
     # 新幹線
     '東京': ('Tokyo', None), '仙台': ('Sendai', None), '盛岡': ('Morioka', None), '秋田': ('Akita', None),
    }
    _ETS = {
     'ota': ("Agoda and Trip.com also have booking pages for Tsurunoyu; this page hasn't checked whether rooms are really available there or which "
             'room types can be booked'),
     'history': ('It is the oldest of the eight inns in Nyuto Onsenkyo: Satake Yoshitaka, the second lord of the Akita domain, came here to take the waters '
                 'in 1638, and the thatched-roof Honjin is the row house where his guards stayed'),
     'honjin': ('The Honjin is a thatched-roof row house; the official site says that when the Akita lord Satake Yoshitaka came to take the waters, '
                'his guards stayed here'),
     'springs_note': 'All four springs rise within 50 m of each other, and each has a different type of water',
     'heating_note': ("In winter there's a heating charge of about ¥1,320 per room, which varies with fuel costs; the period shifts a little each "
                      'year, roughly October to May'),
     'includes': 'Yukata, towels and toothbrushes are provided',
     'card': "the official English and Traditional Chinese pages say only VISA and Mastercard are accepted",
     'pay': 'card',
     'instant': 'instant confirmation',
     'solo': "apart from Building No. 2, one person can't book",
     'kids': ('Elementary school children pay 80% of the adult price. Younger children: ¥5,390 with meals and bedding, ¥4,180 with meals only, '
              "¥1,210 with bedding only; a child with neither can't stay"),
     'snap_winter': ('for the winter plans (November to March), Building No. 2 only had Nov 16 left, the Honjin only Nov 19, and Shin-Honjin only '
                     'Nov 16 and 17; every day from December to March was unavailable'),
     'snap_summer': ('For the summer plans from April 2027 (Building No. 1 and Shin-Honjin), all of April was unavailable, the earliest free dates were '
                     "May 9 and May 11, and dates from May 12 weren't open yet"),
     'ya_where': 'Yama no Yado is about 1.5 km before Tsurunoyu along the forest road, a single-storey wooden building opened in Heisei 6 (1994)',
     'ya_book': 'phone or front-desk bookings only, with no online booking and no replies to email',
     'ya_ahead': 'bookings open 6 months ahead',
     'ya_note': 'There is no TV or air conditioning anywhere',
     'ya_note_en': ("The English page says the in-room baths use ordinary hot water, not hot spring water; the hot spring baths are separate indoor "
                    "baths for men and women and an outdoor bath you can book privately, and there's a free car to Tsurunoyu for bathing there"),
     'du_hours_src': 'official English and Traditional Chinese pages, and the Nyuto Onsen Association page',
     'du_crowd': "when it's crowded, entry may be limited or end early",
     'du_closed': ("Every Monday the baths are cleaned, so there's no day bathing; if Monday is a holiday, it moves to the nearest weekday"),
     'du_closed_union': "the Nyuto Onsen Association page instead says day visitors can't use the outdoor bath on Mondays",
     'du_rest': 'Rest in the entrance hall of Building No. 2; Honjin Nos. 6 and 7 are paid rest rooms',
     'du_locker': 'keep valuables in the coin lockers at the entrance to Building No. 2',
     'mx_what': ("The mixed outdoor bath (fed by the Shiro-yu spring) is Tsurunoyu's most famous; the official bath layout also shows a women-only outdoor bath"),
     'mx_towel': "The official English and Traditional Chinese pages say you can't wrap a towel around yourself in the bath",
     'mx_photo': 'The Traditional Chinese page says photography in the baths is forbidden',
     'mx_yuami': "The official site doesn't say whether bathing wear (yuami-gi, 湯浴み着) is allowed; ask the inn",
     'pickup': ("Tsurunoyu's official site says: when you reach Tazawako Station, phone the inn and tell them which bus you're taking, and the shuttle "
                'picks you up at the Alpa Komakusa bus stop; it only stops at Tsurunoyu, Yama no Yado and Alpa Komakusa. Ugo Kotsu\'s timetable also '
                'says people going to Tsurunoyu should contact the inn first and change to the shuttle at Alpa Komakusa'),
     'bus_note': "Some buses don't connect with the shinkansen, and road and weather conditions can delay buses",
     'taxi': 'About 30 minutes by taxi from Tazawako Station to Nyuto Onsen (Nyuto Onsen Association website)',
     'airport': ("From Akita Airport there's a shared taxi to Nyuto Onsen that you book ahead, the Airport Liner (エアポートライナー), "
                 'about 2 hours 10 minutes (Nyuto Onsen Association website)'),
     'yg_route': 'it runs from Tsurunoyu via Yama no Yado, Kyukamura, Taenoyu and Ogama to Ganiba, and back the same way',
     'yg_who': 'The official site only says to ask each inn who can ride and whether it costs anything',
     'yg_book': "only sold to guests of the seven inns in Nyuto Onsenkyo, at each inn's front desk, cash only",
     'yg_covers': 'one bath each at seven inns: Tsurunoyu, Taenoyu, Ganiba, Ogama, Magoroku, Kuroyu and Kyukamura',
    }

    def _ets_n(zh):
        e = _ETS_N.get(zh)
        if e is None:
            _en_todo.append(f'鶴之湯：「{zh}」沒有英文')
        return e

    _ets_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _ets_D = datetime.date.fromisoformat

    def _ets_d(d, y=None):
        if y is None:
            y = d.year != _ets_today.year
        return f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')

    def _ets_li(label, text):
        return f'<li><b>{label}</b>: {html.escape(text)}</li>'

    def _ets_hm(s):
        # '2 小時 55 分' → '2 h 55 min'；'40 分' → '40 min'
        m = re.match(r'(?:(\d+) 小時 ?)?(?:(\d+) 分)?$', s.strip())
        if not m:
            _en_todo.append(f'鶴之湯：時間「{s}」轉不出英文')
            return s
        return ' '.join(x for x in ((f'{m.group(1)} h' if m.group(1) else ''), (f'{m.group(2)} min' if m.group(2) else '')) if x)

    _ets_w, _ets_snap, _ets_ya = _ets_T['web'], _ets_T['web_snapshot'], _ets_T['yama']
    _ets_du, _ets_bus, _ets_yg = _ets_T['dayuse'], _ets_T['bus'], _ets_T['yumeguri']
    _ets_snap_d = _ets_D(_ets_snap['date'])
    _ets_far = _ets_D(_ets_snap['far'])
    _ets_cancel = ', '.join(f'{(_ets_n(w) or (w, None))[0]} {p}%' for w, p in _ets_w['cancel'])
    _ets_rooms = []
    for _r in _ets_T['rooms']:
        _e = _ETS_ROOM.get(_r['name'])
        if _e is None:
            _en_todo.append(f'鶴之湯：房型「{_r["name"]}」沒有英文')
            continue
        _ets_rooms.append((_r, _e))
    _ets_cheap = min(r['official'] for r in _ets_T['rooms'] if isinstance(r['official'], int))
    _ets_cheap_r = next(r for r in _ets_T['rooms'] if r['official'] == _ets_cheap)
    _ets_cheap_e = _ETS_ROOM.get(_ets_cheap_r['name'], ('', '', '', ''))
    _ets_honjin = next(r for r in _ets_T['rooms'] if r['name'].startswith('本陣'))
    _ets_yg_on = _ets_today <= _ets_D(_ets_yg['show_until'])

    def _ets_price(r):
        o = r['official']
        if isinstance(o, list):
            return f'¥{o[0]:,} to ¥{o[1]:,}'
        s = f'¥{o:,}'
        if r.get('official_solo'):
            s += f'<br><small>¥{r["official_solo"]:,} for one person</small>'
        return s

    _ets_snap_txt = f'When this site checked the online booking calendar on {_ets_d(_ets_snap_d, True)}'
    _ets_tel_h = _ets_T['tel_hours'].replace('～', ' to ')
    _ets_bus_rev = _ets_bus['rev'].replace(' 改正', '')
    _ets_bus_rev_e = f'revised {_ets_d(datetime.date(*map(int, _ets_bus_rev.split("/"))), True)}'

    _ets_tldr = (
        f'<li><b>The official site lists only two ways to book</b>: phone {_ets_T["tel"]} ({_ets_tel_h} Japan time), or the website of the Japan Association of '
        f'Secluded Hot Spring Inns (日本秘湯を守る会). The official site says it doesn\'t take bookings by email. {html.escape(_ETS["ota"])}.</li>'
        f'<li><b>In winter it is almost impossible to book online</b>: {html.escape(_ets_snap_txt)}, {html.escape(_ETS["snap_winter"])}.</li>'
        f'<li><b>The cheapest is {_ets_cheap_e[0]} ({_ets_cheap_e[1]}) at ¥{_ets_cheap:,} per person</b>, also the only room type one person can book; '
        f'the thatched-roof Honjin is ¥{_ets_honjin["official"]:,} per person.</li>'
        f'<li><b>You can bathe without staying</b>: ¥{_ets_du["fee"][0]} for adults, {_ets_du["hours"].replace("～", " to ")}, no day bathing on Mondays.</li>'
        f'<li><b>Getting there</b>: the Nyuto line bus from Tazawako Station takes {_ets_bus["to_alpa_min"]} minutes to Alpa Komakusa (¥{_ets_bus["fare_alpa"]}); '
        'phone Tsurunoyu first so its shuttle can meet you. If you get off at the Tsurunoyu Onsen Iriguchi stop instead, it\'s about a 50-minute walk.</li>')

    _ets_faq = [
     ('How do I book Tsurunoyu?',
      f'The official site lists only two ways: phone {_ets_T["tel"]} ({_ets_tel_h} Japan time), or the website of the Japan Association of Secluded Hot Spring '
      f'Inns. The official site says it doesn\'t take bookings by email. Online bookings get {_ETS["instant"]} and are paid by {_ETS["pay"]}. {_ETS["ota"]}.'),
     ('How far ahead can I book Tsurunoyu?',
      f"Tsurunoyu's official site doesn't say. {_ets_snap_txt}, the furthest date with rooms was {_ets_d(_ets_far, True)}; "
      f'for the Yama no Yado annex, the official site says {_ETS["ya_ahead"]}.'),
     ('How much is a night at Tsurunoyu?',
      'The official price list gives the price per person for two sharing, with dinner and breakfast: '
      + '; '.join(f'{e[0]} ' + (f'¥{r["official"][0]:,} to ¥{r["official"][1]:,}' if isinstance(r['official'], list) else f'¥{r["official"]:,}')
                  for r, e in _ets_rooms)
      + f'. {_ETS["heating_note"]}. Online plan prices don\'t exactly match the price list, so go by the booking screen; there is also a bathing tax of ¥{_ets_w["tax"]}.'),
     ('Can I stay at Tsurunoyu alone?',
      f'Yes, but only in {_ets_cheap_e[0]} ({_ets_cheap_e[1]}): the official site gives ¥{_ets_cheap_r.get("official_solo", 0):,} for one person. '
      f'Online it is the same: {_ETS["solo"]}.'),
     ('Can I bathe at Tsurunoyu without staying?',
      f'Yes: ¥{_ets_du["fee"][0]} for adults and ¥{_ets_du["fee"][1]} for children, {_ets_du["hours"].replace("～", " to ")}; towels are sold on site for '
      f'¥{_ets_du["towel"]}. {_ETS["du_closed"]}. {_ETS["du_crowd"][0].upper() + _ETS["du_crowd"][1:]}.'),
     ('Is Tsurunoyu mixed bathing?',
      f'{_ETS["mx_what"]}. {_ETS["mx_towel"]}, and {_ETS["mx_photo"][0].lower() + _ETS["mx_photo"][1:]}. {_ETS["mx_yuami"]}.'),
     ('How do I get to Tsurunoyu?',
      f'Take the Akita Shinkansen to Tazawako Station, then the Ugo Kotsu Nyuto line bus from outside the station, about {_ets_bus["to_alpa_min"]} minutes to '
      f'Alpa Komakusa, ¥{_ets_bus["fare_alpa"]}. {_ETS["pickup"]}. The Nyuto line runs about once an hour.'),
     ('What is the Honjin, and which rooms have an irori hearth?',
      f'{_ETS["honjin"]}. In Honjin rooms 1 to 5, dinner is served by the irori hearth in your room; '
      'Shin-Honjin No. 5 and Higashi-Honjin Nos. 1 and 5 also have one.'),
     ('How is Yama no Yado different from the main Tsurunoyu?',
      f'{_ETS["ya_where"]}. It costs ¥{min(x[1] for x in _ets_ya["rooms"]):,} to ¥{max(x[1] for x in _ets_ya["rooms"]):,} per person, '
      f'{_ETS["ya_book"]}. {_ETS["ya_note"]}.'),
     ('What is the Yumeguri-cho?',
      f'A pass for bathing around Nyuto Onsenkyo: {_ETS["yg_covers"]}. It is {_ETS["yg_book"]}, ¥{_ets_yg["price"][0]:,} for adults and '
      f'¥{_ets_yg["price"][1]:,} for children.'),
    ]
    _ets_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ets_faq]},
                         ensure_ascii=False)

    _ets_room_rows = ''.join(
        f'<tr><td class="nm"><b>{html.escape(e[0])}</b>' + (f'<br><small>{html.escape(e[1][0].upper() + e[1][1:])}</small>' if e[1] else '')
        + f'</td><td class="nm">{_ets_price(r)}</td><td class="nm">{html.escape(e[2])}</td><td class="nm">{html.escape(e[3])}</td></tr>'
        for r, e in _ets_rooms)
    _ets_ya_rows = ''
    for _a, _b, _c in _ets_ya['rooms']:
        _e = _ets_n(_a)
        if _e:
            _ets_ya_rows += f'<tr><td class="nm"><b>{_e[0]}</b></td><td class="nm">¥{_b:,}</td><td class="nm">{html.escape(_e[1])}</td></tr>'
    _ets_spr_rows = ''
    for _a, _b in _ets_T['springs']:
        _e = _ets_n(_a)
        if _e:
            _ets_spr_rows += f'<tr><td class="nm"><b>{_e[0]}</b></td><td class="nm">{html.escape(_e[1])}</td></tr>'
    _ets_shin = ', '.join(f'{(_ets_n(a) or (a,))[0]} {_ets_hm(b)}' for a, b in _ets_T['shinkansen'])
    _ets_bus_go = ''.join(f'<tr><td class="nm"><b>{a}</b></td><td class="nm">{b}</td></tr>' for a, b in _ets_bus['go'])
    _ets_bus_back = ''.join(f'<tr><td class="nm"><b>{a}</b></td><td class="nm">{b}</td></tr>' for a, b in _ets_bus['back'])

    def _ets_src(k, label):
        u = _ets_T[k]
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener">{label}</a>'

    _ets_see = ''.join(
        f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
        for z, t, s in (('/japan-ginzan-onsen/', '♨️ Ginzan Onsen in winter', 'Another snowy hot spring town in Tohoku'),
                        ('/japan-zao-juhyo/', '🌲 Zao snow monsters', 'Another Tohoku winter highlight'))
        if z in EN_PAGES)

    write('en/japan-tsurunoyu/index.html',
      en_head(f'Tsurunoyu Onsen: How to Book by Phone or Online, Honjin ¥{_ets_honjin["official"]:,} per Person, Day Bathing ¥{_ets_du["fee"][0]} and Getting There',
              'Tsurunoyu in Nyuto Onsenkyo, Akita: booking by phone or through the Japan Association of Secluded Hot Spring Inns, online availability, '
              'room types and prices, which rooms have an irori hearth, staying alone, day bathing hours and the Monday closure, mixed bathing rules, '
              'Nyuto line bus times and the shuttle, the Yama no Yado annex and the Yumeguri-cho pass.',
              '/japan-tsurunoyu/', '<script type="application/ld+json">' + _ets_ld + '</script>')
      + en_topnav('/japan-tsurunoyu/')
      + '<h1>Tsurunoyu Onsen: how to book and how to get there</h1>'
      + f'<p class="lede">Tsurunoyu (鶴の湯) is at the foot of Mt. Nyuto in Akita Prefecture. {html.escape(_ETS["history"])}. '
        "Room prices, booking methods and rules below are from Tsurunoyu's official site, the Japan Association of Secluded Hot Spring Inns and Ugo Kotsu, "
        f'checked on {_ets_T["checked"]}.</p>'
      + '<div class="tldr"><ul>' + _ets_tldr + '</ul></div>'
      + '<h2>How to book</h2>'
      + '<ul class="lede">'
        + _ets_li('By phone', f'{_ets_T["tel"]}, {_ets_tel_h} Japan time; the official site says it doesn\'t take bookings by email')
        + _ets_li('Online', f'through the Japan Association of Secluded Hot Spring Inns website, with {_ETS["instant"]}, paid by {_ETS["pay"]}; {_ETS["solo"]}; '
                  f'prices exclude the ¥{_ets_w["tax"]} bathing tax; check-in {_ets_w["checkin"].replace("～", " to ")}, check-out {_ets_w["checkout"]}')
        + _ets_li('Online cancellation fees', _ets_cancel)
        + _ets_li('Children', _ETS['kids'])
        + _ets_li('How far ahead', f"Tsurunoyu's official site doesn't say; for the Yama no Yado annex, the official site says {_ETS['ya_ahead']}")
        + '</ul>'
      + f'<p class="lede"><b>{html.escape(_ets_snap_txt)}</b>, {html.escape(_ETS["snap_winter"])}. {html.escape(_ETS["snap_summer"])}. '
        "On dates you can't book online, you can still try phoning.</p>"
      + '<h2>Room types and prices</h2>'
      + '<div class="tw"><table><tr><th>Room type</th><th>Official price<small> (per person, two sharing, dinner and breakfast)</small></th>'
        '<th>Online plans</th><th>Room and meals</th></tr>'
      + _ets_room_rows + '</table></div>'
      + f'<p class="disc">{html.escape(_ETS["heating_note"])}. {html.escape(_ETS["includes"])}; {html.escape(_ETS["card"])}. '
        "Online plan prices don't exactly match the official price list; go by what the booking screen shows.</p>"
      + '<h2>Yama no Yado annex</h2>'
      + f'<p class="lede">{html.escape(_ETS["ya_where"])}. Phone {_ets_T["tel_yama"]}; {html.escape(_ETS["ya_book"])}, and {html.escape(_ETS["ya_ahead"])}.</p>'
      + '<div class="tw"><table><tr><th>Room type</th><th>Per person, dinner and breakfast</th><th>Features</th></tr>' + _ets_ya_rows + '</table></div>'
      + f'<p class="disc">In winter there\'s an extra heating charge of ¥{_ets_ya["heating"]:,} per room. {html.escape(_ETS["ya_note"])}. '
        f'{html.escape(_ETS["ya_note_en"])}.</p>'
      + '<h2>Day bathing without staying</h2>'
      + '<ul class="lede">'
        + _ets_li('Price', f'¥{_ets_du["fee"][0]} for adults, ¥{_ets_du["fee"][1]} for children; towels sold on site for ¥{_ets_du["towel"]}')
        + _ets_li('Hours', f'{_ets_du["hours"].replace("～", " to ")} ({_ETS["du_hours_src"]}); {_ETS["du_crowd"]}')
        + _ets_li('Closed', f'{_ETS["du_closed"]}; {_ETS["du_closed_union"]}')
        + _ets_li('Resting and lockers', f'{_ETS["du_rest"]}; {_ETS["du_locker"]}')
        + '</ul>'
      + '<div class="tw"><table><tr><th>Spring</th><th>What the official site says</th></tr>' + _ets_spr_rows + '</table></div>'
      + f'<p class="disc">{html.escape(_ETS["springs_note"])}.</p>'
      + '<h2>Mixed bathing rules</h2>'
      + '<ul class="lede">'
        + _ets_li('Which bath', _ETS['mx_what'])
        + _ets_li('Towels', _ETS['mx_towel'])
        + _ets_li('Photos', _ETS['mx_photo'])
        + _ets_li('Bathing wear', _ETS['mx_yuami'])
        + '</ul>'
      + '<h2>Getting there</h2>'
      + '<div class="tw"><table><tr><th>Route</th><th>Time</th><th>Fare (adult)</th><th>Note</th></tr>'
        f'<tr><td class="nm"><b>Tazawako Station → Alpa Komakusa</b><br><small>Ugo Kotsu Nyuto line</small></td>'
        f'<td class="nm">About {_ets_bus["to_alpa_min"]} min</td><td class="nm">¥{_ets_bus["fare_alpa"]:,}</td>'
        "<td class=\"nm\">Phone first; Tsurunoyu's shuttle meets you here</td></tr>"
        f'<tr><td class="nm"><b>Tazawako Station → Tsurunoyu Onsen Iriguchi</b><br><small>Ugo Kotsu Nyuto line</small></td>'
        f'<td class="nm">About {_ets_bus["to_ent_min"]} min</td><td class="nm">¥{_ets_bus["fare_ent"]:,}</td>'
        '<td class="nm">About a 50-minute walk from the stop</td></tr>'
        '</table></div>'
      + '<ul class="lede">'
        + _ets_li('Shuttle', _ETS['pickup'])
        + _ets_li('Shinkansen to Tazawako Station', _ets_shin)
        + _ets_li('Taxi', _ETS['taxi'])
        + _ets_li('From Akita Airport', _ETS['airport'])
        + '</ul>'
      + f'<h3>Nyuto line timetable ({_ets_bus_rev_e})</h3>'
      + '<div class="tw"><table><tr><th>Leaves Tazawako Station</th><th>Arrives Alpa Komakusa</th></tr>' + _ets_bus_go + '</table></div>'
      + '<div class="tw"><table><tr><th>Leaves Alpa Komakusa</th><th>Arrives Tazawako Station</th></tr>' + _ets_bus_back + '</table></div>'
      + f'<p class="disc">{html.escape(_ETS["bus_note"])}. Times are from Ugo Kotsu\'s timetable PDF.</p>'
      + '<h2>Yumeguri-go bus and Yumeguri-cho pass</h2>'
      + (('<p class="lede">Nyuto Onsenkyo has a shuttle that loops between seven inns, the Yumeguri-go (湯めぐり号): '
          f'{html.escape(_ETS["yg_route"])}. {html.escape(_ETS["yg_who"])}.</p>'
          '<div class="tw"><table><tr><th>Leaves Tsurunoyu</th><th>Back at Tsurunoyu</th></tr>'
          + ''.join(f'<tr><td class="nm"><b>{a}</b></td><td class="nm">{b}</td></tr>' for a, b in zip(_ets_yg['dep'], _ets_yg['arr']))
          + '</table></div>'
          + f'<p class="disc">Winter timetable from {_ets_d(_ets_D(_ets_yg["from"]), True)}.</p>')
         if _ets_yg_on else
         '<p class="lede">Nyuto Onsenkyo has a shuttle that loops between seven inns, the Yumeguri-go (湯めぐり号). The winter timetable this page had '
         'has expired; check the Nyuto Onsen Association website for current times.</p>')
      + '<ul class="lede">'
        + _ets_li('Yumeguri-cho (湯めぐり帖)', f'{_ETS["yg_covers"]}; {_ETS["yg_book"]}; ¥{_ets_yg["price"][0]:,} for adults, ¥{_ets_yg["price"][1]:,} for children')
        + '</ul>'
      + f'<p class="lede">Book online on the {_ets_src("src_web", "Japan Association of Secluded Hot Spring Inns")} site (in Japanese), or see '
        f'{_ets_src("src_en", "the Tsurunoyu English page")} for phone, access and Yama no Yado.</p>'
      + f'<p class="disc">Sources (in Japanese unless noted): {_ets_src("src_heya", "Tsurunoyu room prices")}, {_ets_src("src_onsen", "baths")}, '
        f'{_ets_src("src_access", "access")}, {_ets_src("src_yama", "Yama no Yado")}, {_ets_src("src_en", "English page")} (in English), '
        f'{_ets_src("src_bus", "Nyuto line timetable")}, {_ets_src("src_fare", "fare table")}, {_ets_src("src_yumeguri", "Yumeguri-go timetable")}, '
        f'{_ets_src("src_union", "Nyuto Onsen Association")}.</p>'
      + faq_visible(_ets_faq, 'FAQ')
      + (f'<h2>See also</h2><div class="cities">{_ets_see}</div>' if _ets_see else '')
      + '<p class="disc">Prices, times and rules are as given on each official site; this summary may miss something. This page is an independent summary '
        'of public information and has no connection with Tsurunoyu or the Japan Association of Secluded Hot Spring Inns.</p>'
      + en_foot())
    pages.append(('/en/japan-tsurunoyu/', 0.6))
