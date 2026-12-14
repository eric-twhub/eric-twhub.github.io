# page: /tokyo/rockza/ | Asakusa Rock-za: tickets, show times and house rules | Shows and entertainment
# 浅草ロック座英文版。資料同 rockza.json（gen.py 讀進來的 RZ、_rz_faq）；英文翻譯放在這個檔，以中文為鍵對應，
# 找不到英文的那一項英文頁先不放、列進待更新。
# _ERZ_OF 是翻譯當時 rockza.json（不含 checked、_說明、seasons、voices.checked）加上中文 FAQ 的雜湊。
# seasons 不進雜湊：檔期每約 20 天補一筆，英文頁直接從資料算（名稱本來就是英文），不用跟著翻。
# 不放：台幣換算、飛東京的機票。相似商品版位改連 kkday.com/en/，英文名稱放在 _ERZ_KK。
if 'RZ' in globals() and '_rz_faq' in globals():
    _ERZ_OF = 'a2a6d3d3'
    _e = html.escape

    def _erz_lk(u, t):
        return f'<a href="{_e(u)}" target="_blank" rel="nofollow noopener" hreflang="ja">{_e(t)}</a>'

    _ERZ_PRICE = {'一般': 'General', '女性': 'Women', '65 歲以上': '65 and over'}
    _ERZ_SHOWN = {'第 1 場': 'Show 1', '第 2 場': 'Show 2', '第 3 場': 'Show 3', '第 4 場': 'Show 4'}
    _ERZ_LEN = {'一場約 1 小時 50 分鐘': 'each show runs about 1 hour 50 minutes'}
    _ERZ_PNOTE = {'65 歲以上與學生要出示證明，但官網價目表上沒有列學生價':
                  "People aged 65 and over and students must show proof, but the official price list doesn't include a student price"}
    _ERZ_STATION = {'淺草站（筑波快線、都營淺草線、東武線），或銀座線田原町站；官網寫不知道怎麼走可以打電話問':
                    "Asakusa Station (Tsukuba Express, Toei Asakusa Line, Tobu Line), or Tawaramachi Station on the Ginza Line; "
                    "the official site says to call if you can't find the way"}
    _ERZ_RULE = {
     '未滿 18 歲不能入場，高中生也不行，看不出年齡時會要求出示證件':
        "No one under 18, and no high school students either; if your age isn't obvious you'll be asked for ID",
     '相機、攝影機一律不能帶進場，要寄放在窗口，離開時再拿':
        'Cameras and video cameras are not allowed inside: leave them at the counter and collect them when you leave',
     '場內完全不能拿出手機，要用手機請出去到大廳或外面':
        "You can't take your phone out at all inside the theater; to use it, step out to the lobby or outside",
     '絕對不能碰表演者的身體或服裝，也不能在表演中跟她說話':
        "Never touch a performer's body or costume, and don't talk to her during the show",
     '不能把東西或飲料放在舞台上，也不能把身體或手伸過去':
        "Don't put anything, including drinks, on the stage, and don't lean or reach over it",
     '場內保持安靜，要聊天請到大廳；抽菸只能在大廳的吸菸處':
        'Keep quiet inside; to chat, go to the lobby. Smoking only in the lobby smoking area',
     '喝醉的人不能入場': 'Drunk people are not admitted',
    }
    _ERZ_SHOW = {
     '表演類型': ('Type of show',
        'The official site describes it as a strip show that developed in Japan, with dancers undressing as they dance to music, in styles including '
        'Japanese dance, rock, jazz, ballet, hip-hop, reggae and cosplay; it also states plainly that this is a place to watch a show, '
        'not a place for sex with women'),
     '一場怎麼排': ('How a show is structured',
        "The official site calls it 'revue style' (レビュー形式), a show made of song-and-dance segments: each scene has one lead performer, joined by "
        'other leads or backup dancers; the Taito City tourism site also describes a lavish revue of leads and backup dancers'),
     '這一檔': ('The current program',
        "Nov 21 to Dec 10 is 'Re 2nd season': 7 scenes, 7 lead performers and 4 backup dancers, with some scenes solo and some with several performers; "
        "Dec 11 to Dec 30 is 'Re 3rd season', with 7 lead performers announced and the scene order not yet announced"),
     '一天四場': ('Four shows a day',
        'Doors open at 13:30, shows start at 14:00, 16:10, 18:20 and 20:30, and each runs about 1 hour 50 minutes'),
     '劇場': ('The theater', 'The Taito City tourism site says it opened in 1947 and has 145 seats'),
     '觀眾可以做什麼': ('What the audience can do',
        "The official site only lists what's banned: no photos, no phones out, no touching, no talking to performers during the show, and keep quiet; "
        "it says nothing about cheering, tipping or other interaction"),
    }
    _ERZ_SRC = {'浅草ロック座官網': 'Asakusa Rock-za official site', '公演日程': 'Schedule', 'ロック座について': 'About Rock-za',
                '台東區觀光網': 'Taito City tourism site'}
    _ERZ_VOICE = {
     '買票': ('Buying a ticket',
        'The ticket window is right inside the entrance and you buy on the day; a performer wrote on Threads that tickets can\'t be reserved, '
        "it's cash only and seating is unreserved, and weekdays make it easier to get the seat you want"),
     '一張票看一整天': ('One ticket, all day',
        "The theater isn't cleared between shows, so one ticket lets you stay for the next show; that's also why regulars who stay all day "
        'often take the good front seats'),
     '要不要提早排': ('Queueing early',
        'About half a discussion thread says no, you can get in any time; the other half says go early, about 30 minutes before the show, if you want to sit '
        'in front of the round stage. One person arriving at 8 pm for the last show found the queue already reaching the ground-floor entrance, '
        'and on a Friday before a long weekend someone reported Shows 3 and 4 full, with a row of people standing'),
     '看起來像什麼': ('What it feels like',
        "Some found it less erotic than expected, more like a song-and-dance show; others say the group dances early on feel like a Moulin Rouge-style revue, "
        "every dancer has her own style, and it's a very physical performance"),
     '一場的節奏': ('How a show flows',
        'A 2022 trip report by three women says each scene has one lead with solo and group dances, each with a different theme, costumes and music, '
        'and there is an intermission of about 10 minutes after scene 4'),
     '女生和外國人': ('Women and overseas visitors',
        'Several people say there are quite a few women in the audience, one saw women at all three shows they watched, and there are many overseas visitors; '
        'one person found the variety of costumes and styles easy to follow and ended up staying for three shows'),
     '不會日文': ("If you don't speak Japanese",
        "A trip report says you don't need any Japanese apart from buying the ticket; phones can't come out at all in the seating area, "
        'so to use one you walk to near the ticket window'),
    }
    _ERZ_VOICE_NOTE = {
     '2022 年的遊記記了女性 ¥4,000、30 歲以下 ¥4,000 等當時的票種，現在官網沒有列，所以不收；有 1 則推文提到最後一場有優惠，官網也沒寫。':
        "A 2022 trip report lists ticket types at the time, such as ¥4,000 for women and ¥4,000 for under-30s, which the official site no longer lists, "
        "so they're left out; one reply mentions a discount for the last show, which the official site doesn't mention either.",
    }
    _ERZ_UN = {
     '公休日': ('Closing days', "The official site doesn't say."),
     '能不能出場再進來': ('Whether you can leave and come back in',
        "The official site doesn't say; people who've been say the theater isn't cleared between shows, so you can stay seated."),
     '學生票多少': ('Student price', "The official site says students must show proof, but the price list has no student price."),
     '最後一場有沒有優惠': ('Whether the last show is discounted', "Only one reply mentions it; the official site doesn't say."),
     '12/31 以後的檔期': ('Programs from Dec 31', 'The official site only lists programs up to Dec 30.'),
     '能不能刷卡': ('Whether cards are accepted', "The official site doesn't say; a performer wrote on Threads that it's cash only."),
    }
    # KKday 相似商品：商品 id → (英文名稱, 英文地區)
    _ERZ_KK = {
     550004: ('Burlesque Annex YAVAY show', 'Roppongi, Tokyo'),
     580054: ('Tantra Tokyo adult show (burlesque and pole dance, with dinner)', 'Roppongi, Tokyo'),
     245663: ('Ninja and kabuki show', 'Shinjuku, Tokyo'),
     580420: ('Asakusa geisha show, 1 hour', 'Asakusa, Tokyo'),
    }
    _rzp = dict(RZ['prices'])
    _erz_len = _ERZ_LEN.get(RZ['length'])
    _ERZ_FAQ = {
     '淺草ロック座多少錢？': ('How much is Asakusa Rock-za?',
        'Official prices: '
        + ', '.join(f'{_ERZ_PRICE.get(n, n).lower()} ¥{p:,}' for n, p in RZ['prices'])
        + " (65 and over must show proof). People who've been say the theater isn't cleared between shows, so one ticket lets you keep watching the next show."),
     '可以先訂票嗎？': ('Can I book tickets in advance?',
        "The official site has no online booking, and a performer wrote on social media that tickets can't be reserved: you buy them in cash at the door "
        'on the day. No booking platform lists it either.'),
     '幾點開演？': ('What time are the shows?',
        f'Doors open at {RZ["open"]}, and there are four shows a day starting at ' + ', '.join(a for n, a, b in RZ['shows'])
        + (f'; {_erz_len}.' if _erz_len else '.')),
     '可以拍照或滑手機嗎？': ('Can I take photos or use my phone?',
        "No. The official site says cameras and video cameras must be left at the counter, and you can't take out your phone at all inside; "
        'to use it, go to the lobby or outside.'),
     '女生可以去嗎？': ('Can women go?',
        f"Yes. The official site has a women's price of ¥{_rzp.get('女性', 0):,}. People who've been say there are quite a few women in the audience, "
        'and many overseas visitors too.'),
     '幾歲可以進？': ("What's the minimum age?",
        "The official site says no one under 18, and no high school students either; if your age isn't obvious you'll be asked for ID."),
    }

    _erz_src = {k: v for k, v in RZ.items() if k not in ('checked', '_說明', 'seasons')}
    _erz_src['voices'] = {k: v for k, v in (RZ.get('voices') or {}).items() if k != 'checked'}
    _erz_h = hashlib.sha1(json.dumps([_erz_src, [[q, a] for q, a in _rz_faq]], ensure_ascii=False, sort_keys=True)
                          .encode('utf-8')).hexdigest()[:8]
    if _erz_h != _ERZ_OF:
        _en_todo.append(f'淺草ロック座：rockza.json 或中文 FAQ 改過（新雜湊 {_erz_h}），對照英文更新後改 _ERZ_OF')

    def _erz_get(d, k, where):
        x = d.get(k)
        if x is None:
            _en_todo.append(f'淺草ロック座：{where}「{k}」沒有英文，英文頁先不放這一項')
        return x

    _erz_prices = ''.join(f'<tr><td class="nm"><b>{_e(x)}</b></td><td class="nm">¥{p:,}</td></tr>'
                          for x, p in ((_erz_get(_ERZ_PRICE, n, '票種'), p) for n, p in RZ['prices']) if x)
    _erz_shows = ''.join(f'<tr><td class="nm"><b>{_e(x)}</b></td><td class="nm">{a}</td><td class="nm">{b}</td></tr>'
                         for x, a, b in ((_erz_get(_ERZ_SHOWN, n, '場次'), a, b) for n, a, b in RZ['shows']) if x)
    _erz_rules = ''.join(f'<li>{_e(x)}.</li>' for x in (_erz_get(_ERZ_RULE, r, '入場規定') for r in RZ['rules']) if x)
    _erz_un = ''.join(f'<li><b>{_e(x[0])}:</b> {_e(x[1])}</li>' for x in (_erz_get(_ERZ_UN, u['what'], '查不到') for u in RZ['unverified']) if x)
    _erz_pnote = _erz_get(_ERZ_PNOTE, RZ['price_note'], '票價說明')
    _erz_station = _erz_get(_ERZ_STATION, RZ['station'], '交通')
    if not _erz_len:
        _en_todo.append(f'淺草ロック座：length「{RZ["length"]}」沒有英文')

    _erz_ss = [x for x in RZ['seasons'] if x['to'] >= TODAY]
    _erz_last = RZ['seasons'][-1]['to']
    _erz_season = ''.join(
        f'<li><b>{_en_md(x["from"])} to {_en_md(x["to"])}: {_e(x["name"])}.</b> '
        + (f'{x["scenes"]} scenes, ' if x['scenes'] else '')
        + f'{x["leads"]} lead performers' + (f', plus {x["dancers"]} backup dancers' if x['dancers'] else '')
        + ('' if x['scenes'] else '; the scene order hasn\'t been announced yet') + '.</li>'
        for x in _erz_ss) or "<li>All programs announced on the official site have ended; see the official schedule for the next one.</li>"

    _erz_show = ''
    _shr = RZ.get('show') or {}
    if _shr.get('items'):
        _xs = [_erz_get(_ERZ_SHOW, t, '表演內容') for t, d in _shr['items']]
        _erz_show = ('<h2>The show: how the official site describes it</h2><div class="tldr"><ul>'
                     + ''.join(f'<li><b>{_e(x[0])}.</b> {_e(x[1])}.</li>' for x in _xs if x) + '</ul></div>'
                     + ('<p class="disc">Sources (in Japanese): ' + ', '.join(_erz_lk(u, _ERZ_SRC.get(n, n)) for n, u in _shr['src']) + '</p>'
                        if _shr.get('src') else ''))

    _vor = RZ.get('voices') or {}
    _erz_voice = ''
    if _vor.get('items'):
        _vl = ''
        for it in _vor['items']:
            x = _erz_get(_ERZ_VOICE, it['t'], '心得')
            if not x:
                continue
            _vl += (f'<li><b>{_e(x[0])}.</b> {_e(x[1])}.'
                    + ''.join(f' <a class="vref" href="{_e(u)}" target="_blank" rel="nofollow noopener" hreflang="zh">'
                              f'{_e(n)} {_e(d)} (in Chinese)</a>' if n in ('PTT', 'Dcard') else
                              f' <a class="vref" href="{_e(u)}" target="_blank" rel="nofollow noopener">{_e(n)} {_e(d)}</a>'
                              for n, u, d in it.get('refs', []))
                    + '</li>')
        _vn = _ERZ_VOICE_NOTE.get(_vor.get('note', ''), '')
        if _vor.get('note') and not _vn:
            _en_todo.append('淺草ロック座：心得的 note 沒有英文')
        _erz_voice = ('<h2>What visitors say</h2>'
                      "<p class=\"lede\">A summary of first-hand reviews posted online, not the theater's own claims, and everyone's experience is different. "
                      'The original posts are in Chinese or Japanese; each point links to the post and its date.</p>'
                      f'<div class="tldr"><ul>{_vl}</ul></div>'
                      + (f'<p class="disc">{_e(_vn)}</p>' if _vn else '')
                      + f'<p class="disc">Summarized on {_vor.get("checked", "")}.</p>')

    _erz_kk = []
    for it in (RZ.get('similar') or {}).get('items') or []:
        x = _ERZ_KK.get(it['id'])
        if not x:
            _en_todo.append(f'淺草ロック座：KKday 商品 {it["id"]} 沒有英文名稱')
            continue
        _erz_kk.append({'provider': 'kkday', 'id': it['id'], 'url': f'https://www.kkday.com/en/product/{it["id"]}',
                        'name': x[0], 'area': x[1], 'note': ''})
    _erz_ad = adbox_tickets(_erz_kk, 'en_tokyo/rockza', 'Shows in Tokyo you can book ahead',
                            "Rock-za doesn't take bookings: you buy tickets in cash at the door on the day. If you'd rather book ahead, "
                            'these evening shows in Tokyo are on KKday.',
                            "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    _erz_faq = [x for x in (_erz_get(_ERZ_FAQ, q, 'FAQ') for q, a in _rz_faq) if x]
    _erz_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _erz_faq]}, ensure_ascii=False)
    _erz_tel = RZ['tel']
    _erz_tel_intl = '+81 ' + _erz_tel[1:] if _erz_tel.startswith('0') else _erz_tel
    _erz_more = [(u, t) for u, t in _EN_NAV] + [(u, t) for g, u, t in EN_HUB
                 if g == 'Shows and entertainment' and u.count('/') == 4]
    _erz_more = list(dict.fromkeys(x for x in _erz_more if x[0] not in ('/en/tokyo/rockza/', '/en/tokyo/63angel/talents/')))
    _erz_gen, _erz_wom = _rzp.get('一般'), _rzp.get('女性')

    write('en/tokyo/rockza/index.html',
      en_head('Asakusa Rock-za: Ticket Prices, Four Daily Show Times, House Rules and What Visitors Say',
              f'Asakusa Rock-za (浅草ロック座) is a strip theater in Asakusa, Tokyo. Tickets are ¥{_erz_gen:,} (women ¥{_erz_wom:,}), sold at the door on the day '
              "with no reservations; four shows a day of about 1 hour 50 minutes. What the show is like, why you can't take photos or even take out "
              'your phone, and what visitors say about queues and seats.',
              '/tokyo/rockza/', '<script type="application/ld+json">' + _erz_ld + '</script>')
      + en_topnav('/tokyo/rockza/')
      + lang_toggle('/tokyo/rockza/', 'en')
      + '<h1>Asakusa Rock-za: what to know before you go</h1>'
      + f'<p class="lede">Asakusa Rock-za (<span lang="ja">{_e(RZ["name"])}</span>) is a strip theater in Asakusa, Tokyo, open since 1947. '
        'It puts on four revue-style shows a day, with each scene danced by a different lead performer. This page covers the official prices, '
        'show times and house rules, plus what visitors say.</p>'
      + '<div class="today">'
        f'<div class="tday">Official prices, checked {RZ["checked"]} · No one under 18</div>'
        f'<div class="tans">General <b>¥{_erz_gen:,}</b>, women ¥{_erz_wom:,}, bought at the door on the day</div>'
        "<div class=\"tsub\">There's no online booking on the official site, and no platform sells tickets. Cameras must be left at the counter, "
        "and you can't take your phone out inside.</div></div>"
      + _erz_show
      + '<h2>Ticket prices</h2>'
      + '<div class="tw narrow"><table><tr><th>Ticket</th><th>Official price</th></tr>' + _erz_prices + '</table></div>'
      + (f'<p class="disc">{_e(_erz_pnote)}.</p>' if _erz_pnote else '')
      + '<h2>Four shows a day</h2>'
      + '<div class="tw narrow"><table><tr><th>Show</th><th>Starts</th><th>Ends</th></tr>' + _erz_shows + '</table></div>'
      + f'<p class="disc">Doors open at {RZ["open"]}' + (f'; {_erz_len}' if _erz_len else '') + ". The official site doesn't give closing days.</p>"
      + f'<h3>Programs</h3><div class="tldr"><ul>{_erz_season}</ul></div>'
      + f'<p class="disc">The official site has announced programs up to {_en_md(_erz_last)}. Each program runs about 20 days with a new set of lead performers.</p>'
      + '<h2>House rules</h2><div class="tldr"><ul>' + _erz_rules + '</ul></div>'
      + f'<p class="lede">Official (in Japanese): {_erz_lk(RZ["site"], "asakusa-rockza.com")} · {_erz_lk(RZ["schedule"], "schedule")} · '
        f'{_erz_lk(RZ["taito"], "Taito City tourism site")}</p>'
      + _erz_voice + _erz_ad
      + '<h2>Address and getting there</h2><div class="tldr"><ul>'
        f'<li><b>Address.</b> 2-10-12 Asakusa, Taito-ku, Tokyo. In Japanese, to show a taxi driver: <span lang="ja">{_e(RZ["addr"])}</span>. '
        f'<a href="https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(RZ["map_q"], safe="")}" '
        'target="_blank" rel="nofollow noopener">📍 Open in Google Maps</a></li>'
        + (f'<li><b>Getting there.</b> {_e(_erz_station)}.</li>' if _erz_station else '')
        + f'<li><b>Phone.</b> {_erz_tel} ({_erz_tel_intl} from outside Japan)</li>'
        '</ul></div>'
      + _en_venue_stay('tokyo/rockza')
      + "<h2>What we couldn't confirm</h2><div class=\"tldr\"><ul>" + _erz_un + '</ul></div>'
      + faq_visible(_erz_faq, 'FAQ')
      + ('<h2>More nights out</h2><div class="cities">'
         + ''.join(f'<a class="ct" href="{U(u)}"><b>{_e(t)}</b></a>' for u, t in _erz_more) + '</div>')
      + f'<p class="disc">Based on the Asakusa Rock-za official site and the Taito City tourism site, checked {RZ["checked"]}. '
        'Prices, show times and rules can change at any time, so check the official site before you go. '
        'This page is an independent summary of public information and has no connection with the theater.</p>'
      + en_foot(bool(_erz_ad)))
    pages.append(('/en/tokyo/rockza/', 0.6))
