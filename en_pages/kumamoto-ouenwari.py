# page: /kumamoto/ouenwari/ | Kumamoto travel discount (Fukko Oenwari): dates, caps and where to book | Before you go: taxes and rules
# 熊本ふっこう応援割英文版。資料同 kumamoto-ouenwari.json；頂部框跟中文版同一套分段（開賣前／預約中／住宿期間中／已結束），
# 日期、折扣率、上限金額、住宿家數、OTA 家數一律從 json 算。
# 上限的分類、OTA 名稱、販售狀態、官方沒寫的事都以中文原文對應；對不上的那一項英文頁先不放，建置時印「英文版待更新」。
# _EKO_OF 是翻譯當時 kumamoto-ouenwari.json（不含 checked、_說明、hotels 家數與 OTA 販售狀態，這些英文頁直接從 json 算）
# 加上中文 FAQ 題目的雜湊：中文改了建置會印「英文版待更新」，改完英文後換成新雜湊。
# 中文版的「熊本機票（高雄、台南直飛）」連結是台灣出發的資訊，英文版不放；Klook 不在文字裡點名（Agoda、Booking.com、KKday 照列）。
# 中文版沒有商品版位，英文版也不放訂房廣告。
if 'KO' in globals() and '_ko_f' in globals():
    _EKO_OF = 'e0ad6515'

    _eko_md = lambda d: f'{_EN_MONTH[d.month - 1]} {d.day}'
    _eko_ymd = lambda d: f'{_EN_MONTH[d.month - 1]} {d.day}, {d.year}'
    _eko_y = lambda n: f'¥{n:,}'
    _eko_ja = lambda t: f'<span lang="ja">{html.escape(t)}</span>'

    def _eko_lk(u, t, note=' (in Japanese)'):
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="ja">{html.escape(t)}</a>{note}'

    def _eko_and(xs):
        return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]

    def _eko_paren(e):
        p = html.escape(e[1]) + (_eko_ja(e[2]) if e[2] else '') + html.escape(e[3])
        return f' ({p})' if p else ''

    def _eko_wave(name):
        m = re.fullmatch(r'第\s*(\d+)\s*彈', name)
        if not m:
            _en_todo.append(f'熊本補助：期別「{name}」沒有英文')
            return name
        return f'Phase {m.group(1)}'

    # 上限分類：中文 → 英文
    _EKO_CAP = {
     '只訂住宿': 'Accommodation only',
     '交通＋住宿 1 晚': 'Transport + accommodation, 1 night',
     '交通＋住宿 2 晚以上': 'Transport + accommodation, 2 nights or more',
     '住宿地跨 2 個縣以上的周遊行程': 'A tour with stays in 2 or more prefectures',
    }
    # OTA：中文名稱 → (英文名稱, 括號裡日文名稱前的字, 日文名稱或 '', 日文名稱後的字)
    _EKO_OTA = {
     '樂天旅遊（楽天トラベル）': ('Rakuten Travel', '', '楽天トラベル', ''),
     'Jalan（じゃらん）': ('Jalan', '', 'じゃらん', ''),
     '一休': ('Ikyu', '', '一休', ''),
     'Rurubu Travel（るるぶトラベル，JTB）': ('Rurubu Travel', '', 'るるぶトラベル', ', JTB'),
     'Trip.com 日本版（jp.trip.com）': ("Trip.com's Japanese site", 'jp.trip.com', '', ''),
     'ANA 旅行': ('ANA travel packages', '', '', ''),
     'J-TRIP（ジェイトリップ）': ('J-TRIP', '', 'ジェイトリップ', ''),
     'NEEDS TOUR（ニーズツアー）': ('NEEDS TOUR', '', 'ニーズツアー', ''),
     'Yukoyuko（ゆこゆこ）': ('Yukoyuko', '', 'ゆこゆこ', ''),
     'e-myholiday（スカイツアーズ）': ('e-myholiday', 'Sky Tours, ', 'スカイツアーズ', ''),
     'Jumbo Tours（ジャンボツアーズ）': ('Jumbo Tours', '', 'ジャンボツアーズ', ''),
     'ふるなびトラベル（アイモバイル）': ('Furunavi Travel', 'i-mobile, ', 'ふるなびトラベル', ''),
     'イーウェル（企業福利 WELBOX）': ('Ewel', '', 'イーウェル', '; WELBOX, an employee-benefits service'),
     'NAVITIME（ナビタイムジャパン）': ('NAVITIME', '', 'ナビタイムジャパン', ''),
     '令和トラベル': ('Reiwa Travel', '', '令和トラベル', ''),
    }
    _EKO_ST = {'完売': 'Sold out', '販売中': 'On sale', '販売開始前': 'Not on sale yet', '販売前': 'Not on sale yet', '-': "Listed as '-'"}
    # 官方沒寫或寫法不同的事：中文原句 → 英文
    _EKO_UNK = {
     '日本媒體寫「1 晚最多 2 萬日圓」，官方特設網站寫的是「每一份旅行契約、每人」2 萬日圓。以官方為準：上限算每人每趟，住幾晚都一樣。':
        "Japanese media have reported the cap as '¥20,000 per night', but the official campaign site says ¥20,000 'per travel contract, per person'. "
        'Go by the official site: the cap is per person per trip, however many nights you stay.',
     '直接向住宿訂（電話或官網）時，折扣在訂房時扣還是退房時扣，官方沒有寫給旅客的說明，要問住宿。':
        'If you book directly with an accommodation (by phone or on its website), the official site has no explanation for travellers on whether '
        'the discount comes off when you book or when you check out; ask the accommodation.',
     '海外旅客入住時除了在利用證明書上簽名，要不要出示護照，官方沒有寫。':
        "The official site doesn't say whether overseas visitors need to show a passport at check-in, on top of signing the usage certificate.",
     '日本訂房網站能不能用海外信用卡、要不要日本地址或電話，是各網站自己的規定，官方名單沒寫。':
        'Whether the Japanese booking sites accept overseas credit cards, or need a Japanese address or phone number, is up to each site; '
        "the official list doesn't say.",
     'Trip.com 在名單上的是日本法人與日文版網站，繁體中文版有沒有同樣的應援割方案，官方沒有寫。':
        "The Trip.com entry on the list is its Japanese company and Japanese-language site; the official site doesn't say whether Trip.com's "
        'other language versions carry the same discount plans.',
     '第 1 彈的縣府公告寫「已經預約的旅行商品不適用」，第 2 彈的公告沒有另外寫。要用應援割，請訂方案名稱寫明「熊本ふっこう応援割」的方案。':
        "The prefecture's notice for Phase 1 said travel products already booked don't qualify; the Phase 2 notice doesn't say this separately. "
        'To get the discount, book a plan whose name includes 熊本ふっこう応援割.',
     '九州其他縣也有各自的「九州ふっこう応援割」，期間與通路名單和熊本不同，本頁只整理熊本縣。':
        'Other prefectures in Kyushu run their own Kyushu Fukko Oenwari (九州ふっこう応援割) campaigns, with different dates and booking channels; '
        'this page covers Kumamoto Prefecture only.',
    }

    _eko_src = {k: v for k, v in KO.items() if k not in ('checked', '_說明', 'hotels', 'ota')}
    _eko_src['ota'] = [[o[0], o[1]] for o in KO['ota']]
    _eko_h = hashlib.sha1(json.dumps([_eko_src, [q for q, a in _ko_faq]], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eko_h != _EKO_OF:
        _en_todo.append(f'熊本補助：kumamoto-ouenwari.json 或中文 FAQ 改過（新雜湊 {_eko_h}），對照英文更新後改 _EKO_OF')

    _eko_wn = _eko_wave(_ko_w['name'])
    _eko_w1n = _eko_wave(_ko_w1['name'])
    _eko_ck = _eko_ymd(_ko_ck)

    # 頂部框：與中文版 _ko_tday／_ko_tans 同一套分段
    if _alp_today < _ko_sale:
        _eko_tday = f'{_eko_wn} not on sale yet'
        _eko_tans = f'Sales start from {_eko_md(_ko_sale)} ({(_ko_sale - _alp_today).days} days to go)'
        _eko_tsub = f'For stays from check-in on {_eko_ymd(_ko_f)} to check-out on {_eko_ymd(_ko_t)}; each seller starts on a different day.'
    elif _alp_today < _ko_f:
        _eko_tday = f'{_eko_wn}: booking open'
        _eko_tans = f'For stays from check-in on {_eko_ymd(_ko_f)} to check-out on {_eko_ymd(_ko_t)}'
        _eko_tsub = 'Sellers open one by one and stop when the budget runs out; each sells out at a different time.'
    elif _alp_today <= _ko_t:
        _n = (_ko_t - _alp_today).days
        _eko_tday = f'{_eko_wn}: stay period under way'
        _eko_tans = f'Until check-out on {_eko_ymd(_ko_t)}' + (', today is the last day' if _n == 0 else f' ({_n} days left)')
        _eko_tsub = 'It stops when the budget runs out; whether you can still book depends on each site.'
    else:
        _eko_tday = f'{_eko_wn} has ended'
        _eko_tans = f'The stay period ran until check-out on {_eko_ymd(_ko_t)}'
        _eko_tsub = 'If a next phase is announced, go by the official campaign site of Kumamoto Prefecture.'

    _eko_caps = []
    for a, b in KO['caps']:
        if a not in _EKO_CAP:
            _en_todo.append(f'熊本補助：上限分類「{a}」沒有英文')
            continue
        _eko_caps.append((_EKO_CAP[a], b))
    _eko_cap_tbl = ('<div class="tw"><table><thead><tr><th>What you book</th><th>Maximum discount per person per trip</th></tr></thead><tbody>'
                    + ''.join(f'<tr><td>{html.escape(a)}</td><td>{_eko_y(b)}</td></tr>' for a, b in _eko_caps)
                    + '</tbody></table></div>')
    _eko_ex_txt = '; '.join(f'{_eko_y(p)} per person, {_eko_y(d)} off, you pay {_eko_y(p - d)}' for p, d in _ko_ex)

    def _eko_time(t):
        # 中文資料寫「上午 10 點」「中午 12 點」「下午 2 點」（日本時間）
        _m = re.search(r'(上午|中午|下午|晚上)?\s*(\d+)\s*點', t or '')
        if not _m:
            return ''
        _h = int(_m.group(2))
        if _m.group(1) == '中午' and _h == 12:
            return '12 noon'
        return f'{_h} p.m.' if _m.group(1) in ('下午', '晚上') else f'{_h} a.m.'

    def _eko_s2(s):
        # 第 2 彈欄位，與中文版 _ko_s2 同一套判斷：開賣時刻前寫幾點開賣，過了只寫哪天起開賣
        if isinstance(s, dict):
            _d = _alp_d(s['sale'])
            if _ko_opened(s):
                return f'On sale from {_eko_md(_d)}'
            _t = _eko_time(s.get('time'))
            return f'On sale {_eko_md(_d)}' + (f', {_t} Japan time' if _t else '')
        return _EKO_ST.get(s)

    _eko_ota = []
    for n, u, s, s2 in KO['ota']:
        if n not in _EKO_OTA:
            _en_todo.append(f'熊本補助：訂房網站「{n}」沒有英文')
            continue
        if s not in _EKO_ST:
            _en_todo.append(f'熊本補助：販售狀態「{s}」沒有英文')
            continue
        _st2 = _eko_s2(s2)
        if _st2 is None:
            _en_todo.append(f'熊本補助：販售狀態「{s2}」沒有英文')
            continue
        _eko_ota.append((_EKO_OTA[n], u, _EKO_ST[s], _st2))
    _eko_ota_tbl = (f'<div class="tw"><table><thead><tr><th>Booking site</th><th>{_eko_w1n}</th><th>{_eko_wn}</th></tr></thead><tbody>'
                    + ''.join(f'<tr><td>{_eko_lk(u, e[0], "")}{_eko_paren(e)}</td><td>{st}</td><td>{html.escape(st2)}</td></tr>'
                              for e, u, st, st2 in _eko_ota)
                    + '</tbody></table></div>')
    _eko_sold = [e[0] for e, u, st, st2 in _eko_ota if st == 'Sold out']
    # 與中文版 _ko_w2open／_ko_w2out 同一套判斷
    _eko_w2open = [_EKO_OTA[n][0] for n, u, s1, s2 in KO['ota']
                   if n in _EKO_OTA and (s2 == '販売中' or (isinstance(s2, dict) and _ko_opened(s2)))]
    _eko_w2out = [_EKO_OTA[n][0] for n, u, s1, s2 in KO['ota'] if n in _EKO_OTA and s2 == '完売']
    _eko_named = [_EKO_OTA[n][0] for n in ('樂天旅遊（楽天トラベル）', 'Jalan（じゃらん）', '一休', 'Rurubu Travel（るるぶトラベル，JTB）',
                                          'Trip.com 日本版（jp.trip.com）') if n in _EKO_OTA and any(n == o[0] for o in KO['ota'])]

    _eko_unk = []
    for x in KO['unknown']:
        if x not in _EKO_UNK:
            _en_todo.append(f'熊本補助：官方沒寫的事「{x[:16]}」沒有英文')
            continue
        _eko_unk.append('<li>' + html.escape(_EKO_UNK[x]).replace('熊本ふっこう応援割', _eko_ja('熊本ふっこう応援割'))
                        .replace('九州ふっこう応援割', _eko_ja('九州ふっこう応援割')) + '</li>')

    _eko_H = KO['hotels']
    _eko_also = [f'<a href="{U(u)}">{t}</a>' for u, t in ((EN_PAGES.get('/kumamoto/observation-decks/'), 'Kumamoto observation decks'),
                                                         (EN_PAGES.get('/miyazaki/takachiho-gorge/'), 'boating at Takachiho Gorge')) if u]
    _eko_faq = [
        ('Can overseas visitors use the Kumamoto Fukko Oenwari discount?',
         'Yes. The official terms say it is for residents of all 47 prefectures of Japan and for travellers coming to Japan from overseas. '
         'You book a plan that names the discount through a participating accommodation, travel agency or booking site, and sign the usage '
         'certificate at check-in.'),
        (f'What are the dates of Kumamoto Fukko Oenwari {_eko_wn}?',
         f'Stays from check-in on {_eko_ymd(_ko_f)} to check-out on {_eko_ymd(_ko_t)}. Sellers start selling one by one from '
         f'{_eko_ymd(_ko_sale)}, and it ends when the budget runs out.'),
        ('How much is the discount, and is the cap per night?',
         f'{KO["rate"]}% off the travel or accommodation price, capped per person per trip: '
         + '; '.join(f'{a.lower()}: {_eko_y(b)}' for a, b in _eko_caps)
         + '. It is not applied once per night.'),
        ('Can I book the Kumamoto discount on Agoda, Booking.com or KKday?',
         f"The official list of booking sites (checked {_eko_ck}) doesn't include Agoda, Booking.com or KKday. It lists Japanese sites such as "
         f'{_eko_and(_eko_named)}; you can also book directly with a participating accommodation.'),
        (f'Can I still book {_eko_w1n}?',
         f'{_eko_w1n} covers stays from check-in on {_eko_ymd(_alp_d(_ko_w1["stay_from"]))} to check-out on {_eko_ymd(_alp_d(_ko_w1["stay_to"]))}. '
         + (f'{_eko_and(_eko_sold)} have sold out their allocation, and ' if _eko_sold else '')
         + f'{_eko_H["w1_soldout"]} of the {_eko_H["count"]:,} participating accommodations have sold out (checked {_eko_ck}).'),
    ]
    _eko_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _eko_faq]},
                         ensure_ascii=False)
    _eko_name = f'Kumamoto Fukko Oenwari ({_eko_ja("熊本ふっこう応援割")})'
    write('en/kumamoto/ouenwari/index.html',
      en_head(f'Kumamoto Travel Discount {_ko_f.year}: Kumamoto Fukko Oenwari {_eko_wn}, {_eko_md(_ko_f)} to {_eko_md(_ko_t)}, '
              f'Up to {KO["rate"]}% Off Stays; Can Overseas Visitors Use It, and Where to Book',
              f'Kumamoto Prefecture accommodation discount (Kumamoto Fukko Oenwari) {_eko_wn}: check-in {_eko_ymd(_ko_f)} to check-out '
              f'{_eko_ymd(_ko_t)}, on sale from {_eko_md(_ko_sale)}; {KO["rate"]}% off, capped at '
              f'{_eko_y(min(b for a, b in KO["caps"]))} to {_eko_y(max(b for a, b in KO["caps"]))} per person per trip, not per night. '
              'Overseas visitors can use it, booking only through the official lists of accommodations, travel agencies and Japanese booking sites, '
              'and signing a usage certificate at check-in.',
              '/kumamoto/ouenwari/', '<script type="application/ld+json">' + _eko_ld + '</script>')
      + en_topnav('/kumamoto/ouenwari/')
      + '<h1>Kumamoto travel discount: how the Kumamoto Fukko Oenwari works</h1>'
      + f'<p class="lede">To help tourism recover after the Kumamoto earthquakes, Kumamoto Prefecture runs the {_eko_name}, '
        f"roughly 'Kumamoto recovery support discount', which takes up to {KO['rate']}% off accommodation and travel. "
        'Travellers coming from overseas can use it too. Below are the rules as Kumamoto Prefecture and the official campaign site state them, '
        f'checked on {_eko_ck}.</p>'
      + f'<div class="today"><div class="tday">{html.escape(_eko_tday)}</div><div class="tans">{html.escape(_eko_tans)}</div>'
        f'<div class="tsub">{html.escape(_eko_tsub)}</div></div>'
      + '<div class="tldr"><ul>'
        '<li><b>Overseas visitors can use it.</b> The official terms include travellers coming from overseas.</li>'
        f'<li><b>The cap is per person per trip.</b> Not per night; accommodation-only bookings get at most {_eko_y(KO["caps"][0][1])} off.</li>'
        "<li><b>Book only through the official lists.</b> Agoda, Booking.com and KKday aren't on the official list.</li>"
        '<li><b>Sign at check-in.</b> The discount only counts once you sign the usage certificate.</li>'
        '</ul></div>'
      + '<h2>Stay dates and when sales start</h2>'
      + '<div class="tw"><table><thead><tr><th></th><th>Stay period</th><th>Sales start</th></tr></thead><tbody>'
      + ''.join(f'<tr><td>{_eko_wave(w["name"])}</td><td>Check-in {_eko_ymd(_alp_d(w["stay_from"]))} to check-out {_eko_ymd(_alp_d(w["stay_to"]))}</td>'
                f'<td>From {_eko_ymd(_alp_d(w["sale"]))}, seller by seller</td></tr>' for w in KO['waves'])
      + '</tbody></table></div>'
      + '<p>Each accommodation and travel agency starts selling on a different day, and sales stop when the budget runs out. '
        'The organisers ask people not to phone before sales start. '
        f'({_eko_lk(KO["src"]["site"], "Official campaign site", ", in Japanese")})</p>'
      + f'<h2>How much you save</h2><p>{KO["rate"]}% off the travel or accommodation price, up to the caps below. '
        'Each cap applies once per travel contract, per person, however many nights you stay.</p>'
      + _eko_cap_tbl
      + f'<p>For example, accommodation only: {_eko_ex_txt}.</p>'
      + '<h2>Where to book</h2>'
      + '<p>The official site lists three ways: book directly with a participating accommodation (by phone or on its website), through a '
        'participating travel agency, or on a participating booking site (OTA). In every case, choose a plan whose name includes '
        f'{_eko_ja("熊本ふっこう応援割")}.</p>'
      + f'<h3>Booking sites</h3><p>All {len(KO["ota"])} on the official list are Japanese websites or Japanese companies. '
        + ((f'For {_eko_wn}, '
            + '; '.join(([f'{_eko_and(_eko_w2open)} {"has" if len(_eko_w2open) == 1 else "have"} started selling'] if _eko_w2open else [])
                        + ([f'{_eko_and(_eko_w2out)} {"has" if len(_eko_w2out) == 1 else "have"} already sold out'] if _eko_w2out else []))
            + '. The table shows when the others start.')
           if _eko_w2open or _eko_w2out else f'For {_eko_wn}, every site on the official list still shows {_eko_ja("販売前")} (not on sale yet).')
        + '</p>'
      + _eko_ota_tbl
      + f'<p>({_eko_lk(KO["src"]["ota"], "Official booking-site list", ", in Japanese")}; check each site for the latest status)</p>'
      + f'<h3>Booking directly with an accommodation</h3><p>There are {_eko_H["count"]:,} participating accommodations, including in '
        'Kumamoto City, Aso, Minamioguni (where Kurokawa Onsen is), Hitoyoshi and Amakusa. '
        f'In {_eko_w1n}, {_eko_H["w1_soldout"]} of them sold out. In {_eko_wn}, {_eko_H["w2_on"]} are on sale, {_eko_H["w2_soldout"]} have sold out, '
        f'{_eko_H["w2_dated"]} have announced a sale date, and {_eko_H["w2_none"]} have not yet listed a {_eko_wn} status. '
        f'({_eko_lk(KO["src"]["hotel"], "Official accommodation list", ", in Japanese")}, checked {_eko_ck})</p>'
      + '<h3>Travel agencies</h3><p>All the agencies on the list are Japanese, mostly in Kumamoto Prefecture and elsewhere in Kyushu. '
        f'({_eko_lk(KO["src"]["agency"], "Official travel agency list", ", in Japanese")})</p>'
      + '<h2>At check-in</h2><p>The official site says you must sign the usage certificate when you check in for the discount to apply.</p>'
      + "<h2>What the official site doesn't say, or says differently</h2><ul class=\"pick\">" + ''.join(_eko_unk) + '</ul>'
      + (f'<p>Often looked at for the same trip: {_eko_and(_eko_also)}.</p>' if _eko_also else '')
      + faq_visible(_eko_faq, 'FAQ')
      + '<p class="disc">Based on Kumamoto Prefecture and the official Kumamoto Fukko Oenwari campaign site, checked on '
        f'{_eko_ck}. ({_eko_lk(KO["src"]["pref"], "Kumamoto Prefecture notice", ", in Japanese")})</p>'
      + en_foot())
    pages.append(('/en/kumamoto/ouenwari/', 0.6))
