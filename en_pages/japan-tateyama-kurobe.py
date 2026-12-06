# page: /japan-tateyama-kurobe/ | Tateyama Kurobe Alpine Route: dates, the snow wall and fares | Trains and getting around
# 立山黑部頁英文版。資料同 tateyama.json；頂部框跟中文版同一套判斷（營業中／下一季已公布／未公布），日期一律從 json 算。
# 清單項目以中文 name 對應 _ETY，票價表以區間對應，官方沒寫的事以原句對應。
# _ETY_OF 是翻譯當時 tateyama.json（不含 checked 與 _ 開頭的說明欄）的雜湊：中文改了建置會印「英文版待更新」，改完英文後換成新雜湊。
# 中文版沒有商品版位，英文版也不放。
if 'TY' in globals():
    _ETY_OF = 'aae7aed2'
    _ETY = {
     '2026 年營業期間': ('2026 season', 'Fully open on April 15, closed on November 30. The whole route is closed in winter.'),
     '2027 年什麼時候開': ('When it opens in 2027',
        'The official site has announced a planned season of Thursday, April 15 to Tuesday, November 30, 2027. Individual WEB tickets are planned '
        'to open for booking in early March 2027, with the products and schedule published on the official site by mid-February; '
        'groups of 15 or more book as a group.'),
     '雪之大谷（雪牆）': ('Yuki-no-Otani (the snow wall)',
        'In 2026 the walk was open from April 15 to June 25, 9:30 to 15:00 daily; on opening day the snow wall was up to 12 m high. '
        "The official FAQ says walking Yuki-no-Otani outside these times is dangerous and asks visitors not to."),
     '11 月要注意': ('Watch out in November',
        'The official site says the Tateyama Highland Bus on the Toyama side may stop because of snow in November, very likely from mid-November, '
        'and recommends entering from Ogizawa on the Nagano side. 2026: no accommodation at Murodo from November 25 to 30, so day trips only.'),
     '誰能買': ('Who can buy it',
        "Only foreign visitors with a passport issued outside Japan. When you collect the pass, your passport must have the 'Temporary Visitor' stamp or sticker "
        'you got on entry; if you used the automated immigration gates, ask the staff for a stamp.'),
     '價格與範圍': ('Price and coverage',
        'Adults ¥24,500, children (6 to 11) ¥12,250, for 5 consecutive days. Covers JR between Nagoya and Toyama and between Shinano-Omachi and Nagoya, '
        'plus the whole Alpine Route.'),
     '怎麼買': ('How to buy',
        'Book on JR-WEST ONLINE TRAIN RESERVATION from 10:00 (Japan time) on the same day of the month before you travel; overseas travel agencies sell it too. '
        'Before riding the Alpine Route, take it to the ticket office at Tateyama Station or Ogizawa Station and exchange it for a boarding pass.'),
     '2026 年版期間': ('The 2026 pass', 'Valid from April 15 to November 10, and now over. The 2027 pass has not been announced.'),
     '只有兩段要指定乘車時間': ('Only two sections need a set boarding time',
        'The Tateyama Cable Car from Tateyama Station and the Kanden Tunnel Electric Bus from Ogizawa need a set time. With a WEB ticket you choose the time '
        'when you buy; with other advance tickets and same-day tickets, you set it at the station ticket office on the day.'),
     'WEB 票什麼時候開賣': ('When WEB tickets go on sale',
        'About one month before the travel date, in batches of 10 days, at 15:00; for example, tickets for May 1 to 10, 2026 went on sale at 15:00 on April 1. '
        'You can buy them up to 15:00 the day before you travel.'),
     '擁擠的日子': ('Busy days',
        'The weeks from the full opening to Golden Week (April 15 to early May), Obon (mid-August) and the autumn-leaf holidays (mid-September to mid-October) '
        'are especially crowded; the official site says same-day tickets for day-trippers may be limited.'),
     '私家車和租車開不進去': ("Private and rental cars can't drive through",
        "Cars can only go as far as Tateyama Station on the Toyama side and Ogizawa Station on the Nagano side; you can't drive between them."),
     '立山駅停車場': ('Tateyama Station parking', 'About 900 free spaces, plus a temporary lot of about 600 (also free) on busy days.'),
     '扇沢停車場': ('Ogizawa parking',
        '230 free spaces and 350 paid ones; the paid lot is ¥1,000 for 12 hours, and its payment machine only takes ¥1,000 notes. '
        'On busy days you park at a temporary lot 8 km before Ogizawa, pay a ¥1,000 contribution and take a free shuttle.'),
     '把車送到另一頭（マイカー回送）': ('Having your car driven to the other end (マイカー回送)',
        'The official site lists 5 companies, operating from late April to November, between Tateyama Station and Ogizawa only. '
        "It takes about 5 hours, a deposit is required, and fuel and tolls are extra. The site doesn't give prices; you have to call."),
     '甲地租乙地還（ワンウェイ・レンタル）': ('One-way car rental (ワンウェイ・レンタル)',
        'On top of the rental fee there is a one-way drop-off charge; Tateyama Station handles this only during the operating season.'),
    }
    _ETY_ST = {
     '2026/11/20 新聞稿': 'Press release, Nov 20, 2026', '2025/12/2 新聞稿': 'Press release, Dec 2, 2025',
     '2026/12/1 官網公告': 'Official notice, Dec 1, 2026',
     '2026/4/15 新聞稿': 'Press release, Apr 15, 2026', 'FAQ': 'FAQ', '官網公告': 'Notice', '使用資格': 'Eligibility',
     'touristpass.jp': 'touristpass.jp', '官網英文 FAQ': 'Official FAQ', 'WEB 票公告': 'WEB ticket notice', '擁擠預測': 'Crowd forecast',
     '停車場（2026 年 4 月資料）': 'Parking (April 2026)', 'マイカー回送': 'Car forwarding', '官網': 'Official site',
    }
    _ETY_FARE = {'立山駅 → 扇沢（全線）': 'Tateyama Station → Ogizawa (whole route)', '立山駅 → 黒部湖': 'Tateyama Station → Kurobeko',
                 '扇沢 → 室堂': 'Ogizawa → Murodo'}
    _ETY_LATE = {
     '官網寫 11 月中旬以後富山側的高原巴士很可能因下雪停駛，建議從長野側的扇沢進去；11/25 起室堂沒有住宿，只能當天來回。':
        'The official site says the highland bus on the Toyama side is very likely to stop for snow from mid-November, and recommends entering from Ogizawa '
        'on the Nagano side; from November 25 there is no accommodation at Murodo, so day trips only.',
    }
    _ETY_UNK = {
     '2027 年雪之大谷步行期間、WEB 票開賣日、外國人周遊券都還沒公布（營業期間已公布，見上面）。':
        "The 2027 Yuki-no-Otani walking period, WEB ticket sale dates and the foreign visitors' pass have not been announced (the operating season has been; see above).",
     '黑部水壩官網本站讀不到，6/26～7/31 放水從 6:00 還是 6:30 開始，官網兩處寫法不同。':
        "This site couldn't access the Kurobe Dam website, and the Alpine Route site gives two start times (6:00 and 6:30) for the discharge from June 26 to July 31.",
     'マイカー回送的價格。': 'Prices for having your car driven to the other end.',
     '冬天休業期間有沒有任何一段能去：官網只寫營業期間 4/15～11/30。':
        'Whether any section can be visited during the winter closure: the official site only gives the operating season of April 15 to November 30.',
    }

    _ety_src = {k: v for k, v in TY.items() if k != 'checked' and not k.startswith('_')}
    _ety_h = hashlib.sha1(json.dumps(_ety_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ety_h != _ETY_OF:
        _en_todo.append(f'立山黑部：tateyama.json 改過（新雜湊 {_ety_h}），對照 _ETY 與本檔的段落更新英文後改 _ETY_OF')

    _ety_md = lambda d: f'{_EN_MONTH[d.month - 1]} {d.day}'
    _ety_ymd = lambda d: f'{_EN_MONTH[d.month - 1]} {d.day}, {d.year}'
    _ety_y = lambda n: f'¥{n:,}'

    def _ety_lk(u, t):
        lang, note = (('en', '') if ('/en/' in u or u.endswith('_en.pdf')) else ('ja', ' (in Japanese)'))
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    def _ety_st(t):
        if t not in _ETY_ST:
            _en_todo.append(f'立山黑部：出處標籤「{t}」沒有英文')
        return _ETY_ST.get(t, 'Source')

    def _ety_list(xs):
        out = []
        for x in xs:
            e = _ETY.get(x['name'])
            if not e:
                _en_todo.append(f'立山黑部：「{x["name"]}」沒有英文')
                continue
            w = ''
            if x.get('src'):
                w = _ety_lk(x['src'], _ety_st(x.get('src_t', ''))) + (' · ' + _ety_lk(x['src2'], _ety_st(x.get('src2_t', ''))) if x.get('src2') else '')
                w = f'<div class="xw">{w}</div>'
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>{w}</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    # 頂部框：與中文版 _ty_tday／_ty_tans 同一套分段
    if _ty_f <= _alp_today <= _ty_t:
        _n = (_ty_t - _alp_today).days
        _ety_tday = f'Open for {_ty_f.year}'
        _ety_tans = f'Until {_ety_md(_ty_t)}' + (', today is the last day' if _n == 0 else f' ({_n} days left)')
        _ety_tsub = "No cars between Tateyama Station and Ogizawa; park at either end."
        if TY.get('late') and _alp_d(TY['late']['from']) <= _alp_today:
            if TY['late']['text'] in _ETY_LATE:
                _ety_tsub = _ETY_LATE[TY['late']['text']]
            else:
                _en_todo.append('立山黑部：late.text 沒有英文')
    elif _ty_next and _alp_today < _ty_next:
        _ety_tday = f'Full opening for {_ty_next.year}'
        _ety_tans = f'{_ety_ymd(_ty_next)} ({(_ty_next - _alp_today).days} days to go)'
        _ety_tsub = 'The whole route is closed in winter; no section can be reached before the opening day.'
    elif not _ty_next and _alp_today >= datetime.date(_ty_yr, 4, 1):
        _ety_tday = "This season's dates"
        _ety_tans = 'See the official Alpine Route website'
        _ety_tsub = "This page hasn't been updated with the new season's opening date yet."
    else:
        _ety_tday = 'Closed for winter'
        _ety_tans = f"The {_ty_f.year} season ended on {_ety_md(_ty_t)}; the {_ty_yr} opening date hasn't been announced"
        _ety_tsub = f'In {_ty_f.year} the full route opened on {_ety_md(_ty_f)}; that date was announced on {_ety_ymd(_alp_d(TY["last_announced"]))}.'

    _ety_fares = []
    for r in TY['fares']:
        if r[0] not in _ETY_FARE:
            _en_todo.append(f'立山黑部：票價區間「{r[0]}」沒有英文')
            continue
        _ety_fares.append((_ETY_FARE[r[0]],) + tuple(r[1:]))
    _ety_fare_tbl = ('<div class="tw"><table><thead><tr><th>Section</th><th>One way</th><th>Return</th></tr></thead><tbody>'
                     + ''.join(f'<tr><td>{html.escape(r[0])}</td><td>Adult {_ety_y(r[1])}<br><small>Child {_ety_y(r[2])}</small></td>'
                               f'<td>Adult {_ety_y(r[3])}<br><small>Child {_ety_y(r[4])}</small></td></tr>' for r in _ety_fares)
                     + '</tbody></table></div>')
    _ety_full = TY['fares'][0]
    _ety_ot = TY['otani']
    _ety_otf, _ety_ott = _alp_d(_ety_ot['from']), _alp_d(_ety_ot['to'])
    _ety_oth = _ety_ot['height'].replace(' 公尺', ' m')
    _ety_otm = _ety_ot['time'].replace('～', ' to ')
    _ety_pdays = ''.join(c for c in TY['pass']['days'] if c.isdigit())
    _ety_kk = EN_PAGES.get('/japan-kamikochi/')
    _ety_sb = EN_PAGES.get('/japan-takayama-shirakawago-bus/')
    _ety_also = [f'<a href="{U(u)}">{t}</a>' for u, t in ((_ety_kk, 'Kamikochi'), (_ety_sb, 'the Takayama to Shirakawa-go bus')) if u]
    _ety_faq = [
        ('When is the Tateyama Kurobe Alpine Route open?',
         f'In {_ty_f.year} the full route opened on {_ety_md(_ty_f)} and closed on {_ety_md(_ty_t)}; the whole route is closed in winter. '
         + (f'In {_ty_next.year} it opens on {_ety_ymd(_ty_next)}.' if _ty_next else f'The {_ty_yr} opening date has not been announced yet.')),
        ('When can you walk the Tateyama snow wall?',
         f'In {_ty_f.year} the Yuki-no-Otani walk was open from {_ety_md(_ety_otf)} to {_ety_md(_ety_ott)}, {_ety_otm} daily, '
         f'and on opening day the snow wall was up to {_ety_oth} high. Outside these times the official site asks visitors not to walk it.'),
        ('How much does the whole Alpine Route cost?',
         f'Tateyama Station to Ogizawa one way: adults {_ety_y(_ety_full[1])}, children {_ety_y(_ety_full[2])}; return: adults {_ety_y(_ety_full[3])}. '
         'Child fares are for primary school pupils; preschool children ride free.'),
        ('Can you drive or take a rental car through the Alpine Route?',
         "Cars can only go as far as Tateyama Station on the Toyama side and Ogizawa Station on the Nagano side, with no driving in between. "
         'To get your car to the other end, use one of the car forwarding companies listed on the official site; it takes about 5 hours, and you have to call for prices.'),
        ('Is there a pass for foreign visitors that covers the Alpine Route?',
         f"JR Central and JR West sell the '{TY['pass']['name']}': adults {_ety_y(TY['pass']['adult'])}, {_ety_pdays} consecutive days, covering JR from Nagoya "
         "and the whole Alpine Route. It is only for travellers with a passport issued outside Japan and a 'Temporary Visitor' stamp from entry."),
    ]
    _ety_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ety_faq]},
                         ensure_ascii=False)
    write('en/japan-tateyama-kurobe/index.html',
      en_head(f'Tateyama Kurobe Alpine Route {_ty_yr}: Opening Dates, the Snow Wall, Fares, Driving and the Visitor Pass (From the Official Site)',
              f'The Tateyama Kurobe Alpine Route ran from {_ety_md(_ty_f)} to {_ety_md(_ty_t)} in {_ty_f.year}; '
              + (f'in {_ty_next.year} it opens on {_ety_ymd(_ty_next)}. ' if _ty_next else f'this page updates when the {_ty_yr} opening date is announced. ')
              + f'The Yuki-no-Otani snow wall walk, {_ety_y(_ety_full[1])} one way from Tateyama Station to Ogizawa, the only two sections with set times, '
              f'why private cars can\'t drive through, parking, car forwarding, and the {_ety_y(TY["pass"]["adult"])} pass for foreign visitors.',
              '/japan-tateyama-kurobe/', '<script type="application/ld+json">' + _ety_ld + '</script>')
      + en_topnav('/japan-tateyama-kurobe/')
      + '<h1>Tateyama Kurobe Alpine Route: opening dates, the snow wall and getting through</h1>'
      + '<p class="lede">The Tateyama Kurobe Alpine Route (立山黒部アルペンルート) runs from Tateyama Station in Toyama to Ogizawa in Nagano. '
        "Along the way you change between a cable car, buses, a ropeway and other transport; private cars can't drive through, and the whole route closes in winter. "
        f'This page sums up the rules on the official site and from JR, checked on {_ety_ymd(_alp_d(TY["checked"]))}.</p>'
      + f'<div class="today"><div class="tday">{html.escape(_ety_tday)}</div><div class="tans">{html.escape(_ety_tans)}</div><div class="tsub">{html.escape(_ety_tsub)}</div></div>'
      + '<div class="tldr"><ul>'
        f'<li><b>The snow wall is spring only.</b> In {_ty_f.year}: {_ety_md(_ety_otf)} to {_ety_md(_ety_ott)}.</li>'
        "<li><b>Park at either end.</b> You can't drive between Tateyama Station and Ogizawa.</li>"
        '<li><b>Only two sections need a set time:</b> the cable car from Tateyama Station and the electric bus from Ogizawa.</li>'
        '</ul></div>'
      + '<h2>When it is open</h2>' + _ety_list(TY['season_list'])
      + '<h2>Fares</h2>' + _ety_fare_tbl
      + '<p>The official site says these fares are as of February 27, 2026, with no plans to change fares between Tateyama Station and Ogizawa. '
        f'Child fares are for primary school pupils; preschool children ride free. ({_ety_lk(TY["src"]["fare"], "Official fares")})</p>'
      + "<h2>The pass for foreign visitors</h2>" + _ety_list(TY['pass_list'])
      + '<h2>Tickets and set boarding times</h2>' + _ety_list(TY['ticket'])
      + "<h2>If you're driving</h2>" + _ety_list(TY['car'])
      + '<h2>Kurobe Dam water discharge</h2>'
        "<p>In 2026 the Kurobe Dam's sightseeing water discharge runs from June 26 to October 15: August 1 to September 10, 6:30 to 17:00, and "
        'September 11 to October 15, 7:00 to 16:30. From June 26 to July 31 it ends at 17:30, but the start time is 6:00 in the official FAQ '
        'and 6:30 in a notice dated April 16, 2026. It stops in bad weather. '
        f'({_ety_lk(TY["src"]["faq"], "FAQ")} · {_ety_lk(TY["src"]["dam"], "Notice")})</p>'
      + "<h2>Not yet announced, or stated differently</h2><ul class=\"pick\">"
      + ''.join(f'<li>{html.escape(_ETY_UNK[x])}</li>' for x in TY['unknown'] if x in _ETY_UNK) + '</ul>'
      + (f'<p>Often combined on the same trip: {" and ".join(_ety_also)}.</p>' if _ety_also else '')
      + faq_visible(_ety_faq, 'FAQ')
      + f'<p class="disc">The official Tateyama Kurobe Alpine Route site and JR notices are what count. Checked on {_ety_ymd(_alp_d(TY["checked"]))}.</p>'
      + en_foot())
    pages.append(('/en/japan-tateyama-kurobe/', 0.6))
    for _x in TY['unknown']:
        if _x not in _ETY_UNK:
            _en_todo.append(f'立山黑部：官方沒寫的「{_x}」沒有英文')
