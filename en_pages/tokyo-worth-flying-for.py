# page: /tokyo/worth-flying-for/ | Tokyo restaurants and shops worth flying back for, each checked | Shopping
# 東京值得為它再飛一次的店英文版。資料同 tokyo-picks.json；英文翻譯放在這個檔，以中文店名 n、更正表第一欄、沒解開那幾則的 t 對應。
# _ETP_OF 是翻譯當時 tokyo-picks.json（不含 checked）加上中文 FAQ 與分享圖卡清單 _TP_CARD 的雜湊：
# 中文改了會在建置時印「英文版待更新」，對不上的那一項英文頁先不放。改完英文後把 _ETP_OF 換成建置印出的新雜湊。
# 拿掉的：留言裡的台幣換算、「台灣的豬排」那類講台灣的話改成不講台灣、順便看看裡的機票／台灣連假連結（只留有英文版的頁）。
# 這頁沒有 KKday／Klook 商品（中文段落本身也沒有），所以 en_foot() 不帶分潤揭露。
if 'TP' in globals() and '_tp_n' in globals():
    import re as _etp_re
    _ETP_OF = '9e86ecb4'

    _ETP_JA = _etp_re.compile(r'[　-ヿ㐀-鿿＀-￯]+')

    def _etp_t(s):
        """escape 後把日文（漢字／假名）那幾段包成 lang=ja"""
        return _ETP_JA.sub(lambda m: f'<span lang="ja">{m.group(0)}</span>', html.escape(str(s)))

    def _etp_site_lang(u):
        if any(d in u for d in ('instagram.com', 'x.com/', '1hotels.com')):
            return ''
        return ' (in Japanese)'

    _ETP_GRP = {'肉': 'Meat', '麵': 'Noodles', '海鮮': 'Seafood', '披薩': 'Pizza', '甜點與咖啡': 'Sweets and coffee',
                '購物與文具': 'Shopping and stationery', '景點與其他': 'Places and more'}
    _ETP_LBL = (('addr', 'Address'), ('open', 'Hours'), ('close', 'Closed'), ('access', 'Getting there'),
                ('price', 'Prices'), ('tel', 'Phone'), ('since', 'Founded'), ('opened', 'Opened'))
    _ETP_FIVE = 'A reply listing five places.'
    # 中文店名 n → 英文欄位。欄位名稱同 json；tel 是純數字時直接用 json 的值。
    _ETP = {
     '米久本店': {
        'en': 'Yonekyu Honten', 'cat': 'Sukiyaki',
        'addr': '2-17-10 Asakusa, Taito-ku, Tokyo', 'open': '12:00 to 21:00 (last order 20:00)', 'close': 'Wednesdays',
        'since': '1886 (Meiji 19)',
        'note': "It turns 140 in 2026, so the reply's '140-year-old shop' is right.",
        'quote': "It has to be this 140-year-old sukiyaki place in Asakusa: very traditional, expensive, but incredibly good."},
     '燒肉 あぶる 池袋店': {
        'en': 'Yakiniku Aburu, Ikebukuro', 'cat': 'Yakiniku (grilled meat)',
        'addr': 'Murata Bldg 1F, 1-1-5 Ikebukuro, Toshima-ku, Tokyo',
        'open': 'Lunch 11:30 to 14:30 (last order 14:00), dinner 17:00 to 23:00 (last order 22:30)',
        'close': 'Open almost every day; may close at New Year and for staff training',
        'price': 'Lunch about ¥1,000 to ¥2,000, dinner about ¥5,000 to ¥6,000',
        'quote': "Order anything with your eyes closed and it's good; I don't know how they do it. The beef bone soup is great too."},
     'pizza marumo': {
        'en': 'Pizza Marumo', 'cat': 'Pizza',
        'addr': 'Ebisu Verso Bldg 1F, 1-11-13 Ebisu-Minami, Shibuya-ku, Tokyo 150-0022',
        'open': 'Thursday to Tuesday: lunch 11:30 to 15:00 (last order 14:30), dinner 17:00 to 23:00 (last order 22:00)',
        'close': 'Wednesdays', 'access': 'About 4 min walk from the west exit of Ebisu Station',
        'quote': "I don't even love pizza, and I finished a whole one."},
     'センタービーフ 秋葉原店': {
        'en': 'Center Beef, Akihabara', 'cat': 'Steak rice bowls and curry',
        'addr': 'Kiriya Bldg 1F, 2-12 Kanda-Sakumacho, Chiyoda-ku, Tokyo 101-0025',
        'open': 'Weekdays 11:00 to 15:00 and 17:30 to 22:00; weekends and holidays 11:00 to 22:00',
        'note': "The line on the sign, ステーキライスとカレーの店 ('steak rice and curry shop'), is a subtitle; the brand is Center Beef. "
                'It opened on Feb 16, 2024; the main shop is in Kannai, Yokohama.',
        'quote': 'In Akihabara. It really is that satisfying.'},
     '日本橋とんかつ 一 HAJIME': {
        'en': 'Nihonbashi Tonkatsu Hajime', 'cat': 'Tonkatsu (pork cutlet)',
        'addr': 'Nihonbashi, Chuo-ku, Tokyo; about 2 min walk from exit A4 of Mitsukoshimae Station, near COREDO Muromachi 2',
        'note': 'Opened on May 26, 2022, with just 10 counter seats. There is also a second shop, はなれ HANARE.'},
     '宇奈とと 淺草店': {
        'en': 'Unatoto, Asakusa', 'cat': 'Eel rice (unagi)',
        'addr': '1-5-2 Hanakawado, Taito-ku, Tokyo', 'open': '11:00 to 21:00', 'close': 'Open every day',
        'access': '2 min walk from Asakusa Station',
        'price': 'Special (tokujo) or large eel box ¥2,090; zanmai set (double portion) ¥2,000; eel liver soup ¥190',
        'note': "It's a chain.",
        'quote': "Near Kaminarimon in Asakusa. Big and very good, and a full set meal doesn't cost much."},
     '牛スター 上野店': {
        'en': 'Gyu Star, Ueno', 'cat': 'Wagyu yakiniku',
        'addr': 'Higashi-Ueno Ayutthaya Bldg, 2-15-6 Higashi-Ueno, Taito-ku, Tokyo',
        'open': '11:00 to 15:00 and 17:00 to 23:00', 'access': 'About 2 min walk from exit 3 of Ueno Station',
        'price': 'Lunch: loin set meal ¥1,000, extra-large set meal ¥2,000; also four all-you-can-eat plans',
        'note': "Specialises in Iwate beef. The address matches the 2-15 Higashi-Ueno visible in the reply's photo.",
        'quote': 'A hidden yakiniku place in Ueno run by a few older ladies. Lunch is cheap, and you get a big plate of meat.'},
     '海老丸拉麵': {
        'en': 'Ebimaru Ramen', 'cat': 'Lobster ramen',
        'addr': 'Tokachi Bldg 1F, 2-1-13 Nishi-Kanda, Chiyoda-ku, Tokyo 101-0065',
        'access': 'On Hakusan-dori, between JR Suidobashi Station and Jimbocho subway station',
        'note': 'Known for a rich ramen broth made from 100% Canadian lobster; the chef has a background in French cooking. '
                "We haven't found the opening hours yet.",
        'quote': 'Ebimaru Ramen near Jimbocho Station: the lobster ramen is ridiculously good.'},
     '東京燒肉いのうえ 銀座店': {
        'en': 'Tokyo Yakiniku Inoue, Ginza', 'cat': 'Yakiniku',
        'addr': '1-6-6 Ginza, Chuo-ku, Tokyo',
        'open': 'Weekdays 11:00 to 15:00 and 17:00 to 23:00 (last order 22:00); weekends and holidays 11:00 to 23:00 (last order 22:00)',
        'close': 'Open all year', 'access': '1 min walk from Ginza-itchome subway station'},
     'とろけるハンバーグ福よし 淺草藏前': {
        'en': 'Fukuyoshi (melting hamburg steak), Asakusa-Kuramae', 'cat': 'Hamburg steak',
        'addr': '1-6-7 Kotobuki, Taito-ku, Tokyo', 'open': 'Monday to Thursday 11:00 to 15:00 and 17:00 to 22:00',
        'access': '3 min walk from Kuramae Station',
        'note': 'A reply wrote the name as 福吉; the real name is 福よし (Fukuyoshi). No binders such as flour, egg or milk; '
                'made with Japanese beef and kuroge wagyu.'},
     '極味や 澀谷 PARCO 店': {
        'en': 'Kiwamiya, Shibuya PARCO', 'cat': 'Hamburg steak',
        'addr': 'Shibuya PARCO B1F, 15-1 Udagawacho, Shibuya-ku, Tokyo',
        'open': 'Weekdays 11:30 to 23:00 (last order 22:00); weekends and holidays 11:00 to 22:30 (last order 21:30)',
        'close': 'Same days as Shibuya PARCO',
        'note': 'From Fukuoka. You finish cooking the hamburg steak yourself on a hot iron plate.',
        'quote': 'The chef makes your patty in front of you and cooks it halfway; you cook the rest yourself as you eat.'},
     'ちんや 淺草本店': {
        'en': 'Chinya, Asakusa main shop', 'cat': 'Sukiyaki',
        'addr': '2-16-1 Hanakawado, Taito-ku, Tokyo',
        'open': 'Monday to Friday 11:00 to 15:00 and 16:30 to 21:30; weekends and holidays 11:30 to 21:00',
        'since': 'Founded in 1880 (Meiji 13); sukiyaki only since 1903',
        'note': 'It closed in August 2021 and reopened on March 18, 2022 at a new site in Asakusa, not the old location. '
                "It's a different old Asakusa sukiyaki shop from Yonekyu Honten.",
        'quote': _ETP_FIVE},
     '銀座とんかつ斉藤': {
        'en': 'Ginza Tonkatsu Saito', 'cat': 'Tonkatsu',
        'addr': 'Ginza 7 Bldg B1, 7-14-14 Ginza, Chuo-ku, Tokyo',
        'open': 'Monday to Saturday 11:30 to 15:00 (last order 14:30) and 17:30 to 22:00 (last order 21:00)',
        'close': 'Sundays',
        'note': 'Official information is mainly on Instagram; the shop is run by 株式会社beets (beets Co., Ltd.).',
        'quote': "After eating here, I can't face the tonkatsu back home."},
     '銀座うかい亭': {
        'en': 'Ukai-tei Ginza', 'cat': 'Teppanyaki',
        'addr': 'Jiji Tsushin Bldg 1F, 5-15-8 Ginza, Chuo-ku, Tokyo 104-0061',
        'open': 'Weekdays 12:00 to 16:00 (last order 13:30) and 17:00 to 21:30 (last order 19:30); from 11:30 on Saturdays and holidays',
        'note': "The reply says this is where Prime Minister Abe took President Trump in 2017. We haven't checked that, and list only "
                "the restaurant's own details. Check the official site for closing days.",
        'quote': 'The place where Abe took Trump in 2017, and a filming location for the TV drama Doctor-X.'},
     '道玄坂教會 The Church': {
        'en': 'Dogenzaka Church (The Church)', 'cat': 'DJ bar',
        'addr': 'Central Kyoritsu Bldg 1F, 2-16-5 Dogenzaka, Shibuya-ku, Tokyo', 'open': '20:00 to 05:00, open all year',
        'access': 'About 2 min walk from exit A0 of Shibuya Station',
        'note': 'Not a real church: a church-themed DJ bar. On the 2nd floor there is another bar, 天井裏 m.',
        'quote': 'Dogenzaka Church.'},
     'ちいかわらんど TOKYO Station': {
        'en': 'Chiikawa Land TOKYO Station', 'cat': 'Character goods shop',
        'addr': 'Tokyo Character Street, Tokyo Station First Avenue (B1, Yaesu North Exit side), 1-9-1 Marunouchi, Chiyoda-ku, Tokyo 100-0005',
        'open': '10:00 to 20:30', 'close': 'Open every day',
        'note': 'The second most-recommended place in the whole thread. Chiikawa Land (ちいかわらんど) has several branches; this is the '
                'permanent shop at Tokyo Station. In busy seasons you may need a numbered ticket (seiriken, 整理券). It is a goods shop '
                'with no admission ticket, and a different place from Chiikawa Park in Sunshine City, Ikebukuro, which needs a ticket bought in advance.',
        'quote': 'Chiikawa Land!'},
     '東京迪士尼海洋': {
        'en': 'Tokyo DisneySea', 'cat': 'Theme park',
        'addr': 'Maihama, Urayasu, Chiba',
        'note': "The original reply only says 'Definitely this one, I go every year', with a photo of the 25th anniversary water show. "
                'It opened in 2001, so 2026 is its 25th anniversary. Hours change daily; see the official site.',
        'quote': 'Definitely this one. I go every year.'},
     '牛たん炭焼 利久 LUMINE EST 新宿店': {
        'en': 'Gyutan Sumiyaki Rikyu, LUMINE EST Shinjuku', 'cat': 'Beef tongue (gyutan)',
        'addr': 'LUMINE EST 7F, 3-38-1 Shinjuku, Shinjuku-ku, Tokyo',
        'open': 'Monday to Friday 11:00 to 21:00 (last order 20:30); weekends and holidays 11:00 to 22:00 (last order 21:30)',
        'close': 'Irregular, following LUMINE EST', 'access': '3 min walk from Shinjuku Station',
        'note': "A chain from Sendai. The reply says 'every department store in Shinjuku has one'; this is one of them.",
        'quote': _ETP_FIVE},
     'Pâtisserie TEN&': {
        'en': 'Pâtisserie TEN&', 'cat': 'Cream puffs',
        'addr': 'HIBIYA OKUROJI, 1-7-1 Uchisaiwaicho, Chiyoda-ku, Tokyo',
        'open': '12:00 to 16:30 and 17:00 to 20:00', 'close': 'Wednesdays',
        'price': 'Cream puffs: vanilla ¥830, chocolate ¥990 (tax included)',
        'note': "Formerly Patisserie PAROLA; the chef, Alexis Parola, is French. The reply saying it was renamed TEN& is correct.",
        'quote': _ETP_FIVE},
     'めし処 夏の家': {
        'en': 'Meshidokoro Natsunoya', 'cat': 'Tonkatsu and set meals',
        'addr': 'Asakusa 2-chome, Taito-ku, Tokyo, next to Hanayashiki-dori',
        'note': "A tonkatsu and set-meal restaurant that also serves breakfast. We didn't get the full address or opening hours this time.",
        'quote': _ETP_FIVE},
     'DEPOT': {
        'en': 'DEPOT', 'cat': 'Coffee and desserts',
        'addr': 'GRANSTA Tokyo, Tokyo Station B1, 1-9-1 Marunouchi, Chiyoda-ku, Tokyo; along the North Underground Passage, '
                'next to the GRANSTA underground north ticket gates (outside the gates)',
        'open': '07:00 to 22:00',
        'note': 'Known for its pudding and Tokyo-style Napolitan spaghetti; often sold out on holidays.',
        'quote': _ETP_FIVE},
     'No.4': {
        'en': 'No.4', 'cat': 'Bakery and French toast',
        'addr': '5-9 Yonbancho, Chiyoda-ku, Tokyo', 'open': '08:00 to 21:00 (last order 20:30)',
        'access': '4 min walk from JR Ichigaya Station, 3 min from Kojimachi subway station',
        'note': "The reply says there's a short queue with somewhere to sit while you wait, and the bread is good too, which fits the shop.",
        'quote': "It's called No.4, but for me it's No.1."},
     '根室花まる 銀座店': {
        'en': 'Nemuro Hanamaru, Ginza', 'cat': 'Conveyor-belt sushi',
        'addr': 'Ginza Novo (formerly Tokyu Plaza Ginza), 5-2-1 Ginza, Chuo-ku, Tokyo; conveyor-belt sushi on 10F, standing sushi bar on B2',
        'note': 'The official site announced it closed on Sep 23, 2026 because the building changed owners. It opened in March 2016 '
                "and ran for ten years. The reply was right, but you can't go there any more.",
        'quote': 'It closes on 9/23. When I saw it was closing, I booked a flight right away.',
        'alt': {
            't': 'The Ginza shop has closed, but the brand has eight more in Tokyo',
            'body': 'What closed was the Ginza shop (both the B2 standing bar and the 10F conveyor-belt restaurant in Ginza Novo closed together). '
                    'The Nemuro Hanamaru brand itself is still going, and the Tokyo list on its official site shows eight shops. '
                    'There are two shop types: 回転寿司 (kaiten-zushi) is conveyor-belt sushi where you sit, and 立食い寿司 (tachigui-zushi) '
                    'is sushi eaten standing. The Ginza shop in the reply was conveyor-belt, so the same-type alternatives are these four: KITTE '
                    'Marunouchi, Korakuen, Ikebukuro and Shinjuku; the rest are standing bars.',
            'list': [('Conveyor belt', 'KITTE Marunouchi', 'JP TOWER 5F, 2-7-2 Marunouchi, Chiyoda-ku'),
                     ('Conveyor belt', 'Metro M Korakuen', 'Metro M Korakuen 5F, 1-2-3 Kasuga, Bunkyo-ku'),
                     ('Conveyor belt', 'Yodobashi Ikebukuro', 'Yodobashi HD Ikebukuro Bldg 8F, 1-28-1 Minami-Ikebukuro, Toshima-ku'),
                     ('Conveyor belt', 'Meiji Yasuda Shinjuku Bldg', 'Meiji Yasuda Shinjuku Bldg B1F, 1-9-1 Nishi-Shinjuku, Shinjuku-ku; '
                      'opened Nov 28, 2026, west exit of Shinjuku Station'),
                     ('Standing', 'Tokyo Midtown Yaesu', 'B1F, 2-2-1 Yaesu, Chuo-ku'),
                     ('Standing', 'Marunouchi OAZO', 'B1F, 1-6-4 Marunouchi, Chiyoda-ku'),
                     ('Standing', 'Kinshicho TERMINA', 'TERMINA 1F, 3-14-5 Kotobashi, Sumida-ku'),
                     ('Standing', 'GRANDUO Kamata', 'West Building 1F, 7-68-1 Nishi-Kamata, Ota-ku')],
            'note': 'The two Ginza shops are no longer in the official list. The Meiji Yasuda Shinjuku Building shop opened on Nov 28, 2026; '
                    'ecute EDITION Shimbashi, closed temporarily from Jun 15, was announced as permanently closed on Nov 2. '
                    'The closure and new-shop notices are posted on the news page (新着情報).',
            'src_name': 'Nemuro Hanamaru official site: shops by area (in Japanese)'}},
     '文房堂 神田本店': {
        'en': 'Bumpodo, Kanda main shop', 'cat': 'Art supplies and stationery',
        'addr': '1-21-1 Kanda-Jimbocho, Chiyoda-ku, Tokyo 101-0051', 'open': '10:00 to 18:30 (the 6th floor until 18:00)',
        'close': 'Open all year except the New Year holidays', 'access': 'About 4 min walk from Jimbocho Station',
        'since': '1887 (Meiji 20)',
        'note': 'In the Taisho era it was the first shop in Japan to make and sell oil paints. There is also a gallery and a café inside.'},
     '寿湯（東上野）': {
        'en': 'Kotobukiyu (Higashi-Ueno)', 'cat': 'Public bath (sento)',
        'addr': '5-4-17 Higashi-Ueno, Taito-ku, Tokyo 110-0015', 'open': '11:00 to 25:30, i.e. 1:30 am (last entry 25:05)',
        'close': '3rd Thursday of each month, Jan 1 and Jan 2', 'access': '2 min walk from Inaricho Station (Ginza subway line)',
        'price': 'Adults ¥550, primary school children ¥200',
        'note': "A reply called it 'Ueno 壽湯'. The official name is 寿湯, it's in Higashi-Ueno, and the nearest station is Inaricho, "
                'not Ueno. It has an open-air bath and a sauna.'},
     'Paper message 吉祥寺店': {
        'en': 'Paper message, Kichijoji', 'cat': 'Paper goods and stationery',
        'addr': 'Murakami Bldg, 4-1-3 Kichijoji-Honcho, Musashino-shi, Tokyo 180-0004', 'open': '11:00 to 19:00', 'close': 'Irregular',
        'note': 'Run by a printing company from Kochi; specialises in paper goods and printing services.',
        'quote': "I'd go back to Kichijoji just to browse: so many pretty stationery and select shops."},
     '入鹿TOKYO': {
        'en': 'Iruca Tokyo', 'cat': 'Ramen',
        'addr': 'Roppongi shop: Hotaka Bldg 1F, 4-12-12 Roppongi, Minato-ku, Tokyo; there is also a Higashi-Kurume shop',
        'tel': '03-5786-0029 (Roppongi shop)',
        'note': "The reply only says '入鹿!' (Iruca), with a photo of shoyu ramen with wontons and a sign with 'TOKYO' on it. "
                "There are two shops, and we haven't confirmed which one the photo is from. Opening hours not found.",
        'quote': 'Iruca!',
        'award': "Winner in Asia's 100 Plates 2026 (2 plates)"},
     '黑毛和牛與高湯 日本橋いちり': {
        'en': 'Nihonbashi Ichiri (kuroge wagyu and dashi)', 'cat': 'Sukiyaki',
        'addr': 'East Muromachi Bldg 1F, 1-11-16 Nihonbashi-Muromachi, Chuo-ku, Tokyo 103-0022',
        'open': '11:00 to 15:00 and 17:00 to 21:00', 'close': 'Sundays',
        'price': 'Premium set ¥1,690, special premium set ¥2,280 (tax included)',
        'note': "The name of its official X account says outright that it isn't taking reservations, which matches a reply saying you "
                "can't book and have to queue. It uses A4 to A5 grade kuroge wagyu from cows."},
     'RistoPizza by Napoli sta ca 麻布台之丘店': {
        'en': 'RistoPizza by Napoli sta ca, Azabudai Hills', 'cat': 'Neapolitan pizza',
        'addr': 'Azabudai Hills Tower Plaza 3F, 1-3-1 Azabudai, Minato-ku, Tokyo',
        'open': '11:30 to 15:00 and 18:00 to 22:30 (last order 21:30 to 22:00, depending on the day)',
        'close': 'Mondays (Tuesday if Monday is a holiday)',
        'note': "The reply calls it 'Asia's No.1 pizza'. We haven't checked that claim, and list only the restaurant's details.",
        'quote': "Azabudai: Asia's No.1 pizza."},
     'HARBS': {
        'en': 'HARBS', 'cat': 'Cakes and coffee',
        'addr': 'Several shops in Tokyo (COREDO Nihonbashi, Tokyo Midtown, Shibuya Hikarie ShinQs and others)',
        'open': 'COREDO Nihonbashi, for example: 11:00 to 20:00 (last order 19:30); varies by shop',
        'since': 'Founded in Nagoya in 1981',
        'note': 'The reply recommends the fruit mille crêpe (ミルクレープ). It is a chain with many shops and different hours; '
                'check the shop pages on the official site before you go.',
        'quote': 'The HARBS fruit mille crêpe.'},
     '鮨 尚充': {
        'en': 'Sushi Shoju', 'cat': 'Sushi and sea urchin',
        'addr': 'EXA 1F, 1-28-2 Aobadai, Meguro-ku, Tokyo (Nakameguro)', 'open': '18:00 to 24:00',
        'close': 'Sundays (also closed when Monday is a holiday)',
        'note': "Known for nigiri comparing several kinds of sea urchin; the owner-chef is 安田尚充. The reply's 'a must for sea urchin "
                "lovers' fits what the shop is known for.",
        'quote': 'A must for sea urchin lovers.'},
     '淺草今半 國際通本店': {
        'en': 'Asakusa Imahan, Kokusai-dori main shop', 'cat': 'Sukiyaki',
        'addr': '3-1-12 Nishi-Asakusa, Taito-ku, Tokyo', 'open': '11:30 to 21:30 (last order 20:30)', 'close': 'Open all year',
        'since': '1895 (Meiji 28)',
        'note': "The reply only says 'Imahan' and that it was a bit salty. There are several separate Imahan businesses (Asakusa Imahan, "
                "Ningyocho Imahan, Imahan Honten); we've listed Asakusa Imahan's Kokusai-dori main shop, and haven't confirmed which one the reply meant."},
     '海の幸 翔': {
        'en': 'Umi no Sachi 翔', 'cat': 'Seafood rice bowls (kaisendon)',
        'addr': 'Miyagawa Bldg East 1F, 12 Kanda-Higashimatsushitacho, Chiyoda-ku, Tokyo',
        'open': 'From 11:30, plus evening hours', 'close': 'Saturdays, Sundays and holidays',
        'access': '2 min walk from exit A5 of Iwamotocho Station, 3 min from Kanda Station',
        'note': "A bluefin tuna kaisendon specialist that buys its fish every morning, in Kanda's office district.",
        'quote': 'I had Umi no Sachi 翔 near Kanda Station last time and quite liked it.'},
     '拉麵長山': {
        'en': 'Ramen Nagayama', 'cat': 'Ramen',
        'addr': '1-3-21 Negishi, Taito-ku, Tokyo', 'open': 'Tuesday to Saturday 11:00 to 23:50; Sunday 11:00 to 22:00',
        'close': 'Mondays', 'access': '1 min walk from the south exit of Uguisudani Station',
        'note': "Rich chicken and pork bone broth; a large serving of noodles or rice is free. The location matches the reply's "
                "'Uguisudani Station south exit' exactly.",
        'quote': "A ramen shop at the bottom of the slope from Uguisudani Station's south exit. So good I'll be back next time."},
     'NIBOSHIMANIA': {
        'en': 'NIBOSHIMANIA', 'cat': 'Niboshi (dried sardine) ramen',
        'addr': 'Nishi-Kamata Sky Heights 108, 8-2-1 Nishi-Kamata, Ota-ku, Tokyo',
        'open': 'Tuesday to Saturday 11:00 to 15:00 and 18:00 to 21:00 (last order 20:30); Sunday 11:00 to 15:00 only',
        'close': 'Mondays', 'access': '3 min walk from the west exit of JR Kamata Station',
        'note': 'Opened on Sep 17, 2022. Just 11 counter seats; no reservations.',
        'quote': 'I plan to eat here on every trip to Tokyo from now on.'},
     '1 Hotel Tokyo': {
        'en': '1 Hotel Tokyo', 'cat': 'Hotel',
        'addr': 'Floors 38 to 43, Akasaka Trust Tower, Tokyo World Gate Akasaka, 2-17-22 Akasaka, Minato-ku, Tokyo',
        'opened': 'Mar 5, 2026',
        'note': 'The first hotel in Japan from 1 Hotels, a US sustainable luxury hotel brand.',
        'quote': 'A wonderful hotel.'},
     'SHOGUN BURGER': {
        'en': 'SHOGUN BURGER', 'cat': 'Wagyu burgers',
        'addr': 'Shinjuku flagship: Piatto Bldg 1F, 1-15-12 Kabukicho, Shinjuku-ku, Tokyo; other shops include Tokyu Kabukicho Tower, '
                'Azabudai Hills, Machida and Shibuya',
        'tel': '03-5273-4829 (Shinjuku flagship)',
        'note': 'Started by the yakiniku restaurant 焼肉ハウス大将軍 (Yakiniku House Daishogun), which has been running for 35 years; '
                'winner of the 2022 Japan Burger Championship.',
        'quote': "It used to be AFURI; now SHOGUN BURGER is on the list too. Wagyu burgers."},
     'AFURI 阿夫利': {
        'en': 'AFURI', 'cat': 'Yuzu shio ramen',
        'addr': 'Ebisu shop: 117 Bldg 1F, 1-1-7 Ebisu, Shibuya-ku, Tokyo; many other shops',
        'open': 'Ebisu shop: 11:00 to 05:00 the next morning', 'tel': '03-5795-0750 (Ebisu shop)',
        'note': 'Started in 2001; known for yuzu shio (salt) ramen. The Ebisu shop takes electronic payment only.',
        'quote': "It used to be AFURI; now SHOGUN BURGER is on the list too. Wagyu burgers."},
     '三麗鷗彩虹樂園': {
        'en': 'Sanrio Puroland', 'cat': 'Theme park',
        'addr': '1-31 Ochiai, Tama-shi, Tokyo', 'open': '10:00 to 17:00; varies by day, see the official calendar',
        'tel': '042-339-1111 (09:30 to 17:00)', 'access': 'About 5 min walk from Tama-Center Station',
        'note': "Japan's first indoor theme park.",
        'quote': 'Tokyo Disney, Sanrio Puroland.'},
     'Laforet 原宿': {
        'en': 'Laforet Harajuku', 'cat': 'Department store',
        'addr': '1-11-6 Jingumae, Shibuya-ku, Tokyo', 'open': '11:00 to 20:00 (some sources say 11:00 to 21:00; go by the official site)',
        'close': 'Open every day (may close on extra days in February and August)',
        'access': '5 min walk from the Omotesando exit of JR Harajuku Station, 1 min from exit 5 of Meiji-jingumae Station',
        'quote': 'The clothes are all so nice.'},
     'PAPIER LABO.': {
        'en': 'PAPIER LABO.', 'cat': 'Paper and stationery select shop',
        'addr': '#106, 1-1-1 Jingumae, Shibuya-ku, Tokyo', 'open': '11:00 to 19:00', 'close': 'Mondays',
        'access': '8 min walk from JR Harajuku Station, 9 min from Kita-sando Station',
        'note': 'The 7th most-interacted-with reply in the whole thread. The shop specialises in paper and paper products, and also takes custom letterpress orders.',
        'quote': 'A great paper goods select shop. Small, with lots of different things, but relaxed to browse, and the staff are lovely.'},
     '焼肉 スタミナ苑': {
        'en': 'Yakiniku Sutaminaen', 'cat': 'Yakiniku',
        'addr': '3-13-4 Shikahama, Adachi-ku, Tokyo',
        'open': 'Weekdays 16:00 to 22:30; weekends and holidays 15:00 to 22:30 (last order 21:30)', 'close': 'Tuesdays and Wednesdays',
        'note': 'The official site says plainly that it takes no reservations at all; everyone queues. The reply says the tongue, offal '
                "and steak are all handled well, the oxtail soup is great and prices are fair. It's in Shikahama, Adachi-ku, far from "
                "central Tokyo, so it's a special trip.",
        'quote': 'Tongue, offal, steak: every one is done well. The oxtail soup is great and the prices are reasonable.'},
     'とんかつ 田 東陽町店': {
        'en': 'Tonkatsu 田, Toyocho', 'cat': 'Tonkatsu',
        'addr': '3-27-25 Toyo, Koto-ku, Tokyo 135-0016',
        'open': '11:00 to 22:00 (last order 21:30); lunch 11:00 to 15:00, dinner 17:00 to 21:30', 'close': 'Open every day',
        'note': "A chain. Besides its regular pork, it has a brand-name pork that changes every month, from farms all over Japan. "
                "The reply's 'when they have 岩中豚, you must try it' refers to this monthly rotation; it isn't always on the menu.",
        'quote': "It's a chain, but if they have 岩中豚 pork, you must try it."},
     '人形町今半 本店': {
        'en': 'Ningyocho Imahan, main shop', 'cat': 'Sukiyaki and teppanyaki',
        'addr': '2-9-12 Nihonbashi-Ningyocho, Chuo-ku, Tokyo', 'open': 'Last food order 21:00',
        'since': 'Founded in 1895 (Meiji 28) as a beef hotpot (gyunabe) restaurant in Honjo, Tokyo; moved here in 1952 and became independent in 1956',
        'note': "Teppanyaki steak on the 1st floor, sukiyaki and shabu-shabu on the 2nd. It's a separate business from Asakusa Imahan; "
                "this is the one the reply clearly named as 'Ningyocho Imahan'.",
        'quote': 'Ningyocho Imahan sukiyaki!!!'},
     'AKB48 劇場': {
        'en': 'AKB48 Theater', 'cat': 'Theater',
        'addr': 'Don Quijote Akihabara 8F, 4-3-3 Soto-Kanda, Chiyoda-ku, Tokyo',
        'access': '5 min walk from the Electric Town exit of JR Akihabara Station', 'opened': 'Dec 8, 2005',
        'note': "The reply only says 'Akihabara Don Quijote, 8th floor'; that floor is the AKB48 Theater.",
        'quote': 'Akihabara Don Quijote, 8th floor.'},
     'ROKUSAN ANGEL（63 ANGEL）': {
        'en': 'ROKUSAN ANGEL (63 ANGEL)', 'cat': 'Show venue',
        'addr': 'Roppongi Nittaku Bldg B2F, 3-8-15 Roppongi, Minato-ku, Tokyo',
        'open': 'Shows at 18:30, 20:30 and 22:40; the last ends at 24:45',
        'note': "Formerly バーレスク東京 (Burlesque Tokyo). No entry under 20. At least six separate replies in the thread recommend it; "
                "one says 'you either go zero times or countless times', and someone else joked that 'out of every ten replies, 63 are 63 ANGEL'.",
        'ours_t': 'Our full guide: eight seat plans, add-ons, and the cancellation rules that two official pages state differently',
        'quote': 'Rokusan angel.'},
    }
    # 更正表：第一欄（留言裡寫的）→ (英文的留言寫法, 實際是, 差在哪)
    _ETP_CORR = {
     '融化漢堡排「福吉」': ("Melting hamburg steak '福吉'", 'とろけるハンバーグ 福よし (Fukuyoshi)', 'The reply got the kanji wrong'),
     '上野「壽湯」': ("'壽湯' in Ueno", '寿湯 (Kotobukiyu) in Higashi-Ueno',
                   'The official name is written differently, and the nearest station is Inaricho, not Ueno'),
     'ステーキライスとカレーの店': ("ステーキライスとカレーの店 ('steak rice and curry shop')", 'Center Beef Akihabara (センタービーフ 秋葉原店)',
                       'That line on the sign is a subtitle; the brand is Center Beef'),
     '淺草壽喜燒 140 年老店': ('A 140-year-old sukiyaki shop in Asakusa', 'Yonekyu Honten (米久本店)',
                        'Founded in 1886, so exactly 140 years old in 2026: the reply is right'),
     '日本橋とんかつ（暖簾上的「一」）': ("Nihonbashi tonkatsu (the '一' on the noren curtain)", 'Nihonbashi Tonkatsu 一 HAJIME',
                            'The small print on the curtain says HAJIME'),
     '「今半、入鹿」': ("'Imahan, Iruca'", 'Iruca Tokyo is a ramen shop',
                  'It has nothing to do with the sukiyaki restaurant Imahan; mentioned together, but a different kind of place'),
     '秋葉原唐吉八樓': ('Akihabara Don Quijote, 8th floor', 'AKB48 Theater', 'That floor is the theater'),
     '根室花まる 銀座店': ('Nemuro Hanamaru Ginza', 'Closed on Sep 23, 2026',
                     'Per the official notice, the building changed owners. The brand has eight more shops in Tokyo, '
                     'and four of them are the same conveyor-belt type'),
     'とんかつ田的岩中豚': ('岩中豚 pork at Tonkatsu 田', 'One of the brand-name pork types that change monthly',
                    "It isn't always on the menu; it depends on the month"),
    }
    _ETP_UN = {
     'RED BAR': ('RED BAR', 'More than one place in Tokyo has this name, and the reply gave no area.'),
     '燕九郎': ('燕九郎', 'Could be a shop, a performer or a character; not enough clues.'),
     '清澄白河的某間咖啡廳': ('A café in Kiyosumi-Shirakawa', "The reply only says 'this café'; japanuts is the poster's account, not the café's name."),
     '池袋的螃蟹店': ('A crab restaurant in Ikebukuro', "Ikebukuro has two with similar names, 蟹まみれ TOKYO and かにざんまい, so we can't tell which."),
    }
    _ETP_VIEWS = {'420 萬次瀏覽': '4.2 million views'}
    _ETP_SCRAPED = {'本站讀取其中約 950 則（依熱門排序），解析出 602 則有內容的回覆':
                    'We read about 950 of them (sorted by popularity) and parsed 602 replies with content.'}
    _ETP_AWARD = {
        'name': "Asia's 100 Plates 2026", 'by': '500輯 (500 Times, udn)',
        'how': 'The first edition of a cross-border selection: 50 judges each picked 2 dishes they couldn\'t forget, 100 plates in all.',
        'result': '91 restaurants won plates, across seven cities: Tokyo, Kyoto, Hong Kong, Shanghai, Seoul, Singapore and Bangkok.',
        'cities': 'Tokyo has the most with 27, then Hong Kong 22, Shanghai and Seoul 11 each, Singapore 9, Kyoto 7 and Bangkok 4.',
        'top': 'The top was 大班樓 in Hong Kong with 4 plates, then 安久 in Kyoto with 3. In Tokyo, 入鹿 (Iruca), 松川 and 茶禪華 got 2 each.',
        'overlap': 'Only one restaurant, Iruca, is on both that list and this page. The other 26 Tokyo winners (松川, 茶禪華, 天ぷら近藤, '
                   '久兵衛 and others) never came up in the thread.',
        'why': "The two lists answer different questions. The thread is about places people have been to and want to go back to, at prices "
               "from ¥1,000 for lunch at Gyu Star to ¥550 at Kotobukiyu. The judges picked dishes worth recording, mostly expensive kappo, "
               "sushi and fine dining. This page is the first kind; for the professional version, see the 500輯 list.",
    }

    _etp_h = hashlib.sha1(json.dumps([{k: v for k, v in TP.items() if k != 'checked'}, tp_faq, _TP_CARD],
                                     ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _etp_h != _ETP_OF:
        _en_todo.append(f'東京值得再飛一次的店：tokyo-picks.json、中文 FAQ 或分享圖卡清單改過（新雜湊 {_etp_h}），對照英文更新後改 _ETP_OF')

    def _etp_stats(sc):
        bits = []
        for k, lbl in (('likes', 'likes'), ('comments', 'replies'), ('reposts', 'reposts'), ('shares', 'shares')):
            if sc.get(k):
                bits.append(f'{_tp_num(sc[k])} {lbl}')
        return ' · '.join(bits)

    def _etp_row(st, e):
        sc = st.get('src') or {}
        info = []
        for k, lbl in _ETP_LBL:
            if not st.get(k):
                continue
            v = e.get(k)
            if v is None and k == 'tel' and not _ETP_JA.search(str(st[k])):
                v = st[k]
            if v is None:
                _en_todo.append(f'東京值得再飛一次的店：「{st["n"]}」的 {k} 沒有英文')
                continue
            extra = ''
            if k == 'addr':
                mu = _tp_map(st)
                if mu:
                    extra = f' <a href="{mu}" target="_blank" rel="nofollow noopener">📍 Map</a>'
            info.append(f'<li><b>{lbl}</b>: {_etp_t(v)}{extra}</li>')
        dead = st.get('status') == '已結束營業'
        jp = st.get('jp')
        head_ = (f'<b>{_etp_t(e["en"])}</b>'
                 + (f'<br><small style="color:var(--dim)">{_etp_t(jp)}</small>' if jp and jp != e['en'] else '')
                 + ('<span class="tag">Closed</span>' if dead else ''))

        def need(k):
            if st.get(k) and k not in e:
                _en_todo.append(f'東京值得再飛一次的店：「{st["n"]}」的 {k} 沒有英文')
                return False
            return bool(st.get(k))
        quote = ''
        if sc.get('quote') and ('quote' in e or _en_todo.append(f'東京值得再飛一次的店：「{st["n"]}」的留言沒有英文')):
            who = html.escape(sc.get('who', ''))
            stats = _etp_stats(sc)
            quote = ('<blockquote class="q">' + _etp_t(e['quote'])
                     + '<cite>'
                     + (f'<a href="{sc["url"]}" target="_blank" rel="nofollow noopener" hreflang="zh">@{who}</a>' if sc.get('url') else f'@{who}')
                     + ' on Threads, summarised from Chinese' + (f' · {stats}' if stats else '')
                     + '</cite></blockquote>')
        ours = ''
        if st.get('ours') and EN_PAGES.get(st['ours']) and need('ours_t'):
            ours = f'<p class="win"><b>→ <a href="{U(EN_PAGES[st["ours"]])}">{_etp_t(e["ours_t"])}</a></b></p>'
        site = ''
        if st.get('site'):
            site = (f'<p class="disc"><a href="{st["site"]}" target="_blank" rel="nofollow noopener">'
                    + ('Official site' if st.get('official') else 'Reference source') + f' →</a>{_etp_site_lang(st["site"])}</p>')
        alt = ''
        if st.get('alt') and need('alt'):
            a, ea = st['alt'], e['alt']
            if len(a['list']) != len(ea['list']):
                _en_todo.append(f'東京值得再飛一次的店：「{st["n"]}」的替代分店數不同')
            else:
                alt = ('<div class="tpa">'
                       f'<b>{_etp_t(ea["t"])}</b><p>{_etp_t(ea["body"])}</p>'
                       '<ul>' + ''.join(f'<li><span class="tpat">{_etp_t(r[0])}</span><b>{_etp_t(r[1])}</b>'
                                        f'<br><small>{_etp_t(r[2])}</small></li>' for r in ea['list']) + '</ul>'
                       f'<p class="disc">{_etp_t(ea["note"])} <a href="{a["src"]}" target="_blank" rel="nofollow noopener">'
                       f'{_etp_t(ea["src_name"])} →</a>, checked on {a["checked"]}.</p></div>')
        award = ''
        if st.get('award') and need('award'):
            award = ('<p class="win"><b>🏆 ' + _etp_t(e['award']) + '</b>'
                     + (f' <a href="{st["award_url"]}" target="_blank" rel="nofollow noopener" hreflang="zh">List (in Chinese) →</a>'
                        if st.get('award_url') else '') + '</p>')
        note = f'<p class="tpn">{_etp_t(e["note"])}</p>' if need('note') else ''
        return (f'<div class="tpc{" dead" if dead else ""}" id="{_TP_ID[id(st)]}">'
                + '<div class="tph">' + head_ + f'<span class="tpcat">{_etp_t(e["cat"])}</span></div>'
                + award + ('<ul>' + ''.join(info) + '</ul>' if info else '')
                + note + alt + quote + ours + site + '</div>')

    _etp_ok = [x for x in TP['stores'] if x['n'] in _ETP or _en_todo.append(f'東京值得再飛一次的店：店「{x["n"]}」沒有英文')]
    _etp_n = len(_etp_ok)
    _etp_off = sum(1 for x in _etp_ok if x.get('official'))
    _etp_idx = _tp_idx_css + '<div class="tpx">'
    _etp_body = ''
    for _g in TP['_分組']:
        _rows = sorted((x for x in _etp_ok if x.get('grp') == _g), key=lambda x: -((x.get('src') or {}).get('likes') or 0))
        if not _rows:
            continue
        _gn = _ETP_GRP.get(_g)
        if not _gn:
            _en_todo.append(f'東京值得再飛一次的店：分組「{_g}」沒有英文')
            continue
        _etp_idx += (f'<h3>{html.escape(_gn)} · {len(_rows)}</h3><ul>'
                     + ''.join(f'<li><a href="#{_TP_ID[id(x)]}"' + (' class="dead"' if x.get('status') == '已結束營業' else '')
                               + f'>{_etp_t(_ETP[x["n"]]["en"])}</a></li>' for x in _rows) + '</ul>')
        _etp_body += (f'<h2>{html.escape(_gn)} ({len(_rows)})</h2>'
                      '<div class="tpg">' + ''.join(_etp_row(x, _ETP[x['n']]) for x in _rows) + '</div>')
    _etp_idx += '</div>'

    _etp_corr_rows = [_ETP_CORR[a] for a, _, _ in TP['corrections']
                      if a in _ETP_CORR or _en_todo.append(f'東京值得再飛一次的店：更正「{a}」沒有英文')]
    _etp_corr = ''.join(f'<tr><td class="nm"><small>{_etp_t(a)}</small></td><td class="win"><b>{_etp_t(b)}</b></td>'
                        f'<td><small>{_etp_t(c)}</small></td></tr>' for a, b, c in _etp_corr_rows)
    _etp_cn = len(TP['corrections'])
    _etp_good = _etp_cn - _tp_bad

    _etp_un = ''.join(f'<li><b>{_etp_t(_ETP_UN[u["t"]][0])}</b> ({u["likes"]} likes): {_etp_t(_ETP_UN[u["t"]][1])}</li>'
                      for u in TP['unsolved'] if u['t'] in _ETP_UN or _en_todo.append(f'東京值得再飛一次的店：沒解開的「{u["t"]}」沒有英文'))

    # 分享圖卡（tokyo-46-*.png）圖上是中文，英文頁不放（租車 NOC 英文版同樣不放中文圖卡）

    _etp_views = _ETP_VIEWS.get(_tp_src['views'])
    if not _etp_views:
        _en_todo.append(f'東京值得再飛一次的店：瀏覽數「{_tp_src["views"]}」沒有英文')
    _etp_scale = (f'{_etp_views}, ' if _etp_views else '') + f'{_tp_src["replies"]:,} replies'
    _etp_scraped = _ETP_SCRAPED.get(_tp_src['scraped'])
    if not _etp_scraped:
        _en_todo.append('東京值得再飛一次的店：source.scraped 沒有英文')
    _etp_q = "Is there a shop in Tokyo you'd fly back again just for?"
    _etp_src_n = sum(1 for x in _etp_ok if x.get('src'))

    _etp_aw = ''
    if TP.get('award'):
        A, EA = TP['award'], _ETP_AWARD
        _etp_aw = ('<h2>This list comes from replies, not a professional selection</h2>'
                   f'<p class="lede">{_etp_t(EA["why"])}</p>'
                   '<div class="tw narrow"><table>'
                   f'<tr><td class="nm"><b>Award</b></td><td>{_etp_t(EA["name"])} ({_etp_t(EA["by"])})</td></tr>'
                   f'<tr><td class="nm"><b>Method</b></td><td>{_etp_t(EA["how"])}</td></tr>'
                   f'<tr><td class="nm"><b>Result</b></td><td>{_etp_t(EA["result"])}</td></tr>'
                   f'<tr><td class="nm"><b>By city</b></td><td>{_etp_t(EA["cities"])}</td></tr>'
                   f'<tr><td class="nm"><b>Top</b></td><td>{_etp_t(EA["top"])}</td></tr>'
                   '</table></div>'
                   f'<p class="lede"><b>{_etp_t(EA["overlap"])}</b></p>'
                   f'<p class="disc">Checked on {A["checked"]}. '
                   f'<a href="{A["url"]}" target="_blank" rel="nofollow noopener" hreflang="zh">{_etp_t(EA["by"])}: '
                   f'{_etp_t(EA["name"])} full list (in Chinese) →</a> We haven\'t reproduced that list; we only point out where the two lists differ.</p>')

    _etp_related = [(u, t, s) for u, t, s in (
        ('/japan-airport-last-train/', '🚉 Last trains from the airport', 'Can you still get back after dinner?'),
        ('/tokyo/63angel/', '🎭 ROKUSAN ANGEL (63 ANGEL)', 'Seat plans and booking'),
    ) if EN_PAGES.get(u)]

    _etp_faq = [
     ('Who recommended these places?',
      f"They come from a Chinese-language Threads post by @{_tp_src['author']} asking '{_etp_q}', with {_etp_scale}. "
      'We read about 950 of the replies, pulled out the ones that name a place, and checked each place against official information. '
      'The replies are leads, not sources.'),
     ("Why don't some replies name the place?",
      "Because the name is on the sign in the photo. The reply 'In Akihabara. It really is that satisfying' has over 4,000 likes and "
      'never mentions a name; zooming into the photo shows the shop name on the sign: Center Beef. The reply about a hidden yakiniku place in '
      'Ueno run by older ladies is the same: the sign shows Gyu Star and the address.'),
     ('Could a recommended place have closed?',
      'Yes. Nemuro Hanamaru Ginza has: its official site announced it closed on Sep 23, 2026 because the building changed owners. '
      "The reply wasn't wrong; the shop was open when it was written. That's why every place needs checking, and finding a place closed "
      "isn't the end of it: the brand still has eight shops in Tokyo, listed in that card, with the four that are conveyor-belt sushi "
      'like the Ginza shop marked.'),
     ('What do the interaction counts mean?',
      "Likes show how many people agree; shares are closer to 'I'm saving this to eat there'. The two don't always move together: "
      'Unatoto has 945 likes but 1,197 shares, more shares than likes. The counts are as captured and will change.'),
     ('Why are there no photos?',
      "The photos belong to the people who took them, so we don't repost them. For each place we give only a line or two from the reply, "
      'summarised in English, and link to the original; click through to see the photos.'),
    ]
    _etp_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _etp_faq]},
                         ensure_ascii=False)

    write('en/tokyo/worth-flying-for/index.html',
      en_head(f'{_etp_n} Tokyo Restaurants and Shops Worth Flying Back For (Each Checked Against Official Info)',
              f"A Chinese-language Threads thread with {_tp_src['replies']:,} replies asked which Tokyo shop people would fly back for. "
              f"We pulled out {_etp_n} places and checked each one's address, hours and closing days; {_etp_off} have an official site. "
              'One has closed, and several replies got the name wrong; both are marked.',
              '/tokyo/worth-flying-for/', '<script type="application/ld+json">' + _etp_ld + '</script>')
      + en_topnav('/tokyo/worth-flying-for/')
      + '<h1>Which Tokyo shop is worth flying back for?</h1>'
      + f"<p class=\"lede\">The source is a Chinese-language Threads thread asking '{html.escape(_etp_q)}'. We pulled out the places "
        'mentioned in the replies and checked each one against official information; the replies are leads, not sources.</p>'
      + '<div class="today">'
        f'<div class="tday">Checked on {TP["checked"]} · Source: '
        f'<a href="{_tp_src["post"]}" target="_blank" rel="nofollow noopener" hreflang="zh">thread by @{html.escape(_tp_src["author"])}</a> '
        f'(Threads, in Chinese; {_etp_scale})</div>'
        f'<div class="tans">{_etp_n} places, <b>{_etp_off}</b> with an official website</div>'
        "<div class=\"tsub\">A thread tells you which places are good, but not which day they close, whether to book, or that one "
        "has actually shut. This page adds each place's official details.</div>"
        '<div class="tbuf"><b>One place has closed</b>: Nemuro Hanamaru Ginza closed on Sep 23, 2026. It was open when the reply '
        'was written; the brand has eight more shops in Tokyo, listed in its card below.</div></div>'
      + '<p class="disc">Interaction counts (likes, replies, reposts, shares) are as captured at the time and will change. '
        'Quotes from replies are short English summaries of the Chinese originals.</p>'
      + _etp_idx
      + _tp_alt_css
      + _etp_body
      + '<h2>What the replies said vs what we found</h2>'
      + f'<p class="lede">{_etp_cn} replies about the places above were worth checking one by one: {_tp_bad} didn\'t match the facts, and '
        + (f"{_etp_good} turned out to be right (the '140-year-old' sukiyaki shop in Asakusa really is 140 years old). " if _etp_good else '')
        + 'Most mismatches weren\'t people misremembering, but casual nicknames, or names that only appear in a photo. Copy them as written, '
          'though, and you won\'t find the place or you\'ll go to the wrong one.</p>'
      + '<div class="tw"><table><tr><th>What the reply said</th><th>What it actually is</th><th>The difference</th></tr>'
      + _etp_corr + '</table></div>'
      + _etp_aw
      + '<h2>Ones we couldn\'t solve</h2>'
      + '<p class="lede">People recommended these, but there weren\'t enough clues to tell which place they meant, so they aren\'t listed.</p>'
      + f'<ul class="lede">{_etp_un}</ul>'
      + '<h2>Sources</h2>'
      + '<div class="tldr"><ul>'
        f'<li><b>Original post</b>: <a href="{_tp_src["post"]}" target="_blank" rel="nofollow noopener" hreflang="zh">'
        f"'{html.escape(_etp_q)}' by @{html.escape(_tp_src['author'])}</a> (Threads, in Chinese)</li>"
        f'<li><b>Scale</b>: {_etp_scale}</li>'
        + (f'<li><b>What we used</b>: {html.escape(_etp_scraped)}</li>' if _etp_scraped else '')
        + f'<li><b>Source for each place</b>: the quote on each card links to that reply; {_etp_src_n} places currently have a link.</li>'
        '</ul></div>'
      + '<h2>What this list can give you</h2>'
      + '<p class="lede">This list comes from people\'s replies, not a professional selection. It reflects \'I\'ve been and want to go back\', '
        "not 'this dish is the best', and the two are often different. A place is listed only if we found an official website or another "
        "reliable source; those we couldn't find aren't included. Opening hours and closing days are as announced by each shop; check again "
        'before you go, especially for small places only one or two people recommended.</p>'
      + faq_visible(_etp_faq, 'FAQ')
      + ('<h2>See also</h2><div class="cities">'
         + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{html.escape(t)}</b><s>{html.escape(s)}</s></a>' for u, t, s in _etp_related)
         + '</div>' if _etp_related else '')
      + f'<p class="disc">Shop details checked on {TP["checked"]}. Hours and closing days change; check each shop\'s official notices '
        'before you go. We have no relationship with these shops, and none of the shop or Threads links on this page are affiliate links.</p>'
      + en_foot())
    pages.append(('/en/tokyo/worth-flying-for/', 0.6))
