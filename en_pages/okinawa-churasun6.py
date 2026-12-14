# page: /okinawa/churasun6/ | Churasun6, Naha: seat plans, show times and cancellation rules | Shows and entertainment
# 那霸ちゅらさん6 英文版。資料同 churasun6.json（模組自己重讀，不靠中文段落的區域變數）；英文翻譯放在這個檔。
# 防呆：每一段要翻譯的中文都記了翻譯當時的雜湊（_ECS_T 第一欄）。對不上就印「英文版待更新」附新雜湊，那一項先不放。
# 不放：台幣換算、63 ANGEL 台灣場招待券（_ag_tw_voucher 那一塊與它的常見問題）、飛沖繩的機票、信用卡比較，
# 中文頁的「順便看看」改成英文頁互連。這家沒有 KKday／Klook 商品，也沒有相似商品版位。
if 'CS' in globals() and os.path.exists('churasun6.json'):
    # 全部包在函式裡：暫存變數不外流到 gen.py 的全域
    def _ecs_main():
        C = json.load(open('churasun6.json', encoding='utf-8'))
        e = html.escape
        todo = []

        def h8(x):
            return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]

        _ECS_T = {
         'lede': ('faf5968c', 'Churasun6 (<span lang="ja">ちゅらさん6</span>) is in Matsuyama, Naha. The official site of ROKUSAN ANGEL (63 ANGEL) in Roppongi '
                      'links to it as its Okinawa venue. Everything on this page comes from the official site, not from blog round-ups.'),
         'late': ('5ba76c93', "If you're not there 10 minutes before the show starts, your booking is treated as cancelled when the show begins and your seat is given away."),
         'shows_note': ('3db1d348', 'Times from the SHOW SCHEDULE on the official homepage. One show fewer than in Roppongi, and it starts two hours later.'),
         'local_note': ('61858dea', "The resident price is the 'kenmin waribiki' (県民割引), a discount for residents of Okinawa. The official site doesn't say how "
                            'residents are identified or whether you need ID, so this page goes by the regular prices.'),
         'vip_note': ('dcdd521a', "All prices are per person with 1 drink. 'Plus 20%' marks the note ※別途税サ20％ (tax and service charge, 20%, extra) that the "
                          'official homepage prints next to the price; the Premium VIP seats have no such note.'),
         'fee_conflict': ('a5e08705', {
            't': 'Extra charges: the official site says two different things',
            'a_where': 'Commerce law page (特定商取引法)',
            'a_en': 'In other words, nothing is payable beyond the price itself, consumption tax included.',
            'b_where': 'Price system on the homepage',
            'b_en': 'Printed next to the VIP and VVIP seats: tax and service charge, 20%, are extra.',
            'so': "The four regular seat plans don't carry this note, so there's no conflict for them; the conflict is over VIP seats. If you book VIP, "
                  'call first to confirm the final amount rather than going by the figure on the website.'}),
         'cancel': ('8197327f', {
            't': 'Cancellation: two official pages say different things',
            'rows': [['Booking page', 'Up to 6 days before your visit', 'Free'], ['Booking page', '5 to 2 days before', '50%'],
                     ['Booking page', 'The day before, or on the day', '100%'], ['Commerce law page', 'Up to 6 days before your visit', 'Free'],
                     ['Commerce law page', 'Up to 3 days before', '50%'], ['Commerce law page', 'The day before, or on the day', '100%']],
            'extra_en': "In other words, no refunds once you've applied with card payment, or if you don't turn up.",
            'so': "The middle tier doesn't match between the two pages, the same mistake as at the Roppongi venue. 'No refund after card payment' also "
                  'looks like a separate rule from the tiered percentages. To change or cancel, call them rather than working it out yourself.'}),
         'tel_today_note': ('772a55c9', "The booking page says to call this number for same-day bookings; it's different from the number on the official homepage."),
         'pay': ('3f19bbf4', 'Cash, or credit card on the day.'),
         'operator_note': ('5e89ea74', "A different company from the Roppongi venue's (Cooper.Wonder.Land 株式会社). The Roppongi official site lists this venue "
                               'among its related links and performers appear at both, but neither says how the companies are related.'),
         'addr': ('99186d05', 'Namura Plaza Building 2F, 1-5-1 Matsuyama, Naha, Okinawa'),
         'show/表演類型': ('91427ea1', ('What kind of show',
            "The official site calls it 'Okinawa's No. 1 and one of Japan's biggest spaceship-style show clubs', where you can watch the show and also "
            'chat and take photos with the dancers. A 2024 opening press release says the interior is designed like the underside of a spaceship, '
            'about 220 tsubo (around 730 square meters), with about 400 stage lights and a large LED screen, and that the performers are dancers, '
            "entertainers and DJs. The official site doesn't say whether there is singing, pole dancing or similar")),
         'show/一晚兩場': ('2a8d82bd', ('Two shows a night', 'Show 1 from 20:30 to 22:00 and show 2 from 22:30 to 24:45; prices are per show')),
         'show/表演者': ('17fae70b', ('Performers',
            'The official site lists 30, plus 6 guest performers in November and 2 in December; official news often mentions dancers from '
            '63 ANGEL in Roppongi appearing as guests')),
         'show/觀眾可以做什麼': ('56a2df12', ('What the audience can do',
            "Plans from the front rows up come with a light stick, and a birthday photo is ¥2,000 extra. The official site doesn't mention tipping, "
            'picking a favorite (oshi) or toasts')),
         'show/語言': ('9db67d53', ('Language', 'The official site and booking page can be switched to Japanese, English, Simplified Chinese, Traditional Chinese and Korean')),
         'show/近期活動': ('939cf85a', ('Coming up', 'Nov 29 and Dec 3 are dancer birthday events')),
         'voices_none': ('09a5b668', ("We haven't found first-hand reviews with a link on PTT, Dcard or Threads yet; we'll add a summary here if we do.",
                              'Many of the same dancers appear as guests at 63 ANGEL in Roppongi, which has more reviews:')),
         'un/県民割引怎麼認定': ('002a271f', ('How the resident discount is checked', 'The official site only lists the prices, not what proof you need.')),
         'un/VIP 席最後要付多少': ('83b9aefe', ('What VIP seats finally cost',
            'The commerce law page says there are no other charges, while the homepage says 20% tax and service charge is added to VIP prices.')),
         'un/取消費用的中間級距': ('cfacfc85', ('The middle tier of cancellation fees',
            'The booking page says 50% from 5 to 2 days before; the commerce law page says 50% up to 3 days before.')),
         'un/拍照規定': ('e02d1787', ('Photo rules',
            "The Roppongi official site bans low-angle photos, but we found no matching rule on this venue's site. Not finding a rule doesn't mean "
            'anything goes; check the notices in the venue.')),
         'un/最近車站與出口': ('415cf9b5', ('Nearest station and exit', 'The official site only gives the address, with no directions.')),
        }
        _ECS_S = {
         '未滿 20 歲不得入場': 'No one under 20 admitted', '開場': 'Doors', '演出開始': 'Show starts', '結束': 'Ends',
         'ノーマルプラン': 'Normal plan', '前方列プラン': 'Front rows plan', 'ど迫力プラン': 'Do-hakuryoku plan',
         '超ど迫力プラン': 'Super do-hakuryoku plan', '含 1 drink': '1 drink included',
         'VIP ソファー席（V1、V2）': 'VIP sofa seats (V1, V2)', 'VIP・VVIP 席（VV1、VV4、VV5）': 'VIP and VVIP seats (VV1, VV4, VV5)',
         'VIP・VVIP 席（VV2、VV3、VV6、VV7）': 'VIP and VVIP seats (VV2, VV3, VV6, VV7)', 'プレミアム VIP 席': 'Premium VIP seats',
         '飲み放題（無限暢飲）': 'All-you-can-drink (飲み放題)', 'バースデー撮影（生日拍照）': 'Birthday photo (バースデー撮影)',
        }
        _ECS_SRC = {'Churasun6 官網': ('Churasun6 official site', 'ja'), '訂位頁': ('Booking page', 'ja'),
                    '開幕新聞稿（琉球新報轉載）': ('Opening press release (Ryukyu Shimpo)', 'ja'), '官網新聞': ('Official news', 'ja')}

        def t(key, src):
            x = _ECS_T.get(key)
            h = h8(src)
            if not x or x[0] != h:
                todo.append(f'ちゅらさん6 英文：{key} 的中文改過或沒有英文（新雜湊 {h}），對照中文改 en_pages/okinawa-churasun6.py')
                return None
            return x[1]

        def s(zh):
            if zh not in _ECS_S:
                todo.append(f'ちゅらさん6 英文：短詞「{zh}」沒有英文，對照中文改 en_pages/okinawa-churasun6.py')
                return None
            return _ECS_S[zh]

        def y(v):
            return f'¥{v:,}'

        def intl(tel):
            return '+81 ' + tel[1:] if tel.startswith('0') else tel

        # 表演內容
        sh = C.get('show') or {}
        its = [x for x in (t('show/' + a, [a, b]) for a, b in sh.get('items', [])) if x]
        show = ''
        if its:
            show = ('<h2>The show: how the official site describes it</h2><div class="tldr"><ul>'
                    + ''.join(f'<li><b>{e(a)}.</b> {e(b)}.</li>' for a, b in its) + '</ul></div>'
                    + '<p class="disc">Sources: ' + ', '.join(
                        f'<a href="{e(u)}" target="_blank" rel="nofollow noopener" hreflang="ja">{e(_ECS_SRC.get(n, ("Official page", "ja"))[0])}</a>'
                        for n, u in sh.get('src', [])) + ' (in Japanese)</p>')

        # 場次表：表頭「N 部」→ Show N，列名查短詞表
        hd = ['' if not h else (re.sub(r'^(\d+) 部$', r'Show \1', h)) for h in C['shows']['head']]
        sh_ok = not any(re.search(r'[぀-ヿ一-鿿]', h) for h in hd) and all(s(r[0]) for r in C['shows']['rows'])
        if not sh_ok:
            todo.append('ちゅらさん6 英文：場次表的表頭或列名轉不成英文，對照中文改 en_pages/okinawa-churasun6.py')
        shows = ('<div class="tw narrow"><table><tr>' + ''.join(f'<th>{e(h)}</th>' for h in hd) + '</tr>'
                 + ''.join(f'<tr><td class="nm"><b>{e(s(r[0]))}</b></td>' + ''.join(f'<td class="nm">{e(c)}</td>' for c in r[1:]) + '</tr>'
                           for r in C['shows']['rows'])
                 + '</table></div>') if sh_ok else ''
        # 開演前 10 分鐘要到：從「演出開始」那一列算
        st_row = next((r for r in C['shows']['rows'] if r[0] == '演出開始'), None)

        def minus10(hm):
            hh, mm = map(int, hm.split(':'))
            x = hh * 60 + mm - 10
            return f'{x // 60}:{x % 60:02d}'
        be_by = ('; '.join(f'for {hd[i + 1]} (starts {v}), be inside by {minus10(v)}' for i, v in enumerate(st_row[1:]))
                 if st_row and sh_ok else '')
        hours = re.sub(r'\s*～\s*', ' to ', C['hours'])

        plans = ''.join(
            f'<tr><td class="nm"><b>{e(s(p["n"]))}</b><br><small lang="ja" style="color:var(--dim)">{e(p["n"])}</small></td>'
            f'<td class="nm">{y(p["p"])}</td><td class="nm"><small style="color:var(--dim)">{y(p["local"])}</small></td>'
            f'<td class="nm">{e(s(p["d"]))}</td></tr>' for p in C['plans'] if s(p['n']) and s(p['d']))
        vip = ''.join(
            f'<tr><td class="nm"><b>{e(s(v["n"]))}</b></td><td class="nm">{y(v["p"])}</td>'
            + ('<td class="nm lose">Plus 20%</td>' if v['tax'] else '<td class="nm dimcell">No note</td>') + '</tr>'
            for v in C['vip'] if s(v['n']))
        opt = ''.join(f'<tr><td class="nm"><b>{e(s(o[0]))}</b></td><td class="nm">+{y(o[1])}</td></tr>' for o in C['options'] if s(o[0]))
        late = t('late', C['late'])
        sn, ln, vn = t('shows_note', C['shows']['note']), t('local_note', C['local_note']), t('vip_note', C['vip_note'])
        fc0 = C['fee_conflict']
        fc = t('fee_conflict', fc0)
        cc0 = C['cancel']
        cc = t('cancel', cc0)
        age = s(C['age'])

        vo = C.get('voices') or {}
        voice = ''
        if vo.get('none'):
            x = t('voices_none', vo['none'])
            if x:
                ea = EN_PAGES.get('/tokyo/63angel/')
                voice = (f'<h2>What visitors say</h2><p>{e(x[0])}'
                         + (f' {e(x[1])} <a href="{U(ea)}">63 ANGEL guide</a>.' if ea else '')
                         + f'</p><p class="disc">Last checked {vo.get("checked", "")}.</p>')

        un = ''.join(f'<li><b>{e(x[0])}:</b> {e(x[1])}</li>' for x in (t('un/' + u['what'], u) for u in C['unverified']) if x)
        tn, pay, on, addr = (t('tel_today_note', C['tel_today_note']), t('pay', C['pay']), t('operator_note', C['operator_note']),
                             t('addr', C['addr']))
        lede = t('lede', C['_說明'])

        def more(zhs):
            lab = dict(_EN_NAV)
            lab.update({u: tt for g, u, tt in EN_HUB})
            cards = ''.join(f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{e(lab[EN_PAGES[z]])}</b></a>'
                            for z in zhs if z in EN_PAGES and EN_PAGES[z] in lab and z != '/okinawa/churasun6/')
            return f'<h2>More nights out</h2><div class="cities">{cards}</div>' if cards else ''

        faq = [
            ('Is Churasun6 in Okinawa the same as 63 ANGEL in Roppongi?',
             "The Roppongi official site lists Churasun6 among its related links, and performers appear at both. But they're run by different companies: "
             f'Churasun6 by {C["operator"]}, the Roppongi venue by Cooper.Wonder.Land 株式会社. Neither says how the two companies are related.'),
            ('How much is Churasun6 per person?',
             f'There are four regular seat plans, each with 1 drink, from {y(C["plans"][0]["p"])} to {y(C["plans"][-1]["p"])}. A resident discount '
             "(県民割引) price is shown next to them, but the official site doesn't say how residents are identified, so visitors should go by the "
             'regular prices.'),
            ('Can I cancel a Churasun6 booking?',
             'Cancelling 6 days ahead is free. The two official pages disagree on the middle tier: the booking page says 50% from 5 to 2 days before, '
             "the commerce law page says 50% up to 3 days before. The day before and on the day it's 100%. The commerce law page also says there are "
             "no refunds after paying by card or if you don't show up."),
        ]
        if late:
            faq.append(("What happens if I'm late?", 'The official booking page says that ' + late[0].lower() + late[1:]))
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                         'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
                        ensure_ascii=False)

        for x in todo:
            _en_todo.append(x)
        write('en/okinawa/churasun6/index.html',
          en_head('Churasun6 Okinawa (ちゅらさん6): Prices, Show Times and Cancellation Rules Before You Book',
                  'Churasun6 in Matsuyama, Naha, the Okinawa venue linked from the 63 ANGEL official site in Roppongi. Seat plans, two show times, '
                  'the cancellation rules and VIP charges the official site contradicts itself on, and the 10-minute late rule. All from the official site.',
                  '/okinawa/churasun6/', '<script type="application/ld+json">' + ld + '</script>')
          + en_topnav('/okinawa/churasun6/')
          + lang_toggle('/okinawa/churasun6/', 'en')
          + '<h1>Churasun6 in Okinawa: what to know before you book</h1>'
          + (f'<p class="lede">{lede}</p>' if lede else '')
          + '<div class="today">'
            f'<div class="tday">From the official site, checked {C["checked"]}' + (f' · {e(age)}' if age else '') + '</div>'
            '<div class="tans">Not there <b>10 minutes</b> before the show? Your seat goes to someone else</div>'
            + (f'<div class="tsub">{e(late)}' + (f' In practice: {be_by}.' if be_by else '') + '</div>' if late else '')
            + '<div class="tbuf">The official site also contradicts itself on two things: the middle tier of the cancellation fees, '
            'and whether VIP seats carry an extra 20% tax and service charge. Both versions are set out below.</div></div>'
          + show
          + ('<h2>Show times</h2>' + shows
             + '<p class="disc">' + (f'{e(sn)} ' if sn else '') + f'The official site gives opening hours as {e(hours)}.</p>' if shows else '')
          + '<h2>Seat plans and prices</h2>'
          + '<div class="tw"><table><tr><th>Plan</th><th>Price</th><th>Resident price</th><th>Includes</th></tr>' + plans + '</table></div>'
          + (f'<p class="disc">{e(ln)}</p>' if ln else '')
          + '<h3>VIP seats</h3>'
          + '<div class="tw"><table><tr><th>Seats</th><th>Per person</th><th>Tax and service charge</th></tr>' + vip + '</table></div>'
          + (f'<p class="disc">{e(vn)}</p>' if vn else '')
          + '<h3>Add-ons</h3>'
          + '<div class="tw narrow"><table><tr><th>Item</th><th>Price</th></tr>' + opt + '</table></div>'
          + (f'<h2>{e(fc["t"])}</h2><div class="tldr"><ul>'
             f'<li><b>{e(fc["a_where"])}.</b> <span lang="ja">「{e(fc0["a_quote"])}」</span> {e(fc["a_en"])}</li>'
             f'<li><b>{e(fc["b_where"])}.</b> <span lang="ja">「{e(fc0["b_quote"])}」</span> {e(fc["b_en"])}</li>'
             f'</ul></div><p class="lede">{e(fc["so"])}</p>' if fc else '')
          + (f'<h2>{e(cc["t"])}</h2>'
             '<div class="tw"><table><tr><th>Source</th><th>When</th><th>Cancellation fee</th></tr>'
             + ''.join(f'<tr><td class="nm">{e(a)}</td><td class="nm">{e(b)}</td><td class="nm"><b>{e(c)}</b></td></tr>' for a, b, c in cc['rows'])
             + '</table></div>'
             f'<p class="lede">The commerce law page also says <span lang="ja">「{e(cc0["extra_quote"])}」</span>. {e(cc["extra_en"])}</p>'
             f'<p class="disc">{e(cc["so"])}</p>' if cc else '')
          + voice
          + '<h2>Address, phone and payment</h2><div class="tldr"><ul>'
            '<li><b>Address.</b> ' + (f'{e(addr)}. ' if addr else '')
            + f'In Japanese, to show a taxi driver: <span lang="ja">{e(C["addr"])}</span>.</li>'
            f'<li><b>Phone.</b> {e(C["tel"])} ({intl(C["tel"])} from outside Japan); same-day bookings {e(C["tel_today"])} '
            f'({intl(C["tel_today"])}).' + (f' {e(tn)}' if tn else '') + '</li>'
            + (f'<li><b>Payment.</b> {e(pay)}</li>' if pay else '')
            + f'<li><b>Operator.</b> <span lang="ja">{e(C["operator"])}</span>.' + (f' {e(on)}' if on else '') + '</li>'
            '</ul></div>'
          + f'<p class="lede">Official: <a href="{C["site"]}" rel="nofollow noopener" target="_blank">churasun6.com</a>'
            f' · <a href="{C["booking"]}" rel="nofollow noopener" target="_blank">online booking</a>'
            f' · <a href="{C["commerce"]}" rel="nofollow noopener" target="_blank" lang="ja">commerce law page</a> (in Japanese)</p>'
          + _en_venue_stay('okinawa/churasun6')
          + (f"<h2>What we couldn't confirm</h2><div class=\"tldr\"><ul>{un}</ul></div>" if un else '')
          + faq_visible(faq, 'FAQ')
          + more(['/tokyo/63angel/', '/tokyo/superspark/', '/okinawa/nightlife/', '/okinawa/churaumi/', '/okinawa/observation-decks/'])
          + f'<p class="disc">Based on the Churasun6 official site, checked {C["checked"]}. Prices, show times and rules can change at any time, '
            'so check the official site before you go. No one under 20 is admitted. '
            'This page is an independent summary of public information and has no connection with the venue.</p>'
          + en_foot())
        pages.append(('/en/okinawa/churasun6/', 0.6))

    _ecs_main()
