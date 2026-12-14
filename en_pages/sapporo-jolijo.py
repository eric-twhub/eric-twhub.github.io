# page: /sapporo/jolijo/ | JOLIJO, Susukino: what you pay with the 20% service charge | Shows and entertainment
# 札幌すすきの SHOW MUSEUM JOLIJO 英文版。資料同 jolijo.json（模組自己重讀，不靠中文段落的區域變數）；英文翻譯放在這個檔。
# 防呆：每一段要翻譯的中文都記了翻譯當時的雜湊（_EJL_T 第一欄）。對不上就印「英文版待更新」附新雜湊，那一項先不放。
# 價格、加 20% 服務費後的實付、場次都直接讀 json 算。
# 不放：台幣換算、飛札幌的機票、中文頁的「順便看看」（改成英文頁互連）；KKday 商品 597466 改連 kkday.com/en/。
if 'JL' in globals() and os.path.exists('jolijo.json'):
    # 全部包在函式裡：暫存變數不外流到 gen.py 的全域
    def _ejl_main():
        J = json.load(open('jolijo.json', encoding='utf-8'))
        e = html.escape
        todo = []

        def h8(x):
            return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]

        _EJL_T = {
         'price_note': ('3a308f5b', 'Every item on the official price list carries the note 各種ドリンク飲み放題／女性ドリンク別／SC20%: free-flow drinks, '
                            'drinks for the women extra, plus a 20% service charge.'),
         'tax_note': ('2c6073cc', "On the price list, the women's discount and the group plan are marked tax included; the table and sofa seat prices "
                          "don't say whether tax is included."),
         'sofa_cond': ('31fd3441', 'Requires buying a bottle or tips (チップ) of ¥15,000 or more'),
         'plan/女性優惠': ('137a0a58', ("Women's discount", '¥500 off the basic price for groups that are all women (tax included)')),
         'plan/團體方案': ('148ade6f', ('Group plan', '5 or more people, ¥8,000 for 90 minutes (tax included), plus the same 20% service charge; '
                                            'not available if you arrive after 21:00')),
         'promo': ('86c5b9c5', ('First-time visitors who show a coupon on arrival get ¥1,000 worth of tips (チップ)',
                        "The official promo image doesn't say where to get the coupon.")),
         'kk_cancel': ('d7eee66c', 'Free cancellation up to 2 days before'),
         'kk_stay': ('155d5771', 'stays of 90 or 120 minutes depending on the plan'),
         'kk_rules': ('eee86aee', [
            "Arrive 15 minutes before the show; the product page says latecomers won't be waited for",
            'The show is about 40 minutes, and staff remind you of the time 80 minutes after you arrive',
            'Drinks for the performers from ¥1,000 each and tips for the dancers from ¥1,000, both paid in cash in yen at the venue',
            'Photos are OK without flash; no commercial filming or live streaming',
            "Stay seated to watch; don't stand in the aisles, and no touching the dancers",
            'No outside food or drink',
            'No one under 20 can book or enter; show the KKday e-voucher at the door']),
         'addr': ('26bd16b9', 'TM29 Building B1F, Minami 6-jo Nishi 4-chome 1-11, Chuo-ku, Sapporo'),
         'show/表演類型': ('84da982d', ('What kind of show',
            "The official site promises 'powerful performances by beautiful, bewitching show girls', and the system page 'a night where beautiful "
            "women and alluring dance come together'. The venue has a large LED screen, lighting and sound")),
         'show/一晚兩場': ('b385561c', ('Two shows a night',
            "The official site says two shows a day, but the times are only on the official Instagram: 21:00 and 23:20. The official site doesn't "
            "say how long a show lasts or how it's structured")),
         'show/表演者': ('934b2ab5', ('Performers',
            'The official site lists 13. It recruits both show dancers (ショーダンサー) and floor ladies (フロアレディ, women who keep customers company '
            'at their tables), so besides the dancers on stage there are also staff hosting at the tables')),
         'show/請喝飲料另算': ('5c666a9d', ('Drinks for the women cost extra',
            "Every item on the price list is marked 女性ドリンク別 (women's drinks extra): drinks you buy for the women are charged separately. "
            'Sofa seats require a bottle or tips of ¥15,000 or more')),
         'show/適合誰': ('3c5d5854', ("Who it's for",
            "The official site says it suits both a quiet night on your own and a group out to have fun. There's a women-only レディースプラン "
            "(ladies' plan), ¥500 cheaper than the set, and a group plan for 5 or more")),
         'show_note': ('7063ff48', "The official homepage says two shows every day, and the same page says it's closed on Sundays. The official site doesn't "
                           'give photo rules or language support.'),
         'voices_none': ('a155f96c', "We haven't found first-hand reviews with a link on PTT, Dcard or Threads yet; we'll add a summary here if we do."),
         'un/年齡限制': ('a1b0304e', ('Minimum age', "The official site doesn't say. The KKday product page says no one under 20 is admitted.")),
         'un/桌席價格含不含消費稅': ('abed1372', ('Whether table prices include consumption tax',
            "On the price list, only the women's discount and the group plan are marked tax included.")),
         'un/現場能不能刷卡': ('e46a6bb9', ('Card payment at the venue',
            'The official site gives no payment methods. KKday says drinks for the women and tips are paid in cash in yen.')),
         'un/要不要先訂位': ('a33176fc', ('Whether to book ahead',
            "The official site only has phone, email and a contact form, no online booking, and doesn't say whether walk-ins get in.")),
         'un/KKday 兩個方案各停留多久': ('135fc58b', ('How long each KKday plan lets you stay',
            'The product page says 90 or 120 minutes depending on the plan, but the two plans are only named by show time, not by length.')),
         'un/最近的車站': ('b006ec84', ('Nearest station',
            'The official site only has the address and a map. KKday says it is a 5 min walk from Susukino Station on the Namboku subway line.')),
        }
        _EJL_S = {'桌席': 'Table seat', '沙發席': 'Sofa seat', '第一場': 'Show 1', '第二場': 'Show 2', '週日': 'Sundays'}
        _EJL_SRC = {'JOLIJO 官網': 'JOLIJO official site', '系統頁': 'System page', '官方 Instagram': 'Official Instagram'}

        def t(key, src):
            x = _EJL_T.get(key)
            h = h8(src)
            if not x or x[0] != h:
                todo.append(f'JOLIJO 英文：{key} 的中文改過或沒有英文（新雜湊 {h}），對照中文改 en_pages/sapporo-jolijo.py')
                return None
            return x[1]

        def s(zh):
            if zh not in _EJL_S:
                todo.append(f'JOLIJO 英文：短詞「{zh}」沒有英文，對照中文改 en_pages/sapporo-jolijo.py')
                return None
            return _EJL_S[zh]

        def y(v):
            return f'¥{round(v):,}'

        sc = 1 + J['sc'] / 100
        t90 = next(x for x in J['table'] if x['min'] == 90)
        sf = J['sofa']
        kk0 = J['kkday']
        ext_t = J['ext'][0][1]
        tel = J['tel']
        tel_intl = '+81 ' + tel[1:] if tel.startswith('0') else tel
        hours = J['hours'].replace('～', ' to ')
        closed = s(J['closed'])
        closed_s = f'closed on {closed}' if closed else ''
        shows = J['shows']

        # 表演內容
        sh = J.get('show') or {}
        its = [x for x in (t('show/' + a, [a, b]) for a, b in sh.get('items', [])) if x]
        show = ''
        if its:
            nt = t('show_note', sh['note']) if sh.get('note') else None
            show = ('<h2>The show: how the official site describes it</h2><div class="tldr"><ul>'
                    + ''.join(f'<li><b>{e(a)}.</b> {e(b)}.</li>' for a, b in its) + '</ul></div>'
                    + (f'<p class="disc">{e(nt)}</p>' if nt else '')
                    + '<p class="disc">Sources: ' + ', '.join(
                        f'<a href="{e(u)}" target="_blank" rel="nofollow noopener">{e(_EJL_SRC.get(n, "Official page"))}</a>'
                        for n, u in sh.get('src', [])) + ' (official site in Japanese)</p>')

        # 價目表
        rows = ''.join(f'<tr><td class="nm"><b>Table seat, {x["min"]} minutes</b></td><td class="nm">{y(x["p"])}</td>'
                       f'<td class="nm"><b>{y(x["p"] * sc)}</b></td></tr>' for x in J['table'])
        cond = t('sofa_cond', sf['cond'])
        rows += (f'<tr><td class="nm"><b>Sofa seat, {sf["min"]} minutes</b>'
                 + (f'<br><small style="color:var(--dim)">{e(cond)}</small>' if cond else '')
                 + f'</td><td class="nm">{y(sf["p"])}</td><td class="nm"><b>{y(sf["p"] * sc)}</b></td></tr>')
        rows += ''.join(f'<tr><td class="nm"><b>{e(s(n))}, 30-minute extension</b></td><td class="nm">{y(p)}</td>'
                        f'<td class="nm"><b>{y(p * sc)}</b></td></tr>' for n, p in J['ext'] if s(n))
        pn, tn = t('price_note', J['price_note']), t('tax_note', J['tax_note'])
        plans = ''
        for p in J['plans']:
            if p.get('end') and p['end'] < TODAY:
                continue
            x = t('plan/' + p['n'], {'n': p['n'], 'what': p['what']})
            if x:
                plans += f'<li><b>{e(x[0])}.</b> {e(x[1])}.</li>'
        pr = J.get('promo') or {}
        if pr and pr['start'] <= TODAY <= pr['end']:
            x = t('promo', {'what': pr['what'], 'note': pr['note']})
            if x:
                plans += f'<li><b>Until {_en_md(pr["end"])}.</b> {e(x[0])}. {e(x[1])}</li>'

        kc, ks, kr = t('kk_cancel', kk0['cancel']), t('kk_stay', kk0['stay']), t('kk_rules', kk0['rules'])
        kk_plans = ''.join(f'<tr><td class="nm"><b>{e(s(a))}</b></td><td class="nm">{b}</td><td class="nm">{c}</td></tr>'
                           for a, b, c in kk0['plans'] if s(a))
        ad = adbox_tickets(
            [{'provider': 'kkday', 'id': kk0['id'], 'url': f'https://www.kkday.com/en/product/{kk0["id"]}',
              'name': 'JOLIJO entry with free-flow drinks', 'area': 'Susukino, Sapporo',
              'note': kc or ''}],
            'en_sapporo/jolijo', 'Book ahead', 'Book on KKday before you go; the two show times are sold separately.',
            "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

        vo = J.get('voices') or {}
        voice = ''
        if vo.get('none'):
            x = t('voices_none', vo['none'])
            if x:
                voice = f'<h2>What visitors say</h2><p>{e(x)}</p><p class="disc">Last checked {vo.get("checked", "")}.</p>'

        un = ''.join(f'<li><b>{e(x[0])}:</b> {e(x[1])}</li>' for x in (t('un/' + u['what'], u) for u in J['unverified']) if x)
        addr = t('addr', J['addr'])

        def more(zhs):
            lab = dict(_EN_NAV)
            lab.update({u: tt for g, u, tt in EN_HUB})
            cards = ''.join(f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{e(lab[EN_PAGES[z]])}</b></a>'
                            for z in zhs if z in EN_PAGES and EN_PAGES[z] in lab and z != '/sapporo/jolijo/')
            return f'<h2>More nights out</h2><div class="cities">{cards}</div>' if cards else ''

        faq = [
            ('How much is JOLIJO per person?',
             f'The official price list has table seats at {y(J["table"][0]["p"])} for 60 minutes, {y(t90["p"])} for 90 minutes and '
             f'{y(J["table"][-1]["p"])} for 120 minutes, with free-flow drinks, but a {J["sc"]}% service charge is added to every item. '
             f'With it, 90 minutes comes to {y(t90["p"] * sc)}. Drinks for the women are extra.'),
            ('What time are the JOLIJO shows?',
             f'The official site says two shows a day, at {shows[0]} and {shows[1]}; open {hours}' + (f', {closed_s}' if closed_s else '') + '. '
             'With a KKday ticket you need to arrive 15 minutes before the show.'),
            ('Is JOLIJO cheaper on KKday?',
             "Check KKday for its price; this page doesn't list it. One thing you can compare is overtime: KKday says "
             f'{y(kk0["overtime"])} per 30 minutes, which is exactly the official table-seat extension of {y(ext_t)} plus the {J["sc"]}% service charge, '
             "so KKday's prices include the service charge. The difference is that KKday lets you book ahead"
             + (f' ({kc[0].lower() + kc[1:]}).' if kc else '.')),
            ('What is the minimum age?',
             "The official site doesn't say. The KKday product page says no one under 20 can book or enter."),
        ]
        if closed:
            faq.append((f'Is JOLIJO open on {closed}?', f"No. The official site says it's closed on {closed}."))
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                         'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
                        ensure_ascii=False)

        for x in todo:
            _en_todo.append(x)
        write('en/sapporo/jolijo/index.html',
          en_head('JOLIJO Susukino, Sapporo: What You Really Pay with the 20% Service Charge, Show Times and KKday',
                  f'SHOW MUSEUM JOLIJO (ショーミュージアム ジョリージョ) in Susukino, Sapporo, with two shows daily at {shows[0]} and {shows[1]}. '
                  f'A {J["sc"]}% service charge goes on top of the official price list, so this page works out what you actually pay; '
                  'how KKday compares, Sunday closing, overtime and the age limit.',
                  '/sapporo/jolijo/', '<script type="application/ld+json">' + ld + '</script>')
          + en_topnav('/sapporo/jolijo/')
          + lang_toggle('/sapporo/jolijo/', 'en')
          + '<h1>JOLIJO in Susukino, Sapporo: what to know before you go</h1>'
          + f'<p class="lede">SHOW MUSEUM JOLIJO (<span lang="ja">{e(J["name_ja"])}</span>) is in the basement of a building in Susukino. '
            'The official site describes a big underground space with a large LED screen, sound and lighting, with two girls\' dance shows a day; '
            "the rest of the time it's a place to drink and chat.</p>"
          + '<div class="today">'
            f'<div class="tday">Official price list, checked {J["checked"]}</div>'
            f'<div class="tans">Add <b>{J["sc"]}%</b> service charge to the list prices: a 90-minute table seat comes to <b>{y(t90["p"] * sc)}</b></div>'
            f'<div class="tsub">Two shows daily at {shows[0]} and {shows[1]}, open {hours}' + (f', <b>{closed_s}</b>' if closed_s else '')
            + '. Drinks you buy for the women are extra.</div></div>'
          + show
          + "<h2>Official price list: what you pay with the service charge</h2>"
          + f'<div class="tw"><table><tr><th>Plan</th><th>Price list</th><th>With {J["sc"]}% service charge</th></tr>' + rows + '</table></div>'
          + '<p class="disc">' + (f'{e(pn)} ' if pn else '') + (f'{e(tn)} ' if tn else '')
          + 'The total column only adds the service charge, no extra tax.</p>'
          + (f'<h3>Other plans and offers</h3><div class="tldr"><ul>{plans}</ul></div>' if plans else '')
          + '<h2>KKday or walk in?</h2>'
          + '<div class="tldr"><ul>'
            f'<li><b>Prices are about the same.</b> KKday lists overtime at {y(kk0["overtime"])} per 30 minutes, which is exactly the official '
            f"{y(ext_t)} table-seat extension plus the {J['sc']}% service charge, so KKday's price includes the service charge. "
            "Check KKday for the price; this page doesn't list it.</li>"
            '<li><b>You can book ahead and cancel.</b> ' + (f'{e(kc)}. ' if kc else '')
            + 'The official site has no online booking, only phone, email and a contact form.</li>'
            "<li><b>You only choose the show.</b> KKday's two plans are the two show times" + (f', with {e(ks)}' if ks else '')
            + ", but it doesn't say which plan is which. For a sofa seat or just 60 minutes, ask at the venue.</li>"
            '</ul></div>'
          + '<div class="tw narrow"><table><tr><th>KKday plan</th><th>Arrive by</th><th>Show starts</th></tr>' + kk_plans + '</table></div>'
          + ad
          + ('<h2>Rules at the venue</h2>'
             "<p class=\"lede\">The official site doesn't list any rules; these are from the KKday product page.</p>"
             + '<div class="tldr"><ul>' + ''.join(f'<li>{e(r)}.</li>' for r in kr) + '</ul></div>' if kr else '')
          + voice
          + '<h2>Address and hours</h2><div class="tldr"><ul>'
            '<li><b>Address.</b> ' + (f'{e(addr)}. ' if addr else '')
            + f'In Japanese, to show a taxi driver: <span lang="ja">{e(J["addr"])}</span>. '
            f'<a href="https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(J["map_q"], safe="")}" '
            'target="_blank" rel="nofollow noopener">📍 Open in Google Maps</a></li>'
            f'<li><b>Hours.</b> {hours}' + (f', {closed_s}' if closed_s else '') + '.</li>'
            f'<li><b>Phone.</b> {tel} ({tel_intl} from outside Japan); email {e(J["mail"])}</li>'
            '</ul></div>'
          + f'<p class="lede">Official: <a href="{J["site"]}" rel="nofollow noopener" target="_blank" lang="ja">homepage</a>'
            f' · <a href="{J["system"]}" rel="nofollow noopener" target="_blank" lang="ja">price list</a> (in Japanese)'
            f' · <a href="{J["instagram"]}" rel="nofollow noopener" target="_blank">Instagram</a></p>'
          + _en_venue_stay('sapporo/jolijo')
          + (f"<h2>What we couldn't confirm</h2><div class=\"tldr\"><ul>{un}</ul></div>" if un else '')
          + faq_visible(faq, 'FAQ')
          + more(['/sapporo/nightlife/', '/sapporo/snow-festival/', '/sapporo/observation-decks/', '/tokyo/63angel/'])
          + f'<p class="disc">Based on the JOLIJO official site and the KKday product page, checked {J["checked"]}. '
            'Prices, show times and rules can change at any time, so check the official site before you go. '
            'This page is an independent summary of public information and has no connection with the venue.</p>'
          + en_foot(True))
        pages.append(('/en/sapporo/jolijo/', 0.6))

    _ejl_main()
