# page: /tokyo/christmas-market/ | Tokyo Christmas markets: which need tickets, dates and how to buy | Winter and seasonal events
# 東京聖誕市集英文版。資料同 tokyo-xmas.json；日期、「今天開著的」、KKday 何時下架都照中文頁的算法當場算。
# 中文的說明文字在這個檔翻成英文：_ETX 以 json 的 short（中文短名）對應，對不到的市集英文頁先不放、印待更新。
# _ETX_OF 是翻譯當時 tokyo-xmas.json（不含 _ 開頭的註解與 checked）的雜湊：中文改了會印「英文版待更新」。
# 票價表、挑法、FAQ 是中文頁 gen.py 裡寫死的段落，照翻；改了中文那段要記得一起改。
# KKday 123906（新豐洲）、533823（芝公園）是中文頁本來就放的官方網路票，英文頁改連 kkday.com/en。
if 'TXM' in globals():
    _ETX_OF = '72204d73'   # 12/19：上野延長到 12/27、時段改官網新值（中英同步）
    _etx_src = {k: v for k, v in TXM.items() if not k.startswith('_') and k != 'checked'}
    _etx_h = hashlib.sha1(json.dumps(_etx_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _etx_h != _ETX_OF:
        _en_todo.append(f'東京聖誕市集：tokyo-xmas.json 改過（新雜湊 {_etx_h}），對照 en_pages/tokyo-christmas-market.py 更新英文後改 _ETX_OF')

    _ETX = {
     '新豐洲': {'short': 'Shin-Toyosu',
             'hours': '11:00 to 21:30 (16:00 on the first day, Nov 20), last entry 20:30',
             'station': "2 minutes' walk from Shin-Toyosu Station on the Yurikamome line, 3 minutes from Shijo-mae Station; 15 minutes from Toyosu Station on the Yurakucho line"},
     '芝公園': {'short': 'Shiba Park',
             'hours': '11:00 to 22:00 (16:00 on the first day, Dec 4), last entry 21:00',
             'station': "1 minute's walk from exit A6 of Onarimon Station on the Toei Mita line. The official site stresses that the nearest station is not Shibakoen Station"},
     '東京鐵塔': {'short': 'Tokyo Tower', 'name': 'Tokyo Tower Christmas Market',
              'where': "The square in front of Tokyo Tower's main entrance; about 5 minutes' walk from Akabanebashi Station",
              'hours': '12:00 to 22:00 (16:00 on Nov 13)',
              'desc': ("In the square right in front of Tokyo Tower's main entrance. It's a different event from the ticketed market at Shiba Park, "
                       "with different organizers, so don't mix them up.")},
     '晴空塔城': {'short': 'Tokyo Skytree Town', 'name': 'Tokyo Skytree Town Christmas Market',
              'where': 'Sky Arena, 4th floor, Tokyo Skytree Town (Solamachi)',
              'hours': '11:00 to 22:00 (last orders 21:00)',
              'desc': "In the Sky Arena on the 4th floor of Tokyo Skytree Town. This is its 11th year, and the theme is 'a Christmas market from a picture book'."},
     '上野': {'short': 'Ueno', 'name': 'Tokyo Christmas Advent, Ueno Park',
            'where': 'Hakama-goshi Plaza (next to Keisei Ueno Station) and Shinobazu Pond',
            'hours': ('Hakama-goshi Plaza 12:00 to 23:00 (until 20:00 on Dec 27); Shinobazu Pond from Nov 18, 15:00 to 22:00 on Dec 21 and Dec 22, '
                      '12:00 to 22:00 on other days (until 20:00 on Dec 27)'),
            'desc': ('Ueno Park has two areas: Hakama-goshi Plaza, next to Keisei Ueno Station, opens on Nov 6 and stays open until 11 pm; '
                     'the Shinobazu Pond area only opens on Nov 18. Both areas run until Dec 27. Hot drinks come in mugs made for the market, switching to paper cups only once the mugs run out.')},
     '六本木之丘': {'short': 'Roppongi Hills', 'name': 'Roppongi Hills Christmas Market',
               'where': 'O-yane Plaza, Roppongi Hills; Roppongi Station',
               'hours': '11:00 to 21:00',
               'desc': ('Its 20th year, with 10 stalls, including the long-established German Christmas shop Käthe Wohlfahrt. '
                        'Souvenir mugs are ¥1,700, and you can buy just the mug.')},
     '麻布台之丘': {'short': 'Azabudai Hills', 'name': 'Azabudai Hills Christmas Market',
               'where': 'Central Square, Azabudai Hills; Kamiyacho Station',
               'hours': '11:00 to 21:00 (the tree is lit until 23:00)',
               'desc': '19 stalls, mostly food and drink (15 food and drink, 4 shops). The roughly 10 m Christmas tree stays lit until 11 pm.'},
     '丸之內': {'short': 'Marunouchi', 'name': 'Marunouchi Christmas market (MARUNOUCHI BRIGHT HOLIDAY)',
             'where': 'Gyoko-dori and Marunouchi Naka-dori; Tokyo Station',
             'hours': '11:00 to 22:00',
             'desc': ('The wider event starts on Nov 12, but the tree and the market stalls only go up on Nov 27. '
                      'This year there are 15 stalls and Harry Potter-themed decorations.')},
     '惠比壽': {'short': 'Ebisu', 'name': 'Yebisu Garden Place Christmas Marché',
             'where': 'Clock Plaza; from Nov 27 also Chateau Plaza',
             'hours': 'Weekdays 17:00 to 20:00, weekends and holidays 12:00 to 20:00 (17:00 on Nov 14)',
             'desc': ('On weekdays it only opens at 5 pm and closes at 8 pm, the shortest weekday hours of these markets. '
                      'Chateau Plaza is added from Nov 27. It may be called off in rain or strong wind.')},
     '日比谷': {'short': 'Hibiya', 'name': 'Hibiya Christmas Market (Creema)',
             'where': 'Hibiya Arcade, B1, Tokyo Midtown Hibiya',
             'hours': '12:00 to 19:00 (planned)',
             'desc': ('In the basement of Tokyo Midtown Hibiya, with about 60 makers selling handmade goods, so it is more of a craft market. '
                      'Only six days: Dec 19 to 21 and Dec 23 to 25.')},
     '目黑': {'short': 'Meguro', 'name': 'Meguro Machikado heart&art Christmas',
            'where': 'STUDIO EASE Meguro (3-1-2 Nishi-Gotanda, Shinagawa), near Meguro Station',
            'hours': 'Dec 11 16:00 to 21:00, Dec 12 11:00 to 20:00, Dec 13 11:00 to 19:00',
            'fee': '¥1,500, free for junior high students and younger; ¥2,000 with a pet. Advance tickets are also sold on the official site',
            'desc': 'Only on for three days, Dec 11 to 13, near Meguro Station, with an eco-friendly theme.'},
     '橫濱紅磚倉庫': {'short': 'Yokohama Red Brick Warehouse', 'name': 'Yokohama Red Brick Warehouse Christmas Market',
                'hours': ('Nov 20 17:00 to 21:00; Nov 21 to Dec 4 11:00 to 21:00; from Dec 5 11:00 to 22:00 '
                          '(last orders always 30 minutes before closing)'),
                'price': ('General entry ¥500 on regular days and ¥1,000 on special days. '
                          'Priority entry from ¥2,000; premium lounge ¥15,000 to ¥40,000'),
                'how': ('General entry can be bought with cash at the main entrance; to pay by card or other methods, buy on Asoview (アソビュー！). '
                        'Priority entry and the lounges are for set dates, in limited numbers, and only sold in advance on Asoview.'),
                'free': ("Free for elementary school age and younger (with a parent), and until Dec 4 for junior high students and younger too; "
                         "Nov 25 is Yokohama citizens' appreciation day; part of the venue is a free area"),
                'desc': ('Tickets needed, but free for elementary school age and younger, and until Dec 4 for junior high students and younger too. '
                         'General entry can be bought with cash at the main entrance.')},
     '吉伊卡哇（幕張）': {'short': 'Chiikawa (Makuhari)', 'name': 'Chiikawa Christmas Market',
                  'where': ("Toyosuna Park, Chiba (in front of AEON MALL Makuhari New City), about 10 minutes' walk from "
                            'Makuhari-Toyosuna Station on the JR Keiyo line'),
                  'hours': '11:00 to 21:00, last entry slot 18:30 to 19:00',
                  'price': ('Adults (12 and over) ¥2,500 on weekdays, ¥2,800 on weekends and holidays; children (4 to 11) ¥1,200 / ¥1,400; '
                            'each adult can bring one child under 4 free'),
                  'how': ('Tickets are only sold on Asoview; the official site says there are no same-day tickets at the venue and none at convenience stores. '
                          'The lottery ran Oct 15 to 25, and first-come sales opened on Oct 31 at 12:00.'),
                  'status': "On 2026-11-13 the official site's ticket section showed tickets as sold out.",
                  'desc': 'In Makuhari, Chiba, not in Tokyo. Tickets are only sold on Asoview; none at the venue or at convenience stores.'},
    }
    _ETX_UNV = {
     '東京聖誕市集（新豐洲、芝公園）的當日券能不能付現金，官網沒寫；Q&A 裡的「現金或電子支付」講的是攤位。':
        "Whether same-day tickets for the Tokyo Christmas Market (Shin-Toyosu, Shiba Park) can be paid in cash: the official site doesn't say. The 'cash or e-money' in its Q&A is about the stalls.",
     '小學生票在 KKday 和全家有沒有賣，官網沒寫清楚；全家的公告只說小學生票不附馬克杯。':
        "Whether elementary school tickets are sold on KKday and at FamilyMart: the official site isn't clear. FamilyMart's notice only says that elementary school tickets don't include a mug.",
     '惠比壽與日比谷 Creema 市集的入場費，官方頁都沒寫。':
        "Entry fees for the Ebisu and Hibiya Creema markets: neither official page says.",
     '代代木公園今年有沒有聖誕市集：沒有找到 2026 年的官方公告，澀谷的聖誕活動官網還停在 2025 年。':
        "Whether Yoyogi Park has a Christmas market this year: we found no official announcement for 2026, and Shibuya's Christmas event site still shows 2025.",
     '明治神宮外苑：東京聖誕市集今年的會場只有新豐洲和芝公園，官網沒有特別寫外苑停辦，也沒有其他單位公告在外苑辦。':
        "Meiji Jingu Gaien: this year the Tokyo Christmas Market is only at Shin-Toyosu and Shiba Park. Its site doesn't specifically say Gaien is off, and no one else has announced a market there.",
    }

    _etx_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _etx_iso = _etx_today.isoformat()
    _ETX_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    _ETCM = TXM['tcm']
    _etx_vk = {v['key']: v for v in _ETCM['venues']}

    def _etx_ok(n):
        if n['short'] not in _ETX:
            _en_todo.append(f'東京聖誕市集：「{n["short"]}」沒有英文')
            return False
        return True

    def _etx_e(n, k):
        return _ETX[n['short']].get(k, '')

    def _etx_md(d):
        return f'{_ETX_WD[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _etx_d(s):
        return _en_md(s)

    def _etx_open(n, iso=None):
        iso = iso or _etx_iso
        return n['from'] <= iso <= n['to'] and iso not in n.get('off', [])

    def _etx_links(n):
        _m = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(n['map'])
        return (f'<p class="lk"><a href="{html.escape(_m)}" target="_blank" rel="nofollow noopener">Map</a>'
                f'<a href="{html.escape(n["src"])}" target="_blank" rel="nofollow noopener" hreflang="ja">Official site (in Japanese)</a></p>')

    def _etx_memo(title, n, rows):
        return (f'<div class="memo"><b class="mt">{html.escape(title)}</b><dl>'
                + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows)
                + '</dl>' + _etx_links(n) + '</div>')

    def _etx_free_rows(n):
        off = ''.join(f' (closed {_etx_d(x)})' for x in n.get('off', []))
        return [('Dates', f'{_etx_d(n["from"])} to {_etx_d(n["to"])}{off}'),
                ('Hours', html.escape(_etx_e(n, 'hours'))),
                ('Where', html.escape(_etx_e(n, 'where'))),
                ('Entry', 'Not stated on the official page' if '沒寫' in n['fee'] else 'Free')]

    _EMG, _EYK, _ECK = TXM['meguro'], TXM['yokohama'], TXM['chiikawa']
    _etx_all = ([dict(v, paid=True) for v in _ETCM['venues']]
                + [dict(n, paid=False) for n in TXM['free']]
                + [dict(n, paid=True) for n in (_EMG, _EYK, _ECK)])
    _etx_all = [n for n in _etx_all if _etx_ok(n)]
    _etx_F = {n['short']: n for n in TXM['free'] if n['short'] in _ETX}
    _etx_now = [_etx_e(n, 'short') for n in _etx_all if _etx_open(n)]
    _etx_soon = sorted([n for n in _etx_all if n['from'] > _etx_iso], key=lambda n: n['from'])
    if _etx_now:
        _etx_today_s = f'Open today ({_etx_md(_etx_today)}): {", ".join(_etx_now)}.'
    elif _etx_soon:
        _etx_today_s = f'No markets are open today ({_etx_md(_etx_today)}).'
    else:
        _etx_today_s = "This year's Christmas markets are all over. See you next year."
    if _etx_soon:
        _etx_s0 = _etx_soon[0]['from']
        _etx_today_s += f' Next to open, on {_etx_d(_etx_s0)}: ' + ', '.join(_etx_e(n, 'short') for n in _etx_soon if n['from'] == _etx_s0) + '.'
    _etx_season = _etx_iso <= TXM['hide_after']

    _etx_ck_sold = '售完' in _ECK.get('status', '')
    _etx_fee_lab = {'新豐洲': 'from ¥1,000', '芝公園': 'from ¥1,000', '目黑': '¥1,500', '橫濱紅磚倉庫': 'from ¥500',
                    '吉伊卡哇（幕張）': 'from ¥2,500' + (' (sold out)' if _etx_ck_sold else '')}
    _etx_rows = sorted([(n, _etx_fee_lab.get(n['short']) or ('Not stated' if '沒寫' in n.get('fee', '') else 'Free')) for n in _etx_all],
                       key=lambda r: r[0]['from'])
    _etx_quick = ('<div class="tw qk"><table><thead><tr><th>Market</th><th>Dates</th><th>Entry</th></tr></thead><tbody>'
        + ''.join(f'<tr><td>{html.escape(_etx_e(n, "short"))}' + (' <span class="xdot" title="Open today">●</span>' if _etx_open(n) else '')
                  + f'</td><td>{_etx_d(n["from"])} to {_etx_d(n["to"])}</td>'
                  + ('<td class="xpay">' if f[0] in '¥f' else '<td>') + f'{html.escape(f)}</td></tr>'
                  for n, f in _etx_rows)
        + '</tbody></table></div>'
        '<p class="disc"><span class="xdot">●</span> means open today (Japan time).</p>')

    _etx_fee = (
        '<div class="tw qk" style="max-width:520px"><table><thead><tr><th>Day of entry</th><th>Adults</th><th>Elementary school</th></tr></thead><tbody>'
        '<tr><td>Weekdays</td><td>¥1,000</td><td>¥500</td></tr>'
        '<tr><td>Weekends and national holidays</td><td>¥1,500</td><td>¥500</td></tr>'
        '<tr><td>Dec 24 and 25</td><td>¥2,000</td><td>¥1,000</td></tr>'
        '</tbody></table></div>'
        '<p class="disc">Adults means junior high school age and over; preschoolers are free. At Shin-Toyosu, Nov 23 (Labor Thanksgiving Day) is charged at the holiday price.</p>')
    _etx_venues = '<div class="memos">' + ''.join(
        _etx_memo(f'{_etx_e(v, "short")} venue', v,
                  [('Dates', f'{_etx_d(v["from"])} to {_etx_d(v["to"])}'),
                   ('Hours', html.escape(_etx_e(v, 'hours'))),
                   ('Getting there', html.escape(_etx_e(v, 'station')))])
        for v in _ETCM['venues'] if v['short'] in _ETX) + '</div>'

    _etx_kk = []
    if _etx_season:
        for _etx_v in _ETCM['venues']:
            if _etx_iso > _etx_v['to'] or _etx_v['short'] not in _ETX:
                continue
            _etx_id = _etx_v['kkday'].rstrip('/').split('/')[-1]
            if _etx_id not in ('123906', '533823'):
                _en_todo.append(f'東京聖誕市集：KKday 商品換成 {_etx_id}，英文頁先不放')
                continue
            _etx_kk.append({'provider': 'kkday', 'id': _etx_id, 'url': f'https://www.kkday.com/en/product/{_etx_id}',
                            'name': f'Tokyo Christmas Market tickets with mug: {_etx_e(_etx_v, "short")}',
                            'area': f'{_etx_e(_etx_v, "short")}, Tokyo', 'note': ''})
    _etx_ad = (adbox_tickets(_etx_kk, 'en_tokyo-xmas', 'Tokyo Christmas Market tickets on KKday',
                             'The only official online sales: pick a date and a 30-minute entry slot',
                             "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _etx_kk else '')

    def _etx_sec(ill, title, inner):
        p = os.path.join('illust', 'xmas', ill + '.svg')
        im = f'<div class="ill sp">{open(p, encoding="utf-8").read()}</div>' if os.path.exists(p) else ''
        return f'<section class="spot">{im}<div><h3>{html.escape(title)}</h3>{inner}</div></section>'

    def _etx_ill(name, cls):
        p = os.path.join('illust', 'xmas', name + '.svg')
        return f'<div class="{cls}">{open(p, encoding="utf-8").read()}</div>' if os.path.exists(p) else ''

    def _etx_free_sec(ill, title, keys):
        ns = [_etx_F[k] for k in keys if k in _etx_F]
        if not ns:
            return ''
        if len(ns) == 1:
            n = ns[0]
            return _etx_sec(ill, title, f'<p class="ap">{html.escape(_etx_e(n, "desc"))}</p>'
                            + _etx_memo(_etx_e(n, 'short'), n, _etx_free_rows(n)))
        return _etx_sec(ill, title,
                        ''.join(f'<p class="ap"><b>{html.escape(_etx_e(n, "short"))}.</b> {html.escape(_etx_e(n, "desc"))}</p>' for n in ns)
                        + (_etx_extra.get(title, ''))
                        + '<div class="memos">' + ''.join(_etx_memo(_etx_e(n, 'short'), n, _etx_free_rows(n)) for n in ns) + '</div>')

    _etx_extra = {
     'Roppongi Hills and Azabudai Hills': '<p class="ap">Both official sites say queues may be limited when it\'s busy, so on weekend evenings go early.</p>',
     'Around Tokyo Station: Marunouchi and Hibiya': ('<p class="ap">Hibiya\'s official notice says it closes at 19:00 (planned), while Marunouchi stays open until 22:00, '
                                                     'so if you do both on the same day, go to Hibiya first.</p>'),
    }

    _esv, _esh = _etx_vk.get('shintoyosu'), _etx_vk.get('shiba')
    _ett, _erp = _etx_F.get('東京鐵塔'), _etx_F.get('六本木之丘')
    _etx_faq = [
     ('Do Tokyo Christmas markets need tickets?',
      'Most don\'t. The ones you pay to enter are the two venues of the "Tokyo Christmas Market", Shin-Toyosu and Shiba Park (adults from ¥1,000 on weekdays), '
      f'and the three-day Meguro Machikado market ({_ETX["目黑"]["fee"]}). The official sites for the markets at Tokyo Tower, Roppongi Hills, Azabudai Hills, '
      'Tokyo Skytree Town, Ueno and Marunouchi all say entry is free.'),
     ('Where do I buy Tokyo Christmas Market tickets?',
      'Online, only KKday sells them (the organizers\' and KKday\'s press releases both say so). Advance tickets are also sold on the multi-function machines '
      'at FamilyMart convenience stores. You choose a date and a 30-minute entry slot, and tickets can\'t be cancelled or changed. There are also same-day '
      'tickets at the venue at the same price, while they last; when it\'s crowded, same-day entry may be limited first.'),
    ]
    if _esv and _esh:
        _etx_faq.append(('What is the difference between the Shin-Toyosu and Shiba Park venues?',
          f'Same organizers, same prices. Shin-Toyosu opens on {_etx_d(_esv["from"])}, with last entry at 20:30; Shiba Park only opens on {_etx_d(_esh["from"])}, '
          'with last entry at 21:00. Shin-Toyosu is by Shin-Toyosu Station on the Yurikamome line, and Shiba Park by Onarimon Station on the Toei Mita line; '
          'the official site points out that the nearest station is not Shibakoen Station.'))
    _etx_faq += [
     ('Is the Shiba Park market the same as the Tokyo Tower Christmas market?',
      'No. The Shiba Park one is the ticketed Tokyo Christmas Market, in the square in front of Onarimon Station, opening on Dec 4. '
      'The one in front of Tokyo Tower\'s main entrance is run by different organizers, opens on Nov 13, and its official site says entry is free.'),
     ('How do I get the Tokyo Christmas Market mug?',
      'Adult advance tickets come with a mug (both KKday and FamilyMart say so); elementary school tickets don\'t. '
      'At Roppongi Hills and Azabudai Hills, souvenir mugs are sold separately: the official sites say ¥1,700 for the mug alone.'),
     ('Is there a Christmas market at Jingu Gaien this year?',
      'The 2026 Tokyo Christmas Market is only at Shin-Toyosu and Shiba Park, and its site doesn\'t list Jingu Gaien. The site doesn\'t specifically '
      'say Gaien is off, and we haven\'t found anyone else announcing a market there.'),
     ('Does the Yokohama Red Brick Warehouse Christmas Market need a ticket?',
      f'Yes. {_ETX["橫濱紅磚倉庫"]["price"]}. {_ETX["橫濱紅磚倉庫"]["how"]} {_ETX["橫濱紅磚倉庫"]["free"]}.'),
     ('Can I still get tickets for the Chiikawa Christmas Market?',
      f'It is in Makuhari, Chiba, not in Tokyo. {_ETX["吉伊卡哇（幕張）"]["how"]} {_ETX["吉伊卡哇（幕張）"]["status"]}'),
    ]
    _etx_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _etx_faq]},
                         ensure_ascii=False)

    _etx_srcs = ''.join(
        f'<li>{html.escape(_etx_e(n, "short"))}: <a href="{html.escape(n["src"])}" rel="nofollow noopener" target="_blank" hreflang="ja">'
        f'{html.escape(n["src"].split("//")[1].split("/")[0])}</a></li>'
        for n in _etx_all)
    _etx_srcs += (f'<li>How tickets are sold: <a href="{html.escape(_ETCM["src_kkday_pr"])}" rel="nofollow noopener" target="_blank" hreflang="ja">KKday press release</a>, '
                  f'<a href="{html.escape(_ETCM["src_famima"])}" rel="nofollow noopener" target="_blank" hreflang="ja">FamilyMart sales notice</a>, '
                  f'<a href="{html.escape(_ETCM["src_faq"])}" rel="nofollow noopener" target="_blank" hreflang="ja">Tokyo Christmas Market Q&amp;A</a> (all in Japanese)</li>')
    _etx_unv = []
    for _etx_x in TXM['unverified']:
        if _etx_x not in _ETX_UNV:
            _en_todo.append(f'東京聖誕市集：查不到清單「{_etx_x}」沒有英文')
            continue
        _etx_unv.append(_ETX_UNV[_etx_x])

    _etx_picks = ''
    if _erp and '麻布台之丘' in _etx_F:
        _etx_picks += (f'<li><b>No entry fees</b>: do Roppongi Hills and Azabudai Hills on the same evening. Both open on {_etx_d(_erp["from"])} and run until 9 pm, '
                       'and the roughly 10 m tree at Azabudai Hills stays lit until 11 pm, so you can see it last.</li>')
    _etx_picks += ('<li><b>A big German-style market</b>: Shin-Toyosu or Shiba Park. Weekdays are the best value (¥1,000 for adults); '
                   'on Dec 24 and 25 it goes up to ¥2,000.</li>')
    if _ett and _esh:
        _etx_picks += (f'<li><b>With a look at Tokyo Tower</b>: the free market in front of the tower\'s main entrance opens on {_etx_d(_ett["from"])}; '
                       f'from {_etx_d(_esh["from"])} the Shiba Park venue nearby is open too, so you can do both in one evening.</li>')
    _etx_picks += ('<li><b>With children</b>: the Yokohama Red Brick Warehouse market is free for elementary school age and younger, '
                   'and until Dec 4 for junior high students and younger too.</li>'
                   '<li><b>If you like handmade things</b>: the Creema market in Hibiya, with about 60 makers, but only on six days: Dec 19 to 21 and Dec 23 to 25.</li>')

    _etx_see = ''.join(
        f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
        for z, t, s in (('/hakodate/christmas-fantasy/', '🎄 Hakodate Christmas Fantasy', 'A tree on the water and fireworks every night'),
                        ('/japan-seasonal-event/', '🎄 Christmas events in Japan', 'Disney, USJ and city illuminations'),
                        ('/tokyo/subway-ticket/', '🚇 Tokyo Subway Ticket', 'Onarimon, Kamiyacho and Roppongi are all on it'))
        if z in EN_PAGES)
    _EGAR = _etx_ill('garland', 'ill gar')
    _ery = TXM['tcm']['venues'][0]['from'][:4]

    write('en/tokyo/christmas-market/index.html',
      en_head(f'Tokyo Christmas Markets {_ery}: Shin-Toyosu and Shiba Park Tickets, Free Markets at Tokyo Tower, Roppongi and Ueno',
              f'Tokyo Christmas markets {_ery}: prices and how to buy tickets for the paid Shin-Toyosu and Shiba Park venues (KKday, FamilyMart, 30-minute slots), '
              'dates and hours of the free markets at Tokyo Tower, Roppongi Hills, Azabudai Hills, Skytree Town, Ueno, Marunouchi and Ebisu, '
              'plus the ticketed Yokohama Red Brick Warehouse and Chiikawa markets.',
              '/tokyo/christmas-market/', '<script type="application/ld+json">' + _etx_ld + '</script>')
      + en_topnav('/tokyo/christmas-market/')
      + '<article class="art xm">'
      + f'<h1>Tokyo Christmas markets {_ery}: {len(_etx_all)} markets, their dates and tickets, and how to plan an evening</h1>'
      + f'<p class="by">Updated {TXM["checked"]} · from each organizer\'s and venue\'s official site</p>'
      + _etx_ill('hero', 'ill hero')
      + '<p class="ap">From mid-November, little wooden huts, mulled wine and Christmas trees pop up in squares across Tokyo. '
        f'This page collects the dates, tickets and transport for {len(_etx_all)} Christmas markets in and around Tokyo this year, each checked against the organizer\'s or venue\'s official site.</p>'
      + '<p class="ap">In short: <mark>most markets are free to enter</mark>; you only pay for food and drink. '
        'The ones to buy tickets for in advance are the two "Tokyo Christmas Market" venues, Shin-Toyosu and Shiba Park, which are only sold online through KKday.</p>'
      + f'<p class="sticky">{html.escape(_etx_today_s)}</p>'
      + '<nav class="atoc"><b>On this page</b><ol>'
        '<li><a href="#all">All markets at a glance</a></li>'
        '<li><a href="#pick">If you only have one evening</a></li>'
        '<li><a href="#tcm">Ticketed: Shin-Toyosu and Shiba Park</a></li>'
        '<li><a href="#free">Free markets, by area</a></li>'
        '<li><a href="#other">Outside Tokyo, or only a few days</a></li>'
        '<li><a href="#faq">FAQ</a></li></ol></nav>'
      + '<h2 id="all">All markets at a glance</h2>' + _etx_quick
      + _EGAR
      + '<h2 id="pick">If you only have one evening</h2>'
      + f'<ul class="pick">{_etx_picks}</ul>'
      + _EGAR
      + '<h2 id="tcm">Ticketed: the Tokyo Christmas Market (Shin-Toyosu, Shiba Park)</h2>'
      + '<section class="spot">' + _etx_ill('market', 'ill sp')
      + '<div><p class="ap">This is the one big market this year where you need to think about tickets. There are two venues: '
        + (f'Shin-Toyosu opens first, on {_etx_d(_esv["from"])}, and Shiba Park on {_etx_d(_esh["from"])}. ' if _esv and _esh else '')
        + 'Same organizers, same prices, and re-entry is allowed.</p>'
        '<p class="ap">Watch out with the Shiba Park venue: take the Toei Mita line to <mark>Onarimon Station</mark>; the official site points out that the nearest station '
        'is not Shibakoen Station. It is also a different event from the free market in front of Tokyo Tower, so don\'t go to the wrong one.</p></div></section>'
      + _etx_fee + _etx_venues
      + '<h3>How to buy</h3>'
      + '<ol class="flow">'
        '<li>On KKday, choose the venue, the date and a 30-minute entry slot. You can also buy at the multi-function machines in FamilyMart convenience stores.</li>'
        '<li>You get an e-ticket with a QR code. It can\'t be cancelled, and the date and number of people can\'t be changed.</li>'
        '<li>At your time slot, show the QR code at the venue\'s reservation entrance.</li>'
        '</ol>'
      + '<div class="tip"><b>Good to know</b>'
        '<p>Without an advance ticket you can buy a same-day ticket at the venue for the same price, but only while they last, and when it\'s crowded same-day entry is limited first. '
        'For weekends and the days around Christmas, buy ahead.</p>'
        '<p>Adult advance tickets come with a mug made for the market; elementary school tickets don\'t. As for how long to stay, the official Q&amp;A says 3 hours and KKday\'s press release says 2.</p></div>'
      + _etx_ad
      + _EGAR
      + '<h2 id="free">Free markets, by area</h2>'
      + '<p class="ap">Grouped by area, so the markets in one group can share an evening. '
        'The Ebisu and Hibiya official pages don\'t mention an entry fee; all the others say entry is free.</p>'
      + _etx_free_sec('tower', 'Shiba Park area: Tokyo Tower Christmas Market', ['東京鐵塔'])
      + _etx_free_sec('hills', 'Roppongi Hills and Azabudai Hills', ['六本木之丘', '麻布台之丘'])
      + _etx_free_sec('station', 'Around Tokyo Station: Marunouchi and Hibiya', ['丸之內', '日比谷'])
      + _etx_free_sec('panda', 'Ueno Park', ['上野'])
      + _etx_free_sec('skytree', 'Tokyo Skytree Town', ['晴空塔城'])
      + _etx_free_sec('ebisu', 'Yebisu Garden Place', ['惠比壽'])
      + _EGAR
      + '<h2 id="other">Outside Tokyo, or only on for a few days (tickets needed)</h2>'
      + ('' if '目黑' not in _ETX else _etx_sec('eco', _ETX['目黑']['name'],
             f'<p class="ap">{html.escape(_ETX["目黑"]["desc"])}</p>'
             + _etx_memo('Meguro', _EMG, [('Dates', f'{_etx_d(_EMG["from"])} to {_etx_d(_EMG["to"])}'),
                                         ('Hours', html.escape(_ETX['目黑']['hours'])),
                                         ('Where', html.escape(_ETX['目黑']['where'])),
                                         ('Tickets', html.escape(_ETX['目黑']['fee']))])))
      + _etx_sec('brick', _ETX['橫濱紅磚倉庫']['name'],
             f'<p class="ap">{html.escape(_ETX["橫濱紅磚倉庫"]["desc"])}</p>'
             + _etx_memo('Yokohama Red Brick Warehouse', _EYK, [('Dates', f'{_etx_d(_EYK["from"])} to {_etx_d(_EYK["to"])}'),
                                                ('Hours', html.escape(_ETX['橫濱紅磚倉庫']['hours'])),
                                                ('Tickets', html.escape(_ETX['橫濱紅磚倉庫']['price'])),
                                                ('Special days', ', '.join(_etx_d(x) for x in _EYK['special'])),
                                                ('How to buy', html.escape(_ETX['橫濱紅磚倉庫']['how'])),
                                                ('Free', html.escape(_ETX['橫濱紅磚倉庫']['free']))]))
      + _etx_sec('gift', 'Chiikawa Christmas Market (Makuhari, Chiba)',
             f'<p class="ap">{html.escape(_ETX["吉伊卡哇（幕張）"]["desc"])} <mark>{html.escape(_ETX["吉伊卡哇（幕張）"]["status"])}</mark></p>'
             + _etx_memo('Chiikawa (Chiba)', _ECK, [('Dates', f'{_etx_d(_ECK["from"])} to {_etx_d(_ECK["to"])}'),
                                                    ('Hours', html.escape(_ETX['吉伊卡哇（幕張）']['hours'])),
                                                    ('Where', html.escape(_ETX['吉伊卡哇（幕張）']['where'])),
                                                    ('Tickets', html.escape(_ETX['吉伊卡哇（幕張）']['price']))]))
      + _EGAR
      + '<div id="faq"></div>' + faq_visible(_etx_faq, 'FAQ')
      + ('<details class="more"><summary>What we couldn\'t confirm</summary><ul>'
         + ''.join(f'<li>{html.escape(x)}</li>' for x in _etx_unv) + '</ul></details>' if _etx_unv else '')
      + '<details class="more"><summary>Sources (in Japanese)</summary><ul>' + _etx_srcs + '</ul></details>'
      + (f'<h2>See also</h2><div class="cities">{_etx_see}</div>' if _etx_see else '')
      + f'<p class="disc">The official pages are what count; this summary may miss something. Checked on {TXM["checked"]}; '
        'if organizers change anything later, this page may not catch up straight away.</p>'
      + '</article>'
      + en_foot(bool(_etx_ad)))
    pages.append(('/en/tokyo/christmas-market/', 0.6))
