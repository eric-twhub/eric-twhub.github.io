# page: /japan-disney-dpa/ | Tokyo Disney Premier Access: prices, buying and refunds | Tickets and attractions
# 迪士尼尊享卡（DPA）頁英文版。資料同 dpa.json；價格、期間、上下架跟中文版用同一份 _dp_items（有 to 過期自動不顯示），頂部價格範圍沿用中文版算的。
# 設施、表演名稱用官方英文名（_EDP_NAME，以中文名對應）。_EDP_SKIP 是還沒確認官方英文名的項目：英文表格先不列、只在表下寫還有幾項，
# 確認英文名後移進 _EDP_NAME。兩邊都沒有的新項目會印「英文版待更新」。
# _EDP_OF 是翻譯當時 dpa.json（不含 checked、items 與 _ 開頭的說明欄）的雜湊；items 的增減由上面的名稱對照把關。
# 中文版沒有商品版位，英文版也不放。
if 'DPA' in globals() and '_dp_items' in globals():
    _EDP_OF = '3f419c70'
    _EDP_NAME = {
     '美女與野獸「城堡奇緣」': 'Enchanted Tale of Beauty and the Beast',
     '杯麵歡樂之旅': 'The Happy Ride with Baymax',
     '飛濺山': 'Splash Mountain',
     '巨雷山': 'Big Thunder Mountain',
     '小熊維尼獵蜜記': "Pooh's Hunny Hunt",
     '怪獸電力公司「迷藏巡遊車」': 'Monsters, Inc. Ride & Go Seek!',
     '幽靈公館': 'Haunted Mansion',
     '迪士尼眾彩交融': 'Disney Harmony in Color',
     '東京迪士尼樂園電子大遊行～夢之光': 'Tokyo Disneyland Electrical Parade Dreamlights',
     '米奇魔法音樂世界': "Mickey's Magical Music World",
     'The D-Groovationz4 Live: Happy! Funky! Groovy! Tour': 'The D-Groovationz4 Live: Happy! Funky! Groovy! Tour',
     '安娜與艾莎的冰雪之旅': "Anna and Elsa's Frozen Journey",
     '翱翔：夢幻奇航': 'Soaring: Fantastic Flight',
     '樂佩公主天燈盛會': "Rapunzel's Lantern Festival",
     '小飛俠夢幻島歷險記': "Peter Pan's Never Land Adventure",
     '玩具總動員瘋狂遊戲屋': 'Toy Story Mania!',
     '地心探險之旅': 'Journey to the Center of the Earth',
     '驚魂古塔': 'Tower of Terror',
     '忿怒雙神': 'Raging Spirits',
     '印第安納瓊斯冒險旅程：水晶骷髏頭魔宮': 'Indiana Jones Adventure: Temple of the Crystal Skull',
     '堅信！～夢想之海～': 'Believe! Sea of Dreams',
     # 以下 5 項與上面全部名稱，2026-12-01 對過官網英文 DPA 頁（/en/tdr/guide/app_service/disneypremieraccess.html）
     '甜蜜衝刺：絕蜜大救援': 'Sugar Rush: Sweet Rescue',
     '玩具奇妙聖誕！': 'Toys Wondrous Christmas!',
     '米妮＠幻彩世界': 'Minnie @Funderland',
     '舞動全球！': 'Dance the Globe!',
     '夢想起飛': 'Dreams Take Flight',
    }
    _EDP_SKIP = set()
    _EDP = {
     '入園後才能買': ('Only after you enter the park',
        "The official FAQ says you can only buy it in the app after entering the park; it can't be used outside the park or before opening, "
        "and the English FAQ also says you can't buy it before entering. Turn on location services for the app, or some features won't work."),
     '一張門票買一人份': ('One per park ticket',
        "Each park ticket can buy one person's Premier Access; it can't be shared. People in the same party can form a group in the app and buy for everyone's tickets at once. "
        'Children aged 3 and under go free if the person they are with has bought one.'),
     '下一張什麼時候能買': ('When you can buy the next one',
        'You can buy one for another attraction 60 minutes after buying, or once the time on the one you hold starts, whichever comes first. '
        'To buy the same attraction again, wait until you have used it or its time has ended. Attractions and shows are counted separately, '
        'so you can hold one of each at the same time.'),
     '沒有 App 或沒有卡': ('No app or no card',
        'You can buy at sales locations inside the parks, which take cash, e-money, credit cards (including debit and prepaid cards) and Disney gift cards. '
        'Barcode payments such as PayPay and Alipay are not accepted.'),
     '會賣完': ('It sells out', 'The number issued is limited, and once it sells out there are no more; check the app to see what is left.'),
     'App 收哪些卡': ('Cards the app accepts',
        'The Japanese FAQ lists five brands: JCB, VISA, Mastercard, AMEX and Diners, and adds that some cards with these logos may not work. '
        'The English FAQ lists four for cards issued outside Japan: JCB, VISA, Mastercard and AMEX, without Diners.'),
     '卡要入園後才能綁': ('Cards can only be added after you enter',
        "Credit card details for app services can only be registered or changed after entering the park, at checkout; you can't set them up beforehand."),
     'App 和帳號都是英文': ('The app and account are in English',
        "The official site says the app is the English version, and buying requires a MyDisney Account (the sign-up page is English only). "
        "If you choose 'overseas' as your place of residence when signing up, the purchase screens are in English."),
     '沒有手機的人': ("If you don't have a phone",
        "Someone in your party can scan the QR code on your park ticket in their app and buy for you; when you use it, just show your own park ticket."),
     '買了不能取消': ('No cancellations',
        "Once you tap 'Confirm' you can't cancel or change it. If you miss your time, you can't use it and there's no refund. It can't be transferred."),
     '設施停止運轉：全部退': ('Attraction suspended: full refund',
        'If you bought in the app and the whole purchase is refunded, the money goes back to the card you paid with automatically; this takes 1 to 2 months.'),
     '設施停止運轉：只退一部分': ('Attraction suspended: partial refund',
        'If only some people in one purchase need a refund, fill in the form in the app from the day after your visit; the money goes to a bank account in Japan, '
        "and the deadline is 90 days from the day of use. If you don't have a Japanese bank account, ask the staff at that attraction on the day."),
     '表演取消': ('Show cancelled',
        "Cancelled parades and shows are refunded; changes to content or times because of weather or operations are not. If you bought a spot in an area "
        "where parade floats stop to perform and they don't stop there, that is refunded too."),
     '預約等候卡（スタンバイパス）': ('Standby Pass (スタンバイパス)',
        'Free, from the app after you enter. It is currently used for 22 shops across both parks (for specific merchandise), and for attractions only for '
        'one new attraction from April 15, 2027. You can only queue during the time slot you get.'),
     '報名體驗（エントリー受付）': ('Entry Request (エントリー受付)',
        'Free: after entering, apply in the app for certain shows and Disney character greetings; you get a time slot only if you win. '
        'You can apply for each one once a day.'),
     '40 週年優先卡已結束': ('The 40th Anniversary Priority Pass has ended',
        "The official FAQ says the former free '40th Anniversary Priority Pass' (40周年記念プライオリティパス) ended on August 31, 2026."),
     '度假套票的遊樂設施券': ('Attraction tickets in Vacation Packages',
        'The attraction tickets that come with Tokyo Disney Resort Vacation Packages (バケーションパッケージ) are a different thing; '
        'how many you get depends on the package. They are not Premier Access.'),
     '私人 VIP 導覽': ('Private VIP tour', 'Only for guests staying in certain suites: 6 hours for ¥660,000, park tickets not included.'),
    }
    _EDP_ST = {'官方 FAQ': 'Official FAQ', '定位設定': 'Location settings', '官方繁中頁': 'Official page', '官方日文頁': 'Official page',
               '日文 FAQ': 'FAQ', '英文 FAQ': 'FAQ', '官網': 'Official site'}
    _EDP_UNK = {
     '台灣發行的信用卡能不能在 App 刷：官方只分「日本發行」和「日本以外發行」。':
        'Whether a particular card issued outside Japan works in the app: official sources only distinguish between cards issued in Japan and outside Japan.',
     'App 買尊享卡要不要過 3D 驗證：官方只寫線上買門票要。':
        'Whether buying Premier Access in the app requires 3D Secure: official sources only say that buying park tickets online does.',
     'App 在哪些國家的商店下載得到。': "Which countries' app stores carry the app.",
     '部分退款 90 天怎麼算：日文寫從使用日起，英文寫從當天起。':
        "How the 90 days for partial refunds are counted: the Japanese text says from the day of use, the English text from 'that day'.",
     'Diners 卡：日文 FAQ 有列，英文 FAQ 的海外發行卡沒有列。':
        'Diners cards: the Japanese FAQ lists them, but the English FAQ does not list them among cards issued outside Japan.',
    }

    _edp_src = {k: v for k, v in DPA.items() if k not in ('checked', 'items') and not k.startswith('_')}
    _edp_h = hashlib.sha1(json.dumps(_edp_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _edp_h != _EDP_OF:
        _en_todo.append(f'迪士尼尊享卡：dpa.json 改過（新雜湊 {_edp_h}），對照 _EDP 與本檔的段落更新英文後改 _EDP_OF')

    _edp_ymd = lambda d: f'{_EN_MONTH[d.month - 1]} {d.day}, {d.year}'

    def _edp_lk(u, t):
        lang, note = (('en', '') if 'faq-en.' in u else ('zh', ' (in Chinese)') if '/tc/' in u else ('ja', ' (in Japanese)'))
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    def _edp_st(t):
        if t not in _EDP_ST:
            _en_todo.append(f'迪士尼尊享卡：出處標籤「{t}」沒有英文')
        return _EDP_ST.get(t, 'Source')

    def _edp_list(xs):
        out = []
        for x in xs:
            e = _EDP.get(x['name'])
            if not e:
                _en_todo.append(f'迪士尼尊享卡：「{x["name"]}」沒有英文')
                continue
            w = ''
            if x.get('src'):
                w = _edp_lk(x['src'], _edp_st(x.get('src_t', ''))) + (' · ' + _edp_lk(x['src2'], _edp_st(x.get('src2_t', ''))) if x.get('src2') else '')
                w = f'<div class="xw">{w}</div>'
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>{w}</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    def _edp_when(x):
        f = _alp_d(x['from']) if x.get('from') else None
        t = _alp_d(x['to']) if x.get('to') else None
        if f and f > _alp_today:
            return f'From {_edp_ymd(f)}' + (f' to {_edp_ymd(t)}' if t else '')
        if t:
            return f'Until {_edp_ymd(t)}'
        return ''

    _edp_hidden = 0
    for _x in _dp_items:
        if _x['zh'] not in _EDP_NAME:
            if _x['zh'] in _EDP_SKIP:
                _edp_hidden += 1
            else:
                _en_todo.append(f'迪士尼尊享卡：「{_x["zh"]}」沒有英文名稱')

    def _edp_tbl(park):
        out = ''
        for kind, lab in (('設施', 'Attraction'), ('表演', 'Parade or show')):
            rows = sorted((x for x in _dp_items if x['park'] == park and x['kind'] == kind and x['zh'] in _EDP_NAME), key=lambda x: -x['price'])
            if not rows:
                continue
            out += ('<div class="tw"><table class="wrapt"><thead><tr>'
                    f'<th>{lab}</th><th>Each time</th></tr></thead><tbody>'
                    + ''.join(f'<tr><td>{html.escape(_EDP_NAME[x["zh"]])}'
                              + (f'<br><small class="disc">{_edp_when(x)}</small>' if _edp_when(x) else '')
                              + f'</td><td style="white-space:nowrap"><b>¥{x["price"]:,}</b></td></tr>' for x in rows)
                    + '</tbody></table></div>')
        return out

    _edp_rng = f'¥{_dp_lo:,} to ¥{_dp_hi:,}'
    _edp_nl, _edp_ns = _dp_n['樂園'], _dp_n['海洋']
    _edp_pt = EN_PAGES.get('/japan-park-ticket/')
    _edp_faq = [
        ('How much is Disney Premier Access at Tokyo Disney Resort?',
         f'{_edp_rng} per attraction or show each time, depending on which one; park tickets are separate. '
         f'Right now {_edp_nl} at Tokyo Disneyland and {_edp_ns} at Tokyo DisneySea can be bought.'),
        ('Can I buy Tokyo Disney Premier Access before my trip?',
         "No. The official FAQ says you can only buy it in the official app after entering the park; it can't be used outside the park or before opening."),
        ('How many Disney Premier Access can I buy at once?',
         'One per person per park ticket. You can buy the next one 60 minutes after buying, or when the time on the one you hold starts, whichever comes first; '
         'attractions and shows are counted separately.'),
        ('Can I buy Disney Premier Access with a card issued outside Japan?',
         "The official English FAQ says JCB, VISA, Mastercard and AMEX cards issued outside Japan can be used, but also that some cards don't work. "
         'Without a card, you can pay cash at sales locations in the parks.'),
        ('Can I get a refund for Disney Premier Access?',
         "Not for your own reasons: it can't be cancelled or changed, and there's no refund if you miss your time. It is refunded only if the attraction is suspended; "
         "a partial refund within one purchase goes to a Japanese bank account, and without one you have to ask the staff on the day."),
        ('Is there still a free fast pass at Tokyo Disney?',
         'The 40th Anniversary Priority Pass ended on August 31, 2026. The free options now are the Standby Pass (used mostly for shops) and Entry Request '
         '(lotteries for shows and character greetings), both from the app after you enter.'),
    ]
    _edp_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _edp_faq]},
                         ensure_ascii=False)
    write('en/japan-disney-dpa/index.html',
      en_head(f'Tokyo Disney Premier Access (DPA): {_edp_rng} Each Time, Only After You Enter the Park (From the Official Site)',
              f'Disney Premier Access at Tokyo Disneyland and DisneySea costs {_edp_rng} per attraction or show, bought in the official app or at in-park sales locations '
              'after you enter. One per park ticket, the next one after 60 minutes; which foreign cards work, refunds that need a Japanese bank account, '
              'and the free Standby Pass and Entry Request.',
              '/japan-disney-dpa/', '<script type="application/ld+json">' + _edp_ld + '</script>')
      + en_topnav('/japan-disney-dpa/')
      + '<h1>Tokyo Disney Premier Access (DPA): prices, how to buy, refunds</h1>'
      + '<p class="lede">Disney Premier Access (ディズニー・プレミアアクセス) is a paid service at Tokyo Disneyland and Tokyo DisneySea: '
        'you pick a time to ride an attraction through a shorter line, or to watch a show from a designated area. '
        f'This page sums up the rules on the Tokyo Disney Resort website and its official FAQ, checked on {_edp_ymd(_alp_d(DPA["checked"]))}.</p>'
      + f'<div class="today"><div class="tday">Per attraction or show, each time</div><div class="tans">{_edp_rng}</div>'
        f'<div class="tsub">Only after you enter the park; park tickets are separate. Right now {_edp_nl} at Tokyo Disneyland and {_edp_ns} at Tokyo DisneySea.</div></div>'
      + '<div class="tldr"><ul>'
        "<li><b>You can't buy it in advance.</b> Only after entering, in the official app (English version) or at sales locations in the parks.</li>"
        '<li><b>One per park ticket.</b> The next one only after 60 minutes, and it can sell out.</li>'
        '<li><b>Refunds may need a Japanese bank account.</b> Only if the attraction is suspended, and partial refunds go to a bank account in Japan.</li>'
        '</ul></div>'
      + '<h2>Tokyo Disneyland</h2>' + _edp_tbl('樂園')
      + '<h2>Tokyo DisneySea</h2>' + _edp_tbl('海洋')
      + (f'<p class="disc">{_edp_hidden} more {"item is" if _edp_hidden == 1 else "items are"} sold or announced but not listed here yet, '
         "because this page hasn't confirmed the official English names; see the official site.</p>" if _edp_hidden else '')
      + f'<p class="disc">Prices and periods are from the {_edp_lk(DPA["src"]["dpa"], "official Premier Access page")}. '
        "Depending on operations, it isn't sold on some days or at some times; on the day, the app is what counts.</p>"
      + '<h2>How to buy</h2>' + _edp_list(DPA['buy'])
      + '<h2>Payment and cards</h2>' + _edp_list(DPA['pay'])
      + '<h2>The app and your account</h2>' + _edp_list(DPA['account'])
      + '<h2>Cancellations and refunds</h2>' + _edp_list(DPA['refund'])
      + '<h2>Free timed services</h2>' + _edp_list(DPA['free'])
      + '<h2>Two things that are easy to confuse with it</h2>' + _edp_list(DPA['other'])
      + (f'<p>Which days park tickets are cheaper: <a href="{U(_edp_pt)}">Japan theme park tickets</a>.</p>' if _edp_pt else '')
      + "<h2>What official sources don't say</h2><ul class=\"pick\">"
      + ''.join(f'<li>{html.escape(_EDP_UNK[x])}</li>' for x in DPA['unknown'] if x in _EDP_UNK) + '</ul>'
      + faq_visible(_edp_faq, 'FAQ')
      + f'<p class="disc">The Tokyo Disney Resort website and app are what count. Checked on {_edp_ymd(_alp_d(DPA["checked"]))}.</p>'
      + en_foot())
    pages.append(('/en/japan-disney-dpa/', 0.6))
    for _x in DPA['unknown']:
        if _x not in _EDP_UNK:
            _en_todo.append(f'迪士尼尊享卡：官方沒寫的「{_x}」沒有英文')
