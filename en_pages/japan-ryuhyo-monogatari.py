# page: /japan-ryuhyo-monogatari/ | Ryuhyo Monogatari drift ice train: timetable and booking | Winter and seasonal events
# 流冰物語號英文版。資料同 ryuhyo.json，運行日與每天的開賣日沿用中文區塊算好的 _ry_* 變數。
# 英文翻譯放在 _ERY_T（中文原句 → 英文），對不到的那一句英文頁先不放。
# _ERY_OF 是翻譯當時 ryuhyo.json（不含 _ 開頭的說明欄與 checked）的雜湊。
# 不放：台灣時間、札幌機票、台灣請假攻略。
if 'RY' in globals():
    _ERY_OF = 'b2de9cc0'
    _ery_src = {k: v for k, v in RY.items() if not k.startswith('_') and k != 'checked'}
    _ery_h = hashlib.sha1(json.dumps(_ery_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ery_h != _ERY_OF:
        _en_todo.append(f'流冰物語號：ryuhyo.json 改過（新雜湊 {_ery_h}），對照 _ERY_T 更新英文後改 _ERY_OF')

    _ERY_T = {
     # buy
     'JR 的售票窗口或指定席售票機': 'JR ticket offices or reserved-seat ticket machines',
     '全國 JR 的主要車站都買得到。': 'Available at major JR stations all over Japan.',
     'えきねっと（eki-net）': 'Eki-net (えきねっと)',
     'JR 東日本的訂票網站，JR 北海道官網寫流冰物語號也可以用「在来線チケットレス座席指定券」訂，指定席不用取票；但乘車券要另外買，在網站訂的乘車券上車前要到窗口取紙本票。':
        "JR East's booking site. JR Hokkaido's site says the Ryuhyo Monogatari can be booked as a ticketless reserved seat (在来線チケットレス座席指定券), "
        "so there's no seat ticket to collect. The fare ticket is separate, though, and a fare ticket booked on the site has to be collected as a paper "
        'ticket at a ticket office before you board.',
     '北海道鐵路周遊券（Hokkaido Rail Pass）': 'Hokkaido Rail Pass',
     '官方寫可以坐普通車指定席，需要另外買指定席的例外只列了 SL 冬の湿原号，沒有列流冰物語號。但英文訂票網站寫部分觀光列車、臨時列車不能在網路訂，要到車站窗口劃位；周遊券的指定席名額有限，空著也可能劃不到。':
        'The official page says the pass covers reserved seats in ordinary cars. The only exception it lists that needs a separate reserved-seat ticket is '
        'the SL Fuyu-no-Shitsugen (SL 冬の湿原号), not the Ryuhyo Monogatari. But the English booking site says some sightseeing and seasonal trains '
        "can't be booked online and must be reserved at a station ticket office, and pass holders get a limited share of reserved seats, so you may not "
        'get one even when seats are empty.',
     '釧網線三日周遊券（電子票）': 'Senmo Line 3-day pass (e-ticket)',
     '釧路到網走之間的普通列車自由席 3 天 5,400 円，坐指定席要另外買指定席券。2027-02-28 以前有效，賣到上限就停賣。':
        'Unreserved seats on local trains between Kushiro and Abashiri for 3 days, ¥5,400; for a reserved seat you need a separate reserved-seat ticket. '
        'Valid until Feb 28, 2027, and sales stop once the limit is reached.',
     # points
     '全車指定席：沒有指定席券不能上車。': "All seats are reserved: you can't board without a reserved-seat ticket.",
     '兩節車廂，今年是最後一年用キハ40 型的「山明」「紫水」車廂；JR 北海道寫明年起列車名稱保留，換成全新的「青い星」編成。':
        'Two cars. This is the last year for the KiHa 40 (キハ40) cars Sanmei and Shisui; JR Hokkaido says the name stays from next year, but the train '
        'will be the new Aoi Hoshi (青い星) set.',
     '北濱到濱小清水之間（濤沸川橋梁附近）會放慢速度，讓你看海；時刻臨時變更時可能取消。':
        'Between Kitahama and Hama-Koshimizu (near the Tofutsu River bridge), the train slows down so you can look at the sea; this may be dropped if the '
        'timetable changes at short notice.',
     '往知床斜里的 1、3 號在北濱站停約 11 分鐘，往網走的 2、4 號在濱小清水站停約 25 分鐘（車站旁邊有公路休息站）。':
        'Trains 1 and 3 toward Shiretoko-Shari stop at Kitahama for about 11 minutes; trains 2 and 4 toward Abashiri stop at Hama-Koshimizu for about '
        "25 minutes (there's a roadside station next to it).",
     '北濱站的展望台因為老舊，2026 年春天已經拆掉了。': 'The observation platform at Kitahama Station had aged and was taken down in spring 2026.',
     '停靠的車站都不能用 Suica 這類 IC 卡，要買紙本車票。': "None of the stations it stops at take IC cards such as Suica; you need a paper ticket.",
     # ice
     '平年是 1991～2020 年的平均。2025 年的 2/15 是 1946 年開始統計以來最晚的流冰初日。2026 年起網走的觀測改由オホーツク流氷館與網走市在天都山展望台進行，之前是網走地方氣象台。':
        "'Normal' is the 1991 to 2020 average. Feb 15, 2025 was the latest first sighting since records began in 1946. Since 2026, the Abashiri observations "
        'have been made by the Okhotsk Ryuhyo Museum and Abashiri city from the Mt. Tento observatory; before that, by the Abashiri Local Meteorological Observatory.',
     # aurora
     '大型船 Aurora 號：大人 7,000 円、小學生 3,500 円，約 1 小時。2 月每天 9:30、11:00、12:30、14:00、15:30 五班。':
        'The large ship Aurora: adults ¥7,000, elementary school children ¥3,500, about 1 hour. In February, five sailings a day at 9:30, 11:00, 12:30, 14:00 and 15:30.',
     '小型船 Aurora 3 號：大人 9,800 円，約 2 小時，預定 3 月才開，沒有流冰就停駛。':
        "The small ship Aurora 3: adults ¥9,800, about 2 hours; planned to start only in March, and it doesn't sail if there's no drift ice.",
     '官網 11/10 寫網路預約「預定 11 月上旬開始」，還沒開放。沒預約也能在當天有空位時上船，但客滿會被拒絕；官方請大家只訂第一志願的那一班，不要把多個班次當備案一起訂。':
        "On Nov 10 the official site said online booking was 'planned to start in early November', and it hadn't opened yet. Without a booking you can "
        "board on the day if there's space, but you'll be turned away if it's full. The operator asks you to book only the sailing you want most, not "
        'several as backups.',
     '大型船 1 小時內只能開到 10 公里遠，範圍內沒有流冰就改成海上遊覽（開到能取岬）。':
        "In its hour, the large ship can only go about 10 km out; if there's no drift ice within that range, it becomes a sightseeing cruise (out to Cape Notori).",
     '從公路休息站「流氷街道網走」出發，官網寫女滿別機場和 JR 網走站都有直達巴士。':
        'It leaves from the Ryuhyo Kaido Abashiri roadside station (道の駅 流氷街道網走), and the official site says direct buses run there from '
        'Memanbetsu Airport and JR Abashiri Station.',
     # red star
     '另外，JR 北海道 2 月起有新的觀光列車「赤い星」，札幌到網走單程約 7 小時，全車綠色車廂指定席：往網走 2/3、6、8、10、13、15、17、20、23、27 札幌 9:07 開、網走 15:59 到；往札幌 2/4、7、9、11、14、16、18、21、24、28 網走 10:00 開、札幌 17:22 到。':
        'JR Hokkaido also starts a new sightseeing train in February, the Akai Hoshi (赤い星). Sapporo to Abashiri takes about 7 hours one way, and every seat '
        'is a reserved Green Car seat. To Abashiri on Feb 3, 6, 8, 10, 13, 15, 17, 20, 23 and 27, leaving Sapporo 9:07 and arriving Abashiri 15:59; '
        'to Sapporo on Feb 4, 7, 9, 11, 14, 16, 18, 21, 24 and 28, leaving Abashiri 10:00 and arriving Sapporo 17:22.',
     # unverified
     '流冰物語號能不能用 JR 東日本的英文訂票網站（JR-EAST Train Reservation）訂：JR 北海道的周遊券頁寫部分觀光、臨時列車不能訂，沒有列出是哪幾班。':
        "Whether the Ryuhyo Monogatari can be booked on JR East's English booking site (JR-EAST Train Reservation): JR Hokkaido's rail pass page says some "
        "sightseeing and seasonal trains can't be booked there, without saying which.",
     '「赤い星」的票怎麼買、多少錢：本站沒有查。': "How to buy Akai Hoshi tickets and what they cost: we haven't checked.",
     'Aurora 號官網的料金表沒有標年度，2027 年的價錢與時刻以網路預約開放時為準。':
        "The Aurora fare table on the official site doesn't say which year it's for; go by the 2027 prices and times once online booking opens.",
     '2027 年的流冰什麼時候來：要等 1 月以後的海氷情報。': 'When the drift ice will arrive in 2027: that has to wait for the sea ice reports from January on.',
    }

    def _ery_t(s):
        e = _ERY_T.get(s)
        if e is None:
            _en_todo.append(f'流冰物語號：「{s[:20]}」沒有英文')
        return e

    _ERY_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    _ERY_ST = {'網走': 'Abashiri', '北濱': 'Kitahama', '濱小清水': 'Hama-Koshimizu', '知床斜里': 'Shiretoko-Shari'}

    def _ery_md(d, wd=True):
        return (f'{_ERY_WD[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}'

    def _ery_span(ds, wd=True):
        return _ery_md(ds[0], wd) if len(ds) == 1 else f'{_ery_md(ds[0], wd)} to {_ery_md(ds[-1], wd)}'

    def _ery_sl(s):
        # '1/22' → 'Jan 22'
        m, d = s.split('/')
        return f'{_EN_MON[int(m) - 1]} {int(d)}'

    def _ery_lk(u, t, note=' (in Japanese)'):
        return f'<a href="{html.escape(u)}" rel="nofollow noopener" target="_blank">{html.escape(t)}</a>{note}'

    def _ery_cell(c):
        # '10:02 到、10:13 開' → 'arr 10:02, dep 10:13'
        m = re.fullmatch(r'(\d+:\d+) 到、(\d+:\d+) 開', c)
        return f'arr {m.group(1)}, dep {m.group(2)}' if m else c

    def _ery_no(s):
        return 'No. ' + s.replace(' 號', '').strip()

    _ery_dates = ', '.join(_ery_span(g, False) for g in _ry_groups)
    _ery_total = RY['fare'] + RY['seat']

    if _ry_today < _ry_sale[_ry_first]:
        _n = (_ry_sale[_ry_first] - _ry_today).days
        _ery_ans = (f'Reserved seats for the first day, {_ery_md(_ry_first)}, go on sale {_ery_md(_ry_sale[_ry_first])} at 10:00: '
                    f'{_n} day{"s" if _n != 1 else ""} to go')
        _ery_sub = f'With an Eki-net advance request, you can apply from {_ery_md(_ry_pre[_ry_first])} at 14:00 (Japan time).'
    elif _ry_today <= _ry_last:
        _on = [d for d in _ry_days if _ry_sale[d] <= _ry_today and d >= _ry_today]
        _off = [d for d in _ry_days if _ry_sale[d] > _ry_today]
        if _ry_today in _ry_days:
            _ery_ans = 'Running today'
        elif _ry_today >= _ry_first:
            _ery_ans = f'Not running today; the next day is {_ery_md(next(d for d in _ry_days if d > _ry_today))}'
        else:
            _ery_ans = (f'Starts {_ery_md(_ry_first)}; seats are on sale up to {_ery_md(_on[-1])}' if _on else f'Starts {_ery_md(_ry_first)}')
        _ery_sub = (f'Next to go on sale: seats for {_ery_md(_off[0])} (on sale {_ery_md(_ry_sale[_off[0]])} at 10:00).' if _off
                    else "Every date is on sale. If you can't get a seat, check again in a few days for returns.")
    else:
        _ery_ans = f'The {RY["year"]} Ryuhyo Monogatari ended on {_ery_md(_ry_last)}'
        _ery_sub = 'JR Hokkaido says the train will be the new Aoi Hoshi set from next year, keeping the name.'

    _ery_sale_rows = ''
    for g in _ry_groups:
        s = [_ry_sale[d] for d in g]
        p = [_ry_pre[d] for d in g]
        each = 'each day ' if len(g) > 1 else ''
        _ery_sale_rows += (f'<tr><td>{_ery_span(g)}</td><td>{_ery_span(s)}, {each}10:00</td>'
                           f'<td>{_ery_span(p)}, {each}14:00</td></tr>')

    def _ery_tt(rows, to):
        return ''.join(f'<tr><td>{_ery_no(r[0])} (to {to})</td>' + ''.join(f'<td>{html.escape(_ery_cell(c))}</td>' for c in r[1:]) + '</tr>'
                       for r in rows)

    def _ery_run(r, a, b):
        return f'No. {r[0].replace(" 號", "")} leaves {a} {r[1]} and reaches {b} {r[-1]}'

    _ery_buy = ''.join(f'<li><b>{html.escape(_ery_t(a))}</b>: {html.escape(_ery_t(b))}</li>' for a, b in RY['buy'] if _ery_t(a) and _ery_t(b))
    _ery_pts = ''.join(f'<li>{html.escape(_ery_t(x))}</li>' for x in RY['points'] if _ery_t(x))
    _ery_unv = ''.join(f'<li>{html.escape(_ery_t(x))}</li>' for x in RY['unverified'] if _ery_t(x))
    _IC2, _AU2 = RY['ice'], RY['aurora']
    _ery_ck = datetime.date.fromisoformat(RY['checked'])

    _ery_faq = [
     (f'When does the Ryuhyo Monogatari run in {RY["year"]}?',
      f'In {RY["year"]} it runs on {_ery_dates}, with two round trips a day between Abashiri and Shiretoko-Shari.'),
     ('Do I need to book the Ryuhyo Monogatari?',
      f'Yes. This year every seat is reserved, and you can\'t board without a reserved-seat ticket. One way costs the fare ticket (¥{RY["fare"]:,}) '
      f'plus the reserved-seat ticket (¥{RY["seat"]:,}), ¥{_ery_total:,} in all; children pay half.'),
     ('When do Ryuhyo Monogatari tickets go on sale?',
      'Reserved seats go on sale at 10:00 (Japan time) one month before the travel date; for example, seats for '
      f'{_ery_md(_ry_first)} go on sale {_ery_md(_ry_sale[_ry_first])} at 10:00. Advance requests on Eki-net (JR East\'s booking site) open a week '
      'earlier, from 14:00 on the same day of the week before.'),
     ('What is the Ryuhyo Monogatari timetable?',
      'To Shiretoko-Shari: ' + '; '.join(_ery_run(r, 'Abashiri', 'Shiretoko-Shari') for r in RY['down'])
      + '. To Abashiri: ' + '; '.join(_ery_run(r, 'Shiretoko-Shari', 'Abashiri') for r in RY['up'])
      + '. It stops at Kitahama and Hama-Koshimizu on the way.'),
     ('Can I ride the Ryuhyo Monogatari with the Hokkaido Rail Pass?', _ery_t(RY['buy'][2][1]) or ''),
     ('Will I definitely see drift ice from the train?',
      f'No. In Abashiri, drift ice is first sighted on {_ery_sl(_IC2["normal_first"])} and first reaches the shore on {_ery_sl(_IC2["normal_shore"])} '
      f'in a normal year, but in 2025 it didn\'t arrive until {_ery_sl(_IC2["y2025_first"])}, the latest on record. Drift ice moves with the wind and '
      "currents: it can be there one day and gone the next."),
     ('Do I need to book the Aurora icebreaker in Abashiri?', _ery_t(_AU2['rsv']) or ''),
    ]
    _ery_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ery_faq]},
                         ensure_ascii=False)

    _ery_au = ''.join(f'<li>{html.escape(_ery_t(_AU2[k]))}</li>' for k in ('big', 'small', 'ice_note') if _ery_t(_AU2[k]))
    if _ery_t(_AU2['rsv']):
        _ery_au += f'<li><b>Booking</b>: {html.escape(_ery_t(_AU2["rsv"]))}</li>'
    _ery_ap_a, _, _ery_ap_b = _AU2['period'].partition('～')

    _ery_html = (
      en_head(f'Ryuhyo Monogatari {RY["year"]}: Drift Ice Train Timetable, When Reserved Seats Go on Sale, Fares and the Hokkaido Rail Pass',
              f'The Ryuhyo Monogatari drift ice train runs between Abashiri and Shiretoko-Shari on {_ery_dates}, {RY["year"]}, with every seat reserved. '
              "The timetable, when each day's reserved seats go on sale, fares, using the Hokkaido Rail Pass, and when drift ice usually reaches Abashiri.",
              '/japan-ryuhyo-monogatari/', '<script type="application/ld+json">' + _ery_ld + '</script>')
      + en_topnav('/japan-ryuhyo-monogatari/')
      + f'<h1>Ryuhyo Monogatari {RY["year"]}: timetable, when seats go on sale, how to book</h1>'
      + '<p class="lede">The Ryuhyo Monogatari (流氷物語号, the drift ice story train) is a sightseeing train JR Hokkaido runs in winter between Abashiri '
        'and Shiretoko-Shari along the Sea of Okhotsk; with luck, you can see drift ice from the window. '
        f"In {RY['year']} every seat is reserved, and you can't board without a reserved-seat ticket.</p>"
      + '<div class="today">'
        f'<div class="tday">Japan time: {_ery_md(_ry_today)}</div>'
        f'<div class="tans">{html.escape(_ery_ans)}</div>'
        f'<div class="tsub">{html.escape(_ery_sub)}</div></div>'
      + '<div class="tldr"><ul>'
        f'<li><b>Running days</b>: {_ery_dates}.</li>'
        f'<li><b>All seats reserved</b>: ¥{_ery_total:,} one way (fare ticket ¥{RY["fare"]:,} plus reserved-seat ticket ¥{RY["seat"]:,}); children half price.</li>'
        "<li><b>On sale</b>: 10:00 (Japan time) one month before the travel date, separately for each day.</li>"
        f"<li><b>Drift ice isn't guaranteed</b>: in a normal year it first reaches the shore on {_ery_sl(_IC2['normal_shore'])}, "
        f'later than the first running day, {_ery_md(_ry_first, False)}.</li>'
        '</ul></div>'
      + '<h2>Timetable</h2>'
      + '<div class="tw"><table><thead><tr><th>Train</th><th>Abashiri</th><th>Kitahama</th><th>Hama-Koshimizu</th><th>Shiretoko-Shari</th>'
        '</tr></thead><tbody>' + _ery_tt(RY['down'], 'Shiretoko-Shari') + '</tbody></table></div>'
      + '<div class="tw"><table><thead><tr><th>Train</th><th>Shiretoko-Shari</th><th>Hama-Koshimizu</th><th>Kitahama</th><th>Abashiri</th>'
        '</tr></thead><tbody>' + _ery_tt(RY['up'], 'Abashiri') + '</tbody></table></div>'
      + f'<p class="disc">Times are from the {_ery_lk(RY["src"], "JR Hokkaido website")} and its {_ery_lk(RY["src_pdf"], "Oct 22 notice of winter extra trains")}. '
        'JR Hokkaido says running days and times may change without notice.</p>'
      + "<h2>When each day's reserved seats go on sale</h2>"
      + '<p class="lede">JR reserved seats go on sale at 10:00 one month before the travel date. '
        f'With {_ery_lk(RY["src_ekinet"], "an Eki-net advance request", "")} (in Japanese) you can apply a week earlier; your seat is assigned at 10:00 '
        "on the day sales open, and you aren't guaranteed one. Cancelling during the advance request period is free.</p>"
      + '<div class="tw"><table><thead><tr><th>Travel date</th><th>Reserved seats on sale (Japan time)</th><th>Eki-net advance requests (Japan time)</th>'
        '</tr></thead><tbody>' + _ery_sale_rows + '</tbody></table></div>'
      + '<h2>How to buy tickets</h2>'
      + f'<div class="tldr"><ul>{_ery_buy}</ul></div>'
      + f'<p class="disc">Sources: {_ery_lk(RY["src_pass"], "JR Hokkaido rail pass page", " (in English)")}, '
        f'{_ery_lk(RY["src_free"], "Senmo Line pass notice")}.</p>'
      + '<h2>On board and along the way</h2>'
      + f'<div class="tldr"><ul>{_ery_pts}</ul></div>'
      + '<h2>When does the drift ice arrive?</h2>'
      + '<div class="tw"><table><thead><tr><th>Abashiri</th><th>First sighting</th><th>First reaches the shore</th></tr></thead><tbody>'
        f'<tr><td>Normal year</td><td>{_ery_sl(_IC2["normal_first"])}</td><td>{_ery_sl(_IC2["normal_shore"])}</td></tr>'
        f'<tr><td>2025</td><td>{_ery_sl(_IC2["y2025_first"])}</td><td>{_ery_sl(_IC2["y2025_shore"])}</td></tr>'
        f'<tr><td>2026</td><td>{_ery_sl(_IC2["y2026_first"])}</td><td><small>not checked</small></td></tr>'
        '</tbody></table></div>'
      + '<p class="disc">The first sighting is the first day drift ice is seen from land. '
        + html.escape(_ery_t(_IC2['note']) or '') + ' '
        f'Sources: {_ery_lk(RY["src_ice"], "Okhotsk Ryuhyo Museum sea ice report No. 1, 2026")}, '
        f'{_ery_lk(RY["src_jma2025"], "Japan Meteorological Agency, February 2025 summary")}. '
        f'For this year\'s news, see the {_ery_lk(RY["src_ice_home"], "Okhotsk Ryuhyo Museum")}.</p>'
      + '<h2>The Aurora icebreaker in Abashiri</h2>'
      + f'<p class="lede">An icebreaker sightseeing ship that sails from Abashiri port in drift ice season ({_ery_sl(_ery_ap_a)} to {_ery_sl(_ery_ap_b)}). '
        f'{html.escape(_ery_t(_AU2["where"]) or "")}</p>'
      + f'<div class="tldr"><ul>{_ery_au}</ul></div>'
      + f'<p class="disc">Sources: {_ery_lk(RY["src_aurora"], "Aurora fares and timetable")}, {_ery_lk(RY["src_aurora_rsv"], "booking page")}.</p>'
      + ('<h2>From Sapporo</h2>' + f'<p class="lede">{html.escape(_ery_t(RY["red_star"]))}</p>' if _ery_t(RY['red_star']) else '')
      + ("<h2>What we couldn't confirm</h2><div class=\"tldr\"><ul>" + _ery_unv + '</ul></div>' if _ery_unv else ''))
    _ery_see = [(u, t, s) for u, t, s in (
        ('/sapporo/snow-festival/', '❄️ Sapporo Snow Festival', 'In the same drift ice season'),
        ('/japan-ginzan-onsen/', '♨️ Ginzan Onsen in winter', 'Another snowy sight you book ahead'),
        ('/japan-shirakawago-lightup/', '🏮 Shirakawa-go light-up', 'Four light-up nights in January'),
        ) if EN_PAGES.get(u)]
    if _ery_see:
        _ery_html += ('<h2>See also</h2><div class="cities">'
                      + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{t}</b><s>{s}</s></a>' for u, t, s in _ery_see) + '</div>')
    _ery_html += (faq_visible(_ery_faq, 'FAQ')
                  + f'<p class="disc">JR Hokkaido\'s website takes precedence, and this summary may have gaps. '
                    f'Checked on {_ery_md(_ery_ck, False)}, {_ery_ck.year}.</p>'
                  + en_foot())
    write('en/japan-ryuhyo-monogatari/index.html', _ery_html)
    pages.append(('/en/japan-ryuhyo-monogatari/', 0.6))
