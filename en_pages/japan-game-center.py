# page: /japan-game-center/ | Game arcades and crane games: prizes, points apps and age rules | Shows and entertainment
# 遊戲中心與夾娃娃英文版。資料同 game-center.json；英文翻譯放在這個檔，以中文的項目名稱對應。
# _EGC_OF 是翻譯當時 game-center.json（不含 checked、campaigns）加上中文 FAQ 的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _EGC_OF 換成建置印出的新雜湊。
# 集點活動（campaigns）常換：不算進雜湊，新的活動沒有英文就不出現在英文頁並列待更新；上下架沿用中文頁算好的 _gc_camp。
# 英文頁不放台灣的部分：連鎖店表的「台灣能不能下載」欄、chains_note（台灣區 App Store 實測）、交通卡儲值連結；
# 「台灣手機號碼」「寄台灣」改寫成官方原文本來的範圍（日本以外的號碼、日本國外地址）。本頁沒有商品。
if 'GC' in globals():
    _EGC_OF = '6e22218a'

    def _egc_lk(u, t):
        if 'zh-CHT' in u:
            lang, note = 'zh', ' (in Chinese)'
        else:
            lang, note = 'ja', ' (in Japanese)'
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    _egc_cap = f'¥{GC["prize_cap"]:,}'
    # 中文項目名稱 → (英文名稱, 英文內文, src_t, src2_t)
    _EGC = {
     # law
     '和柏青哥同一部法管': ('The same law as pachinko',
        'Article 2(1)(v) of the Fueiho (the law on adult entertainment businesses): a shop that installs game machines for customers to play, '
        'which could be used for gambling-like purposes, is an adult entertainment business and needs a license from the public safety commission. '
        'The enforcement order excludes game corners clearly visible from outside in hotels, large stores of 500㎡ or more and paid amusement parks, '
        "so these open game areas aren't necessarily under the same restrictions.", 'The Act', 'Enforcement order, Article 1'),
     '半夜 0 點到 6 點原則上不能營業': ('Closed from midnight to 6:00 as a rule',
        'Article 13: adult entertainment businesses may not open from midnight to 6:00, except in areas and on days that each prefecture '
        'designates by ordinance (such as the New Year holidays).', 'Article 13', None),
     '代幣不能帶出店': ("Tokens can't leave the arcade",
        "Article 23(3): arcades may not let customers take tokens (medals, メダル) outside, or issue a written note saying they're holding them. "
        "namco explains that this is why stored tokens can't be collected at another branch.", 'Article 23', 'namco FAQ'),
     '分數不能存在卡上帶走': ('No scores stored on a card to take away',
        "The National Police Agency's interpretation standards: an arcade that records scores or counts won in games on a card or similar medium "
        "and gives it to customers breaks the Fueiho. Member token storage managed on the arcade's computer, where the card itself records no count, "
        "doesn't fall under this.", 'National Police Agency standards (Jul 1, 2026)', None),
     # crane
     '景品大約 1,000 円以下': ('Prizes worth about ¥1,000 or less',
        'The law bars arcades from giving prizes based on game results. Crane games can give prizes because the National Police Agency excludes '
        "items with 'a retail price of roughly ¥1,000 or less' (小売価格がおおむね1,000円以下). The original says 'roughly' (おおむね) and doesn't say "
        'whether tax is included. The limit went from about ¥800 to about ¥1,000 on March 1, 2022.',
        'National Police Agency standards (Jul 1, 2026)', 'Revised notice, Mar 1, 2022'),
     '夾到的要和展示的一樣': ('What you win must match the display',
        'Guidelines from the industry body JAIA: prizes must be the same as those displayed beforehand, nothing more expensive than the prize may be '
        "displayed as a sample, and a prize you've won can't be swapped for another.", 'JAIA prize guidelines', None),
     '想換顏色要夾之前說': ('Ask for a different color before you play',
        "Taito: you can't swap after you win; if you want a different design, tell the staff before you play. Credits left after you win can be "
        "moved to another machine. Prizes aren't for sale, so you can't buy them.", 'Taito how-to page', None),
     '代幣遊戲不給景品': ('No prizes from token games',
        'JAIA guidelines: token games (medal games, メダルゲーム) and video games may not give prizes. Taito also says tokens can\'t be exchanged '
        'for money or prizes, or given away or sold.', 'JAIA prize guidelines', 'Taito how-to page'),
     # assist
     'GiGO：スペシャルアシスト': ('GiGO: Special Assist (スペシャルアシスト)',
        "Play crane games linked to the app's GiGO Link (GiGOリンク) and each miss fills a gauge. When it's full you get a voucher, and staff set "
        "the prize up until it's 'one step from winning'. Only at arcades with GiGO Link; GiGO doesn't say how much play fills the gauge.",
        'GiGO app', None),
     'Taito：卡住可以請店員調': ('Taito: ask staff to adjust a stuck prize',
        "Taito's Traditional Chinese how-to page says that if the claw can't reach or the prize is stuck, you can ask staff to reposition it; "
        "the Japanese page says they'll help 'if you're stuck'. No conditions on plays or spending are given.",
        'Taito how-to page', 'Taito how-to page'),
     'Round1：店員給建議、換顏色': ('Round1: tips from staff, color changes',
        "Staff will watch how you're playing and give some advice, and you can ask them to switch to another color; some prizes are excluded. "
        "It doesn't say they'll move the prize.", 'Round1 advice page', None),
     'namco：官方沒寫': ('namco: not stated',
        "namco's official site and FAQ don't mention any staff help with crane games.", 'namco app', None),
     # join
     '能不能用台灣手機號碼：官方都沒寫': ('Phone numbers from outside Japan: none of them say',
        "namco's app requires SMS verification, and its FAQ tells users of Japanese carriers not to block texts sent from overseas; that's about "
        "Japanese numbers and says nothing about numbers from other countries. GiGO, Taito and Round1 don't say either.", 'namco FAQ', None),
     '不要借朋友的號碼註冊': ("Don't sign up with a friend's number",
        "GiGO states that signing up or logging in with a phone number, email or credit card in anyone else's name (family included) is prohibited.",
        'GiGO notice', None),
     # pay
     'Taito：機台直接刷 Suica': ('Taito: tap Suica at the machine',
        'Taito machines have card readers, so you can play with transit cards such as Suica and PASMO (except at some arcades); token rental can be '
        'paid by credit card at the counter.', 'Taito how-to page', None),
     'GiGO：看各店頁的「電子決済」欄': ("GiGO: check each arcade's 'electronic payment' list",
        "It varies by arcade. For example, GiGO Akihabara 3 (GiGO秋葉原3号館) lists transit IC cards, PayPay, Alipay, WeChat Pay and more under "
        "'electronic payment' (電子決済), and has a foreign currency exchange machine.", 'GiGO Akihabara 3', None),
     'namco TOKYO（新宿）建議不用現金': ('namco TOKYO (Shinjuku) prefers cashless',
        "Its Traditional Chinese guide page recommends paying cashless, and some areas don't take cash. Transit IC cards, PayPay, Alipay and more "
        'are accepted, and there are e-money top-up machines inside.', 'namco TOKYO guide', None),
     # medal
     'Round1：メダルバンク': ('Round1: Medal Bank (メダルバンク)',
        'Register at the token counter the first time. Stored tokens are kept for 30 days from the last use (varies by arcade and period), '
        'and can only be collected at the arcade where you stored them.', 'Round1 FAQ', None),
     'namco：メダルキーパー': ('namco: Medal Keeper (メダルキーパー)',
        "Take your tokens to the counter to register the first time, then store and withdraw them at a machine. How long they're kept varies by "
        "arcade, some arcades don't offer it, and you can't collect them at another branch.", 'namco FAQ', None),
     'Taito：用不完就存或還': ('Taito: store them or give them back',
        "Tokens can only be used in the arcade; if you don't use them all, store them, use them up or return them to staff.",
        'Taito how-to page', None),
     # online
     'namco 線上夾娃娃：住國外不能用': ('namco online crane games: not for overseas residents',
        "The Namcre (ナムクレ) FAQ cites Article 26 of its terms: people living outside Japan can't use the service.", 'Namcre FAQ', None),
     'Taito 線上夾娃娃：只寄日本國內': ('Taito online crane games: ships within Japan only',
        "Article 10 of the Taicre (タイクレ) terms: delivery is within Japan only, and prizes can't be forwarded to another address.", 'Taicre', None),
     'GiGO 線上夾娃娃：官方兩邊寫的不一樣': ('GiGO online crane games: the official pages disagree',
        'The FAQ says shipping outside Japan costs 4,000SP and that choosing an overseas residence means no free shipping ticket; but the terms say '
        "the service is only for Japan and ships only to addresses in Japan. If the terms are what counts, it can't ship abroad.",
        'GiGO ONLINE CRANE terms', 'FAQ'),
    }
    # 集點活動：名稱 → (英文名稱, 英文內文, src_t, src2_t)
    _EGC_CAMP = {
     'Taito × Final Fantasy 集章': ('Taito x Final Fantasy stamp rally',
        'Nov 7 to Nov 29: collect stamps by tapping your phone in Taito arcades, 200 points per stamp up to 600 points; all 3 stamps get you '
        '1 free crane game ticket. You need to download and register the Taito Station app (タイステアプリ) first.', 'Taito press release', None),
     'GiGO 打卡抽 1,000 円券': ('GiGO check-in draw for ¥1,000 tickets',
        'Dec 4 to Dec 6: check in at a GiGO group arcade with the GiGO app for a draw in which 1,000 people win a ¥1,000 service ticket '
        '(only for prize machines such as crane games).', 'GiGO notice', None),
     'Taito × Sanrio Velvety Night 集章': ('Taito x Sanrio Velvety Night stamp rally',
        "Nov 14 to Dec 6: collect 3 stamps in the Taito Station app to enter a prize draw; the campaign page doesn't say how many points each stamp gives.",
        'Taito event page', None),
     'Taito 年末年始 App 活動': ('Taito year-end and New Year app campaign',
        'Dec 1 to Jan 11, 2027: log in to the Taito Station app (タイステアプリ) on any Tuesday from 0:00 to 23:59 to get 1 free crane game '
        'play ticket (6 times in all, each valid for 1 week, not usable at some arcades). There is also a New Year stamp rally, first half '
        'Dec 19 to Dec 31 and second half Jan 1 to Jan 11; each stamp gives points, 2,027 points in all if you collect every stamp, and the '
        'points can be used to enter a prize draw. The campaign page also says new users who download and register the app get 10 free '
        'crane game play tickets.', 'Taito event page', None),
     'Taito × オレビバ！ 集章': ('Taito x オレビバ！ stamp rally',
        'Dec 5 to Dec 27: collect stamps by tapping your phone on the NFC tag in participating Taito arcades, 1 stamp a day; 200 points per '
        'stamp up to 600 points, and a full card gets you 1 free crane game ticket. You need to download and register the Taito Station app '
        '(タイステアプリ) first.', 'Taito event page', None),
     'GiGO × サラブレッドコレクション': ('GiGO x Thoroughbred Collection (サラブレッドコレクション)',
        "Dec 11 to Jan 11, 2027: spend ¥500 on a GiGO crane game stocked with this campaign's limited prizes and get a random postcard "
        '(5 designs). The limited prizes are a large Do Deuce (ドウデュース) Arima Kinen plush and an omamori charm, arriving in arcades '
        'gradually from Dec 11; the official store list shows which arcades have them. The notice says nothing about needing an app.',
        'GiGO notice', None),
     'namco × 星のカービィ': ('namco x Kirby (星のカービィ)',
        'Dec 11 to Jan 24, 2027: at participating namco arcades, spend ¥500 on an eligible crane game to draw a ticket that always wins '
        '(A prize mug, B prize food container, C prize stickers in 5 designs). Tell the staff before you put money in, or connect to the '
        'machine with the LINK feature in the Namco Point app (ナムコポイントアプリ). Follow the arcade in the app and show the coupon to '
        'staff for a limited shopping bag, 1 per person, while supplies last.', 'namco event page', None),
     'namco × Pokémon Colorful Pop': ('namco x Pokémon Colorful Pop',
        'Dec 18 to Feb 28, 2027: namco arcades nationwide have limited prizes. Connect to a machine with LINK in the Namco Point app '
        '(ナムコポイントアプリ) and spend the set amount for a bonus, and show the app coupon to staff for merchandise. Four arcades are '
        'Pokémon flagship stores: namco 横浜ワールドポーターズ店 (Yokohama World Porters), イオンモールKYOTO店 (AEON MALL KYOTO), '
        '博多バスターミナル店 (Hakata Bus Terminal) and サッポロファクトリー店 (Sapporo Factory). There, the app coupon gets you a '
        'limited holographic clear card (1 per person), and collecting 3 stamps in the arcade gets you a 30th anniversary sticker folder '
        "(4 designs). The campaign page text doesn't give the amount to spend or the dates of each bonus; go by the notices in the arcade.",
        'namco event page', 'namco home page (during the campaign)'),
    }
    # 年齡規定：地區 → (英文地區, 英文規定, 英文出處名)
    _EGC_AGE = {
     '全國': ('Nationwide', 'Under 18: no entry as a customer from 22:00 to 6:00, even with a parent', 'Fueiho, Article 22'),
     '東京都': ('Tokyo', 'Under 16: must be with a parent from 18:00 to 22:00', 'Tokyo ordinance, Article 8'),
     '大阪府': ('Osaka Prefecture', 'Under 16 without a parent: no entry from 19:00 to 22:00', 'Osaka ordinance, Article 9'),
     '京都府': ('Kyoto Prefecture', 'Under 16 without a parent: no entry from 18:00 to 22:00', 'Kyoto ordinance, Article 9'),
     '北海道': ('Hokkaido', 'Under 16 without a parent: no entry from 18:00 to 22:00', 'Hokkaido ordinance, Article 9'),
    }
    # 連鎖店：名稱 → (App, 點數怎麼來, 能換什麼, 效期)
    _EGC_CH = {
     'GiGO': ('GiGO app (needs a GENDA ID)',
              '100 XP per ¥100 played (for leveling up); service tickets for check-ins and missions',
              'Service tickets are used in the app for some machines; higher levels get more monthly perks',
              'Service tickets within 12 months, varying by ticket; levels run in 6-month seasons'),
     'namco': ('namco point app (ナムコポイントアプリ)',
               'Opening the app daily, checking in at arcades, missions; playing linked machines via LINK earns points by amount spent (rate not stated)',
               'Free plays on crane games, token games and more; prize draws',
               'Points last 6 months'),
     'Taito': ('Taito Station app (タイステアプリ)',
               'Check-ins (GPS or tapping in the arcade), missions, stamp rallies',
               'Coupons and prize draws',
               'Not stated officially'),
     'Round1': ('Round1 app medal membership (メダル会員; free to join and renew)',
                '1 point per ¥100 at members-only token machines',
                '30 points for one ¥100 game, 145 points for 250 tokens; also bowling and more',
                'End of the same month one year after the points were given'),
    }
    _EGC_UNK = {
     '四家 App 能不能用台灣手機號碼註冊': 'Whether the four apps accept a phone number from outside Japan',
     '景品「大約 1,000 円」含不含消費稅': "Whether the 'roughly ¥1,000' prize limit includes consumption tax",
     '店家有沒有提供裝景品的袋子、要不要錢': 'Whether arcades provide bags for prizes, and whether they charge for them',
     'GiGO スペシャルアシスト 要玩多少錢才會集滿': 'How much you have to spend to fill the GiGO Special Assist gauge',
    }
    _EGC_TXT = {
     'assist_rule': ("Neither the National Police Agency's interpretation standards nor the industry body JAIA's prize guidelines and machine standards "
                     "set crane game odds or guarantee a win. So a 'guaranteed win' isn't a legal rule; it's a service each chain decides for itself:"),
     'age_note': ("Elsewhere, check each prefecture's ordinance; the law requires arcades to post at the door from what time under-18s can't enter. "
                  "Taito's official site says you may be asked to show a student ID, driver's license or passport to confirm your age."),
     'medal_note': ("On a short trip you mostly won't get back to collect stored tokens, so it's more practical to use them up or return them to staff."),
    }

    _egc_src = {k: v for k, v in GC.items() if k not in ('checked', 'campaigns')}
    _egc_h = hashlib.sha1(json.dumps([_egc_src, _gc_faq], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _egc_h != _EGC_OF:
        _en_todo.append(f'遊戲中心：game-center.json 或中文 FAQ 改過（新雜湊 {_egc_h}），對照英文更新後改 _EGC_OF')

    def _egc_list(xs, d=_EGC):
        out = []
        for x in xs:
            e = d.get(x['name'])
            if not e:
                _en_todo.append(f'遊戲中心：「{x["name"]}」沒有英文')
                continue
            w = ''
            if x.get('src'):
                w = _egc_lk(x['src'], e[2] or 'Source') + (' · ' + _egc_lk(x['src2'], e[3] or 'Source 2') if x.get('src2') else '')
                w = f'<div class="xw">{w}</div>'
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>{w}</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    # 集點活動：上下架沿用中文頁的 _gc_camp，只留有英文的
    _egc_camp = []
    for c in _gc_camp:
        if c['name'] in _EGC_CAMP:
            _egc_camp.append(c)
        else:
            _en_todo.append(f'遊戲中心：集點活動「{c["name"]}」沒有英文')
    if _egc_camp:
        _c0 = _egc_camp[0]
        _egc_c0 = _EGC_CAMP[_c0['name']][0]
        _egc_tday = 'Points campaigns'
        if _gc_soon(_c0):
            _egc_n = (_gc_d(_c0['from']) - _gc_today).days
            _egc_tans = f'{_egc_c0}, starts {_en_md(_c0["from"])} (in {_egc_n} day{"" if _egc_n == 1 else "s"})'
        else:
            _egc_n = (_gc_d(_c0['until']) - _gc_today).days
            _egc_tans = _egc_c0 + (', last day today' if _egc_n == 0 else
                                   f', until {_en_md(_c0["until"])} ({_egc_n} day{"" if _egc_n == 1 else "s"} left)')
        _egc_tsub = (f'{len(_egc_camp)} campaign{"" if len(_egc_camp) == 1 else "s"} on now; dates and details are under \'Points campaigns\' below. '
                     "For most points and tickets you need to download and register each chain's app first; a few give you something just for playing.")
    else:
        _egc_tday = 'Read this first'
        _egc_tans = 'No under-18s after 22:00'
        _egc_tsub = ('Article 22 of the Fueiho, even with a parent. Under-16s face stricter limits from early evening in Tokyo, Osaka, Kyoto and Hokkaido.')

    _egc_age_rows = []
    for a in GC['age']:
        e = _EGC_AGE.get(a['area'])
        if not e:
            _en_todo.append(f'遊戲中心：年齡規定「{a["area"]}」沒有英文')
            continue
        _egc_age_rows.append(f'<tr><td>{html.escape(e[0])}</td><td>{html.escape(e[1])}</td><td>{_egc_lk(a["src"], e[2])}</td></tr>')
    _egc_age_tbl = ('<div class="tw"><table><thead><tr><th>Where</th><th>Rule</th><th>Source</th></tr></thead><tbody>'
                    + ''.join(_egc_age_rows) + '</tbody></table></div>')
    _egc_ch_rows = []
    for c in GC['chains']:
        e = _EGC_CH.get(c['name'])
        if not e:
            _en_todo.append(f'遊戲中心：連鎖店「{c["name"]}」沒有英文')
            continue
        _egc_ch_rows.append(f'<tr><td><a href="{html.escape(c["src"])}" target="_blank" rel="nofollow noopener" hreflang="ja">{html.escape(c["name"])}</a></td>'
                            + ''.join(f'<td>{html.escape(t)}</td>' for t in e) + '</tr>')
    _egc_ch_tbl = ('<div class="tw"><table><thead><tr><th>Chain</th><th>App</th><th>How you earn points</th><th>What they are for</th>'
                   '<th>Expiry</th></tr></thead><tbody>' + ''.join(_egc_ch_rows) + '</tbody></table></div>')
    _egc_unk = []
    for x in GC['unknown']:
        if x in _EGC_UNK:
            _egc_unk.append(f'<li>{html.escape(_EGC_UNK[x])}</li>')
        else:
            _en_todo.append(f'遊戲中心：官方沒寫「{x}」沒有英文')

    _egc_faq = [
        ('Do Japanese crane games guarantee a win?',
         "Neither the National Police Agency's interpretation standards nor the industry body JAIA's guidelines set crane game odds or guarantee a win, "
         "so it isn't a legal rule. GiGO has 'Special Assist': play linked to the app and, once the gauge fills, staff set the prize up until it's "
         'one step from winning, only at arcades with GiGO Link. Taito says staff can reposition a stuck prize, and at Round1 you can ask staff '
         'for tips or a different color.'),
        ('How much are crane game prizes worth?',
         f"The National Police Agency excludes items with 'a retail price of roughly {_egc_cap} or less' from the ban on prizes based on game results, "
         'which is why crane games can give prizes. The limit went from about ¥800 to about ¥1,000 in March 2022. '
         "The original says 'roughly' and doesn't say whether tax is included."),
        ('How old do you have to be to go into a game arcade in Japan?',
         "There's no nationwide age limit during the day, but under-18s can't enter from 22:00 to 6:00, even with a parent. Under-16s need a parent "
         "with them after 18:00 in Tokyo; without a parent they can't enter after 19:00 in Osaka, or after 18:00 in Kyoto and Hokkaido."),
        ('Can tourists use the arcade points apps?',
         "None of the official pages for GiGO, namco, Taito or Round1 say whether you can sign up with a phone number from outside Japan, and "
         "namco's sign-up needs SMS verification. GiGO states that you can't sign up with a phone number in anyone else's name, family included."),
        ('Can I pay for crane games with Suica?',
         'Taito says its machines take transit cards such as Suica and PASMO (except at some arcades). At GiGO and namco it depends on the arcade; '
         'GiGO Akihabara 3 and namco TOKYO both list transit IC cards.'),
        ('Can online crane game prizes be shipped abroad?',
         "namco's Namcre says people living outside Japan can't use it, and Taito's Taicre only ships within Japan. GiGO ONLINE CRANE's FAQ lists "
         'a shipping fee for overseas, but its terms say Japan only, so the two disagree.'),
    ]
    _egc_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _egc_faq]},
                         ensure_ascii=False)
    write('en/japan-game-center/index.html',
      en_head(f'Game Arcades and Crane Games in Japan: Is There a Guaranteed Win, Prizes up to About {_egc_cap}, Points Apps and Age Rules',
              'What visitors should know about Japanese game arcades (game centers) and crane games: no legal guaranteed win, GiGO and Taito staff help, '
              f'prizes worth about {_egc_cap} or less, the GiGO, namco, Taito and Round1 points apps, paying with Suica, why tokens stay in the arcade, '
              'and the under-18 rule after 22:00. No tips on winning.',
              '/japan-game-center/', '<script type="application/ld+json">' + _egc_ld + '</script>')
      + en_topnav('/japan-game-center/')
      + '<h1>Game arcades in Japan: crane games, points apps and the rules</h1>'
      + "<p class=\"lede\">Japanese game arcades (game centers, ゲームセンター, or 'gesen' for short) have crane games, rhythm games, token games and "
        'photo booths. Common chains are GiGO, namco, Taito and Round1. Legally they fall under the same adult entertainment law as pachinko, '
        'so there are rules on prize values, when minors can be inside and whether tokens can leave the arcade, and each chain has its own points app. '
        f"Below are the legal texts and each chain's official rules, checked on {GC['checked']}. This page doesn't teach you how to win.</p>"
      + f'<div class="today"><div class="tday">{html.escape(_egc_tday)}</div><div class="tans">{html.escape(_egc_tans)}</div>'
        f'<div class="tsub">{html.escape(_egc_tsub)}</div></div>'
      + '<div class="tldr"><ul>'
        "<li><b>A guaranteed win isn't a legal rule.</b> GiGO, Taito and Round1 each offer staff help, with different conditions.</li>"
        f"<li><b>Prizes are worth about {_egc_cap} or less.</b> You can't swap after winning; ask for a different color before you play.</li>"
        "<li><b>Tokens can't leave the arcade.</b> Use them up or give them back to staff.</li>"
        '</ul></div>'
      + '<h2>Is there a guaranteed win?</h2><p>' + html.escape(_EGC_TXT['assist_rule']) + '</p>' + _egc_list(GC['assist'])
      + '<h2>Prize rules</h2>' + _egc_list(GC['crane'])
      + '<h2>Points apps compared</h2>' + _egc_ch_tbl
      + "<p class=\"disc\">Click a chain's name for its official site (in Japanese).</p>"
      + '<h3>Signing up as a visitor</h3>' + _egc_list(GC['join'])
      + ('<h2>Points campaigns</h2>' + _egc_list(_egc_camp, _EGC_CAMP) if _egc_camp else '')
      + '<h2>How to pay</h2>' + _egc_list(GC['pay'])
      + '<h2>From what time minors can\'t enter</h2>' + _egc_age_tbl
      + f'<p>{html.escape(_EGC_TXT["age_note"])} ({_egc_lk(GC["age_note_src"], "Taito how-to page")})</p>'
      + '<h2>Can you store tokens?</h2>' + _egc_list(GC['medal']) + f'<p>{html.escape(_EGC_TXT["medal_note"])}</p>'
      + '<h2>Online crane games: shipping abroad</h2>' + _egc_list(GC['online'])
      + '<h2>The law</h2>' + _egc_list(GC['law'])
      + "<h2>What official sources don't say</h2><ul class=\"pick\">" + ''.join(_egc_unk) + '</ul>'
      + faq_visible(_egc_faq, 'FAQ')
      + f'<p class="disc">Rules are as in the legal texts, each chain\'s official site and notices in the arcades, checked on {GC["checked"]}.</p>'
      + en_foot())
    pages.append(('/en/japan-game-center/', 0.6))
