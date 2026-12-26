# page: /japan-tax-free-2026/ | Japan's new tax-free system: pay in full, refund after you leave | Shopping
# 2026/11/1 免稅新制英文版。制度說明、出境流程、退稅業者表、FAQ 是中文頁 gen.py 裡寫死的段落，照翻；改了中文那段要記得一起改。
# 退稅手續費兩份資料當場讀：japan-rules.json 的 refund_fee（觀光廳問答，整份一個雜湊 _ETF_RF_OF），
# refund-fees.json 的各店公告與機場領現金機台（每一列各自一個雜湊，中文那一列改過、英文還沒跟上的先不放，免得英文頁留著舊費率）。
# 英文頁拿掉的：台幣換算、台灣信用卡（國外交易手續費、刷卡回饋回沖）、機票價格與搜尋框、eSIM 版位、JTTP 連結；
# 也不放 refund-fees.json 的 reported（台灣部落客與粉專留言的回報數字）與觀光廳問答後面的社群實測。
if 'TF_D' in globals() and os.path.exists('refund-fees.json'):
    _ETF_RFS = json.load(open('refund-fees.json', encoding='utf-8'))
    _ETF_RFJ = (json.load(open('japan-rules.json', encoding='utf-8')).get('refund_fee') or {}) if os.path.exists('japan-rules.json') else {}

    def _etf_hash(x):
        return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]

    _ETF_RF_OF = '7e41fc26'
    _etf_rf_h = _etf_hash({k: v for k, v in _ETF_RFJ.items() if not k.startswith('_') and k != 'checked'})
    if _ETF_RFJ and _etf_rf_h != _ETF_RF_OF:
        _en_todo.append(f'免稅新制：japan-rules.json 的 refund_fee 改過（新雜湊 {_etf_rf_h}），對照 en_pages/japan-tax-free-2026.py 的 _ETF_RF 更新英文後改 _ETF_RF_OF')

    # 觀光廳問答：q → (標題, 原文英譯, 這代表什麼)
    _ETF_RF = {
     '問17': ("Who pays the fee isn't set by law",
             'The consumption tax laws set no rules at all on how refunds are made. There is also no specific rule on whether the refund fee that arises '
             'when refunds are outsourced to an agent is paid by the traveller or by the tax-free store; please discuss it fully with the agent '
             '(in other countries it is common for the traveller to pay). The government does not charge any fee for refunds under the refund system.',
             "So the fee is a commercial term that each store agrees with its refund agent: there's no cap, no standard figure, and the government doesn't collect it. "
             "The same item can bring a different refund at different stores, and all you can go by is the store's own notice at the checkout."),
     '問19': ("The refund doesn't have to be money: it can be points or vouchers",
             '(The question asked whether refunds could be made as vouchers or points usable only at certain facilities, or for more than the consumption tax.) '
             'Since the law sets no rules, such refund methods can also be used.',
             "Your 'tax refund' might come back as store points or a voucher you can only use there, rather than money. Ask what form the refund takes before you pay."),
     '問21': ("If you don't register a refund method, the store keeps its tax exemption anyway",
             'Even if a refund could not be made to the traveller, the store can still apply the tax exemption as long as it keeps the customs confirmation record.',
             "In other words, registering a refund method is your job. If you don't, the store's tax exemption isn't affected; the one who loses out is you."),
    }

    _ETF_NA = "Can't be worked out"
    _ETF_ST = {'fee': 'Fee published', 'free': 'No fee', 'no_rate': 'Fee mentioned, no rate given'}
    # 店名 → (英文店名, 這一列翻譯當時的雜湊, 有公告的店：(rate, base, per10k, note, src_name))
    _ETF_SHOP = {
     '三越伊勢丹': ('Isetan Mitsukoshi', '93dcd052', ('Not stated', '', '', 'The official tax-free guide says a tax-free handling fee is deducted from the refund, without giving a rate.',
                                                    'Isetan Mitsukoshi tax-free guide (in Chinese)')),
     '阪急阪神百貨': ('Hankyu Hanshin Department Stores', 'e178ad43', ('Not stated', '', '', 'A Global Blue system fee is charged on the purchase amount (the discounted price if you used a guest discount), with no rate given; the fee isn\'t refunded if you return the item.',
                                                    'Hankyu Umeda main store service page (in Japanese)')),
     '西武・SOGO': ('Seibu and Sogo', 'b75b3600', ('Not stated', '', '', 'Refunds are handled by Global Blue, with a fee deducted before the money is returned; no rate given.',
                                               'Seibu and Sogo tax refund guide (in Japanese)')),
     '京王百貨': ('Keio Department Store', '7125f163', ('Not stated', '', '', "The official tax refund guide says refunds are handled by Global Blue and a refund fee is deducted, and points to Global Blue's terms for details; no rate given. "
                                                       "Items bought with a Keio Passport card or other member cards can't be tax-free.",
                                                       'Keio Shinjuku tax refund guide (in Chinese)')),
     'UNIQLO': ('UNIQLO', 'd96070fb', ('About 10%', 'The refund amount', 'About ¥900', "Deducted by the refund operator, J&J, when it pays the refund. The Japanese page doesn't say what the fee is calculated on; the English page says it comes off the refund. "
                                       'Apply on J-TaxRefund within 180 days of purchase.', 'UNIQLO official FAQ (in Japanese)')),
     'GU': ('GU', 'd26b66c8', ('About 10%', 'The refund amount', 'About ¥900', "Deducted by the refund operator (J&J). The Japanese page doesn't say what it is calculated on; the English page says it comes off the refund.",
                               'GU official FAQ (in Japanese)')),
     '大丸・松坂屋': ('Daimaru and Matsuzakaya', '727d0b92', ('Up to 2.3%', 'The pre-tax purchase amount', 'At least ¥770',
                                                        'Deducted at refund. The Daimaru Tokyo, Shinsaibashi, Umeda, Kyoto, Kobe and Sapporo stores and Matsuzakaya Nagoya, Ueno and Shizuoka all use the same wording, '
                                                        "as do the Chinese and English versions of the site for overseas visitors. In September it said 1.55%; from Nov 1 it became up to 2.3%. "
                                                        "For the refund itself the site lists only a credit card (noting that some cards can't be used, without saying which), UnionPay, Alipay and WeChat Pay: "
                                                        "there's no cash option (Daimaru Tokyo, Shinsaibashi, Kyoto, Kobe and Sapporo store pages, checked Dec 26).",
                                                        'Daimaru Tokyo official site (in Japanese)')),
     '唐吉訶德': ('Don Quijote', 'a9933590', ('None', '', '¥1,000', "If you choose cash at the airport, the refund operator charges its own fee, amount not published. Register your refund method within 180 days of purchase. "
                                             "The group's press release adds that this may change without notice.", 'Don Quijote official tax-free guide (in Japanese)')),
     '札幌藥妝': ('Sapporo Drug Store (Satudora)', '7128e8aa', ('Not stated', '', '', "From Nov 1, tax-free is handled at the register, and 1% is taken off the purchase total as 'the equivalent of the tax-free fee'. "
                                                              "But it doesn't say how much is actually deducted at refund, and says the refund varies with payment providers' fees and exchange rates.",
                                                              'Sapporo Drug Store notice (in Japanese)')),
     'Bic Camera': ('Bic Camera', '4a6c0169', ('Not stated', '', '', 'The official guide only says the amount you actually receive varies with exchange rates and the fees of payment providers and financial institutions. '
                                               'Refunds go through the J-TaxRefund site.', 'Bic Camera official tax-free guide (in Japanese)')),
     '友都八喜': ('Yodobashi Camera', '8b348474', ('Not stated', '', '', "Its notice says 11 stores can pay refunds in cash in town (Global Blue); fees aren't mentioned anywhere in it.",
                                                'Yodobashi Camera official notice (in Japanese)')),
     'YAMADA 山田電機': ('Yamada Denki', '94031f9c', ('Not stated', '', '', 'An Oct 21 press release announced Ocean Tax Refund, without saying what fee travellers pay.',
                                                   'Yamada Holdings press release (in Japanese)')),
     'LAOX': ('LAOX', '9161342d', ('Not stated', '', '', "The Global Blue refund kiosk on the 3rd floor of the Ginza main store pays out cash in yen minus 'a set fee', amount not given. "
                                   "Whether a fee applies to regular refunds for LAOX purchases isn't stated.", 'LAOX official notice (in Japanese)')),
     'Loft': ('Loft', '1d6b6535', ('Not stated', '', '', 'The official guide says a refund fee, plus overseas transfer fees where they apply, is deducted from the consumption tax amount, with no rate given. '
                                   'An old foreign-language tax-free page still says 1.55%; that was for cash refunds at the counter under the old system.',
                                   'Loft official tax-free guide (in Japanese)')),
     '松本清': ('Matsumoto Kiyoshi', '73097804', ('3.3% (incl. tax)', 'Not stated', 'About ¥670 to ¥967',
                                              "The official coupon page says this transfer fee is deducted from the tax refund, but not what the 3.3% is calculated on. "
                                              'A ¥10,000 (pre-tax) purchase should get ¥1,000 back: if it is 3.3% of the refund, ¥33 is deducted and you get about ¥967; '
                                              'if it is 3.3% of the purchase, ¥330 is deducted and you get about ¥670. The coupon page of Cocokara Fine, in the same group, has the same sentence.',
                                              'Matsumoto Kiyoshi official coupon page (in Chinese)')),
     'LAWSON': ('LAWSON', 'bf20cf15', ('16.5%', 'The consumption tax amount', 'About ¥835',
                                       "Only about 70 stores offer tax-free; other LAWSON stores don't. You need to spend ¥5,000 pre-tax, and you apply for the refund yourself "
                                       'within 180 days, using the instruction sheet the store gives you.', 'LAWSON official tax-free guide (in Chinese)')),
     'SUNDRUG': ('SUNDRUG', '5098e6d5', None),
     '大國藥妝': ('Daikoku Drug', 'e5fabbe1', None),
     '鶴羽藥妝': ('Tsuruha Drug', '27ec2781', None),
     'COSMOS 藥品': ('Cosmos Pharmacy', '73194050', None),
     'SUGI 藥局': ('Sugi Pharmacy', 'c50e32bc', ('None', '', '¥1,000',
                  'Refunds go through Global Blue: within 90 days from the day after purchase, register how you want to be refunded on the Global Blue website or app. '
                  'From Dec 1 every store offers tax-free (except stores that only fill prescriptions). If you choose cash at the airport, the refund operator charges its own fee. '
                  'The store notes the no-fee period and conditions may change or end without notice.',
                  'Sugi Pharmacy official notice (in Chinese)')),
     '高島屋': ('Takashimaya', '7a33d445', ('23%', 'The consumption tax amount', 'About ¥770',
                                         'At refund, 23% of the consumption tax is deducted as a system fee, or 21% if the pre-tax total is ¥1,000,000 or more. '
                                         "That works out to 2.3% of the pre-tax purchase, the same as Daimaru's maximum. The Nihombashi and Kyoto store pages and the official "
                                         "Chinese and English guides all say the same; another part of the Nihombashi store page still mentions the old '1.55%', which dates from before Nov 1.",
                                         'Takashimaya Nihombashi service page (in Japanese)')),
     '小田急百貨': ('Odakyu Department Store', '4bca8a0c', ('Not stated', '', '', "The official tax refund booklet (published November 2026), linked from the Shinjuku store's page for overseas visitors, "
                                                         "says a fee is charged and deducted before the refund, without a rate; refunds go through J-TaxRefund. The Japanese service page still describes "
                                                         "the old system (cash back on the spot, 1.5% fee), so don't go by it.", 'Odakyu Department Store tax refund booklet')),
     'EDION': ('EDION', 'b5bf3800', None),
     '多慶屋': ('Takeya', '50357797', ('None', '', '¥1,000', 'Takeya pays the fee itself, so the full consumption tax comes back; refunds go through J-TaxRefund. '
                                     'If you choose cash at the airport, the refund operator charges its own fee. The store notes this may change or end without notice.',
                                     'Takeya notice on the new system (in Japanese)')),
     'AEON': ('AEON', '9746084d', ('Not stated', '', '', "The official guide says stores only send the data needed for the refund and don't refund directly; you apply yourself on the JPrefund website. "
                                   "It doesn't mention fees anywhere. AEON Mall (a different company) says on its site that a service fee may be deducted from refunds, depending on the store.",
                                   'AEON official tax-free guide (in Chinese)')),
     '無印良品': ('MUJI', '3beffbe3', None),
     '3COINS': ('3COINS', 'e2781e70', None),
     'ABC-MART': ('ABC-MART', 'b854b5a2', None),
     'Alpen': ('Alpen', '2b34ca7f', None),
     '寶可夢中心': ('Pokémon Center', 'fdddf033', None),
     '三麗鷗': ('Sanrio', '3dfecda9', None),
     'KIDDY LAND': ('KIDDY LAND', '4eb8d86e', ('Not stated', '', '', "The Osaka Umeda store updated its tax-free notice on Nov 4: tax-free is now handled at the Global Blue counter outside the store, "
                                               "for same-day totals of ¥5,000 or more before tax, and you must apply during the counter's hours on the day of purchase; no fee is mentioned. "
                                               "The Harajuku store's tax-free guide still describes the old pre-Nov 1 system, so don't go by it.",
                                               'KIDDY LAND Osaka Umeda notice (in Japanese)')),
    }
    # 機場領現金機台：名稱 → (雜湊, 機場, 能領哪些業者, 實拿, 條款怎麼寫, 出處名, 出處 2 名)
    _ETF_AC = {
     'Cash Japan': ('18253d09', 'Narita, New Chitose, Chubu, Kansai, Kobe, Fukuoka', 'Global Blue, J&J (J-TaxRefund), JPrefund', 'About ¥900',
                    '10% of the refund amount set by the refund operator; there may also be a minimum and maximum per transaction, amounts not given. '
                    'Amounts are rounded to units of ¥50.', 'Cash Japan terms of use, Article 7 (in Chinese)', 'Locations and partner operators (in Japanese)'),
     'Self Tax Refund': ('6d90736f', 'Haneda (Terminal 2 international and Terminal 3), Naha, Narita (Terminals 1 and 2, before passport control)',
                         'J&J (J-TaxRefund), JPrefund, Global Tax Free-Planet, AddSmart, LINKTIVITY, IntaSect Communications', '¥800',
                         "1.1% of the pre-tax price, or 'the amount after the refund operator's fee times a rate set by the kiosk operator': two methods, and the terms "
                         "don't say when each applies. Amounts under ¥100 aren't paid out, so from ¥1,000, ¥110 is deducted, leaving ¥890, and you receive ¥800.",
                         'Self Tax Refund terms of use, Articles 7 and 8 (in Chinese)', 'Locations and partner operators (in Japanese)'),
    }

    def _etf_a(u, t):
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener">{html.escape(t)}</a>'

    def _etf_shop(s):
        e = _ETF_SHOP.get(s['name'])
        if not e:
            _en_todo.append(f'免稅新制：手續費表「{s["name"]}」沒有英文')
            return None
        if e[1] != _etf_hash(s):
            _en_todo.append(f'免稅新制：手續費表「{s["name"]}」改過（新雜湊 {_etf_hash(s)}），英文頁先不放這一家')
            return None
        return e

    def _etf_fees():
        rows, none, old = [], [], []
        for s in _ETF_RFS.get('stores', []):
            e = _etf_shop(s)
            if not e:
                continue
            if s['status'] == 'none':
                none.append(e[0])
                if s.get('old'):
                    old.append(e[0])
            elif e[2] and s['status'] in _ETF_ST:
                rows.append((s, e))
        trs = ''.join(
            f'<tr><td><b>{html.escape(e[0])}</b></td><td>{html.escape(_ETF_ST[s["status"]])}</td>'
            f'<td>{html.escape(e[2][0])}</td><td>{html.escape(e[2][1] or "Not stated")}</td>'
            f'<td>{html.escape(e[2][2] or _ETF_NA)}</td>'
            f'<td>{html.escape(e[2][3])} {_etf_a(s["src"], e[2][4])}</td></tr>'
            for s, e in rows)
        return ('<h3 id="store-fees">Fees each store has published</h3>'
                '<p class="lede">Only what stores have written on their own official sites or in press releases. '
                '<b>The same "10%" or "2.3%" can be calculated on completely different amounts:</b> '
                'UNIQLO deducts about 10% of the refund, while Daimaru deducts up to 2.3% of the pre-tax purchase. '
                'On the same ¥10,000 (pre-tax) purchase, which should bring ¥1,000 back, UNIQLO deducts about ¥100, '
                'which is 10% of the refund, while Daimaru deducts up to ¥230, which is 23% of the refund (for items taxed at 10%). '
                '2.3% looks smaller but takes more, so the table also works out what you actually get back.</p>'
                '<div class="tw"><table class="fees"><thead><tr><th>Store</th><th>Status</th><th>Fee</th>'
                '<th>Calculated on</th><th>Back from a ¥10,000 (pre-tax) purchase</th><th>What the store says</th>'
                '</tr></thead><tbody>' + trs + '</tbody></table></div>'
                + ('<p class="lede"><b>No official notice found yet:</b> ' + ', '.join(html.escape(n) for n in none) + '. '
                   "Not finding one doesn't mean they charge nothing; go by what the store tells you at the checkout."
                   + (' The official tax-free pages of ' + ', '.join(html.escape(n) for n in old)
                      + " still describe the old system from before Nov 1, so don't follow them." if old else '')
                   + '</p>' if none else '')
                + f'<p class="disc">Checked on {_ETF_RFS.get("checked", "")}. This table only uses official store or group pages and press releases. '
                "Fees can change at any time; the store's notice at the checkout is what counts.</p>")

    def _etf_airport():
        a = _ETF_RFS.get('airport_cash') or {}
        trs = ''
        for r in a.get('rows', []):
            e = _ETF_AC.get(r['name'])
            if not e or e[0] != _etf_hash(r):
                _en_todo.append(f'免稅新制：機場領現金「{r["name"]}」' + ('沒有英文' if not e else f'改過（新雜湊 {_etf_hash(r)}），英文頁先不放'))
                continue
            trs += (f'<tr><td><b>{html.escape(r["name"])}</b></td><td>{html.escape(e[1])}</td><td>{html.escape(e[2])}</td>'
                    f'<td><b>{html.escape(e[3])}</b></td><td>{html.escape(e[4])} {_etf_a(r["src"], e[5])}, {_etf_a(r["src2"], e[6])}</td></tr>')
        if not trs:
            return ''
        return ('<h3 id="airport-cash">Cash at the airport: the kiosk operator takes another cut</h3>'
                '<p class="lede">If you choose to collect your refund in cash, you get it from a cash kiosk at the airport when you leave, and '
                "<b>the kiosk operator deducts its own fee</b>, separate from any fee charged by the store or the refund operator. That applies even at stores that "
                "say they charge no fee (Don Quijote's official guide says so). 'You get' below assumes the store charges nothing and you should get ¥1,000 back; "
                'if the store charges a fee too, take this off what is left. A kiosk can only pay out refunds from its partner operators; for others, use a card or another method.</p>'
                '<div class="tw"><table class="fees ac"><thead><tr><th>Kiosk</th><th>Airports</th>'
                '<th>Refunds it can pay out</th><th>Due ¥1,000, you get</th><th>What the terms say</th>'
                '</tr></thead><tbody>' + trs + '</tbody></table></div>'
                f'<p class="disc">From the two operators\' terms of use and websites, checked on {a.get("checked", "")}. '
                "Cash Japan's terms only say a per-transaction minimum and maximum may apply, without giving amounts.</p>")

    def _etf_rf():
        if not _ETF_RFJ:
            return ''
        cards = ''
        for i in _ETF_RFJ.get('items', []):
            e = _ETF_RF.get(i['q'])
            if not e:
                _en_todo.append(f'免稅新制：觀光廳問答「{i["q"]}」沒有英文')
                continue
            cards += (f'<div class="pp"><b>{html.escape(e[0])}</b><blockquote class="q">{html.escape(e[1])}'
                      f'<cite>Japan Tourism Agency, Q{html.escape(i["q"].lstrip("問"))}</cite></blockquote><p>{html.escape(e[2])}</p></div>')
        return ('<h2>You may not get the full 10% back, or even money</h2>'
                '<p class="lede">The question people ask most about the new system: will the full 10% come back to me? '
                "The official answer is that there's no rule, and that matters more than any number.</p>"
                f'<div class="cmp">{cards}</div>'
                + _etf_fees() + _etf_airport()
                + f'<p class="disc">Quoted (in our translation) from the <a href="{html.escape(_ETF_RFJ["src"])}" target="_blank" rel="nofollow noopener" hreflang="ja">'
                  'Japan Tourism Agency tax-free store site: FAQ for tax-free stores on the refund system</a> (in Japanese), '
                  f'checked on {_ETF_RFJ.get("checked", "")}. The FAQ is written for tax-free stores, but the questions are exactly what travellers run into, so we quote it directly.</p>')

    _etf_left = (TF_D - NOW.date()).days
    _etf_cd = (f'<b>{_etf_left}</b> days to go' if _etf_left > 0 else '<b>starts today</b>' if _etf_left == 0 else f'in effect for <b>{-_etf_left}</b> days')

    def _etf_tax(pre):
        return round(pre * 0.1)

    _etf_rows = ''.join(f'<tr><td>¥{v:,}</td><td>¥{_etf_tax(v):,}</td></tr>' for v in (5000, 30000, 100000, 300000))
    _etf_duo = None
    if 'AP' in globals() and 'TAXR' in globals():
        _etf_duo = next((p for p in AP['products'] if p['name'] == 'iPhone Duo' and p['spec'] == '2TB'), None)
    if _etf_duo:
        _etf_pre = round(_etf_duo['jpy'] / TAXR)
        _etf_rows += f'<tr><td>¥{_etf_pre:,}<br><small>iPhone Duo 2TB</small></td><td>¥{_etf_tax(_etf_pre):,}</td></tr>'

    _ETF_VJW7 = 'Narita, Haneda, Kansai, Chubu, New Chitose, Fukuoka and Naha'
    _etf_src = [
        ('Japan Tourism Agency: guide for travellers (in Japanese)', 'https://www.mlit.go.jp/kankocho/tax-free/page01_000001_00028.html'),
        ('Japan Tourism Agency: Q&A for travellers (in Japanese)', 'https://www.mlit.go.jp/kankocho/tax-free/page01_000001_00027.html'),
        ('National Tax Agency: online customs confirmation guide (in Chinese)',
         'https://www.nta.go.jp/publication/pamph/shohi/menzei/201805/format/002/onlinetetsuzuki/guidetwn.htm'),
        ('National Tax Agency: online confirmation FAQ (in Chinese)',
         'https://www.nta.go.jp/publication/pamph/shohi/menzei/201805/format/002/onlinetetsuzuki/faqtwn.htm'),
        ('Customs: kiosk and inspection area maps by airport (in Japanese)', 'https://www.customs.go.jp/kaigairyoko/taxrefund/map.htm'),
        ('Customs: Wi-Fi for online confirmation (in Japanese)', 'https://www.customs.go.jp/kaigairyoko/taxrefund/vjw.html'),
        ('Digital Agency: Visit Japan Web user guide', 'https://services.digital.go.jp/visit-japan-web/guide/'),
        ('Cash Japan terms of use (in Chinese)', 'https://www.cashjapan.com/zh-tw/terms-and-conditions/'),
        ('Self Tax Refund terms of use (in Chinese)', 'https://www.glory.co.jp/files/user/selftaxrefund/pdf/STRterms_CN(tw)_20261101.pdf'),
        ('Yodobashi Camera notice on the new system (in Japanese)', 'https://www.yodobashi.com/ec/support/news/2610280032675/index.html'),
    ]
    _etf_depart = (
        '<h2 id="departure">On the day you leave</h2>'
        '<p class="lede">If you bought anything tax-free, on the day you leave you first need to go through "customs confirmation" in the international departures hall, '
        '<b>before you check your bags</b>. There are two ways to do it; pick either, the result is the same.</p>'
        '<ol class="lede">'
        '<li><b>Take all your tax-free goods to the departures hall, and don\'t check your bags yet.</b> '
        'The tax-free kiosks and the customs inspection area come before the check-in counters. Once a bag is checked you can\'t get it back to do the paperwork, '
        'so if you\'re asked to show an officer your goods and they\'re in your checked bag, you can\'t complete it.</li>'
        '<li><b>Do the confirmation, one of two ways:</b><br>'
        '<b>Kiosk:</b> scan your passport at a tax-free kiosk. This works at any airport or port that has kiosks, with nothing to register in advance.<br>'
        f'<b>Phone:</b> only at these 7 airports: {_ETF_VJW7}. '
        'In the departures hall, before security, connect to the customs Wi-Fi '
        '"Customs_WiFi_For_TaxRefund" (password jcustoms), open Visit Japan Web and press "Confirm". '
        'You have to be on that Wi-Fi before Confirm will work. '
        'You need a Visit Japan Web account set up in advance, with your passport and the details on your landing permission sticker; this screen is in English only.</li>'
        '<li><b>Check the result.</b> Green (Completed) means you\'re done and can check your bags. '
        'Red (Not Completed) means taking the goods to the customs inspection area to show an officer, and it only counts once they\'ve seen them. '
        'You can skip that, but then those purchases aren\'t refunded.</li>'
        '<li><b>Wait for the refund.</b> After customs confirmation, the store or the refund operator it uses pays you back. '
        'For refund progress, ask the store where you bought; Visit Japan Web doesn\'t show it and the customs counter won\'t answer.</li>'
        '</ol>'
        '<div class="tldr"><ul>'
        '<li><b>Finish before check-in for your flight closes,</b> including any time for an inspection. '
        'If you give up because you run out of time, it counts as not confirmed, and if you miss your flight because of it, neither the airline nor customs will compensate you. '
        'On a day you\'ve bought tax-free goods, leave extra time to get to the airport.</li>'
        '<li><b>Flying a domestic leg first and then leaving Japan?</b> Do it at the last airport you leave Japan from, not the first one.</li>'
        '<li><b>Confirmation is per receipt.</b> If one item on a receipt is missing, nothing on that receipt is refunded. '
        'If you\'ve already eaten or used something, don\'t press Confirm for that receipt yourself; go to the counter and tell an officer.</li>'
        '<li><b>Didn\'t show a Visit Japan Web code at the checkout? That\'s fine.</b> '
        'The store sends the purchase record anyway, and it still shows up in Visit Japan Web, so you can use your phone. '
        'You can open it after buying to check: records show for 90 days from the purchase date, but only once the store has sent them; '
        'if one is missing, the official FAQ says to wait a while or ask the store.</li>'
        '<li><b>Family travelling with you:</b> purchase records are registered to the buyer\'s passport, and the official procedures all assume you show your own passport '
        'or log in to your own Visit Japan Web. Whether you can do it for family members travelling with you isn\'t covered in the National Tax Agency\'s '
        'or Japan Tourism Agency\'s Q&A for travellers.</li>'
        '</ul></div>'
        '<p class="disc">Based on '
        + ', '.join(_etf_a(u, n) for n, u in _etf_src)
        + ', checked on 2026-10-31. This summary may miss something; check the official notices before you go. '
        "For where the kiosks are in each terminal, Customs' maps are the most accurate.</p>")

    _etf_ops = [
        ('Global Blue', 'Yes: Global Blue - Shop Tax Free (iOS, Android), optional',
         'Register your refund method and track progress under My Purchases in the app or on the website; you can also collect at a Global Blue refund counter',
         'Possible at the 6 Cash Japan airports (Narita, New Chitose, Chubu, Kansai, Kobe, Fukuoka); '
         'Global Blue is not on the Self Tax Refund partner list for Haneda and Naha',
         'Says refunds usually reach your chosen method 3 to 5 days after customs confirmation; the website doesn\'t say what each card type costs'),
        ('PIE VAT', 'Yes: PIE VAT (iOS, Android)',
         'You scan the store\'s QR code or enter the 6-digit code in the app yourself, before leaving the store; '
         'downloading the app beforehand is strongly recommended, and a web browser works too, but either way you need an account',
         'The listed payout methods are credit or debit card, bank transfer, PayPal and WeChat Pay, with no cash; '
         'PIE VAT is not on either airport kiosk operator\'s partner list',
         'A 1.5%-3.0% service fee plus a payout fee of 0.28%-0.36% of the pre-tax price come off the refund. '
         'Official example: buy ¥11,000, refund ¥1,000, receive ¥664-822. Payouts normally arrive within 15 business days, but the help center says there are delays since October'),
        ('J&J (J-TaxRefund)', 'No; officially no app needed',
         'Scan the QR code the store gives you to open a web page, then create an account, verify your passport and set your refund method (credit card, debit card, prepaid card, Alipay, '
         'WeChat Pay; bank transfer only for refunds of ¥100,000 or more)',
         'The official site says you can collect at a Cash Japan counter; J&J is on the Cash Japan list for 6 airports and on the Self Tax Refund list '
         'for Haneda, Naha and Narita Terminals 1 and 2',
         'The FAQ says every refund needs an account, passport verification and a refund method, completed within 180 days from the day after purchase; '
         'it doesn\'t say cash can skip registration. For refunds to a Visa card, if the amount after the store fee is under ¥2,000, there is an extra US$0.70 per transaction'),
        ('SmartDetax (JPrefund)', "The official website doesn't mention an app",
         'Create an account on the website (passport photo plus a selfie; verification can take 24 hours), then register the purchase with the QR code, '
         'the 20-digit transaction number, or the purchase date and total including tax',
         '8 airports: Haneda, Naha, Narita, Kansai, Chubu, New Chitose, Fukuoka, Kobe; up to ¥100,000 in total per trip, collected before you leave Japan. '
         'It recommends registering the purchase and your details and choosing "Cash at Airport" before customs confirmation; '
         'if you haven\'t picked a method yet you can still choose cash after it, but not once you\'ve chosen another method',
         'Apply within 200 days of purchase; a fee is deducted; the refund account must be in the buyer\'s own name; the refund may take a month or more after you leave'),
    ]
    _etf_ops_src = [
        ('Global Blue: guide to the new system in Japan', 'https://www.globalblue.com/en/shoppers/how-to-shop-tax-free/guides/japan/japan-tax-free-shopping-2026'),
        ('PIE VAT traveller guide', 'https://pievat.com/tourists/japan'),
        ('J&J J-TaxRefund', 'https://j-taxfree.jp/service/j-taxrefund/'),
        ('J-TaxRefund traveller site', 'https://j-taxrefund.com/'),
        ('J-TaxRefund FAQ', 'https://j-taxrefund.com/faqs'),
        ('JPrefund', 'https://jprefund.com/landing'),
        ('JPrefund FAQ', 'https://jprefund.com/faq'),
        ('PIE VAT help center', 'https://help.pievat.com/en/'),
        ('Cash Japan locations and partners', 'https://www.cashjapan.com/get-your-refund/'),
    ]
    _etf_apps = (
        '<h2 id="refund-apps">Do you need an app, and can you get cash at the airport? It depends on the operator</h2>'
        '<p class="lede">Refunds are usually handled by a refund operator the store has contracted. You don\'t choose it: it depends on which store you buy from, '
        'and at the checkout the store gives you a QR code or explains how to register. <b>Only some operators have an app</b>; the others use a website.</p>'
        '<div class="tw"><table><thead><tr><th>Operator</th><th>App</th><th>How you register the refund</th><th>Cash at the airport</th><th>Also note</th></tr></thead><tbody>'
        + ''.join('<tr>' + ''.join(f'<td>{html.escape(c)}</td>' for c in r) + '</tr>' for r in _etf_ops)
        + '</tbody></table></div>'
        '<div class="tldr"><ul>'
        '<li><b>Visit Japan Web is not a refund app.</b> It only handles customs confirmation when you leave; the money still comes from the store or the refund operator.</li>'
        '<li><b>Cash Japan and Self Tax Refund at the airport are cash kiosks,</b> not apps to download, and the kiosk operator takes its own fee '
        '(see <a href="#airport-cash">cash at the airport</a>).</li>'
        '<li><b>Bought from stores using different operators?</b> Each one is registered and refunded separately, and cash availability differs too.</li>'
        '</ul></div>'
        '<p class="disc">Based on the traveller guides from '
        + ', '.join(_etf_a(u, n) for n, u in _etf_ops_src)
        + ', checked on 2026-12-06. We found no traveller guides from other refund operators, so not being in the table doesn\'t mean they have no app; '
        "go by what the store tells you.</p>")

    _etf_faq = [
     ('Is Japan ending tax-free shopping?',
      'No. Tax-free shopping continues; what changed is when you get the money. From Nov 1, 2026, Japan uses a refund system (refund hoshiki, リファンド方式): '
      'you pay the full price including tax at the checkout, and once customs confirms at departure that the goods really left Japan, the store refunds the '
      'equivalent of the consumption tax. You still save 10%, just afterwards.'),
     ('How much extra do I pay up front?',
      '10% of the pre-tax price. Spending ¥100,000 means paying ¥10,000 up front'
      + (f'; an iPhone Duo 2TB means about ¥{_etf_tax(round(_etf_duo["jpy"] / TAXR)):,}' if _etf_duo else '')
      + '. You only get it back after you leave and customs confirms, so budget for that extra cash during your trip.'),
     ('When and how do I get the refund?',
      'After customs confirmation at departure, the store or the refund operator it uses pays you back; you don\'t need to go back to the store. '
      "The Japan Tourism Agency's Q&A for travellers lists bank transfer, refund to a credit card, apps, and cash at the departure airport or port after "
      'customs confirmation, but each store offers different options; the store explains how to register your refund method at the checkout. '
      'Not every operator has an app: Global Blue and PIE VAT do, while J&J and JPrefund use web registration. How long the money takes also depends on the store and operator.'),
     ('Can I get the refund in cash, in yen?',
      'Yes, usually at the departure airport or port after customs confirmation, and only if the store you bought from offers it. '
      "Cash at the airport usually costs an extra fee. For example, Cash Japan's terms say 10% of the refund amount set by the refund operator, and there may be "
      'a minimum and maximum per transaction, but the terms don\'t give amounts. Self Tax Refund, before passport control at Haneda, Naha and Narita Terminals 1 and 2, '
      'says 1.1% of the pre-tax price (with a second way of calculating it too), and it doesn\'t pay out amounts under ¥100. If you were due ¥1,000, '
      'Cash Japan gives about ¥900 and Self Tax Refund gives ¥800. These fees are on top of any fee charged by the store or the refund operator. '
      "Once you've left Japan you can't collect cash; use a transfer, a card or an app instead."),
     ('Can I get the refund in town before I leave?',
      'The only one we found announced is Yodobashi Camera. From Nov 1, the tax-free counters at 11 stores (Shinjuku West Exit main store, Ikebukuro, Akiba, Ueno, '
      'Yokohama, Umeda, Kyoto, Meitetsu Nagoya, Hakata, Sapporo and Sendai) offer an in-town refund service, and if you choose cash you get it on the spot; '
      'tax-free goods bought at other Global Blue partner stores can be processed there too. You have to register a credit card first, and you still need '
      'customs confirmation at the airport or port when you leave; without it, the money you received is charged back to that card. The notice doesn\'t mention '
      "a fee, so go by what the counter tells you. We haven't found similar announcements from other operators or stores."),
     ('Is there a deadline?',
      'Yes, and it is easy to miss. Customs confirmation at departure must be done within 90 days of purchase, or the purchase isn\'t tax-free and you get no refund. '
      'For example, a purchase on Nov 1 must be confirmed by Jan 30 the following year. Short trips are usually fine, but take care if you stay in Japan '
      'a long time after buying, or leave goods somewhere first.'),
     ('What can be bought tax-free? Has the minimum changed?',
      "According to operators and the industry association, the new system drops the split between 'general items' and 'consumables', consumables no longer need "
      'special sealed packaging, the ¥500,000 purchase cap is abolished, and anything from ¥5,000 before tax qualifies, without separate totals by category. '
      'For the details, the National Tax Agency and Japan Tourism Agency notices are what count.'),
     ("What if I use something by mistake, or don't take it out of Japan?",
      'You lose the refund for the whole transaction. The official guidance judges each purchase record as a whole: if any item in a transaction fails customs '
      'confirmation, the whole transaction loses its tax-free status, not just that item. Also, the option of shipping goods home separately (besso, 別送) was '
      'abolished on Mar 31, 2025, so you have to carry the goods out yourself.'),
     ('Can I use a screenshot of the Visit Japan Web tax-free QR code at the checkout?',
      "No. The Digital Agency's Visit Japan Web user guide says the tax-free QR code can't be a screenshot; open Visit Japan Web and show it at the checkout. "
      'If you don\'t show the QR code, you can show your passport instead.'),
     ('My flight is early in the morning and I stay at the airport the night before. Can I do customs confirmation the day before?',
      "The official guidance doesn't cover this. The conditions the Japan Tourism Agency and National Tax Agency spell out are: at the last airport you leave Japan from, "
      'before you check your bags, before check-in for your flight is complete, and within 90 days of purchase. Nothing says it has to be on the day of the flight, '
      'and nothing says you can do it a day early. The real risk is a red light: you have to take the goods to the customs inspection area to show an officer, '
      "and there's no official word on whether it is staffed late at night. If you plan to do it this way, ask the customs office at that airport first."),
     ('Where do I do it when I leave? Can I use my phone?',
      'In the international departures hall, before you check your bags. You can scan your passport at a tax-free kiosk, or at 7 airports '
      f'({_ETF_VJW7}) connect to the customs Wi-Fi and do it online in Visit Japan Web. '
      'Green means done; red means taking the goods to the customs inspection area to show an officer.'),
     ('My bags are already checked. Can I still do it?',
      "No. You need all your tax-free goods with you for confirmation, and once bags are checked you can't get them back to do the paperwork. "
      'So do the confirmation first, then check your bags.'),
     ('I bought before the end of October. Which system applies?',
      'The old one. The system goes by purchase date: anything bought by Oct 31 was tax-free at the checkout, so you already paid the tax-free price. '
      'Anything bought from Nov 1 is under the new system: you pay the full price including tax and get it back after confirmation when you leave.'),
    ]
    _etf_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _etf_faq]},
                         ensure_ascii=False)
    _etf_see = ''.join(
        f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
        for z, t, s in (('/japan-fukubukuro/', '🛍️ Japan lucky bags', 'Which ones visitors can buy in store'),
                        ('/japan-coupon/', '🏷️ Shopping discounts in Japan', 'Coupons for visitors, store by store'))
        if z in EN_PAGES)

    write('en/japan-tax-free-2026/index.html',
      en_head("Japan's New Tax-Free System from Nov 1, 2026: Pay in Full, Get the Tax Back After You Leave",
              "From Nov 1, 2026, tax-free shopping in Japan uses a refund system: you pay the full price including tax, and the consumption tax is refunded "
              'after customs confirms at departure. Old and new rules compared, how much you pay up front, what to do on the day you leave, refund apps, '
              'store and airport fees, and FAQ.',
              '/japan-tax-free-2026/', '<script type="application/ld+json">' + _etf_ld + '</script>')
      + en_topnav('/japan-tax-free-2026/')
      + "<h1>From Nov 1, 2026, Japan's tax-free shopping refunds the tax after you leave</h1>"
      + '<p class="lede">Many people read the news as Japan scrapping tax-free shopping. It hasn\'t: tax-free is still there, '
        'and what changed is when you get the 10% back.</p>'
      + f'<div class="today"><div class="tday">New system since Nov 1: {_etf_cd}</div>'
        '<div class="tans">You pay the full price including tax, and after customs confirms at departure, the store refunds the consumption tax</div>'
        '<div class="tsub">You still save 10%, but you pay it up front and only get it back once you\'ve left and been confirmed. '
        'If you shop a lot, it\'s your cash flow that takes the hit.</div>'
        '<div class="tbuf">The rule most people miss: customs confirmation at departure must be done <b>within 90 days of purchase</b>, '
        'or it isn\'t tax-free.</div></div>'
      + '<h2>Old and new systems compared</h2>'
      + '<div class="tw"><table><thead><tr><th> </th>'
        '<th>Until Oct 31 (old)</th><th>From Nov 1 (new, current)</th></tr></thead><tbody>'
        '<tr><td><b>At the checkout</b></td><td>10% taken off; you pay the tax-free price</td>'
        '<td class="lose">You pay the full price including tax</td></tr>'
        '<tr><td><b>Getting the tax back</b></td><td>At the checkout</td>'
        '<td class="lose">Refunded by the store after customs confirmation at departure</td></tr>'
        '<tr><td><b>How you get it</b></td><td>Not applicable</td>'
        '<td>Depends on the store: bank transfer, refund to a credit card, an app, or cash at the departure airport after customs confirmation (extra fee); '
        'Yodobashi Camera also pays cash in town at 11 stores</td></tr>'
        '<tr><td><b>Deadline</b></td><td>None</td>'
        '<td class="lose">Customs confirmation within 90 days of purchase</td></tr>'
        '<tr><td><b>Item categories</b></td><td>General items and consumables, with consumables in special sealed packaging</td>'
        '<td class="win">No split, no special packaging</td></tr>'
        '<tr><td><b>Spending limits</b></td><td>¥5,000 or more before tax; consumables capped at ¥500,000</td>'
        '<td class="win">¥5,000 or more before tax; cap abolished</td></tr>'
        '</tbody></table></div>'
      + '<h2>How much do you pay up front?</h2>'
      + '<p class="lede">What you pay up front is 10% of the pre-tax price:</p>'
      + '<div class="tw narrow"><table><thead><tr><th>Purchase (before tax)</th><th>Consumption tax paid up front</th></tr></thead><tbody>'
        + _etf_rows + '</tbody></table></div>'
      + '<p class="disc">Whether the full 10% comes back is a separate question; <a href="#refund-fee">see the official position below</a>.</p>'
      + '<h2>Which system applies?</h2>'
      + '<p class="lede">It goes by the <b>purchase date</b>, not the day you leave. Anything bought by Oct 31 was under the old system; '
        'anything bought from Nov 1 is under the new one. So whatever you buy now, you pay the full price including tax, get it back after customs confirmation '
        'when you leave, and have to be confirmed within 90 days of purchase.</p>'
      + _etf_depart
      + _etf_apps
      + '<span id="refund-fee"></span>' + _etf_rf()
      + '<h2>Three easy traps</h2>'
      + '<div class="tldr"><ul>'
        '<li><b>One item sinks the whole transaction.</b> The official guidance judges each purchase record as a whole: '
        'if one item in a transaction fails customs confirmation, the whole transaction loses its tax-free status, not just that item.</li>'
        '<li><b>You have to carry the goods out yourself.</b> Shipping tax-free goods home separately (besso) was abolished on Mar 31, 2025, '
        'so only buy what you can take with you.</li>'
        '<li><b>The 90-day limit.</b> Customs confirmation at departure must be done within 90 days of purchase. '
        'Short trips are fine, but watch out if you live, study or store luggage in Japan for a while.</li>'
        '</ul></div>'
      + faq_visible(_etf_faq, 'FAQ')
      + (f'<h2>See also</h2><div class="cities">{_etf_see}</div>' if _etf_see else '')
      + '<p class="disc">This page is based on the Japan Tourism Agency\'s tax-free store site, the travellers\' guidance from the National Tax Agency and Customs, '
        'the Japan Duty-Free Shops Association\'s refund system site, and public information from tax-free system operators. '
        'For the detailed rules, the National Tax Agency and Japan Tourism Agency notices are what count, and stores may handle things differently; check on the spot.</p>'
      + en_foot())
    pages.append(('/en/japan-tax-free-2026/', 0.6))
