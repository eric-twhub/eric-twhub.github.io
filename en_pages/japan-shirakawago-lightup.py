# page: /japan-shirakawago-lightup/ | Shirakawa-go light-up 2027: dates, booking and bus tours | Winter and seasonal events
# 白川鄉點燈英文版。資料同 shirakawago.json；英文翻譯放在 _ESK_T（中文原句 → 英文），對不到的那一句英文頁先不放。
# _ESK_OF 是翻譯當時 shirakawago.json（不含 _ 開頭的說明欄與 checked）的雜湊。
# 不放：台灣時間、「飛哪裡比較近」的機票、台灣請假與連假撞期。「還有機會的」改成依截止日逐日算（中文頁是寫死的一句）。
if 'SKG' in globals():
    _ESK_OF = 'd7bed136'
    _esk_src = {k: v for k, v in SKG.items() if not k.startswith('_') and k != 'checked'}
    _esk_h = hashlib.sha1(json.dumps(_esk_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _esk_h != _ESK_OF:
        _en_todo.append(f'白川鄉點燈：shirakawago.json 改過（新雜湊 {_esk_h}），對照 _ESK_T 更新英文後改 _ESK_OF')

    _ESK_T = {
     # deadlines
     '住宿追加募集（先到先得）：只有當選者放棄或取消時才會開，觀光協會會另外在官網公告':
        "extra lodging places (first come, first served), offered only if lottery winners give up or cancel and announced separately on the tourist association's website",
     '停車場第二輪開賣（先到先得，網路刷卡），第一輪 9/10 已經賣完':
        'the second round of parking permits goes on sale (first come, first served, online by card); the first round sold out on Sep 10',
     '觀光協會官網公布旅行社點燈團的名單': "the tourist association's website publishes the list of travel agency light-up tours",
     # ways
     '住在白川村內': 'Stay overnight in Shirakawa village',
     '有展望台票': 'Observation deck ticket included',
     '抽籤已在 11/10 公布結果（10/1～10/31 報名）。沒收到當選信就是沒中，不遞補、不收候補；有人放棄時 11/26 13:00 追加募集，先到先得。':
        "Places are drawn by lottery: entries ran Oct 1 to Oct 31 and results were sent on Nov 10. If you didn't get a winning email, you weren't drawn, "
        'and there is no waiting list. Places given up by winners were to be offered at 13:00 on Nov 26, first come, first served.',
     '自己開車，預約專用停車場': 'Drive yourself and book the dedicated parking',
     '沒有展望台票': 'No observation deck ticket',
     '只收普通車，停在みだしま停車場，當天 15:00 起可以進場、20:00 前要離開。第二輪 12/1 13:00 開賣：每台 1～5 人 7,000 円、6～10 人 10,000 円（第一輪是 6,000／9,000 円）。只能在觀光協會官網刷卡，訂了不能取消、不能轉讓，只有活動停辦才退款。12 月底到 1 月初用電子郵件寄停車許可證。':
        'Regular cars only, parked at Midashima parking (みだしま停車場); you can enter from 15:00 on the day and must leave by 20:00. Second-round sales '
        'open at 13:00 on Dec 1: ¥7,000 per car for 1 to 5 people, ¥10,000 for 6 to 10 (the first round was ¥6,000 and ¥9,000). Payment is by card on '
        "the tourist association's website only; bookings can't be cancelled or transferred, and are refunded only if the event is called off. "
        'Parking permits are emailed between late December and early January.',
     '搭計程車，一樣要預約停車場': 'Come by taxi, which also needs a parking booking',
     '要先訂上面那個停車場，再自己叫計程車；司機也算在 10 人裡面，車子進場後原則上不能出去。白川村的計程車當天不營業。':
        "Book the parking above first, then arrange the taxi yourself. The driver counts toward the limit of 10 people, and once the car is in, it generally "
        "can't leave. Taxis from Shirakawa village don't run that day.",
     '五家路線巴士公司的點燈團': 'A light-up tour run by one of five regional bus companies',
     '有的團有、有的沒有': "Some tours include one, some don't",
     '10/13 起分四次開賣，11/10 看的時候有展望台票的團全部客滿，只看集落的團還有零星空位。見下表。':
        'Sold in four rounds from Oct 13. When we checked on Nov 10, every tour with an observation deck ticket was full, and tours that only visit the '
        'village had a few seats here and there. See the table below.',
     '旅行社的點燈團': 'A light-up tour from a travel agency',
     '觀光協會 12/2 13:00 在官網公布名單，要直接問旅行社。沒有巴士停車許可證的團到了也進不去。':
        'The tourist association publishes the list on its website at 13:00 on Dec 2; contact the travel agency directly. Tours without a bus parking '
        'permit are turned away even if they show up.',
     # tours
     '濃飛巴士': 'Nohi Bus', '加越能巴士': 'Kaetsuno Bus', '富山地鐵': 'Toyama Chiho Railway', '北鐵巴士': 'Hokutetsu Bus', '伊魯卡交通': 'Iruka Kotsu',
     '高山': 'Takayama', '高岡、新高岡': 'Takaoka and Shin-Takaoka', '富山站前': 'Toyama Station', '金澤站西口': 'Kanazawa Station West Exit',
     'A 團：集落散策＋合掌造民家園門票': 'Tour A: village walk plus admission to the Gassho-zukuri Minkaen open-air museum',
     'B 團：含展望台票': 'Tour B: observation deck ticket included',
     'C 團：集落散策＋平瀨溫泉泡湯券': 'Tour C: village walk plus a bath ticket for Hirase Onsen',
     'S 團：含展望台票（每天 40 人）': 'Tour S: observation deck ticket included (40 people a day)',
     'A 團：集落散策': 'Tour A: village walk',
     'A 團：含展望台票': 'Tour A: observation deck ticket included',
     'B 團：集落散策': 'Tour B: village walk',
     '含展望台票': 'Observation deck ticket included',
     '13,000 円': '¥13,000', '16,000 円': '¥16,000', '14,000 円': '¥14,000',
     '大人 18,000 円、小孩 16,000 円': 'Adults ¥18,000, children ¥16,000',
     '大人 12,000 円、小孩 10,000 円': 'Adults ¥12,000, children ¥10,000',
     '見官網': 'See the bus company page',
     '大人 18,500 円、小孩 16,500 円': 'Adults ¥18,500, children ¥16,500',
     '大人 18,000 円、小學生 16,000 円': 'Adults ¥18,000, elementary school children ¥16,000',
     '高山濃飛巴士中心 15:40 出發，20:20 回到高山': 'Leaves Takayama Nohi Bus Center 15:40, back in Takayama 20:20',
     '15:10 出發，20:45 回到高山': 'Leaves 15:10, back in Takayama 20:45',
     '14:40 出發，20:20 回到高山': 'Leaves 14:40, back in Takayama 20:20',
     '高岡站前 14:30 出發，21:10 左右回到高岡': 'Leaves Takaoka Station 14:30, back in Takaoka around 21:10',
     '高岡站前 14:50 出發，21:10 左右回到高岡': 'Leaves Takaoka Station 14:50, back in Takaoka around 21:10',
     '14:30 出發': 'Leaves 14:30',
     '14:00／14:15 出發': 'Leaves 14:00 or 14:15',
     '14:30 出發，白川郷 16:30～19:50': 'Leaves 14:30; at Shirakawa-go 16:30 to 19:50',
     '高岡巴士總站 14:00 出發，新高岡南口 21:00 回到': 'Leaves Takaoka Bus Terminal 14:00, back at Shin-Takaoka South Exit 21:00',
     '1/11 剩少量；1/17、1/24、1/31 客滿': 'Jan 11: a few left; Jan 17, 24 and 31: full',
     '四天都客滿': 'Full on all four days',
     '1/31 剩少量；其他三天客滿': 'Jan 31: a few left; the other three days full',
     '1 號車：1/11 剩少量、1/17 有空位；1/24、1/31 客滿（還有 2、3 號車，本站沒逐台查）':
        "Bus 1: Jan 11 a few left, Jan 17 seats available, Jan 24 and 31 full (there are also buses 2 and 3, which we didn't check)",
     '1 號車：1/17 剩少量、1/31 有一些；1/11、1/24 客滿': 'Bus 1: Jan 17 a few left, Jan 31 some left; Jan 11 and 24 full',
     '預約頁沒有公開空位': "The booking page doesn't show availability",
     '濃飛、加越能、富山地鐵、伊魯卡交通都在日本的巴士訂位網站発車オーライネット 賣（英文版叫 Japan Bus Online），只能網路訂、一次最多 6 人、訂的時候就要刷卡；北鐵在自己的網站賣，一次最多 4 人，也可以打電話。濃飛寫不收候補，有人取消會直接回到訂位頁上，出發前取消收 100 円手續費。官方寫「客滿」的時候也可能因為加開或取消又有位子。':
        'Nohi, Kaetsuno, Toyama Chiho Railway and Iruka Kotsu sell through the Japanese bus booking site Hassha Orai Net (発車オーライネット), whose English '
        'version is Japan Bus Online: online only, up to 6 people per booking, paid by card when you book. Hokutetsu sells on its own website, up to 4 '
        "people per booking, and also takes phone bookings. Nohi says it keeps no waiting list: cancelled seats go straight back on the booking page, and "
        'cancelling before departure costs ¥100. Even when a tour shows as full, seats can reappear through extra buses or cancellations.',
     '展望台（荻町城跡展望台）在活動時段只讓有展望台票的人上去，展望台票不單獨賣，只能住村內「含展望台票的方案」或參加路線巴士的「含展望台票」團。上下展望台都要走路，單程約 20 分鐘；不能用三腳架，不能帶寵物。':
        'During the light-up, the observation deck (Ogimachi Castle Site Observation Deck, 荻町城跡展望台) is only open to people with an observation deck '
        "ticket. These tickets aren't sold on their own: you only get one with a village lodging plan that includes it, or with a bus company tour that "
        'includes it. You walk up and down, about 20 minutes each way. No tripods, no pets.',
     '活動當天白天一樣可以去，但限制比較多：普通車停車場 8:00 開、15:00 最後入場、17:00 要全部離開；巴士停車場 14:00 最後入場而且要先預約。15:30 起集落入口設閘門，沒有入場票的人進不去，搭路線巴士白天去的人要搭 15:20 以前到白川郷的車。展望台走路上去的路線 15:45 截止、16:10 關閉。':
        "You can still visit in the daytime on light-up days, with more restrictions. The car park opens at 8:00, last entry is 15:00 and every car must "
        'leave by 17:00; the bus park takes its last bus at 14:00 and must be booked. From 15:30 there is a gate at the village entrance and no one without '
        'an entry ticket gets in, so if you come by regular bus in the daytime, take one that reaches Shirakawa-go by 15:20. The walking route up to the '
        'observation deck stops letting people start up at 15:45 and closes at 16:10.',
     '白川郷發車的路線巴士末班在點燈開始前（16:00～17:00 之間），看完點燈沒有路線巴士可以搭回去。':
        "The last regular bus from Shirakawa-go leaves before the light-up starts (between 16:00 and 17:00), so there's no regular bus back after the light-up.",
     '點燈時段氣溫大約 -10℃～0℃，路面會結冰，官方建議穿防水保暖的靴子、加冰爪，並且帶手電筒。開車一定要裝雪胎。全國性大寒流造成大範圍交通中斷時，活動可能停辦。':
        "During the light-up it's about -10°C to 0°C and the ground freezes. The official advice is warm, waterproof boots with crampons, and a flashlight. "
        'If you drive, snow tires are a must. The event may be called off if a nationwide cold wave causes widespread transport disruption.',
     '集落是居民生活的地方，全面禁止空拍機。在指定停車場以外停車、上下車的人，會被永久禁止參加點燈活動（同一集團的公司都算）。':
        'The village is where people live, and drones are banned completely. Anyone who parks, or drops off or picks up passengers, outside the '
        'designated parking areas is banned from the light-up for good (for a company, its whole group).',
     # unverified
     '富山地鐵兩個團的價錢與回程時間：寫在官網的圖片裡，本站沒有轉成文字。':
        "Prices and return times of the two Toyama Chiho Railway tours: they're in an image on its website, and we haven't transcribed them.",
     '北鐵巴士的空位：預約頁沒有公開空位狀態，要進到預約流程才看得到。':
        "Seats on the Hokutetsu Bus tour: its booking page doesn't show availability until you start booking.",
     '加越能 A 團 2、3 號車與濃飛 A 團其他車次以外的空位：本站只逐台查了一部分，訂位網站上每一台車各自顯示。':
        'Seats on every bus: the booking site shows each bus separately, and we only checked some of them (not buses 2 and 3 of Kaetsuno Tour A, for example).',
     '海外的信用卡能不能在白川郷観光協会的停車場預約頁刷：官網只寫刷卡付款，沒寫卡別。':
        "Whether cards issued outside Japan work on the Shirakawa-go Tourist Association's parking booking page: it only says payment is by card, without listing brands.",
     'KKday、Klook 上的白川鄉點燈團有沒有在官方旅行社名單裡：名單 12/2 才公布。':
        'Whether light-up tours sold on booking platforms are on the official travel agency list, which is published on Dec 2.',
    }

    def _esk_t(s):
        e = _ESK_T.get(s)
        if e is None:
            _en_todo.append(f'白川鄉點燈：「{s[:20]}」沒有英文')
        return e

    _ESK_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _esk_md(s, wd=True):
        d = datetime.date.fromisoformat(s) if isinstance(s, str) else s
        return f'{_EN_MON[d.month - 1]} {d.day}' + (f' ({_ESK_WD[d.weekday()]})' if wd else '')

    def _esk_lk(u, label):
        return f'<a href="{html.escape(u)}" rel="nofollow noopener" target="_blank">{html.escape(label)}</a> (in Japanese)'

    _esk_time = SKG['time'].replace('～', ' to ')
    _esk_dates = ', '.join(_esk_md(d) for d in SKG['dates'])
    _esk_year = SKG['dates'][0][:4]
    _esk_sc = _esk_md(SKG['seats_checked'], False)
    _esk_ck = _esk_md(SKG['checked'], False) + ', ' + SKG['checked'][:4]

    if not _skg_up:
        _esk_ans = f'The four light-up nights of {_esk_year} have all ended.'
    elif _skg_up[0] == _skg_iso:
        _esk_ans = f'The light-up is on tonight ({_esk_time}); only people who booked ahead and have an entry ticket can get in.'
    else:
        _n = (datetime.date.fromisoformat(_skg_up[0]) - _skg_today).days
        _esk_ans = (('First light-up night ' if _skg_up[0] == SKG['dates'][0] else 'Next light-up night ')
                    + f'{_esk_md(_skg_up[0])}: {_n} day{"s" if _n != 1 else ""} to go')
    _esk_dl = [x for x in _skg_dl if _ESK_T.get(x[2])]
    if _esk_dl:
        _d, _t, _w = _esk_dl[0]
        _esk_next = ('Today' if _d == _skg_iso else f'Next date: {_esk_md(_d)}') + f', {_t} Japan time: {_esk_t(_w)}.'
    elif _skg_up:
        _esk_next = 'All the official sale times have passed; the only seats left are ones that open up when people cancel bus tours.'
    else:
        _esk_next = f'For {_esk_year}, the official arrangements were announced on Oct 1 of the year before.'

    _esk_still = ''
    if _skg_up:
        _parts = [f'{_esk_md(d)} at {t}, {_esk_t(w)}' for d, t, w in _esk_dl]
        _parts.append(f'The odd seat on bus tours that only visit the village (as of {_esk_sc})')
        _esk_still = '<li><b>Still possible</b>: ' + html.escape('. '.join(_parts)) + '.</li>'

    _esk_ways = ''.join(
        f'<h3>{w["no"]} {html.escape(_esk_t(w["name"]))}</h3>'
        f'<ul class="lede"><li><b>Observation deck</b>: {html.escape(_esk_t(w["deck"]))}</li>'
        f'<li>{html.escape(_esk_t(w["status"]))}</li></ul>'
        f'<p class="disc">Source: {_esk_lk(w["src"], "official page")}.</p>'
        for w in SKG['ways'] if all(_ESK_T.get(w[k]) for k in ('name', 'deck', 'status')))
    for w in SKG['ways']:
        for k in ('name', 'deck', 'status'):
            _esk_t(w[k])

    _esk_rows = ''
    for t in SKG['tours']:
        _f = [_esk_t(t[k]) for k in ('co', 'from', 'course', 'price', 'time', 'seats')]
        if not all(_f):
            continue
        _esk_rows += (f'<tr><td><b>{html.escape(_f[0])}</b><br><small>from {html.escape(_f[1])}</small></td>'
                      f'<td>{html.escape(_f[2])}</td><td>{"Yes" if t["deck"] else "No"}</td>'
                      f'<td>{html.escape(_f[3])}</td><td>{html.escape(_f[4])}</td>'
                      f'<td>{html.escape(_f[5])}<br><small><a href="{html.escape(t["url"])}" rel="nofollow noopener" target="_blank">bus company page</a></small></td></tr>')

    _esk_park = _esk_t(SKG['ways'][1]['status']) or ''
    _esk_faq = [
     (f'When is the Shirakawa-go light-up in {_esk_year}?',
      f'Only on four nights: {_esk_dates}, {_esk_time} each night, in the gassho-zukuri village of Ogimachi in Shirakawa village.'),
     ('Do I need to book for the Shirakawa-go light-up? Can I just turn up?',
      "You need to book. The official rules say it's reservation-only, with no entry tickets sold on the day, and anyone without one is turned back at "
      'the village entrance. On light-up days a gate goes up at the entrance from 15:30, so daytime visitors also have to be in before then.'),
     ('What are the ways to attend the Shirakawa-go light-up?',
      'The official site lists five: stay overnight in Shirakawa village, drive yourself and book the dedicated parking, come by taxi (which also needs '
      'a parking booking), join a light-up tour from one of five regional bus companies, or join a travel agency tour. The tourist association only '
      'handles the first three; book bus and travel agency tours with each company directly.'),
     ('How do I get up to the observation deck during the light-up?', _esk_t(SKG['deck']) or ''),
     ('How do I book parking for the light-up, and how much is it?', _esk_park),
     ("I don't have a car. Can I go by bus?",
      f'Not by regular bus. {_esk_t(SKG["bus_last"]) or ""} Join a light-up tour from Nohi, Kaetsuno, Toyama Chiho Railway, Hokutetsu or Iruka Kotsu. '
      f'When we checked on {_esk_sc}, the tours that include an observation deck ticket were all full.'),
     ('How does the lodging lottery work?',
      f'For {_esk_year}, entries were taken by email from Oct 1 to Oct 31, and winning emails were sent on Nov 10; no email means you weren\'t drawn. '
      'There is no waiting list. Places given up by winners were to be offered first come, first served at 13:00 on Nov 26, announced separately on '
      "the tourist association's website."),
     ('Can I visit in the daytime on a light-up day?', _esk_t(SKG['day']) or ''),
    ]
    _esk_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _esk_faq]},
                         ensure_ascii=False)
    _esk_unv = ''.join(f'<li>{html.escape(_esk_t(x))}</li>' for x in SKG['unverified'] if _esk_t(x))

    _esk_html = (
      en_head(f'Shirakawa-go Light-up {_esk_year}: The Four Dates, How to Book, Bus Tours, Parking and Observation Deck Tickets',
              f'The Shirakawa-go winter light-up in {_esk_year} runs on only four nights, {_esk_dates}. It is reservation-only, with no tickets on the day. '
              'The five official ways to attend, the lodging lottery, parking sales, the bus company tours with prices and seats, and the only two ways to get '
              'an observation deck ticket.',
              '/japan-shirakawago-lightup/', '<script type="application/ld+json">' + _esk_ld + '</script>')
      + en_topnav('/japan-shirakawago-lightup/')
      + f'<h1>Shirakawa-go light-up {_esk_year}: how to book, and which options are left</h1>'
      + f'<p class="lede">The winter light-up of the gassho-zukuri village of Shirakawa-go runs on only four nights in {_esk_year}: {_esk_dates}, {_esk_time}. '
        'Everything from lodging and parking to bus tours must be booked in advance; no entry tickets are sold on the day, and anyone without one is '
        'turned back at the village entrance. The rules below are from the Shirakawa-go Tourist Association (白川郷観光協会) and the bus companies\' '
        f'own pages, checked on {_esk_ck}.</p>'
      + '<div class="today">'
        f'<div class="tday">Japan time: {_esk_md(_skg_today)}</div>'
        f'<div class="tans">{html.escape(_esk_ans)}</div>'
        f'<div class="tsub">{html.escape(_esk_next)}</div></div>'
      + '<div class="tldr"><ul>'
        '<li><b>No tickets on the day</b>: you must book ahead, using one of the five official ways.</li>'
        "<li><b>Observation deck tickets aren't sold on their own</b>: you only get one with a village lodging plan or a bus company tour that includes it, "
        f'and when we checked on {_esk_sc} those tours were all full.</li>'
      + _esk_still
      + '</ul></div>'
      + '<h2>Five ways to attend</h2>'
      + '<p class="lede">The tourist association only handles ① to ③; for ④ and ⑤, go to the bus company or travel agency directly.</p>'
      + _esk_ways
      + '<h2>Light-up tours from regional bus companies</h2>'
      + f'<p class="lede">Seats are as shown on the booking sites on {_esk_sc}. They change with cancellations and extra buses, so check the booking page '
        f'before you book. {html.escape(_esk_t(SKG["tour_rules"]) or "")}</p>'
      + '<div class="tw"><table><thead><tr><th>Bus company</th><th>Tour</th><th>Observation deck</th><th>Price</th>'
        f'<th>Times</th><th>Seats on {_esk_sc}</th></tr></thead><tbody>'
      + _esk_rows + '</tbody></table></div>'
      + '<h2>The observation deck</h2>'
      + f'<p class="lede">{html.escape(_esk_t(SKG["deck"]) or "")}</p>'
      + '<h2>Visiting in the daytime on light-up days</h2>'
      + f'<p class="lede">{html.escape(_esk_t(SKG["day"]) or "")}</p>'
      + f'<p class="disc">Source: {_esk_lk(SKG["src_day"], "notes for light-up days")}.</p>'
      + '<h2>Getting back, weather and rules</h2>'
      + '<div class="tldr"><ul>'
        f'<li><b>Getting back</b>: {html.escape(_esk_t(SKG["bus_last"]) or "")}</li>'
        f'<li><b>Weather</b>: {html.escape(_esk_t(SKG["cold"]) or "")}</li>'
        f'<li><b>Rules</b>: {html.escape(_esk_t(SKG["rules"]) or "")}</li>'
        '</ul></div>'
      + ("<h2>What we couldn't confirm</h2><div class=\"tldr\"><ul>" + _esk_unv + '</ul></div>' if _esk_unv else ''))
    _esk_see = [(u, t, s) for u, t, s in (
        ('/japan-takayama-shirakawago-bus/', '🚌 Takayama to Shirakawa-go bus', 'Which daytime buses need booking'),
        ('/japan-ginzan-onsen/', '♨️ Ginzan Onsen in winter', 'Day visitors must book the shuttle bus'),
        ('/japan-zao-juhyo/', '🌲 Zao snow monsters', 'Ropeway, light-up nights and snowcats'),
        ) if EN_PAGES.get(u)]
    if _esk_see:
        _esk_html += ('<h2>See also</h2><div class="cities">'
                      + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{t}</b><s>{s}</s></a>' for u, t, s in _esk_see) + '</div>')
    _esk_html += (faq_visible(_esk_faq, 'FAQ')
                  + '<p class="disc">The announcements of the Shirakawa-go Tourist Association and each bus company take precedence, and this summary may have '
                    f'gaps. Checked on {_esk_ck}. Sources: {_esk_lk(SKG["src"], "event outline")}, {_esk_lk(SKG["src_lodge"], "lodging lottery results")}, '
                    f'{_esk_lk(SKG["src_park"], "parking booking")}.</p>'
                  + en_foot())
    write('en/japan-shirakawago-lightup/index.html', _esk_html)
    pages.append(('/en/japan-shirakawago-lightup/', 0.6))
