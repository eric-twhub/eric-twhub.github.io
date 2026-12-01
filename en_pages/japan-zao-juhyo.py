# page: /japan-zao-juhyo/ | Zao snow monsters: ropeway, light-up nights and snowcats | Winter and seasonal events
# 藏王樹冰英文版。資料同 zao.json，日期、生長期、開賣日沿用中文區塊算好的 _zo_* 變數。
# 英文翻譯放在 _EZO_T（中文原句 → 英文），中文改了對不到的那一句英文頁先不放，並列進「英文版待更新」。
# _EZO_OF 是翻譯當時 zao.json（不含 _ 開頭的說明欄與 checked）的雜湊。
# 不放：台幣換算、Klook 夜間團、仙台機票、台灣平台的叫法；KKday 兩團改用英文商品頁。
if 'ZO' in globals():
    _EZO_OF = 'd43ac5b6'
    _ezo_src = {k: v for k, v in ZO.items() if not k.startswith('_') and k != 'checked'}
    _ezo_h = hashlib.sha1(json.dumps(_ezo_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ezo_h != _EZO_OF:
        _en_todo.append(f'藏王樹冰：zao.json 改過（新雜湊 {_ezo_h}），對照 _EZO_T 更新英文後改 _EZO_OF')

    _EZO_T = {
     # phases
     '樹開始被雲裡的過冷水滴和雪包住': 'the trees start to get coated by supercooled water droplets from the clouds and by snow',
     '迎風面長出「蝦尾巴」，積雪越來越厚': "'shrimp tails' (ebi no shippo) of ice grow on the windward side and the snow builds up",
     '結冰和積雪最旺，長成大型樹冰': 'icing and snowfall are at their heaviest and the trees grow into large snow monsters',
     '氣溫上升變細，下雨可能一下子垮掉': 'they thin out as it gets warmer, and rain can bring them down all at once',
     '初期': 'early stage', '成長期': 'growing stage', '最盛期': 'peak', '衰退期': 'declining stage',
     # ropeway
     '小孩是小學生，國中以上算大人': 'Child fares are for elementary school children; from junior high school age you pay the adult fare',
     '從藏王山麓站搭山麓線到樹冰高原站（約 7 分鐘），換山頂線到地藏山頂站（約 10 分鐘）；樹冰在山頂站一帶':
        'From Zao Sanroku Station, ride the Sanroku Line to Juhyo Kogen Station (about 7 minutes), then change to the Sancho Line '
        'for Jizo Sancho Station (about 10 minutes). The snow monsters are around the summit station',
     '退票每張收 100 円手續費': 'refunds cost a ¥100 fee per ticket',
     '官網有網路預約（Asoview），買的人在藏王山麓站走優先通道':
        'The official site sells tickets online (through Asoview), and online buyers use a priority lane at Zao Sanroku Station',
     '優先只適用山麓線上行（藏王山麓站到樹冰高原站），其他區間照一般隊伍排；票上的時間只是參考，不保證那個時間搭得到；太擠時可能停止優先通道':
        'the priority lane only applies to the Sanroku Line going up (Zao Sanroku Station to Juhyo Kogen Station), and other sections use the normal line; '
        "the time on the ticket is only a guide, not a guaranteed ride; the priority lane may be suspended when it's very crowded",
     '除了纜車停駛，買了不能取消也不能退': "online tickets can't be cancelled or refunded unless the ropeway stops running",
     '11/12 查時售票頁顯示目前沒有在賣的票': 'when checked on Nov 12, the ticket page said nothing was on sale yet',
     '樹冰高原站是滑雪場，滑雪的人另有只到樹冰高原站的單程網路票，要另外買當天的吊椅券':
        'Juhyo Kogen Station is a ski area. Skiers can buy a separate one-way online ticket to Juhyo Kogen Station only, and need a day lift ticket on top',
     # lightup
     '小孩 6～11 歲': 'children 6 to 11',
     '不能帶雪板上去；天候不佳或樹冰倒塌會停辦；20 人以上團體要預約；晚上只能在車站附近看':
        "you can't take snowboards up; it's cancelled in bad weather or if the snow monsters collapse; groups of 20 or more must book; "
        'at night you can only view from around the station',
     '山頂約零下 10 度，官網提醒要穿到最保暖': "It's about -10°C at the summit, and the official site says to dress as warmly as you can",
     # cruiser
     '樹冰幻想回廊': 'Juhyo Genso Kairo',
     '小孩 1 歲到小學生': 'children from age 1 through elementary school',
     '山麓線來回加夜間雪上車': 'Sanroku Line round trip plus the night snowcat',
     '約 70～80 分鐘，其中雪上車約 30 分鐘': 'about 70 to 80 minutes in all, about 30 of them on the snowcat',
     '出發前 20 分鐘到藏王山麓站櫃台集合': 'check in at the Zao Sanroku Station counter 20 minutes before departure',
     '從樹冰高原站出發，開到山頂線 4 號支柱上方再折返，不會到地藏山頂站':
        "it leaves from Juhyo Kogen Station, goes up to above Tower 4 of the Sancho Line and turns back; it doesn't reach Jizo Sancho Station",
     '完全預約制，只能從官網的預約連結訂，不接電話': "it's reservation-only, booked only through the link on the official site, with no phone bookings",
     '樹冰倒塌時停辦': "It's cancelled if the snow monsters collapse",
     # sumikawa
     '宮城縣藏王町，マウンテンフィールド宮城蔵王すみかわ滑雪場':
        'the Mountain Field Miyagi Zao Sumikawa ski area (マウンテンフィールド宮城蔵王すみかわ) in Zao town, Miyagi Prefecture',
     '約 1 小時 40 分到 2 小時：到樹冰原單程約 45 分鐘，下車散步約 10 分鐘':
        'the tour takes about 1 hour 40 minutes to 2 hours: about 45 minutes each way to the field of snow monsters, and about 10 minutes to walk around',
     '小孩是小學生以下，2 歲以下不佔位坐大人腿上免費':
        "child fares cover elementary school age and younger; under-2s ride free on an adult's lap without their own seat",
     '當天在現場付，現金或信用卡': 'On the day, on site, in cash or by credit card',
     '票價含行程中的防寒雪靴租借，當天在專用櫃台說': 'The fare includes insulated snow boots for the tour; ask at the dedicated counter on the day',
     '出發前 30 分鐘集合': '30 minutes before departure',
     '2026/11/1 起電話預約（0224-85-3055，10:00～15:00）；當天有空位也可以打電話或在現場報名':
        'By phone from Nov 1, 2026 (0224-85-3055, 10:00 to 15:00); if seats are left on the day, you can also call or sign up on site',
     '3 天前': '3 days before', '2 天前': '2 days before', '前一天': 'the day before', '當天': 'on the day',
     '車輛故障或天候不佳會改路線或停駛；樹冰是天然的，上車後就算沒看到也不退費':
        "The route may change, or the tour may be cancelled, if the vehicle breaks down or the weather is bad. The snow monsters are natural, "
        "so there's no refund once you've boarded, even if you don't see any",
     '日本旅行社的行程常把這台雪上車叫「ワイルドモンスター号」，台灣的平台多半寫成「雪怪車」':
        'Japanese travel agencies often call this snowcat the Wild Monster (ワイルドモンスター号)',
     'JR 仙台站東口的觀光・送迎巴士乘車處，從站內綜合觀光案內所走約 5 分鐘':
        "it leaves from the tour and shuttle bus stop at the East Exit of JR Sendai Station, about 5 minutes' walk from the tourist information center in the station",
     '預約制，電話和雪上車同一支；只賣當天來回；5 分鐘前到，上車核對預約姓名':
        'booking required, on the same phone number as the snowcat; only same-day round trips are sold; be there 5 minutes early, '
        'and your name is checked against the booking as you board',
     # bus_yamagata
     '約 36 分鐘': 'About 36 minutes',
     '9:20～16:20 每小時 20 分一班': 'hourly at 20 past the hour from 9:20 to 16:20',
     '山形站前 1 號乘車處': 'From stop 1 in front of Yamagata Station',
     '終點是藏王溫泉巴士總站，不是纜車站': 'the bus ends at Zao Onsen Bus Terminal, not at the ropeway station',
     '2026/4/1 改正': 'revised April 1, 2026',
     # bus_sendai_prev
     '2025/12/20～2026/3/15': 'It ran Dec 20, 2025 to Mar 15, 2026',
     '仙台站東口 76 號 8:00、9:00 發（週末假日加開 10:00），約 1 小時 25 分到藏王溫泉巴士總站':
        'from stop 76 at the East Exit of Sendai Station at 8:00 and 9:00 (plus 10:00 on weekends and holidays), about 1 hour 25 minutes to Zao Onsen Bus Terminal',
     '藏王溫泉 15:30、16:30 發（週末假日加開 17:30）': 'back from Zao Onsen at 15:30 and 16:30 (plus 17:30 on weekends and holidays)',
     '座位指定預約制，宮城交通電話 022-261-5333，一個月前 9:00 開始訂':
        'reserved seats only, booked through Miyagi Kotsu on 022-261-5333 from 9:00 one month ahead',
     # KKday
     '仙台出發，銀山溫泉加山形側藏王樹冰，含午餐': 'From Sendai: Ginzan Onsen and the snow monsters on the Yamagata side, lunch included',
     '含藏王纜車票（訂不到時改搭藏王中央纜車）': 'Zao Ropeway ticket included (the Zao Chuo Ropeway is used instead if it can\'t be booked)',
     '銀山溫泉接駁車約 1,000 円自付': 'You pay the Ginzan Onsen shuttle bus yourself, about ¥1,000',
     '5 天前免費取消': 'Free cancellation up to 5 days before',
     '仙台出發，宮城側雪怪車加金蛇水神社、秋保大瀑布，最早 2026/12/22 出發':
        'From Sendai: the snowcat on the Miyagi side, plus Kanahebisui Shrine and Akiu Great Falls; first departure Dec 22, 2026',
     '費用包含寫「景點門票」，行程裡要付費的只有雪怪車':
        "The 'included' list says 'attraction tickets'; the only paid attraction on the itinerary is the snowcat",
     '午餐自理': 'Lunch not included',
     '8 天前免費取消，10 人成團': 'Free cancellation up to 8 days before; needs at least 10 people to run',
    }

    def _ezo_t(s):
        e = _EZO_T.get(s)
        if e is None:
            _en_todo.append(f'藏王樹冰：「{s[:20]}」沒有英文')
        return e

    def _ezo_tt(s):
        return html.escape(_ezo_t(s) or '')

    _EZO_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _ezo_md(d, wd=True):
        return (f'{_EZO_WD[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}'

    def _ezo_ymd(d):
        return f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if d.year != _zo_today.year else '')

    def _ezo_rng(f, u):
        return f'{_ezo_ymd(_zo_D(f))} to {_ezo_ymd(_zo_D(u))}'

    def _ezo_hm(s):
        return s.replace('～', ' to ')

    def _ezo_cap(s):
        return s[:1].upper() + s[1:]

    def _ezo_y(p):
        return f'¥{p:,}'

    def _ezo_and(xs):
        xs = list(xs)
        return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]

    def _ezo_lk(u, t, lang='ja'):
        return (f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>'
                + (' (in Japanese)' if lang == 'ja' else ''))

    def _ezo_sale(d):
        s = d - datetime.timedelta(days=_zo_open_days)
        if _zo_today > s:
            return 'On sale now; check seats on the booking page'
        if _zo_today == s:
            return f'On sale today from {_zo_cr["open_time"]}'
        return f'On sale {_ezo_md(s)}, {_zo_cr["open_time"]}'

    _ezo_crn = _ezo_t(_zo_cr['name']) or 'the night snowcat'
    _ezo_late = (', '.join(_zo_late_deps[:-1]) + ' or ' + _zo_late_deps[-1] if len(_zo_late_deps) > 1 else ''.join(_zo_late_deps))

    # 今天的生長期
    if _zo_phase:
        _ezo_ph = next(p for p in ZO['phases'] if p[2] == _zo_phase[0])
        _ezo_now = (f"It's {_EN_MONTH[_zo_today.month - 1]} now, the snow monsters' {_ezo_t(_ezo_ph[2]) or ''}: {_ezo_t(_ezo_ph[3]) or ''}"
                    + ('' if _zo_phase[0] == _zo_peak[2] else f'. The official site says {_EN_MONTH[_zo_peak[0] - 1]} is the peak'))
    else:
        _ezo_now = "It isn't snow monster season now: they start forming in November and are biggest in February"

    _ezo_tldr = f'<li><b>{html.escape(_ezo_now)}.</b></li>'
    if _zo_today <= _zo_lu_until:
        _ezo_tldr += (f'<li><b>The light-up runs on only {len(_zo_lu_dates)} nights</b>, on selected dates from '
                      f'{_ezo_ymd(_zo_lu_from)} to {_ezo_ymd(_zo_lu_until)}'
                      + (f'; the next one is {_ezo_md(_zo_next[0])}' if _zo_next else '')
                      + ". You don't need to book if you're only riding the ropeway up to look.</li>")
        _ezo_tldr += (f'<li><b>Night snowcat ({html.escape(_ezo_crn)}) tickets go on sale {_zo_open_days} days ahead at {_zo_cr["open_time"]}</b>. '
                      f'Each run takes {_zo_cr["cap"]} people, and you can only book on the official site, not by phone.</li>')
        _ezo_tldr += (f'<li><b>The last bus back to Yamagata Station leaves at {_zo_by["back_last"]}</b>, before the light-up ends. '
                      + (f"If you take the {_ezo_late} snowcat, there's no bus back to Yamagata that night." if _ezo_late else '')
                      + '</li>')
    if _zo_today <= _zo_sk_until:
        _ezo_tldr += ('<li><b>On the Miyagi side, the snowcat is booked by phone</b>: '
                      + (f'it\'s period {_zo_sk_per[0]} now, standard cabin {_ezo_y(_zo_sk_per[1])} for adults' if _zo_sk_per
                         else f'it starts {_ezo_ymd(_zo_sk_from)}, standard cabin {_ezo_y(_zo_sk_lo)} to {_ezo_y(_zo_sk_hi)} for adults')
                      + ', paid on the day.</li>')
    _ezo_tldr += (f'<li><b>Two figures for the round-trip ropeway fare</b>: the official fare page says {_ezo_y(_zo_rt_a)}, '
                  f'this season\'s light-up poster says {_ezo_y(_zo_rt_b)}. Go by what the ticket window charges on the day.</li>')

    _ezo_cancel = '; '.join(f'{_ezo_t(w) or w} {p}%' for w, p in _zo_sk['cancel'])
    _ezo_phases = '; '.join(
        (f'{_EN_MONTH[a - 1]} to {_EN_MONTH[b - 1]}' if a != b else _EN_MONTH[a - 1]) + f', {_ezo_t(n) or ""}: {_ezo_t(t) or ""}'
        for a, b, n, t in ZO['phases'])
    _ezo_ck = _zo_D(ZO['checked'])

    _ezo_faq = [
     ('When do the Zao snow monsters look best?',
      f'The Zao Ropeway\'s official site describes four stages: {_ezo_phases}.'),
     ("What's the difference between the Yamagata side and the Miyagi side?",
      f'The Yamagata side is at Zao Onsen: you ride the Zao Ropeway to Jizo Sancho Station, and some nights there is a light-up and a night snowcat. '
      f'The bus from Yamagata Station takes {(_ezo_t(_zo_by["time"]) or "").lower()}. The Miyagi side is at Sumikawa, where a snowcat drives you into the field of '
      'snow monsters, with two daytime runs only; a shuttle bus you book in advance runs from Sendai.'),
     ('How much is the Zao Ropeway to the summit?',
      f'A round trip to Jizo Sancho Station is {_ezo_y(_zo_rt_a)} for adults and {_ezo_y(_zo_rw["summit_rt"][1])} for children on the official fare page; '
      f'the 2026 to 2027 light-up poster says {_ezo_y(_zo_rt_b)} for adults and {_ezo_y(_zo_rw["summit_rt_poster"][1])} for children. '
      f'A round trip only as far as Juhyo Kogen Station is {_ezo_y(_zo_rw["kogen_rt"][0])} for adults. {_ezo_t(_zo_rw["kids"]) or ""}.'),
     ('Which nights is the light-up, and do I need to book?',
      f'It runs on {len(_zo_lu_dates)} selected nights between {_ezo_ymd(_zo_lu_from)} and {_ezo_ymd(_zo_lu_until)}, {_ezo_hm(_zo_lu["time"])}, '
      f'with the last ride up at {_zo_lu["last_up"]}. You don\'t need to book if you only ride the ropeway to look; {_ezo_t(_zo_lu["rules"]) or ""}.'),
     (f'How do I book the night snowcat?',
      f'{_ezo_cap(_ezo_t(_zo_cr["book"]) or "")}. Tickets for each date go on sale {_zo_open_days} days ahead at {_zo_cr["open_time"]}. '
      f'Adults {_ezo_y(_zo_cr["fare"][0])}, {_ezo_t(_zo_cr["kids"]) or "children"} {_ezo_y(_zo_cr["fare"][1])}, including the '
      f'{_ezo_t(_zo_cr["includes"]) or ""}. Runs leave Zao Sanroku Station at {_ezo_and(_zo_cr["deps"])}, {_zo_cr["cap"]} people each; '
      f'{_ezo_t(_zo_cr["dur"]) or ""}.'),
     ('How do I book the Miyagi-side snowcat?',
      f'{_ezo_t(_zo_sk["book"]) or ""}. It runs {_ezo_rng(_zo_sk["from"], _zo_sk["until"])}, twice a day at '
      f'{_ezo_and(d for d, _ in _zo_sk["deps"])}. Payment: {(_ezo_t(_zo_sk["pay"]) or "").lower()}. Cancellation fees: {_ezo_cancel}.'),
     ('Can I get back to Yamagata city after the night light-up?',
      f'The last Yamako Bus from Zao Onsen to Yamagata Station leaves at {_zo_by["back_last"]} (timetable {_ezo_t(_zo_by["rev"]) or ""}), '
      f'and the light-up goes on until {_zo_lu["time"].split("～")[1]}. '
      + (f"If you take the {_ezo_late} snowcat you won't make it, so stay at Zao Onsen or join a night tour with transport." if _ezo_late else '')),
     ('How do I get there from Sendai?',
      f'Miyagi side: Sumikawa\'s Juhyo-go shuttle bus leaves the East Exit of Sendai Station at {_zo_skb["go"][0]} and gets back at {_zo_skb["back"][1]}; '
      f'the round trip is {_ezo_y(_zo_skb["fare"][0])} for adults and must be booked. Yamagata side: in winter a reserved-seat bus runs direct from Sendai '
      f'to Zao Onsen. Last season it cost {_ezo_y(_zo_bs["fare"])} one way, and this season\'s schedule hasn\'t been announced. '
      'You can also take the JR train to Yamagata Station and change to the bus.'),
     ('Do KKday day tours include the ropeway or the snowcat?',
      f'It depends on each tour\'s inclusions. When checked on {_ezo_md(_ezo_ck, False)}, KKday {_zo_kd["id"]}: {_ezo_t(_zo_kd["inc"]) or ""}; '
      f'KKday {_zo_kc["id"]}: {_ezo_t(_zo_kc["inc"]) or ""}. Many other tours charge the ropeway fare separately on the day.'),
    ]
    _ezo_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ezo_faq]},
                         ensure_ascii=False)

    def _ezo_li(label, text):
        return f'<li><b>{label}</b>: {text}</li>'

    _ezo_kk = []
    for _x, _nm in ((_zo_kd, 'Ginzan Onsen and Zao snow monsters day trip'), (_zo_kc, 'Zao snowcat day tour (Miyagi side)')):
        _ezo_kk.append({'provider': 'kkday', 'id': _x['id'], 'url': f'https://www.kkday.com/en/product/{_x["id"]}',
                        'name': _nm, 'area': 'From Sendai', 'note': ''})

    _ezo_html = (
      en_head(f'Zao Snow Monsters (Juhyo): Ropeway Fares, {len(_zo_lu_dates)} Light-up Nights, Snowcat Tours and Getting There',
              f'The Zao snow monsters, winter {_zo_lu_from.year} to {_zo_lu_until.year}: Zao Ropeway fares, which nights the light-up runs and when '
              'night snowcat tickets go on sale, the Sumikawa snowcat on the Miyagi side (booked by phone), the last bus to Yamagata, and getting there from Sendai.',
              '/japan-zao-juhyo/', '<script type="application/ld+json">' + _ezo_ld + '</script>')
      + en_topnav('/japan-zao-juhyo/')
      + '<h1>Seeing the Zao snow monsters (juhyo)</h1>'
      + '<p class="lede">The snow monsters (juhyo, 樹氷: firs coated in ice and snow) are on the Zao mountains, on the border of Yamagata and Miyagi '
        'prefectures, and the two sides work differently. On the Yamagata side, at Zao Onsen, you ride a ropeway up to the summit station, and on some '
        'nights the trees are lit up. On the Miyagi side, at the Sumikawa ski area, a snowcat drives you into the field of snow monsters. '
        f'Fares and times below are from the official sites of the Zao Ropeway, Sumikawa and Yamako Bus, checked on {_ezo_md(_ezo_ck, False)}, {_ezo_ck.year}. '
        'Dates are recalculated every day.</p>'
      + '<div class="tldr"><ul>' + _ezo_tldr + '</ul></div>'
      + (('<h2>Upcoming light-up nights</h2>'
          + '<div class="tw"><table><tr><th>Date</th><th>Light-up</th><th>Night snowcat tickets</th></tr>'
          + ''.join(f'<tr><td class="nm"><b>{_ezo_md(d)}</b></td><td class="nm">{_ezo_hm(_zo_lu["time"])}</td>'
                    f'<td class="nm">{_ezo_sale(d)}</td></tr>' for d in _zo_next)
          + '</table></div>'
          + f'<p class="disc">{_zo_lu_left} light-up nights left this season. All dates: '
          + ', '.join(_ezo_md(d, False) for d in _zo_lu_dates) + '.</p>') if _zo_next else '')
      + '<h2>Yamagata side: the Zao Ropeway</h2>'
      + f'<p class="lede">{_ezo_tt(_zo_rw["route"])}.</p>'
      + '<div class="tw"><table><tr><th>Section</th><th>Adult</th><th>Child</th></tr>'
        f'<tr><td class="nm"><b>Jizo Sancho Station round trip</b><br><small>official fare page</small></td><td class="nm">{_ezo_y(_zo_rt_a)}</td>'
        f'<td class="nm">{_ezo_y(_zo_rw["summit_rt"][1])}</td></tr>'
        f'<tr><td class="nm"><b>Jizo Sancho Station round trip</b><br><small>2026 to 2027 light-up poster</small></td><td class="nm">{_ezo_y(_zo_rt_b)}</td>'
        f'<td class="nm">{_ezo_y(_zo_rw["summit_rt_poster"][1])}</td></tr>'
        f'<tr><td class="nm"><b>Jizo Sancho Station one way</b></td><td class="nm">{_ezo_y(_zo_rw["summit_ow"][0])}</td>'
        f'<td class="nm">{_ezo_y(_zo_rw["summit_ow"][1])}</td></tr>'
        f'<tr><td class="nm"><b>Juhyo Kogen Station round trip</b></td><td class="nm">{_ezo_y(_zo_rw["kogen_rt"][0])}</td>'
        f'<td class="nm">{_ezo_y(_zo_rw["kogen_rt"][1])}</td></tr>'
        '</table></div>'
      + '<p class="disc">Both round-trip fares come from official sources, and the official site hasn\'t announced a fare change; '
        f'go by the ticket window on the day. {_ezo_tt(_zo_rw["kids"])}; {_ezo_tt(_zo_rw["refund"])}.</p>'
      + '<ul class="lede">'
        + _ezo_li('Hours', f'Sanroku Line {_ezo_hm(_zo_rw["hours_base"])}, Sancho Line {_ezo_hm(_zo_rw["hours_top"])} (subject to change); '
                  f'the last ride up for a round trip to Jizo Sancho Station leaves Zao Sanroku Station at {_zo_rw["last_up"]}')
        + _ezo_li('Booking online', '; '.join(_ezo_tt(x) for x in (_zo_rw['web'], _zo_rw['web_rule'], _zo_rw['web_refund'], _zo_rw['web_status'])))
        + _ezo_li('Skiers', _ezo_tt(_zo_rw['ski']))
        + _ezo_li('What to wear', _ezo_tt(_zo_lu['cold']))
        + '</ul>'
      + '<h2>Yamagata side at night: light-up and night snowcat</h2>'
      + (f'<p class="lede">On {len(_zo_lu_dates)} nights between {_ezo_ymd(_zo_lu_from)} and {_ezo_ymd(_zo_lu_until)}, the snow monsters around the '
         f'summit station are lit up. You can just ride the ropeway up to look, or book the night snowcat tour, {html.escape(_ezo_crn)} (樹氷幻想回廊), that drives in among them.</p>'
         if _zo_today <= _zo_lu_until else
         f'<p class="lede">This season\'s light-up ended on {_ezo_ymd(_zo_lu_until)}; next season\'s dates will be announced on the Zao Ropeway '
         'official site. Below is what this season offered.</p>')
      + '<div class="tw"><table><tr><th>Item</th><th>Light-up (ropeway only)</th>'
        f'<th>{html.escape(_ezo_crn)} (night snowcat)</th></tr>'
        '<tr><td class="nm"><b>What it is</b></td><td class="nm">Ride the ropeway to Jizo Sancho Station and see the lit-up trees near the station</td>'
        f'<td class="nm">{_ezo_tt(_zo_cr["includes"])}; {_ezo_tt(_zo_cr["route"])}</td></tr>'
        f'<tr><td class="nm"><b>Adult</b></td><td class="nm">{_ezo_y(_zo_lu["fare"][0])}</td><td class="nm">{_ezo_y(_zo_cr["fare"][0])}</td></tr>'
        f'<tr><td class="nm"><b>Child</b></td><td class="nm">{_ezo_y(_zo_lu["fare"][1])}<br><small>{_ezo_tt(_zo_lu["kids"])}</small></td>'
        f'<td class="nm">{_ezo_y(_zo_cr["fare"][1])}<br><small>{_ezo_tt(_zo_cr["kids"])}</small></td></tr>'
        f'<tr><td class="nm"><b>Time</b></td><td class="nm">{_ezo_hm(_zo_lu["time"])}, last ride up {_zo_lu["last_up"]}</td>'
        f'<td class="nm">Departs {_ezo_and(_zo_cr["deps"])}; {_ezo_tt(_zo_cr["dur"])}</td></tr>'
        '<tr><td class="nm"><b>Booking</b></td><td class="nm">Not needed (groups of 20 or more must book)</td>'
        f'<td class="nm">On sale {_zo_open_days} days ahead at {_zo_cr["open_time"]}, official site only, {_zo_cr["cap"]} people per run</td></tr>'
        '</table></div>'
      + f'<p class="disc">Night snowcat: {_ezo_tt(_zo_cr["meet"])}; {_ezo_tt(_zo_cr["book"])}. {_ezo_tt(_zo_cr["cancel"])}. '
        f'Light-up: {_ezo_tt(_zo_lu["rules"])}. Book on the {_ezo_lk(ZO["src_rw_night"], "Zao Ropeway night snowcat page")}.</p>'
      + '<h2>Miyagi side: the Sumikawa snowcat</h2>'
      + f'<p class="lede">At {_ezo_tt(_zo_sk["where"])}. From {_ezo_rng(_zo_sk["from"], _zo_sk["until"])} there are two runs a day, '
        + ' and '.join(f'leaving {a} and back {b}' for a, b in _zo_sk['deps'])
        + f'; {_ezo_tt(_zo_sk["dur"])}. {_ezo_tt(_zo_sk["name"])}.</p>'
      + '<div class="tw"><table><tr><th>Period</th><th>Standard cabin (adult)</th><th>Deluxe cabin (adult)</th></tr>'
        + ''.join(f'<tr><td class="nm"><b>Period {k}</b><br><small>{_ezo_rng(f, u)}</small></td>'
                  f'<td class="nm">{_ezo_y(st)}</td><td class="nm">{_ezo_y(dx)}</td></tr>'
                  for k, f, u, st, dx in _zo_sk['periods'])
        + '</table></div>'
      + f'<p class="disc">Child fares are the same in every period: standard {_ezo_y(_zo_sk["child"][0])}, deluxe {_ezo_y(_zo_sk["child"][1])}; '
        f'{_ezo_tt(_zo_sk["kids"])}. {_ezo_tt(_zo_sk["boots"])}.</p>'
      + '<ul class="lede">'
        + _ezo_li('Booking', _ezo_tt(_zo_sk['book']))
        + _ezo_li('Payment', _ezo_tt(_zo_sk['pay']))
        + _ezo_li('Check-in', _ezo_tt(_zo_sk['meet']))
        + _ezo_li('Cancellation fees', html.escape(_ezo_cancel))
        + _ezo_li("If you don't see any", _ezo_tt(_zo_sk['no_refund']))
        + '</ul>'
      + f'<p class="disc">Source: {_ezo_lk(ZO["src_sk_tour"], "Sumikawa snowcat tour page")}.</p>'
      + '<h2>Getting there</h2>'
      + '<div class="tw"><table><tr><th>Route</th><th>Time</th><th>Adult fare</th><th>Note</th></tr>'
        f'<tr><td class="nm"><b>Yamagata Station to Zao Onsen</b><br><small>Yamako Bus</small></td><td class="nm">{_ezo_tt(_zo_by["time"])}</td>'
        '<td class="nm">Not listed on the official route page</td>'
        f'<td class="nm">Last bus back to Yamagata {_zo_by["back_last"]}</td></tr>'
        '<tr><td class="nm"><b>Sendai Station to Sumikawa</b><br><small>Juhyo-go shuttle bus</small></td>'
        f'<td class="nm">Leaves {_zo_skb["go"][0]}, arrives {_zo_skb["go"][1]}</td>'
        f'<td class="nm">{_ezo_y(_zo_skb["fare"][0])} round trip</td><td class="nm">Booking required; same-day round trips only</td></tr>'
        '<tr><td class="nm"><b>Sendai Station to Zao Onsen</b><br><small>winter direct bus</small></td><td class="nm">About 1 hour 25 minutes</td>'
        f'<td class="nm">Last season {_ezo_y(_zo_bs["fare"])} one way</td><td class="nm">This season\'s schedule hasn\'t been announced</td></tr>'
        '</table></div>'
      + '<ul class="lede">'
        + _ezo_li('Bus from Yamagata Station', f'{_ezo_tt(_zo_by["stop_go"])}, first bus {_zo_by["to_first"]}, last {_zo_by["to_last"]}, '
                  f'{_ezo_tt(_zo_by["to_note"])}; {_ezo_tt(_zo_by["stop_end"])}')
        + _ezo_li('Bus back to Yamagata Station', f'From Zao Onsen Bus Terminal, first bus {_zo_by["back_first_wd"]} on weekdays and '
                  f'{_zo_by["back_first_hol"]} on weekends and holidays, last {_zo_by["back_last"]} (arrives Yamagata Station {_zo_by["back_last_arr"]}); '
                  f'this is the timetable {_ezo_tt(_zo_by["rev"])}')
        + _ezo_li('Juhyo-go', f'Runs daily {_ezo_rng(_zo_skb["from"], _zo_skb["until"])}; the return leaves Sumikawa at {_zo_skb["back"][0]} and '
                  f'reaches Sendai at {_zo_skb["back"][1]}; {_ezo_tt(_zo_skb["stop"])}; {_ezo_tt(_zo_skb["rule"])}; '
                  f'children {_ezo_y(_zo_skb["fare"][1])} round trip')
        + _ezo_li('Sendai to Zao Onsen direct (last season)', '; '.join(_ezo_tt(x) for x in (_zo_bs['season'], _zo_bs['go'], _zo_bs['back'], _zo_bs['book'])))
        + '</ul>'
      + f'<p class="disc">Sources: {_ezo_lk(ZO["src_yk_to"], "Yamako Bus to Zao Onsen")}, {_ezo_lk(ZO["src_yk_back"], "back to Yamagata")}, '
        f'{_ezo_lk(ZO["src_sk_bus"], "Sumikawa shuttle bus")}, {_ezo_lk(ZO["src_yk_sendai"], "Sendai direct bus")}.</p>'
      + '<h2>Day tours from Sendai</h2>'
      + '<div class="tw"><table><tr><th>KKday tour</th><th>What it includes</th><th>Cancellation</th></tr>'
        + ''.join(f'<tr><td class="nm"><b>{x["id"]}</b><br><small>{_ezo_tt(x["route"])}</small></td>'
                  f'<td class="nm"><b>{_ezo_tt(x["inc"])}</b><br><small>{_ezo_tt(x["exc"])}</small></td>'
                  f'<td class="nm">{_ezo_tt(x["cancel"])}</td></tr>' for x in (_zo_kd, _zo_kc))
        + '</table></div>'
      + f'<p class="disc">Details as listed on KKday when checked on {_ezo_md(_ezo_ck, False)}, {_ezo_ck.year}. Many tours from Sendai charge the ropeway fare separately '
        'on the day, so add it when you compare. Prices, plans and inclusions change; check the booking page.</p>'
      + adbox_tickets(_ezo_kk, 'en_japan-zao-juhyo', 'Zao day tours from Sendai', 'Snow monster tours on KKday',
                      "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)
      + faq_visible(_ezo_faq, 'FAQ'))
    _ezo_see = [(u, t, s) for u, t, s in (
        ('/japan-ginzan-onsen/', '♨️ Ginzan Onsen in winter', 'Often paired with Zao on the same day'),
        ('/japan-ryuhyo-monogatari/', '🧊 Ryuhyo Monogatari train', 'Another view you only get in winter'),
        ) if EN_PAGES.get(u)]
    if _ezo_see:
        _ezo_html += ('<h2>See also</h2><div class="cities">'
                      + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{t}</b><s>{s}</s></a>' for u, t, s in _ezo_see) + '</div>')
    _ezo_html += ('<p class="disc">Fares, times and rules are as given on each official site, and this summary may have gaps. '
                  'This page is not affiliated with the Zao Ropeway or Sumikawa.</p>'
                  + en_foot(True))
    write('en/japan-zao-juhyo/index.html', _ezo_html)
    pages.append(('/en/japan-zao-juhyo/', 0.6))
