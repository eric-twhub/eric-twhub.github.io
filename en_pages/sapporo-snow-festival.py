# page: /sapporo/snow-festival/ | Sapporo Snow Festival 2027: dates, the three sites and hours | Winter and seasonal events
# 札幌雪祭英文版。資料同 snowfes.json，日期沿用中文區塊的 _snf_a、_snf_b、_snf_days、_snf_today。
# 英文翻譯放在 _ESF_T（中文原句 → 英文），對不到的那一句英文頁先不放。
# _ESF_OF 是翻譯當時 snowfes.json（不含 _ 開頭的說明欄、checked 與 fares）的雜湊。
# 不放：春節連假重疊與各國假日表、台北出發的機票快照與 Trip.com 連結、住宿 CTA（中文頁的這幾個角度是寫給台灣讀者的）。
if 'SNF' in globals():
    _ESF_OF = '2aa85b27'   # 12/13：中文 12/7 加了大通站住宿 24 家（hotels），英文照原設計不放住宿
    _esf_src = {k: v for k, v in SNF.items() if not k.startswith('_') and k not in ('checked', 'fares')}
    _esf_h = hashlib.sha1(json.dumps(_esf_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _esf_h != _ESF_OF:
        _en_todo.append(f'札幌雪祭：snowfes.json 改過（新雜湊 {_esf_h}），對照 _ESF_T 更新英文後改 _ESF_OF')

    _ESF_SKIP = {'雪祭期間札幌的住宿價格：本站沒有查。', '雪祭期間札幌的住宿價格與空房：這頁沒有查，上面的住宿只列距離與評分。'}   # 住宿那一題英文頁不放
    _ESF_T = {
     '2026 年 12 月中旬': 'mid-December 2026',
     # venues
     '大通會場': 'Odori site',
     '大通公園的西 1 丁目到西 11 丁目，全長約 1.1 公里，在市中心': 'Odori Park from West 1-chome to West 11-chome, about 1.1 km long, in the city center',
     '公園全天開放，點燈到 22:00': 'The park is open all day; lit until 22:00',
     '地下鐵南北線、東西線、東豐線「大通」站出來就是': 'Right outside Odori Station on the Namboku, Tozai and Toho subway lines',
     '主會場。大雪像、中小雪像、市民雪像都在這裡，2026 年大通會場共 136 座。':
        'The main site, with the large snow sculptures, medium and small ones, and sculptures made by local residents; there were 136 at the Odori site in 2026.',
     '薄野會場（すすきの）': 'Susukino site (すすきの)',
     '南 4 條到南 6 條之間的札幌站前通（西 3、4 丁目）': 'Sapporo Ekimae-dori between Minami 4-jo and Minami 6-jo (West 3 and 4-chome)',
     '全天開放，點燈到 23:00，最後一天到 22:00': 'Open all day; lit until 23:00 (22:00 on the last day)',
     '地下鐵南北線「すすきの」站出來就是': 'Right outside Susukino Station on the Namboku subway line',
     '冰雕會場，2026 年展出 60 座，有把魚凍在裡面的冰雕。': 'The ice sculpture site: 60 were shown in 2026, including sculptures with fish frozen inside.',
     'Tsudome 會場（つどーむ）': 'Tsudome site (つどーむ)',
     '東區榮町的札幌市體育交流設施（コミュニティドーム）': "Sapporo's Community Dome sports facility (コミュニティドーム) in Sakaemachi, Higashi ward",
     '10:00～16:00，人多時部分設施會提早停止受理': "10:00 to 16:00; when it's busy, some activities stop taking people early",
     '地下鐵東豐線「榮町」站走路約 15 分鐘，或坐接駁巴士': "About 15 minutes' walk from Sakaemachi Station on the Toho subway line, or take the shuttle bus",
     '雪地遊樂會場：大型溜滑梯、雪上泛舟，室內有吃的和休息區。沒有一般停車場。':
        "The snow play site: big slides and snow rafting, with food and rest areas indoors. There's no public parking.",
     # tips
     '全部會場免費，不用買票。': 'All sites are free; no tickets needed.',
     '2 月的札幌平均氣溫 -2.3℃，官方建議毛衣外面再穿厚外套，帽子、耳罩、手套都要。':
        'Sapporo averages -2.3°C in February. The official advice is a heavy coat over a sweater, plus a hat, earmuffs and gloves.',
     '路面常常結冰，鞋底沒有溝紋會滑。可以買套在鞋外面的防滑釘，官方寫一個約 1,000 円，大通會場的官方商店、附近便利商店、JR 與地下鐵站的小賣店都有賣；官方商店也免費借手杖。':
        'Sidewalks are often icy, and shoes without treads will slip. You can buy ice grips that slip over your shoes: the official site says about ¥1,000, '
        'sold at the official shop at the Odori site, nearby convenience stores and kiosks in JR and subway stations. The official shop also lends walking sticks for free.',
     '雪祭最後一天結束後的隔天早上，雪像就會被拆掉（怕倒塌），2/12 以後到就看不到了。':
        "The sculptures are taken down the morning after the last day (so they don't collapse); arrive on Feb 12 or later and you won't see them.",
     '薄野的冰雕在開幕前 3 天左右開始雕，開幕前去可以看到製作過程；大通和 Tsudome 開幕前不能進會場。':
        'Carving of the Susukino ice sculptures starts about 3 days before opening, so you can watch them being made if you go early; the Odori and '
        'Tsudome sites are closed until opening.',
     'Tsudome 會場的大型溜滑梯（チューブスライダー）2026 年在週末與假日人多時要先拿號碼牌，10:00 起發第一輪。':
        'In 2026 the big tube slide (チューブスライダー) at Tsudome needed a numbered ticket on busy weekends and holidays, with the first batch handed out from 10:00.',
     # airport
     '新千歲機場到大通、薄野：從大通公園坐巴士約 1 小時 10 分；到札幌站坐 JR 約 1 小時。':
        'New Chitose Airport to Odori and Susukino: about 1 hour 10 minutes by bus between the airport and Odori Park, or about 1 hour by JR train to Sapporo Station.',
     # unverified
     '2027 年的大雪像主題、會場地圖、活動時間：官網寫 12 月中旬才更新。':
        'The 2027 large sculpture themes, site maps and event times: the official site says these are updated in mid-December.',
     '機場與大通附近的行李寄放處：官方寫會開設，但 2027 年的地點與時間還沒公布。':
        "Luggage storage at the airport and near Odori: the official site says it will be offered, but the 2027 locations and hours haven't been announced.",
    }

    def _esf_t(s):
        e = _ESF_T.get(s)
        if e is None:
            _en_todo.append(f'札幌雪祭：「{s[:20]}」沒有英文')
        return e

    _ESF_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _esf_md(d, wd=True):
        if isinstance(d, str):
            d = datetime.date.fromisoformat(d)
        return f'{_EN_MON[d.month - 1]} {d.day}' + (f' ({_ESF_WD[d.weekday()]})' if wd else '')

    def _esf_lk(u, label):
        return f'<a href="{html.escape(u)}" rel="nofollow noopener" target="_blank">{html.escape(label)}</a>'

    _esf_span = f'{_esf_md(_snf_a)} to {_esf_md(_snf_b)}'
    _esf_cu = _esf_t(SNF['content_update']) or 'mid-December'
    _esf_n = len(_snf_days)
    _e = SNF['edition']
    _esf_ord = f"{_e}{'th' if 10 <= _e % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(_e % 10, 'th')}"

    if _snf_today < _snf_a:
        _k = (_snf_a - _snf_today).days
        _esf_ans = f'{_k} day{"s" if _k != 1 else ""} until it opens'
        _esf_sub = f'The {SNF["year"]} festival runs {_esf_span}, with all three sites open at the same time.'
    elif _snf_today <= _snf_b:
        _esf_ans = f'The festival is on: day {(_snf_today - _snf_a).days + 1}'
        _esf_sub = f'{_esf_md(_snf_b)} is the last day; the sculptures come down the next morning.'
    else:
        _esf_ans = f'The {SNF["year"]} festival ended on {_esf_md(_snf_b)}'
        _esf_sub = "This page will be updated once the official site announces next year's dates."

    _esf_rows = ''
    for v in SNF['venues']:
        f = [_esf_t(v[k]) for k in ('name', 'where', 'hours', 'go', 'what')]
        if not all(f):
            continue
        _esf_rows += (f'<tr><td>{html.escape(f[0])}</td><td>{html.escape(f[1])}</td><td>{html.escape(f[2])}</td><td>{html.escape(f[3])}</td>'
                      f'<td>{html.escape(f[4])} {_esf_lk(SNF[v["src"]], "Site page")} (in Japanese)</td></tr>')
    _esf_tips = ''.join(f'<li>{html.escape(_esf_t(x))}</li>' for x in SNF['tips'] if _esf_t(x))
    _esf_unv = ''.join(f'<li>{html.escape(_esf_t(x))}</li>' for x in SNF['unverified'] if x not in _ESF_SKIP and _esf_t(x))
    _esf_ck = datetime.date.fromisoformat(SNF['checked'])

    _esf_faq = [
     (f'When is the Sapporo Snow Festival {SNF["year"]}?',
      f'The {SNF["year"]} festival is the {_esf_ord}, running {_esf_n} days from {_esf_span}. '
      'The Odori, Susukino and Tsudome sites are all open over the same dates.'),
     ('Do I need a ticket for the Sapporo Snow Festival?', 'No. The official site says all sites are free.'),
     ('How late can I see the sculptures at night?',
      'The Odori site is a park, open all day, with the lights on until 22:00. The Susukino ice sculptures are also on show all day, lit until 23:00 '
      '(22:00 on the last day). The Tsudome site is only open from 10:00 to 16:00.'),
     (f'Can I still see the sculptures on {_esf_md(_snf_b + datetime.timedelta(days=1), False)} or later?',
      "No. The official site says the snow and ice sculptures are taken down the morning after the festival ends, so they don't collapse."),
     (f'What are the {SNF["year"]} sculpture themes?',
      f'The official site said the {SNF["year"]} site details would be updated in {_esf_cu}; until then, the site pages show the 2026 content.'),
     ('What should I wear to the Sapporo Snow Festival?',
      'Sapporo averages -2.3°C in February. The official advice is a heavy coat over a sweater, plus a hat, earmuffs and gloves. Sidewalks are often icy: '
      'if your soles have no tread, buy ice grips that slip over your shoes. The official site says they cost about ¥1,000 and are sold at the official '
      'shop at the festival and at convenience stores.'),
     ('How long does it take from New Chitose Airport?', _esf_t(SNF['airport']) or ''),
    ]
    _esf_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _esf_faq]},
                         ensure_ascii=False)
    _esf_ev = json.dumps({'@context': 'https://schema.org', '@type': 'Event',
        'name': f'Sapporo Snow Festival {SNF["year"]}',
        'startDate': SNF['start'], 'endDate': SNF['end'],
        'eventStatus': 'https://schema.org/EventScheduled',
        'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
        'isAccessibleForFree': True,
        'location': {'@type': 'Place', 'name': 'Odori Park',
                     'address': {'@type': 'PostalAddress', 'addressLocality': 'Sapporo',
                                 'addressRegion': 'Hokkaido', 'addressCountry': 'JP'}},
        'url': SNF['src']}, ensure_ascii=False)

    _esf_html = (
      en_head(f'Sapporo Snow Festival {SNF["year"]}: {_esf_md(_snf_a, False)} to {_esf_md(_snf_b, False)}, the Three Sites, Night Hours and Getting There',
              f'The Sapporo Snow Festival {SNF["year"]} runs {_esf_span} at three free sites: Odori, Susukino and Tsudome. '
              'Opening and light-up hours for each site, how to get there, what to wear on icy streets, and when the sculptures come down.',
              '/sapporo/snow-festival/',
              '<script type="application/ld+json">' + _esf_ld + '</script>'
              '<script type="application/ld+json">' + _ev_more(_esf_ev, EN_PAGES['/sapporo/snow-festival/'],
                  f'The Sapporo Snow Festival {SNF["year"]} runs {_esf_span} at three free sites: Odori, Susukino and Tsudome.') + '</script>')
      + en_topnav('/sapporo/snow-festival/')
      + f'<h1>Sapporo Snow Festival {SNF["year"]}: {_esf_md(_snf_a, False)} to {_esf_md(_snf_b, False)}</h1>'
      + f'<p class="lede">The Sapporo Snow Festival (さっぽろ雪まつり) in {SNF["year"]} is the {_esf_ord}, running {_esf_n} days from {_esf_span}. '
        'Its three sites, Odori, Susukino and Tsudome, are open at the same time, and all are free. '
        f'Dates, hours and access below are from the official site, checked on {_esf_md(_esf_ck, False)}, {_esf_ck.year}.</p>'
      + '<div class="today">'
        f'<div class="tday">Japan time: {_esf_md(_snf_today)}</div>'
        f'<div class="tans">{html.escape(_esf_ans)}</div>'
        f'<div class="tsub">{html.escape(_esf_sub)}</div></div>'
      + '<div class="tldr"><ul>'
        f'<li><b>Dates</b>: {_esf_span}, all three sites at once.</li>'
        '<li><b>Free</b>: no tickets for any site.</li>'
        '<li><b>At night</b>: Odori is lit until 22:00 and Susukino until 23:00 (22:00 on the last day); Tsudome is only open 10:00 to 16:00.</li>'
        f'<li><b>Sculpture themes</b>: the official site updates the {SNF["year"]} site details in {_esf_cu}.</li>'
        '</ul></div>'
      + '<h2>The three sites</h2>'
      + '<div class="tw"><table><thead><tr><th>Site</th><th>Where</th><th>Hours</th><th>Getting there</th><th>What\'s there</th>'
        '</tr></thead><tbody>' + _esf_rows + '</tbody></table></div>'
      + f'<p class="disc">Hours and access are from the {_esf_lk(SNF["src"], "Sapporo Snow Festival official site")} and its '
        f'{_esf_lk(SNF["src_faq"], "FAQ")} (in Japanese). "What\'s there" describes what each site has every year, with 2026 numbers; '
        f'the official site updates the {SNF["year"]} content in {_esf_cu}.</p>'
      + '<h2>Before you go</h2>'
      + f'<div class="tldr"><ul>{_esf_tips}</ul></div>'
      + f'<p class="disc">Sources (in Japanese): {_esf_lk(SNF["src_faq"], "official FAQ")}, {_esf_lk(SNF["src_walk"], "how to walk on icy streets")}, '
        f'{_esf_lk(SNF["src_tsudome"], "Tsudome site page")}.</p>'
      + '<h2>From New Chitose Airport</h2>'
      + f'<p class="lede">{html.escape(_esf_t(SNF["airport"]) or "")} The official {_esf_lk(SNF["src_access"], "access page")} (in Japanese) '
        'has maps from Sapporo Station to each site.</p>'
      + ("<h2>What we couldn't confirm yet</h2><div class=\"tldr\"><ul>" + _esf_unv + '</ul></div>' if _esf_unv else ''))
    _esf_see = [(u, t, s) for u, t, s in (
        ('/japan-ryuhyo-monogatari/', '🧊 Ryuhyo Monogatari drift ice train', 'Abashiri, around the same weeks'),
        ('/japan-zao-juhyo/', '🌲 Zao snow monsters', 'Another winter sight in northern Japan'),
        ) if EN_PAGES.get(u)]
    if _esf_see:
        _esf_html += ('<h2>See also</h2><div class="cities">'
                      + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{t}</b><s>{s}</s></a>' for u, t, s in _esf_see) + '</div>')
    _esf_html += (faq_visible(_esf_faq, 'FAQ')
                  + '<p class="disc">The Sapporo Snow Festival official site takes precedence, and this summary may have gaps. '
                    f'Checked on {_esf_md(_esf_ck, False)}, {_esf_ck.year}.</p>'
                  + en_foot())
    write('en/sapporo/snow-festival/index.html', _esf_html)
    pages.append(('/en/sapporo/snow-festival/', 0.6))
