# page: /osaka/burlesque/ | Burlesque Osaka in Kitashinchi: prices, show times and booking | Shows and entertainment
# Burlesque 大阪英文版。資料同 burlesque-osaka.json（模組自己重讀一次，不靠中文段落的區域變數）；英文翻譯放在這個檔。
# 防呆：每一段要翻譯的中文都記了翻譯當時的雜湊（sha1 前 8 碼，_EBQ_T 的第一欄）。中文改過、雜湊對不上，
# 建置時印「英文版待更新」並附新雜湊，那一項英文頁先不放；對照中文改好英文後把雜湊換成新的。
# 價格、場次、日期都直接讀 json 算，不必翻譯。
# 不放：台幣換算、飛大阪的機票、中文頁的「順便看看」（改成英文頁互連）；KKday 相似商品改連 kkday.com/en/。
if 'BQ' in globals() and os.path.exists('burlesque-osaka.json'):
    # 全部包在函式裡：暫存變數不外流到 gen.py 的全域，免得蓋掉後面模組要讀的中文段落變數
    def _ebq_main():
        _EBQ = json.load(open('burlesque-osaka.json', encoding='utf-8'))
        _ebq_e = html.escape
        _EBQ_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

        def _ebq_h(x):
            return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]

        # 鍵 → (中文來源的雜湊, 英文)
        _EBQ_T = {
         'addr': ('2b93e113', '4th floor, <span lang="ja">ぐらんぱれ壱番館</span> building, 1-3-8 Sonezaki-shinchi, Kita-ku, Osaka'),
         'price_note': ('61bfa832', 'All prices on the official site include tax, and entry includes one drink. Show 3 also includes a 15% service charge, '
                        'which is why it costs more than shows 1 and 2. VIP adds a ¥2,000 seat charge to the entry fee (plus tax and service charge).'),
         'premium': ('a2d6cdec', "The 23rd of each month is a discount day marking the venue's opening: ¥3,300 for shows 1 and 2 and ¥3,750 for show 3 "
                     '(tax included). When the 23rd falls on a Sunday it moves to the 24th (Monday). The official site says there are exceptions, '
                     "so check the venue's official social media for each month's plan."),
         'plan/看兩場（第 1 場＋第 2 場）': ('22087f8c', ('Two shows (show 1 + show 2)', 'Watch both shows, with one drink at each, plus a light stick')),
         'plan/女生聚會方案': ('ae70c694', ("Girls' night plan (女子会プラン)",
                        'For groups of 2 or more, all women; ¥4,400 if booked by the day before, ¥5,500 if booked on the day or walking in')),
         'plan/應援方案（推しプラン）': ('3840c46e', ('Oshi plan (推しプラン), to back a performer',
                        '¥3,300 for each performer you pick, including a photo card of her, a wristband and a drink ticket for a toast with her; '
                        'same-day add-ons only until 18:00')),
         'show/表演類型': ('181647fc', ('What kind of show',
            "The official site calls it a 'sexy and fun' entertainment show that mixes the sexy world of the film Burlesque with cute, cheerful numbers, "
            "and describes the venue as an 'interactive' space. It also says this is Burlesque Tokyo's first venue in Osaka. The recruiting page looks for "
            "show dancers who can sing and dance; the official site doesn't mention pole dancing, oiran or a band")),
         'show/一晚三場': ('b778bb3e', ('Three shows a night',
            "1st at 20:10, 2nd at 22:10 and 3rd at 25:00 (1:00 a.m.), with doors opening 40 minutes before each; the official site doesn't say how long "
            'a show lasts or how many parts it has')),
         'show/表演者': ('6451b4e3', ('Performers', 'The official Talent page lists 21')),
         'show/觀眾可以做什麼': ('fd398146', ('What the audience can do',
            'The oshi plan (推しプラン) costs ¥3,300 for each performer you pick and gets you a photo card of her, a wristband and a drink ticket for a toast '
            'with her. You can pick several, and same-day requests close at 18:00. The two-show 満喫プラン (mankitsu plan) comes with a light stick. '
            "The official site doesn't say how tipping works")),
         'show/適合誰': ('99c6ab2d', ("Who it's for",
            'The recruiting page says many customers are women, often in all-female groups. The 女子会プラン (girls\' night plan) is for 2 or more, all women. '
            'Group bookings and private hire are possible. The only page in another language is an English price list')),
         'show/11、12 月的主題日': ('2bd7e0a8', ('Theme days in November and December',
            "Nov 25 to 26 is kimono day (和装 DAY), Dec 3 is SUNNY's 6th anniversary, and Dec 24 to 25 is the Christmas show 'THE MAGIC SNOW DOME'. "
            'On those two Christmas days the usual oshi plan is replaced by a ¥5,500 white oshi plan (a drink for the dancer, a limited photo card, '
            'a two-person instant photo and the photo file), and the original champagne at ¥22,000 must be ordered by Dec 20')),
         'show_note': ('d88986a7', "The official site gives no photo rules and no minimum age; the 18-and-over on the recruiting page is for job applicants. "
                       'It also gives three different opening hours: 19:30 to 2:00, 20:30 to 2:00 and 19:30 to 1:30.'),
         'voice/平日人可能很少': ('30a1e3cb', ('Weeknights can be quiet',
            'One visitor went alone on a weeknight in 2025 and says there were more dancers than customers; staying for shows 1 and 2, he had only '
            '3 people in the audience for the first. When it is that quiet, every dancer comes over to chat')),
         'voice/表演感覺': ('27ea21fb', ('What the show feels like',
            'Visitors compare it to an underground idol show, with both cute and sexy numbers. Dancers with better foreign-language skills are '
            'friendlier to tourists, and you can chat in English before the show')),
         'voice/跟另一半去': ('e615babc', ('Going with a partner',
            "One visitor went with his wife in January 2026 and says it wasn't awkward; they just treated it as a show")),
         'voice/一場的節奏': ('be3584b2', ('How a show runs',
            'One visitor writes that for show 1 doors open around 19:30, the show starts at 20:10 and the performance ends around 20:50, followed by '
            'time to interact and tip. He queues 15 to 20 minutes early')),
         'voice/要不要先訂': ('e4f3664c', ('Do you need to book?',
            "The same visitor says that apart from birthdays, anniversaries and special-guest nights you can just turn up. He has never had his ID "
            'checked, but suggests bringing it anyway')),
         'voice_note': ('91e8d6d6', "There aren't many first-hand reviews in Chinese. A 2017 travel blog said the venue used tokens for tips back then; "
                        "the official site doesn't mention this now, so it's left out."),
         'un/幾歲可以進去': ('9c2f880f', ('Minimum age', "Neither the official site nor the online booking page gives an age limit.")),
         'un/取消規定': ('6bbc576a', ('Cancellation policy',
            "The online booking page doesn't say whether cancelling costs anything or how many days ahead you can cancel.")),
         'un/哪天公休': ('43d23eed', ('Closing days',
            'The official site only says it may close for maintenance and similar reasons. The discount-day rule moves the 23rd to Monday when it '
            "falls on a Sunday, but the site never actually says it's closed on Sundays.")),
         'un/營業時間': ('9b02ff16', ('Opening hours',
            'The site footer says it opens at 19:30, an image on the ACCESS page says 20:30, and the show table has doors opening for show 1 at 19:30.')),
         'un/能不能拍照': ('2d8c4e52', ('Photos', "The official site doesn't say.")),
         'un/一場表演多長': ('50c0b0f0', ('How long a show lasts', 'The official site only gives door and start times.')),
         'un/最近的車站': ('1362acad', ('Nearest station', 'The official site only gives the address, with no directions.')),
         'un/跟六本木 63 ANGEL 是不是同一家公司': ('9d9fe5e1', ('Whether it is the same company as 63 ANGEL in Roppongi',
            "Both use the name Burlesque, but 63 ANGEL's site doesn't link to this venue, and this venue's site doesn't mention 63 ANGEL.")),
        }
        # 出處名稱 → (英文, 語言)
        _EBQ_SRC = {'Burlesque 大阪官網': ('Burlesque Osaka official site', 'ja'), '價目頁': ('Prices', 'ja'),
                    '英文價目頁': ('English price list', 'en'), '表演者': ('Performers', 'ja')}
        # KKday 相似商品 id → (英文名稱, 英文地區)，與 Splash 英文版同一批商品
        _EBQ_KK = {
         565010: ('EBIKEN stage show, evenings only', 'Dotonbori, Osaka'),
         589488: ('Muscle Entertainment Bar', 'Shinsaibashi, Osaka'),
         618899: ('Muscle girl bar, 80 minutes', 'Osaka'),
         528866: ('Osaka nightlife: 2-hour, two-bar local tour', 'Osaka'),
        }
        _ebq_todo = []

        def _ebq_t(key, src):
            e = _EBQ_T.get(key)
            h = _ebq_h(src)
            if not e or e[0] != h:
                _ebq_todo.append(f'大阪 Burlesque 英文：{key} 的中文改過或沒有英文（新雜湊 {h}），對照中文改 en_pages/osaka-burlesque.py')
                return None
            return e[1]

        def _ebq_hr(s):
            """'19:30～凌晨 2:00' → '19:30 to 2:00 a.m.'；轉不乾淨（還有中日文）就回 None"""
            s = re.sub(r'(?:凌晨|翌)\s*(\d{1,2}:\d{2})', r'\1 a.m.', s).replace('～', ' to ')
            return None if re.search(r'[぀-ヿ一-鿿]', s) else s

        def _ebq_show_n(s):
            m = re.fullmatch(r'第 (\d+) 場', s)
            return f'Show {m.group(1)}' if m else None

        def _ebq_y(y):
            return f'¥{y:,}'

        def _ebq_lk(u, t, lang='ja'):
            note = {'ja': ' (in Japanese)', 'zh': ' (in Chinese)'}.get(lang, '')
            return f'<a href="{_ebq_e(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{_ebq_e(t)}</a>{note}'

        def _ebq_ref_lang(u):
            if re.search(r'ptt\.cc|dcard\.tw|threads\.(com|net)', u):
                return 'zh'
            if re.search(r'ameblo\.jp|note\.com', u):
                return 'ja'
            return ''

        _ebq_n, _ebq_v = _EBQ['normal'], _EBQ['vip']
        _ebq_save = _ebq_n['day'][0] - _ebq_n['adv'][0]
        _ebq_tel = _EBQ['tel']
        _ebq_tel_intl = '+81 ' + _ebq_tel[1:] if _ebq_tel.startswith('0') else _ebq_tel
        _ebq_cards = ' and '.join(_EBQ['cards'].replace('、', ', ').rsplit(', ', 1))
        _ebq_hours = _ebq_hr(_EBQ['hours'])
        if not _ebq_hours:
            _ebq_todo.append(f'大阪 Burlesque 英文：營業時間「{_EBQ["hours"]}」轉不成英文，對照中文改 en_pages/osaka-burlesque.py')

        # 下一個 23 日優惠日（遇週日改 24 日），和中文頁同一套算法
        _pm = _EBQ['premium']
        _ebq_t0 = datetime.date.fromisoformat(TODAY)
        _ebq_next = None
        for _k in range(3):
            _yy, _mm = _ebq_t0.year + (_ebq_t0.month - 1 + _k) // 12, (_ebq_t0.month - 1 + _k) % 12 + 1
            _d = datetime.date(_yy, _mm, _pm['day'])
            if _d.weekday() == 6:
                _d += datetime.timedelta(days=1)
            if _d >= _ebq_t0:
                _ebq_next = _d
                break
        _ebq_next_s = f'{_EBQ_WD[_ebq_next.weekday()]}, {_en_md(_ebq_next.isoformat())}' if _ebq_next else ''

        # 場次
        _ebq_rows_sh = ''
        _ebq_sh_ok = True
        for _s in _EBQ['shows']:
            _n, _o, _st = _ebq_show_n(_s['n']), _ebq_hr(_s['open']), _ebq_hr(_s['start'])
            if not (_n and _o and _st):
                _ebq_sh_ok = False
                _ebq_todo.append(f'大阪 Burlesque 英文：場次「{_s["n"]} {_s["open"]} {_s["start"]}」轉不成英文，對照中文改 en_pages/osaka-burlesque.py')
                continue
            _ebq_rows_sh += f'<tr><td class="nm"><b>{_n}</b></td><td class="nm">{_o}</td><td class="nm">{_st}</td></tr>'
        _ebq_times = '; '.join(f'{_ebq_show_n(s["n"])}: doors {_ebq_hr(s["open"])}, starts {_ebq_hr(s["start"])}'
                               for s in _EBQ['shows'] if _ebq_show_n(s['n']) and _ebq_hr(s['open']) and _ebq_hr(s['start']))

        # 表演內容
        _ebq_show = ''
        _sh = _EBQ.get('show') or {}
        _its = [x for x in (_ebq_t('show/' + t, [t, d]) for t, d in _sh.get('items', [])) if x]
        if _its:
            _nt = _ebq_t('show_note', _sh['note']) if _sh.get('note') else None
            _srcs = [(_EBQ_SRC.get(n, ('Official page', 'ja')), u) for n, u in _sh.get('src', [])]
            _ebq_show = ('<h2>The show: how the official site describes it</h2><div class="tldr"><ul>'
                         + ''.join(f'<li><b>{_ebq_e(t)}.</b> {_ebq_e(d)}.</li>' for t, d in _its) + '</ul></div>'
                         + (f'<p class="disc">{_ebq_e(_nt)}</p>' if _nt else '')
                         + ('<p class="disc">Sources: ' + ', '.join(_ebq_lk(u, n, lg) for (n, lg), u in _srcs) + '</p>' if _srcs else ''))

        # 去過的人怎麼說
        _ebq_voice = ''
        _vo = _EBQ.get('voices') or {}
        _vis = []
        for _it in _vo.get('items', []):
            _x = _ebq_t('voice/' + _it['t'], _it)
            if _x:
                _vis.append((_x, _it))
        if _vis:
            _vn = _ebq_t('voice_note', _vo['note']) if _vo.get('note') else None
            _ebq_voice = ('<h2>What visitors say</h2>'
                          "<p class=\"lede\">A summary of first-hand reviews posted online, not the venue's own claims, and everyone's night is different. "
                          'The original posts are in Chinese; each point links to the post and its date.</p><div class="tldr"><ul>'
                          + ''.join(f'<li><b>{_ebq_e(x[0])}{"" if x[0][-1] in "?!." else "."}</b> {_ebq_e(x[1])}.'
                                    + ''.join(f' <a class="vref" href="{_ebq_e(u)}" target="_blank" rel="nofollow noopener"'
                                              + (f' hreflang="{_ebq_ref_lang(u)}"' if _ebq_ref_lang(u) else '') + '>'
                                              + f'{_ebq_e(n)} {_ebq_e(d)}'
                                              + {'zh': ' (in Chinese)', 'ja': ' (in Japanese)'}.get(_ebq_ref_lang(u), '') + '</a>'
                                              for n, u, d in it.get('refs', []))
                                    + '</li>' for x, it in _vis)
                          + '</ul></div>'
                          + (f'<p class="disc">{_ebq_e(_vn)}</p>' if _vn else '')
                          + f'<p class="disc">Summarized on {_vo.get("checked", "")}.</p>')

        # 其他方案
        _ebq_plans = ''
        for _p in _EBQ['plans']:
            _x = _ebq_t('plan/' + _p['n'], {'n': _p['n'], 'what': _p['what']})
            if not _x:
                continue
            _pp = ' / '.join(_ebq_y(v) for v in _p['p']) if isinstance(_p['p'], list) else _ebq_y(_p['p'])
            _ebq_plans += f'<li><b>{_ebq_e(_x[0])}, {_pp}.</b> {_ebq_e(_x[1])}.</li>'
        _ebq_prem = _ebq_t('premium', _pm['what'])
        _ebq_pn = _ebq_t('price_note', _EBQ['price_note'])
        _ebq_addr = _ebq_t('addr', _EBQ['addr'])
        _ebq_addr_ja = re.sub(r'\s*(\d+)\s*樓$', r' \1F', _EBQ['addr'])

        _ebq_un = ''.join(f'<li><b>{_ebq_e(x[0])}:</b> {_ebq_e(x[1])}</li>'
                          for x in (_ebq_t('un/' + u['what'], u) for u in _EBQ['unverified']) if x)

        # KKday 相似商品
        _ebq_kk = []
        for _it in (_EBQ.get('similar') or {}).get('items', []):
            _x = _EBQ_KK.get(_it['id'])
            if not _x:
                _ebq_todo.append(f'大阪 Burlesque 英文：KKday 商品 {_it["id"]} 沒有英文名稱，對照中文改 en_pages/osaka-burlesque.py')
                continue
            _ebq_kk.append({'provider': 'kkday', 'id': _it['id'], 'url': f'https://www.kkday.com/en/product/{_it["id"]}',
                            'name': _x[0], 'area': _x[1], 'note': ''})
        _ebq_ad = (adbox_tickets(_ebq_kk, 'en_osaka/burlesque', 'Other shows in Osaka you can book ahead',
                                 "Burlesque Osaka can't be booked on any platform. If you'd rather book in advance, these are similar shows and bars in Osaka.",
                                 "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _ebq_kk else '')

        def _ebq_more(zhs):
            lab = dict(_EN_NAV)
            lab.update({u: t for g, u, t in EN_HUB})
            cards = ''.join(f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{_ebq_e(lab[EN_PAGES[z]])}</b></a>'
                            for z in zhs if z in EN_PAGES and EN_PAGES[z] in lab and z != '/osaka/burlesque/')
            return f'<h2>More nights out</h2><div class="cities">{cards}</div>' if cards else ''

        _ebq_faq = [
            ('Is there a 63 ANGEL in Osaka?',
             "63 ANGEL's official site doesn't list a venue in Osaka. Kitashinchi in Osaka has a venue also called Burlesque, Burlesque Osaka "
             "(バーレスク大阪), but neither official site mentions the other, and neither says whether they're the same company."
             + (' For another show in Osaka, there is also Splash in Sakuragawa.' if '/osaka/splash/' in EN_PAGES else '')),
            ('How much does Burlesque Osaka cost?',
             f'A regular seat for one show is {_ebq_y(_ebq_n["adv"][0])} if you book online by the day before, or {_ebq_y(_ebq_n["day"][0])} on the day '
             '(shows 1 and 2, tax and one drink included). '
             f'Show 3 also includes a 15% service charge: {_ebq_y(_ebq_n["adv"][1])} booked by the day before, {_ebq_y(_ebq_n["day"][1])} on the day.'),
            ('What time do the shows start?',
             'Three shows a night. ' + _ebq_times + ('' if _ebq_times.endswith('.') else '.')),
            ('How do I book?',
             'The official site has online booking: choose the plan, show, number of people and date. Booking by the day before is '
             f'{_ebq_y(_ebq_save)} cheaper than on the day (regular seat, shows 1 and 2). You can also call {_ebq_tel} ({_ebq_tel_intl} from outside Japan). '
             'Neither KKday nor Klook lists this venue.'),
            ('Can I pay by card?',
             f'Yes. The official site says it accepts {_ebq_cards}.'),
            ('Are there cheaper days?',
             f'The 23rd of each month is a discount day (the 24th when the 23rd is a Sunday): {_ebq_y(_pm["p"][0])} for shows 1 and 2 and '
             f'{_ebq_y(_pm["p"][1])} for show 3.' + (f' The next one is {_ebq_next_s}.' if _ebq_next else '')
             + " The official site says there are exceptions, so check the venue's official social media."),
        ]
        _ebq_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                              'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                             for q, a in _ebq_faq]}, ensure_ascii=False)
        _ebq_rows = ''.join(
            f'<tr><td class="nm"><b>{lab}</b></td><td class="nm">{_ebq_y(x["adv"][0])}</td><td class="nm">{_ebq_y(x["day"][0])}</td>'
            f'<td class="nm">{_ebq_y(x["adv"][1])}</td><td class="nm">{_ebq_y(x["day"][1])}</td></tr>'
            for lab, x in (('Regular seat', _ebq_n), ('VIP seat', _ebq_v)))

        for _t in _ebq_todo:
            _en_todo.append(_t)
        write('en/osaka/burlesque/index.html',
          en_head('Is There a 63 ANGEL in Osaka? Burlesque Osaka in Kitashinchi: Prices, Show Times and Booking',
                  f'Burlesque Osaka (バーレスク大阪) in Kitashinchi has three shows a night. A regular seat is {_ebq_y(_ebq_n["adv"][0])} booked online by the '
                  f'day before, {_ebq_y(_ebq_n["day"][0])} on the day, and show 3 costs more. The monthly discount day, two-show and girls\' plans, '
                  "card payment, and what the official site doesn't say.",
                  '/osaka/burlesque/', '<script type="application/ld+json">' + _ebq_ld + '</script>')
          + en_topnav('/osaka/burlesque/')
          + lang_toggle('/osaka/burlesque/', 'en')
          + '<h1>Burlesque Osaka in Kitashinchi: what to know before you book</h1>'
          + f'<p class="lede">People looking for 63 ANGEL in Osaka often end up at Burlesque Osaka (<span lang="ja">{_ebq_e(_EBQ["name_ja"])}</span>) '
            f'in Kitashinchi. It is on the 4th floor of a building, with {_EBQ["seats"]} seats and three girls\' dance shows a night. '
            "Both venues use the name Burlesque, but neither official site mentions the other.</p>"
          + '<div class="today">'
            f'<div class="tday">Official prices, checked {_EBQ["checked"]}</div>'
            f'<div class="tans">Regular seat, one show: <b>{_ebq_y(_ebq_n["adv"][0])}</b> if you book by the day before, '
            f'{_ebq_y(_ebq_n["day"][0])} on the day</div>'
            '<div class="tsub">Prices for shows 1 and 2, tax and one drink included. Show 3 costs more.'
            + (f' The next discount day is <b>{_ebq_next_s}</b>: {_ebq_y(_pm["p"][0])} for shows 1 and 2.' if _ebq_next else '')
            + '</div></div>'
          + _ebq_show
          + '<h2>Prices: booking by the day before is cheaper</h2>'
          + '<div class="tw"><table><tr><th>Seat</th><th>Shows 1 and 2<br>booked by the day before</th><th>Shows 1 and 2<br>on the day</th>'
            '<th>Show 3<br>booked by the day before</th><th>Show 3<br>on the day</th></tr>' + _ebq_rows + '</table></div>'
          + (f'<p class="disc">{_ebq_e(_ebq_pn)}</p>' if _ebq_pn else '')
          + (f'<h3>Other plans</h3><div class="tldr"><ul>{_ebq_plans}</ul></div>' if _ebq_plans else '')
          + (f'<h3>Discount day on the 23rd</h3><p class="lede">{_ebq_e(_ebq_prem)}'
             + (f' The next one is <b>{_ebq_next_s}</b>.' if _ebq_next else '') + '</p>' if _ebq_prem else '')
          + ('<h2>Three shows a night</h2>'
             + '<div class="tw narrow"><table><tr><th>Show</th><th>Doors</th><th>Starts</th></tr>' + _ebq_rows_sh + '</table></div>'
             + '<p class="disc">Times are from the official opening-hours image and the online booking page.'
             + (f' The official site lists opening hours as {_ebq_hours}' if _ebq_hours else ' The official site says')
             + " and says the venue may close for maintenance and similar reasons; it doesn't say how long a show lasts.</p>"
             if _ebq_rows_sh else '')
          + '<h2>How to book</h2><div class="tldr"><ul>'
            '<li><b>Online on the official site.</b> Choose the plan, show, number of people and date. Booking by the day before is '
            f'{_ebq_y(_ebq_save)} cheaper than on the day (regular seat, shows 1 and 2).</li>'
            f'<li><b>Phone.</b> {_ebq_tel} ({_ebq_tel_intl} from outside Japan)</li>'
            '<li><b>Booking platforms.</b> Neither KKday nor Klook lists this venue.</li>'
            f'<li><b>Payment.</b> The official site says it accepts {_ebq_cards}.</li>'
            '</ul></div>'
          + f'<p class="lede">Official: <a href="{_EBQ["site"]}" rel="nofollow noopener" target="_blank" lang="ja">homepage</a>'
            f' · <a href="{_EBQ["system"]}" rel="nofollow noopener" target="_blank" lang="ja">prices</a>'
            f' · <a href="{_EBQ["resv"]}" rel="nofollow noopener" target="_blank" lang="ja">online booking</a> (in Japanese)'
            f' · <a href="{_EBQ["instagram"]}" rel="nofollow noopener" target="_blank">Instagram</a></p>'
          + _ebq_voice
          + _ebq_ad
          + '<h2>Address</h2><div class="tldr"><ul>'
            '<li><b>Address.</b> ' + (f'{_ebq_addr}. ' if _ebq_addr else '')
            + f'In Japanese, to show a taxi driver: <span lang="ja">{_ebq_e(_ebq_addr_ja)}</span>. '
            f'<a href="https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(_EBQ["map_q"], safe="")}" '
            'target="_blank" rel="nofollow noopener">📍 Open in Google Maps</a></li>'
            + (f'<li><b>Hours.</b> {_ebq_hours}</li>' if _ebq_hours else '')
            + '</ul></div>'
          + _en_venue_stay('osaka/burlesque')
          + (f"<h2>What we couldn't confirm</h2><div class=\"tldr\"><ul>{_ebq_un}</ul></div>" if _ebq_un else '')
          + faq_visible(_ebq_faq, 'FAQ')
          + _ebq_more(['/tokyo/63angel/', '/osaka/splash/', '/osaka/toyo-show/', '/nagoya/burlesque/', '/osaka/nightlife/',
                       '/osaka/observation-decks/'])
          + f'<p class="disc">Based on the Burlesque Osaka official site and online booking page, checked {_EBQ["checked"]}. '
            'Prices, show times and rules can change at any time, so check the official site before you go. '
            'This page is an independent summary of public information and has no connection with the venue.</p>'
          + en_foot(bool(_ebq_ad)))
        pages.append(('/en/osaka/burlesque/', 0.6))

    _ebq_main()
