# page: /japan-maid-cafe/ | Maid cafes: entry fees, photo rules and etiquette | Shows and entertainment
# 女僕咖啡廳英文版。資料同 maid-cafe.json；英文翻譯放在這個檔，以中文的店名／項目名稱對應。
# _EMC_OF 是翻譯當時 maid-cafe.json（不含 checked、kkday）加上中文 FAQ 的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _EMC_OF 換成建置印出的新雜湊。
# KKday 版位：中文頁本來就有 Maidreamin 的一杯飲品套餐，英文頁改連 kkday.com/en/，英文名稱放在 _EMC_KK。
if 'MC' in globals():
    _EMC_OF = '0a568283'

    def _emc_lk(u, t):
        # 店家官網多半是日文；at-home cafe 的 /tw/ 是繁中版
        if '/tw/' in u:
            lang, note = 'zh', ' (in Chinese)'
        else:
            lang, note = 'ja', ' (in Japanese)'
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    # 店名 → 英文欄位；pts：中文項目名稱 → (英文名稱, 英文內文, src_t, src2_t)
    _EMC_SHOP = {
     'at-home cafe': {
        'area': 'Akihabara (several branches, including the main one), Nipponbashi in Osaka, Osu in Nagoya',
        'fee': '¥850', 'time': '1 hour', 'photo': 'Yes, but not the maids or other customers',
        'pts': {
         '收費方式': ('How charging works',
            'An entry fee plus one drink or one set, for one hour; prices include tax. Entry is ¥850 for adults, ¥600 for those aged 60 and over '
            'and university students, ¥400 for junior and senior high school students, and free for children of elementary school age and younger. '
            "You can't extend, but when it's quiet you can 'loop': start a new hour, paying the entry fee again.",
            'Official price list', None),
         '套餐': ('Sets',
            'DRINK SET ¥1,750 (a drink, an instant photo with a maid, and a frame), DESSERT SET ¥2,700, FOOD SET ¥2,900, FULL SET ¥3,930; '
            'switching the drink to alcohol is ¥200 extra. The Japanese site and the international site list different set prices; '
            'the price in the shop is what counts.',
            'Official price list', None),
         '拍照': ('Photos',
            'You can take photos with your own phone, but not of the maids or other customers, and no video or audio recording. '
            'An instant photo with a maid (cheki, チェキ) is ¥900 for the regular size and ¥1,100 for the large size; '
            'no selfies and no physical contact while it is taken.',
            'Official FAQ', None),
         '要不要預約': ('Booking',
            'Normally you queue on the spot. The three Akihabara branches sell prepaid priority-entry tickets online '
            '(a food set is included, no refunds, not valid on cosplay days or at events); at the other branches you can only queue.',
            'Official ticket page', None),
         '付款與語言': ('Payment and language',
            'Accepts VISA, Mastercard, JCB, AMEX and UnionPay, plus PayPay, Alipay and WeChat Pay. Maids take English lessons when they join, '
            'and the official international site has a Traditional Chinese version. Open 11:00 to 22:00 on weekdays and 10:00 to 22:00 on weekends and holidays.',
            'Official FAQ', 'Official site in Traditional Chinese'),
        }},
     'Maidreamin': {
        'area': 'Akihabara, Shinjuku, Shibuya, Ikebukuro, Osaka, Nagoya, Sapporo, Fukuoka and more',
        'fee': '¥880', 'time': 'Charged every hour', 'photo': 'Yes, but not the maids, staff or other customers',
        'pts': {
         '收費方式': ('How charging works',
            "Every hour you pay an 'entry to the kingdom' fee (nyukoku-ryo, 入国料) plus food and drinks, tax included. "
            'The fee is ¥880 for adults, ¥440 for those aged 60 and over, ¥660 for university and vocational school students, '
            '¥550 for junior and senior high school students, ¥330 for elementary school children, and free for younger children; '
            'student rates need a student ID. The official site puts the budget at about ¥1,650 to ¥5,000 per person.',
            'Official prices', None),
         '晚上和長假': ('Late nights and holidays',
            "If you go in after 22:00 it's the 'last entry' (rasuto nyukoku, ラスト入国) at ¥2,600 with one drink. "
            'During Golden Week, Obon and the New Year holidays the fee may change. The official site says there are no tips or service charges.',
            'Official FAQ', None),
         '拍照': ('Photos',
            "Photos and video are fine as long as they don't show the maids, kitchen staff or other customers. "
            "An instant photo (cheki) is ¥900, and the large 'deka-cheki' (デカチェキ) is ¥1,150.",
            'Official FAQ', 'Official entertainment price list'),
         '規矩': ('Rules',
            "Don't touch the maids (not even a handshake). Maids won't sit next to you or pour drinks, gifts can't be handed to a maid directly, "
            "and as a rule you can't change seats. The whole shop is non-smoking, e-cigarettes included.",
            'Official FAQ', None),
         '預約、付款與語言': ('Booking, payment and language',
            'You can walk in, and every branch can be booked on the official site. Accepts VISA, Mastercard, JCB, AMEX, Diners, Discover and UnionPay, '
            'plus PayPay, WeChat Pay and Alipay. The official site says English is OK for overseas guests, and the international site has a '
            'Traditional Chinese version. Children up to 6th grade of elementary school get free ice cream.',
            'Official FAQ', None),
        }},
     'CURE MAID CAFÉ': {
        'area': 'Akihabara',
        'fee': 'Not stated officially', 'time': '90 minutes when busy', 'photo': 'Yes, but not other customers or staff; no video',
        'pts': {
         '日本第一家女僕咖啡廳': ("Japan's first maid cafe",
            "Opened in 2001, it calls itself Japan's first maid cafe. It describes itself as a 'healing space', the staff wear classic maid uniforms, "
            'and it is a tea shop certified by the Japan Tea Association. The official site mentions nothing like magic spells or similar interaction.',
            'Official site', None),
         '收費與時間': ('Prices and time',
            'The official site lists no entry fee or seat charge. The original black tea is ¥770 (tax included); '
            "there's a 90-minute limit when busy. Open 11:00 to 20:00.",
            'Official menu', 'Numbered ticket notice'),
         '排隊與預約': ('Queueing and booking',
            "You can walk in. When it's busy they hand out numbered tickets through 'matoca'; you can only take a number online near the building "
            "the cafe is in, up to 4 people per ticket. Reservations are only for holders of a valid 'supporter card' (サポーターカード).",
            'Official booking info', None),
         '拍照與付款': ('Photos and payment',
            'You can take photos and post them on social media, but keep other customers and staff out of them, and no video. '
            'Accepts cards, transit IC cards, PayPay, Alipay and WeChat Pay. Non-smoking at all times.',
            'Official in-store info', None),
        }},
     'Cafe Mai:lish': {
        'area': 'Akihabara (Suehirocho Station)',
        'fee': 'No table charge', 'time': 'One order per 90 minutes', 'photo': 'Only the food you order',
        'pts': {
         '收費與時間': ('Prices and time',
            "One order per 90 minutes and no table charge; when it's busy you give up your seat after 90 minutes. "
            'Menu prices are shown as images; the price in the shop is what counts.',
            'Official site', None),
         '拍照': ('Photos',
            'No photos, video or audio of the interior or the staff. You can photograph the food you ordered; tell the staff first.',
            'Official site', None),
         '預約': ('Booking',
            'Phone bookings: Mondays, Tuesdays and Thursdays 14:00 to 20:00, and Fridays 12:00 to 20:00. Closed on Wednesdays. '
            "No bookings on weekends, holidays or during events, and if you're more than 15 minutes late the booking is cancelled.",
            'Official booking info', None),
        }},
     'CCOちゃ': {
        'area': 'Nipponbashi, Osaka',
        'fee': '¥500 per day (plus tax)', 'time': 'One order per hour', 'photo': 'Food only',
        'pts': {
         '收費方式': ('How charging works',
            'Entry is ¥500 for the whole day, and you can go in and out that day. One order per hour. Menu prices exclude tax '
            '(for example, omelette rice with a drawing on it is ¥1,500), and consumption tax is added when you pay.',
            'Official visitor guide', None),
         '拍照': ('Photos',
            'Inside, you can only photograph food and drink; tell a maid before you do. An instant photo (cheki) is ¥1,000 (plus tax), '
            'with no contact while it is taken.',
            'Official menu', None),
         '預約與公休': ('Booking and closing days',
            'You can book except on event days; if you book, each person must order 2 items per hour. '
            'Closed on the 2nd and 4th Tuesday of each month.',
            'Official notes', 'Official access page'),
        }},
    }
    _EMC_LIST = {
     # rules
     '不能碰女僕': ("Don't touch the maids",
        "The official sites of at-home cafe, Maidreamin and CCOちゃ all say you can't touch the maids. At Maidreamin that includes handshakes, "
        "and there's no contact during instant photos either.", 'at-home cafe FAQ', None),
     '不能拍女僕': ("Don't photograph the maids",
        'Rules for your own phone vary by shop, but none let you photograph the maids themselves, and some only allow photos of food. '
        'If you want a photo with a maid, buy an instant photo (cheki, チェキ).', 'Maidreamin FAQ', None),
     '不能問個資、不能在店外等': ('No personal questions, no waiting outside',
        "at-home cafe and CCOちゃ both say don't ask for a maid's real name or contact details, and don't wait for maids outside or follow them to talk. "
        'at-home cafe says breaking this may get you thrown out on the spot and banned for good.', 'at-home cafe FAQ', 'CCOちゃ notes'),
     '時間到要再付一次': ('Pay again when time is up',
        'Most shops work in units of 1 hour or 90 minutes; to stay longer you pay the entry fee and order again.', 'Maidreamin prices', None),
     # touting
     '秋葉原是拉客重點取締區': ('Akihabara is a priority area against touting',
        'A Chiyoda City ordinance bans touting in public places in the ward, and in July 2020 the ward made Sotokanda (Akihabara) a '
        "'priority area for preventing touting' (客引き行為等防止重点地区). A 2021 ward press release said shops breaking the adult entertainment law "
        'were mixed in among legitimate shops, and that more touts were wearing revealing outfits.',
        'Chiyoda City press release', '2021 press release'),
     '警視廳：不要跟拉客走': ("Tokyo police: don't follow touts",
        'The Tokyo Metropolitan Police Department warns overseas visitors that touts take people to partner bars, then charge huge bills '
        "or run up their cards while they're drunk. Never follow them.", 'Tokyo police warning', None),
     '店家自己說不拉客': ("The shops say they don't tout",
        "at-home cafe says on its official site that it doesn't tout and has no hidden charges; Maidreamin says its prices are transparent, "
        'with no tips or service charges. Look up the address of the shop you want on its official site and walk there yourself.',
        'at-home cafe FAQ', 'Maidreamin first visit'),
    }
    # KKday 商品 id → (英文名稱, 英文地區)；名稱依 KKday 英文站標題改寫
    _EMC_KK = {
     556973: ('Maidreamin Akihabara: one-drink plan', 'Akihabara, Tokyo'),
     556584: ('Maidreamin Shinjuku: one-drink plan', 'Shinjuku, Tokyo'),
     530711: ('Maidreamin Osaka: one-drink plan', 'Nipponbashi, Osaka'),
    }

    _emc_src = {k: v for k, v in MC.items() if k not in ('checked', 'kkday')}
    _emc_h = hashlib.sha1(json.dumps([_emc_src, _mc_faq], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _emc_h != _EMC_OF:
        _en_todo.append(f'女僕咖啡：maid-cafe.json 或中文 FAQ 改過（新雜湊 {_emc_h}），對照英文更新後改 _EMC_OF')

    def _emc_item(e, x):
        w = ''
        if x.get('src'):
            w = _emc_lk(x['src'], e[2] or 'Source') + (' · ' + _emc_lk(x['src2'], e[3] or 'Source 2') if x.get('src2') else '')
            w = f'<div class="xw">{w}</div>'
        return (f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                f'<div class="xt">{html.escape(e[1])}</div>{w}</li>')

    def _emc_list(xs, d, where):
        out = []
        for x in xs:
            e = d.get(x['name'])
            if not e:
                _en_todo.append(f'女僕咖啡：{where}「{x["name"]}」沒有英文')
                continue
            out.append(_emc_item(e, x))
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    _emc_shops = []
    for s in MC['shops']:
        if s['name'] not in _EMC_SHOP:
            _en_todo.append(f'女僕咖啡：店「{s["name"]}」沒有英文')
            continue
        _emc_shops.append((s, _EMC_SHOP[s['name']]))
    _emc_feej = ', '.join(f'{s["name"]} {e["fee"] if e["fee"][:1] == "¥" else e["fee"][:1].lower() + e["fee"][1:]}'
                          for s, e in _emc_shops if s['fee_t'] != '官方沒寫')

    _emc_kk = []
    for it in MC.get('kkday') or []:
        e = _EMC_KK.get(it['id'])
        if not e:
            _en_todo.append(f'女僕咖啡：KKday 商品 {it["id"]} 沒有英文名稱')
            continue
        _emc_kk.append({'provider': 'kkday', 'id': it['id'], 'url': f'https://www.kkday.com/en/product/{it["id"]}',
                        'name': e[0], 'area': e[1], 'note': ''})

    _emc_tbl = ('<div class="tw"><table><thead><tr><th>Cafe</th><th>Where</th><th>Entry fee (adult)</th><th>Time</th><th>Your own photos</th></tr></thead><tbody>'
                + ''.join(f'<tr><td>{html.escape(s["name"])}<br><small>{html.escape(s["ja"])}</small></td><td>{html.escape(e["area"])}</td>'
                          f'<td>{html.escape(e["fee"])}</td><td>{html.escape(e["time"])}</td><td>{html.escape(e["photo"])}</td></tr>'
                          for s, e in _emc_shops)
                + '</tbody></table></div>')

    _emc_faq = [
        ('How much does a maid cafe cost?',
         'Most charge an entry fee plus at least one order per person, in units of 1 hour or 90 minutes. '
         f'Adult entry fees on the official sites: {_emc_feej}. Maidreamin puts the budget at about ¥1,650 to ¥5,000 per person; '
         "at at-home cafe the cheapest drink set (with an instant photo) is ¥1,750 plus entry."),
        ('Can I take photos in a maid cafe?',
         "It depends on the shop, but none let you photograph the maids or other customers. At at-home cafe and Maidreamin you can photograph "
         'yourself and your food; at Cafe Mai:lish and CCOちゃ only the food. For a photo with a maid you buy an instant photo (cheki, チェキ), '
         'about ¥900 to ¥1,000.'),
        ('Do I need to speak Japanese?',
         "at-home cafe maids take English lessons when they join, and its international site has a Traditional Chinese version; "
         "Maidreamin's site says English is OK for overseas guests. The official sites of CURE MAID CAFÉ, Cafe Mai:lish and CCOちゃ don't mention other languages."),
        ('Do I need to book?',
         'Most shops take walk-ins, with queues at busy times. Maidreamin can be booked on its official site; the three Akihabara branches of '
         'at-home cafe sell prepaid priority-entry tickets online; Cafe Mai:lish takes phone bookings on weekdays only.'),
        ('Can I bring children?',
         'Entry is free for children of elementary school age and younger at at-home cafe, and for children not yet in elementary school at Maidreamin, '
         'which also gives elementary school children free ice cream. Both official sites say families are welcome.'),
        ('Should I follow the maids handing out flyers in Akihabara?',
         'Chiyoda City has made Sotokanda, where Akihabara is, a priority area against touting, and the Tokyo police warn visitors not to follow touts. '
         "If you want to go to a particular shop, it's safer to look up its address on the official site and walk there yourself."),
    ]
    _emc_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _emc_faq]},
                         ensure_ascii=False)
    write('en/japan-maid-cafe/index.html',
      en_head(f'Maid Cafes in Japan: Entry Fees, Photo Rules and Etiquette at {len(_emc_shops)} Cafes in Akihabara and Osaka',
              'A first-timer\'s guide to Japanese maid cafes: entry fees and time limits at at-home cafe, Maidreamin, CURE MAID CAFÉ and others, '
              'photo and instant-photo rules, no touching, booking, languages, and what to know about touts in Akihabara. All from official sites.',
              '/japan-maid-cafe/', '<script type="application/ld+json">' + _emc_ld + '</script>')
      + en_topnav('/japan-maid-cafe/')
      + '<h1>Maid cafes in Japan: prices, photos and house rules</h1>'
      + '<p class="lede">At a maid cafe (meido kafe, メイドカフェ) the staff dress as maids and greet customers as \'master\' or \'young lady\'. '
        "When they bring your food they chant a 'moe moe kyun' (萌え萌えキュン) spell with you and draw on your omelette rice in ketchup. "
        "Charging works differently from an ordinary cafe: there's an entry fee and a time limit, and the photo rules are strict. "
        f'Below are the prices and rules from the official sites of {len(_emc_shops)} cafes, checked on {MC["checked"]}.</p>'
      + '<div class="today"><div class="tday">Know this first</div><div class="tans">Entry is charged separately, and everyone orders at least one item</div>'
        f'<div class="tsub">Adult entry fees on the official sites: {html.escape(_emc_feej)}. Most shops work in units of 1 hour or 90 minutes, '
        'and to stay on you pay again. A photo with a maid is an extra purchase.</div></div>'
      + '<div class="tldr"><ul>'
        "<li><b>Don't photograph the maids.</b> With your own phone you can only photograph yourself and your food, and some shops allow food only.</li>"
        "<li><b>No touching, no personal questions.</b> Not even a handshake, and don't wait for maids outside.</li>"
        "<li><b>Don't follow touts on the street.</b> Look up the official address and go there yourself.</li>"
        '</ul></div>'
      + f'<h2>{len(_emc_shops)} cafes compared</h2>' + _emc_tbl
      + "<p class=\"disc\">'Not stated officially' means we couldn't find it on the official site, not that there's no charge. "
        'The price in the shop is what counts.</p>'
      + ''.join(f'<h2>{html.escape(s["name"])} ({html.escape(s["ja"])})</h2><p>{html.escape(e["area"])}</p>'
                + _emc_list(s['points'], e['pts'], s['name']) for s, e in _emc_shops)
      + '<h2>Rules at every cafe</h2>' + _emc_list(MC['rules'], _EMC_LIST, '規矩')
      + '<h2>Touts on the street</h2>' + _emc_list(MC['touting'], _EMC_LIST, '拉客')
      + adbox_tickets(_emc_kk, 'en_maidcafe', 'Maid cafe experience', 'Maidreamin one-drink plans',
                      "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)
      + faq_visible(_emc_faq, 'FAQ')
      + f'<p class="disc">Each shop\'s rules on its official site and in the shop are what count. Checked on {MC["checked"]}.</p>'
      + en_foot(bool(_emc_kk)))
    pages.append(('/en/japan-maid-cafe/', 0.6))
