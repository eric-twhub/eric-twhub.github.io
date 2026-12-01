# page: /japan-kamikochi/ | Kamikochi: season dates and getting in without a car | Trains and getting around
# 上高地頁英文版。資料同 kamikochi.json；頂部框跟中文版同一套判斷（開放中／冬季封閉／新一季未更新），日期一律從 json 算。
# 清單項目以中文 name 對應 _EKM，停車場與計程車表以第一欄對應，官方沒寫的事以原句對應。
# _EKM_OF 是翻譯當時 kamikochi.json（不含 checked 與 _ 開頭的說明欄）的雜湊：中文改了建置會印「英文版待更新」，改完英文後換成新雜湊。
# 中文版沒有商品版位，英文版也不放。
if 'KK' in globals() and '_kk_f' in globals():
    _EKM_OF = '5c4d6319'
    _EKM = {
     '2026 年開放期間': ('2026 season', 'April 17 to November 15. Opening festival on April 27, closing ceremony on November 15.'),
     '冬季封閉': ('Winter closure',
        'November 16, 2026 to April 16, 2027. During this time there is no transport, accommodation or food service, and all buses stop.'),
     '冬天能不能走進去': ('Can you walk in during winter?',
        'The official site says entering in winter counts as winter mountaineering at your own risk, and asks people not to go in for sightseeing. '
        'You must hand in a climbing plan (tozan todoke, 登山届) at the Naka-no-yu gate (中ノ湯ゲート), and carry full winter mountain gear.'),
     '2027 年': ('2027', 'Closed until April 16, 2027. The opening festival date, bus timetables and fares have not been announced.'),
     '一般車輛全年不能開進去': ('No private vehicles, all year',
        'From the entrance of the Kama Tunnel (釜トンネル), the prefectural Kamikochi Park Line is closed to private vehicles all year, '
        'including rental cars and motorcycles. During the season only buses, taxis, bicycles and the like can use it.'),
     '可以通行的時間': ('Hours the road is open',
        'April to June and September to November 5:00 to 19:00; July and August 5:00 to 20:00; closed at night. '
        'If you go by taxi, allow for the time the car needs to get back out through the gate.'),
     '沢渡 ⇔ 上高地接駁巴士（Alpico）': ('Sawando to Kamikochi shuttle bus (Alpico)',
        'One way: adults ¥1,500, children ¥750. Return: ¥2,800 and ¥1,400, with the return leg valid for 7 days. Groups of 4 or more adults pay ¥2,500 each for a return. '
        "The Kamikochi official site gives ¥3,000 return and ¥1,600 one way, which doesn't match Alpico, the operator."),
     '兒童和幼兒': ('Children and infants',
        'On Alpico buses, children from 6 to under 12 (primary school) pay half fare; children from 1 to under 6 also pay half fare and get a seat; under 1 rides free.'),
     '松本直達（ナショナルパークライナー）': ('Direct from Matsumoto (National Park Liner, ナショナルパークライナー)',
        'Direct from the Matsumoto Bus Terminal. Reservations get priority and open at 0:00 on the same day one month before. '
        'There are no return tickets; buy two one-way tickets.'),
     '從高山去': ('From Takayama',
        'Take a route bus from Takayama Station or the Takayama Nohi Bus Center to Hirayu (about 1 hour), then change to the shuttle bus to Kamikochi (about 25 minutes).'),
     '松本開車往沢渡：國道 158 號施工': ('Driving from Matsumoto to Sawando: roadworks on Route 158',
        'The Shin-Iriyama Tunnel is closed, and traffic goes through the Iriyama Tunnel one lane at a time, alternating, all day, '
        'from November 4, 2026 to late April 2027 (weekends and holidays included).'),
    }
    _EKM_ST = {
     '環境省 交通規制 2026': 'Ministry of the Environment: 2026 traffic rules', '2026 年活動日程': '2026 events',
     '上高地公式': 'Kamikochi official site', 'Alpico 停駛公告': 'Alpico suspension notice', '冬期入山ルール': 'Winter entry rules',
     '長野縣（2026/5/22 更新）': 'Nagano Prefecture (updated May 22, 2026)', '長野縣': 'Nagano Prefecture', '上高地 FAQ': 'Kamikochi FAQ',
     'Alpico': 'Alpico', '上高地官網': 'Kamikochi official site', '國土交通省 長野國道事務所': 'Nagano National Highway Office (MLIT)',
    }
    _EKM_PARK = {
     '沢渡（松本那一側）': ('Sawando (沢渡, Matsumoto side)', 'About 2,000', 'Standard car ¥800 a day',
        'April 17 to November 15, partly closed in winter; the city-run lot is open 24 hours'),
     'あかんだな（高山、平湯那一側）': ('Akandana (あかんだな, Takayama and Hirayu side)', 'About 850', 'Standard car ¥600 for 24 hours',
        'April 17 to November 15, closed in winter; takes cards and e-money but not QR code payments; there may be no taxis after 17:00'),
    }
    _EKM_TAXI = {
     '沢渡上區 → 上高地巴士總站': ('Sawando upper area → Kamikochi Bus Terminal', '¥5,400'),
     '沢渡下區 → 上高地巴士總站': ('Sawando lower area → Kamikochi Bus Terminal', '¥6,000'),
     '平湯溫泉區 → 上高地巴士總站': ('Hirayu Onsen area → Kamikochi Bus Terminal', 'Up to ¥6,000, plus ¥1,580 for the Abo Tunnel'),
    }
    _EKM_UNK = {
     '2027 年開山祭日期、巴士時刻和票價。': 'The 2027 opening festival date, bus timetables and fares.',
     '沢渡接駁巴士票價：上高地官網和 Alpico 寫的不一樣。': 'The Sawando shuttle bus fare: the Kamikochi official site and Alpico give different prices.',
     'あかんだな接駁巴士與高山～平湯路線巴士的票價：濃飛巴士的路線頁目前打不開。':
        "Fares for the Akandana shuttle bus and the Takayama to Hirayu route bus: Nohi Bus's route page can't be opened at the moment.",
     '從沢渡、平湯以外的地方搭計程車進去要多少錢。': 'How much a taxi costs from places other than Sawando and Hirayu.',
    }

    _ekm_src = {k: v for k, v in KK.items() if k != 'checked' and not k.startswith('_')}
    _ekm_h = hashlib.sha1(json.dumps(_ekm_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ekm_h != _EKM_OF:
        _en_todo.append(f'上高地：kamikochi.json 改過（新雜湊 {_ekm_h}），對照 _EKM 與本檔的段落更新英文後改 _EKM_OF')

    _ekm_md = lambda d: f'{_EN_MONTH[d.month - 1]} {d.day}'
    _ekm_ymd = lambda d: f'{_EN_MONTH[d.month - 1]} {d.day}, {d.year}'

    def _ekm_lk(u, t):
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="ja">{html.escape(t)}</a> (in Japanese)'

    def _ekm_st(t):
        if t not in _EKM_ST:
            _en_todo.append(f'上高地：出處標籤「{t}」沒有英文')
        return _EKM_ST.get(t, 'Source')

    def _ekm_list(xs):
        out = []
        for x in xs:
            e = _EKM.get(x['name'])
            if not e:
                _en_todo.append(f'上高地：「{x["name"]}」沒有英文')
                continue
            w = ''
            if x.get('src'):
                w = _ekm_lk(x['src'], _ekm_st(x.get('src_t', ''))) + (' · ' + _ekm_lk(x['src2'], _ekm_st(x.get('src2_t', ''))) if x.get('src2') else '')
                w = f'<div class="xw">{w}</div>'
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>{w}</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    # 頂部框：與中文版 _kk_tday／_kk_tans 同一套分段
    if _kk_f <= _alp_today <= _kk_t:
        _n = (_kk_t - _alp_today).days
        _ekm_tday = f'Open for {_kk_f.year}'
        _ekm_tans = f'Until {_ekm_md(_kk_t)}' + (', today is the last day' if _n == 0 else f' ({_n} days left)')
        _ekm_tsub = "Private and rental cars can't drive in; change to a bus or taxi at the Sawando or Akandana parking lots."
    elif _kk_t < _alp_today <= _kk_c:
        _ekm_tday = 'Closed for winter'
        _ekm_tans = f'Until {_ekm_ymd(_kk_c)} ({(_kk_c - _alp_today).days} days to go)'
        _ekm_tsub = 'During the closure there are no buses, accommodation or places to eat; only self-reliant winter mountaineering.'
    else:
        _ekm_tday = "This season's dates"
        _ekm_tans = 'See the Kamikochi official site'
        _ekm_tsub = "This page hasn't been updated with the new season's dates yet."

    def _ekm_rows(rows, m, what):
        out = []
        for r in rows:
            if r[0] not in m:
                _en_todo.append(f'上高地：{what}「{r[0]}」沒有英文')
                continue
            out.append((m[r[0]], r))
        return out

    _ekm_park_tbl = ('<div class="tw"><table><thead><tr><th>Parking</th><th>Spaces</th><th>Fee</th><th>Notes</th></tr></thead><tbody>'
                     + ''.join(f'<tr><td>{_ekm_lk(r[4], e[0])}</td><td>{html.escape(e[1])}</td><td>{html.escape(e[2])}</td><td>{html.escape(e[3])}</td></tr>'
                               for e, r in _ekm_rows(KK['park'], _EKM_PARK, '停車場'))
                     + '</tbody></table></div>')
    _ekm_taxi_tbl = ('<div class="tw"><table><thead><tr><th>Route</th><th>Standard car, one way</th></tr></thead><tbody>'
                     + ''.join(f'<tr><td>{html.escape(e[0])}</td><td>{html.escape(e[1])}</td></tr>' for e, r in _ekm_rows(KK['taxi'], _EKM_TAXI, '計程車'))
                     + '</tbody></table></div>')
    _ekm_road = KK['road'] if _alp_today <= _alp_d(KK['road']['to']) else None
    _ekm_ty = EN_PAGES.get('/japan-tateyama-kurobe/')
    _ekm_sb = EN_PAGES.get('/japan-takayama-shirakawago-bus/')
    _ekm_also = [f'<a href="{U(u)}">{t}</a>' for u, t in ((_ekm_ty, 'the Tateyama Kurobe Alpine Route'), (_ekm_sb, 'the Takayama to Shirakawa-go bus')) if u]
    _ekm_faq = [
        ('When is Kamikochi open?',
         f'In {_kk_f.year}: {_ekm_md(_kk_f)} to {_ekm_md(_kk_t)}, then closed for winter until {_ekm_ymd(_kk_c)}. '
         'During the closure there are no buses, accommodation or places to eat.'),
        ('Can you drive into Kamikochi?',
         'No. From the Kama Tunnel, the prefectural Kamikochi Park Line is closed to private vehicles all year, rental cars and motorcycles included. '
         'Park at Sawando on the Matsumoto side or Akandana on the Takayama side, then take a bus or taxi.'),
        ('Can you visit Kamikochi in winter?',
         'The official site says entering in winter is winter mountaineering at your own risk and asks people not to go in for sightseeing; '
         'you have to hand in a climbing plan at the Naka-no-yu gate.'),
        ('How much is the bus from Sawando to Kamikochi?',
         "Alpico, which runs it, says ¥1,500 one way and ¥2,800 return for adults; the Kamikochi official site says ¥3,000 return and ¥1,600 one way. They don't match."),
        ('Can you take a taxi into Kamikochi?',
         'Yes, taxis can drive in during the season. There are fixed fares from Sawando and Hirayu, for example ¥5,400 from the Sawando upper area to the '
         'Kamikochi Bus Terminal, with the last pickup at 18:00.'),
    ]
    _ekm_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ekm_faq]},
                         ensure_ascii=False)
    write('en/japan-kamikochi/index.html',
      en_head(f'Kamikochi Opening Dates and Access: {_kk_f.year} Season {_ekm_md(_kk_f)} to {_ekm_md(_kk_t)}, Winter Closure, No Private Cars (From the Official Sites)',
              f'Kamikochi is open {_ekm_md(_kk_f)} to {_ekm_md(_kk_t)} in {_kk_f.year} and closed in winter until {_ekm_ymd(_kk_c)}. Private and rental cars can never drive in: '
              'Sawando and Akandana parking, shuttle bus fares, fixed taxi fares, getting there from Matsumoto and Takayama, and whether you can go in winter.',
              '/japan-kamikochi/', '<script type="application/ld+json">' + _ekm_ld + '</script>')
      + en_topnav('/japan-kamikochi/')
      + '<h1>Kamikochi: opening dates and how to get there</h1>'
      + '<p class="lede">Kamikochi (上高地) is in Matsumoto, Nagano Prefecture. It is open from spring to autumn and closed in winter. '
        "Private vehicles can't drive in at any time of year; you park outside and change to a bus or taxi. "
        f'This page sums up the rules from Nagano Prefecture, the Kamikochi official site and the bus company, checked on {_ekm_ymd(_alp_d(KK["checked"]))}.</p>'
      + f'<div class="today"><div class="tday">{html.escape(_ekm_tday)}</div><div class="tans">{html.escape(_ekm_tans)}</div><div class="tsub">{html.escape(_ekm_tsub)}</div></div>'
      + '<div class="tldr"><ul>'
        "<li><b>You can't drive in,</b> not even in a rental car. Park at Sawando or Akandana.</li>"
        '<li><b>Closed in winter,</b> with no buses, accommodation or places to eat.</li>'
        '<li><b>Two different bus fares:</b> Alpico, the operator, and the Kamikochi official site disagree.</li>'
        '</ul></div>'
      + '<h2>When it is open</h2>' + _ekm_list(KK['season_list'])
      + "<h2>You can't drive in</h2>" + _ekm_list(KK['rule'])
      + ('<h3>Roadworks to know about now</h3>' + _ekm_list([_ekm_road]) if _ekm_road else '')
      + '<h2>Where to park</h2>' + _ekm_park_tbl
      + '<h2>Buses</h2>' + _ekm_list(KK['bus'])
      + '<h2>Taxis</h2>' + _ekm_taxi_tbl
      + '<p>Fixed one-way fares for a standard car (up to 6 people including the driver); the last pickup is at 18:00. '
        f'({_ekm_lk(KK["src"]["taxi"], "Kamikochi official site")})</p>'
      + "<h2>Not yet announced, or stated differently</h2><ul class=\"pick\">"
      + ''.join(f'<li>{html.escape(_EKM_UNK[x])}</li>' for x in KK['unknown'] if x in _EKM_UNK) + '</ul>'
      + (f'<p>Often combined on the same trip: {" and ".join(_ekm_also)}.</p>' if _ekm_also else '')
      + faq_visible(_ekm_faq, 'FAQ')
      + f'<p class="disc">Nagano Prefecture, the Kamikochi official site and the bus companies are what count. Checked on {_ekm_ymd(_alp_d(KK["checked"]))}.</p>'
      + en_foot())
    pages.append(('/en/japan-kamikochi/', 0.6))
    for _x in KK['unknown']:
        if _x not in _EKM_UNK:
            _en_todo.append(f'上高地：官方沒寫的「{_x}」沒有英文')
