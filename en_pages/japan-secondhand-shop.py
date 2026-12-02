# page: /japan-secondhand-shop/ | Secondhand shops: tax-free, fees, warranties and where to find them | Shopping
# 日本二手店英文版。資料同 secondhand.json；英文翻譯放在這個檔，以店的 key、中文項目名稱 k、中文店名對應。
# _ESH_OF 是翻譯當時 secondhand.json（不含 checked、_說明）加上中文 FAQ 的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _ESH_OF 換成建置印出的新雜湊。
# 英文頁拿掉的：「台灣有沒有」那一欄與各店的「台灣」項目（_ESH 值為 None 的是刻意不放）、連到只有中文的 Dyson 頁與點數頁。
# 電壓那段改寫成不限台灣：日本 100V，回國前看自己國家的電壓。
if 'SHD' in globals():
    _ESH_OF = 'd8e6572f'

    def _esh_lk(u, t):
        if u.endswith('-en.html') or '/inbound/' in u:
            lang, note = 'en', ''
        else:
            lang, note = 'ja', ' (in Japanese)'
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    _ESH_ST = {'yes': '', 'no': '', 'unstated': '<b>Not stated officially: </b>'}
    _ESH_AREA = {'秋葉原': 'Akihabara', '上野': 'Ueno', '銀座': 'Ginza', '新宿': 'Shinjuku', '池袋': 'Ikebukuro', '難波': 'Namba',
                 '心齋橋': 'Shinsaibashi', '吉祥寺': 'Kichijoji', '下北澤': 'Shimokitazawa', '名古屋大須': 'Osu, Nagoya',
                 '中野': 'Nakano', '澀谷': 'Shibuya', '梅田': 'Umeda'}
    # 店 key → 英文欄位；items：中文項目名稱 → (英文名稱, 英文內文)，None 是刻意不放；stores：中文店名 → (英文店名, 地址, 營業時間)
    _ESH_SHOP = {
     'hardoff': {
        'name': 'HARD OFF group',
        'kind': 'Used electronics, musical instruments, cameras and audio (HARD OFF), toys and models (Hobby OFF), clothing (MODE OFF)',
        'tbl': {'tax': 'Only the Hobby OFF Akihabara store page shows tax-free', 'fee': 'Not stated officially', 'ic': 'Not stated officially',
                'ship': 'Not stated for stores; official eBay shop'},
        'items': {
         '免稅': ('Tax-free',
            "Among the official store pages, only Hobby OFF Akihabara is marked 'TAX FREE Shop'. The group site has no tax-free page, and says nothing "
            "about how refunds work under the system that started on November 1 or what fee is charged. Other stores not saying so doesn't mean they "
            "can't do it; ask at the till before you pay."),
         '保固': ('Warranty',
            "You get a used-goods warranty certificate when you buy: 1 month, 3 months, 6 months or 1 year depending on the item, or a refund within 10 days. "
            "Items labelled 'junk' (ジャンク: broken or not tested) have no warranty. For warranty repairs, bring the receipt back to the store you bought from."),
         '退貨': ('Returns', 'Returns or exchanges for your own reasons are not accepted.'),
         '付款': ('Payment',
            "Neither the official site nor the store pages say which credit cards, mobile payments or transit IC cards the stores accept. The official "
            "online shop (オフモール) says it doesn't accept credit cards issued outside Japan."),
         '寄國外': ('Shipping abroad',
            "The site doesn't say whether stores can ship abroad. Separately, HARD OFF runs an official eBay shop, 'HARD OFF JAPAN', selling to overseas "
            'buyers, starting with used guitars.'),
         '會員 App': ('Member app',
            'The official app lets you sign up with an Apple ID, Google account or email address; SMS verification is optional. Points can only be used '
            'at HARD OFF group stores in Japan, not at BOOKOFF.'),
         '台灣': None,
        },
        'stores': {
         'HARD OFF 秋葉原 1 號店': ('HARD OFF Akihabara No. 1', '3-11-2 Sotokanda, Chiyoda City', '11:00 to 20:00, open every day'),
         'Hobby OFF 秋葉原店': ('Hobby OFF Akihabara', '3-8-1 Sotokanda, Chiyoda City', '11:00 to 20:00, open every day, marked TAX FREE'),
         'HARD OFF 上野御徒町店': ('HARD OFF Ueno Okachimachi', '4-6-6 Ueno, Taito City',
            '11:00 to 20:00, open every day (the official Chinese page gives different hours; go by the Japanese store page)'),
         'MODE OFF 上野御徒町店': ('MODE OFF Ueno Okachimachi', '4-2-3 Ueno, Taito City', '10:00 to 21:00, open every day'),
        },
        'note': "HARD OFF group stores in Osaka Prefecture are all in the suburbs (Taisho, Higashiyodogawa, Sakai, Kadoma and so on); there are none "
                'around Nipponbashi, Namba, Shinsaibashi or Umeda.',
     },
     '2ndstreet': {
        'name': '2nd STREET',
        'kind': 'Clothing, designer bags, electronics, phones, furniture, homeware, instruments, toys, sports and outdoor gear',
        'tbl': {'tax': 'Some stores (searchable on the official site), on the new system', 'fee': 'Charged, rate not stated',
                'ic': 'Not stated officially', 'ship': 'Not stated officially'},
        'items': {
         '免稅': ('Tax-free',
            'Some stores are tax-free, and the official site has a search for them. They have moved to the system that started on November 1: you pay '
            'the price including tax, register a refund account with the QR code on your receipt, and get the refund only after customs checks the '
            'goods when you leave Japan within 90 days, before you check in your luggage. You must have entered Japan less than 6 months ago, spend '
            "¥5,000 or more before tax at one store on one day, and do it yourself with your passport (no proxies, no copies, no ID cards)."),
         '手續費': ('Refund fee',
            "The official site says a fee is charged and you get the consumption tax minus the fee, but it doesn't give the rate; refunds may be handled "
            'by a third party the store appoints.'),
         '不能用的': ("What isn't accepted",
            "The official site says it doesn't accept 'tax-free cards' (免税カード) or Visit Japan Web. If customs doesn't approve and you get no refund, "
            "the store won't take the goods back for that reason."),
         '付款、退貨、寄國外': ('Payment, returns, shipping abroad',
            "The official help pages don't cover payment methods in stores, returns, or whether stores can ship abroad."),
         '台灣': None,
        },
        'stores': {
         '2nd STREET GINZA': ('2nd STREET GINZA', 'Marronnier Gate Ginza 3, 3F and 4F, 2-3-12 Ginza, Chuo City',
            '11:00 to 21:00; the flagship for used designer goods, and the press release says staff who speak English and Chinese are on hand'),
        },
        'note': "The company's press releases say there are 4 stores around Shimokitazawa and 6 around Shinsaibashi; use the store search on the "
                'official site to find them.',
     },
     'bookoff': {
        'name': 'BOOKOFF',
        'kind': 'Books, manga, CDs and DVDs, games, models, trading cards; BOOKOFF PLUS and larger stores also sell clothing and designer goods',
        'tbl': {'tax': "Some stores; the tax-free page doesn't mention the new system", 'fee': 'Charged, rate not stated, may vary by store',
                'ic': 'Accepted at some stores', 'ship': 'Online shop ships within Japan only'},
        'items': {
         '免稅': ('Tax-free',
            "The official English tax-free page says BOOKOFF stores in Japan offer tax-free shopping to overseas visitors, with a search by region; of "
            "222 stores in Tokyo, Osaka, Kyoto, Hokkaido, Fukuoka and Okinawa, 133 store pages are marked TaxFree. The conditions given are entry to Japan "
            'within 6 months, ¥5,000 or more before tax, and showing your passport; snacks, drinks, alcohol and gold bars are excluded. The page has no '
            "date and doesn't mention the November 1 system, so it may be out of date."),
         '手續費': ('Refund fee', "The tax-free page says a fee is charged and may differ by store, but doesn't give the rate."),
         '付款': ('Payment',
            'Credit cards: VISA, Mastercard, JCB, AMEX, Diners, Discover. QR code payments such as PayPay, Rakuten Pay, d払い, Alipay and WeChat Pay. '
            "Transit IC cards such as Suica, PASMO and ICOCA (you can't top them up in store). The site notes that for now only some stores accept these."),
         '退貨': ('Returns',
            "Items without defects generally can't be returned, and returns or exchanges are only at the store you bought from; defective games can be "
            "exchanged or refunded with the receipt. You can't listen to CDs or watch DVDs before buying."),
         '寄國外': ('Shipping abroad',
            "The official online shop ships within Japan only. Stores generally don't arrange shipping, though some do; ask the store."),
         '會員': ('Membership',
            "The plastic member card needs no name or address and is issued on the spot. In the app you can collect points as a temporary member for "
            "90 days, but you need to register fully to get coupons."),
        },
        'stores': {
         'BOOKOFF 秋葉原站前店': ('BOOKOFF Akihabara Ekimae', '1-6-4 Kanda Sakumacho, Chiyoda City', '10:00 to 22:00'),
         'BOOKOFF PLUS 新宿站西口店': ('BOOKOFF PLUS Shinjuku Station West Exit', '110 Building 3F to 6F, 1-10-2 Nishi-Shinjuku, Shinjuku City', '10:00 to 22:00'),
         'BOOKOFF 池袋太陽城 60 通店': ('BOOKOFF Ikebukuro Sunshine 60 Dori', '1-22-10 Higashi-Ikebukuro, Toshima City', '10:00 to 22:00'),
         'BOOKOFF PLUS 上野廣小路店': ('BOOKOFF PLUS Ueno Hirokoji', '4-4-4 Ueno, Taito City', '10:00 to 22:00'),
         'BOOKOFF PLUS 難波戎橋店': ('BOOKOFF PLUS Namba Ebisubashi', '1-5-16 Namba, Chuo Ward, Osaka',
            '2F (books, games, models, cards) 10:00 to 22:00; 3F (clothing, designer goods) 10:00 to 21:00'),
         'BOOKOFF 大阪心齋橋店': ('BOOKOFF Osaka Shinsaibashi', '3-6-21 Minamisenba, Chuo Ward, Osaka', '10:00 to 22:00'),
        },
        'note': 'All six stores above are on the official tax-free store list.',
     },
     'treasure': {
        'name': 'Treasure Factory (Trefac)',
        'kind': 'General secondhand (electronics, furniture, homeware); Trefac Style focuses on clothing',
        'tbl': {'tax': "Some store pages show tax-free; the new system isn't mentioned", 'fee': 'Not stated officially',
                'ic': 'Accepted (up to ¥20,000 per payment)', 'ship': "Online shop doesn't ship abroad"},
        'items': {
         '免稅': ('Tax-free',
            "Some store pages are marked 'TAX FREE SHOP', for example Trefac Style Kichijoji and Shimokitazawa. There's no full list of stores, and "
            "nothing on how refunds work under the November 1 system or what fee is charged."),
         '付款': ('Payment',
            'Credit cards: VISA, Mastercard, JCB, AMEX, Diners, DISCOVER, UnionPay. QR code payments such as PayPay, Rakuten Pay, d払い, WeChat Pay and '
            "ALIPAY. Transit IC cards such as Suica, PASMO and ICOCA. E-money and transit cards are capped at ¥20,000 per payment, and PiTaPa isn't accepted."),
         '保固': ('Warranty',
            "Electronics have a standard 6-month warranty, 12 months if the shelf label says '1-year warranty', and 1 week for electronics under ¥1,000 "
            "before tax. The site doesn't say how returns work for anything other than electronics."),
         '寄國外': ('Shipping abroad',
            "The official online shop says it doesn't ship outside Japan, and orders with an overseas address are cancelled."),
         '台灣': None,
        },
        'stores': {
         'Trefac Style 吉祥寺店': ('Trefac Style Kichijoji', '2-16-3 Kichijoji Minamicho, Musashino City', '10:00 to 21:00, open every day, marked tax-free'),
         'Trefac Style 下北澤店': ('Trefac Style Shimokitazawa', '1F, 2-3-9 Kitazawa, Setagaya City',
            '10:00 to 21:00, open every day, marked tax-free; there is also a Shimokitazawa East Exit store nearby'),
        },
     },
     'komehyo': {
        'name': 'KOMEHYO',
        'kind': 'Designer bags, watches, jewellery and designer clothing (new and used)',
        'tbl': {'tax': "All KOMEHYO stores except two sub-brands; the new system isn't mentioned", 'fee': 'Not stated officially',
                'ic': 'Not listed on store pages', 'ship': 'Online shop ships within Japan only; abroad via a proxy service'},
        'items': {
         '免稅': ('Tax-free',
            "The official site says every KOMEHYO store in Japan offers tax-free shopping, except LINK SMILE and USED MARKET, and that some items aren't "
            "eligible. It doesn't describe the refund steps or fees under the November 1 system."),
         '中文': ('Chinese support', 'There is an enquiry line in Chinese, 10:30 to 18:00.'),
         '付款': ('Payment',
            'The Shinjuku store page lists Visa, Mastercard, JCB, AMEX, Diners, Discover, UnionPay, Apple Pay, Google Pay, Alipay, WeChat Pay, PayPay, '
            "Rakuten Pay and others, but no transit IC cards; the lists differ somewhat between stores."),
         '退貨': ('Returns',
            "The site doesn't say whether items bought in store can be returned. For online orders you must get in touch within 3 days of delivery, and "
            "online orders can't be returned or exchanged in store."),
         '手錶保固': ('Watch warranty',
            "The online shop guide says new watches, other than Seiko, Citizen, Casio and Orient, are parallel imports: the maker's warranty card "
            "isn't valid, and KOMEHYO provides its own warranty."),
         '寄國外': ('Shipping abroad', 'The official online shop ships within Japan only; to ship abroad you have to order through WorldShoppingBIZ.'),
         '台灣': None,
        },
        'stores': {
         'KOMEHYO SHINJUKU': ('KOMEHYO SHINJUKU', 'MLJ Building 1F to 4F, 3-19-4 Shinjuku, Shinjuku City',
            '11:00 to 20:00; until 21:00 from Dec 19 to 30, until 18:00 on Dec 31, closed Jan 1, 2027'),
         'KOMEHYO GINZA': ('KOMEHYO GINZA', 'Fujita Building 1F, 2F and 4F, 2-7-18 Ginza, Chuo City', '11:00 to 20:00'),
         'KOMEHYO OSAKA SHINSAIBASHI': ('KOMEHYO OSAKA SHINSAIBASHI', '1F to 3F, 2-1-23 Shinsaibashisuji, Chuo Ward, Osaka',
            '11:00 to 20:00, closed irregularly; until 21:00 from Dec 19 to 30'),
         'KOMEHYO 名古屋本店 本館': ('KOMEHYO Nagoya Main Store, Main Building', '3-25-31 Osu, Naka Ward, Nagoya', '10:30 to 19:00'),
        },
     },
     'mandarake': {
        'name': 'Mandarake',
        'kind': 'Anime and manga goods, manga, doujinshi, toys and models, animation cels',
        'tbl': {'tax': 'All stores, on the new system', 'fee': 'Not stated officially', 'ic': 'Accepted',
                'ship': "Items bought in store can be shipped abroad (but then they can't be tax-free)"},
        'items': {
         '免稅': ('Tax-free',
            'Every store offers tax-free shopping, now under the system that started on November 1: you pay the price including tax, then register on '
            'the JP Refund website, and get the refund only after customs checks the goods when you leave Japan within 90 days, before you check in your '
            'luggage. You need your original passport, to have entered Japan less than 6 months ago, and to spend ¥5,000 or more before tax (¥5,500 '
            'with tax) at one store, registering on the day of purchase at the store where you bought; if you pay by card, the name on the card must match '
            'your passport. In Nakano Broadway, all the Mandarake shops register at one service counter.'),
         '手續費': ('Refund fee', "The official site doesn't mention a fee."),
         '付款': ('Payment',
            'Cash, credit cards (VISA, Master, JCB, Amex, Diners), UnionPay, transit e-money, PayPay, LINE Pay, Alipay, WeChat Pay, Rakuten Pay and others.'),
         '退貨': ('Returns',
            "Only defects caused by the store's mistake can be exchanged, and you must get in touch with the receipt within 3 days of purchase (counting "
            "the day itself); nothing else is exchanged."),
         '寄國外': ('Shipping abroad',
            "Items bought in store can be shipped abroad, but then they can't be tax-free as well; shipping within Japan (for example to your hotel) "
            'is also possible, with postage including tax.'),
        },
        'stores': {
         'Mandarake 中野店': ('Mandarake Nakano', 'Nakano Broadway, 5-52-15 Nakano, Nakano City', '12:00 to 20:00, open every day'),
         'Mandarake Complex': ('Mandarake Complex', '3-11-12 Sotokanda, Chiyoda City', '12:00 to 20:00, open every day'),
         'Mandarake 澀谷店': ('Mandarake Shibuya', 'Shibuya BEAM B2F, 31-2 Udagawacho, Shibuya City', '12:00 to 20:00, open every day'),
         'Mandarake 大阪梅田店': ('Mandarake Osaka Umeda', '9-28 Doyamacho, Kita Ward, Osaka', '12:00 to 20:00, open every day'),
        },
     },
    }
    _ESH_UNK = {
     '六家官網都沒找到給外國旅客的專屬優惠券。': "None of the six official sites has a coupon just for overseas visitors.",
     'HARD OFF、BOOKOFF 官網都沒有提醒日本家用電壓 100V。': "Neither HARD OFF's nor BOOKOFF's site warns that Japanese household power is 100V.",
     '外國旅客回國後能不能送修或退貨，六家都沒寫。': "None of the six says whether overseas visitors can send items back for repair or return once home.",
     '2nd STREET、BOOKOFF 寫了要收免稅手續費但沒寫費率；HARD OFF、Treasure Factory、KOMEHYO、Mandarake 沒寫手續費。':
        "2nd STREET and BOOKOFF say they charge a refund fee but don't give the rate; HARD OFF, Treasure Factory, KOMEHYO and Mandarake don't mention a fee.",
    }

    _esh_src = {k: v for k, v in SHD.items() if k not in ('checked', '_說明')}
    _esh_h = hashlib.sha1(json.dumps([_esh_src, _sh_faq], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _esh_h != _ESH_OF:
        _en_todo.append(f'二手店：secondhand.json 或中文 FAQ 改過（新雜湊 {_esh_h}），對照英文更新後改 _ESH_OF')

    _esh_shops = []
    for s in SHD['shops']:
        e = _ESH_SHOP.get(s['key'])
        if not e:
            _en_todo.append(f'二手店：店「{s["name"]}」沒有英文')
            continue
        _esh_shops.append((s, e))

    def _esh_items(s, e):
        out = []
        for x in s['items']:
            if x['k'] not in e['items']:
                _en_todo.append(f'二手店：{s["name"]}「{x["k"]}」沒有英文')
                continue
            t = e['items'][x['k']]
            if t is None:
                continue
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(t[0])}</span></div>'
                       f'<div class="xt">{_ESH_ST[x["st"]]}{html.escape(t[1])}</div>'
                       f'<div class="xw">{_esh_lk(x["src"], "Source")}</div></li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    def _esh_stores(s, e):
        out = []
        for x in s['stores']:
            t = e['stores'].get(x['name'])
            if not t or x['area'] not in _ESH_AREA:
                _en_todo.append(f'二手店：店舖「{x["name"]}」沒有英文')
                continue
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(t[0])}</span><span class="xw">{html.escape(_ESH_AREA[x["area"]])}</span></div>'
                       f'<div class="xt">{html.escape(t[1])} · {html.escape(t[2])}</div>'
                       f'<div class="xw">{_esh_lk(x["src"], "Store page")}</div></li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    _esh_tbl = ('<div class="tw"><table><thead><tr><th>Shop</th><th>What they sell</th><th>Tax-free</th><th>Refund fee</th>'
                '<th>Transit IC cards</th><th>Shipping abroad</th></tr></thead><tbody>'
                + ''.join(f'<tr><td><a href="#{s["key"]}">{html.escape(e["name"])}</a><br><small>{html.escape(s["ja"])}</small></td>'
                          f'<td>{html.escape(e["kind"])}</td><td>{html.escape(e["tbl"]["tax"])}</td><td>{html.escape(e["tbl"]["fee"])}</td>'
                          f'<td>{html.escape(e["tbl"]["ic"])}</td><td>{html.escape(e["tbl"]["ship"])}</td></tr>'
                          for s, e in _esh_shops)
                + '</tbody></table></div>')
    _esh_area = collections.OrderedDict()
    for s, e in _esh_shops:
        for x in s['stores']:
            if x['name'] in e['stores'] and x['area'] in _ESH_AREA:
                _esh_area.setdefault(_ESH_AREA[x['area']], []).append(e['stores'][x['name']][0])
    _esh_area_h = '<ul class="pick">' + ''.join(
        f'<li><b>{html.escape(a)}</b>: {html.escape(", ".join(ns))}</li>' for a, ns in _esh_area.items()) + '</ul>'
    _esh_unk = []
    for x in SHD['unknown']:
        if x not in _ESH_UNK:
            _en_todo.append(f'二手店：官網沒寫「{x[:16]}」沒有英文')
            continue
        _esh_unk.append(f'<li>{html.escape(_ESH_UNK[x])}</li>')
    _esh_akb = ', '.join(_esh_area.get('Akihabara', []))

    _esh_faq = [
        ('Can you shop tax-free at secondhand shops in Japan?',
         'It depends on the shop. Mandarake says all its stores do it, and KOMEHYO says all KOMEHYO stores in Japan do (except LINK SMILE and USED MARKET). '
         "At 2nd STREET and BOOKOFF it's some stores, and their official sites let you check which; some Treasure Factory store pages are marked tax-free; "
         'for the HARD OFF group, only Hobby OFF Akihabara is marked on the official site. The usual conditions apply: ¥5,000 or more before tax at one '
         'store on one day, done yourself with your passport.'),
        ('How do tax refunds work at secondhand shops since November 1, 2026?',
         'You pay the price including tax, register, and get the consumption tax back only after customs checks the goods when you leave Japan within '
         "90 days, before you check in your luggage. At 2nd STREET you register a refund account with the QR code on your receipt; at Mandarake you "
         "register on the JP Refund website. The other shops' sites don't describe the new steps yet."),
        ('Is there a fee for tax refunds at secondhand shops?',
         "2nd STREET and BOOKOFF say they charge one and refund the tax minus the fee, but neither gives the rate; HARD OFF, Treasure Factory, KOMEHYO "
         "and Mandarake don't mention a fee."),
        ('Will used Japanese electronics work in my country?',
         "Japanese household power is 100V. Before you buy, check the input voltage on the device or its adapter: 100-240V works worldwide, while 100V "
         "alone means it's made for Japan. Neither HARD OFF's nor BOOKOFF's site warns about this."),
        ('Can I return things bought at a Japanese secondhand shop?',
         "HARD OFF and BOOKOFF say returns for your own reasons aren't accepted; HARD OFF electronics come with a used-goods warranty, but you have to "
         "bring the receipt back to the store you bought from. Mandarake exchanges only for defects caused by its own mistake, within 3 days. And if customs "
         "doesn't approve your tax refund, 2nd STREET says it won't take the goods back for that reason."),
        ('Can I pay with Suica at secondhand shops?',
         "BOOKOFF (some stores), Treasure Factory (up to ¥20,000 per payment) and Mandarake say transit IC cards are accepted; KOMEHYO's store pages "
         "don't list them; HARD OFF's and 2nd STREET's sites don't say."),
        ('Which secondhand shops are in Akihabara?',
         f'The ones covered here are {_esh_akb}; addresses and hours are under "By area".'),
    ]
    _esh_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _esh_faq]},
                         ensure_ascii=False)
    write('en/japan-secondhand-shop/index.html',
      en_head('Secondhand Shopping in Japan: HARD OFF, 2nd STREET, BOOKOFF, Mandarake, KOMEHYO Tax-Free Rules, Fees and Warranties',
              'Before you go thrift and used shopping in Japan: HARD OFF, 2nd STREET, BOOKOFF, Treasure Factory, KOMEHYO and Mandarake compared, '
              'with who still offers tax-free shopping under the November 2026 refund system, refund fees, whether you can pay with Suica, returns and '
              'warranties, shipping abroad, and stores in Akihabara, Ueno, Shinjuku, Shinsaibashi and other tourist areas.',
              '/japan-secondhand-shop/', '<script type="application/ld+json">' + _esh_ld + '</script>')
      + en_topnav('/japan-secondhand-shop/')
      + '<h1>Secondhand shopping in Japan: tax-free, fees, warranties and where to go</h1>'
      + '<p class="lede">Japan\'s secondhand chains (中古, and 古着 for used clothing) sell everything from electronics, instruments and cameras to '
        'designer bags and anime goods, and several have stores right in the tourist areas. Below are the tax-free, payment, warranty and shipping '
        f'rules from the official sites of {len(_esh_shops)} chains, checked on {SHD["checked"]}. "Not stated officially" means we couldn\'t find it, '
        "not that it doesn't exist; asking in the store is the surest way.</p>"
      + '<div class="today"><div class="tday">Read this first</div><div class="tans">Tax-free needs ¥5,000 before tax, at one store, on one day</div>'
        '<div class="tsub">Since November 1 you pay the full price first, and get the tax back only after customs checks the goods when you leave within '
        "90 days, before check-in. Whether a shop offers tax-free, and whether it takes a fee, differs from shop to shop.</div></div>"
      + '<div class="tldr"><ul>'
        '<li><b>Tax-free depends on the shop.</b> Mandarake and KOMEHYO say all stores; 2nd STREET and BOOKOFF list which stores; HARD OFF\'s site marks only one.</li>'
        "<li><b>Refund fees.</b> 2nd STREET and BOOKOFF say they deduct one, without giving the rate.</li>"
        "<li><b>Change-of-mind returns mostly aren't accepted.</b> HARD OFF and BOOKOFF say so; for electronics warranties, bring the receipt to the same store.</li>"
        "<li><b>Check the voltage on electronics.</b> If it only says 100V, it's made for Japan.</li>"
        '</ul></div>'
      + f'<h2>{len(_esh_shops)} chains compared</h2>' + _esh_tbl
      + '<p class="disc">"Not stated officially" means we couldn\'t find it on the official site, not that it doesn\'t exist. Stock varies by store.</p>'
      + '<h2>How the new tax-free system works</h2><p>Since November 1, 2026, tax-free shopping in Japan is a refund system: you pay the price '
        'including tax, register your refund details, and get the tax back after customs checks the goods when you leave. The full steps, and what '
        f'stores charge, are in <a href="{U("/en/japan-tax-free-2026/")}">Japan\'s new tax-free system</a>.</p>'
      + ''.join(f'<h2 id="{s["key"]}">{html.escape(e["name"])} ({html.escape(s["ja"])})</h2>'
                f'<p>{html.escape(e["kind"])} · {_esh_lk(s["url"], "Official site")}</p>'
                + _esh_items(s, e)
                + '<h3>Stores in tourist areas</h3>' + _esh_stores(s, e)
                + (f'<p class="disc">{html.escape(e["note"])}</p>' if s.get('note') and e.get('note') else '') for s, e in _esh_shops)
      + '<h2 id="area">By area</h2>' + _esh_area_h
      + '<h2>Taking electronics home</h2><p>Japanese household power is 100V. Before you buy, look at the input voltage printed on the device or its '
        "adapter: 100-240V works worldwide, while 100V alone means it's made for Japan. Check your own country's voltage before you buy.</p>"
      + "<h2>What official sites don't say</h2><ul class=\"pick\">" + ''.join(_esh_unk) + '</ul>'
      + faq_visible(_esh_faq, 'FAQ')
      + f'<p class="disc">Shop details are as on each official site, checked on {SHD["checked"]}; they may have changed since.</p>'
      + en_foot())
    pages.append(('/en/japan-secondhand-shop/', 0.6))
