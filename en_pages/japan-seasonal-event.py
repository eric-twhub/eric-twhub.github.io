# page: /japan-seasonal-event/ | Halloween and Christmas in Japan: official dates, and Shibuya's drinking ban | Winter and seasonal events
# 萬聖節與聖誕節英文版。資料同 seasonal.json；每個活動的「進行中／還沒開始／已結束」照 TODAY 當場算（同中文段）。
# _ESE_OF 是翻譯當時 seasonal.json（不含 checked、_說明）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 活動以中文 name 對英文；沒有英文的活動不放、列進待更新。英文頁不放「2026 請假攻略」、澀谷區中文 PDF 那句，
# _待查 裡「神戶光之祭典已收在 festivals.json」是站內備註，不放。
if 'SE' in globals() and '_se_h' in globals():
    _ESE_OF = 'bc573bd4'
    _ese_src = {k: v for k, v in SE.items() if k not in ('checked', '_說明')}
    _ese_h = hashlib.sha1(json.dumps(_ese_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ese_h != _ESE_OF:
        _en_todo.append(f'萬聖節與聖誕節：seasonal.json 改過（新雜湊 {_ese_h}），對照英文更新後改 _ESE_OF')

    _ese_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    _ese_sm = '<br><small style="color:var(--dim)">'

    def _ese_d(x, y=False):
        dt = datetime.date.fromisoformat(x)
        return f'{_ese_wd[dt.weekday()]}, {_EN_MON[dt.month - 1]} {dt.day}' + (f', {dt.year}' if y else '')

    def _ese_state(it):
        t = TODAY
        if t < it['from']:
            d = (datetime.date.fromisoformat(it['from']) - datetime.date.fromisoformat(t)).days
            return ('soon', 'Starts tomorrow' if d == 1 else f'Starts in {d} days')
        if t > it['to']:
            return ('past', 'Ended')
        d = (datetime.date.fromisoformat(it['to']) - datetime.date.fromisoformat(t)).days
        return ('now', 'On now' + ((', last day' if d == 0 else f', {d} days left') if d <= 30 else ''))

    _ESE_LANG = {'繁體中文': 'in Chinese', '日文': 'in Japanese', '日文（官網附自動翻譯）': 'in Japanese, with machine translation',
                 '日文（官網有繁中版）': 'in Japanese'}
    # 活動：中文 name → (英文名, 地點, 說明, 出處名稱)
    _ESE_IT = {
        '迪士尼萬聖節': ('Disney Halloween', 'Tokyo Disneyland and Tokyo DisneySea',
            'On the official events page. The parks have limited-time decorations, a parade and goods.',
            'Tokyo Disneyland official: events and shows'),
        '環球影城・極致之秋（含萬聖驚魂夜）': ("USJ's autumn event (including Halloween Horror Nights)", 'Universal Studios Japan (USJ), Osaka',
            'The official page says Halloween Horror Nights runs from Sep 11, 2026, a different start from the daytime event.',
            'Universal Studios Japan official: the autumn event'),
        '迪士尼聖誕節': ('Disney Christmas', 'Tokyo Disneyland and Tokyo DisneySea',
            'Announced on the official events page. It comes after Halloween and before the New Year event.',
            'Tokyo Disneyland official: events and shows'),
        '環球影城節日奇境': ('Universal Holiday Wonders', 'Universal Studios Japan (USJ), Osaka',
            "Runs into January the following year, longer than Disney's Christmas season.",
            'Universal Studios Japan official: Universal Holiday Wonders'),
        '東京迪士尼度假區的新年活動': ('Tokyo Disney Resort New Year event', 'Tokyo Disneyland and Tokyo DisneySea',
            'Announced on the official event page. Mickey and the other Disney characters greet guests in traditional Japanese clothing only from '
            'Jan 1 to Jan 11; the New Year fireworks and the kadomatsu (門松) decorations start on Dec 26, 2026 (the kadomatsu at DisneySea from Dec 27). '
            "There is no New Year's Eve night event on Dec 31.",
            'Tokyo Disney Resort official: New Year at Tokyo Disneyland'),
        'NO LIMIT! 跨年倒數 2027': ('NO LIMIT! Countdown 2027', 'Universal Studios Japan (USJ), Osaka',
            'The official page says 19:00 on Dec 31 to 21:00 on Jan 1, 26 hours straight, with about 5,000 fireworks. You need a dedicated paid ticket '
            '(party admission ticket) to take part, and the ticket details are only on the official Japanese page.',
            'Universal Studios Japan official: NO LIMIT! Countdown 2027'),
        '六本木之丘聖誕節 2026（CHRISTMAS HILLS 2026）': ('Roppongi Hills Christmas 2026 (CHRISTMAS HILLS 2026)',
            'Roppongi Hills, held jointly with Azabudai, Toranomon, Omotesando and ARK Hills',
            "Dates are on the official event list. All five Hills share the same dates; for the Keyakizaka illuminations at Roppongi Hills, "
            "the official site doesn't give separate dates or lighting times.",
            'Roppongi Hills official: events'),
        '丸之內燈飾 2026（丸の内イルミネーション 2026）': ('Marunouchi Illumination 2026 (丸の内イルミネーション 2026)',
            'Naka-dori, Marunouchi, Tokyo, about 1.2 km',
            'The 25th year, in champagne gold. It runs into February, much longer than the Christmas season. '
            'Mitsubishi Estate also announced traffic restrictions on Naka-dori from Nov 10 to Dec 26.',
            'Mitsubishi Estate: Marunouchi official'),
        'MARUNOUCHI BRIGHT HOLIDAY（哈利波特主題）': ('MARUNOUCHI BRIGHT HOLIDAY (Harry Potter theme)',
            'Otemachi, Marunouchi and Yurakucho, Tokyo',
            'From this year Marunouchi brings its illuminations, Christmas market and decorations under one name. On the 1st floor of the Marunouchi Building '
            "there's the 'HOGWARTS SNOW TREE' Christmas tree, with a light show set to the film music. The organisers said details and limited goods "
            'would follow in a second announcement in late October.',
            'Mitsubishi Estate: Marunouchi official'),
        'MIDTOWN CHRISTMAS 2026': ('MIDTOWN CHRISTMAS 2026', 'Tokyo Midtown, Roppongi (Midtown Garden)',
            'The main illumination, MIDWINTER LIGHTS, is on daily from 17:00 to 23:00 and is free; the bubble show runs only until Dec 20. '
            "The 'light walk' runs until Feb 23, 2027, and the outdoor ice rink with Ralph Lauren is open from Dec 5 to Feb 23, 2027.",
            'Tokyo Midtown Management press release (Oct 7)'),
        '讀賣樂園寶石燈飾 2026（ジュエルミネーション 2026 Growing Light）': ('Yomiuriland Jewellumination 2026 (ジュエルミネーション 2026 Growing Light)',
            'Yomiuriland, Inagi, Tokyo',
            'The 17th season; the official site says it runs for 138 days, into April the following year, the longest on this page. '
            'Lighting design by Motoko Ishii. New green tones this year, and you can walk into GRAND SANCTUARY in the pool area. '
            "You need park admission to see it; it isn't a free street illumination.",
            'Yomiuriland official: Jewellumination'),
    }

    def _ese_items(items):
        out = []
        for it in items:
            e = _ESE_IT.get(it['name'])
            if not e:
                _en_todo.append(f'萬聖節與聖誕節：活動「{it["name"]}」沒有英文')
                continue
            if it['lang'] not in _ESE_LANG:
                _en_todo.append(f'萬聖節與聖誕節：語言「{it["lang"]}」沒有英文')
            out.append((it, e))
        return out

    def _ese_rows(items):
        out = ''
        for it, e in _ese_items(items):
            st, label = _ese_state(it)
            cls = {'now': 'win', 'soon': '', 'past': 'lose'}[st]
            yr = it['to'][:4] != it['from'][:4]
            out += (f'<tr><td><b>{html.escape(e[0])}</b>{_ese_sm}{html.escape(e[1])}</small></td>'
                    f'<td class="nm">{_ese_d(it["from"], yr)} to {_ese_d(it["to"], yr)}</td>'
                    f'<td class="{cls}"><b>{label}</b></td>'
                    f'<td class="nm">{html.escape(e[2])}'
                    f'{_ese_sm}Source: <a href="{html.escape(it["src"])}" target="_blank" rel="nofollow noopener">{html.escape(e[3])}</a>'
                    f' ({_ESE_LANG.get(it["lang"], "")})</small></td></tr>')
        return out

    _ese_now = [e[0] for it, e in _ese_items(_se_h['items'] + _se_c['items']) if _ese_state(it)[0] == 'now']

    # 遊行與園內表演
    _ESE_PARADE = {
        '壞蛋萬聖節「Into the Frenzy」': ("Disney Villains' Halloween 'Into the Frenzy'", 'Parade',
                                     'A parade led by Disney villains; the official page says Disney Premier Access is sold for it.'),
        '萬聖高空夜': ('Halloween night-sky fireworks', 'Fireworks', 'Night fireworks set to Halloween music.'),
        '幽靈公館「假期夢魘」': ("Haunted Mansion 'Holiday Nightmare'", 'Special version of an attraction',
                           "Themed on Tim Burton's The Nightmare Before Christmas; it runs longer than the Halloween event, into January."),
    }

    def _ese_time(t):
        m = re.fullmatch(r'(\d{4}-\d{2}-\d{2}) – (\d{4}-\d{2}-\d{2})', t)
        if m:
            a, b = (datetime.date.fromisoformat(x) for x in m.groups())
            return f'{_EN_MON[a.month - 1]} {a.day}, {a.year} to {_EN_MON[b.month - 1]} {b.day}, {b.year}'
        return t

    _ese_parade = ''
    _pa = _se_h.get('parade')
    if _pa:
        _prow = ''
        for _x in _pa['items']:
            _e = _ESE_PARADE.get(_x['name'])
            if not _e:
                _en_todo.append(f'萬聖節與聖誕節：園內表演「{_x["name"]}」沒有英文')
                continue
            _prow += (f'<tr><td><b>{html.escape(_e[0])}</b>{_ese_sm}Tokyo Disneyland</small></td>'
                      f'<td>{_e[1]}</td><td class="nm">{html.escape(_ese_time(_x["time"]))}</td>'
                      f'<td class="nm">{html.escape(_e[2])}</td></tr>')
        if any(_x['place'] != '東京迪士尼樂園' for _x in _pa['items']):
            _en_todo.append('萬聖節與聖誕節：園內表演的地點不是東京迪士尼樂園，英文寫死了要改')
        _ese_parade = (
            '<h3>Parades and shows in the parks</h3>'
            "<p class=\"lede\">On the day we checked, we couldn't find any official announcement of street parades (see the last section). "
            "These are the in-park shows listed on the park's official site.</p>"
            '<div class="tw"><table><thead><tr><th>Name</th><th>Type</th><th>Time</th><th>Notes</th></tr></thead><tbody>'
            + _prow + '</tbody></table></div>'
            f'<p class="disc">Times are from the park information on the day we checked and may change daily; check the official app on the day. '
            f'Source: <a href="{html.escape(_pa["src"])}" target="_blank" rel="nofollow noopener">Tokyo Disney Resort official: Disney Halloween</a> (in Chinese).</p>')

    _ese_costume = ''
    _co = _se_h.get('costume')
    if _co:
        _ese_costume = (
            '<h3>Dressing up: only on certain dates</h3><div class="tldr"><ul>'
            '<li>Both Tokyo Disneyland and Tokyo DisneySea let guests enter in full costume as Disney characters, but not for the whole event. '
            'In between, the official site says plainly not to come in full costume.</li>'
            '<li><b>Full costume allowed:</b> ' + '; '.join(f'{_ese_d(a)} to {_ese_d(b)}' for a, b in _co['open']) + '</li>'
            '<li><b>Full costume not allowed:</b> ' + '; '.join(f'{_ese_d(a)} to {_ese_d(b)}' for a, b in _co['closed']) + '</li>'
            '<li>The detailed costume rules are published in English.</li>'
            '</ul></div>')

    _ese_w = _se_w
    _ese_warn = (
        '<h3>Going to Shibuya? Know this rule first</h3>'
        '<p class="lede">Shibuya City bans drinking in public places all year round, not only at Halloween. '
        'The ban applies from 6 pm to 5 am every day, on the streets and in the parks around Shibuya Station.</p>'
        f'<blockquote class="q" lang="ja">{html.escape(_ese_w["jp"])}'
        f'<cite><a href="{html.escape(_ese_w["src"])}" target="_blank" rel="nofollow noopener">'
        'Shibuya City official: ordinance on a safe environment around Shibuya Station</a> (in Japanese)</cite></blockquote>'
        '<p class="disc">In English: from Oct 1, 2024 (Reiwa 6), drinking in public places such as streets and parks is banned all year '
        'between 6 pm and 5 am the next morning, and the area covered is expanded.</p>'
        '<div class="tldr"><ul><li>The rule was first made for Halloween and the New Year countdown, but because street drinking had become routine, '
        'from Oct 1, 2024 it was made year-round and the area was expanded. Shibuya City also promotes a ward-wide '
        "'zero nuisance street drinking' declaration.</li></ul></div>")

    _ese_after = [
        "Tokyo Disney won't hold a New Year's Eve night on Dec 31, 2026. The official events page says in so many words that there is no "
        "'New Year's Eve' event at Tokyo Disneyland or Tokyo DisneySea on Dec 31, 2026, so look elsewhere to see in the New Year. "
        'The New Year special event runs from Jan 1 to 11, 2027.',
        "USJ is the opposite: its official Christmas page carries 'NO LIMIT! Countdown 2027'. The two parks plan New Year's Eve differently, "
        "so don't assume one works like the other.",
        "Illuminations generally run longer than the Christmas season. Marunouchi runs until Feb 14, 2027, and Tokyo Midtown's light walk and ice rink "
        'until Feb 23, 2027, so you can still see them in January, though most Christmas decorations and markets close on Dec 25.',
    ]
    if len(_se_c.get('after') or []) != len(_ese_after):
        _en_todo.append('萬聖節與聖誕節：christmas.after 的條數和英文對不上')

    _ESE_TODO = {
        '東京中城那一檔的官方活動頁 10/25 還沒上線，上面的日期來自東京中城管理公司自己發的新聞稿。':
            "Tokyo Midtown's official event page wasn't up yet on Oct 25; its dates above come from Tokyo Midtown Management's own press release.",
        '六本木之丘的欅坂燈飾，官方只公布整個聖誕檔期的日期，沒有單獨寫燈飾的期間與點燈時間。':
            'For the Keyakizaka illuminations at Roppongi Hills, the official site gives only the dates of the whole Christmas season, '
            'not separate dates or lighting times.',
        '名花之里、日比谷的東京聖誕市集，還沒查到今年的官方公告。':
            "Nabana no Sato, and the Tokyo Christmas Market in Hibiya: no official announcement for this year found yet.",
        '神戶光之祭典已收在 festivals.json。': None,
        '青之洞窟澀谷今年辦不辦還沒定。主辦單位官網目前掛的是 2025 年那一檔的結束公告，沒有今年的公告；東京都的國際藝術節官網把它列為節目、寫 12/11 到 12/27，但同一頁註明「2026 年是否舉辦目前未定」。所以不是沒有消息，是官方自己寫著未定，這一頁就不列日期。':
            "Ao no Dokutsu (Blue Cave) Shibuya hasn't been confirmed for this year. The organiser's site still shows the closing notice for the 2025 event, "
            "with nothing about this year. Tokyo's international arts festival site lists it as a programme for Dec 11 to 27, but the same page says "
            "whether it will be held in 2026 is undecided. So the official word is 'undecided', and this page doesn't list dates.",
        '街頭遊行：川崎 La Cittadella 的官網首頁、TOPICS 與站內搜尋都沒有萬聖節公告，不確定今年是否續辦；池袋萬聖節的官網連不上；豐島區官網抓不到內容。沒有官方公告就不列，不用第三方整理補。':
            "Street parades: Kawasaki La Cittadella's site (home page, TOPICS and site search) has no Halloween announcement, so it isn't clear whether "
            "it is on this year; the Ikebukuro Halloween site wouldn't load, and Toshima City's site returned no content. Without an official announcement "
            "they aren't listed, and this page doesn't fill the gap with third-party listings.",
    }
    _ese_todo_li = ''
    for _x in SE['_待查'] + SE.get('_查不到的', []):
        if _x not in _ESE_TODO:
            _en_todo.append(f'萬聖節與聖誕節：待查「{_x[:12]}」沒有英文')
        elif _ESE_TODO[_x]:
            _ese_todo_li += f'<li>{html.escape(_ESE_TODO[_x])}</li>'

    _ese_h0, _ese_c0 = _se_h['items'][0], _se_c['items'][0]
    _ese_faq = [
      ('How long does Halloween at Tokyo Disney run?',
       f'The official event page gives {_ese_d(_ese_h0["from"])} to {_ese_d(_ese_h0["to"])}. '
       f'Disney Christmas follows from {_ese_d(_ese_c0["from"])}, eleven days later.'),
      ("Is USJ's Halloween Horror Nights the same as the daytime event?",
       "No. The official page gives USJ's autumn event as running from Sep 10 to Nov 8, 2026, but notes separately that Halloween Horror Nights runs from Sep 11; "
       'the two start on different days.'),
      ('What should I know before going to Shibuya for Halloween?',
       'Shibuya City bans drinking in public places all year, not just at Halloween: from 6 pm to 5 am every day, on the streets and in the parks around Shibuya Station. '
       'The rule was first made for Halloween and the New Year countdown and became year-round in October 2024.'),
      ('Can I go to Tokyo Disney in costume?',
       'Yes, but only on certain dates. The official page says both parks allow full Disney-character costumes from Sep 15 to 30 and from Oct 16 to 31, '
       'but asks guests not to come in full costume from Oct 1 to 15. The detailed rules are published in English.'),
      ('What about Halloween street parades?',
       "We couldn't find an official announcement on the day we checked. Kawasaki La Cittadella's site (home page, TOPICS and site search) mentions no Halloween event, "
       "so it isn't clear whether it is on this year, and the Ikebukuro Halloween site wouldn't load. This page only lists events with officially announced dates, "
       'so nobody makes a wasted trip.'),
      ("Have Tokyo's illumination dates been announced?",
       "Tokyo's are coming out one by one: Yomiuriland's Jewellumination from Oct 29 to Apr 4, 2027; Roppongi Hills and four other Hills together from Nov 5 to Dec 25; "
       'Marunouchi Illumination from Nov 12 to Feb 14, 2027; and Tokyo Midtown from Nov 26 to Dec 25. The tables above give the dates and sources.'),
      ('Is Ao no Dokutsu (Blue Cave) Shibuya on this year?',
       "Not decided yet. The organiser's site shows only the closing notice for the 2025 event. Tokyo's international arts festival site lists it for Dec 11 to 27, "
       "but the same page says whether it will be held in 2026 is undecided, so this page doesn't list dates. Last year it ran from Dec 4 to 25, "
       'along about 900 m of zelkova-lined road from Shibuya Park to Yoyogi Park.'),
      ("Is there a New Year's Eve event at Tokyo Disney on Dec 31?",
       "Not in 2026. The official events page says there is no 'New Year's Eve' event at Tokyo Disneyland or Tokyo DisneySea on Dec 31, 2026. "
       "The New Year special event runs from Jan 1 to 11, 2027. USJ is the opposite: its official Christmas page carries 'NO LIMIT! Countdown 2027'. "
       "The two parks plan it differently, so don't assume one works like the other."),
    ]
    _ese_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ese_faq]},
                         ensure_ascii=False)

    _ese_today = datetime.date.fromisoformat(TODAY)
    _ese_xm = EN_PAGES.get('/tokyo/christmas-market/')
    _ese_pt = EN_PAGES.get('/japan-park-ticket/')
    _ese_links = ''.join(
        f'<a class="ct" href="{U(u)}"><b>{t}</b><s>{s}</s></a>' for u, t, s in (
            (_ese_pt, '🎢 Theme park tickets', 'Which days are cheaper'),
            (_ese_xm, '🎄 Tokyo Christmas markets', 'Which need tickets, and when they open')) if u)

    write('en/japan-seasonal-event/index.html',
      en_head("Halloween and Christmas in Japan: Official Dates at Tokyo Disney, USJ and Tokyo's Illuminations, and Shibuya's Drinking Ban",
              'Halloween and Christmas event dates at Tokyo Disney and USJ, and Tokyo illuminations, all from official pages, with a live on-now status. '
              "Plus Shibuya City's ban on drinking in public places, which applies all year, not only at Halloween.",
              '/japan-seasonal-event/', '<script type="application/ld+json">' + _ese_ld + '</script>')
      + en_topnav('/japan-seasonal-event/')
      + '<h1>Halloween and Christmas in Japan: what is on, and when</h1>'
      + '<p class="lede">Every event date on this page comes from an official page. Events without an officially announced date are left out: '
        'better to list fewer than get one wrong and send someone on a wasted trip.</p>'
      + f'<div class="today"><div class="tday">Event dates checked on {SE["checked"]} · status as of {_EN_MON[_ese_today.month - 1]} {_ese_today.day}, {_ese_today.year}</div>'
      + (f'<div class="tans"><b>{len(_ese_now)}</b> event{"s" if len(_ese_now) != 1 else ""} on now</div>'
         '<div class="tsub">' + html.escape('; '.join(_ese_now)) + '</div>'
         if _ese_now else '<div class="tans">No events on right now</div>')
      + '<div class="tbuf">⚠ Going to Shibuya? Read the note below first: <b>the ban on drinking in public places applies all year</b>, not only at Halloween.</div></div>'
      + '<h2>Halloween</h2>'
      + '<div class="tw"><table><thead><tr><th>Event</th><th>Dates</th><th>Status</th><th>Notes and source</th></tr></thead><tbody>'
      + _ese_rows(_se_h['items']) + '</tbody></table></div>'
      + _ese_parade + _ese_costume + _ese_warn
      + '<h2>Christmas</h2>'
      + '<div class="tw"><table><thead><tr><th>Event</th><th>Dates</th><th>Status</th><th>Notes and source</th></tr></thead><tbody>'
      + _ese_rows(_se_c['items']) + '</tbody></table></div>'
      + ('<div class="tldr"><ul>' + ''.join(f'<li>{html.escape(x)}</li>' for x in _ese_after) + '</ul></div>' if _se_c.get('after') else '')
      + "<h2>Not on this page yet</h2>"
      + '<div class="tldr"><ul>' + _ese_todo_li + '</ul></div>'
      + (f'<div class="cities">{_ese_links}</div>' if _ese_links else '')
      + faq_visible(_ese_faq, 'FAQ')
      + f'<p class="disc">Event dates are from each organiser\'s official site, checked on {SE["checked"]}. Events and dates may change; '
        'check the official announcements before you go. This site has no connection with the venues mentioned.</p>'
      + en_foot())
    pages.append(('/en/japan-seasonal-event/', 0.6))
