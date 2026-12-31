# page: /japan-fukubukuro/ | Lucky bags (fukubukuro): which ones visitors can buy in store | Shopping
# 日本福袋英文版。資料同 fukubukuro.json；「下一個時間點」與福袋季結束照中文頁的算法當場算。
# 中文的說明文字在這個檔翻成英文：店家以 key 對應（_EFK），查不到清單與時間點以中文字串對應，對不到的那一項英文頁先不放。
# _EFK_OF 是翻譯當時 fukubukuro.json（不含 _ 開頭的註解與 checked）的雜湊：中文改了會印「英文版待更新」。
# 一晚怎麼排、FAQ 是中文頁 gen.py 裡寫死的段落，照翻；改了中文那段要記得一起改。中文版沒有平台商品，英文版也不放。
if 'FKB' in globals():
    _EFK_OF = '9b824b8e'
    _efk_src = {k: v for k, v in FKB.items() if not k.startswith('_') and k != 'checked'}
    _efk_h = hashlib.sha1(json.dumps(_efk_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _efk_h != _EFK_OF:
        _en_todo.append(f'福袋：fukubukuro.json 改過（新雜湊 {_efk_h}），對照 en_pages/japan-fukubukuro.py 更新英文後改 _EFK_OF')

    # key → 英文（walkin 有 when/how/price/rows/tip；其他只有 name/when/how/text）
    _EFK = {
     'misdo': {'name': 'Mister Donut', 'when': 'From Dec 28', 'how': 'Buy in store, while stocks last', 'price': '¥3,900 and ¥6,800',
               'rows': [('In-store sales', "From Mon, Dec 28, stores start selling one after another, while stocks last; each store's start date goes up on the official site on Dec 11"),
                        ('Online reservations', 'Through the official online ordering service, by region, 7:00 to 24:00 each day: Tokyo, Kanagawa, Chiba and Saitama Dec 13 to 14; '
                                                'Osaka, Kyoto, Hyogo and the rest of Kansai Dec 17 to 18; Hokkaido and Tohoku Dec 11 to 12; Fukuoka, Okinawa and the rest of '
                                                'Chugoku, Shikoku and Kyushu Dec 19 to 20'),
                        ('Pickup', "Reserved bags are picked up in store Dec 26 to 29; on Dec 26 and 27 stores don't sell bags, they only hand over reservations"),
                        ("What's inside", 'Donut exchange cards (good at any store in Japan until May 31, 2027) and goods')],
               'tip': ("Stores don't take reservations in person or by phone. The official site says online ordering has a guest option with no membership, "
                       "but it doesn't say whether you can pay from overseas.")},
     'komeda': {'name': "Komeda's Coffee", 'when': 'Jan 1 to 6', 'how': 'Buy in store; most stores take reservations in store first, paid on the spot',
                'price': 'Kotobuki (寿) from ¥8,100, Kei (慶) from ¥6,100 (varies by store)',
                'rows': [('On sale', 'Fri, Jan 1 to Wed, Jan 6, 2027, limited numbers, while stocks last'),
                         ('Reservations', 'Stores start taking them one after another from Nov 11: you fill in a form in store and pay on the spot. '
                                          'Whether a store takes reservations, and until when, varies'),
                         ('Note', 'The coffee tickets and New Year snack tickets in the bag can only be used at the store where you bought it; '
                                  'snack tickets are valid until May 31, 2027')],
                'tip': "The tickets only work at the store where you bought the bag, so if you won't be back at that store on your trip, you won't get to use them."},
     'disney': {'name': 'Disney Store', 'when': 'From Jan 1', 'how': "Buy the ¥4,000 bag in store; stores don't take reservations",
                'price': '¥4,000 in store; a ¥10,000 bag is also sold online',
                'rows': [('In-store sales', 'From Jan 1, 2027, stores start selling the ¥4,000 bag one after another, in limited numbers'),
                         ('Online reservations', 'From Nov 17, Disney Store Club premium members can reserve the ¥4,000 and ¥10,000 bags first; '
                                                 'general reservations open Dec 4 (¥4,000 bag only), with delivery planned for Dec 27'),
                         ('Note', "Stores don't take reservations; ask each store how it will sell them. Store hours over the New Year haven't been announced yet")]},
     'sbux': {'name': 'Starbucks', 'when': 'Lottery closed', 'how': 'Online store lottery only, delivered; not sold in stores',
              'text': ('The 2027 lucky bag costs ¥9,500. The online lottery ran Nov 4 to 15 and has closed; winners were emailed on Nov 25, payment is due by '
                       '23:59 on Dec 2, and bags are delivered Jan 1 to 7, 2027. Starbucks says it is only sold by lottery on its online store, not in stores.')},
     'poke': {'name': 'Pokémon Center', 'when': 'Lottery closed', 'how': 'Online lottery only; not sold in stores',
              'text': ('The Pika Pika Fuku Box 2027 (¥5,500) was only sold by lottery on the Pokémon Center online store, Oct 27 to Nov 2, and that has closed. '
                       "The official notice says it isn't sold at Pokémon Center or Pokémon Store shops.")},
     '3coins': {'name': '3COINS', 'when': 'Nov 18 to Dec 21', 'how': 'Online reservation and delivery only; not sold or picked up in stores',
                'text': ('The Crayon Shin-chan HAPPY BOX 2027 (¥3,850, silver and gold versions) can only be reserved on the official online store, PAL CLOSET, '
                         'from Nov 18 until 12:00 on Dec 21, with delivery from early January 2027. The official notice says stores '
                         "don't sell it and you can't pick it up in store.")},
     'tullys': {'name': "Tully's Coffee", 'when': 'Pickup Dec 11 to 17', 'how': 'Online reservation only, picked up at a chosen store',
                'text': ("The 2027 HAPPY BAG (¥5,500 and ¥10,000) is online reservation only, with pickup Dec 11 to 17, so the timing doesn't work "
                         "if you're in Japan for New Year.")},
     'takashimaya': {'name': 'Takashimaya',
                     'text': ('Shinjuku Takashimaya: Dec 31 10:00 to 18:00 (basement from 9:30), closed all day Jan 1 and 2, Jan 3 9:30 to 18:30. '
                              'For the lottery lucky bags shared by all its stores, you fill in an entry form in person at 11 stores on Jan 3 and 4; '
                              'the draw is by late January, and most prizes are experiences in Japan during 2027.')},
     'isetan': {'name': 'Isetan Shinjuku',
                'text': ('Dec 31 10:00 to 17:00, closed Jan 1, first sale on Jan 2 from 10:00 to 18:00: one of the few department stores open on Jan 2. '
                         'The online store is already taking pre-orders for 2027 lucky bags, which need an online membership and are delivered.')},
     'hankyu': {'name': 'Hankyu Umeda Main Store',
                'text': ('Dec 31 10:00 to 18:00 (basement from 9:30), closed all day Jan 1 and 2, first sale Jan 3 10:00 to 19:00 (basement from 9:30). '
                         "On Nov 13 the store announced that its online store had been shut down after unauthorized access, so this year's online lucky bags "
                         "are cancelled. Whether they'll be sold in store, and when, will be announced once decided.")},
     'daimaru-kyoto': {'name': 'Daimaru Kyoto',
                       'text': ("Closes at 18:00 on Dec 31, closed Jan 1 and 2, open from Jan 3. There's one way of buying that suits visitors: pay online, "
                                'then pick up at Umaimon-dokoro in the basement on Jan 3, 15:00 to 20:00. Orders close at 10:00 on Dec 26 (Japan time). '
                                "Orders go through the Daimaru Matsuzakaya online store; the lucky bag page doesn't say whether overseas credit cards work or whether a Japanese address is needed.")},
     'bic': {'name': 'Bic Camera', 'when': 'From 10:00 on Jan 1', 'how': 'Buy in store; popular boxes may need a numbered ticket',
             'price': 'For example ¥9,980 (Bluetooth earbuds and speaker, Gundam), ¥59,980 (Switch 2 console set), ¥129,800 (Surface Pro), all including tax',
             'rows': [('In-store sales', 'From 10:00 on Fri, Jan 1, 2027 at each store; some stores open at a different time on New Year\'s Day, and some reopen on a different day'),
                      ('Numbered tickets', 'Bic says it may hand out numbered tickets (整理券) for limited and popular items'),
                      ('Online lottery', 'The lottery on Bic Camera.com has closed'),
                      ('Jan 1 to 3 extras', 'Extra points on selected items: up to 15% on cameras, earphones, alcohol and more, up to 20% on power banks and more (including the basic 10%); up to 8% on medicine and cosmetics'),
                      ('Hokkaido', 'On Jan 1, 9:30 to 16:00, a stand on the 1st floor of ES CON FIELD HOKKAIDO sells 20 kinds of boxes, 100 in total, cashless payment only (cards, e-money and so on)')],
             'tip': "Each store sells a different selection of boxes, so the one you want may not be at every store; Bic says to ask the store."},
     'yodobashi': {'name': 'Yodobashi Camera', 'when': 'From 8:00 on Jan 1', 'how': "Buy in store; most stores sell lucky boxes on New Year's Day",
                   'price': "The announcement doesn't give prices or contents for the boxes",
                   'rows': [("New Year's Day hours", 'Most stores, including Shinjuku West Exit main store, Akiba, Umeda, Kyoto, Sapporo and Hakata: Jan 1, 8:00 to 21:00. Chiba opens at 10:00; Keikyu Kamiooka is closed on Jan 1'),
                            ('Lucky box day', "The boxes (officially 'New Year\'s money boxes', お年玉箱) go on sale on Jan 1 at most stores; Sendai and Keikyu Kamiooka on Jan 2"),
                            ('Note', "Yodobashi says it may open earlier on New Year's Day depending on the situation; normal hours return on Jan 4")]},
     'donki': {'name': 'Don Quijote', 'when': 'From Jan 1 (to Jan 7 at Don Quijote, Jan 11 at MEGA Don Quijote)', 'how': 'Buy in store, while stocks last',
               'price': 'For example ¥3,300 (BOTANIST hair care set) and ¥165,000 (65-inch TV set), both including tax; the cheapest is a ¥1,000 (before tax) surprise bag',
               'rows': [('Which stores', 'About 400 Don Quijote and MEGA Don Quijote stores sell about 300 kinds of bags; about 850 stores across the group open on Jan 1 (some excluded, hours vary by store)'),
                        ('Price range', '¥1,000 to ¥1,000,000 before tax, with more than 140 kinds of electronics bags; the Louis Vuitton 7-piece set and the 65-inch TV set are order-only and limited nationwide'),
                        ('Note', 'The BOTANIST bag is first come first served, 10 per store and one per person; some bags have purchase limits'),
                        ('majica app', 'Buying a lucky bag as a majica app member from Jan 1 to 11 enters you in a draw for up to 12,200 points')]},
     'shimamura': {'name': 'Shimamura', 'when': 'HAPPY BAGs on sale now; lucky bags from the first sale', 'how': 'Buy in store',
                   'price': '¥1,100 to ¥5,500 including tax',
                   'rows': [('HAPPY BAG', 'On sale in store from Wed, Dec 16: clothes, socks, towels, bedding and everyday goods such as tissues'),
                            ('Lucky bags', "The official page says they go on sale at the first sale of the year (初売り): 31 kinds for women, men, kids and underwear. "
                                           "Character bags are only listed as 'character', without saying which characters"),
                            ('First sale date', "Neither the official site nor the flyer gives the date yet; check the store page before you go"),
                            ('Note', 'Shimamura says there is a per-person limit on lucky bags; details are on the first-sale flyer')]},
     '3coins-hatsuuri': {'name': '3COINS (no lucky bags in store, 20% off selected items)', 'when': 'Jan 1 to 3', 'how': 'Buy selected items in store; not a storewide sale',
                         'price': 'Examples, tax included: umbrella sleeve, USB-C cable, hair-drying cap or mini spray bottle ¥264; mini toy camera ¥2,200',
                         'rows': [('First sale', 'Fri, Jan 1 to Sun, Jan 3, 2027: 20% off selected best sellers, both in store and on the official online store'),
                                  ('Online-only coupon', 'Dec 30 to Jan 3: ¥500 off ¥3,000 or more (tax included), only on the official online store PAL CLOSET, not in stores'),
                                  ('Good to know', "Stock, opening days and hours vary by store. For a shop inside a department store or mall, check that building's notice first")]},
     'uniqlo': {'name': 'UNIQLO (no lucky bags, a free gift instead)', 'when': 'Jan 1 to 3', 'how': 'Free gift when you spend ¥10,000 or more, first come first served each day',
                'price': 'Not a lucky bag: spend ¥10,000 or more and get a furoshiki wrapping cloth and 2 towels',
                'rows': [('New Year sale', 'Fri, Jan 1 to Sun, Jan 3, 2027: spend ¥10,000 or more in store and get one set, first come first served each day until that day\'s gifts run out, one set per person, no choice of pattern'),
                         ('Year-end sale', "Dec 30 to 31: spend ¥10,000 or more for a 'cushion blanket' that works as a cushion or a blanket"),
                         ("New Year's Day", "UNIQLO says most stores are closed on New Year's Day; check store hours on the store page")],
                'tip': "UNIQLO's wording is '10,000円以上ご購入' and doesn't say whether that's before or after tax, or whether a tax-free checkout counts; ask at the till."},
     'apple': {'name': 'Apple Store',
               'text': ("Last year's first sale ran Jan 2 to 5, and it wasn't a lucky bag: buying selected products got you an Apple Gift Card. "
                        "This year's dates haven't been announced yet.")},
    }
    _EFK_UNK = {
     '無印良品的福缶：2027 版還沒公布（網路商店 11/11 起停站中）': "MUJI's lucky tin (fukukan, 福缶): the 2027 version hasn't been announced (its online store has been down since Nov 11)",
     '三麗鷗：2027 版還沒公布': "Sanrio: the 2027 version hasn't been announced",
     'GU、ABC-MART、KIDDY LAND：官方查不到近年的福袋公告，不代表沒有': "GU, ABC-MART and KIDDY LAND: we found no official lucky bag announcements for recent years, which doesn't mean there aren't any",
     '福袋能不能免稅：上面每一家的官方頁都沒寫': 'Whether lucky bags are tax-free: none of the official pages above say',
     'Mister Donut 網路預約的訪客訂單能不能用海外信用卡：官方沒寫': "Whether Mister Donut's online guest orders accept overseas credit cards: not stated",
    }
    _EFK_EV = {
     '3COINS 蠟筆小新 HAPPY BOX 開放網路預約（只宅配）': '3COINS Crayon Shin-chan HAPPY BOX opens for online reservations (delivery only)',
     '星巴克寄出中獎信': 'Starbucks emails lottery winners',
     'Disney Store 網路一般預約開始': 'Disney Store general online reservations open',
     'Mister Donut 公布各店開賣日，北海道、東北開始網路預約': "Mister Donut posts each store's start date; online reservations open for Hokkaido and Tohoku",
     'Mister Donut 東京、神奈川、千葉、埼玉開放網路預約（到 12/14）': 'Mister Donut online reservations open for Tokyo, Kanagawa, Chiba and Saitama (until Dec 14)',
     '大丸京都「網路付款、1/3 店頭取貨」訂購頁上線': "Daimaru Kyoto's 'pay online, pick up in store on Jan 3' order page goes live",
     'Mister Donut 關西開放網路預約（到 12/18）': 'Mister Donut online reservations open for Kansai (until Dec 18)',
     '大丸京都「網路付款、1/3 店頭取貨」訂購 10:00 截止': "Daimaru Kyoto's 'pay online, pick up in store on Jan 3' orders close at 10:00",
     'Mister Donut 九州、沖縄、中四國開放網路預約（到 12/20）': 'Mister Donut online reservations open for Kyushu, Okinawa, Chugoku and Shikoku (until Dec 20)',
     'Mister Donut 店頭開賣（各店陸續）': 'Mister Donut in-store sales begin (store by store)',
     '友都八喜 8:00、Bic Camera 10:00 初賣；唐吉訶德約 400 家、Komeda、Disney Store 店頭開賣；UNIQLO 新年祭（多數店元旦休）；3COINS 指定商品 8 折（到 1/3）；多數百貨休館': "First sales at Yodobashi (8:00) and Bic Camera (10:00); in-store sales begin at about 400 Don Quijote stores, Komeda and Disney Store; UNIQLO New Year sale (most stores closed on New Year's Day); 20% off selected items at 3COINS (until Jan 3); most department stores are closed",
     'UNIQLO 年末祭滿 10,000 円送抱枕毯（到 12/31）': 'UNIQLO year-end sale: spend ¥10,000 for a free cushion blanket (until Dec 31)',
     '伊勢丹新宿 10:00 初賣': 'Isetan Shinjuku first sale at 10:00',
     '高島屋、阪急、大丸初賣；高島屋抽選福袋店頭應募（到 1/4）': "First sales at Takashimaya, Hankyu and Daimaru; in-store entries for Takashimaya's lottery bags (until Jan 4)",
     'Komeda 福袋販售最後一天': "Last day of Komeda's lucky bag sales",
    }

    _efk_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _efk_iso = _efk_today.isoformat()
    _EFK_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _efk_md(s):
        d = datetime.date.fromisoformat(s)
        return f'{_EFK_WD[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _efk_ok(s, where):
        if s['key'] not in _EFK:
            _en_todo.append(f'福袋：{where}「{s.get("name")}」（{s["key"]}）沒有英文')
            return False
        return True

    def _efk_lk(u, t):
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="ja">{html.escape(t)}</a>'

    _efk_W = [s for s in FKB['walkin'] if _efk_ok(s, '店頭')]
    _efk_ON = [s for s in FKB['online'] if _efk_ok(s, '網路')]
    _efk_DP = [s for s in FKB['dept'] if _efk_ok(s, '百貨')]
    _efk_EL = [s for s in FKB['elec_last'] if _efk_ok(s, '家電')]

    _efk_evs = []
    for _efk_e in FKB['events']:
        if _efk_e[1] not in _EFK_EV:
            _en_todo.append(f'福袋：時間點「{_efk_e[1]}」沒有英文')
            continue
        _efk_evs.append((_efk_e[0], _EFK_EV[_efk_e[1]]))
    _efk_next = [e for e in _efk_evs if e[0] >= _efk_iso]
    if _efk_iso > FKB['hide_after']:
        _efk_now = "This year's lucky bag season is over. Next year's bags are announced store by store in October and November."
    elif _efk_next:
        _efk_d0 = _efk_next[0][0]
        _efk_now = f'Today is {_efk_md(_efk_iso)}. Next up, on {_efk_md(_efk_d0)}: ' + '; '.join(t for d, t in _efk_next if d == _efk_d0) + '.'
        _efk_d1 = next((d for d, t in _efk_next if d != _efk_d0), None)
        if _efk_d1:
            _efk_now += f' Then on {_efk_md(_efk_d1)}: ' + '; '.join(t for d, t in _efk_next if d == _efk_d1) + '.'
    else:
        _efk_now = ''

    _efk_quick = ('<div class="tw qk"><table><thead><tr><th>Store</th><th>When</th><th>How to buy</th></tr></thead><tbody>'
        + ''.join(f'<tr><td>{html.escape(_EFK[s["key"]]["name"])}</td><td>{html.escape(_EFK[s["key"]]["when"])}</td>'
                  f'<td>{html.escape(_EFK[s["key"]]["how"])}</td></tr>' for s in _efk_W)
        + ''.join(f'<tr><td>{html.escape(_EFK[s["key"]]["name"])}</td><td>{html.escape(_EFK[s["key"]]["when"])}</td>'
                  f'<td class="xpay">{html.escape(_EFK[s["key"]]["how"])}</td></tr>' for s in _efk_ON)
        + '</tbody></table></div>'
        '<p class="disc">The ones in red are almost impossible for visitors to buy (online lottery or pre-order only, delivered to an address in Japan).</p>')

    def _efk_st(name):
        p = os.path.join('illust', name + '.svg')
        return f'<div class="ill sp">{open(p, encoding="utf-8").read()}</div>' if os.path.exists(p) else ''

    _EFK_STMAP = {'misdo': 'st/donut', 'komeda': 'st/cafe', 'disney': 'xmas/gift'}

    def _efk_walk(s):
        e = _EFK[s['key']]
        rows = [('Price', html.escape(e['price']))] + [(k, html.escape(v)) for k, v in e['rows']]
        links = _efk_lk(s['src'], 'Official notice (in Japanese)') + (_efk_lk(s['src2'], {'HAPPY BAG 頁': 'HAPPY BAG page (in Japanese)'}.get(s.get('src2_t'), 'Official PDF (in Japanese)')) if s.get('src2') else '')
        return (f'<section class="spot">{_efk_st(_EFK_STMAP.get(s["key"], "st/fukubukuro"))}<div><h3>{html.escape(e["name"])}: {html.escape(e["how"][0].lower() + e["how"][1:])}</h3>'
                + (f'<p class="ap">{html.escape(e["tip"])}</p>' if e.get('tip') else '')
                + f'<div class="memo"><b class="mt">{html.escape(e["name"])}</b><dl>'
                + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows)
                + f'</dl><p class="lk">{links}</p></div></div></section>')

    def _efk_card(s):
        e = _EFK[s['key']]
        links = _efk_lk(s['src'], 'Official site (in Japanese)') + (_efk_lk(s['src2'], 'Official notice (in Japanese)') if s.get('src2') else '')
        return (f'<div class="memo"><b class="mt">{html.escape(e["name"])}</b>'
                f'<p class="ap" style="font-size:.95rem;margin:0">{html.escape(e["text"])}</p>'
                f'<p class="lk">{links}</p></div>')

    _efk_y = str(int(FKB['hide_after'][:4]))
    _efk_faq = [
     (f'When do {_efk_y} lucky bags go on sale in Japan?',
      'It depends on the store. Ones you can buy in store: Mister Donut from Dec 28, store by store; Komeda\'s Coffee Jan 1 to 6; Disney Store from Jan 1; Yodobashi from 8:00 and Bic Camera from 10:00 on Jan 1; about 400 Don Quijote stores from Jan 1. '
      'Most department stores are closed on Jan 1: Isetan Shinjuku\'s first sale is on Jan 2, while Takashimaya, Hankyu and Daimaru only open on Jan 3.'),
     ('Can visitors buy a Starbucks lucky bag in Japan?',
      'Hardly. The Starbucks 2027 lucky bag is only sold by lottery on the Japanese online store and delivered, not sold in stores, and the lottery (Nov 4 to 15) has closed.'),
     ('Can I buy the Pokémon Center lucky box in store?',
      'No. The Pika Pika Fuku Box 2027 was only sold by online lottery on the Pokémon Center site, Oct 27 to Nov 2, which has closed. '
      "The official notice says it isn't sold at Pokémon Center or Pokémon Store shops."),
     ("Can I buy lucky bags at department stores on New Year's Day (Jan 1)?",
      'Mostly not. Shinjuku Takashimaya, Hankyu Umeda and Daimaru Kyoto are closed all day on Jan 1 and 2, with first sales on Jan 3; Isetan Shinjuku is closed on Jan 1 '
      'and has its first sale on Jan 2.'),
     ('Are lucky bags tax-free?',
      'None of the official pages for the stores on this page say whether lucky bags can be bought tax-free. Go by what the store tells you at the checkout.'),
     ('When are the Bic Camera and Yodobashi Camera lucky boxes on sale this year?',
      "Bic Camera sells its 2027 lucky boxes in store from 10:00 on Jan 1, and its online lottery has closed. Yodobashi's first sale starts at 8:00 on Jan 1, "
      "and most stores sell their boxes (お年玉箱) that day; Sendai and Keikyu Kamiooka on Jan 2."),
    ]
    _efk_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _efk_faq]},
                         ensure_ascii=False)
    _efk_srcs = ''.join(
        f'<li>{html.escape(_EFK[s["key"]]["name"])}: {_efk_lk(s["src"], s["src"].split("//")[1].split("/")[0])}</li>'
        for s in _efk_W + _efk_ON + _efk_DP + _efk_EL)
    _efk_unk = []
    for _efk_x in FKB['unknown']:
        if _efk_x not in _EFK_UNK:
            _en_todo.append(f'福袋：查不到清單「{_efk_x}」沒有英文')
            continue
        _efk_unk.append(_EFK_UNK[_efk_x])
    _efk_see = ''.join(
        f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
        for z, t, s in (('/japan-tax-free-2026/', "🧾 Japan's new tax-free system", 'Pay in full, get the tax back after you leave'),
                        ('/tokyo/christmas-market/', '🎄 Tokyo Christmas markets', 'If you arrive before New Year'),
                        ('/japan-coupon/', '🏷️ Shopping discounts in Japan', 'Coupons for visitors, store by store'))
        if z in EN_PAGES)

    write('en/japan-fukubukuro/index.html',
      en_head(f'Japan Lucky Bags (Fukubukuro) {_efk_y}: Which Visitors Can Buy in Store, and Which Are Online Lottery Only',
              f'Japanese lucky bags (fukubukuro) for {_efk_y}: Mister Donut from Dec 28, Komeda\'s Coffee Jan 1 to 6 and Disney Store from Jan 1 can be bought in store; '
              'Starbucks and Pokémon Center are online lottery only and closed; department stores are mostly shut on Jan 1, with first sales on Jan 2 (Isetan Shinjuku) '
              'or Jan 3 (Takashimaya, Hankyu); Yodobashi opens at 8:00 and Bic Camera at 10:00 on Jan 1.',
              '/japan-fukubukuro/', '<script type="application/ld+json">' + _efk_ld + '</script>')
      + en_topnav('/japan-fukubukuro/')
      + '<article class="art">'
      + f'<h1>Japan lucky bags {_efk_y}: the ones visitors can buy in store, and the ones that are online lottery only</h1>'
      + f'<p class="by">Updated {FKB["checked"]} · from each company\'s official site and announcements</p>'
      + '<p class="ap">If you\'re in Japan over New Year, you might want to join the rush for lucky bags (fukubukuro, 福袋), the sealed bags shops sell around New Year. '
        'But in recent years more and more of them have moved to online lotteries with home delivery. They aren\'t sold in stores at all, '
        'and without an address in Japan they are hard for visitors to get.</p>'
        f'<p class="ap">We went through the official sites of shops that visitors often go to and checked how each one sells its {_efk_y} bags. In short: '
        '<mark>Mister Donut, Komeda\'s Coffee and Disney Store sell them in store</mark>; '
        'Starbucks and Pokémon Center are online lottery only, and both have closed. Most department stores are closed on Jan 1, so their bags wait until Jan 2 or 3.</p>'
      + (f'<p class="sticky">{html.escape(_efk_now)}</p>' if _efk_now else '')
      + '<nav class="atoc"><b>On this page</b><ol>'
        '<li><a href="#all">At a glance</a></li>'
        '<li><a href="#pick">In Japan for New Year? How to plan it</a></li>'
        '<li><a href="#walkin">Bags you can buy in store</a></li>'
        '<li><a href="#dept">Department stores: mostly closed on Jan 1</a></li>'
        '<li><a href="#elec">Apple Store (last year)</a></li>'
        '<li><a href="#online">Online lottery or pre-order only</a></li>'
        '<li><a href="#faq">FAQ</a></li></ol></nav>'
      + '<h2 id="all">At a glance</h2>' + _efk_quick
      + '<h2 id="pick">In Japan for New Year? How to plan it</h2>'
      + '<ul class="pick">'
        '<li><b>Arriving Dec 28 to 31</b>: Mister Donut starts selling from Dec 28, store by store, while stocks last; each store\'s start date is announced on Dec 11. '
        'The donut exchange cards in the bag work at any store in Japan, so you can use them during your trip.</li>'
        '<li><b>On New Year\'s Day</b>: most department stores are closed, and so are most UNIQLO stores. Yodobashi opens at 8:00 and Bic Camera at 10:00 for their first sales, '
        'and Komeda\'s Coffee, Disney Store and Don Quijote also sell bags from Jan 1.</li>'
        '<li><b>Department stores on Jan 2</b>: Isetan Shinjuku\'s first sale starts at 10:00, one of the few on Jan 2; Takashimaya, Hankyu and Daimaru wait until Jan 3.</li>'
        '<li><b>Only in town for a day or two</b>: the coffee tickets in a Komeda bag only work at the store where you bought it, so skip it if you won\'t be back.</li>'
        '</ul>'
      + '<div class="tip"><b>Good to know</b>'
        '<p>None of the official pages say whether lucky bags can be bought tax-free; go by what the store tells you at the checkout.</p>'
        '<p>Most bags are sold while stocks last, and start times often vary from store to store, so check that store\'s notice before you go.</p></div>'
      + '<h2 id="walkin">Bags you can buy in store</h2>' + ''.join(_efk_walk(s) for s in _efk_W)
      + '<h2 id="dept">Department stores: mostly closed on Jan 1</h2>'
      + '<p class="ap">Every department store here that has announced its New Year hours is closed on Jan 1. They split into two groups: '
        'Isetan Shinjuku has its first sale on Jan 2, while Takashimaya, Hankyu Umeda and Daimaru are closed on Jan 1 and 2 and open on Jan 3.</p>'
      + '<div class="memos">' + ''.join(_efk_card(s) for s in _efk_DP) + '</div>'
      + '<h2 id="elec">Apple Store (last year)</h2>'
      + f'<p class="ap">Apple hasn\'t announced its {_efk_y} plans yet. Below is <mark>what it did last year</mark>; we\'ll update it once it announces.</p>'
      + '<div class="memos">' + ''.join(_efk_card(s) for s in _efk_EL) + '</div>'
      + '<h2 id="online">Online lottery or pre-order only</h2>'
      + '<p class="ap">These are only sold online this year, mostly with delivery to an address in Japan, so even if you are in Japan for New Year they are hard to get.</p>'
      + '<div class="memos">' + ''.join(_efk_card(s) for s in _efk_ON) + '</div>'
      + '<div id="faq"></div>' + faq_visible(_efk_faq, 'FAQ')
      + ('<details class="more"><summary>What we couldn\'t confirm</summary><ul>'
         + ''.join(f'<li>{html.escape(x)}</li>' for x in _efk_unk) + '</ul></details>' if _efk_unk else '')
      + '<details class="more"><summary>Sources (in Japanese)</summary><ul>' + _efk_srcs + '</ul></details>'
      + (f'<h2>See also</h2><div class="cities">{_efk_see}</div>' if _efk_see else '')
      + f'<p class="disc">The official pages are what count; this summary may miss something. Checked on {FKB["checked"]}; '
        'if a store changes anything later, this page may not catch up straight away.</p>'
      + '</article>'
      + en_foot())
    pages.append(('/en/japan-fukubukuro/', 0.6))
