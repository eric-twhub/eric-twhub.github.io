# page: /japan-bic-points/ | Bic Camera points: why tax-free purchases earn none | Shopping
# Bic Camera 點數率英文版。資料同 bic-points.json（自己重讀，gen.py 後段把 _bp 拿去別的用途了）。
# 英文翻譯放在這個檔：規約以條號 n、商品以中文商品名、品牌以中文品牌名、折價券對照以中文字串對應。
# _EBP_OF 是翻譯當時 bic-points.json（不含 checked、updated）加上中文 FAQ（_bfaq）的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _EBP_OF 換成建置印出的新雜湊。
# 英文頁拿掉的：機票價格方塊（fare_cta，台北出發、新台幣）、「各品牌的逐台價差」那排連結（台日價差頁與中文折價券頁）。
# 折價券對照引的是 LIVE JAPAN 繁中版的券；英文頁照實寫是繁中版，並提醒用別的語言版券的人看自己那份清單。
if os.path.exists('bic-points.json'):
    _EBP_OF = '41ad7fd0'
    _ebp_d = json.load(open('bic-points.json', encoding='utf-8'))
    _ebp_pct = round((1 - 1 / 1.1) * 100, 2)

    def _ebp_ja(s):
        return f'<span lang="ja">{html.escape(s)}</span>'

    def _ebp_lk(u, t, lang='ja'):
        note = {'ja': ' (in Japanese)', 'zh': ' (in Chinese)'}.get(lang, '')
        return (f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">'
                f'{html.escape(t)}</a>{note}')

    # 條號 → (英文條號, 英文說明，可含 HTML)
    _EBP_RULE = {
     '第４条（１）': ('Article 4 (1)',
        "Bic sets the rate per item and per payment method. So there's no public table of rates by brand; you have to check each "
        'product page.'),
     '第５条（２）': ('Article 5 (2)',
        'Some items get no points at all. The product page says ' + _ebp_ja('ポイント対象外') + ' (not eligible for points).'),
     '第５条（３）': ('Article 5 (3)',
        'If you negotiate a cash discount, you get no points. The discount and the points are two ways of giving the same money.'),
     '第５条（６）': ('Article 5 (6)',
        "Tax-free purchases earn no points, and you can't use points on them."),
     '第７条': ('Article 7',
        "Points expire if you don't use the card for two years from your last purchase. For someone who visits Japan once a year, "
        "that isn't a generous window."),
    }
    _EBP_BRAND = {'富士フイルム': 'FUJIFILM', '第三方配件': 'Third-party accessory'}
    _EBP_ITEM = {
     'FUJIFILM X-T50 ボディ': 'FUJIFILM X-T50 body',
     'FUJIFILM X-T50 XC15-45mm レンズキット': 'FUJIFILM X-T50 XC15-45mm lens kit',
     'H&Y DJI CPL フィルター（Pocket 3・4 用）': 'H&Y DJI CPL filter (for Pocket 3 and 4)',
     'K&F Concept 広角レンズ（Pocket 3/4 用）': 'K&F Concept wide-angle lens (for Pocket 3/4)',
     'iPhone 18 Pro 256GB SIMフリー': 'iPhone 18 Pro 256GB SIM-free',
     'DJI Osmo Pocket 4 スタンダードコンボ': 'DJI Osmo Pocket 4 Standard Combo',
     'Insta360 Luna Ultra スタンダードバンドル': 'Insta360 Luna Ultra Standard Bundle',
     'Insta360 Luna Ultra 広角レンズ（原廠配件）': "Insta360 Luna Ultra wide-angle lens (Insta360's own accessory)",
     'Panasonic EH-NA0J＋TOUCHBeauty 組合包': 'Panasonic EH-NA0J + TOUCHBeauty set',
    }
    _EBP_LABEL = {'ポイント対象外': 'No points (' + _ebp_ja('ポイント対象外') + ')'}
    _EBP_COUPON = {'明文排除': 'Excluded by name', '部分商品排除': 'Some items excluded', '沒有列到': 'Not listed'}
    _EBP_POINT = {'10%（X-T50）': '10% (X-T50)', '旗艦 0%、入門 10%': 'Flagship 0%, entry-level 10%',
                  '多數 10%、個別 1%': 'Mostly 10%, a few 1%'}

    def _ebp_en(s, m):
        """中文字串 → 英文；純 ASCII 照用，對照表沒有就回 None"""
        return m.get(s) or (s if s.isascii() else None)

    _ebp_src = {k: v for k, v in _ebp_d.items() if k not in ('checked', 'updated')}
    _ebp_h = hashlib.sha1(json.dumps([_ebp_src, globals().get('_bfaq')], ensure_ascii=False, sort_keys=True)
                          .encode('utf-8')).hexdigest()[:8]
    if _ebp_h != _EBP_OF:
        _en_todo.append(f'Bic 點數率：bic-points.json 或中文 FAQ 改過（新雜湊 {_ebp_h}），對照英文更新後改 _EBP_OF')

    _ebp_rules = []
    for r in _ebp_d['rules']:
        t = _EBP_RULE.get(r['n'])
        if not t:
            _en_todo.append(f'Bic 點數率：規約「{r["n"]}」沒有英文')
            continue
        _ebp_rules.append(f'<tr><td><b>{t[0]}</b></td><td class="nm">{t[1]}</td><td class="jq">{_ebp_ja(r["jp"])}</td></tr>')

    def _ebp_row(x):
        b, n = _ebp_en(x['brand'], _EBP_BRAND), _ebp_en(x['name'], _EBP_ITEM)
        if not b or not n:
            _en_todo.append(f'Bic 點數率：商品「{x["name"]}」沒有英文')
            return ''
        return (f'<tr><td>{html.escape(b)}</td><td>{html.escape(n)}</td><td>¥{x["jpy"]:,}</td>'
                f'<td><b>{x["pt"]:,} points</b></td>'
                f'<td class="{"win" if x["rate"] >= 10 else "lose"}">{x["rate"]}%</td></tr>')

    _ebp_10 = [_ebp_row(x) for x in _ebp_d['rates'] if x['rate'] >= 10]
    _ebp_1 = [_ebp_row(x) for x in _ebp_d['rates'] if x['rate'] < 10]
    _ebp_0 = []
    for x in _ebp_d['zero']:
        b, n, lab = _ebp_en(x['brand'], _EBP_BRAND), _ebp_en(x['name'], _EBP_ITEM), _EBP_LABEL.get(x['label'])
        if not b or not n or not lab:
            _en_todo.append(f'Bic 點數率：不給點商品「{x["name"]}」沒有英文')
            continue
        _ebp_0.append(f'<tr><td>{html.escape(b)}</td><td>{_ebp_lk(x["src"], n)}</td><td>¥{x["jpy"]:,}</td>'
                      f'<td class="dimcell" colspan="2">{lab}</td></tr>')
    _ebp_vs = []
    for r in _ebp_d['vs_coupon']['rows']:
        b, c, p = _ebp_en(r['brand'], _EBP_BRAND), _EBP_COUPON.get(r['coupon']), _ebp_en(r['point'], _EBP_POINT)
        if not b or not c or not p:
            _en_todo.append(f'Bic 點數率：折價券對照「{r["brand"]}」沒有英文')
            continue
        _ebp_vs.append(f'<tr><td><b>{html.escape(b)}</b></td><td>{html.escape(c)}</td><td>{html.escape(p)}</td></tr>')

    _ebp_th = ('<div class="tw"><table><thead><tr><th>Brand</th><th>Item</th><th>Price</th><th>Points shown</th>'
               '<th>Rate</th></tr></thead><tbody>')
    _ebp_nr = _ebp_d.get('newrule')
    _ebp_where = 'Article 5 (6) of the terms of use'
    _ebp_rate_txt = ('Most Dyson models are 10%, but the V15 Detect Complete and V8 Slim Fluffy are only 1%. Panasonic\'s entry-level '
                     'ionity is 10%, while the flagship nanocare is 0%. DJI and Insta360 are 1% even for their own accessories, while '
                     'third-party accessories on the same shelf are 10%. So the rate depends on the item, not the brand.')
    _ebp_zero_txt = ('With sales limited to designated dealers and the price set by the maker, shops have no room to discount. Points '
                     'are effectively a discount, so they go too.')

    _ebp_faq = [
        ('Do you get points when you shop tax-free at Bic Camera?',
         "No. Article 5 (6) of Bic's point card terms says purchases made tax-free don't earn points, and points can't be used on them. "
         'The 10% or 1% shown on product pages is only for purchases with tax included.'),
        ('Which is better, tax-free or points?',
         f"Tax-free saves the consumption tax, equal to {_ebp_pct}% of the tax-inclusive price, and it's cash. Points can only be used in "
         "Bic stores, and they expire if you don't use the card for two years after your last purchase. For items with a point rate "
         f'under {_ebp_pct}%, tax-free is clearly better; at 10% the two are close, but coupons only work with tax-free, so in most '
         'cases tax-free still wins.'),
        ('Why do items from the same brand have different point rates?', _ebp_rate_txt),
        ('What does it mean when an item is not eligible for points?',
         'It gets no points at all. The only maker we found explaining this is Panasonic: its product page for overseas visitors says '
         'the item is sold only through designated dealers, and that some shops sell it at a price set by the maker. ' + _ebp_zero_txt),
    ]
    _ebp_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _ebp_faq]}, ensure_ascii=False)
    _ebp_bz = _ebp_d['why_zero']
    _ebp_bv = _ebp_d['vs_coupon']

    write('en/japan-bic-points/index.html',
      en_head('Bic Camera Points Explained: No Points on Tax-Free Purchases (With Real Product Examples)',
              "How Bic Camera's point rates work, and the real rate on individual products. The key point: Bic's own terms say "
              'tax-free purchases earn no points, so the 10% or 1% on a product page only applies if you pay with tax included. '
              'With examples of different rates within the same brand, and how the coupon exclusion list fails to match the point rates.',
              '/japan-bic-points/', '<script type="application/ld+json">' + _ebp_ld + '</script>')
      + en_topnav('/japan-bic-points/')
      + '<h1>Bic Camera points: buy tax-free and you get none</h1>'
      + '<p class="lede">Rules from ' + _ebp_lk(_ebp_d['src'], "Bic Camera's Bic Point Card terms of use")
        + ', point rates as shown on ' + _ebp_lk(_ebp_d['src_list'], 'biccamera.com product pages')
        + f' · checked {_ebp_d["checked"]}</p>'
      + '<div class="today">'
        f'<div class="tday">Terms of use, Article 5 (6)</div>'
        '<div class="tans">No points at tax-free checkout</div>'
        f'<div class="tsub">The original says {_ebp_ja("「" + _ebp_d["headline"]["quote"] + "」")}: purchases made tax-free '
        "don't earn points, and you can't use points on them.</div>"
        "<div class=\"tbuf\">Almost every tourist at Bic pays tax-free, and tax-free checkout earns no points. So the 10% or 1% on a "
        "product page isn't a discount if you shop tax-free; it's the condition of the other way to pay.</div></div>"

      + '<h2>Two ways to pay, not a stack of discounts</h2>'
      + '<p class="lede">Tax-free and points rule each other out, and the coupon can only be used at tax-free checkout. What you '
        "decide before you pay is which way to go, not how many deals you can combine.</p>"
      + '<div class="tw"><table><thead><tr><th> </th><th>Tax-free checkout</th><th>Tax-included checkout</th></tr></thead><tbody>'
      + '<tr><td><b>What you get</b></td>'
        f'<td class="win">The consumption tax back after you leave Japan, about {_ebp_pct}% of the tax-inclusive price (since '
        'November 1 you pay the tax-inclusive price first, and the refund operator\'s fee and exchange rates may leave you with a '
        'little less)</td><td>The points listed for that item</td></tr>'
      + '<tr><td><b>Coupons</b></td><td class="win">You can add a coupon (the coupon itself is only valid at tax-free checkout)</td>'
        '<td class="lose">No coupons</td></tr>'
      + '<tr><td><b>Points</b></td><td class="lose">No points</td><td>Depends on the item: 10%, 1% or none</td></tr>'
      + '</tbody></table></div>'
      + '<div class="tldr"><ul>'
        f'<li><b>How to choose.</b> For items with a point rate under {_ebp_pct}%, tax-free is the better way, by a wide margin. At '
        '10% the two are close, but tax-free saves cash you can spend anywhere, while points only work in Bic stores and expire '
        'after two years without use. Add that coupons only work with tax-free, and tax-free wins in most cases.</li>'
        "<li><b>Tax-free has a minimum.</b> You need ¥5,000 or more before tax in total. If you don't reach it, paying with tax "
        'included is your only option, and that is when the point rate really matters.</li>'
      + (f'<li><b>Under the November 1 system.</b> Tax-free shopping now means paying the tax-inclusive price at checkout and '
         f'getting the tax back after you leave. When checked on {_ebp_nr["checked"]}, the wording of Article 5 (6) had not changed, '
         'the footer still only said the terms were established on September 1, 2025, and Bic had not announced how points work '
         'under the new system. You still show your passport and buy as a tax-free purchase at checkout, so the clause, read '
         'literally, still covers it, and this page keeps "no points on the tax-free route". If Bic announces new rules for points, '
         'those take precedence.</li>' if _ebp_nr else '')
      + "<li><b>Points expire.</b> Two years without using the card after your last purchase and they're gone. If you visit Japan "
        "once a year, that isn't much slack.</li>"
        '</ul></div>'

      + '<h2>What the terms of use say</h2>'
      + '<p class="lede">There are many claims about Bic points online, but the terms themselves are only a few clauses, and they are '
        'blunt. The middle column is our explanation; the right column is the original Japanese wording.</p>'
      + '<div class="tw"><table><thead><tr><th>Clause</th><th>What it means</th><th>Original wording</th></tr></thead><tbody>'
      + ''.join(_ebp_rules) + '</tbody></table></div>'

      + '<h2>Real point rates: ten times apart on the same shelf</h2>'
      + f'<p class="lede">{html.escape(_ebp_rate_txt)} Below are examples checked on {_ebp_d["checked"]}; the points column is the '
        'number shown on each product page.</p>'
      + '<h3>10%</h3>' + _ebp_th + ''.join(_ebp_10) + '</tbody></table></div>'
      + '<h3>1%</h3>' + _ebp_th + ''.join(_ebp_1) + '</tbody></table></div>'
      + '<h3>No points at all</h3>'
      + '<div class="tw"><table><thead><tr><th>Brand</th><th>Item</th><th>Price</th><th colspan="2">Label</th></tr></thead><tbody>'
      + ''.join(_ebp_0) + '</tbody></table></div>'
      + '<p class="disc">Bic sets rates item by item; they change, and can differ by payment method. The tables show what the product '
        'pages said on the day checked; the line on the product page when you buy is what counts.</p>'

      + '<h2>Why some items get no points</h2>'
      + f'<p class="lede">The only maker we found explaining it is {html.escape(_ebp_bz["brand"])}. Its product page for overseas '
        'visitors says the item is sold only through designated dealers, and that some shops sell it at a price set by the maker ('
        + _ebp_lk(_ebp_bz['src'], 'Panasonic product page for visitors', 'zh') + '). ' + html.escape(_ebp_zero_txt) + '</p>'
      + "<p class=\"disc\">We found no public explanation from anyone of why DJI, Insta360 and Apple are 1%, so this site records the "
        "rates and doesn't guess at the reason.</p>"

      + '<h2>The coupon exclusion list and the point rate are separate</h2>'
      + "<p class=\"lede\">The coupon's list of excluded items and the point rates are two independent sets of rules. They overlap, "
        "but don't line up, so you can't work out one from the other.</p>"
      + '<div class="tw"><table><thead><tr><th>Brand</th><th>On the coupon terms</th><th>Point rate</th></tr></thead><tbody>'
      + ''.join(_ebp_vs) + '</tbody></table></div>'
      + '<p class="disc">FUJIFILM is listed as partly excluded from the coupon, yet the X-T50 earns 10% in points; Insta360 isn\'t '
        "excluded from the coupon, yet earns only 1%. Assume that 'excluded from the coupon means a bad deal' and you'll get it "
        'backwards. Coupon terms from ' + _ebp_lk(_ebp_bv['coupon_src'], 'LIVE JAPAN: Bic Camera coupon (Traditional Chinese version)',
                                                   'zh')
        + '; if you use the coupon in another language, check the exclusion list on that version.</p>'

      + faq_visible(_ebp_faq, 'FAQ')
      + f'<p class="disc">Rules from Bic Camera\'s point card terms of use; rates from biccamera.com product pages; checked '
        f'{_ebp_d["checked"]}. Bic can change rates and terms at any time, so go by what the store and the product page show when '
        "you pay. This page summarises public information and isn't buying advice.</p>"
      + en_foot())
    pages.append(('/en/japan-bic-points/', 0.6))
