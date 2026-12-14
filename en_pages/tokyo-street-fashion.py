# page: /tokyo/street-fashion/ | Tokyo streetwear shops: a list from social media, checked shop by shop | Shopping
# 東京潮牌選物店英文版。資料同 tokyo-shops-raw.json（自己重讀，因為 gen.py 後段把 SH、_sh_all 拿去給四國觀景台用了）。
# 英文翻譯放在這個檔，以中文店名（name）對應；社群掃描以搜尋詞 q 對應；品牌以品牌名對應。
# _ESF_OF 是翻譯當時 tokyo-shops-raw.json（不含 checked）加上中文 FAQ（sh_faq）的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一家英文頁先不放。改完英文後把 _ESF_OF 換成建置印出的新雜湊。
# 英文頁拿掉的：分享圖卡（圖上是中文）、「順便看看」裡的 Threads 熱搜、東京機票、台日 Apple 價差（台灣讀者用的）；
# 美食那段與東京便宜旅館、購物折扣券的連結只在那幾頁有英文版時才出現（EN_PAGES）。
# 前提「Threads 上一份被分享一百多次的清單」照留，但不寫是哪裡的讀者。
if os.path.exists('tokyo-shops-raw.json'):
    _ESF_OF = '3f9698ac'
    _esf_d = json.load(open('tokyo-shops-raw.json', encoding='utf-8'))

    def _esf_lk(u, t, ja=False):
        note = ' (in Japanese)' if ja else ''
        return (f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener"'
                f'{" hreflang=ja" if ja else ""}>{html.escape(t)} →</a>{note}')

    def _esf_ja(s):
        return f'<span lang="ja">{html.escape(s)}</span>'

    _ESF_AREA = {'原宿': 'Harajuku', '澀谷': 'Shibuya', '中目黑': 'Nakameguro', '南青山': 'Minami-Aoyama'}
    # 中文店名 → name 英文名、short 分區用短名、addr 英文地址、hours 英文營業時間、note 英文說明（可含 HTML，已逃脫）、
    # src_t 來源連結文字、src_ja 來源是不是日文、also 第二家（HUMAN MADE TOKYO）
    _ESF_SHOP = {
     'Chrome Hearts 南青山旗艦店': {
        'name': 'Chrome Hearts Minami-Aoyama flagship', 'short': 'Chrome Hearts Minami-Aoyama flagship',
        'note': "No official store page found. Searches turn up a third-party listing for 'CHROME HEARTS HARAJUKU', which doesn't "
                'match the Minami-Aoyama the list gives; check before you go.'},
     'Supreme 原宿店': {
        'name': 'Supreme Harajuku', 'short': 'Supreme',
        'note': 'Supreme has four stores in Tokyo (Shibuya, Harajuku, Daikanyama and Ginza), and the Harajuku store exists. '
                "We didn't find an official page giving its address."},
     'HUMAN MADE 原宿': {
        'name': 'HUMAN MADE Harajuku', 'short': 'HUMAN MADE',
        'addr': 'Laforet Harajuku 1F, 1-11-6 Jingumae, Shibuya City, Tokyo', 'hours': '11:00 to 20:00',
        'also': {'name': 'HUMAN MADE TOKYO (flagship)', 'addr': '6-25-10 Jingumae, Shibuya City, Tokyo',
                 'hours': 'Weekdays 11:00 to 19:00; weekends and holidays 11:00 to 20:00'},
        'note': "The list says 'HUMAN MADE Harajuku', but there are now two in Harajuku. The older one, HUMAN MADE HARAJUKU, is on "
                "the 1st floor of the Laforet Harajuku building, not a street-front shop. The brand's biggest-ever flagship, HUMAN MADE "
                'TOKYO, opened on September 26, 2026 at 6-25-10 Jingumae: three floors and 595 square metres, open 11:00 to 19:00 on '
                'weekdays and until 20:00 on weekends and holidays. If you want the big one, it\'s the second.',
        'src_t': 'HUMAN MADE official opening press release', 'src_ja': True},
     'STUDIOUS 原宿': {
        'name': 'STUDIOUS Harajuku', 'short': 'STUDIOUS',
        'addr': '4-26-32 Jingumae, Shibuya City, Tokyo', 'hours': '12:00 to 20:00',
        'note': "On the official store list it's called " + _esf_ja('STUDIOUS 原宿本店') + ' (STUDIOUS Harajuku main store).',
        'src_t': 'STUDIOUS official store list', 'src_ja': True},
     'GR8': {
        'name': 'GR8', 'short': 'GR8',
        'addr': 'Laforet Harajuku, floor 2.5F',
        'note': "It is in Laforet Harajuku, as the list says, but on floor 2.5F. Shops inside a store building are hard to find, so "
                'note the floor first.',
        'src_t': 'Laforet Harajuku official shop page', 'src_ja': True},
     'NUBIAN 原宿': {
        'name': 'NUBIAN Harajuku', 'short': 'NUBIAN',
        'addr': '1-20-2 Jingumae, Shibuya City, Tokyo', 'hours': '11:00 to 20:00',
        'note': 'Official name NUBIAN HARAJUKU. The same brand has another shop on Shibuya PARCO 3F.',
        'src_t': 'NUBIAN official store page'},
     'UNION TOKYO 原宿': {
        'name': 'UNION TOKYO Harajuku', 'short': 'UNION TOKYO',
        'addr': '2-26-5 Jingumae, Shibuya City, Tokyo, 1F',
        'note': "It's in Jingumae 2-chome, so it is in Harajuku, as the list says."},
     'MAIDENS SHOP': {
        'name': 'MAIDENS SHOP', 'short': 'MAIDENS SHOP',
        'note': "No official store page found, so there's no official source to check the address and hours against."},
     'BEAMS 澀谷': {
        'name': 'BEAMS Shibuya', 'short': 'BEAMS',
        'note': "BEAMS has several different kinds of shop in Shibuya, and the list doesn't say which one; we don't pick one for it."},
     'ballaholic 澀谷': {
        'name': 'ballaholic Shibuya', 'short': 'ballaholic',
        'addr': '6-23-13 Jingumae, Shibuya City, Tokyo, 1F', 'hours': '12:00 to 20:00',
        'note': 'It is in Shibuya City (' + _esf_ja('渋谷区') + '), but in Jingumae: Meiji-jingumae or Harajuku station is closer than '
                'Shibuya Station. Putting it in your Shibuya leg means an extra trip.'},
     'Stussy 澀谷': {
        'name': 'Stussy Shibuya', 'short': 'Stussy',
        'addr': '1-14-5 Jinnan, Shibuya City, Tokyo', 'hours': '11:00 to 20:00',
        'note': "This one really is in Shibuya (Jinnan). There's also a separate Stüssy Harajuku Chapter at 4-28-2 Jingumae."},
     "FREAK'S STORE 澀谷": {
        'name': "FREAK'S STORE Shibuya", 'short': "FREAK'S STORE",
        'note': 'No official store page found.'},
     'Kiko Kostadinov 澀谷': {
        'name': 'Kiko Kostadinov Shibuya', 'short': 'Kiko Kostadinov',
        'addr': '2-32-3 Jingumae, Shibuya City, Tokyo',
        'note': 'The brand has only three of its own stores worldwide: London, Los Angeles and Tokyo. The Tokyo one is in Jingumae '
                "2-chome. It's in Shibuya City, but around Harajuku, not near Shibuya Station.",
        'src_t': 'Kiko Kostadinov official store page'},
     'WACKO MARIA 中目黑': {
        'name': 'WACKO MARIA Nakameguro', 'short': 'WACKO MARIA',
        'addr': "COM'S FORUM 1F, 2-3-2 Higashiyama, Meguro City, Tokyo", 'hours': '12:00 to 20:00, closed irregularly',
        'note': 'The flagship is called PARADISE TOKYO, not WACKO MARIA. Searching the map for the brand name may find nothing; '
                'search for PARADISE TOKYO. The address is Higashiyama in Meguro City, and it is near Nakameguro, as the list says.',
        'src_t': 'WACKO MARIA official store page'},
     'Visvim 中目黑': {
        'name': 'Visvim Nakameguro', 'short': 'Visvim',
        'addr': '1-22-11 Aobadai, Meguro City, Tokyo', 'hours': '11:00 to 20:00',
        'note': 'Its official name is VISVIM GENERAL STORE / VISVIM GALLERY, and the address is Aobadai, not Nakameguro (walkable, '
                "but a different district name on the map). There's also F.I.L. OMOTESANDO in Omotesando (5-9-17 Jingumae, B1), and "
                'another shop on GYRE 2F.',
        'src_t': 'visvim official stockist list', 'src_ja': True},
     'nonnative 中目黑': {
        'name': 'nonnative Nakameguro', 'short': 'nonnative',
        'addr': 'Asahibashi Building 2F, 1-16-7 Aobadai, Meguro City, Tokyo', 'hours': '11:00 to 19:00',
        'note': 'The address is Aobadai, on the same stretch as the visvim shop. It closes at 19:00, an hour earlier than most of '
                'the others.',
        'src_t': 'nonnative official site (address and hours checked 2026-11-13)'},
    }
    # 社群掃描：搜尋詞 → (英文搜尋詞, 英文結果, 英文查到什麼, 英文備註)
    _ESF_SO_ST = {'有': ('Yes', 'win'), '有內容但用不上': ('Posts, but nothing useful', ''), '查無結果': ('Nothing found', 'dimcell')}
    _ESF_SO = {
     'HUMANMADE': ('HUMANMADE',
        'Almost all about products and getting hold of them. The useful part is how you get in: one person wrote that they had won '
        'a 1:30 entry slot and that a crowd holding numbered tickets (seiriken, ' + _esf_ja('整理券') + ') was queuing downstairs, and '
        'a Japanese post said you only got in by winning the lottery, then bought a flagship-only T-shirt. On release days, entry may '
        "need a lottery or a numbered ticket; you can't just walk in.",
        "This is what people posted, not an official rule. The brand's opening press release doesn't mention a lottery; check the "
        "brand's official social accounts before you go."),
     'visvim': ('visvim',
        "Plenty of posts, but nearly all about collecting, outfits and the brand's ideas; nobody talks about the shop itself.", ''),
     '中目黑選物店': ('Nakameguro select shops (searched in Chinese)', '', ''),
     '原宿潮牌': ('Harajuku streetwear (searched in Chinese)', '', ''),
     'Supreme原宿': ('Supreme Harajuku (searched in Chinese)', '', ''),
    }
    _ESF_BRAND = {'THE NORTH FACE（日版）': 'THE NORTH FACE (Japanese line)'}

    _esf_src = {k: v for k, v in _esf_d.items() if k != 'checked'}
    _esf_h = hashlib.sha1(json.dumps([_esf_src, globals().get('sh_faq')], ensure_ascii=False, sort_keys=True)
                          .encode('utf-8')).hexdigest()[:8]
    if _esf_h != _ESF_OF:
        _en_todo.append(f'東京潮牌選物店：tokyo-shops-raw.json 或中文 FAQ 改過（新雜湊 {_esf_h}），對照英文更新後改 _ESF_OF')

    _esf_all = []
    for x in _esf_d['lists'][0]['items']:
        e = _ESF_SHOP.get(x['name'])
        if not e or (x.get('address') and not e.get('addr')) or (x.get('also') and not e.get('also')):
            _en_todo.append(f'東京潮牌選物店：店「{x["name"]}」沒有英文')
            continue
        if (x.get('area_real') or '') not in _ESF_AREA:
            _en_todo.append(f'東京潮牌選物店：區域「{x.get("area_real")}」沒有英文')
            continue
        _esf_all.append((x, e))
    _esf_fix = [(x, e) for x, e in _esf_all if x.get('state') == 'fix']
    _esf_ok = [(x, e) for x, e in _esf_all if x.get('state') == 'ok']
    _esf_no = [(x, e) for x, e in _esf_all if x.get('state') == 'none']
    _esf_n = len(_esf_all)

    def _esf_map(x):
        # 跟中文頁同一套搜尋字串（日文地址、實際店名），日本地圖用日文比較準
        ad = x.get('address') or ''
        nm = x.get('map_name') or x['name']
        if ad:
            for t in (' 澀谷', ' 中目黑', ' 原宿店', ' 原宿'):
                nm = nm.replace(t, '')
        else:
            for k, v in (('澀谷', '渋谷'), ('中目黑', '中目黒')):
                nm = nm.replace(k, v)
        u = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote((nm + ' ' + ad).strip(), safe='')
        return f'<a href="{u}" target="_blank" rel="nofollow noopener">' + ('Map →' if ad else 'Search by name →') + '</a>'

    def _esf_src_lk(x, e):
        if not x.get('src') or not e.get('src_t'):
            return ''
        return ' ' + _esf_lk(x['src'], e['src_t'], e.get('src_ja'))

    def _esf_moved(x):
        a = _ESF_AREA.get(x['area'].split('（')[0], '')
        return f'The list put it under {a}' if a else 'The list put it in another area'

    def _esf_addr(x, e, bold=False):
        if not x.get('address'):
            return 'No official address found'
        a = html.escape(e['addr'])
        out = (f'<b>{a}</b>' if bold else a) + f'<br><small>{_esf_ja(x["address"])}</small>'
        if x.get('hours'):
            out += f'<br><small style="color:var(--dim)">{html.escape(e["hours"])}</small>'
        return out

    _esf_fix_rows = ''.join(
        f'<tr><td class="nm"><b>{html.escape(e["name"])}</b>'
        + (f'<br><small style="color:var(--acc)">{_esf_moved(x)}</small>' if x.get('area_moved') else '')
        + '</td><td class="nm">' + _esf_addr(x, e, True)
        + ((f'<br><b style="color:var(--acc)">{html.escape(e["also"]["name"])}</b>'
            f'<br><small>{html.escape(e["also"]["addr"])}<br>{_esf_ja(x["also"]["address"])}'
            f'<br>{html.escape(e["also"]["hours"])} · opened {x["also"]["opened"]}</small>') if x.get('also') else '')
        + f'</td><td class="nm"><small>{e["note"]}{_esf_src_lk(x, e)}</small><br><small>{_esf_map(x)}</small></td></tr>'
        for x, e in _esf_fix)
    _esf_ok_rows = ''.join(
        f'<tr><td class="nm"><b>{html.escape(e["name"])}</b></td><td class="nm">{_esf_addr(x, e)}</td>'
        f'<td class="nm"><small>{e["note"]}{_esf_src_lk(x, e)}</small><br><small>{_esf_map(x)}</small></td></tr>'
        for x, e in _esf_ok)
    _esf_no_rows = ''.join(f'<li><b>{html.escape(e["name"])}</b>: {e["note"]} {_esf_map(x)}</li>' for x, e in _esf_no)

    _esf_area = collections.OrderedDict()
    for x, e in _esf_all:
        _esf_area.setdefault(_ESF_AREA[x['area_real']], []).append((x, e))
    _esf_area_l = sorted(_esf_area.items(), key=lambda kv: -len(kv[1]))
    _esf_area_html = ''.join(
        f'<div class="pp"><b>{html.escape(a)}: {len(v)} shop{"s" if len(v) != 1 else ""}</b><p>'
        + ', '.join(html.escape(e['short']) + (f' (the list said {_ESF_AREA.get(x["area"].split("（")[0], "another area")})'
                                               if x.get('area_moved') else '') for x, e in v)
        + '</p></div>' for a, v in _esf_area_l)
    _esf_moved_l = [e['short'] for x, e in _esf_all if x.get('area_moved')]
    _esf_area_sum = ', '.join(f'{a} {len(v)}' for a, v in _esf_area_l)

    _esf_soc = _esf_d.get('social')
    _esf_soc_html = ''
    if _esf_soc:
        _rows = []
        for r in _esf_soc['rows']:
            t = _ESF_SO.get(r['q'])
            st = _ESF_SO_ST.get(r['state'])
            if not t or not st or (r['what'] and not t[1]) or (r.get('note') and not t[2]):
                _en_todo.append(f'東京潮牌選物店：社群搜尋「{r["q"]}」沒有英文')
                continue
            _rows.append(f'<tr><td class="nm"><b>{html.escape(t[0])}</b></td><td class="{st[1]}"><b>{st[0]}</b></td>'
                         f'<td class="nm">' + (f'<small>{t[1]}</small>' if t[1] else '<small>No posts</small>')
                         + (f'<br><small style="color:var(--acc)">{html.escape(t[2])}</small>' if t[2] else '')
                         + '</td></tr>')
        _esf_soc_html = (
          '<h2>What social media adds</h2>'
          '<p class="lede">To see whether people on social media say anything useful about these shops, we searched Threads. For most '
          "shops there was nothing usable, with one exception, listed here so you know where this information ends.</p>"
          '<div class="tw"><table><tr><th>Search</th><th>Result</th><th>What we found</th></tr>' + ''.join(_rows) + '</table></div>'
          '<div class="tldr"><ul><li><b>Social media shows which products are hot, not shop information.</b> The one thing that affects '
          'your plans, how you get in, only turned up for HUMAN MADE, and even that is what people posted. For hours and addresses, '
          'use the official pages in the tables above.</li>'
          '<li>Following up those HUMAN MADE posts with the official press release confirmed that the flagship, HUMAN MADE TOKYO, '
          'opened on September 26, 2026.</li></ul></div>'
          f'<p class="disc">We searched Threads without logging in, one keyword at a time; checked {_esf_soc["checked"]}. Social media '
          "posts are leads, not rules: they change and may be one person's experience, so go by the official notices at the time.</p>")

    _esf_brands = []
    for b in _esf_d['lists'][1]['items']:
        nm = _ESF_BRAND.get(b['name']) or (b['name'] if b['name'].isascii() else None)
        if not nm:
            _en_todo.append(f'東京潮牌選物店：品牌「{b["name"]}」沒有英文')
            continue
        _esf_brands.append(nm)

    _esf_eng = re.findall(r'\d[\d,]*', _esf_d.get('_貼文互動', ''))
    _esf_eng_t = (f' ({_esf_eng[0]} likes, {_esf_eng[1]} replies, {_esf_eng[2]} reposts, {_esf_eng[3]} shares, '
                  f'as of {_esf_d["_互動擷取時間"]})' if len(_esf_eng) == 4 else '')

    _esf_food = EN_PAGES.get('/tokyo/worth-flying-for/')
    _esf_links = [(EN_PAGES.get(z), t, s) for z, t, s in (
        ('/japan-tax-free-2026/', "🧾 Japan's new tax-free system", 'How much you pay up front, how refunds work, the 90-day limit'),
        ('/japan-coupon/', '🏷️ Shopping coupons', 'Store coupons, and whether they combine with tax-free'),
    ) if EN_PAGES.get(z)]
    _esf_more = [(EN_PAGES.get(z), t, s) for z, t, s in (
        ('/tokyo/budget-hotel/', '🛌 Cheap places to stay in Tokyo', 'Private rooms with shared bathrooms'),
    ) if EN_PAGES.get(z)]

    def _esf_cards(ls):
        return ('<div class="cities">' + ''.join(f'<a class="ct" href="{U(u)}"><b>{html.escape(t)}</b><s>{html.escape(s)}</s></a>'
                                               for u, t, s in ls) + '</div>') if ls else ''

    _esf_faq = [
        ('Is this a list of recommended shops?',
         f'No. It takes a list of Tokyo streetwear shops that circulated on social media (a Threads reply shared more than a hundred '
         f'times) and checks each shop against official pages. Of the {_esf_n}, {len(_esf_fix)} have a shop name, floor or area that '
         f"differs from the list, and {len(_esf_no)} have no official store page we could find. Which shops are worth visiting isn't "
         'what this page answers.'),
        ('Why do some shops say there is no official store page?',
         "We couldn't find an official page for that branch; it doesn't mean the shop doesn't exist. Addresses and hours are only given "
         "as certain when there's an official source, and we don't fill the gaps from third-party listings, so check those shops "
         'yourself before you go.'),
        ('Are ballaholic and Kiko Kostadinov in Shibuya or Harajuku?',
         "Both addresses are in Jingumae, which is in Shibuya City (Shibuya-ku), so calling them Shibuya isn't wrong. But you walk from "
         "Harajuku or Meiji-jingumae station, not Shibuya Station. Plan by the list's areas and you'll make an extra trip the same day."),
        ("Why can't I find WACKO MARIA on the map?",
         'Because the flagship is called PARADISE TOKYO, not WACKO MARIA. It is at 2-3-2 Higashiyama, Meguro City, near Nakameguro. '
         'Search for the shop name to find it.'),
        ('What changed for shopping from November 2026?',
         'How you get tax-free. Until October 31, the 10% was taken off at the till, so you paid the tax-free price on the spot. Since '
         'November 1 you pay the full price including tax, and the shop refunds it after customs confirms the goods when you leave Japan, '
         'which has to happen within 90 days of purchase. For a big shopping trip, the difference is cash flow.'),
    ]
    _esf_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _esf_faq]}, ensure_ascii=False)

    write('en/tokyo/street-fashion/index.html',
      en_head(f'Tokyo Streetwear and Select Shops: a {_esf_n}-Shop List From Social Media, Checked One by One '
              f'({len(_esf_fix)} Didn\'t Match)',
              f'A list of {_esf_n} Tokyo streetwear and select shops that circulated on social media, checked one by one against '
              f'official pages: {len(_esf_fix)} have a different shop name, floor or area, and {len(_esf_no)} have no official store '
              'page. With real addresses, opening hours, the shops re-sorted by actual location (Harajuku, Shibuya, Nakameguro), '
              'and links to official pages where they exist.',
              '/tokyo/street-fashion/', '<script type="application/ld+json">' + _esf_ld + '</script>')
      + en_topnav('/tokyo/street-fashion/')
      + '<h1>That Tokyo streetwear list, checked shop by shop</h1>'
      + f'<p class="lede">On Threads, someone asked which shops in Tokyo are must-visits for men. The top reply listed {_esf_n} '
        'shops and was shared more than a hundred times. Rather than rewrite that list, this page looks up each shop\'s official '
        "information and marks the ones that don't match what the reply says.</p>"
      + '<div class="today">'
        f'<div class="tday">Checked {_esf_d["checked"]} · Source: <a href="{html.escape(_esf_d["_來源貼文"])}" target="_blank" '
        f'rel="nofollow noopener">Threads thread</a>, in Chinese{_esf_eng_t}</div>'
        f'<div class="tans">Of {_esf_n} shops, <b>{len(_esf_fix)}</b> have a name, floor or area that differs from the list</div>'
        "<div class=\"tsub\">List posts don't give a shop's official name or which floor it's on, and won't tell you that a shop is "
        "really nearer another station. Copy them as they are and you'll end up in the wrong place.</div>"
        "<div class=\"tbuf\"><b>The easiest one to get wrong</b>: WACKO MARIA's flagship is called PARADISE TOKYO, so searching the "
        'map for the brand name finds nothing.</div></div>'
      + f'<h2>The {len(_esf_fix)} that need correcting</h2>'
      + '<p class="lede">The shops are all still there, but following the list as written will cause problems.</p>'
      + '<div class="tw"><table><tr><th>Shop</th><th>Actual address</th><th>What\'s different</th></tr>' + _esf_fix_rows
      + '</table></div>'
      + f'<h2>The {len(_esf_ok)} that match</h2>'
      + '<div class="tw"><table><tr><th>Shop</th><th>Address</th><th>Notes</th></tr>' + _esf_ok_rows + '</table></div>'
      + f'<h2>The {len(_esf_no)} with no official store page</h2>'
      + "<p class=\"lede\">We couldn't find official branch pages for these. That doesn't mean they don't exist, but there's no "
        'official source to check the address and hours against, so confirm them yourself before you go.</p>'
      + f'<ul class="lede">{_esf_no_rows}</ul>'
      + '<h2>Re-sorted by actual location</h2>'
      + ('<p class="lede">The list put ' + ' and '.join(html.escape(n) for n in _esf_moved_l) + ' under Shibuya, but their '
         'addresses are in Jingumae. That is in Shibuya City (' + _esf_ja('渋谷区') + '), but you walk there from Harajuku or '
         f'Meiji-jingumae station, not Shibuya Station. Sorted by where the shops actually are: {_esf_area_sum}.</p>'
         if _esf_moved_l else f'<p class="lede">Sorted by where the shops actually are: {_esf_area_sum}.</p>')
      + f'<div class="cmp">{_esf_area_html}</div>'
      + _esf_soc_html
      + ('<h2>What nobody in the thread answered: food</h2>'
         '<p class="lede">The original poster also asked about yakiniku, ramen and seafood, but none of the replies answered about '
         'food; they were all about streetwear. We have a separate list of Tokyo restaurants, each checked against official opening '
         'hours and closing days.</p>'
         + _esf_cards([(_esf_food, '🍜 Tokyo restaurants', 'Each checked for opening hours and closing days')]) if _esf_food else '')
      + '<h2>When you go affects what you spend more than which shops</h2>'
      + "<p class=\"lede\">Japan's tax-free system changed on November 1, 2026. Until October 31, the 10% was taken off at the "
        'till, so you paid the tax-free price on the spot. Since November 1 you pay the full price including tax, and the shop '
        'refunds it after customs confirms the goods when you leave Japan, which has to happen within 90 days of purchase. On a big '
        'shopping trip, the difference is cash flow.</p>'
      + _esf_cards(_esf_links)
      + '<h2>The brands in the thread</h2>'
      + f'<p class="lede">Another reply in the same thread listed {len(_esf_brands)} Japanese clothing brands: '
        + html.escape(', '.join(_esf_brands)) + '. Those are brands, not shops; with no address there is nothing to check, so '
        "they aren't counted above.</p>"
      + faq_visible(_esf_faq, 'FAQ')
      + (('<h2>See also</h2>' + _esf_cards(_esf_more)) if _esf_more else '')
      + f'<p class="disc">Shop details checked {_esf_d["checked"]}, from each brand\'s or building\'s official pages, marked in the '
        'tables. Shops move, change their hours or close, so check official notices before you go. This site has no business '
        "relationship with the shops here, and doesn't include shops that promoted themselves in the replies.</p>"
      + en_foot())
    pages.append(('/en/tokyo/street-fashion/', 0.6))
