# page: /hakodate/christmas-fantasy/ | Hakodate Christmas Fantasy: tree lighting, fireworks and one evening's plan | Winter and seasonal events
# 函館聖誕夢幻節英文版。資料同 hakodate-xmas.json；日期與「今天有沒有開」照中文頁的算法當場算，
# 中文的說明文字在這個檔翻成英文（_EHX_TIME、_EHX_UNV 以中文字串對應，對不到的那一項英文頁先不放）。
# _EHX_OF 是翻譯當時 hakodate-xmas.json（不含 _ 開頭的註解與 checked）的雜湊：中文改了會印「英文版待更新」。
# 中文頁 gen.py 裡寫死的段落（一晚怎麼排、交通、FAQ）也照翻；改了中文那段要記得一起改。
# 英文頁不放台灣出發的機票連結。這頁中文版沒有平台商品。
if 'HXM' in globals():
    _EHX_OF = '565f4b93'
    _ehx_src = {k: v for k, v in HXM.items() if not k.startswith('_') and k != 'checked'}
    _ehx_h = hashlib.sha1(json.dumps(_ehx_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ehx_h != _EHX_OF:
        _en_todo.append(f'函館聖誕夢幻節：hakodate-xmas.json 改過（新雜湊 {_ehx_h}），對照 en_pages/hakodate-christmas-fantasy.py 更新英文後改 _EHX_OF')

    _EHX_TIME = {
     '聖誕樹點燈（12/1 只從 18:00 開始）': 'The tree lights up (on Dec 1, only from 18:00)',
     '暫時熄燈（到 18:00）': 'The lights go off for a while (until 18:00)',
     '點燈式：重新點燈＋煙火': 'Lighting ceremony: the tree lights up again, with fireworks',
     '紅色聖誕樹（約 15 分鐘）': 'The tree turns red (about 15 minutes)',
     '湯品吧收攤': 'The soup bar closes',
     '聖誕樹熄燈': 'The tree lights go off',
    }
    _EHX = {
     'soup_price': '¥700 a cup (tax included)',
     'soup_where': "On the sidewalk along the venue's main street",
     'rw_fare': 'round trip ¥1,800 for adults and ¥900 for children; one way ¥1,200 for adults',
     'tw_fare': '¥1,200 for adults, ¥900 for junior high and high school students, ¥600 for elementary school students',
     's_home': "the organizers' home page (this year's announcement)",
     's_tree': "the organizers' event introduction",
     's_info': "the organizers' venue information",
     'illumi': ('Last year the Hakodate illumination (around Hachiman-zaka slope and Kaiko-dori street) ran from Nov 29, 2025 to Mar 31, 2026, '
                "lit from sunset to 22:00. This year's dates haven't been announced yet."),
    }
    _EHX_UNV = {
     '2026 年湯品吧有哪些店、怎麼付款：官網子頁還是去年的；去年是 PayPay 或會場自動售票機（只收現金）':
        "Which stalls are at the soup bar this year and how to pay: the official site's sub-pages are still last year's. Last year it was PayPay or the venue's ticket machines (cash only)",
     '2026 年的特別煙火日：去年有 JRA 函館競馬場贊助的加量煙火（5 天），今年官方還沒公布':
        "Special fireworks nights this year: last year there were bigger displays sponsored by JRA Hakodate Racecourse (5 nights); nothing announced yet this year",
     '會場周邊交通管制的日期：去年是活動期間 16:00～20:30，今年還沒公布':
        'Traffic restrictions around the venue: last year 16:00 to 20:30 during the event; not announced yet this year',
     '五稜郭的星形燈飾：今年的日期我們沒查到官方公告':
        "The star-shaped illumination at Goryokaku: we couldn't find an official announcement of this year's dates",
     '函館燈飾（八幡坂一帶）2026～27 年的日期：官方還沒公布':
        'Dates of the Hakodate illumination (around Hachiman-zaka) for 2026-27: not announced yet',
    }

    _ehx_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _ehx_f, _ehx_t = datetime.date.fromisoformat(HXM['from']), datetime.date.fromisoformat(HXM['to'])
    _EHX_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _ehx_md(d):
        return f'{_EHX_WD[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _ehx_a(u, t, ja=True):
        return (f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener"' + (' hreflang="ja"' if ja else '') + f'>{t}</a>'
                + (' (in Japanese)' if ja else ''))

    if _ehx_today < _ehx_f:
        _ehx_now = (f'Today is {_ehx_md(_ehx_today)}: {(_ehx_f - _ehx_today).days} days to go. '
                    f'{_ehx_md(_ehx_f)} is the first day, when the tree only lights up from 18:00.')
    elif _ehx_today <= _ehx_t:
        _ehx_now = (f'It\'s on today ({_ehx_md(_ehx_today)}): '
                    + ('the tree lights up for the first time at 18:00. ' if _ehx_today == _ehx_f else
                       'the lights come on at 16:30, with the lighting ceremony and fireworks at 18:00. ')
                    + f'It runs until {_ehx_md(_ehx_t)}.')
    else:
        _ehx_now = "This year's Hakodate Christmas Fantasy is over. Next year's dates are usually announced in the autumn."

    _ehx_rows = ''
    for _ehx_t0, _ehx_x in HXM['times']:
        if _ehx_x not in _EHX_TIME:
            _en_todo.append(f'函館聖誕夢幻節：時間表「{_ehx_x}」沒有英文')
            continue
        _ehx_rows += f'<tr><td>{html.escape(_ehx_t0)}</td><td>{html.escape(_EHX_TIME[_ehx_x])}</td></tr>'
    _ehx_tbl = ('<div class="tw qk" style="max-width:560px"><table><thead><tr><th>Time</th><th>What happens</th></tr></thead><tbody>'
                + _ehx_rows + '</tbody></table></div>'
                '<p class="disc">The same every day. Times may change, or the event may be called off, in bad weather; '
                'whether the fireworks go ahead is decided on the spot, depending on the wind.</p>')
    _ehx_unv = []
    for _ehx_x in HXM['unverified']:
        if _ehx_x not in _EHX_UNV:
            _en_todo.append(f'函館聖誕夢幻節：查不到清單「{_ehx_x}」沒有英文')
            continue
        _ehx_unv.append(_EHX_UNV[_ehx_x])

    _ERW, _ETW, _ESP = HXM['ropeway'], HXM['tower'], HXM['soup']
    _ehx_dates = f'{_ehx_md(_ehx_f)} to {_ehx_md(_ehx_t)}, {_ehx_f.year}'
    _ehx_faq = [
     (f'When is Hakodate Christmas Fantasy {_ehx_f.year}?',
      f'{_ehx_dates}, every day. The tree is lit 16:30 to 17:45 and 18:00 to 22:00; on {_EN_MON[_ehx_f.month - 1]} {_ehx_f.day} it only lights up from 18:00.'),
     ('What time are the fireworks?',
      'Every day of the event, at the 18:00 lighting ceremony. The organizers say they decide on the spot whether to set them off, depending on the wind and other conditions.'),
     ('Do I need a ticket?',
      f'No. The venue is on the water in front of the Kanemori Red Brick Warehouses, and you just walk there to see it. '
      f'The only thing you pay for is the soup bar, {_EHX["soup_price"][0].lower() + _EHX["soup_price"][1:]}.'),
     ('What time does the tree turn red?',
      'Three times a night, at 18:30, 19:30 and 20:30, for about 15 minutes each time.'),
     ('Does the tree still come from Canada?',
      "No. The organizers' site says the tree used to be a fir from Hakodate's sister city, Halifax in Canada, but they stopped because the needles "
      'dried out on the way and shipping was unreliable. It is now a Sakhalin fir (todomatsu) from Hokkaido.'),
     ('Is there time for the Mount Hakodate ropeway night view afterwards?',
      f'Yes. In winter (Oct 1 to Apr 19) the last ropeway up is at 20:30 and the last one down at 21:00; {_EHX["rw_fare"]}. '
      'Going after the 18:00 fireworks leaves plenty of time, though queues can be long at busy times.'),
    ]
    _ehx_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ehx_faq]},
                         ensure_ascii=False)
    _ehx_see = ''.join(
        f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
        for z, t, s in (('/tokyo/christmas-market/', '🎄 Tokyo Christmas markets', 'Which need tickets, and when they open'),
                        ('/sapporo/snow-festival/', '⛄ Sapporo Snow Festival', 'Dates and how to plan around them'),
                        ('/hakodate/ropeway/', '🚡 Mount Hakodate ropeway', 'Sunset times and getting up in winter'),
                        ('/japan-asahiyama-zoo/', '🐧 Asahiyama Zoo penguin walk', 'Another Hokkaido winter sight'))
        if z in EN_PAGES)
    _ehx_cafe = (f'<div class="ill sp">{open("illust/st/cafe.svg", encoding="utf-8").read()}</div>' if os.path.exists('illust/st/cafe.svg') else '')

    write('en/hakodate/christmas-fantasy/index.html',
      en_head(f'Hakodate Christmas Fantasy {_ehx_f.year}: Tree Lighting and Fireworks Every Night at 6pm, Red Tree Times, Soup Bar and the Ropeway',
              f'Hakodate Christmas Fantasy {_ehx_f.year} runs {_ehx_dates} on the water by the Kanemori Red Brick Warehouses, free. '
              'Lights from 16:30, lighting ceremony and fireworks at 18:00, the red tree at 18:30, 19:30 and 20:30, '
              'soup bar ¥700 a cup, and how to fit in the Mount Hakodate ropeway (last ride up 20:30 in winter) or Goryokaku Tower (closes 18:00).',
              '/hakodate/christmas-fantasy/', '<script type="application/ld+json">' + _ehx_ld + '</script>')
      + en_topnav('/hakodate/christmas-fantasy/')
      + '<article class="art xm">'
      + f'<h1>Hakodate Christmas Fantasy {_ehx_f.year}: fireworks every night at 6, and how to spend the evening</h1>'
      + f'<p class="by">Updated {HXM["checked"]} · from the organizers\' site and each venue\'s official site</p>'
      + '<p class="ap">Every December a huge Christmas tree stands on the water in front of Hakodate\'s red brick warehouses. '
        'It lights up at 6 every evening with fireworks, right up to Christmas Day. It is the city\'s signature winter event, '
        'and it is free: just walk down to the waterfront.</p>'
        f'<p class="ap">In short: it runs <mark>{_ehx_dates}, with the lighting ceremony and fireworks at 18:00 every day</mark>, '
        'and the tree turns red three times a night. You still have time for the Mount Hakodate ropeway night view afterwards.</p>'
      + f'<p class="sticky">{html.escape(_ehx_now)}</p>'
      + '<nav class="atoc"><b>On this page</b><ol>'
        '<li><a href="#time">The evening\'s schedule</a></li>'
        '<li><a href="#plan">If you only have one evening</a></li>'
        '<li><a href="#soup">The soup bar</a></li>'
        '<li><a href="#go">Getting there</a></li>'
        '<li><a href="#faq">FAQ</a></li></ol></nav>'
      + '<h2 id="time">The evening\'s schedule</h2>' + _ehx_tbl
      + f'<div class="memo"><b class="mt">Hakodate Christmas Fantasy {_ehx_f.year}</b><dl>'
        f'<dt>Dates</dt><dd>{_ehx_md(_ehx_f)} to {_ehx_md(_ehx_t)}, every day</dd>'
        '<dt>Where</dt><dd>On the water in front of the Kanemori Red Brick Warehouses (Suehiro-cho, Hakodate)</dd>'
        '<dt>Entry</dt><dd>Free</dd>'
        '<dt>The tree</dt><dd>A Sakhalin fir from Hokkaido; it no longer comes from Canada</dd></dl>'
        f'<p class="lk">{_ehx_a(HXM["src"], "Official site")} {_ehx_a(HXM["fb"], "Official Facebook (cancellation notices)")}</p></div>'
      + '<h2 id="plan">If you only have one evening</h2>'
      + '<ul class="pick">'
        '<li><b>Start at Goryokaku Tower in the late afternoon</b>: in December the sun sets in Hakodate at about 16:05 to 16:10, and the observation deck is open '
        'until 18:00 (tickets until 17:50). To watch the sunset over the city from above, get up there before 5. '
        f'Observation deck: {html.escape(_EHX["tw_fare"])}.</li>'
        '<li><b>Reach the red brick warehouses by 17:30</b>: get a cup of hot soup at the soup bar first (it closes at 20:00) and find a spot with a view of the tree on the water.</li>'
        '<li><b>18:00 lighting ceremony</b>: the tree goes dark at 17:45, then lights up again at 18:00 with fireworks. This is the busiest moment of the night.</li>'
        '<li><b>18:30 red tree</b>: it only lasts about 15 minutes; if you miss it, there are more at 19:30 and 20:30.</li>'
        '<li><b>Finish on Mount Hakodate</b>: in winter the last ropeway up is at 20:30, ¥1,800 round trip for adults. '
        'Heading over after the 18:30 red tree works well. The ropeway\'s site warns that you may queue for tickets when it\'s busy, so don\'t leave it to the last car.</li>'
        '</ul>'
      + '<div class="tip"><b>Good to know</b>'
        '<p>The venue is on the waterfront, and at night it is windy and cold. Bring a hat and gloves.</p>'
        '<p>Bad weather or a tsunami warning can cancel the event. Last year, after a Dec 8 earthquake with a maximum intensity of upper 6 in Aomori, '
        'the organizers decided each day at noon for about a week, based on tsunami advisories, whether to go ahead, and posted the decision on the '
        'official Facebook page. Check it before you set out.</p></div>'
      + '<h2 id="soup">The soup bar</h2>'
      + '<section class="spot">' + _ehx_cafe
      + '<div><p class="ap">A row of stalls on the venue\'s main street sells hot soup made with Hokkaido ingredients: '
        'just what you need standing by the sea in winter to watch the tree.</p>'
      + f'<div class="memo"><b class="mt">Soup bar</b><dl><dt>Dates</dt><dd>{_EN_MON[_ehx_f.month - 1]} {_ehx_f.day} to {_EN_MON[_ehx_t.month - 1]} {_ehx_t.day}</dd>'
        f'<dt>Hours</dt><dd>{html.escape(_ESP["hours"].replace("～", " to "))}</dd><dt>Price</dt><dd>{html.escape(_EHX["soup_price"])}</dd>'
        f'<dt>Where</dt><dd>{html.escape(_EHX["soup_where"])}</dd></dl>'
        f'<p class="lk">{_ehx_a(HXM["src"], "Official announcement")}</p></div>'
        '<p class="ap">The official site hasn\'t yet said which stalls are there this year or whether they take cards. Last year you paid by PayPay or '
        'at the venue\'s ticket machines, which only took cash, so carry some yen coins to be safe.</p>'
        '</div></section>'
      + '<h2 id="go">Getting there</h2>'
      + '<ul class="pick">'
        '<li><b>Tram</b>: get off at Jujigai, then walk about 5 minutes (according to the organizers).</li>'
        '<li><b>Bus</b>: Hakodate Bus to the Meijikan-mae stop, then walk about 2 minutes.</li>'
        '<li><b>Car</b>: there is little parking near the venue, and roads nearby are restricted in the early evening during the event, so the organizers recommend public transport.</li>'
        '<li><b>Hakodate Station to the Mount Hakodate ropeway</b>: the ropeway\'s site says about 25 minutes by tram or about 10 minutes by taxi.</li>'
        '</ul>'
      + f'<p class="ap">{html.escape(_EHX["illumi"])} Source: {_ehx_a(HXM["illumi_last"]["src"], "Hakodate winter illumination official site")}.</p>'
      + '<div id="faq"></div>' + faq_visible(_ehx_faq, 'FAQ')
      + ('<details class="more"><summary>What we couldn\'t confirm</summary><ul>'
         + ''.join(f'<li>{html.escape(x)}</li>' for x in _ehx_unv) + '</ul></details>' if _ehx_unv else '')
      + '<details class="more"><summary>Sources</summary><ul>'
        f'<li>Dates, times and soup bar price: {_ehx_a(HXM["src"], _EHX["s_home"])}</li>'
        f'<li>The tree now being a Hokkaido Sakhalin fir: {_ehx_a(HXM["src_tree"], _EHX["s_tree"])}</li>'
        f'<li>Getting there: {_ehx_a(HXM["src_info"], _EHX["s_info"])}</li>'
        f'<li>Mount Hakodate ropeway: {_ehx_a(_ERW["src"], "hours and fares")}, {_ehx_a(_ERW["src_access"], "access")}</li>'
        f'<li>Goryokaku Tower: {_ehx_a(_ETW["src"], "fares and hours")}</li></ul></details>'
      + (f'<h2>See also</h2><div class="cities">{_ehx_see}</div>' if _ehx_see else '')
      + f'<p class="disc">The official pages are what count; this summary may miss something. Checked on {HXM["checked"]}; '
        'if the organizers change anything later, this page may not catch up straight away.</p>'
      + '</article>'
      + en_foot())
    pages.append(('/en/hakodate/christmas-fantasy/', 0.6))
