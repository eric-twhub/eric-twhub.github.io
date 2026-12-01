# page: /tokyo/observation-decks/ | Tokyo observation decks: hours and prices, paid and free | Observation decks and towers
# page: /tokyo/observation-decks/tokyo-tower-view/ | Tokyo observation decks with a view of Tokyo Tower | Observation decks and towers
# page: /tokyo/observation-decks/fuji-view/ | Tokyo observation decks where you can see Mount Fuji | Observation decks and towers
# page: /tokyo/observation-decks/skytree-view/ | Tokyo observation decks with a view of Skytree | Observation decks and towers
# 東京觀景台懶人包與三個「看得到 X」頁的英文版，四頁共用這個檔裡的觀景台英文名稱與說明（_ETD，以 tokyo-decks.json 的 key 對應）。
# 每天的時間與票價不另外算：直接拿中文頁的 _td_cells（東京頁登記在 OBS 的同一個函式）算出來的中文字串，
# 用 _etd_tr 換成英文（時間格式、「休館」「官網還沒公布」這類固定詞）；換不掉的寫「Check the official site」並列進待更新。
# 雜湊：tokyo-decks.json（不含 _ 開頭與 checked）→ _ETD_OF；tokyo-views.json → _ETV_OF；deck-nearby.json 的東京 → _ETN_OF；
# shibuya-sky.json 這頁用到的文字欄位 → _ETS_OF。中文改了會印「英文版待更新」，改完英文後換成建置印出的新雜湊。
# 雜湊從磁碟重讀 json：中文區塊會在執行時改寫 TD 裡的 hours_short（今天的時間），不能拿記憶體裡的 TD 算。
# 英文頁不放台幣、不放 Klook；KKday 只放中文區塊本來就有的五個商品（英文商品頁），集中在付費觀景台那一段的最後。
# 插圖是中文頁同一批 SVG（illust/sp/…），aria-label 是中文，英文頁改成 aria-hidden（裝飾用）。
if 'TD' in globals() and 'STR' in globals() and 'TTW' in globals() and 'SKY' in globals() and '_td_cells' in globals():
    _ETD_OF, _ETV_OF, _ETN_OF, _ETS_OF = '6208e54f', 'eeb2d6f6', '6288ed30', '46cd50fe'

    def _etd_hash(x):
        return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    _etd_h = _etd_hash({k: v for k, v in json.load(open('tokyo-decks.json', encoding='utf-8')).items()
                        if not k.startswith('_') and k != 'checked'})
    if _etd_h != _ETD_OF:
        _en_todo.append(f'東京觀景台：tokyo-decks.json 改過（新雜湊 {_etd_h}），對照英文後改 en_pages/tokyo-observation-decks.py 的 _ETD_OF')
    if os.path.exists('tokyo-views.json'):
        _etv_h = _etd_hash({k: v for k, v in json.load(open('tokyo-views.json', encoding='utf-8')).items()
                            if not k.startswith('_') and k != 'checked'})
        if _etv_h != _ETV_OF:
            _en_todo.append(f'東京觀景台：tokyo-views.json 改過（新雜湊 {_etv_h}），對照英文後改 _ETV_OF')
    _etn_h = _etd_hash(DNB.get('東京') or {})
    if _etn_h != _ETN_OF:
        _en_todo.append(f'東京觀景台：deck-nearby.json 的東京改過（新雜湊 {_etn_h}），對照英文後改 _ETN_OF')
    _ets_h = _etd_hash({k: SKY.get(k) for k in ('hours', 'closed', 'sale', 'price')})
    if _ets_h != _ETS_OF:
        _en_todo.append(f'東京觀景台：shibuya-sky.json 的 hours／closed／sale／price 改過（新雜湊 {_ets_h}），對照英文後改 _ETS_OF')

    _etd_e = html.escape
    # _hc_open、_ss_tier 這些中文頁的函式在呼叫時才讀全域的 _hc、_ss、_rp；這三個名字很常見，
    # 後面的車站美食區塊就把 _hc 蓋成別的東西了。這裡先換回觀景台的資料，最後再還原。
    _etd_keep = {k: globals().get(k) for k in ('_hc', '_ss', '_rp')}
    _hc, _ss, _rp = _TDP['hachitama'], _TDP['sunshine'], _TDP['roppongi']
    _ETD_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    _ETD_CJK = re.compile(r'[　-ヿ㐀-鿿＀-￯]')

    def _etd_md(d):
        return f'{_ETD_WD[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _etd_m(d):
        return f'{_EN_MON[d.month - 1]} {d.day}'

    # ---- 每一處的英文（key 對 tokyo-decks.json；晴空塔、東京鐵塔、SHIBUYA SKY 的資料在各自的 json） ----
    _ETD = {
     'skytree': dict(name='Tokyo Skytree', short='Skytree', area='Oshiage', near='Directly connected to Oshiage and Tokyo Skytree stations'),
     'tower': dict(name='Tokyo Tower', short='Tokyo Tower', area='Shibakoen', near='5 min walk from Akabanebashi Station'),
     'shibuya': dict(name='SHIBUYA SKY', short='SHIBUYA SKY', area='Shibuya', near='Directly connected to Shibuya Station'),
     'roppongi': dict(
        name='Tokyo City View, Roppongi Hills', short='Tokyo City View', area='Roppongi', floor='Mori Tower, 52nd floor',
        closed='No regular closing day; some areas may be closed while exhibitions or events are being set up',
        price_detail='Adults ¥2,200 online, ¥2,400 at the counter; high school and university students ¥1,600 / ¥1,700; age 4 to junior high ¥1,000 / ¥1,100; '
                     '65 and over ¥1,900 / ¥2,100; 3 and under free. Same price on weekdays and weekends',
        book="Online tickets are for a set date and time slot. If a slot still has space on the day, you don't need to book: "
             'buy a same-day ticket at the ticket counter on the 3rd floor of Mori Tower',
        station='About 3 minutes from Roppongi Station (Hibiya Line) exit 1C through the underground passage; about 6 minutes from Roppongi Station (Oedo Line) exit 3',
        desc='An indoor observation deck on the 52nd floor of Mori Tower, open until 22:00. Online tickets are ¥200 cheaper than at the counter, '
             'and if there are spaces on the day you can just turn up and buy one.',
        near='3 min walk from Roppongi Station exit 1C'),
     'sunshine': dict(
        name='Sunshine 60 Observatory', short='Sunshine 60', area='Ikebukuro', floor='60th floor of the Sunshine 60 building, 251 m above sea level',
        last_rule='last entry 30 minutes before closing',
        price_detail='Adults (high school and older) ¥700 on weekdays, ¥900 on weekends and holidays, ¥900 in high season, ¥1,200 on peak days; '
                     'elementary and junior high students ¥500 / ¥600 / ¥600 / ¥800; preschoolers free. Same price online and at the counter',
        book='On weekends, holidays and certain days, buy a timed ticket online first (on sale from 7 days before your visit); '
             'on weekdays you can buy a same-day ticket at the counter on the 60th floor',
        station='About 3 minutes from Higashi-Ikebukuro Station (Yurakucho Line) exits 6 and 7 through the underground passage, or about 8 minutes from '
                'JR Ikebukuro Station exit 35, to Sunshine City; then take the observatory elevator from B1',
        desc='The official site says there are no other tall buildings around it, so you get a long 360-degree view, and at night you can see Tokyo Tower '
             'and the Tokyo Metropolitan Government Building. It is the cheapest of the paid decks, at ¥700 on weekdays.',
        near='3 min walk from Higashi-Ikebukuro Station to Sunshine City'),
     'hachitama': dict(
        name='Fuji TV Spherical Observatory "Hachitama"', short='Fuji TV Hachitama', area='Odaiba',
        floor='The sphere on the 25th floor of the Fuji TV building, about 100 m above the ground',
        closed='Closed Mondays (the next day if Monday is a holiday)',
        price_detail='High school and older ¥800, elementary and junior high students ¥500, young children free; special prices may apply during events',
        book="No booking needed, and none possible: buy at the ticket counter on site",
        station='About 3 minutes from Daiba Station (Yurikamome) south exit; about 5 minutes from Tokyo Teleport Station (Rinkai Line) exit B',
        desc='The big ball in Odaiba; the official site says it looks out over the whole waterfront. It closes at 18:00 and on Mondays, '
             'so it fits better into a daytime Odaiba plan.',
        near='3 min walk from Daiba Station south exit'),
     'tocho': dict(
        name='Tokyo Metropolitan Government Building observatories', short='Tokyo Metropolitan Government Building', area='Shinjuku',
        floor='45th floor of Main Building No. 1, with a South and a North room',
        hours='South Observatory 9:30–22:00; North Observatory 9:30–17:30 (until 22:00 on days the South room is closed); last entry 30 minutes before closing',
        closed='The South Observatory closes on the 1st and 3rd Tuesday of each month and the North on the 2nd and 4th Monday (the next day if that is a holiday); '
               'both are closed Dec 29 to Jan 3, except Jan 1',
        cond='Free; take the dedicated elevator from the 1st floor of Main Building No. 1. The official site says to expect a 20 to 30 minute queue',
        station='Directly connected to Tochomae Station (Oedo Line); about 10 minutes on foot from the west exit of JR Shinjuku Station',
        desc='The best known of the free decks. The official site says west is the direction of Mount Fuji, and the air is clearer from December to February, '
             'so there are more days you can see it; to the northeast you can see Skytree. At night a projection-mapping show plays on the east wall of the building '
             'every day unless the weather is bad, best seen from Tomin Plaza below.',
        near='Directly connected to Tochomae Station'),
     'asakusa': dict(
        name='Asakusa Culture Tourist Information Center, 8th-floor terrace', short='Asakusa Culture Tourist Info Center', area='Asakusa',
        floor='8th-floor terrace', hours='9:00–22:00', closed='Open every day; may close for maintenance', cond='Free',
        station='About 1 minute from Asakusa Station (Ginza Line) exit 2; about 2 minutes from Asakusa Station (Toei Asakusa Line) exit A4',
        desc="The official site says you can see the Asakusa streets and Skytree from the 8th floor. It isn't very high, "
             "but it's right by Asakusa Station, so it's easy to pop up after looking around Asakusa.",
        near='1 min walk from Asakusa Station exit 2'),
     'kitte': dict(
        name='KITTE Marunouchi rooftop garden (6th floor)', short='KITTE rooftop garden', area='Tokyo Station', floor='6th-floor rooftop garden',
        hours='Weekdays 11:00–23:00, weekends and holidays 11:00–22:00; may close in bad weather',
        closed='The whole building closes on Jan 1 and on legal inspection days', cond='Free',
        station='About 1 minute on foot from JR Tokyo Station; directly connected to Tokyo Station (Marunouchi Line) by the underground passage',
        desc='The official site says you get a full view of the Marunouchi station building of Tokyo Station; the red-brick station is right in front of you.',
        near='1 min walk from Tokyo Station'),
     'bunkyo': dict(
        name='Bunkyo Civic Center, 25th-floor observation lounge', short='Bunkyo Civic Center', area='Korakuen', floor='25th floor', hours='9:00–20:30',
        reopen='Closed for renovation since March 2025; the ward office plans to reopen it in early December 2026, exact date not yet announced',
        closed='Dec 29 to Jan 3, and the 3rd Sunday in May', cond='Free',
        station='About 1 minute from Korakuen Station (Marunouchi and Namboku lines); about 1 minute from Kasuga Station (Mita and Oedo lines)',
        desc="The Bunkyo ward office building. The official site says you can see Skytree to the east, and the Shinjuku skyscrapers and Mount Fuji to the west. "
             "It is being renovated and can't be visited until it reopens.",
        near='1 min walk from Korakuen Station'),
     'funabori': dict(
        name='Tower Hall Funabori observatory', short='Tower Hall Funabori', area='Funabori, Edogawa', floor='In a 115 m tower; the observatory is at 103 m',
        hours='9:00–21:30',
        closed='Closed Dec 28 to Jan 4; a few maintenance days in February and August (dates announced separately); closed in storms and similar weather',
        cond='Free (the tower is free; groups must book)',
        station='About 1 minute from the north exit of Funabori Station (Toei Shinjuku Line)',
        desc='Looking west you can see Skytree; to the southwest, Tokyo Tower and Mount Fuji; to the south, Umihotaru; and to the southeast, Tokyo Disneyland.',
        near='1 min walk from Funabori Station north exit'),
     'nerima': dict(
        name='Nerima City Office, 20th-floor observation lobby', short='Nerima City Office 20F', area='Nerima',
        floor='20th floor of the main building (80 m above the ground)', hours='9:00–21:30',
        closed='Closed the 4th Sunday of each month and Dec 29 to Jan 3 (when the ward office is closed)', cond='Free',
        station='5 minutes from the west exit of Nerima Station (Seibu Ikebukuro Line); 7 minutes from Nerima Station (Toei Oedo Line)',
        desc='From 80 m up you can see Mount Fuji and the Shinjuku skyscrapers, and when the air is clear, Yokohama Landmark Tower and Mount Tsukuba. '
             "Around January and around November 21 each year there's a chance to see Diamond Fuji (the sun setting on Fuji's summit) at dusk.",
        near='5 min walk from Nerima Station west exit'),
     'gatebridge': dict(
        name='Tokyo Gate Bridge walkway', short='Tokyo Gate Bridge', area='Wakasu, Koto', floor='Walkway on the bridge (outdoors)',
        hours="6:00–19:00, last entry 18:30; after 16:30 you can't go down on the Umi-no-Mori side",
        closed='Closed the 3rd Tuesday of each month and the 1st Tuesday of December (the next day if it is a holiday); '
               'access may be limited in strong wind, heavy rain, snow or ice',
        cond="Free (it's an ordinary road, with no toll)",
        station='From Shin-Kiba Station, take the Toei bus Ki 11 to the last stop, Wakasu Camp-jo-mae',
        desc='A long bridge over the sea. The walkway is only on the city side, and the official site warns there are no toilets on the bridge.',
        near='Toei bus Ki 11 from Shin-Kiba Station to the last stop'),
     'ebisu': dict(
        name='Yebisu Garden Place Tower, 38th-floor SKY LOUNGE', short='Ebisu SKY LOUNGE', area='Ebisu',
        floor='38th floor of Yebisu Garden Place Tower (the TOP of YEBISU restaurant floor)', hours='11:00–23:30',
        closed='No closing days announced; hours may change over New Year', cond='Free',
        station='About 5 minutes from the east exit of JR Ebisu Station (along the Yebisu Skywalk moving walkway); about 7 minutes from Ebisu Station (Hibiya Line) exit 1',
        desc="The 38th-floor observation lounge is free, with views of Tokyo Tower and Rainbow Bridge. It's a restaurant floor open until 23:30, "
             'so it is easy to take in the night view after dinner.',
        near='5 min walk from Ebisu Station east exit'),
     'marubiru': dict(
        name='Marunouchi Building, 35th-floor free viewing space', short='Marunouchi Building 35F', area='Tokyo Station',
        floor='35th floor of the Marunouchi Building (restaurant floor)',
        hours="The official site doesn't give hours for this space; restaurants on the same floor open 11:00–23:00 on weekdays and Saturdays and "
              '11:00–22:00 on Sundays and holidays, and the building closes on Jan 1 and legal inspection days',
        closed='The building closes on Jan 1 and legal inspection days', cond='Free', station='Directly connected to JR Tokyo Station',
        desc='A free viewing space on the 35th floor with big windows facing Kasumigaseki and Toranomon. You can see the National Diet Building, '
             'the Imperial Palace Outer Garden, Tokyo Tower and Rainbow Bridge, and Mount Fuji when the air is clear. At night it is a night view.',
        near='Directly connected to Tokyo Station'),
     'shibuniwa': dict(
        name='SHIBU NIWA, Tokyu Plaza Shibuya 17th floor', short='SHIBU NIWA', area='Shibuya', floor='17th-floor rooftop',
        hours='11:00–20:00 (November hours; the official site posts them each month)',
        closed="The whole building closes on Jan 1, and there are irregular closing days. It also closes in bad weather; the official site doesn't announce this, "
               'so check the notice on site',
        cond="Open to the public; the official site doesn't say whether it's free or paid",
        station='Directly connected to the west exit of JR Shibuya Station by the Shibuya Fukuras walking deck; about 3 minutes from the Tokyu, Keio and Metro Shibuya stations',
        desc='You can look down on the crowds at the Shibuya crossing, and the night view.',
        near='Directly connected to JR Shibuya Station west exit'),
     'ginzasix': dict(
        name='GINZA SIX rooftop garden', short='GINZA SIX rooftop', area='Ginza', floor='Rooftop (RF), about 4,000 m²', hours='7:00–23:00',
        closed='May close, or close some areas, in bad weather or for private hire and events',
        cond="The official site doesn't say whether it's free or paid. The rooftop ice rink in winter (Nov 14, 2026 to Feb 14, 2027) costs extra: ¥2,000 for adults",
        station='2 minutes from Ginza Station exit A3; 3 minutes from Higashi-Ginza Station exit A1',
        desc='The largest rooftop garden in Ginza open to the public, open until 23:00.',
        near='2 min walk from Ginza Station exit A3'),
     'toyosu': dict(
        name='Toyosu Market rooftop green plaza', short='Toyosu Market rooftop', area='Toyosu', floor='Market rooftop (walk up from Toyosu Gururi Park)',
        hours='5:00–23:00, open on market holidays too', closed='Open as usual on market holidays',
        cond="The Tokyo Metropolitan Central Wholesale Market's site doesn't say whether it's free or paid",
        station="Shijo-mae Station (Yurikamome); the official site doesn't say how many minutes on foot",
        desc='A lawn on the roof of the market building, with views of Rainbow Bridge and Tokyo Tower.',
        near='Shijo-mae Station (walking time not stated)'),
     'haneda': dict(
        name='Haneda Airport observation decks', short='Haneda Airport decks', area='Haneda',
        floor='Terminal 1, 6th floor and rooftop; Terminal 2, 5th floor; Terminal 3',
        hours='Terminals 1 and 2 6:30–22:00; Terminal 3 24 hours; FLIGHT DECK TOKYO inside Terminal 2 5:00–23:00',
        closed='May close for weather or security reasons', cond="The official site doesn't say whether it's free or paid",
        station="Each terminal's station on the Keikyu Line and Tokyo Monorail (the official site doesn't say how many minutes on foot)",
        desc='Terminal 1 has a 360-degree view; from Terminal 2 on a clear day you can see Disney, Makuhari and the Boso Peninsula; '
             'from Terminal 3 you can see Tokyo Tower and Skytree.',
        near="Each terminal's station (walking time not stated)"),
     'rainbow': dict(
        name='Rainbow Bridge walkway (Rainbow Promenade)', short='Rainbow Bridge walkway', area='Shibaura to Odaiba',
        floor='Walkway on the bridge, about 1.7 km long (20 to 30 minutes on foot)',
        hours='Apr 1 to Oct 31 9:00–21:00, Nov 1 to Mar 31 10:00–18:00; last entry 30 minutes before closing',
        closed='Closed the 3rd Monday of each month (the next day if it is a holiday); may be closed for maintenance or bad weather',
        cond="The Tokyo Port and Harbor Bureau's site doesn't say whether it's free or paid",
        station="Entrances on the Shibaura side and the Odaiba side (the official site doesn't name a station)",
        desc='Walk along the walkway beside Rainbow Bridge, from Shibaura to Odaiba.',
        near='Entrances on the Shibaura and Odaiba sides (no station named)'),
     'carrot': dict(
        name='Sky Carrot observation lobby, Sangenjaya', short='Sky Carrot', area='Sangenjaya', floor='26th floor of Carrot Tower (124 m above the ground)',
        hours='9:30–22:00', closed='Closed the 2nd Wednesday of each month and Dec 29 to Jan 1',
        cond="Setagaya City's site doesn't say whether it's free or paid (Tokyu Railways' introduction says it's free)",
        station='3 minutes from Sangenjaya Station (Den-en-toshi Line); take the dedicated elevator from the 2nd floor',
        desc='In the right season you can see Mount Fuji; to the east, the central Tokyo night view and Tokyo Tower.',
        near='3 min walk from Sangenjaya Station'),
     'meguro': dict(
        name='Meguro Sky Garden', short='Meguro Sky Garden', area='Ikejiri-Ohashi', hours='7:00–21:00',
        closed='No closing days; may close in bad weather', cond="Meguro City's site doesn't say whether it's free or paid",
        station='About 3 minutes from Ikejiri-Ohashi Station (Tokyu Den-en-toshi Line)',
        desc='From the observation deck you can see Mount Fuji through the pine trees.',
        near='3 min walk from Ikejiri-Ohashi Station'),
     'hokutopia': dict(
        name='Hokutopia, 17th-floor observation lobby', short='Hokutopia 17F', area='Oji', floor='17th floor',
        hours="8:30–22:00 (hours for the whole building; the official site doesn't give separate hours for the observation lobby)",
        closed='Closed Dec 28 (an extra closing day) and Dec 29 to Jan 3', cond="The official site doesn't say whether it's free or paid",
        station='Directly connected to Oji Station (Namboku Line) exit 5; 2 minutes from the north exit of JR Oji Station',
        desc='Windows on three sides look out over Asukayama Park, Skytree and Saitama Shintoshin, and from the windows on the Oji Station side you can see Shinkansen trains.',
        near='Directly connected to Oji Station exit 5'),
     'azabudai': dict(
        name='Azabudai Hills Mori JP Tower, 34th-floor Sky Room Cafe & Bar', short='Azabudai Hills 34F', area='Azabudai',
        floor='33rd and 34th floors of Mori JP Tower (Hills House)',
        hours='34th-floor Sky Room Cafe & Bar 9:00–21:00; it may close early or for the day for private events, and the official site posts hours for about '
              'the next two weeks. 33rd-floor Dining 33: lunch 11:00–15:00, dinner 18:00–23:00',
        closed='Closed over New Year; closed on private-hire days (all day on Nov 22 and Nov 28)',
        cond="No ticket needed: order something at the 34th-floor café bar and you can sit (coffee from ¥800, tax included). Dining 33 on the 33rd floor is a "
             "restaurant anyone can book. The official site doesn't say whether the public can go up to the 33rd-floor lobby just to look",
        station='Directly connected to Kamiyacho Station (Hibiya Line) exit 5 and Roppongi-itchome Station (Namboku Line) exit 4',
        desc='Mori JP Tower is the tallest building in Azabudai Hills, and its 33rd and 34th floors are Hills House. Most of it is for members, but the 34th-floor '
             'café bar and Dining 33 on the 33rd floor are open to anyone, with Tokyo Tower very close. It closes over New Year and on private-hire days, '
             'so check the official notices before you go.',
        near='Directly connected to Kamiyacho Station'),
     'stellar': dict(
        name='The Prince Park Tower Tokyo, 33rd-floor Stellar Garden', short='Prince Park Tower 33F', area='Shibakoen', floor="Hotel's top floor (33rd)",
        hours='Bar 17:00–1:00 (last order 0:30); dinner 17:00–22:00; breakfast 7:00–10:30', closed="The official site doesn't list closing days",
        cond="You don't need to be a hotel guest. Drinks at the bar counter from ¥2,000, with no seat charge; seats facing Tokyo Tower have a seat charge of "
             '¥2,000 to ¥3,000 per person; plus a 15% service charge. The bar area is 18 and over only',
        station="Walkable from Hamamatsucho, Akabanebashi, Shibakoen and Daimon stations (the official site doesn't say how many minutes); "
                'free shuttle bus from Hamamatsucho (Daimon)',
        desc="A bar and restaurant on the hotel's top floor next to Shiba Park, with Tokyo Tower right outside the window. The bar counter has no seat charge, "
             'so it is the cheapest way in; a window seat facing the tower costs extra.',
        near='Akabanebashi and Shibakoen stations'),
     'edition': dict(
        name='The Tokyo EDITION, Toranomon, 31st-floor Lobby Bar', short='Tokyo EDITION Toranomon 31F', area='Kamiyacho',
        floor='31st floor of Tokyo World Gate Kamiyacho Trust Tower (hotel lobby)',
        hours='Sunday to Thursday 7:30–23:00; Friday and Saturday 7:30–23:30; afternoon tea 12:00–17:00',
        closed="The official site doesn't list closing days",
        cond="You don't need to stay at the hotel; non-guests are welcome. The official site doesn't mention a minimum spend or seat charge",
        station="The official site doesn't name a station; the building is next to Kamiyacho Station (Hibiya Line)",
        desc="The hotel's lobby bar on the 31st floor, with Tokyo Bay and Tokyo Tower in front of you. Open from morning until late, "
             'for coffee in the day or a drink at night.',
        near='Kamiyacho Station'),
     'fairmont': dict(
        name='Fairmont Tokyo, 35th-floor Kiln & Tonic', short='Fairmont 35F', area='Hamamatsucho',
        floor='35th floor of BLUE FRONT SHIBAURA TOWER S (plus the bar DRIFTWOOD on the 43rd floor)',
        hours='35th-floor Kiln & Tonic daily 7:00–22:00 (breakfast 7:00–10:30, lunch 11:30–14:30, dinner 17:30–22:00); 43rd-floor DRIFTWOOD daily 18:00–24:00',
        closed='Open every day',
        cond="You don't need to stay at the hotel; eat at the restaurant to go up. The official site doesn't mention a minimum spend or seat charge. "
             'DRIFTWOOD on the 43rd floor is 20 and over only after 22:00',
        station='About 6 minutes from the south exit of Hamamatsucho Station',
        desc='A hotel in a new waterfront tower in Hamamatsucho. The all-day restaurant on the 35th floor has a terrace with views of Tokyo Bay and Tokyo Tower, '
             'and the 43rd-floor bar DRIFTWOOD, open in the evening, also looks out on Tokyo Tower.',
        near='6 min walk from Hamamatsucho Station south exit'),
     'minatoku': dict(
        name='Minato City Office, 11th-floor Restaurant Port (staff cafeteria)', short='Minato City Office 11F cafeteria', area='Shibakoen',
        floor='11th floor of the Minato City Office',
        hours='Weekdays: breakfast 7:45–8:45, lunch 11:00–14:00, café 14:00–16:30 (last order 16:00); closed weekends, holidays and Dec 29 to Jan 3',
        closed='Closed Saturdays, Sundays, national holidays and Dec 29 to Jan 3',
        cond="It's the ward office's staff cafeteria, open to the public too; you need to order, and the official site doesn't give prices",
        station='5 minutes from Daimon Station exit A6; 5 minutes from Onarimon Station exit A2; 10 minutes from the north exit of JR Hamamatsucho Station',
        desc='The staff cafeteria on the 11th floor of the Minato City Office, with a view of Tokyo Tower; anyone can eat here. It only opens on weekday daytimes, '
             "with staff-cafeteria prices, so it suits a weekday lunch if you're nearby.",
        near='5 min walk from Daimon Station'),
    }
    _ETD_TOP = {
     'free_intro': "These don't need a ticket. The first 9 say on their official sites that they're free; the rest only give opening hours without saying "
                   "whether they're free or paid, and I say so for each one. The Tokyo Metropolitan Government Building is the best known, and its official site "
                   "says to expect a 20 to 30 minute queue to get in. Shibuya Hikarie and the upper floors of Skytree's shopping complex, often mentioned online, "
                   "have no free viewing area according to their official sites, so they aren't listed here.",
     'pick_free': 'The Tokyo Metropolitan Government Building observatory in Shinjuku is free and open until 22:00, and on winter days you may see Mount Fuji. '
                  'In Asakusa, go up to the 8th floor of the Asakusa Culture Tourist Information Center for the Asakusa streets and Skytree. '
                  'At Tokyo Station, go up to the KITTE rooftop, right opposite the red-brick station.',
     'cafe_intro': "These don't need a ticket, but you have to order something to go up: high-rise café bars, hotel bars and restaurants. Each entry gives the "
                   "conditions on its official site; where the site doesn't mention a minimum spend, I say so. Hotel bars often have age limits at night, "
                   'so check each official site before you go.',
    }
    _ETD_UNV = {
     '六本木之丘屋頂的 Sky Deck（露天甲板）：官網目前沒有公開的營業資訊，不列':
        "The Sky Deck (open-air rooftop) at Roppongi Hills: the official site currently has no public opening information, so it isn't listed",
     '陽光 60 展望台 2027 年 1 月以後哪些日子算旺季，官網價格日曆還沒公布':
        "Which days from January 2027 count as high season at Sunshine 60 Observatory: the official price calendar hasn't been published yet",
     '台場球體展望室 12 月以後的休館日與年末年始的營業時間，官網還沒公布':
        "Closing days at the Fuji TV Spherical Observatory from December, and its New Year hours: not yet announced on the official site",
     '澀谷 Hikarie 11 樓：官方常見問題寫明沒有展望台，11 樓是劇場與餐廳的大廳':
        'Shibuya Hikarie 11th floor: the official FAQ says there is no observation deck; the 11th floor is the lobby for the theater and restaurants',
     '晴空塔商店街 30、31 樓：是餐廳樓層，官網沒寫不消費能不能進去看':
        "The 30th and 31st floors of Skytree's shopping complex: they're restaurant floors, and the official site doesn't say whether you can go in without ordering",
     '新宿野村大樓 50 樓：找不到大樓官網，只有第三方資料，不列':
        "Shinjuku Nomura Building 50th floor: no official building site found, only third-party information, so it isn't listed",
     '東京都廳 2027/3/7（東京馬拉松那天）：開室月曆寫 9:30 開，官網內文寫約 11:00 才開，以官網當天公告為準':
        'Tokyo Metropolitan Government Building on Mar 7, 2027 (Tokyo Marathon day): the opening calendar says 9:30, but the text on the official site says '
        'it opens around 11:00; go by the official notice on the day',
     '澀谷 PARCO 10 樓屋頂：官網只有活動空間的介紹，沒寫開放時間與要不要錢':
        'Shibuya PARCO 10th-floor rooftop: the official site only describes it as an event space, with no opening hours or price',
     '東急 Plaza 銀座（已改名 GinzaNovo）屋頂：官方樓層圖標示改裝中，沒有寫完工日期':
        'Tokyu Plaza Ginza (now renamed GinzaNovo) rooftop: the official floor map marks it as under renovation, with no completion date',
     '丸大樓 5 樓露台：官網找不到開放資訊；新丸大樓 7 樓露台官網只有餐廳的營業時間':
        'Marunouchi Building 5th-floor terrace: no opening information on the official site; for the Shin-Marunouchi Building 7th-floor terrace, '
        'the official site only gives restaurant hours',
     '東京中城日比谷 6 樓 Park View Garden：官網只寫 8:00 起可以上去，沒寫幾點關、要不要錢':
        "Tokyo Midtown Hibiya 6th-floor Park View Garden: the official site only says you can go up from 8:00, not when it closes or whether it costs anything",
     '竹芝 Skip Terrace：官網只寫在 2～6 樓，沒寫開放時間':
        "Takeshiba Skip Terrace: the official site only says it's on floors 2 to 6, with no opening hours",
     '豐島區役所 10 樓「豐島之森」：官網沒寫開放時間':
        "Toshima City Office 10th-floor 'Toshima no Mori' garden: no opening hours on the official site",
     'SHIBU NIWA 12 月以後的時間：官網每月公告，還沒出':
        "SHIBU NIWA hours from December: the official site posts them each month, and they aren't out yet",
     '彩虹大橋步道 2026～27 年跨年的時間：官網還沒公告（去年是 12/31 10:00 開到 1/1 18:00）':
        'Rainbow Bridge walkway hours over New Year 2026-27: not yet announced (last year it was open from 10:00 on Dec 31 to 18:00 on Jan 1)',
     '汐留 Caretta 46 樓：官網從 10/22 起停站維護。舊版官網寫 46 樓免費的 SKY VIEW 看得到台場與彩虹大橋，東京鐵塔只寫在同層餐廳的介紹裡；官網恢復後再查':
        'Caretta Shiodome 46th floor: the official site has been down for maintenance since Oct 22. The old site said the free SKY VIEW on the 46th floor looks out '
        'on Odaiba and Rainbow Bridge, and only the descriptions of restaurants on that floor mentioned Tokyo Tower; to be checked again when the site is back',
     '虎之門之丘 TOKYO NODE 45～49 樓：一般人能上 45 樓，49 樓屋頂只限 49 樓餐廳客人或活動參加者，官網沒寫看得到東京鐵塔':
        "Toranomon Hills TOKYO NODE, floors 45 to 49: the public can go up to the 45th floor; the 49th-floor rooftop is only for guests of the 49th-floor "
        "restaurants or event attendees, and the official site doesn't mention a view of Tokyo Tower",
     '安達仕東京 52 樓 Rooftop Bar：官網擋自動讀取，沒能核對':
        "Andaz Tokyo 52nd-floor Rooftop Bar: the official site blocks automated reading, so it couldn't be checked",
     '霞關大樓：找不到官方的展望資訊':
        'Kasumigaseki Building: no official information on a viewing area found',
    }
    # 附近順便去（deck-nearby.json 的東京）：(段落 key, 中文 name) → (英文名, 英文 how)
    _ETD_NB = {
     ('skytree', '淺草'): ('Asakusa', 'about 15 minutes on foot to Skytree'),
     ('skytree', '墨田水族館'): ('Sumida Aquarium', '5 minutes on foot from Skytree'),
     ('skytree', '東京晴空街道'): ('Tokyo Solamachi', 'the shopping center at the foot of Skytree, with Tokyo souvenirs on the 4th floor'),
     ('skytree', '押上商店街'): ('Oshinari shopping street', '7 more minutes on foot from Solamachi; small old-town shops and workshops'),
     ('tower', '增上寺'): ('Zojoji Temple', '6 minutes on foot to Tokyo Tower'),
     ('tower', '麻布台之丘'): ('Azabudai Hills', '11 minutes on foot from Tokyo Tower'),
     ('roppongi', '森美術館'): ('Mori Art Museum', 'in the same Mori Tower, 53rd floor'),
     ('roppongi', '東京中城'): ('Tokyo Midtown', '11 minutes on foot to Roppongi Hills, then 4 more to the observatory entrance'),
     ('sunshine', '陽光水族館'): ('Sunshine Aquarium', 'inside Sunshine City'),
     ('sunshine', '天象館「滿天」'): ('Planetarium Manten', 'inside Sunshine City'),
     ('sunshine', '南夢宮城'): ('NAMJATOWN', 'inside Sunshine City'),
     ('sunshine', '陽光 60 通'): ('Sunshine 60-dori street', 'on the way from Ikebukuro Station; 7 minutes on foot to Sunshine City'),
     ('asakusa', '雷門'): ('Kaminarimon Gate', 'just across the road'),
     ('asakusa', '仲見世通'): ('Nakamise-dori', '6 more minutes on foot from Kaminarimon'),
     ('asakusa', '淺草寺'): ('Senso-ji Temple', '5 more minutes on foot from Nakamise-dori'),
     ('kitte', '東京車站丸之內站舍'): ('Tokyo Station Marunouchi station building', 'visible from the rooftop garden; about 1 minute on foot from JR Tokyo Station'),
     ('kitte', 'Intermediatheque 博物館'): ('Intermediatheque museum', 'on the 2nd and 3rd floors of the same KITTE building'),
     ('kitte', '舊東京中央郵便局長室'): ("Former Tokyo Central Post Office postmaster's office", 'on the 4th floor of the same KITTE building'),
     ('nerima', '展望餐廳'): ('Observation restaurant', 'on the same 20th floor of the main building'),
     ('nerima', '香草露台'): ('Herb Terrace', '10th floor of the west building, weekdays only'),
     ('gatebridge', '若洲公園'): ('Wakasu Park', 'the walkway goes up from the Wakasu side; Toei bus Ki 11 to the last stop, Wakasu Camp-jo-mae'),
     ('gatebridge', '海之森公園'): ('Umi-no-Mori Park', "a walking route leads there from the Chubo lift at the other end of the bridge; after 16:30 you can't go down on the Umi-no-Mori side"),
     ('ginzasix', '歌舞伎座'): ('Kabukiza Theatre', '7 minutes on foot to GINZA SIX'),
     ('toyosu', '豐洲 千客萬來'): ('Toyosu Senkyaku Banrai', 'next to Toyosu Market'),
     ('toyosu', '東京豐洲 萬葉俱樂部'): ('Tokyo Toyosu Manyo Club', 'the hot-spring facility next to Senkyaku Banrai'),
     ('haneda', '江戶小路'): ('Edo Koji', 'Terminal 3, 4th floor'),
     ('carrot', '世田谷公共劇場'): ('Setagaya Public Theatre', 'in the same Carrot Tower'),
     ('hokutopia', '飛鳥山公園'): ('Asukayama Park', 'right below the observation lobby'),
    }
    # KKday 商品（中文區塊各段本來就放的）：id → (英文名, 地區)，英文名依 KKday 英文商品頁標題
    _ETD_KK = {
     '10759': ('Tokyo Skytree tickets: Tembo Deck and Tembo Galleria', 'Oshiage'),
     '12271': ('Tokyo Tower Main Observatory ticket', 'Shibakoen'),
     '133300': ('SHIBUYA SKY tickets', 'Shibuya'),
     '18946': ('Tokyo City View ticket, Roppongi Hills', 'Roppongi'),
     '166262': ('Sunshine Aquarium and Sunshine 60 Observatory tickets', 'Ikebukuro'),
    }

    # ---- 中文頁算出來的時間、票價字串 → 英文 ----
    _ETD_EXACT = {
        '免費': 'Free', '官網沒寫': 'Not stated', '休館': 'Closed', '全館休': 'Building closed', '兩間都休': 'Both rooms closed',
        '官網還沒公布': 'Not announced yet', '以官網為準': 'Check the official site', '整修關閉中': 'Closed for renovation',
        '預定 12 月上旬重開，日期未公告': 'Reopening planned for early December; date not announced',
        '元旦休館': "Closed on New Year's Day", '要消費（官網沒寫價格）': 'Order required (price not stated)',
        '官網沒寫（餐廳 11:00 起）': 'Not stated (restaurants from 11:00)',
    }
    _ETD_PH = [
        ('（年末年始以官網為準）', ' (New Year: check the official site)'),
        ('（臨時休館日未公布）', ' (extra closing days not announced yet)'),
        ('（這個月有幾天保養休館，日期未公布）', ' (a few maintenance closures this month, dates not announced)'),
        ('（週五六到 ', ' (Fri and Sat until '),
        ('南、北都是 ', 'South and North both '), ('南休', 'South closed'), ('北休', 'North closed'), ('南 ', 'South '), ('北 ', 'North '),
        ('T1・T2 ', 'Terminals 1 and 2 '), ('T3 24 小時', 'Terminal 3 24 hours'), ('酒吧 ', 'Bar '), ('平日 ', 'Weekdays '),
        ('）', ')'), ('；', '; '), ('、', ', '),
    ]

    def _etd_tr(s):
        if s in _ETD_EXACT:
            return _ETD_EXACT[s]
        m = re.fullmatch(r'([\d,]+) 円(起)?', s)
        if m:
            return ('from ' if m.group(2) else '') + '¥' + m.group(1)
        m = re.fullmatch(r'要消費（(咖啡|飲料) ([\d,]+) 円起）', s)
        if m:
            return f'Order required ({"coffee" if m.group(1) == "咖啡" else "drinks"} from ¥{m.group(2)})'
        t = re.sub(r'(\d{1,2}:\d{2}) ?[～〜] ?翌 ?(\d{1,2}:\d{2})', r'\1–\2 (next day)', s)
        t = re.sub(r'(\d{1,2}:\d{2}) ?[～〜–] ?(\d{1,2}:\d{2})', r'\1–\2', t)
        for a, b in _ETD_PH:
            t = t.replace(a, b)
        if _ETD_CJK.search(t):
            _en_todo.append(f'東京觀景台：「{s}」沒有英文')
            return 'Check the official site'
        return t

    # ---- 插圖：同一批 SVG，中文的 aria-label 換成 aria-hidden ----
    def _etd_ill(path, cls='ill sp'):
        p = os.path.join('illust', path + '.svg')
        if not os.path.exists(p):
            return ''
        s = re.sub(r'\s*role="img"\s*aria-label="[^"]*"', ' aria-hidden="true"', open(p, encoding='utf-8').read(), count=1)
        if _ETD_CJK.search(s):
            return ''
        return f'<div class="{cls}">{s}</div>'

    def _etd_lk(src, q):
        _m = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(q)
        return (f'<p class="lk"><a href="{_etd_e(_m)}" target="_blank" rel="nofollow noopener">Map</a>'
                f'<a href="{_etd_e(src)}" target="_blank" rel="nofollow noopener">Official site</a></p>')

    def _etd_memo(title, rows, src, q):
        return (f'<div class="memo"><b class="mt">{_etd_e(title)}</b><dl>'
                + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows if v)
                + '</dl>' + _etd_lk(src, q) + '</div>')

    def _etd_nearby(key):
        its = (DNB.get('東京') or {}).get(key) or []
        out = []
        for it in its:
            x = _ETD_NB.get((key, it['name']))
            if not x:
                _en_todo.append(f'東京觀景台：附近順便去「{it["name"]}」沒有英文')
                continue
            _m = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(it.get('ja') or it['name'])
            out.append(f'<li><a href="{_etd_e(_m)}" target="_blank" rel="nofollow noopener">{_etd_e(x[0])}</a>'
                       + (f'<s>: {_etd_e(x[1])}</s>' if x[1] else '') + '</li>')
        return f'<div class="nby"><b>Nearby</b><ul>{"".join(out)}</ul></div>' if out else ''

    def _etd_sec(key, ill, title, inner, nearby=True):
        return (f'<section class="spot" id="{key}">{_etd_ill(ill)}<div><h3>{_etd_e(title)}</h3>{inner}'
                + (_etd_nearby(key) if nearby else '') + '</div></section>')

    def _etd_sunset(d):
        if '_sky_sunset' not in globals():
            return ''
        m = int(round(_sky_sunset(d)))
        return f'Sunset in Tokyo around {m // 60}:{m % 60:02d}. '

    # ---- 日期選擇的 CSS 與 JS（同中文頁，標籤換英文） ----
    _ETD_CSS = ('<style>'
      '.tdpk{border:2px dashed var(--edge);border-radius:14px;padding:12px 14px;margin:10px 0 14px;background:var(--paper)}'
      '.tdpk>b{color:var(--ink);font-size:1.02rem}'
      '.tdch{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}'
      '.tdch button{font:inherit;font-size:.88rem;padding:5px 10px;border:1.5px solid var(--edge);border-radius:999px;'
      'background:var(--card);color:var(--ink);cursor:pointer}'
      '.tdch button.on{background:#c2410c;border-color:#c2410c;color:#fff;font-weight:700}'
      '.tdmore{display:flex;align-items:center;gap:8px;font-size:.9rem;flex-wrap:wrap}'
      '.tdmore input{font:inherit;font-size:16px;padding:5px 8px;border:1.5px solid var(--edge);border-radius:8px;background:var(--card)}'
      '.tdpk .disc{margin:8px 0 0}'
      '#tdtb td:last-child{white-space:nowrap}#tdtb td:nth-child(2){white-space:normal}'
      '#tdtb small{color:var(--dim);font-size:.8em}'
      '@media(max-width:600px){#tdtb thead{display:none}#tdtb table,#tdtb tbody,#tdtb tr,#tdtb td{display:block;width:auto}#tdtb tr{border:1px solid var(--line);border-radius:10px;margin:0 0 10px;padding:8px 12px;background:var(--card)}#tdtb td{border:0;padding:2px 0;white-space:normal}#tdtb td:first-child{font-weight:700;font-size:1.02rem}#tdtb td:nth-child(2)::before{content:"Nearest station: ";color:var(--dim);font-size:.8rem}#tdtb td:nth-child(3)::before{content:"Open: ";color:var(--dim);font-size:.8rem}#tdtb td:nth-child(4)::before{content:"Adult: ";color:var(--dim);font-size:.8rem;font-weight:400}}'
      '.obl{margin:6px 0 14px;padding-left:1.2em}.obl li{margin:4px 0}'
      '.tvq{margin:8px 0 10px;padding:8px 12px;border-left:3px solid var(--edge);background:var(--paper);font-size:.9rem;color:var(--dim)}'
      '.tvh{margin:22px 0 0;font-size:1.05rem}'
      '</style>')

    def _etd_js(data, recolor):
        return ('<script>(function(){var D=' + json.dumps(data, ensure_ascii=False, separators=(',', ':'))
          + ';var pk=document.getElementById("tdpk");if(!pk)return;'
          'var t=new Date(Date.now()+324e5).toISOString().slice(0,10);'
          'var ks=Object.keys(D).sort().filter(function(k){return k>=t});if(!ks.length)return;'
          'var ch=document.getElementById("tdch"),inp=document.getElementById("tddt"),th=document.getElementById("tdth"),'
          'wh=document.getElementById("tdwhen"),nt=document.getElementById("tdnote"),'
          'rs=document.querySelectorAll("#tdtb tbody tr"),bs=[];'
          'function lab(k){return k===t?"today":D[k][0]}'
          'function show(k){var v=D[k];if(!v)return;'
          'for(var i=0;i<rs.length&&i<v[2].length;i++){var c=rs[i].cells;c[2].textContent=v[2][i][0];c[3].textContent=v[2][i][1];'
          + ('c[3].className=/^¥[\\d,]+$/.test(v[2][i][1])?"xpay":"";' if recolor else '')
          + 'if(c[2].hasAttribute("data-l"))c[2].setAttribute("data-l",k===t?"Open today":"Open "+D[k][0]);}'
          'th.textContent=k===t?"Open today":"Open "+v[0];'
          'wh.textContent=k===t?"today (Japan time, "+v[0]+")":v[0];'
          'if(nt)nt.textContent=(k===t?"Today, "+v[0]+" (Japan time)":v[0])+": "+v[1];'
          'bs.forEach(function(b){b.className=b.getAttribute("data-k")===k?"on":""});inp.value=k;}'
          'ks.slice(0,14).forEach(function(k){var b=document.createElement("button");b.type="button";'
          'b.setAttribute("data-k",k);b.textContent=k===t?"Today":D[k][0];'
          'b.onclick=function(){show(k)};ch.appendChild(b);bs.push(b);});'
          'inp.min=ks[0];inp.max=ks[ks.length-1];inp.onchange=function(){if(D[inp.value])show(inp.value)};'
          'pk.hidden=false;show(ks[0]);})();</script>')

    _etd_jma = 'https://www.jma.go.jp/bosai/forecast/#area_type=offices&area_code=130000'

    def _etd_picker(last_day):
        return ('<div class="tdpk" id="tdpk" hidden><b>Which day are you going?</b><div class="tdch" id="tdch"></div>'
                '<label class="tdmore">A later date<input type="date" id="tddt"></label>'
                f'<p class="disc">Not decided yet? Check the <a href="{_etd_jma}" target="_blank" rel="nofollow noopener">Japan Meteorological Agency '
                "forecast for Tokyo</a> (in Japanese, with a one-week forecast), then come back and pick a date. "
                f"You can pick up to {_etd_md(last_day)}; days the official sites haven't announced yet are marked as such.</p></div>")

    # ---- 東京觀景台懶人包 ----
    # 順序同中文頁的 _rows（付費六處，再接免費與要消費的）；不讀 _rows 本身，這個名字太常見，怕被後面的程式蓋掉
    _etd_keys = ['skytree', 'tower', 'shibuya', 'roppongi', 'sunshine', 'hachitama'] + [f['key'] for f in _TDX]
    _etd_idx = [i for i, k in enumerate(_etd_keys) if k in _ETD]
    for _etd_k in _etd_keys:
        if _etd_k not in _ETD:
            _en_todo.append(f'東京觀景台：「{_etd_k}」沒有英文，英文頁先不放')

    def _etd_cells(d):
        c = _td_cells(d)
        return [[_etd_tr(c[i][0]), _etd_tr(c[i][1])] for i in _etd_idx]

    _ETD_TIER = {'最旺季': 'peak-day', '週末假日': 'weekend and holiday', '平日': 'weekday'}

    def _etd_note(d):
        iso = d.isoformat()
        s = _etd_sunset(d)
        stp, tier, hco = STR['price'].get(iso), _ss_tier(d), _hc_open(d)
        if (d.month, d.day) == (1, 1) and '元旦休館' in SKY['closed']:
            s += "SHIBUYA SKY is closed on New Year's Day. "
        if hco is False:
            s += 'The Fuji TV Spherical Observatory is closed. '
        if _free_on(_TDF['tocho'], d) == '兩間都休':
            s += 'Both Tokyo Metropolitan Government Building observatories are closed. '
        _sh = [_ETD[f['key']]['short'] for f in _TDX if f['key'] in _ETD and _free_on(f, d) in ('休館', '全館休')]
        if _sh:
            s += ', '.join(_sh) + (' is' if len(_sh) == 1 else ' are') + ' closed. '
        s += (f'Skytree Tembo Deck, adult: ¥{stp:,}. ' if stp else "Skytree's price for this day isn't announced yet. ")
        if tier:
            s += f'Sunshine 60 is at its {_ETD_TIER[tier[0]]} price, ¥{tier[1]:,}.' if tier[0] in _ETD_TIER else f'Sunshine 60 adult ¥{tier[1]:,}.'
        return s.strip()

    _etd_today = _td_today
    _etd_data = {d.isoformat(): [_etd_md(d), _etd_note(d), _etd_cells(d)] for d in _td_days}
    _etd_c0 = _etd_data[_etd_today.isoformat()][2]
    _etd_rows = [(_ETD[_etd_keys[i]], _etd_keys[i]) for i in _etd_idx]

    _etd_table = (
        _etd_picker(_td_days[-1])
        + '<div class="tw qk" id="tdtb"><table><thead><tr><th>Observation deck</th><th>Nearest station</th><th id="tdth">Open today</th><th>Adult</th></tr></thead><tbody>'
        + ''.join(f'<tr><td><a href="#{k}">{_etd_e(x["name"])}</a></td><td>{_etd_e(x["near"])}</td>'
                  f'<td>{_etd_e(c[0])}</td>' + ('<td class="xpay">' if '¥' in c[1] else '<td>') + f'{_etd_e(c[1])}</td></tr>'
                  for (x, k), c in zip(_etd_rows, _etd_c0))
        + '</tbody></table></div>'
        + f'<p class="disc">The table shows <span id="tdwhen">today (Japan time, {_etd_md(_etd_today)})</span>. Paid prices are for one adult: '
          'Skytree is the Tembo Deck (350 m), Tokyo Tower the Main Deck, and SHIBUYA SKY the online price for entry before 15:00; Roppongi is the online price. '
          "\"Not stated\" means the official site says neither that it charges nor that it's free.</p>")

    _etd_note0 = f'Today, {_etd_md(_etd_today)} (Japan time): ' + _etd_data[_etd_today.isoformat()][1]

    # 付費的六處
    _etd_st_next = [STR['price'][k] for k in sorted(STR['price']) if _td_iso <= k <= (_td_today + datetime.timedelta(days=30)).isoformat()]
    if _etd_st_next:
        _etd_st_price = (f'Tembo Deck adult ¥{min(_etd_st_next):,} to ¥{max(_etd_st_next):,}' if min(_etd_st_next) != max(_etd_st_next)
                         else f'Tembo Deck adult ¥{_etd_st_next[0]:,}') + ' over the next 30 days; the price depends on the date'
    else:
        _etd_st_price = f'Tembo Deck adult from ¥{STR["from"]["deck"]:,}; the price depends on the date'
    _etd_st_h = _etd_tr('、'.join(STR['hours'][_td_iso])) if STR['hours'].get(_td_iso) else 'Check the official site'

    def _etd_enlink(zh, text):
        u = EN_PAGES.get(zh)
        return f'<a href="{U(u)}">{text}</a>' if u else ''

    _etd_secs = {}
    _etd_l = _etd_enlink('/japan-skytree/', 'Tokyo Skytree tickets guide')
    _etd_secs['skytree'] = _etd_sec('skytree', 'sp/japan-skytree/deck', 'Tokyo Skytree (Oshiage)',
        '<p class="ap">The highest observation deck in Tokyo, on two levels: the Tembo Deck at 350 m, and for an extra charge the Tembo Galleria at 450 m. '
        'The price changes by date, with weekends and long weekends costing more, and <mark>buying online is cheaper than at the counter</mark>.</p>'
        + _etd_memo('Skytree', [
            ('Today', _etd_e(_etd_st_h)),
            ('Last entry', '1 hour before closing'),
            ('Price', _etd_e(_etd_st_price)),
            ('At the counter', f'¥{STR["counter_fee"]} extra per ticket (counter issuing fee)'),
            ('Getting there', 'Directly connected to Oshiage and Tokyo Skytree stations')], STR['_來源']['ticket'], '東京スカイツリー')
        + (f'<p class="ap">For daily prices, the cheaper days and whether to add the Tembo Galleria, see our {_etd_l}, which has a day-by-day table.</p>' if _etd_l else ''))
    _etd_l = _etd_enlink('/japan-tokyo-tower/', 'Tokyo Tower tickets guide')
    _etd_secs['tower'] = _etd_sec('tower', 'sp/japan-tokyo-tower/maindeck', 'Tokyo Tower (Shibakoen)',
        "<p class=\"ap\">The Main Deck at 150 m needs no booking and costs the same online and at the counter; only the Top Deck at 250 m needs a booked slot. "
        'The tower is open until 23:00, the latest of these decks.</p>'
        + _etd_memo('Tokyo Tower', [
            ('Hours', _etd_e(_etd_tr(TTW['hours']))),
            ('Last entry', f'Main Deck {TTW["main_last"]}'),
            ('Price', f'Main Deck adult ¥{TTW["price"]["main"][0]:,}; Top Deck Tour online ¥{TTW["price"]["top_web"][0]:,}'),
            ('Getting there', 'About 5 min from Akabanebashi Station, about 7 min from Kamiyacho Station')], TTW['_來源']['fee'], '東京タワー')
        + (f"<p class=\"ap\">For tonight's lighting and how to book the Top Deck, see our {_etd_l}.</p>" if _etd_l else ''))
    _ets_hours = _etd_tr(SKY['hours'].replace('，最後入場 ', ', last entry '))
    _ets_closed = _etd_tr(SKY['closed'].split('，')[0])
    _etd_l = _etd_enlink('/japan-shibuya-sky/', 'SHIBUYA SKY tickets guide')
    _etd_secs['shibuya'] = _etd_sec('shibuya', 'sp/japan-shibuya-sky/edge', 'SHIBUYA SKY (Shibuya)',
        '<p class="ap">An open-air rooftop observation deck above Shibuya Station. Slots around sunset are the most popular and often sell out early, '
        '<mark>so if you want the sunset, buy ahead</mark>. Tickets for each date go on sale at 0:00 Japan time two weeks before.</p>'
        + _etd_memo('SHIBUYA SKY', [
            ('Hours', _etd_e(_ets_hours)),
            ('Price', f'Online ¥{SKY["price"]["web_day"]:,} for entry before {SKY["price"]["split"]}, ¥{SKY["price"]["web_eve"]:,} after; ¥300 more at the counter'),
            ('Closed', _etd_e(_ets_closed)),
            ('Entrance', '14th floor of Shibuya Scramble Square, directly connected to Shibuya Station')], SKY['_來源']['ticket'], 'SHIBUYA SKY')
        + (f'<p class="ap">For sunset times and which slot to buy, see our {_etd_l}.</p>' if _etd_l else ''))
    _etd_x = _ETD['roppongi']
    _etd_secs['roppongi'] = _etd_sec('roppongi', 'sp/tokyo-observation-decks/roppongi', f'{_etd_x["name"]} ({_etd_x["area"]})',
        f'<p class="ap">{_etd_e(_etd_x["desc"])}</p>'
        + _etd_memo(_etd_x['short'], [
            ('Floor', _etd_e(_etd_x['floor'])),
            ('Hours', (f'{_etd_tr(_rp["hours"])}, last entry {_rp["last"]}' if _rp_known else 'Check the official site')),
            ('Closed', _etd_e(_etd_x['closed'])),
            ('Price', _etd_e(_etd_x['price_detail'])),
            ('Booking', _etd_e(_etd_x['book'])),
            ('Getting there', _etd_e(_etd_x['station']))], _rp['src'], _rp['map']))
    _etd_x = _ETD['sunshine']
    _etd_ss_rows = '; '.join(
        (_etd_m(_td_D(a)) + (f' to {_etd_m(_td_D(b))}' if a != b else '') + f' {_etd_tr(h)}')
        for a, b, h in _ss['hours_table'] if b >= _td_iso)
    _etd_ss_peak = [_td_D(x) for x in _ss['peak'] if x >= _td_iso]
    _etd_secs['sunshine'] = _etd_sec('sunshine', 'sp/tokyo-observation-decks/sunshine', f'{_etd_x["name"]} ({_etd_x["area"]})',
        f'<p class="ap">{_etd_e(_etd_x["desc"])}</p>'
        + _etd_memo(_etd_x['name'], [
            ('Floor', _etd_e(_etd_x['floor'])),
            ('Hours', _etd_e(_etd_ss_rows) + f'; {_etd_x["last_rule"]}'),
            ('Price', _etd_e(_etd_x['price_detail'])),
            ('Peak days', (', '.join(_etd_m(d) for d in _etd_ss_peak) + f' (the official calendar goes up to {_etd_m(_td_D(_ss["peak_until"]))})')
             if _etd_ss_peak else 'Not on the official calendar yet'),
            ('Booking', _etd_e(_etd_x['book'])),
            ('Getting there', _etd_e(_etd_x['station']))], _ss['src'], _ss['map']))
    _etd_x = _ETD['hachitama']
    _etd_hc_cl = [_td_D(x) for x in _hc['closed_dates'] if x >= _td_iso]
    _etd_secs['hachitama'] = _etd_sec('hachitama', 'sp/tokyo-observation-decks/hachitama', f'{_etd_x["name"]} ({_etd_x["area"]})',
        f'<p class="ap">{_etd_e(_etd_x["desc"])}</p>'
        + _etd_memo(_etd_x['short'], [
            ('Floor', _etd_e(_etd_x['floor'])),
            ('Hours', f'{_etd_tr(_hc["hours"])}, last entry {_hc["last"]}'),
            ('Closed', _etd_e(_etd_x['closed'])
             + (('; also closed ' + ', '.join(_etd_md(d) for d in _etd_hc_cl)) if _etd_hc_cl else '')
             + f'; closing days from {_EN_MONTH[_td_D(_hc["closed_known_until"]).month % 12]} on are not announced yet'),
            ('Price', _etd_e(_etd_x['price_detail'])),
            ('Booking', _etd_e(_etd_x['book'])),
            ('Getting there', _etd_e(_etd_x['station']))], _hc['src'], _hc['map'])
        + "<p class=\"disc\">KKday doesn't sell tickets for this one; just buy them on site.</p>")

    def _etd_free_sec(f, cond_label):
        x = _ETD[f['key']]
        ro = x.get('reopen') if f.get('reopen') and _td_iso < f['reopen_check'] else ''
        return _etd_sec(f['key'], 'sp/tokyo-observation-decks/' + f['ill'], f'{x["name"]} ({x["area"]})',
            f'<p class="ap">{_etd_e(x["desc"])}</p>'
            + _etd_memo(x['short'], [
                ('Floor', _etd_e(x.get('floor', ''))),
                ('Hours', _etd_e(x.get('hours', ''))),
                ('Closed', _etd_e(x.get('closed', ''))),
                ('Status', _etd_e(ro or '')),
                (cond_label, _etd_e(x.get('cond', 'Free'))),
                ('Getting there', _etd_e(x['station']))], f['src'], f['map']))

    _etd_free = [f for f in TD['free'] if f['key'] in _ETD]
    _etd_cafe = [f for f in _TDC if f['key'] in _ETD]
    _etd_free_secs = ''.join(_etd_free_sec(f, 'Entry') for f in _etd_free)
    _etd_cafe_secs = ''.join(_etd_free_sec(f, 'To go up') for f in _etd_cafe)

    # KKday：中文各段的商品集中成一個版位
    _etd_kk = []
    for _etd_it in (STR.get('kkday'), TTW.get('kkday'), SKY.get('kkday'), _rp.get('kkday'), _ss.get('kkday')):
        if not _etd_it:
            continue
        _etd_id = str(_etd_it['id'])
        if _etd_id in _ETD_KK:
            _etd_kk.append({'provider': 'kkday', 'id': _etd_id, 'url': f'https://www.kkday.com/en/product/{_etd_id}',
                            'name': _ETD_KK[_etd_id][0], 'area': _ETD_KK[_etd_id][1], 'note': ''})
        else:
            _en_todo.append(f'東京觀景台：KKday 商品 {_etd_id} 沒有英文名稱')
    _etd_ad = adbox_tickets(_etd_kk, 'en_tokyo/observation-decks', 'Tokyo observation deck tickets on KKday',
                            "Another way to book. Check which floor the ticket covers and whether it includes anything else; "
                            "this site hasn't checked KKday's prices, ticket types or cancellation rules.",
                            "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    def _etd_and(xs):
        return '' if not xs else xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]

    _etd_free_named = [f for f in _etd_free if f.get('price_cell', '免費') == '免費']
    _etd_free_unk = [f for f in _etd_free if f.get('price_cell') == '官網沒寫']
    _etd_ss_cheap = 'Sunshine 60 Observatory in Ikebukuro: ¥700 for adults on weekdays (¥900 on weekends and holidays, ¥1,200 on peak days)'
    _etd_faq = [
        ('Which Tokyo observation deck is cheapest?',
         f'Of the paid decks, the cheapest is {_etd_ss_cheap}. Completely free ones, with no ticket needed, include '
         + _etd_and([_ETD[f['key']]['short'] for f in _etd_free[:3]]) + '.'),
        ('Are there free observation decks in Tokyo?',
         'Yes. These say on their official sites that they are free. '
         + ' '.join(f'{_ETD[f["key"]]["short"]}: {_ETD[f["key"]]["hours"]}'
                    + (f' ({_ETD[f["key"]]["reopen"][0].lower() + _ETD[f["key"]]["reopen"][1:]})'
                       if f.get('reopen') and _td_iso < f['reopen_check'] and _ETD[f['key']].get('reopen') else '') + '.'
                    for f in _etd_free_named) + ' '
         + (_etd_and([_ETD[f['key']]['short'] for f in _etd_free_unk])
            + " also publish opening hours, but their official sites don't say whether they're free or paid. " if _etd_free_unk else '')
         + 'Check each official site for the hours.'),
        ('Which of Tokyo Skytree, Tokyo Tower and SHIBUYA SKY should I book ahead?',
         'SHIBUYA SKY slots around sunset often sell out, so book ahead (tickets for each date go on sale at 0:00 Japan time two weeks before). '
         f'You can buy Skytree tickets on site, but it costs ¥{STR["counter_fee"]} more per ticket than online. '
         'The Tokyo Tower Main Deck costs the same online and at the counter and needs no booking.'),
        ('Which observation deck is open latest for the night view?',
         f'Tokyo Tower is open until 23:00 (last Main Deck entry {TTW["main_last"]}); SHIBUYA SKY {_ets_hours}; '
         'Skytree and Roppongi Hills until 22:00. The Fuji TV Spherical Observatory closes at 18:00.'),
        ('Do I need to book Sunshine 60 Observatory?', _ETD['sunshine']['book'] + '.'),
        ('Is the Roppongi Hills observatory cheaper online?',
         f'Yes. {_ETD["roppongi"]["price_detail"]}. {_ETD["roppongi"]["book"]}.'),
        ('What are the hours of the Fuji TV Spherical Observatory?',
         f'{_etd_tr(_hc["hours"])}, last entry {_hc["last"]}. {_ETD["hachitama"]["closed"]}. {_ETD["hachitama"]["price_detail"]}. {_ETD["hachitama"]["book"]}.'),
    ]
    _etd_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _etd_faq]}, ensure_ascii=False)

    _etd_unv = []
    for _etd_x in TD['unverified']:
        if _etd_x in _ETD_UNV:
            _etd_unv.append(_ETD_UNV[_etd_x])
        else:
            _en_todo.append(f'東京觀景台：查不到的「{_etd_x}」沒有英文')

    def _etd_dom(u):
        return u.split('//')[1].split('/')[0]
    _etd_srcs = ([('Tokyo Skytree', STR['_來源']['ticket']), ('Tokyo Tower', TTW['_來源']['fee']), ('SHIBUYA SKY', SKY['_來源']['ticket']),
                  ('Tokyo City View', _rp['src']), ('Sunshine 60 Observatory (prices)', _ss['src']),
                  ('Sunshine 60 Observatory (hours for the year)', _ss['src_hours']), ('Fuji TV Spherical Observatory', _hc['src'])]
                 + [(_ETD[f['key']]['short'], f['src']) for f in _etd_free + _etd_cafe])
    _etd_src_html = ''.join(f'<li>{_etd_e(n)}: <a href="{_etd_e(u)}" target="_blank" rel="nofollow noopener">{_etd_e(_etd_dom(u))}</a> (in Japanese)</li>'
                            for n, u in _etd_srcs)

    # 延伸閱讀：只連有英文版的頁
    _ETD_REL = [('/japan-skytree/', '🗼 Tokyo Skytree tickets', 'Daily prices and the cheaper days'),
                ('/japan-shibuya-sky/', '🌇 SHIBUYA SKY tickets', 'Sunset times and which slot to buy'),
                ('/japan-tokyo-tower/', '🗼 Tokyo Tower tickets', "Tonight's lighting"),
                ('/tokyo/subway-ticket/', '🚇 Tokyo Subway Ticket', 'Roppongi, Oshiage and Shibuya are all on the network'),
                ('/tokyo/observation-decks/tokyo-tower-view/', '🗼 Decks with a view of Tokyo Tower', 'Each with a quote from its official site'),
                ('/tokyo/observation-decks/fuji-view/', '🗻 Decks where you can see Mount Fuji', 'Each with a quote from its official site'),
                ('/tokyo/observation-decks/skytree-view/', '🌃 Decks with a view of Skytree', 'Each with a quote from its official site'),
                ('/kanto/observation-decks/', '🗼 Greater Tokyo observation decks', 'Yokohama, Enoshima, Chiba'),
                ('/kansai/observation-decks/', '🌆 Kansai observation decks', 'Osaka, Kyoto, Kobe'),
                ('/kyushu/observation-decks/', '🗼 Kyushu observation decks', 'Fukuoka, Kitakyushu, Nagasaki, Kumamoto')]

    def _etd_related(skip=()):
        return ''.join(f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{_etd_e(s)}</s></a>'
                       for z, t, s in _ETD_REL if z in EN_PAGES and z not in skip)

    _etd_views = [(z, t) for z, t in (('/tokyo/observation-decks/tokyo-tower-view/', 'Tokyo Tower'), ('/tokyo/observation-decks/fuji-view/', 'Mount Fuji'),
                                      ('/tokyo/observation-decks/skytree-view/', 'Skytree')) if z in EN_PAGES and os.path.exists('tokyo-views.json')]
    _etd_n_all, _etd_n_free = len(_etd_rows), len(_etd_free)
    _etd_paid_secs = ''.join(_etd_secs[k] for k in ('skytree', 'tower', 'shibuya', 'roppongi', 'sunshine', 'hachitama'))

    write('en/tokyo/observation-decks/index.html',
      en_head(f'Tokyo Observation Decks: Hours and Prices for {_etd_n_all} Decks, from Skytree, Tokyo Tower and SHIBUYA SKY to Free Ones',
              f'{_etd_n_all} observation decks in Tokyo: opening hours and adult prices for Skytree, Tokyo Tower, SHIBUYA SKY, Roppongi Hills, Sunshine 60 and the '
              f'Fuji TV sphere, whether to book ahead, plus {_etd_n_free} viewpoints with no ticket ('
              + ', '.join(_ETD[f['key']]['short'] for f in _etd_free[:4]) + ' and more). Pick any date in the next 90 days to see that day\'s hours.',
              '/tokyo/observation-decks/', '<script type="application/ld+json">' + _etd_ld + '</script>' + _ETD_CSS)
      + en_topnav('/tokyo/observation-decks/')
      + '<article class="art">'
      + f'<h1>Tokyo observation decks: opening hours and prices for all {_etd_n_all}</h1>'
      + f'<p class="by">Updated {TD["checked"]} · from each observation deck\'s official site</p>'
      + _etd_ill('sp/tokyo-observation-decks/hero', 'ill hero')
      + '<p class="ap">In Tokyo you\'ll probably want somewhere high for the night view at some point. I\'ve put the observation decks in central Tokyo into one guide: '
        f'6 that need a ticket, {_etd_n_free} with no ticket (a few don\'t say on their official sites whether they\'re free, and I say so)'
        + (f', and {len(_etd_cafe)} where you have to order something to go up' if _etd_cafe else '')
        + '. Opening hours, adult prices, whether to book ahead and the nearest station all come from the official sites.</p>'
      + '<p class="ap">In short: <mark>on a budget, go to the free ones</mark>; the Tokyo Metropolitan Government Building and the one in Asakusa cost nothing. '
        'For the sunset, buy SHIBUYA SKY tickets early, and Skytree is cheaper online than at the counter.</p>'
      + (('<p class="ap">Looking for a view of one landmark in particular? There are separate guides to decks where you can see '
          + ', '.join(f'<a href="{U(EN_PAGES[z])}">{_etd_e(t)}</a>' for z, t in _etd_views)
          + ', each with a quote from the official site.</p>') if _etd_views else '')
      + f'<p class="sticky" id="tdnote">{_etd_e(_etd_note0)}</p>'
      + '<nav class="atoc"><b>In this guide</b><ol>'
        '<li><a href="#all">The overview table (pick a date)</a></li>'
        '<li><a href="#pick">How I\'d choose</a></li>'
        '<li><a href="#paid">Decks that need a ticket</a></li>'
        '<li><a href="#free">Free viewpoints</a></li>'
        + ('<li><a href="#cafe">Ones where you order something to go up</a></li>' if _etd_cafe else '')
        + '<li><a href="#faq">FAQ</a></li></ol></nav>'
      + '<h2 id="all">Start with the overview table</h2>' + _etd_table
      + '<h2 id="pick">How I\'d choose</h2>'
      + '<ul class="pick">'
        '<li><b>If you can only do one paid deck</b>: for the sunset and open air, SHIBUYA SKY; for the highest and farthest view, Skytree; '
        'to look around indoors at your own pace on a weekday evening, Roppongi Hills (open until 22:00, and you can buy on the day if there are spaces).</li>'
        f'<li><b>Not spending money</b>: {_etd_e(_ETD_TOP["pick_free"])}</li>'
        '<li><b>Only have time late at night</b>: Tokyo Tower is open until 23:00 and SHIBUYA SKY until 22:30, the latest two.</li>'
        "<li><b>Mount Fuji for free</b>: the Nerima City Office 20th floor and Tower Hall Funabori both say on their official sites that they're free; "
        "Nerima's site says that around January and around November 21 each year there's a chance of Diamond Fuji at dusk.</li>"
        "<li><b>Shopping in Ginza or Shibuya</b>: the GINZA SIX rooftop is open until 23:00, and SHIBU NIWA looks down on the Shibuya crossing; "
        "both are inside shopping centers, so it's easy to pop up (their official sites don't say whether they're free).</li>"
        '<li><b>On a budget but want a paid deck</b>: Sunshine 60 in Ikebukuro is ¥700 on weekdays, with no booking needed on weekdays.</li>'
        '<li><b>Going at the weekend</b>: for SHIBUYA SKY, Sunshine 60 and Roppongi, buy a time slot online first.</li>'
        '</ul>'
      + '<h2 id="paid">Decks that need a ticket</h2>'
      + '<p class="ap">Hours and prices below are from each official site.</p>'
      + _etd_paid_secs + _etd_ad
      + '<h2 id="free">Free viewpoints</h2>'
      + f'<p class="ap">{_etd_e(_ETD_TOP["free_intro"])}</p>'
      + _etd_free_secs
      + (f'<h2 id="cafe">Ones where you order something to go up</h2><p class="ap">{_etd_e(_ETD_TOP["cafe_intro"])}</p>' + _etd_cafe_secs if _etd_cafe else '')
      + '<div id="faq"></div>' + faq_visible(_etd_faq, 'FAQ')
      + ('<details class="more"><summary>What I couldn\'t find</summary><ul>' + ''.join(f'<li>{_etd_e(x)}</li>' for x in _etd_unv) + '</ul></details>'
         if _etd_unv else '')
      + '<details class="more"><summary>Sources</summary><ul>' + _etd_src_html + '</ul></details>'
      + ('<h2>More guides</h2><div class="cities">' + _etd_related(skip=('/tokyo/observation-decks/',)) + '</div>' if _etd_related() else '')
      + f'<p class="disc">Hours and prices are as given on each observation deck\'s official site; this summary may have gaps. Checked on {TD["checked"]}; '
        "if things change after that, this page may not have caught up. This page is an independent summary of public information and has no connection "
        'with the observation decks listed.</p>'
      + '</article>' + _etd_js(_etd_data, False)
      + en_foot(bool(_etd_ad)))
    pages.append(('/en/tokyo/observation-decks/', 0.6))

    # ---- 看得到東京鐵塔／富士山／晴空塔（tokyo-views.json），時間與票價照 OBS 的東京那幾筆 ----
    if 'TV' in globals() and '_ob_cell' in globals():
        _ETV_PG = {'tower': ('Tokyo Tower', '🗼'), 'fuji': ('Mount Fuji', '🗻'), 'skytree': ('Skytree', '🌃')}
        _ETV_NOTE = {'fuji': "Mount Fuji is about 100 km from central Tokyo, and the air has to be clear to see it. From December to February, when it's cold and "
                             'visibility is good, there are more days it can be seen from the Tokyo Metropolitan Government Building.'}
        # (頁, key) → (方向, 說明)；說明是 tokyo-views.json 的 zh 欄位的英文
        _ETV = {
         ('tower', 'roppongi'): ('', 'The indoor observation deck on the 52nd floor of Roppongi Hills. The official site lists Tokyo Tower among the Tokyo landmarks '
                                     'you can take in at a glance, along with Skytree and Rainbow Bridge.'),
         ('tower', 'ebisu'): ('', 'The free 38th-floor observation lounge, with views of Tokyo Tower and Rainbow Bridge, open until 23:30.'),
         ('tower', 'sunshine'): ('', 'Looking out from 251 m up in Ikebukuro; in the night view, the official site names Tokyo Tower and the Tokyo Metropolitan Government Building.'),
         ('tower', 'funabori'): ('Southwest', 'Look southwest for Tokyo Tower, with Mount Fuji in the same direction.'),
         ('tower', 'carrot'): ('East side', 'The viewing area on the east side looks out on the central Tokyo night view and Tokyo Tower.'),
         ('tower', 'haneda'): ('Terminal 3, 5th floor', 'The observation deck on the 5th floor of Terminal 3 has views of Tokyo Tower and Skytree, '
                                                       'with planes taking off and landing right in front of you.'),
         ('tower', 'tocho'): ('', 'From the 45th floor you can see Skytree and Tokyo Tower, and Mount Fuji on clear days. '
                                  "The quote is from the Tokyo Metropolitan Government's official site for children."),
         ('tower', 'marubiru'): ('Toward Kasumigaseki and Toranomon', 'The free viewing space on the 35th floor of the Marunouchi Building, directly connected to '
                                                                     'Tokyo Station, faces Kasumigaseki and Toranomon, with Tokyo Tower in view.'),
         ('tower', 'toyosu'): ('', 'The lawn on the market roof, with views of Rainbow Bridge and Tokyo Tower. The quote is from a 2019 event notice '
                                   'by the Tokyo Metropolitan Central Wholesale Market.'),
         ('tower', 'azabudai'): ('', 'The 33rd and 34th floors of Mori JP Tower in Azabudai Hills. The 34th-floor café bar and the 33rd-floor restaurant are open '
                                     'to anyone, and Tokyo Tower is right next door.'),
         ('tower', 'stellar'): ('', "The bar on the top floor of a hotel next to Shiba Park, with the tower right in front of you; there's no seat charge at the bar counter."),
         ('tower', 'edition'): ('', "The hotel's 31st-floor lobby bar, close to Tokyo Bay and Tokyo Tower."),
         ('tower', 'fairmont'): ('', 'The terrace of the all-day restaurant on the 35th floor of a waterfront hotel in Hamamatsucho, with a view of Tokyo Tower.'),
         ('tower', 'minatoku'): ('', 'The staff cafeteria on the 11th floor of the Minato City Office, open only on weekday daytimes; anyone can eat here.'),
         ('fuji', 'skytree'): ('', 'The Tembo Deck at 350 m; on clear days you can see Mount Fuji.'),
         ('fuji', 'roppongi'): ('Toward Shibuya and Shinjuku', 'A new coffee stand inside the observatory faces Shibuya and Shinjuku, and on fine days you can see Mount Fuji.'),
         ('fuji', 'tocho'): ('West side', "West is the direction of Mount Fuji; from December to February it's cold with good visibility, so there are more days you can see it."),
         ('fuji', 'bunkyo'): ('', 'From about 105 m up you can see Skytree, the Shinjuku skyscrapers, Mount Fuji and Mount Tsukuba.'),
         ('fuji', 'funabori'): ('Southwest', 'Look southwest for Mount Fuji, with Tokyo Tower in the same direction.'),
         ('fuji', 'nerima'): ('Southwest side', "From 80 m up you can see Mount Fuji and the Shinjuku skyscrapers; the official site shows a photo of Diamond Fuji "
                                                "(the setting sun on Fuji's summit)."),
         ('fuji', 'carrot'): ('West side', 'The viewing area on the west side looks over western Tokyo, and in the right season you can see Mount Fuji.'),
         ('fuji', 'meguro'): ('', 'The observation deck in the rooftop garden, where you see Mount Fuji through red pines.'),
         ('fuji', 'marubiru'): ('', 'The free viewing space on the 35th floor of the Marunouchi Building; on days when the air is clear you can see Mount Fuji.'),
         ('skytree', 'roppongi'): ('', 'The indoor observation deck on the 52nd floor of Roppongi Hills. The official site lists Skytree, Tokyo Tower and Rainbow Bridge '
                                       'among the landmarks you can take in at a glance.'),
         ('skytree', 'tocho'): ('Northeast', 'Northeast is the direction of Skytree.'),
         ('skytree', 'asakusa'): ('East side', 'The 8th-floor terrace across from Kaminarimon in Asakusa, with Skytree and the Asakusa streets together.'),
         ('skytree', 'bunkyo'): ('', 'From about 105 m up you can see Skytree, the Shinjuku skyscrapers, Mount Fuji and Mount Tsukuba.'),
         ('skytree', 'funabori'): ('West', 'Look west for Skytree; to the southwest you can also see Tokyo Tower and Mount Fuji.'),
         ('skytree', 'nerima'): ('East side', 'The windows on the east side face Ikebukuro and Skytree.'),
         ('skytree', 'hokutopia'): ('', 'Windows on three sides take in everything from Asukayama Park below to Skytree, and from the Oji Station side you can see Shinkansen trains.'),
         ('skytree', 'haneda'): ('Terminal 3, 5th floor', 'The observation deck on the 5th floor of Terminal 3 has views of Skytree and Tokyo Tower.'),
        }
        _etv_by = {r['key']: r for r in OBS if r['region'] == '東京'}
        _etv_ill = {'skytree': 'sp/japan-skytree/deck', 'tower': 'sp/japan-tokyo-tower/maindeck', 'shibuya': 'sp/japan-shibuya-sky/edge',
                    'roppongi': 'sp/tokyo-observation-decks/roppongi', 'sunshine': 'sp/tokyo-observation-decks/sunshine',
                    'hachitama': 'sp/tokyo-observation-decks/hachitama'}
        _etv_ill.update({f['key']: 'sp/tokyo-observation-decks/' + f['ill'] for f in _TDX})
        _etv_map = {'skytree': '東京スカイツリー', 'tower': '東京タワー', 'shibuya': 'SHIBUYA SKY', 'roppongi': _rp['map'], 'sunshine': _ss['map'],
                    'hachitama': _hc['map']}
        _etv_map.update({f['key']: f['map'] for f in _TDX})
        _etv_reopen = {f['key']: f for f in _TDX if f.get('reopen') and _td_iso < f['reopen_check']}
        _etv_main = EN_PAGES['/tokyo/observation-decks/']

        def _etv_dl(d):
            # 方向放在句中：第一個字小寫（航廈名稱除外）
            return d if d.startswith('Terminal') else d[:1].lower() + d[1:]

        def _etv_cl(m):
            return 'open 24 hours' if m > 24 * 60 else f'open until {m // 60}:{m % 60:02d}'

        def _etv_cell(r, d):
            h, p = _ob_cell(r, d)
            return [_etd_tr(h), _etd_tr(p)]

        def _etv_note(_etv_recs, d):
            s = _etd_sunset(d)
            shut = [_ETD[r['key']]['name'] for r in _etv_recs if _ob_cell(r, d)[0] in _OB_SHUT]
            if shut:
                s += ', '.join(shut) + (' is' if len(shut) == 1 else ' are') + ' closed this day.'
            return s.strip() or 'Everything on this list keeps its usual hours this day.'

        for _etv_vk, _etv_pg in TV['pages'].items():
            if _etv_vk not in _ETV_PG:
                _en_todo.append(f'東京觀景台：看得到「{_etv_pg["name"]}」那頁沒有英文')
                continue
            _etv_nm, _etv_emo = _ETV_PG[_etv_vk]
            _etv_its = []
            for _etv_it in _etv_pg['items']:
                if _etv_it['key'] not in _etv_by:
                    continue
                if (_etv_vk, _etv_it['key']) not in _ETV or _etv_it['key'] not in _ETD:
                    _en_todo.append(f'東京觀景台：看得到{_etv_pg["name"]}的「{_etv_it["key"]}」沒有英文')
                    continue
                _etv_its.append(_etv_it)
            _etv_free = [it for it in _etv_its if _ob_cell(_etv_by[it['key']], _ob_today)[1] != '官網沒寫' and _etv_by[it['key']]['free']]
            _etv_unk = [it for it in _etv_its if _etv_by[it['key']]['free'] and it not in _etv_free]
            _etv_cafe = [it for it in _etv_its if _etv_by[it['key']].get('cafe')]
            _etv_paid = [it for it in _etv_its if not _etv_by[it['key']]['free'] and it not in _etv_cafe]
            _etv_its = _etv_free + _etv_unk + _etv_cafe + _etv_paid
            _etv_n, _etv_nf = len(_etv_its), len(_etv_free)
            _etv_nmx = lambda xs: _etd_and([_ETD[it['key']]['short'] for it in xs])
            _etv_late = [(it, _ob_late(_etv_by[it['key']])) for it in _etv_its]
            _etv_late = sorted([(it, m) for it, m in _etv_late if (m or 0) >= 21 * 60], key=lambda x: -x[1]) if _etv_vk != 'fuji' else []
            _etv_no = [k for k in _etv_by if k != _etv_pg['self'] and k not in {it['key'] for it in _etv_its} and k in _ETD]
            _etv_dirs = '; '.join(f'{_ETD[it["key"]]["short"]}: {_etv_dl(_ETV[(_etv_vk, it["key"])][0])}' for it in _etv_its if _ETV[(_etv_vk, it['key'])][0])
            _etv_picks = []
            if _etv_free:
                _etv_picks.append(f'<b>Not spending money</b>: {_etd_e(_etv_nmx(_etv_free))} need no ticket'
                              + (f"; {_etd_e(_etv_nmx(_etv_unk))} don't say on their official sites whether they charge" if _etv_unk else '') + '.')
            if _etv_late:
                _etv_picks.append('<b>Going at night</b>: ' + '; '.join(f'{_etd_e(_ETD[it["key"]]["short"])} ({_etv_cl(m)})' for it, m in _etv_late)
                              + ' (closing time on most days over the next 90 days).')
            if _etv_dirs:
                _etv_picks.append(f'<b>Which way to look once you\'re up</b>: {_etd_e(_etv_dirs)}.')
            if _etv_vk == 'fuji':
                _etv_picks.append("<b>Picking a day</b>: winter mornings and clear days after rain give the best chance; pick a date above the table to see each deck's hours that day.")
            _etv_ro = [(k, f) for k, f in _etv_reopen.items() if any(it['key'] == k for it in _etv_its) and _ETD[k].get('reopen')]
            if _etv_ro:
                _etv_picks.append('<b>Note</b>: ' + '; '.join(f'{_etd_e(_ETD[k]["name"])}: {_etd_e(_ETD[k]["reopen"])}' for k, f in _etv_ro) + '.')

            _etv_faq = [(f'Where in Tokyo can you see {_etv_nm} from an observation deck?',
                     f'These {_etv_n} say on their official sites that you can see {_etv_nm}: '
                     + '; '.join(_ETD[it['key']]['short'] + (f' ({_etv_dl(_ETV[(_etv_vk, it["key"])][0])})' if _ETV[(_etv_vk, it['key'])][0] else '') for it in _etv_its) + '.'),
                    (f'Is there a free observation deck with a view of {_etv_nm}?',
                     (f'Yes: {_etv_nmx(_etv_free)} need no ticket. ' if _etv_free else 'All of these need a ticket. ')
                     + (f"{_etv_nmx(_etv_unk)} publish opening hours, but their official sites don't say whether they're free or paid." if _etv_unk else ''))]
            if _etv_late:
                _etv_faq.append((f'Which is open latest for a night view of {_etv_nm}?',
                             '; '.join(f'{_ETD[it["key"]]["short"]}, {_etv_cl(m)}' for it, m in _etv_late)
                             + ' (closing time on most days over the next 90 days; check the official sites).'))
            if _etv_vk == 'fuji' and _etv_vk in _ETV_NOTE:
                _etv_faq.append(('When is Mount Fuji easiest to see from Tokyo?', _ETV_NOTE[_etv_vk]))
            _etv_faq.append(('Why are some observation decks missing?',
                         f'This page only lists places whose official sites say you can see {_etv_nm}. The official sites of '
                         + _etd_and([_ETD[k]['short'] for k in _etv_no])
                         + f" don't say either way. That doesn't mean you can't see {_etv_nm} from them; this page just doesn't speak for their official sites."))
            _etv_faq = [(q, a.strip()) for q, a in _etv_faq]

            _etv_recs = [_etv_by[it['key']] for it in _etv_its]
            _etv_data = {d.isoformat(): [_etd_md(d), _etv_note(_etv_recs, d), [_etv_cell(r, d) for r in _etv_recs]] for d in _ob_days}
            _etv_note0 = f'Today, {_etd_md(_ob_today)} (Japan time): ' + _etv_data[_ob_today.isoformat()][1]

            def _etv_row(it, r):
                h, p = _etv_cell(r, _ob_today)
                x = _ETD[it['key']]
                return (f'<tr><td><a href="#{it["key"]}">{_etd_e(x["name"])}</a><small> ({_etd_e(x["area"])})</small></td>'
                        f'<td>{_etd_e(x["near"])}</td><td>{_etd_e(h)}</td>'
                        + ('<td class="xpay">' if re.fullmatch(r'¥[\d,]+', p) else '<td>') + f'{_etd_e(p)}</td></tr>')
            _etv_tbl = (_etd_picker(_ob_days[-1])
                    + '<div class="tw qk" id="tdtb"><table><thead><tr><th>Observation deck</th><th>Nearest station</th><th id="tdth">Open today</th><th>Adult</th></tr></thead><tbody>'
                    + ''.join(_etv_row(it, _etv_by[it['key']]) for it in _etv_its) + '</tbody></table></div>'
                    + f'<p class="disc">The table shows <span id="tdwhen">today (Japan time, {_etd_md(_ob_today)})</span>. Prices are for one adult'
                    + ("; \"Not stated\" means the official site says neither that it charges nor that it's free" if any(_ob_cell(r, _ob_today)[1] == '官網沒寫' for r in _etv_recs) else '')
                    + '.</p>')

            def _etv_sec(it, r):
                x = _ETD[it['key']]
                h, p = _etv_cell(r, _ob_today)
                ro = x.get('reopen') if it['key'] in _etv_reopen else ''
                d_, txt = _ETV[(_etv_vk, it['key'])]
                return (f'<section class="spot" id="{it["key"]}">' + _etd_ill(_etv_ill.get(it['key'], '')) + '<div>'
                        f'<h3>{_etd_e(x["name"])} ({_etd_e(x["area"])})</h3>'
                        f'<p class="ap">{_etd_e(txt)}</p>'
                        f'<blockquote class="tvq" lang="ja" cite="{_etd_e(it["src"])}">{_etd_e(it["ja"])}</blockquote>'
                        + _etd_memo(x['short'], [
                            ('Direction', _etd_e(d_)),
                            ('Today', _etd_e(h)),
                            ('Status', _etd_e(ro or '')),
                            ('Adult', _etd_e(p)),
                            ('Condition', _etd_e(x.get('cond', '')) if r.get('cafe') else ''),
                            ('Getting there', _etd_e(x['near']))], it['src'], _etv_map.get(it['key']) or r['name'])
                        + f'<p class="ap">Hours, closing days and tickets: see the <a href="{U(_etv_main)}#{it["key"]}">{_etd_e(x["name"])} section</a> '
                          'of our Tokyo observation decks guide.</p>'
                        + '</div></section>')

            _etv_path = f'/tokyo/observation-decks/{_etv_pg["slug"]}/'
            if _etv_path not in EN_PAGES:
                continue
            _etv_hero = _etd_ill(_etv_pg['ill'], 'ill hero').replace('ob-', 'obh-')
            _etv_others = [(f'/tokyo/observation-decks/{p2["slug"]}/', f'{_ETV_PG[k2][1]} Tokyo decks with a view of {_ETV_PG[k2][0]}',
                        f'{len(p2["items"])} places, each quoting its official site')
                       for k2, p2 in TV['pages'].items() if k2 != _etv_vk and k2 in _ETV_PG and f'/tokyo/observation-decks/{p2["slug"]}/' in EN_PAGES]
            _etv_others.append(('/tokyo/observation-decks/', '🌃 Tokyo observation decks guide', 'Hours and tickets for every deck'))
            _etv_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                              'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _etv_faq]},
                             ensure_ascii=False)
            write('en' + _etv_path + 'index.html',
              en_head(f'Tokyo Observation Decks with a View of {_etv_nm}: {_etv_n} Places ({_etv_nf} Free), Directions, Hours and Official Quotes',
                      f'Where can you see {_etv_nm} in Tokyo? The {_etv_n} observation decks whose official sites say so ('
                      + ', '.join(_ETD[it['key']]['short'] for it in _etv_its[:5])
                      + f' and more), {_etv_nf} with no ticket; each with the official wording, which way to look, opening hours and access, '
                        'and a date picker for the next 90 days.',
                      _etv_path, '<script type="application/ld+json">' + _etv_ld + '</script>' + _ETD_CSS)
              + en_topnav(_etv_path)
              + '<article class="art">'
              + f'<h1>Where can you see {_etd_e(_etv_nm)} in Tokyo? {_etv_n} observation decks, {_etv_nf} free</h1>'
              + f'<p class="by">Updated {TV["checked"]} · every entry quotes its official site</p>'
              + _etv_hero
              + f'<p class="ap">Tokyo has lots of observation decks, but not every one has a view of {_etd_e(_etv_nm)}. I went through the official site of every place in our '
                f'<a href="{U(_etv_main)}">Tokyo observation decks guide</a> and kept only the {_etv_n} whose own sites say you can see {_etd_e(_etv_nm)}, '
                'each with that line quoted from the official site (in Japanese, with an English summary).'
                + (f' <mark>{_etv_nf} of them need no ticket</mark>.' if _etv_nf else '') + '</p>'
              + (f'<p class="ap">{_etd_e(_ETV_NOTE[_etv_vk])}</p>' if _etv_vk in _ETV_NOTE else '')
              + f'<p class="sticky" id="tdnote">{_etd_e(_etv_note0)}</p>'
              + '<h2 id="all">The overview table (pick a date)</h2>' + _etv_tbl
              + '<h2 id="pick">How I\'d choose</h2><ul class="pick">' + ''.join(f'<li>{p}</li>' for p in _etv_picks) + '</ul>'
              + f'<h2 id="list">{_etv_n} observation decks with a view of {_etd_e(_etv_nm)}</h2>'
              + ('<h3 class="tvh">No ticket needed</h3>' if _etv_free else '') + ''.join(_etv_sec(it, _etv_by[it['key']]) for it in _etv_free)
              + ("<h3 class=\"tvh\">Official site doesn't say if it's free</h3>" if _etv_unk else '') + ''.join(_etv_sec(it, _etv_by[it['key']]) for it in _etv_unk)
              + ('<h3 class="tvh">You order something to go up</h3>' if _etv_cafe else '') + ''.join(_etv_sec(it, _etv_by[it['key']]) for it in _etv_cafe)
              + ('<h3 class="tvh">Ticket needed</h3>' if _etv_paid else '') + ''.join(_etv_sec(it, _etv_by[it['key']]) for it in _etv_paid)
              + "<h2 id=\"unknown\">Official site doesn't say</h2>"
              + f'<p class="ap">These places are in our Tokyo observation decks guide, but their official sites don\'t say whether you can see {_etd_e(_etv_nm)}, '
                "so they aren't listed above. That doesn't mean you can't; if you've been, trust what you saw.</p>"
              + '<ul class="obl">' + ''.join(f'<li><a href="{U(_etv_main)}#{k}">{_etd_e(_ETD[k]["name"])}</a></li>' for k in _etv_no) + '</ul>'
              + '<div id="faq"></div>' + faq_visible(_etv_faq, 'FAQ')
              + '<details class="more"><summary>Sources</summary><ul>'
              + ''.join(f'<li>{_etd_e(_ETD[it["key"]]["name"])}: <a href="{_etd_e(it["src"])}" target="_blank" rel="nofollow noopener">{_etd_e(_etd_dom(it["src"]))}</a> (in Japanese)</li>'
                        for it in _etv_its) + '</ul></details>'
              + '<h2>More guides</h2><div class="cities">'
              + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{t}</b><s>{_etd_e(s)}</s></a>' for u, t, s in _etv_others) + '</div>'
              + '<p class="disc">Hours and prices are as given on each official site; this summary may have gaps, and if things change, this page may not have caught up. '
                'This page is an independent summary of public information and has no connection with the places listed.</p>'
              + '</article>' + _etd_js(_etv_data, True)
              + en_foot())
            pages.append(('/en' + _etv_path, 0.6))
    for _etd_k, _etd_v in _etd_keep.items():
        globals()[_etd_k] = _etd_v
