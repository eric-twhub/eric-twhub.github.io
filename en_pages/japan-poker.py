# page: /japan-poker/ | Poker shops: no-money Texas hold'em in Tokyo | Shows and entertainment
# 日本撲克店英文版。資料同 poker.json；英文翻譯放在這個檔，以中文的店名／項目名稱對應。
# _EPO_OF 是翻譯當時 poker.json（不含 checked、products、_說明）加上中文 FAQ 的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _EPO_OF 換成建置印出的新雜湊。
# 英文頁不放 Klook（商品與 platform_diff 裡講 Klook 的那幾條都不放），KKday 改連 kkday.com/en/。
# platform_diff 只留講 KKday 的；_EPO_DIFF 值為 None 的是刻意不放（講 Klook，或講中文導覽）。
if 'PO' in globals():
    _EPO_OF = '88e030f8'

    def _epo_lk(u, t):
        if '/zh-hant/' in u:
            lang, note = 'zh', ' (in Chinese)'
        else:
            lang, note = 'ja', ' (in Japanese)'
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    _EPO_NA = ('Not stated officially', "Other languages, age limits and whether to book aren't on the official site.")
    # 店名 → 英文欄位；pts：中文項目名稱 → (英文名稱, 英文內文, src_t, src2_t)
    _EPO_SHOP = {
     'NEKOKAJI 秋葉原': {
        'en': 'NEKOKAJI Akihabara',
        'area': 'Akihabara, 1 min walk from the Electric Town exit of JR Akihabara Station',
        'fee': '¥2,000 (entry ¥1,000 + unlimited soft drinks ¥1,000), no time limit; if your chips go down, you pay ¥10 per $1 lost when you leave',
        'lesson': 'Free, 15 to 30 minutes',
        'hours': 'Weekdays 15:00 to 24:00, weekends and holidays 11:00 to 24:00',
        'theme': 'Cat-ear maid dealers; English and Korean spoken',
        'pts': {
         '收費方式': ('How charging works',
            'The basic charge is ¥2,000 (¥1,000 entry plus ¥1,000 for unlimited soft drinks), with no time limit. Women pay no entry fee, so ¥1,000. '
            'The official site adds that only if your chips have gone down, you pay for the difference when you leave, at ¥10 per $1 of play chips; '
            "if they haven't gone down, you pay nothing more. Alcohol is from ¥700 a glass, and on the 22nd of each month alcohol is all-you-can-drink all day.",
            'Official price info', None),
         '不能換錢': ('No cash',
            "The official FAQ says chips can't be exchanged for cash or for prizes.", 'Official FAQ', None),
         '新手': ('Beginners',
            'A free beginner lesson of about 15 to 30 minutes starts from hand rankings and how to bet. No booking needed, solo visitors are fine, '
            'and there are 70 seats.', 'Official info', None),
         '語言': ('Language',
            'The Japanese site says there are staff who speak English and Korean; the official Traditional Chinese page says there are currently '
            'no Chinese-speaking staff.', 'Official FAQ', 'Official Traditional Chinese page'),
         '年齡與證件': ('Age and ID',
            "The official site says there's no age limit, but under-18s face restrictions at night under local ordinance, and at some hours they need "
            "a parent with them. You don't need ID or a passport to get in. The shop is non-smoking; the smoking area is outside.",
            'Official FAQ', None),
         '錦標賽': ('Tournaments',
            'The official site says there are tournaments every day, with entry fees that vary. In the daily tournaments the top 10% earn ranking '
            "points by place, and the top 30 on points are invited to a final. The monthly SUNDAY MILLION TOKYO calls itself a 'prize match' "
            "(プライズマッチ); for its prizes see 'Tournament prizes' below.",
            'Official final info', None),
        }},
     'アキバギルド': {
        'en': 'Akiba Guild',
        'area': 'Akihabara, Kogure Building 4F, 1-11-6 Sotokanda, Chiyoda City',
        'fee': 'Entry ¥1,000 + $150 in chips for ¥2,000 (first visit only)',
        'lesson': "Taught by maid dealers (the site doesn't say whether it costs extra)",
        'hours': 'Weekdays 15:00 to 23:00, weekends and holidays 11:00 to 23:00',
        'theme': 'Maid dealers; other languages not stated',
        'pts': {
         '收費方式': ('How charging works',
            'Entry is ¥1,000, and you buy chips separately: $150 for ¥2,000 (first visit only) or $300 for ¥3,000. There is also a ¥5,000 plan '
            "(entry, $400 in chips, one drink and a souvenir). Chips can't be exchanged for cash.", 'Official prices', None),
         '店的樣子': ("What it's like",
            "The official site describes an 'amusement casino' where you play poker and blackjack with maid dealers, who teach you from the rules up, "
            'so first-timers can play.', 'Official site', None),
         '官方沒寫': ('Not stated officially',
            "The site's text doesn't cover other languages, age limits, whether to book, or tournament fees and prizes (most event notices are images).",
            None, None),
        }},
     '秋葉原カジノクエスト': {
        'en': 'Akihabara Casino Quest',
        'area': 'Akihabara, 5 min walk from JR Akihabara Station, 2 min from Suehirocho Station (Ginza Line)',
        'fee': 'From ¥3,000 in total (150 chips for ¥2,000 + all-you-can-drink from ¥1,000)',
        'lesson': 'Taught by the dealers',
        'hours': 'Weekdays 17:00 to 23:00, Saturdays 13:00 to 23:00, Sundays and holidays 13:00 to 22:30',
        'theme': 'All-female dealers in original uniforms; other languages not stated',
        'pts': {
         '收費方式': ('How charging works',
            'The official Q&A says a first visit starts from ¥3,000 in total: 150 chips for ¥2,000 and an all-you-can-drink plan from ¥1,000. '
            "First-time visitors also get an 'experience points card' worth up to ¥8,000 off.", 'Official Q&A', None),
         '新手': ('Beginners',
            "The official site says it's fine if you don't know the rules at all; dealers teach at your pace.", 'Official Q&A', None),
         '官方沒寫': _EPO_NA + (None, None),
        }},
     'GoodGame Poker Live 渋谷': {
        'en': 'GoodGame Poker Live Shibuya',
        'area': 'Shibuya, JouleShibuya 10F, 12-9 Udagawacho, about 5 min walk from Shibuya Crossing',
        'fee': 'One drink on your first visit; chips from $250 for ¥3,000',
        'lesson': 'Free, about 20 minutes',
        'hours': '12:00 to 24:00, open every day',
        'theme': 'Regular poker room; other languages not stated',
        'pts': {
         '收費方式': ('How charging works',
            'On your first visit you order one drink. At regular tables you buy chips when you arrive: $250 for ¥3,000, $600 for ¥5,000, '
            '$1,300 for ¥10,000. The beginner tournament GG Beginners 3K costs ¥3,000 to enter.', 'Official branch page', None),
         '新手': ('Beginners',
            'A free lesson for beginners of about 20 minutes covers the basic rules, how a game flows and table etiquette.', 'Official site', None),
         '其他分店': ('Other branches',
            'The Shinjuku branch is in front of Seibu-Shinjuku Station (WAMALL 3F, 1-25-3 Kabukicho) and stays open until 5:00 on Fridays and '
            'Saturdays; Osaka has two branches, in Namba and Umeda.', 'Shinjuku branch site', None),
         '官方沒寫': _EPO_NA + (None, None),
        }},
     'Casino Live Tokyo': {
        'en': 'Casino Live Tokyo',
        'area': 'Kabukicho, Shinjuku, 3 min walk from the east exit of JR Shinjuku Station, 2 min from Seibu-Shinjuku Station',
        'fee': 'Entry is one drink; chips from $150 for ¥2,000',
        'lesson': 'Dealers explain',
        'hours': 'Mon to Thu 15:00 to 23:00, Fri 15:00 to 5:00 the next morning, weekends and holidays 12:00 to 23:00',
        'theme': 'Also blackjack and baccarat; other languages not stated',
        'pts': {
         '收費方式': ('How charging works',
            'Entry is one drink. Chips: $150 for ¥2,000, $300 for ¥3,000, $600 for ¥5,000, $1,500 for ¥10,000. There is a ¥700 service charge, '
            'waived if you play at regular tables or in tournaments. Choosing a dealer costs ¥2,000 per 30 minutes. Chips can\'t be exchanged for '
            'cash, taken home, or lent or passed between customers.', 'Official prices', None),
         '新手': ('Beginners',
            "The official site says beginners are welcome and dealers will explain how to play. Besides poker there's blackjack and baccarat.",
            'Official first visit page', None),
         '官方沒寫': ('Not stated officially',
            "Other languages, age limits and tournament prizes aren't on the official site.", None, None),
        }},
     "m HOLD'EM 目黒": {
        'en': "m HOLD'EM Meguro",
        'area': 'Meguro, 2F, 1-3-15 Meguro, Meguro City (リードシー目黒ウェストビル)',
        'fee': 'Beginner lesson ¥3,300 (about 1 hour, one drink included); regular tables from ¥3,500',
        'lesson': '¥3,300, about 1 hour',
        'hours': 'Weekdays 17:00 to 23:00, weekends and holidays 13:00 to 23:00',
        'theme': 'Regular poker room; cashless only',
        'pts': {
         '收費方式': ('How charging works',
            'The beginner lesson is ¥3,300 (tax included): about 1 hour of play with one drink, and you get 500Pt in play chips afterwards. '
            'Regular tables from ¥3,500. Sitting only at the bar is ¥500. Cashless payment only; no cash.', 'Official branch page', None),
         '許可與不賭錢': ('Licensed, no money involved',
            'The official site says it holds an adult entertainment business license (category 5), no money is involved, and no gambling of any '
            'kind takes place in the shop.', 'Official FAQ', None),
         '年齡與預約': ('Age and booking',
            "The official site says there's no age limit and children are welcome; under-16s without a parent can't enter after 18:00, and "
            "under-18s can't enter after 22:00. No booking needed, but the site asks you to register as a member in the Waitinglist app beforehand.",
            'Official FAQ', None),
        }},
     'D.D Poker 高田馬場': {
        'en': 'D.D Poker Takadanobaba',
        'area': 'Takadanobaba, Takadanobaba Fuji Building 2F, 1-22-7 Takadanobaba, Shinjuku City',
        'fee': 'Free beginner lesson; beginner table ¥3,500, unlimited beginner chips ¥5,000 (one drink included)',
        'lesson': 'Free, 1 hour',
        'hours': 'The home page says 13:00 to 24:00, the access page 18:00 to 24:00',
        'theme': 'Regular poker room; discounts for students and women',
        'pts': {
         '收費方式': ('How charging works',
            'The 1-hour beginner lesson is free. Beginner regular table ¥3,500; the unlimited beginner chips plan is ¥5,000 (one drink included). '
            'At regular tables your first chip purchase of 50BB for ¥2,500 is required and counts as the facility fee. '
            'The official site says nothing is ever exchanged for money.', 'Official prices', None),
         '營業時間': ('Opening hours',
            "The home page says 13:00 to 24:00, open every day; the access page says weekdays 18:00 to 24:00. They don't match, so ask the shop "
            'before you go.', 'Official access page', None),
         '官方沒寫': ('Not stated officially',
            "Other languages, age limits and whether to book aren't on the official site. KKday sells a seat reservation for this shop "
            '(seat only; play not included).', None, None),
        }},
    }
    _EPO = {
     # law
     '屬於「遊戲中心」那一類': ('The same category as game arcades',
        'Article 2(1)(v) of the Fueiho (the law on adult entertainment businesses) covers game arcades and similar businesses, and Article 3 of its '
        "enforcement regulations lists 'roulette tables, playing cards and card tables'. The Tokyo police say a shop that lets customers play poker "
        "with cards and tables needs this kind of license as a rule, and that the 'casino' in 'amusement casino' (アミューズメントカジノ) doesn't mean gambling.",
        'Tokyo police', 'Enforcement regulations'),
     '店家不能依輸贏給獎品': ("Shops can't give prizes based on results",
        'Article 23(2): a category 5 business may not give prizes based on game results. Article 23(3) adds that it may not let customers take chips '
        "out of the shop, or issue a written note saying it is holding chips for them. The National Police Agency's site also says amusement casinos "
        'are barred by law from giving prizes based on game results.', 'The Act', 'National Police Agency'),
     '未滿 18 歲晚上 10 點後不能進': ('No under-18s after 22:00',
        'Article 22: a category 5 business may not let anyone under 18 in from 22:00 to 6:00, and may not give alcohol or tobacco to anyone under 20. '
        "A Tokyo ordinance adds that under-16s need a parent with them from 18:00 to 22:00. Shops' own rules are often stricter than the law; "
        "the shop's rule is what counts.", 'The Act', 'Tokyo ordinance'),
     '賭錢就是賭博罪，客人也算': ('Playing for money is gambling, for customers too',
        'Article 185 of the Penal Code: gambling is punishable by a fine of up to ¥500,000 or a petty fine (betting things for momentary entertainment '
        "excepted). Article 186: habitual gambling, and running a gambling place for profit, carry imprisonment. Osaka police guidance for operators "
        "says having players compete for prize money by results or tournament placing is gambling, and so is turning chips into money paid into "
        "players' bank accounts through a third party.", 'Penal Code', 'Osaka police'),
     # prizes
     'NEKOKAJI 秋葉原：SUNDAY MILLION TOKYO': ('NEKOKAJI Akihabara: SUNDAY MILLION TOKYO',
        "A monthly tournament the shop lists on DMM's poker event page: entry ¥15,000 (re-entry ¥10,000). 1st place gets a custom trophy plus "
        "270,000 'miles' (マイル), 2nd to 7th get 130,000 to 20,000 miles, and 8th and 9th a ¥12,000 voucher for the next event. The page says miles "
        "can be used to apply for player contracts for overseas tournaments and to pay in the shop, with no expiry. The shop's own site also has a "
        "'jackpot' (ジャックポット): a pool built up from $5 taken from each hand after the flop, paid out when someone gets a royal flush or similar hand.",
        'DMM event page (read Nov 29)', 'Official price info'),
     'GoodGame Poker Live 渋谷：JG Free 參加權': ('GoodGame Poker Live Shibuya: JG Free entries',
        "The beginner tournament GG Beginners 3K costs ¥3,000 to enter, and 1st place gets 18 'JG Free' entries. The official site explains that "
        'JG Free is the JOPT Games club, where entries earned from results at shops are used to play free tournaments.',
        'Official branch page', None),
     '警察廳 2026-10-23 對業界的講話': ("The National Police Agency's remarks to the industry, Oct 23, 2026",
        'As published by the industry group JPBA: giving prizes by tournament placing, or exchanging chips won at regular tables for prizes, '
        "is not allowed. Even under names like 'player contract', 'event support' or 'provided by a sponsor', if it is in effect giving property "
        'benefits based on game results, it may breach the Fueiho or amount to gambling.', 'JPBA press release', None),
     '業界指引 2026-10-31 第 1 版': ('Industry guidelines, 1st edition, Oct 31, 2026',
        "Article 4 of the JPBA and PPCJ 'Amusement Poker Store Operation Guidelines' (アミューズメントポーカー店舗運用ガイドライン) counts in-shop currency, "
        "points, gift vouchers and tickets that waive entry fees as prizes; plain certificates and trophies don't count. Article 3 notes that "
        'property benefits include those given under names such as player contracts. The guidelines themselves state that they have not been '
        'approved by the National Police Agency or any other authority.', 'JPBA guidelines', None),
     # cases
     '2026-11-18 岡山市北區的酒吧': ('Nov 18, 2026: a bar in Kita Ward, Okayama',
        "KSB: on the evening of the 18th, Okayama Central Police arrested the operator of 'BAR CHEVROLET' and 2 dealers in the act for running "
        'a gambling place for profit, and 8 customers aged 24 to 49 in the act for gambling; the customers were released after questioning. '
        'The bar let customers play poker for money and took a fee.', 'KSB', None),
     '2026-10-25 新宿區愛住町的大樓': ('Oct 25, 2026: a building in Aizumicho, Shinjuku',
        'TBS: according to the Tokyo police, 5 people including the person in charge were arrested in the act for letting customers play poker for '
        'money in a room of a building in Aizumicho, Shinjuku City, and taking a fee. The 7 male customers in the room at the time were also '
        'arrested in the act for gambling, then released.', 'TBS (archived)', None),
     '2026-07-03 新宿區的塔式公寓': ('Jul 3, 2026: a tower apartment in Shinjuku',
        'FNN: at an illegal poker gambling den in a room of a tower apartment in Shinjuku City, 7 people including the person in charge and 7 customers '
        'in their 20s to 40s, 14 in all, were arrested in the act.', 'FNN (archived)', None),
     '2023-05 大阪ミナミ的カジノバー': ('May 2023: a casino bar in Minami, Osaka',
        "Daily Sports: Osaka police arrested 10 men and women, including a director of the Japan Poker Association and the operator of the casino bar "
        "'Gijikaji' (ギジカジ), for running a gambling place for profit, and 11 customers for gambling. Customers' winnings were paid by the bar into "
        "the association's account and passed on to the customers' accounts minus a fee: an example of exchanging for money outside the shop.",
        'Daily Sports', None),
     '2026-11-18 兵庫縣：只辦比賽、沒有許可': ('Nov 18, 2026, Hyogo: tournaments without a license',
        'Asahi: Hyogo police announced the arrest of 4 people for operating without a license under the Fueiho. According to people involved in the '
        'investigation, a 3-day event drew over 500 entries, with entry fees from ¥3,000 to ¥100,000, and prizes by placing such as points usable '
        'at other game venues or Kobe beef.', 'Asahi', None),
     '2025-12 警視廳檢查 80 家店': ('Dec 2025: Tokyo police inspect 80 shops',
        "Jiji: the Tokyo police's public safety division inspected 80 amusement casinos in Tokyo at once, found 84 violations at 48 shops in Shibuya "
        'and elsewhere, and gave verbal guidance. The report says the Fueiho bars exchanging chips won for food and drink, or for points usable on '
        'paid services, as well as taking chips out of the shop or issuing holding notes. Tokyo had about 60 such shops in 2021 and about 200 in 2025.',
        'Jiji (archived)', None),
    }
    _EPO_DIFF = {
     'Klook 商品頁寫「只要不輸就可以一直玩下去」，沒有提到籌碼變少時離店要補錢（每 $1 補 10 円）；KKday 商品頁有寫。': None,
     'Klook 頁寫的費用「¥2,000（含 ¥1,000 入場費＋¥2,000 飲料）」加起來對不上，官網是飲料喝到飽 1,000 円。': None,
     'Klook、KKday 都寫 18 歲以上，官網寫沒有年齡限制、只有晚上依條例限制未滿 18 歲。':
        "The KKday listing says 18 and over; the official site says there's no age limit, only the ordinance limit on under-18s at night.",
     'Klook 寫入場時間到 21:00，官網營業到 24:00。': None,
     'KKday 寫有中文導覽，官方繁中頁寫目前沒有會說中文的店員。': None,
    }
    _EPO_UNK = {
     "除了 NEKOKAJI 和 m HOLD'EM，其他店官網都沒寫外語接待和年齡限制。":
        "Apart from NEKOKAJI and m HOLD'EM, none of the shops' official sites mention other languages or age limits.",
     '外國觀光客要不要帶護照：NEKOKAJI 官網寫入店不用證件，其他店官網沒寫。':
        "Whether overseas visitors need to bring a passport: NEKOKAJI's site says no ID is needed to enter; the other shops' sites don't say.",
     '各店錦標賽的獎品很多只公告在圖片或 X 上，本站沒有逐一讀。':
        "Many shops announce tournament prizes only in images or on X; this page hasn't gone through them one by one.",
    }
    _EPO_EXC = {
     'NEKOKAJI 新宿': ('NEKOKAJI Shinjuku',
        "A separate shop from the Akihabara one; its official site doesn't list entry or drink fees, gives two different sets of opening hours, "
        'and its news stops in 2023.'),
     'PokerBar D.D Fratz 高田馬場': ('PokerBar D.D Fratz Takadanobaba',
        'The price list is an image, and the official site gives two sets of opening hours.'),
     'イケブクロギルド（池袋）': ('Ikebukuro Guild (イケブクロギルド)', 'Game prices are only shown in images.'),
     'KKLIVE POKER': ('KKLIVE POKER', "Fees, prizes and age rules are all in images we couldn't read."),
     '東京 de POKER 渋谷': ('Tokyo de POKER Shibuya', 'The official site has no text on beginner lessons or fees.'),
     'ZEAL AMUSEMENT POKER BAR、ZIKU 西武新宿駅前店、Sunrise of Samurai': (
        'ZEAL AMUSEMENT POKER BAR, ZIKU (西武新宿駅前店), Sunrise of Samurai',
        "No official site found, so we couldn't confirm they're open."),
     'ポカベヤ 秋葉原': ('Pokabeya Akihabara (ポカベヤ)', 'Unstaffed private rooms for rent, not a shop you can walk into and play.'),
    }
    # KKday 商品 id → (英文名稱, 英文地區)；名稱依 KKday 英文站標題改寫。Klook 商品不放。
    _EPO_KK = {
     623410: ('NEKOKAJI: beginner poker with cat-ear maid dealers', 'Akihabara, Tokyo'),
     211626: ('DD Poker Takadanobaba: seat reservation only', 'Takadanobaba, Tokyo'),
    }

    _epo_src = {k: v for k, v in PO.items() if k not in ('checked', 'products', '_說明')}
    _epo_h = hashlib.sha1(json.dumps([_epo_src, _po_faq], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _epo_h != _EPO_OF:
        _en_todo.append(f'撲克：poker.json 或中文 FAQ 改過（新雜湊 {_epo_h}），對照英文更新後改 _EPO_OF')

    def _epo_list(xs, d, where):
        out = []
        for x in xs:
            e = d.get(x['name'])
            if not e:
                _en_todo.append(f'撲克：{where}「{x["name"]}」沒有英文')
                continue
            w = ''
            if x.get('src'):
                w = _epo_lk(x['src'], e[2] or 'Source') + (' · ' + _epo_lk(x['src2'], e[3] or 'Source 2') if x.get('src2') else '')
                w = f'<div class="xw">{w}</div>'
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>{w}</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    def _epo_pick(xs, d, where):
        out = []
        for x in xs:
            if x not in d:
                _en_todo.append(f'撲克：{where}「{x[:16]}」沒有英文')
                continue
            if d[x]:
                out.append(f'<li>{html.escape(d[x])}</li>')
        return out

    _epo_shops = []
    for s in _po_shops:
        if s['name'] not in _EPO_SHOP:
            _en_todo.append(f'撲克：店「{s["name"]}」沒有英文')
            continue
        _epo_shops.append((s, _EPO_SHOP[s['name']]))
    # 表格與標題的日文名：中文 name 本身是日文的店，括號裡放日文 name；其他放 json 的 ja
    _epo_ja = lambda s, e: s['name'] if s['ja'] == e['en'] or s['ja'].isascii() else s['ja']
    _epo_tbl = ('<div class="tw"><table><thead><tr><th>Shop</th><th>Where</th><th>First-visit charges</th><th>Beginner lesson</th>'
                '<th>Hours</th><th>Notes</th></tr></thead><tbody>'
                + ''.join(f'<tr><td>{_epo_lk(s["url"], e["en"])}<br><small>{html.escape(_epo_ja(s, e))}</small></td><td>{html.escape(e["area"])}</td>'
                          f'<td>{html.escape(e["fee"])}</td><td>{html.escape(e["lesson"])}</td><td>{html.escape(e["hours"])}</td>'
                          f'<td>{html.escape(e["theme"])}</td></tr>' for s, e in _epo_shops)
                + '</tbody></table></div>')
    _epo_maid = [e['en'] for s, e in _epo_shops if '女僕' in s['theme']]

    _epo_kk = []
    for it in _po_pr:
        if it['provider'] != 'kkday':
            continue
        e = _EPO_KK.get(int(it['id']))
        if not e:
            _en_todo.append(f'撲克：KKday 商品 {it["id"]} 沒有英文名稱')
            continue
        _epo_kk.append({'provider': 'kkday', 'id': it['id'], 'url': f'https://www.kkday.com/en/product/{it["id"]}',
                        'name': e[0], 'area': e[1], 'note': ''})
    _epo_diff = _epo_pick(PO['platform_diff'], _EPO_DIFF, '商品頁差異')

    _epo_faq = [
        ('Is it illegal to play Texas hold\'em in Japan?',
         "At shops with a Fueiho license that use only play chips, where chips can't be exchanged for money or prizes, the Tokyo police say the "
         "'casino' in 'amusement casino' doesn't mean gambling. Playing for cash is gambling under the Penal Code, and customers get arrested too: "
         'in 2026 there were cases in Shinjuku, Tokyo and in Okayama where customers were arrested in the act for gambling, mostly at underground, '
         'referral-only places playing directly for money.'),
        ('Can I exchange poker winnings for cash or prizes?',
         'No. Article 23(2) of the Fueiho bars these shops from giving prizes based on game results, and from letting customers take chips out. '
         'In December 2025 the Tokyo police inspected 80 shops and found violations at 48, including exchanging chips for drinks or for points '
         'usable on paid services.'),
        ('How much does it cost to play poker in Japan?',
         'Usually an entry fee or one drink, plus play chips. Examples from official sites: NEKOKAJI Akihabara is ¥2,000 with no time limit, '
         'but if your chips go down you pay ¥10 per $1 lost when you leave; Akiba Guild is ¥1,000 entry plus $150 in chips for ¥2,000; '
         'Akihabara Casino Quest starts from ¥3,000 in total.'),
        ('Are there poker shops with maid dealers in Akihabara?',
         f'Yes; this page covers {", ".join(_epo_maid)}. NEKOKAJI Akihabara\'s site says it has staff who speak English and Korean.'),
        ('How old do you have to be to go into a poker shop?',
         'The Fueiho bars under-18s from these shops from 22:00 to 6:00, and a Tokyo ordinance adds that under-16s need a parent with them from '
         "18:00 to 22:00. Shops' own rules are often stricter than the law; the KKday listing for NEKOKAJI says 18 and over."),
        ("Can I go if I don't know the rules?",
         'All the shops on this page say beginners are welcome: beginner lessons are free at NEKOKAJI Akihabara, GoodGame Poker Live and D.D Poker, '
         "and ¥3,300 at m HOLD'EM Meguro."),
    ]
    _epo_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _epo_faq]},
                         ensure_ascii=False)
    write('en/japan-poker/index.html',
      en_head(f'Poker in Japan: {len(_epo_shops)} No-Money Poker Shops in Tokyo, Fees, Beginner Lessons and the Law (Maid Dealers in Akihabara)',
              "Playing Texas hold'em in Japan (amusement poker): maid-dealer shops in Akihabara such as NEKOKAJI and Akiba Guild, and poker rooms in "
              'Shibuya, Shinjuku, Meguro and Takadanobaba, with entry and chip fees, beginner lessons and hours from official sites; why the law bars '
              'cash and prizes, the under-18 rules, and police cases against gambling.',
              '/japan-poker/', '<script type="application/ld+json">' + _epo_ld + '</script>')
      + en_topnav('/japan-poker/')
      + '<h1>Poker in Japan: how no-money poker works, fees and rules</h1>'
      + "<p class=\"lede\">Japan has many shops where you play Texas hold'em for play chips only (amusement poker, アミューズメントポーカー). "
        "Legally they're in the same category as game arcades, and chips can't be exchanged for money or prizes. In Akihabara there are even shops "
        f'where maid dealers teach you from scratch. Below are the fees and rules from the official sites of {len(_epo_shops)} shops in Tokyo, '
        f'plus what the law and the police say, checked on {PO["checked"]}.</p>'
      + '<div class="today"><div class="tday">Read this first</div><div class="tans">Chips can\'t be exchanged for money or prizes</div>'
        '<div class="tsub">Article 23(2) of the Fueiho. If a place asks you to bet cash, or says you can exchange winnings for money, it isn\'t this '
        'kind of shop, and customers can be arrested for gambling.</div></div>'
      + '<div class="tldr"><ul>'
        '<li><b>You pay entry plus chips.</b> Mostly from ¥2,000 to ¥3,500; at NEKOKAJI Akihabara you also pay if your chips go down.</li>'
        '<li><b>Beginners are welcome.</b> Most shops have beginner lessons, and some are free.</li>'
        "<li><b>No under-18s after 22:00.</b> Shops' own rules may be stricter.</li>"
        '</ul></div>'
      + f'<h2>{len(_epo_shops)} shops compared</h2>' + _epo_tbl
      + "<p class=\"disc\">'Not stated officially' means we couldn't find it on the official site, not that it doesn't exist. "
        'The price in the shop is what counts.</p>'
      + ''.join(f'<h2>{html.escape(e["en"])} ({html.escape(_epo_ja(s, e))})</h2><p>{html.escape(e["area"])} · {_epo_lk(s["url"], "Official site")}</p>'
                + _epo_list(s['points'], e['pts'], s['name']) for s, e in _epo_shops)
      + ('<h2>Where the KKday listing differs from the official site</h2><p>For NEKOKAJI Akihabara, go by the official site.</p>'
         '<ul class="pick">' + ''.join(_epo_diff) + '</ul>' if _epo_diff else '')
      + adbox_tickets(_epo_kk, 'en_poker', 'Poker in Japan', 'Beginner poker with cat-ear maid dealers in Akihabara, and a seat booking in Takadanobaba',
                      "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)
      + '<h2>The law</h2>' + _epo_list(PO['law'], _EPO, '法規')
      + '<h2>Tournament prizes</h2><p>Many shops run paid-entry tournaments where good placings win points, entries or trophies. Below, the shops\' '
        "own prize descriptions, the law, the National Police Agency's remarks and the industry guidelines are set side by side; this page doesn't "
        'judge which is legal. If you just want to try poker, regular tables and beginner lessons are enough.</p>'
      + _epo_list(PO['prizes'], _EPO, '獎品')
      + '<h2>Police cases</h2><p>Most of these are underground, referral-only places playing directly for cash, where customers were arrested too. '
        'The last two are about running tournaments without a license, and a Tokyo police inspection of licensed shops.</p>'
      + _epo_list(PO['cases'], _EPO, '案例')
      + "<h2>What official sources don't say</h2><ul class=\"pick\">" + ''.join(_epo_pick(PO['unknown'], _EPO_UNK, '官方沒寫')) + '</ul>'
      + '<h2>Shops checked but not included</h2><ul class="pick">'
      + ''.join(f'<li><b>{html.escape(_EPO_EXC[x["name"]][0])}</b>: {html.escape(_EPO_EXC[x["name"]][1])}</li>'
                for x in PO['excluded'] if x['name'] in _EPO_EXC or _en_todo.append(f'撲克：沒收的店「{x["name"]}」沒有英文'))
      + '</ul>'
      + faq_visible(_epo_faq, 'FAQ')
      + '<p class="disc">Shop details are as on each official site; laws are the current text on e-Gov, the Japanese government\'s law database. '
        f'Checked on {PO["checked"]}.</p>'
      + en_foot(bool(_epo_kk)))
    pages.append(('/en/japan-poker/', 0.6))
