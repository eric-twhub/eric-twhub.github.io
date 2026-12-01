# page: /japan-tattoo-onsen/ | Tattoos at onsen and sento: which places say yes or no | Shows and entertainment
# 刺青溫泉英文版。資料同 tattoo.json；英文翻譯放在這個檔，以中文的 name（錢湯步驟以中文原句）對應。
# _ETO_OF 是翻譯當時 tattoo.json（不含 checked）的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _ETO_OF 換成建置印出的新雜湊。
if os.path.exists('tattoo.json'):
    _ETO = json.load(open('tattoo.json', encoding='utf-8'))
    _ETO_OF = '75efd7df'
    _eto_h = hashlib.sha1(json.dumps({k: v for k, v in _ETO.items() if k != 'checked'}, ensure_ascii=False,
                                     sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eto_h != _ETO_OF:
        _en_todo.append(f'刺青：tattoo.json 改過（新雜湊 {_eto_h}），對照 _ETO_TX 更新英文後改 _ETO_OF')

    # 中文 name → (英文 name, 英文地區, 英文 text, 出處 1 標籤, 出處 2 標籤)；地區空字串表示中文也沒有
    _ETO_TX = {
        # rules
        '觀光廳：只因為有刺青就拒絕，不適當': ('Japan Tourism Agency: refusing someone only for a tattoo is inappropriate', '',
            "A March 2016 notice from the Japan Tourism Agency to Japan's hotel, ryokan and hot spring associations says refusing bathing only "
            'because of a tattoo is inappropriate, and asks each facility to decide its own approach with reference to example measures. '
            'It is a recommendation, not a binding rule.', 'Original notice (reposted by Fukushima Prefecture)', None),
        '觀光廳建議的四種做法': ('The four approaches the agency suggests', '',
            "Cover the tattoo with a sticker so others can't see it; ask for nothing when a tattoo is palm-sized or smaller and not intimidating; "
            'steer guests to times when fewer families are bathing; and where there are private baths, steer guests there, with lodgings '
            'offering rooms that have their own bath.', 'Example measures (original)', None),
        '這套做法是給外國旅客的': ('These measures are aimed at foreign visitors', '',
            "A 2016 government written answer says these example measures are aimed at foreign visitors and don't apply in the same way to "
            "Japanese people with tattoos. That's why some facilities have different rules for foreign tourists and Japanese customers "
            '(Thermae-yu in Shinjuku, for example).', 'Government answer', None),
        '法律沒有禁止，但設施可以自己訂規則': ('No law bans it, but facilities set their own rules', '',
            "The Public Bath Act only requires operators to refuse people with infectious diseases; tattoos aren't mentioned. A 2017 government "
            "written answer says a tattoo alone doesn't make someone a person who must be refused under the law. The answer doesn't say "
            "facilities can't refuse under their own rules, so you still need to check each one.", 'Government answer', 'Public Bath Act'),
        '旅館怎麼處理：差很多': ('Ryokan vary a lot', '',
            "The Japan Tourism Agency's ryokan Q&A says ryokan handle tattoos very differently: some have no restrictions at all, others decide "
            'case by case. Some ryokan have private baths and in-room baths besides the large bath, which you can use with tattoos. '
            "If you're worried, ask the ryokan first.", 'Japan Tourism Agency ryokan Q&A', None),
        # ok
        '草津溫泉 町營三湯（大滝乃湯、御座之湯、西の河原露天風呂）': (
            'Kusatsu Onsen, the three town-run baths (大滝乃湯 Otakinoyu, 御座之湯 Gozanoyu, 西の河原露天風呂 Sainokawara)', 'Kusatsu, Gunma',
            "The official site says the three baths don't turn away people with tattoos, either at the door or in the bath.", 'Official site', None),
        '成田の名泉 大和の湯': ('Yamato no Yu, Narita (大和の湯)', 'Narita, Chiba',
            'The official site says tattoos, including fashion tattoos, are fine, and that it has never turned anyone away since it opened. '
            'It is close to Narita Airport.', 'Official site', None),
        '黄金湯（錦糸町）': ('Koganeyu, Kinshicho (黄金湯)', 'Sumida, Tokyo',
            'The official FAQ says you can bathe with tattoos. This is a sento (public bathhouse).', 'Official site', None),
        'SAUNA METSÄ OIMACHI': ('SAUNA METSÄ OIMACHI', 'Shinagawa, Tokyo',
            "Tattoos that two of the facility's own stickers (9.5 × 14 cm) can cover are fine once covered. Ages 16 and up, cashless payment only.",
            'Official site', None),
        'テルマー湯 新宿店': ('Thermae-yu, Shinjuku (テルマー湯)', 'Shinjuku, Tokyo',
            "Men: foreign tourists only, covered with one of the facility's stickers, showing a passport or plane ticket; not if you entered Japan "
            "more than 90 days ago. Japanese nationals and residents of Japan can't enter. The rules for women differ; see the official site.",
            'Official site', None),
        'スパメッツァおおたか 竜泉寺の湯': ('Spa Metsä Otaka Ryusenji no Yu (スパメッツァおおたか 竜泉寺の湯)', 'Nagareyama, Chiba',
            "Fine if two of the stickers sold at the front desk (9.5 × 14 cm) cover the tattoo. The same chain's Hachioji branch doesn't allow tattoos.",
            'Official site', None),
        'おふろcafé utatane': ('Ofuro Cafe utatane (おふろcafé utatane)', 'Saitama City',
            "Buy one designated sticker when you enter (¥220, 12.8 × 18.2 cm); if one sticker can't cover the tattoo, you can't go in.",
            'Official site', None),
        '箱根湯寮': ('Hakone Yuryo (箱根湯寮)', 'Hakone-Yumoto, Kanagawa',
            'The official site says the restriction on tattoos was lifted from April 1, 2025.', 'Official site', None),
        '箱根 天山湯治郷': ('Tenzan Tohji-kyo, Hakone (天山湯治郷)', 'Hakone, Kanagawa',
            "Only if you go alone: the official site says one person with tattoos isn't turned away, but two or more tattooed people together are.",
            'Official site', None),
        '箱根小涌園ユネッサン／森の湯': ('Hakone Kowakien Yunessun / Mori no Yu (ユネッサン／森の湯)', 'Hakone, Kanagawa',
            "From October 1, 2025, you can use Mori no Yu (the large bath) if two of the facility's paid stickers fully cover the tattoo. "
            'In Yunessun, the swimsuit area, covering up with a rash guard or similar is enough.', 'Official site', None),
        'ほったらかし温泉': ('Hottarakashi Onsen (ほったらかし温泉)', 'Yamanashi',
            'The official site says people with tattoos can bathe.', 'Official site', None),
        '富士レークホテル': ('Fuji Lake Hotel (富士レークホテル)', 'Kawaguchiko, Yamanashi',
            "Large baths for hotel guests: fine if covered with stickers in the way the hotel specifies. The number and size of stickers aren't stated.",
            'Official site', None),
        '城崎溫泉 外湯': ('Kinosaki Onsen public baths (sotoyu, 外湯)', 'Toyooka, Hyogo',
            "Toyooka City's official tourism site says Kinosaki's public baths admit tattoos of any size without covering. Baths inside ryokan follow "
            "each ryokan's own rules. Satono-yu, one of the public baths, has been closed since the end of March 2024.", 'Official site', None),
        '空庭温泉 OSAKA BAY TOWER': ('Solaniwa Onsen OSAKA BAY TOWER (空庭温泉)', 'Osaka',
            'Fine only if stickers sold inside fully cover the tattoo. Since December 2023 there has been no limit on the number of stickers '
            '(on a trial basis).', 'Official site', None),
        '別府市營溫泉（竹瓦溫泉、鐵輪むし湯等）': ('Beppu city-run baths (Takegawara Onsen, Kannawa Mushiyu and others)', 'Beppu, Oita',
            "Beppu City's Enjoy Onsen site lists them as tattoo-friendly, and Oita Prefecture's official tourism site names individual baths, "
            'such as Shibaseki Onsen and Ta no Yu, as fine.', 'Official site', 'Source 2'),
        '指宿 砂むし会館 砂楽': ('Ibusuki sand bath hall Saraku (砂むし会館 砂楽)', 'Ibusuki, Kagoshima',
            'You can bathe. For the sand bath, cover tattoos with the yukata; in the indoor baths, cover them as much as you can and keep it short.',
            'Official site', None),
        '琉球溫泉 波之上の湯（HOTEL SANSUI NAHA）': ('Ryukyu Onsen Naminoue no Yu (HOTEL SANSUI NAHA)', 'Naha, Okinawa',
            'Fill in a declaration form and you can use the hot spring and the pool.', 'Official site', None),
        '沖繩かりゆしビーチリゾート オーシャンスパ': ('Okinawa Kariyushi Beach Resort Ocean Spa', 'Onna, Okinawa',
            'The official site says people with tattoos can now use it.', 'Official site', None),
        '星野リゾート（界、OMO、リゾナーレ等）': ('Hoshino Resorts (KAI, OMO, RISONARE and others)', 'Chain, across Japan',
            'The official site says there are no restrictions for guests with tattoos, but use of the large baths may be refused if staff judge '
            'that other guests might be frightened.', 'Official site', None),
        'ドーミーイン': ('Dormy Inn (ドーミーイン)', 'Chain, across Japan',
            'Not allowed as a rule, but some branches keep cover stickers, and if they cover the tattoo you can bathe, usually with up to two '
            'stickers. Stickers are limited and may run out.', 'Official site', None),
        # ng
        '東京ドーム天然温泉 Spa LaQua': ('Spa LaQua, Tokyo Dome City', 'Bunkyo, Tokyo',
            'Tattoos, body paint and tattoo stickers all mean no entry.', 'Official site', None),
        'おふろの王様': ('Ofuro no Ousama (おふろの王様)', 'Chain in Tokyo, Kanagawa and elsewhere',
            'No entry with tattoos, even covered with stickers.', 'Official site', None),
        '極楽湯': ('Gokurakuyu (極楽湯)', 'Chain, across Japan',
            'Tattoos, fashion tattoos and tattoo stickers all mean no entry.', 'Official site', None),
        '竜泉寺の湯 八王子みなみ野店': ('Ryusenji no Yu, Hachioji Minamino (竜泉寺の湯)', 'Hachioji, Tokyo',
            "Tattoos aren't allowed, even with stickers. The chain's two Metsä branches do allow stickers.", 'Official site', None),
        '横浜みなとみらい 万葉倶楽部': ('Manyo Club, Yokohama Minatomirai (万葉倶楽部)', 'Yokohama, Kanagawa',
            "Tattoos, tattoo stickers and body paint all mean no entry. Some websites say two stickers are fine; the official site doesn't say that.",
            'Official site', None),
        'スカイスパYOKOHAMA': ('Sky Spa YOKOHAMA (スカイスパ)', 'Yokohama, Kanagawa',
            'Tattoos are not allowed as a rule, even with stickers.', 'Official site', None),
        '箱根湯本温泉 天成園': ('Tenseien, Hakone-Yumoto (天成園)', 'Hakone, Kanagawa',
            'Tattoos and tattoo stickers both mean no entry, for day visitors and hotel guests alike.', 'Official site', None),
        'あかん遊久の里 鶴雅': ('Akan Yuku no Sato Tsuruga (鶴雅)', 'Lake Akan, Hokkaido',
            "With tattoos you can't use the large baths.", 'Official site', None),
        'スパワールド 世界の大温泉': ('Spa World (スパワールド)', 'Osaka', 'No entry with tattoos, even with stickers.', 'Official site', None),
        '天然温泉 なにわの湯': ('Naniwa no Yu (なにわの湯)', 'Osaka', "With tattoos you can't bathe.", 'Official site', None),
        '神戸ハーバーランド温泉 万葉倶楽部': ('Manyo Club, Kobe Harborland (万葉倶楽部)', 'Kobe, Hyogo',
            'Tattoos, tattoo stickers and body paint all mean no entry.', 'Official site', None),
        '琉球溫泉 龍神の湯（瀬長島ホテル）': ('Ryukyu Onsen Ryujin no Yu (Senagajima Hotel)', 'Tomigusuku, Okinawa',
            "With tattoos you can't bathe, and there are no private baths.", 'Official site', None),
        # private
        '共立リゾート的溫泉旅館': ('Kyoritsu Resort hot spring ryokan (共立リゾート)', 'Chain, across Japan',
            "Tattoos of any size aren't allowed in the large baths; use the in-room bath or a private bath instead.", 'Official site', None),
        '伊東園ホテルズ': ('Itoen Hotels (伊東園ホテルズ)', 'Kanto, Izu, Tohoku and elsewhere',
            "Large baths and open-air baths aren't allowed as a rule; use the in-room bath or a private bath.", 'Official site', None),
        'ユインチホテル南城': ('Yuinchi Hotel Nanjo (ユインチホテル南城)', 'Nanjo, Okinawa',
            "Tattoos of any size aren't allowed in the large bath; the annex has private baths. Some websites mark it as fine; "
            "the official site doesn't say that.", 'Official site', None),
        '黑川溫泉': ('Kurokawa Onsen (黒川温泉)', 'Kumamoto',
            'The ryokan association says each ryokan handles it differently and will explain individually. Ask first with its inquiry form, '
            'or use a private bath.', 'Official site', None),
        # unknown
        '道後溫泉（本館、飛鳥乃湯泉、椿の湯）': ('Dogo Onsen (Honkan, Asuka-no-Yu, Tsubaki-no-Yu)', '',
            "Some guides say it's fine, but Dogo Onsen's official Japanese and English pages currently say nothing about tattoos.", None, None),
        '白浜 崎の湯': ('Saki-no-Yu, Shirahama (崎の湯)', '', "Some guides say it's fine; Shirahama Town's page says nothing.", None, None),
        '東京、京都、大阪的個別錢湯': ('Individual sento in Tokyo, Kyoto and Osaka', '',
            "Most sento have no website, or say nothing about tattoos on it. The Tokyo sento association's site has no tattoo rules either. "
            "The Japan National Tourism Organization (JNTO) says sento usually accept tattoos, but it's best to check first.", None, None),
    }
    _ETO_PORTAL = {
        '別府 Enjoy Onsen 刺青友善溫泉地圖（別府市經營，英文）': 'Beppu Enjoy Onsen: map of tattoo-friendly baths (run by Beppu City)',
        'Visit Oita 大分縣官方觀光網站：刺青友善溫泉（英文，逐家寫條件）':
            "Visit Oita, Oita Prefecture's official tourism site: tattoo-friendly onsen, with each place's conditions",
        'Visit Kinosaki 城崎溫泉刺青說明（豐岡市官方觀光網站，英文）': "Visit Kinosaki: tattoos at Kinosaki Onsen (Toyooka City's official tourism site)",
        '觀光廳 旅館問答（官方繁中版）': 'Japan Tourism Agency ryokan Q&A (official)',
    }
    _ETO_STEP = {
        '毛巾、肥皂沒帶也沒關係，多數錢湯櫃台有賣小包肥皂、洗髮精和毛巾。':
            "You don't need to bring a towel or soap; most sento sell small packs of soap and shampoo, and towels, at the front desk.",
        '鞋櫃的木牌（鑰匙）抽起來帶著，不要弄丟；置物櫃鑰匙套在手腕上。':
            "Pull out the wooden tag (the key) from your shoe locker and keep it with you; don't lose it. Wear the clothes-locker key on your wrist.",
        '衣服全部脫掉，不能穿內衣或泳衣。': 'Take off all your clothes; no underwear or swimsuits.',
        '先用熱水沖身體（掛け湯），最好洗完身體再進浴池。':
            'Rinse your body with hot water first (kakeyu, 掛け湯); ideally wash fully before getting into the bath.',
        '毛巾不要放進浴池，長頭髮綁起來。': 'Keep your towel out of the bath, and tie up long hair.',
        '不要自己加冷水，熱的湯泡 5～10 分鐘、溫的大約 20 分鐘。':
            "Don't add cold water yourself. Soak 5 to 10 minutes in a hot bath, about 20 minutes in a warm one.",
        '沖澡時小心不要噴到隔壁；回更衣室前先把身體擦乾。':
            "Take care not to spray the person next to you when showering, and dry off before going back to the changing room.",
        '更衣室和浴室不能用手機、不能拍照。': 'No phones and no photos in the changing room or the bathing area.',
        '東京都 7 歲以上的孩子不能進異性浴室。': "In Tokyo, children aged 7 and over can't go into the bath for the opposite sex.",
        '三溫暖有些要另外付錢，在櫃台問。': 'Some saunas cost extra; ask at the front desk.',
    }
    _ETO_KK = {'27383': ('Hakone Kowakien Yunessun 1-day pass', 'Hakone, Kanagawa'),
               '32103': ('Solaniwa Onsen OSAKA BAY TOWER admission', 'Osaka')}
    _ETO_BADGE = {'ok': 'Allowed', 'cover': 'Sticker needed', 'cond': 'Conditions'}

    _eto_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()

    def _eto_lk(u, t):
        lang = ('zh' if 'list_tw' in u else
                'en' if any(x in u for x in ('visitkinosaki.com', '/en/', 'enjoyonsen.city.beppu-jp.com')) else 'ja')
        note = {'zh': ' (in Chinese)', 'en': '', 'ja': ' (in Japanese)'}[lang]
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    def _eto_list(xs, where, badge=None):
        out = []
        for x in xs:
            e = _ETO_TX.get(x['name'])
            if not e:
                _en_todo.append(f'刺青：{where}「{x["name"]}」沒有英文')
                continue
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span>'
                       + (f'<span class="xbadge">{html.escape(badge(x))}</span>' if badge else '')
                       + (f'<span class="xbadge">{html.escape(e[1])}</span>' if e[1] else '') + '</div>'
                       f'<div class="xt">{html.escape(e[2])}</div>'
                       + (f'<div class="xw">{_eto_lk(x["src"], e[3] or "Official site")}'
                          + (f' · {_eto_lk(x["src2"], e[4] or "Source 2")}' if x.get('src2') else '') + '</div>' if x.get('src') else '')
                       + '</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    _eto_ok = _ETO['ok']
    _eto_n = {k: sum(1 for x in _eto_ok if x['kind'] == k) for k in _ETO_BADGE}
    _eto_ng = _ETO['ng']
    _eto_S = _ETO['sento']
    _eto_new = _eto_today >= datetime.date.fromisoformat(_eto_S['from'])
    _eto_adult = _eto_S['adult'] if _eto_new else _eto_S['prev_adult']
    _eto_from = _en_md(_eto_S['from']) + ', ' + _eto_S['from'][:4]
    _eto_price_note = (f' (since {_eto_from}; before that, ¥{_eto_S["prev_adult"]} for adults)' if _eto_new
                       else f' (¥{_eto_S["adult"]} for adults from {_eto_from})')

    _eto_steps = []
    for _s in _eto_S['steps']:
        if _s not in _ETO_STEP:
            _en_todo.append(f'刺青：錢湯步驟「{_s[:12]}」沒有英文')
            continue
        _eto_steps.append(_ETO_STEP[_s])

    _eto_portals = []
    for _p in _ETO['portals']:
        if _p['name'] not in _ETO_PORTAL:
            _en_todo.append(f'刺青：查詢入口「{_p["name"]}」沒有英文')
            continue
        _eto_portals.append(_eto_lk(_p['src'], _ETO_PORTAL[_p['name']]))

    _eto_kk = []
    for _it in _ETO.get('kkday') or []:
        if _KK1 and str(_it['id']) in _KK1:
            continue
        _e = _ETO_KK.get(str(_it['id']))
        if not _e:
            _en_todo.append(f'刺青：KKday 商品 {_it["id"]} 沒有英文名稱')
            continue
        _eto_kk.append({'provider': 'kkday', 'id': _it['id'], 'url': f'https://www.kkday.com/en/product/{_it["id"]}',
                        'name': _e[0], 'area': _e[1], 'note': ''})

    _eto_okn = ', '.join(_ETO_TX[x['name']][0].split(' (')[0] for x in _eto_ok if x['kind'] == 'ok' and x['name'] in _ETO_TX)
    _eto_faq = [
        ('Can I use Japanese hot springs if I have tattoos?',
         "It depends on the facility. No Japanese law bans people with tattoos from bathing, and in 2016 the Japan Tourism Agency told the "
         'industry that turning away foreign visitors only because of a tattoo is inappropriate, but each facility can set its own rules. '
         f'Of the places on this page, {len(_eto_ok)} say on their official sites that you can go in ({_eto_n["cover"]} of them need the '
         f"facility's stickers and {_eto_n['cond']} have other conditions), and {len(_eto_ng)} say you can't."),
        ('Can I go to a sento (public bathhouse)?',
         "Most sento have no website or say nothing about tattoos, and the Tokyo sento association's site doesn't either. The Japan National "
         "Tourism Organization (JNTO) says sento usually accept tattoos, but it's best to check first. Some say yes on their official site, "
         'such as Koganeyu in Kinshicho.'),
        ('Can I bring my own cover stickers?',
         "It depends. Many places only accept their own stickers sold at the front desk, and limit how many: Mori no Yu at Yunessun allows two of "
         'its stickers, utatane one. Some ban even tattoo stickers, such as Manyo Club in Yokohama Minatomirai and Spa LaQua.'),
        ('Where can I be most sure of getting in?',
         f'Places whose official sites say you can go in without covering: {_eto_okn}. The official tourism sites of Beppu City, Oita Prefecture '
         'and Toyooka City (for Kinosaki) also explain their tattoo-friendly hot springs.'),
        ("What if the large bath doesn't allow tattoos?",
         "Look for a ryokan with a private bath (kashikiri-buro, 貸切風呂) or a bath in your room. The Japan Tourism Agency's ryokan Q&A says "
         'some ryokan have private baths and in-room baths besides the large bath, which you can use with tattoos; Kyoritsu Resort and '
         'Itoen ryokan, for example, ask guests to use those instead.'),
        ('How much does a Tokyo sento cost?',
         f'¥{_eto_adult} for adults, ¥{_eto_S["child"]} for elementary school children and ¥{_eto_S["infant"]} for preschoolers{_eto_price_note}. '
         'The Tokyo Metropolitan Government sets one price for all sento. Some saunas cost extra.'),
    ]
    _eto_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _eto_faq]},
                         ensure_ascii=False)
    write('en/japan-tattoo-onsen/index.html',
      en_head(f'Tattoos at Japanese Onsen and Sento: {len(_eto_ok)} Places Whose Official Sites Say Yes, {len(_eto_ng)} That Say No, and Sticker Rules',
              f'No Japanese law bans bathing with tattoos, but each facility sets its own rules. Here are {len(_eto_ok)} places whose official sites say '
              f'you can go in (Kusatsu, Kinosaki, Beppu, Yamato no Yu near Narita and more), the sticker rules, {len(_eto_ng)} places that say no, '
              "what the Japan Tourism Agency said, and private baths as a fallback. All from official sites.",
              '/japan-tattoo-onsen/', '<script type="application/ld+json">' + _eto_ld + '</script>')
      + en_topnav('/japan-tattoo-onsen/')
      + '<h1>Can you use onsen and sento in Japan with tattoos?</h1>'
      + "<p class=\"lede\">No Japanese law bans people with tattoos from bathing, and the Japan Tourism Agency has asked the industry not to turn "
        'away foreign visitors just because of a tattoo. Still, each facility sets its own rules: some have no restrictions, some ask you to '
        "cover up with their own stickers, and some won't let you in even with stickers. This page only lists what official sites (or city and "
        f"prefecture tourism sites) say, checked on {_ETO['checked']}. Places whose official sites say nothing are listed separately, not counted as yes or no.</p>"
      + '<div class="today"><div class="tday">The short answer</div>'
        "<div class=\"tans\">No law against it; each place decides</div>"
        f'<div class="tsub">Of the places on this page, {len(_eto_ok)} say on their official sites that you can go in: {_eto_n["cover"]} need '
        f"the facility's stickers and {_eto_n['cond']} have other conditions. {len(_eto_ng)} say no. Check the official site before you go.</div></div>"
      + '<div class="tldr"><ul>'
        "<li><b>Use the facility's stickers.</b> Many places only accept the stickers sold at their front desk, and limit how many; "
        "your own may not count.</li>"
        "<li><b>Rules can differ for foreigners and Japanese.</b> The agency's guidance is aimed at foreign visitors, and some places let only "
        'foreign tourists in with stickers, after checking a passport.</li>'
        "<li><b>If the large bath says no, find a private bath.</b> Private baths and in-room baths can be used with tattoos.</li>"
        '</ul></div>'
      + '<h2>What the law and the Japan Tourism Agency say</h2>' + _eto_list(_ETO['rules'], '規定')
      + '<h2>Official sites that say yes</h2>'
      + "<p>'Sticker needed' means you have to cover tattoos with the facility's own stickers; 'Conditions' means other limits, such as group size, "
        'who you are, or a declaration form.</p>'
      + _eto_list(_eto_ok, '可以', lambda x: _ETO_BADGE[x['kind']])
      + '<h2>Official sites that say no</h2>'
      + "<p>Most of these don't allow tattoo stickers or body paint either, so covering up won't get you in.</p>"
      + _eto_list(_eto_ng, '不行')
      + '<h2>If the large bath says no: private and in-room baths</h2>' + _eto_list(_ETO['private'], '貸切')
      + "<h2>Listed online as tattoo-friendly, but the official site doesn't say</h2>"
      + "<p>These often appear on 'tattoo OK' lists, but their official sites currently say nothing. That doesn't mean no, only that it can't be "
        f"confirmed, so ask before you go. ({_eto_lk(_ETO['unknown_src'], 'JNTO on tattoo-friendly onsen')})</p>"
      + _eto_list(_ETO['unknown'], '沒寫')
      + '<h2>How to use a sento</h2>'
      + f'<p>Tokyo sento prices are set by the Tokyo Metropolitan Government and are the same everywhere: ¥{_eto_adult} for adults, '
        f'¥{_eto_S["child"]} for elementary school children, ¥{_eto_S["infant"]} for preschoolers{_eto_price_note}. '
        f'A book of 10 tickets valid at sento across Tokyo costs ¥{_eto_S["ticket10"]:,}. ({_eto_lk(_eto_S["src"], "Tokyo sento association")})</p>'
      + '<ul class="pick">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _eto_steps) + '</ul>'
      + f'<p class="disc">Steps based on {_eto_lk(_eto_S["howto_src"], "the Tokyo sento association guide to using a sento")} and the Japan Tourism Agency ryokan Q&A.</p>'
      + '<h2>Official places to check</h2>'
      + '<ul class="pick">' + ''.join(f'<li>{x}</li>' for x in _eto_portals) + '</ul>'
      + (adbox_tickets(_eto_kk, 'en_tattoo', 'Hot spring tickets', 'Check the tattoo rules above before you book',
                       "The tattoo information on these product pages may be older than the official sites; go by the official site. "
                       "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _eto_kk else '')
      + faq_visible(_eto_faq, 'FAQ')
      + f'<p class="disc">Rules as stated on each official site and posted at each facility, checked on {_ETO["checked"]}; they can change at any time.</p>'
      + en_foot(bool(_eto_kk)))
    pages.append(('/en/japan-tattoo-onsen/', 0.6))
