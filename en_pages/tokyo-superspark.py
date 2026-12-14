# page: /tokyo/superspark/ | SUPER SPARK TOKYO, Roppongi: prices, show times and cancellation | Shows and entertainment
# 六本木 SUPER SPARK TOKYO 英文版。資料同 superspark.json（gen.py 讀進來的 SS）；英文翻譯放在這個檔，以中文為鍵對應，
# 找不到英文的那一項英文頁先不放、列進待更新。
# _ESS_OF 是翻譯當時 superspark.json（不含 checked 與 voices.checked）的雜湊，加上中文 FAQ 前四題（第五題是台灣場招待券，不翻）。
# 不放：台幣換算、台灣場招待券（_ag_tw_voucher）、飛東京的機票。
if 'SS' in globals() and '_ss_faq' in globals():
    _ESS_OF = 'fdeb9299'
    _e = html.escape

    def _ess_lk(u, t):
        return f'<a href="{_e(u)}" target="_blank" rel="nofollow noopener" hreflang="ja">{_e(t)}</a>'

    _ESS_SHOWHEAD = {'': '', '1 部': 'Show 1', '2 部': 'Show 2', '3 部': 'Show 3',
                     '開場': 'Doors open', '演出開始': 'Show starts', '結束': 'Ends'}
    _ESS_PLAN = {
     '女子会プラン': "Girls' night plan", '自由席プラン': 'Free seating plan', '2階席プラン': 'Upstairs seats plan',
     'ど迫力後方プラン': "'Do-hakuryoku' rear plan", 'プレミアムソファ後方プラン': 'Premium sofa rear plan',
     '最前列プラン': 'Front row plan', 'ど迫力前方プラン': "'Do-hakuryoku' front plan", 'プレミアムソファ前方プラン': 'Premium sofa front plan',
    }
    _ESS_SEAT = {'': '', 'VVIP 席': 'VVIP seats', 'SF 席': 'SF seats', 'C 席、D 席（後方）': 'C and D seats (rear)',
                 'A 席、B 席': 'A and B seats', 'SP 席': 'SP seats', 'C 席、D 席（前方）': 'C and D seats (front)'}
    _ESS_SHOW = {
     '表演類型': ('Type of show',
        "The official site calls it a live entertainment show of 'overwhelming dance and dazzling performance'; the recruiting page is looking for dancers, "
        'pole dancers, female singers, aerial performers and burlesque dancers, plus guitar, bass and drums for live music '
        "(the official site doesn't say which shows have a band)"),
     '一晚三部': ('Three shows a night',
        'Show 1 18:25 to 19:55, Show 2 20:25 to 21:55, Show 3 22:25 to 24:45, with doors opening about 25 minutes before each'),
     '節目長什麼樣': ('What a show looks like',
        "The official site normally has no fixed program; one event notice for Nov 25 listed the songs for each show, for example Born to be in Show 1, "
        'Gokuraku Jodo (極楽浄土) in Show 2 and smooth in Show 3, so each show is different'),
     '小費已經含在票價裡': ('Tip credit is already in the price',
        'Every plan includes 2 drinks and a tip allowance: free seating at ¥6,000 includes ¥1,000 in tips, front seats at ¥11,000 include ¥2,000. '
        'The official site says tipping and interacting with the performers is part of the fun, but tips must be given the way the venue specifies, '
        "and you can't use them to ask for special services"),
     '可以拍': ('Photos are allowed',
        'The official site says you can take photos and video during and after the show, and posting on social media and tagging the performers is welcome; '
        'a few numbers are no-filming, announced during the show. No flash, no live streaming, no low angles, and no photos of performers before the show'),
     '禮物': ('Gifts',
        'Hand them in at the front counter; no cash, nothing worth ¥5,000 or more, and no homemade food'),
     '11 月底到 12 月初': ('Late November to early December',
        "Nov 22: idol theme. Nov 30 to Dec 2: 'SUPER SPARK FESTIVAL 2026', with about 40 performers plus special guests, ¥9,000 on top of the ticket "
        'price, ¥2,000 off if you book online in advance'),
    }
    _ESS_SRC = {'SUPER SPARK 官網': 'SUPER SPARK official site', '方案頁': 'Plans page', '招募頁（樂團）': 'Recruiting page (band)'}
    _ESS_VOICE = {
     '第一次去就被拉上台': ('Pulled on stage on the first visit',
        'One person was picked by staff to go on stage for interaction on their very first visit, and says plenty of women come to watch'),
    }
    _ESS_VOICE_NOTE = {
     '中文心得很少，網路上大多是介紹文。同一棟 B2 的 63 ANGEL 心得比較多，可以參考那一頁。':
        "There are few first-hand reviews, and most of what's online is promotional. 63 ANGEL, on B2 of the same building, has more; see that page.",
    }
    _ESS_BOOK = {
     '只接受網路預約，官網寫明不接受電話訂位': "Online booking only: the official site says it doesn't take phone bookings",
     '當天可以在網路上訂到 17:00': 'Same-day online booking is open until 17:00',
     '付款方式是信用卡或 PayPay，在預約時付款': 'You pay by credit card or PayPay when you book',
    }
    _ESS_UN = {
     '年齡限制': ('Age limit',
        '63 ANGEL downstairs and Churasun6 in Okinawa both say no one under 20 is admitted, but we found nothing about age on this venue\'s homepage, '
        "plans page, booking page or legal notice page. Not stated doesn't mean there's no limit, so bring ID."),
     'チップ怎麼用': ('How the tip credit (チップ) works',
        "Every plan comes with チップ (tip credit), but the official site doesn't say whether it's chips, vouchers or credit on the spot, "
        'or whether it can be exchanged for cash.'),
     '女子会プラン的條件': ("Conditions for the girls' night plan", 'The official site only gives the price and what it includes.'),
     '提早取消要不要付錢': ('Whether cancelling earlier costs anything', 'The official site only says 100% the day before and on the day.'),
     '電話受理時間': ('Phone hours', 'The homepage and the legal notice page say different things.'),
    }
    _ESS_CANCEL = {'前一天與當天 100%': '100% if you cancel the day before or on the day'}

    _pmin_e = min(p['p'] for p in SS['plans'])
    _pmax_e = max(p['p'] for p in SS['plans'])
    _chips = sorted({p['chip'] for p in SS['plans']})
    _chip_s = ' or '.join(f'¥{c:,}' for c in _chips)
    _ess_cancel = _ESS_CANCEL.get(SS['cancel']['rule'])
    _ESS_FAQ = {
     'SUPER SPARK TOKYO 跟 63 ANGEL 是同一家嗎？': ('Is SUPER SPARK TOKYO the same as 63 ANGEL?',
        'Same building: 63 ANGEL is on B2F and SUPER SPARK on B1, and the 63 ANGEL site lists it among its related links. '
        f'But they are run by different companies: SUPER SPARK by {SS["operator"]}, 63 ANGEL by Cooper.Wonder.Land.'),
     'SUPER SPARK TOKYO 多少錢？': ('How much is SUPER SPARK TOKYO?',
        f'The official plans run from ¥{_pmin_e:,} to ¥{_pmax_e:,}, all including tax and 2 drinks, plus {_chip_s} in tip credit (チップ). '
        'Prices may differ on event days.'),
     'SUPER SPARK TOKYO 可以打電話訂位嗎？': ('Can I book SUPER SPARK TOKYO by phone?',
        'No. The official site says it only takes online bookings; same-day booking online is open until 17:00, and you pay by credit card or PayPay when you book.'),
     'SUPER SPARK TOKYO 可以取消嗎？': ('Can I cancel?',
        f'The official site says {_ess_cancel or ""}. That is the only tier it gives; it doesn\'t say whether cancelling earlier costs anything.'),
    }

    _ess_src = {k: v for k, v in SS.items() if k != 'checked'}
    _ess_src['voices'] = {k: v for k, v in (SS.get('voices') or {}).items() if k != 'checked'}
    _ess_faqzh = [[q, a] for q, a in _ss_faq if q in _ESS_FAQ]
    _ess_h = hashlib.sha1(json.dumps([_ess_src, _ess_faqzh], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ess_h != _ESS_OF:
        _en_todo.append(f'SUPER SPARK：superspark.json 或中文 FAQ 改過（新雜湊 {_ess_h}），對照英文更新後改 _ESS_OF')

    def _ess_get(d, k, where):
        x = d.get(k)
        if x is None:
            _en_todo.append(f'SUPER SPARK：{where}「{k}」沒有英文，英文頁先不放這一項')
        return x

    _ess_shows = ('<div class="tw narrow"><table><tr>'
                  + ''.join(f'<th>{_e(_ESS_SHOWHEAD.get(h, h))}</th>' for h in SS['shows']['head']) + '</tr>'
                  + ''.join(f'<tr><td class="nm"><b>{_e(_ESS_SHOWHEAD[r[0]])}</b></td>'
                            + ''.join(f'<td class="nm">{_e(c)}</td>' for c in r[1:]) + '</tr>'
                            for r in SS['shows']['rows'] if r[0] in _ESS_SHOWHEAD)
                  + '</table></div>')
    _ess_plans = ''
    for p in SS['plans']:
        n = _ess_get(_ESS_PLAN, p['n'], '方案')
        s = _ess_get(_ESS_SEAT, p['seat'], '座位')
        if n is None or s is None:
            continue
        _ess_plans += (f'<tr><td class="nm"><b>{_e(n)}</b><br><small lang="ja">{_e(p["n"])}</small>'
                       + (f'<br><small style="color:var(--dim)">{_e(s)}</small>' if s else '')
                       + f'</td><td class="nm">¥{p["p"]:,}</td><td class="nm">2 drinks + ¥{p["chip"]:,} tip credit</td></tr>')

    _ess_show = ''
    _shs = SS.get('show') or {}
    if _shs.get('items'):
        _xs = [_ess_get(_ESS_SHOW, t, '表演內容') for t, d in _shs['items']]
        _ess_show = ('<h2>The show: how the official site describes it</h2><div class="tldr"><ul>'
                     + ''.join(f'<li><b>{_e(x[0])}.</b> {_e(x[1])}.</li>' for x in _xs if x) + '</ul></div>'
                     + ('<p class="disc">Sources (in Japanese): ' + ', '.join(_ess_lk(u, _ESS_SRC.get(n, n)) for n, u in _shs['src']) + '</p>'
                        if _shs.get('src') else ''))

    _vos = SS.get('voices') or {}
    _ess_voice = ''
    if _vos.get('items'):
        _vl = ''
        for it in _vos['items']:
            x = _ess_get(_ESS_VOICE, it['t'], '心得')
            if not x:
                continue
            _vl += (f'<li><b>{_e(x[0])}.</b> {_e(x[1])}.'
                    + ''.join(f' <a class="vref" href="{_e(u)}" target="_blank" rel="nofollow noopener" hreflang="zh">'
                              f'{_e(n)} {_e(d)} (in Chinese)</a>' if n in ('PTT', 'Dcard') else
                              f' <a class="vref" href="{_e(u)}" target="_blank" rel="nofollow noopener">{_e(n)} {_e(d)}</a>'
                              for n, u, d in it.get('refs', []))
                    + '</li>')
        _vn = _ESS_VOICE_NOTE.get(_vos.get('note', ''), '')
        if _vos.get('note') and not _vn:
            _en_todo.append('SUPER SPARK：心得的 note 沒有英文')
        _ag_en = EN_PAGES.get('/tokyo/63angel/')
        if _vn and _ag_en:
            _vn = _e(_vn).replace('see that page', f'see <a href="{U(_ag_en)}">that page</a>')
        else:
            _vn = _e(_vn)
        _ess_voice = ('<h2>What visitors say</h2>'
                      "<p class=\"lede\">A summary of first-hand reviews posted online, not the venue's own claims, and everyone's night is different. "
                      'The original post is in Chinese and is linked with its date.</p>'
                      f'<div class="tldr"><ul>{_vl}</ul></div>'
                      + (f'<p class="disc">{_vn}</p>' if _vn else '')
                      + f'<p class="disc">Summarized on {_vos.get("checked", "")}.</p>')

    _ess_book = ''.join(f'<li>{_e(x)}.</li>' for x in (_ess_get(_ESS_BOOK, b, '預約') for b in SS['booking_rules']) if x)
    _ess_un = ''.join(f'<li><b>{_e(x[0])}:</b> {_e(x[1])}</li>' for x in (_ess_get(_ESS_UN, u['what'], '查不到') for u in SS['unverified']) if x)
    _ess_faq = [x for x in (_ess_get(_ESS_FAQ, q, 'FAQ') for q, a in _ss_faq if q in _ESS_FAQ) if x]
    if not _ess_cancel:
        _en_todo.append('SUPER SPARK：取消規定沒有英文')
        _ess_faq = [x for x in _ess_faq if x[0] != 'Can I cancel?']
    _ess_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _ess_faq]}, ensure_ascii=False)

    _ess_tel = SS['tel']
    _ess_tel_intl = '+81 ' + _ess_tel[1:] if _ess_tel.startswith('0') else _ess_tel
    _ess_addr_ja = '〒106-0032 東京都港区六本木3-8-15 六本木日拓ビル B1'
    _ess_addr_en = 'B1, Roppongi Nittaku Building, 3-8-15 Roppongi, Minato-ku, Tokyo 106-0032'
    _ag_en = EN_PAGES.get('/tokyo/63angel/')
    _cs_en = EN_PAGES.get('/okinawa/churasun6/')
    _ess_more = [(u, t) for u, t in _EN_NAV] + [(u, t) for g, u, t in EN_HUB
                 if g == 'Shows and entertainment' and u.count('/') == 4]
    _ess_more = list(dict.fromkeys(x for x in _ess_more if x[0] not in ('/en/tokyo/superspark/', '/en/tokyo/63angel/talents/')))

    write('en/tokyo/superspark/index.html',
      en_head('SUPER SPARK TOKYO, Roppongi: Prices, Show Times and Cancellation (Same Building as 63 ANGEL)',
              f'SUPER SPARK TOKYO (スーパースパーク東京) is on B1 of the same Roppongi building as 63 ANGEL. {len(SS["plans"])} seat plans from '
              f'¥{_pmin_e:,} to ¥{_pmax_e:,} with 2 drinks and tip credit, three shows a night, online-only booking and the cancellation rule, '
              "plus what the official site doesn't make clear.",
              '/tokyo/superspark/', '<script type="application/ld+json">' + _ess_ld + '</script>')
      + en_topnav('/tokyo/superspark/')
      + lang_toggle('/tokyo/superspark/', 'en')
      + '<h1>SUPER SPARK TOKYO: what to know before you book</h1>'
      + f'<p class="lede">SUPER SPARK TOKYO (<span lang="ja">{_e(SS["jp"])}</span>) is in the same Roppongi building as 63 ANGEL: '
        '63 ANGEL is on B2F and this one is on B1, and the 63 ANGEL official site lists it among its related links. Everything below quotes the official site.</p>'
      + '<div class="today">'
        f'<div class="tday">From the official site, checked {SS["checked"]}</div>'
        "<div class=\"tans\">Online booking only, <b>no phone bookings</b></div>"
        '<div class="tsub">Same-day online booking is open until 17:00, and you pay by credit card or PayPay when you book. '
        f'There is only one cancellation tier: {_e(_ess_cancel or "")}.</div>'
        f'<div class="tbuf">Every plan includes 2 drinks plus {_chip_s} in tip credit (チップ), which is priced differently from 63 ANGEL downstairs. '
        "The official site doesn't give an age limit, so bring ID.</div></div>"
      + _ess_show
      + '<h2>Show times</h2>' + _ess_shows
      + "<p class=\"disc\">Times from 'today's hours' (本日の営業時間) on the official homepage. All three shows end at the same time as 63 ANGEL downstairs, "
        'and start 5 to 15 minutes earlier.</p>'
      + '<h2>Seat plans and prices</h2>'
      + '<div class="tw"><table><tr><th>Plan</th><th>Price (tax included)</th><th>Includes</th></tr>' + _ess_plans + '</table></div>'
      + f'<p class="disc">Prices from the official SYSTEM page, all shown as tax included, each with 2 drinks plus {_chip_s} of チップ (tip credit). '
        "The official site doesn't explain how the チップ is used. It also notes that prices may change on event days "
        '(<span lang="ja">イベント時には料金変更になる場合があります</span>).</p>'
      + "<p class=\"disc\">For the girls' night plan (女子会プラン), the official site only lists the price and what's included, with no conditions. "
        "63 ANGEL's girls' night plan downstairs is for women-only groups; whether this one has the same rule, the official site doesn't say.</p>"
      + '<p class="disc">The legal notice page gives prices of ¥4,000 to ¥10,000 (tax included), and notes that from visits on September 1, 2026 '
        'this becomes ¥4,000 to ¥11,000. The most expensive plan on the SYSTEM page is exactly ¥11,000, so the two pages match.</p>'
      + '<h2>Booking and cancellation</h2><div class="tldr"><ul>' + _ess_book
      + f'<li><b>Cancellation.</b> {_e((_ess_cancel or "")[:1].upper() + (_ess_cancel or "")[1:])}. The booking page and the legal notice page agree, '
        "and this is the only tier. Neither says whether cancelling earlier costs anything; listing only the day before and the day itself doesn't "
        'mean earlier cancellation is definitely free, so ask the venue before cancelling.</li></ul></div>'
      + _ess_voice
      + '<h2>Address and phone</h2><div class="tldr"><ul>'
        f'<li><b>Address.</b> {_e(_ess_addr_en)}. In Japanese, to show a taxi driver: <span lang="ja">{_e(_ess_addr_ja)}</span>. '
        f'<a href="https://www.google.com/maps/search/?api=1&query={urllib.parse.quote("東京都港区六本木3-8-15 SUPER SPARK TOKYO", safe="")}" '
        'target="_blank" rel="nofollow noopener">📍 Open in Google Maps</a></li>'
        f'<li><b>Phone.</b> {_ess_tel} ({_ess_tel_intl} from outside Japan). The official site gives two different phone hours: the homepage says '
        '18:00 to 1:00 the next morning, the legal notice page says 18:00 to 24:00.</li>'
        f'<li><b>Operator.</b> <span lang="ja">{_e(SS["operator"])}</span>. The three venues belong to three companies: 63 ANGEL to Cooper.Wonder.Land, '
        'Churasun6 in Okinawa to <span lang="ja">株式会社ブルーム</span>, and this one to '
        f'<span lang="ja">{_e(SS["operator"])}</span>. None of them explains how the companies are related.</li>'
        '</ul></div>'
      + f'<p class="lede">Official (in Japanese): {_ess_lk(SS["site"], "superspark.tokyo")} · {_ess_lk(SS["system"], "prices")} · '
        f'{_ess_lk(SS["booking"], "online booking")} · {_ess_lk(SS["law"], "legal notice")}</p>'
      + _en_venue_stay('tokyo/superspark')
      + "<h2>What we couldn't confirm</h2><div class=\"tldr\"><ul>" + _ess_un + '</ul></div>'
      + faq_visible(_ess_faq, 'FAQ')
      + ('<h2>Same building, B2F: 63 ANGEL</h2><div class="cities">'
         f'<a class="ct" href="{U(_ag_en)}"><b>🎭 63 ANGEL downstairs</b><s>Same building, B2F: seat plans and the two venues compared</s></a>'
         + (f'<a class="ct" href="{U(_cs_en)}"><b>🎭 Churasun6, Okinawa</b><s>The Naha venue the 63 ANGEL site links to</s></a>' if _cs_en else '')
         + '</div>' if _ag_en else '')
      + ('<h2>More nights out</h2><div class="cities">'
         + ''.join(f'<a class="ct" href="{U(u)}"><b>{_e(t)}</b></a>' for u, t in _ess_more) + '</div>')
      + f'<p class="disc">Based on the SUPER SPARK TOKYO official site, checked {SS["checked"]}. Prices, show times and rules can change at any time, '
        'so check the official site before you go. This page is an independent summary of public information and has no connection with the venue.</p>'
      + en_foot())
    pages.append(('/en/tokyo/superspark/', 0.6))
