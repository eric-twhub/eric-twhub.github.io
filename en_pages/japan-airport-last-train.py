# page: /japan-airport-last-train/ | Last trains from seven Japanese airports | Trains and getting around
# 機場末班車英文版。資料同 lasttrain.json；末班發車、巴士班次與抵達時刻、車資、查證日期都直接讀 json，
# 中文說明文字在這個檔翻成英文（_ELT_AP 以機場代碼對應、_ELT_R／_ELT_B 以中文路線名對應、_ELT_PEND 以中文 what 對應）。
# _ELT_OF 是翻譯當時 lasttrain.json（不含 _ 開頭、checked、各機場的 transfer 與 stay.link）的雜湊。
# 英文頁不放 Klook 叫車、中文圖卡、台灣航班的說法與台灣向的互連（住宿頁、機票頁）。
# 待查清單裡「還沒開始查」的四項 12/1 已從 lasttrain.json 刪掉（頁面上都查完了）；_ELT_PEND_SKIP 留著防呆。
# 中文頁說京成高砂「還在千葉縣」，京成高砂其實在東京都葛飾區，英文頁不寫它在哪裡。
if 'LT' in globals():
    _ELT_OF = '06544608'
    _elt_src = {k: v for k, v in LT.items() if not k.startswith('_') and k not in ('checked', 'airports')}
    _elt_src['airports'] = [{k: v for k, v in a.items() if k != 'transfer'} for a in LT['airports']]
    for _a in _elt_src['airports']:
        if _a.get('stay'):
            _a['stay'] = {k: v for k, v in _a['stay'].items() if k != 'link'}
    _elt_h = hashlib.sha1(json.dumps(_elt_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _elt_h != _ELT_OF:
        _en_todo.append(f'機場末班車：lasttrain.json 改過（新雜湊 {_elt_h}），對照 en_pages/japan-airport-last-train.py 更新英文後改 _ELT_OF')

    _ELT_INTRO = ("With a late-arriving flight, the problem isn't the landing time, it's the last train. Most people remember that airport trains run late, "
                  'but two things actually strand people: the last train often only goes part of the way, and the cheaper line usually stops earlier than '
                  'the expensive one. This page pulls out, for each airport, the last train that goes straight into the city.')
    _ELT_STEPS = [
        "Start with your flight's scheduled landing time.",
        ('Add immigration and baggage. Visitors go through the foreign-passport line, and allowing 40 to 60 minutes is safer '
         '(a rule of thumb, not an official figure).'),
        'Then add the walk from the terminal to the station, 5 to 10 minutes at most airports.',
        "If the time you get is later than the 'last direct train into the city' in the table, look at buses or staying at the airport instead.",
    ]
    _ELT_RULE_NOTE = ('Times in the tables are departure times. A 30-minute flight delay can upset everything, so check this page before you book '
                      'a late-night arrival.')

    _ELT_AP = {
     'HND': {
      'name': 'Haneda Airport',
      'station': 'Haneda Airport Terminal 3 station (the international terminal)',
      'verdict': ('Haneda has the latest last trains of any airport in Japan: trains run past midnight, and if you miss them there are still four '
                  "late-night buses to Shinjuku and Ikebukuro. You're very unlikely to get stuck here after a late landing."),
      'bus_other': ("The official route list has five more late-night and early-morning routes, but the website doesn't give their times or fares: ",
                    ['Futako-Tamagawa, Shibuya, Roppongi', 'Shimbashi, Shinagawa, Oimachi', 'Minato Mirai, Sakuragicho, Yokohama Station (YCAT)',
                     'Kawasaki, Kamata, Otorii', 'Ichinoe, Kasai, Toyocho, Toyosu, Odaiba, Ariake'], 'Tokyo Bus Association'),
      'taxi': ("Taxis from Haneda to Tokyo and Kanagawa use fixed fares (except some areas), but the airport's official page doesn't give the amounts "
               'and only says to ask the taxi companies. Expressway tolls and the late-night surcharge are extra.', 'Haneda Airport Terminal official site: taxis'),
      'stay': 'If you really can\'t make it, Haneda Terminal 3 has a hotel connected directly to the terminal.',
     },
     'NRT': {
      'name': 'Narita Airport',
      'station': 'Airport Terminal 2 station (serves Terminals 2 and 3)',
      'verdict': ('Narita is a different story from Haneda. The last train here that goes straight into the city is the 23:03 Skyliner, ¥2,470; '
                  "the cheaper trains stop earlier, and on weekend and holiday evenings there's no train at all that goes straight to Ueno without "
                  "the extra charge. If you land after 22:00, work out how you'll get into town before you fly."),
      'fares_ref': ('For comparison, fares on the Keisei Main Line Rapid Limited Express and Limited Express (the cheapest route, via Ichikawa and Funabashi):',
                    'Keisei: Rapid Limited Express and Limited Express fares to main stations'),
     },
     'KIX': {
      'name': 'Kansai Airport',
      'station': ('Kansai Airport station (connected directly to Terminal 1 and the Aeroplaza; Terminal 2 has no station, so you first take a free '
                  'shuttle bus of about 7 minutes)'),
      'verdict': ("Kansai's last trains are more forgiving than Narita's: the Nankai Airport Express leaves at 23:55 and runs all the way to Namba, "
                  "arriving at 0:39. But there are three traps: JR's last train at 23:43 only goes to Hineno, the Rapi:t limited express stops almost "
                  'an hour before the Airport Express, and if you land at Terminal 2 (with Peach, for example) you have the shuttle bus to get through first.'),
      'shuttle': ('Check this first: from Terminal 2 you need the shuttle bus',
                  ('Kansai Airport station connects directly to Terminal 1 and the Aeroplaza. Terminal 2, used by Peach and other low-cost carriers, has no '
                   'station, so you first take a free shuttle bus, which the official site says takes about 7 minutes. If you land at Terminal 2, take '
                   'that off the time you have.'),
                  ['23:00 hour: every 5 minutes in the first half, then :32, :39, :47', '0:00 hour: :07, :42', '1:00 hour: no buses',
                   '2:00 hour: :27', '3:00 hour: :32', '4:00 hour: :07, :57'],
                  ('To catch the last Nankai train at 23:55, the latest shuttle you can take is the 23:39. The 23:47 reaches Terminal 1 at about 23:54, '
                   'leaving one minute, so in practice you would miss it.'),
                  'as of 2025-08-25', 'Kansai International Airport: Terminal 2 shuttle bus timetable'),
     },
     'FUK': {
      'name': 'Fukuoka Airport',
      'station': ('Fukuoka Airport station (K13) is at the domestic terminal. International flights use the international terminal, on the other side '
                  'of the runway, which has no station'),
      'verdict': ("Fukuoka's subway reaches Hakata two stops from the airport, the closest to the city of any major airport in Japan. But the "
                  'international terminal has no station, and what really decides whether you get into town is the last shuttle bus at 23:21, more '
                  "than an hour before the last subway. The only option that doesn't need the shuttle, the Nishitetsu bus straight to Hakata, stops at 21:00."),
      'notes': [('Why almost no flights land in Fukuoka late at night',
                 ("Fukuoka Airport's operating rules say that although the airport operates 24 hours, scheduled flights are set between 7:00 and 21:55, "
                  "and take-offs and landings are in principle between 7:00 and 22:00. Flights can't be scheduled late at night, so the risk here isn't a "
                  "late-night schedule, it's delays. A flight due at 21:30 that's an hour late runs straight into the last shuttle bus at 23:21."),
                 'Fukuoka Airport operating rules (last revised 2024-04-01)')],
      'shuttle': ('Check this first: the international terminal has no station',
                  ('The subway station is on the domestic terminal side. From the international terminal you take a free shuttle bus, which the '
                   'official access map says takes 10 minutes. If you land at the international terminal, first take off the time to find the stop '
                   'and wait, plus those 10 minutes.'),
                  ['21:00 hour: :08, :17, :26, :35, :44, :53', '22:00 hour: :07, :22, :37, :52', '23:00 hour: :07, :21'],
                  ('The last shuttle bus is at 23:21. The last subway is 0:35 on weekdays and 0:00 on weekends and holidays, both more than an hour '
                   "later. So in Fukuoka it's the shuttle, not the train, that strands you. After 23:21, the only way out of the international terminal "
                   'is a taxi.'),
                  'official timetable page', 'Fukuoka Airport: domestic-international shuttle bus timetable (in Chinese)'),
     },
     'NGO': {
      'name': 'Chubu Centrair Airport',
      'station': ('Chubu International Airport station (TA24) is in the Access Plaza next to Terminal 1. Terminal 2 has no station'),
      'verdict': ("Meitetsu's last train leaves at 23:31 and reaches Meitetsu Nagoya at 0:06, which isn't tight in itself. The problem, as at Kansai and "
                  "Fukuoka, is the terminal: Terminal 2's free connecting bus to Terminal 1 stops at 21:45, 1 hour 46 minutes before the last Meitetsu "
                  "train. The official site says you can walk between the two (10 minutes), but doesn't say when that walkway closes."),
      'notes': [('Terminal 2 closes at 23:00; the Terminal 1 side is open 24 hours',
                 ('The official FAQ is clear: at Terminal 1, the 1st-floor Welcome Garden, the 2nd-floor arrivals lobby and the Access Plaza are open '
                  '24 hours, and other areas close at night. At Terminal 2, the 2nd-floor departures lobby is open 7:00 to 23:00 and the 1st-floor '
                  'arrivals lobby 9:00 to 23:00. So if you really have to wait at the airport until morning, the Terminal 1 side is where you can '
                  'stay, and to get there you need the connecting bus that stops at 21:45, or the walkway.'),
                 'Chubu Centrair FAQ: terminal opening hours')],
      'shuttle': ('Check this first: Terminal 2 has no station',
                  ('The official list of international airlines at Terminal 2 includes Spring Airlines, Cebu Pacific, Jeju Air and HK Express, so if you '
                   'fly in with one of them you land at the terminal without a station. A free connecting bus runs between the two terminals about '
                   'every 15 minutes; the official site also says you can walk it in 10 minutes (through FLIGHT OF DREAMS, then a moving walkway of '
                   'about 9 minutes).'),
                  ['Terminal 2 → Terminal 1: every hour at :00, :15, :30, :45', 'Last bus 21:45', 'The last bus from Terminal 1 to Terminal 2 is at 21:35'],
                  ('The connecting bus stops at 21:45, 1 hour 46 minutes before the last Meitetsu train at 23:31. The official site says you can walk, '
                   "but doesn't give the walkway's opening hours. Whether you can still walk across after 21:45 has no official answer, so don't count "
                   'on walking as a sure backup.'),
                  'official timetable page', 'Chubu Centrair: connecting bus timetable'),
     },
     'CTS': {
      'name': 'New Chitose Airport',
      'station': ('JR New Chitose Airport station is on basement level 1 of the domestic terminal. From the international terminal you walk there '
                  'through the connecting facility, with no shuttle bus, unlike Kansai, Fukuoka and Chubu'),
      'verdict': ('Of the seven airports, New Chitose is the only one where you can walk from the international terminal to the station without '
                  'waiting for a shuttle bus. The last train is the 23:21 special rapid, and JR Hokkaido says it is there for late-arriving flights. '
                  'But the same page has a line to remember: this train leaves on time whether or not flights are delayed.'),
      'notes': [("Officially: this train won't wait for you",
                 ('On its Rapid Airport page, JR Hokkaido says the 23:21 special rapid from New Chitose Airport to Teine can be used by passengers on '
                  'late-arriving flights, and right below adds that it leaves on time regardless of flight delays. Of the seven airports, only this '
                  "one says it so plainly. The train before it is at 22:53, 28 minutes earlier; miss the last one and you're left with buses or taxis."),
                 'JR Hokkaido Rapid Airport official page')],
      'shuttle': ('No shuttle bus needed here',
                  ('JR New Chitose Airport station is on basement level 1 of the domestic terminal. The international and domestic terminals are joined '
                   "by a connecting facility with moving walkways, so you walk there. Unlike Kansai, Fukuoka and Chubu, there's no shuttle bus to wait "
                   'for, and no last bus to miss.'),
                  None,
                  ("But the official site doesn't say how many minutes the walk takes, or when the connecting facility is open. Neither has an official "
                   "answer yet; they're the only gap for New Chitose."),
                  'as of 2026-09-17', 'New Chitose Airport: connecting facility'),
     },
     'OKA': {
      'name': 'Naha Airport',
      'station': ("The Yui Rail monorail's Naha Airport station connects to the domestic terminal. After an international arrival you walk to the "
                  'domestic side, along indoor passages, with no shuttle bus to wait for'),
      'verdict': ('The simplest of the seven: the last train at 23:30 goes to the end of the line, calling at Kenchomae, Makishi and Shuri, with no '
                  'stopping short; evening times are identical on weekdays and holidays, every 15 minutes; and the official fares are clear, ¥290 and '
                  "13 minutes to Kenchomae. The one thing to note is that 23:30 isn't actually that late."),
      'shuttle': ('After an international arrival, walk to the domestic side',
                  ("The last step of the official international arrival guide says plainly that if you're taking a bus, a rental car or the Yui Rail, "
                   "you should go to the domestic area. So the monorail station isn't in the building you land in, but you walk there along indoor "
                   'passages without waiting for a shuttle bus, the same as at New Chitose.'),
                  None,
                  ("The official site doesn't say how many minutes the walk takes. Taxis don't need the walk: there's a taxi stand right outside the "
                   '1st floor of the international arrivals hall.'),
                  'official page', 'Naha Airport: international arrival procedure'),
      'fares_ref': ("Fares and standard journey times from Naha Airport station (children's fares in brackets):", 'Yui Rail: Naha Airport station fares'),
     },
    }
    _ELT_STN = {
     '日暮里': 'Nippori', '京成上野': 'Keisei Ueno', '押上': 'Oshiage', '品川': 'Shinagawa',
     '赤嶺': 'Akamine', '縣廳前': 'Kenchomae', '牧志': 'Makishi', 'おもろまち': 'Omoromachi', '首里': 'Shuri',
     '新宿駅西口': 'Shinjuku Station West Exit', 'バスタ新宿': 'Busta Shinjuku', '東新宿駅': 'Higashi-Shinjuku Station',
     '池袋駅東口': 'Ikebukuro Station East Exit',
     '阪急三番街（大阪駅前）': 'Hankyu Sanbangai (Osaka Station)', 'ハービス大阪（大阪駅前）': 'Herbis Osaka (Osaka Station)',
     '到站': 'To', '普通運賃': 'Regular fare', '標準時間': 'Standard time',
    }
    # 中文路線名 → 英文欄位。沒寫的欄位就是 json 那一欄是空的或只有時刻。
    _ELT_R = {
     '京急空港線（往品川方向）': dict(
        name='Keikyu Airport Line (toward Shinagawa)', to='Shinagawa',
        cut_note=('The 0:08 goes straight to Shinagawa and is the last Keikyu train that gets you into the city. What to watch is that the last '
                  'through trains onto the Toei Asakusa Line (Shimbashi, Nihonbashi, Asakusa) are earlier: 23:09 on weekdays (to Imba Nihon-idai) and '
                  "23:24 on weekends and holidays (to Keisei Takasago); on weekends and holidays the 23:37 only goes to Sengakuji and doesn't reach "
                  'Shimbashi. After that, trains toward the city only go to Shinagawa, where you change to the JR Yamanote Line.'),
        last_any='weekdays 0:13 (to Keikyu Kamata)',
        last_any_note=("It only goes to Keikyu Kamata and doesn't reach the city. There's no such train on weekends and holidays, when the last train "
                       'is the 0:08 to Shinagawa.'),
        revision='revised 2026-11-21', src_name='Keikyu: Haneda Airport Terminal 3 station timetable (weekdays)', src2_name='Same (holidays)'),
     '東京單軌電車（區間快速・往浜松町）': dict(
        name='Tokyo Monorail (区間快速 rapid service, toward Hamamatsucho)', to='Monorail Hamamatsucho',
        cut_note=('The last train goes straight to Hamamatsucho, with no stopping short. It leaves Terminal 2 at 0:05 and Terminal 1 at 0:06, '
                  'and reaches Tennozu Isle at 0:21.'),
        src_name='Tokyo Monorail: Haneda Airport Terminal 3 station timetable (toward Hamamatsucho)'),
     '京成 Skyliner（往日暮里・京成上野）': dict(
        name='Keisei Skyliner (to Nippori and Keisei Ueno)', to='Keisei Ueno', arr='Nippori 23:43 / Keisei Ueno 23:48',
        fare_note='Fare plus Liner ticket. The official site says Nippori to Airport Terminal 2 takes 36 minutes at the fastest.',
        cut_note=('This is the last train from Narita Airport that goes straight into the city. From Terminal 1 (Narita Airport station) it '
                  'leaves at 23:00, and it calls at Shin-Kamagaya at 23:22 and Aoto at 23:33 (23:34 on weekends and holidays).'),
        revision='revised 2026-11-21', src_name='Keisei: Airport Terminal 2 station timetable (weekdays)', src2_name='Keisei: Skyliner timetable'),
     'Access 特急（成田 Sky Access 線，不用加價）': dict(
        name='Access Express (Narita Sky Access Line, no extra charge)', to='Keisei Takasago',
        cut='weekdays 22:07 (to Keisei Ueno) / weekends and holidays 20:38 (to Nishi-magome)',
        cut_note=("This is the easiest one to get wrong. The last train, at 23:11, only goes to Keisei Takasago and doesn't reach central Tokyo. "
                  "On weekdays the last Access Express straight to Ueno is the 22:07; on weekends and holidays it's earlier still. After the 20:38 to "
                  "Nishi-magome (running through onto the Toei Asakusa Line to Nihonbashi and Shimbashi), there's no train in the evening that goes "
                  'straight into the city without the extra charge.'),
        revision='revised 2026-11-21', src_name='Keisei: Airport Terminal 2 station timetable (weekends and holidays)'),
     '南海 空港急行（往難波，不用加價）': dict(
        name='Nankai Airport Express (to Namba, no extra charge)', to='Namba', arr='Tengachaya 0:34 / Shin-Imamiya 0:36 / Namba 0:39',
        cut_note=('The last train from Kansai Airport, and the latest one straight into the city. The last train itself goes to Namba, with no '
                  'stopping short, unlike Narita and Haneda. The same on weekdays, weekends and holidays.'),
        revision='as of 2024-12-21', src_name='Nankai: Kansai Airport station timetable (weekdays)', src2_name='Same (weekends and holidays)'),
     '南海 特急 Rapi:t（往難波，要另買特急券）': dict(
        name='Nankai limited express Rapi:t (to Namba, limited express ticket needed)', to='Namba',
        arr='weekdays Namba 23:34 / weekends and holidays Namba 23:30',
        fare_note=('Limited express charge extra: ¥700 for a regular seat for adults (¥300 more if bought on board), ¥910 for a Super Seat; the fare '
                   "is extra too and isn't on the same official page. The Kanku Tokuwari Rapi:t ticket (関空トク割 ラピートきっぷ) is ¥1,560 for a "
                   'regular seat and ¥1,740 for a Super Seat, fare included.'),
        cut='weekdays 23:00 / weekends and holidays 22:55',
        cut_note=('Rapi:t stops almost an hour before the Airport Express. Its selling point is speed, 34 minutes from Kansai Airport to Namba against '
                  '44 on the Airport Express. But after this time, late arrivals only have the Airport Express, which costs nothing extra. On '
                  'weekends and holidays the last Rapi:t is 5 minutes earlier than on weekdays.'),
        revision='as of 2024-12-21', src_name='Nankai: Kansai Airport station timetable (weekdays)', src2_name='Nankai: Rapi:t limited express charges'),
     'JR 關空快速（往天王寺・大阪）': dict(
        name='JR Kansai Airport Rapid (to Tennoji and Osaka)', to='Hineno',
        arr='the 23:09: Tennoji 23:57 / Shin-Imamiya 0:00 / Osaka 0:15 / Kyobashi 0:22',
        cut_note=('JR has the deepest trap. The last train at 23:43 and the one before it at 23:24 are both local trains, and both only go to Hineno, '
                  'where the airport line meets the Hanwa Line, still a long way from central Osaka. The last train that gets into the city is the 23:09 '
                  'Kansai Airport Rapid, which waits 5 minutes at Hineno to couple with a train from Wakayama. The same on weekdays, weekends and holidays.'),
        revision='revised 2026-03-14', src_name='JR West: Kansai Airport station timetable'),
     'JR 特急 HARUKA（往京都）': dict(
        name='JR limited express Haruka (to Kyoto)', to='Kyoto',
        cut_note=("The last one is Haruka 60. It's the last train straight from the airport to Kyoto; after it you have to go into Osaka first and change."),
        revision='revised 2026-03-14', src_name='JR West: Kansai Airport station timetable'),
     '福岡市地下鐵 空港線（往博多・天神・姪浜方向）': dict(
        name='Fukuoka City Subway Airport Line (toward Hakata, Tenjin and Meinohama)', to='weekdays Meinohama / weekends and holidays Chikuzen-Maebaru',
        cut='weekdays 0:35 / weekends and holidays 0:00',
        cut_note=("This line has no 'last train stops short' problem. Every train passes Hakata (the second stop from the airport) and Tenjin; the "
                  'only difference is whether it ends at Meinohama or Chikuzen-Maebaru. What to watch is the 35-minute gap: the last train is 0:35 on '
                  "weekdays but 0:00 on weekends and holidays. In Fukuoka, though, you'll rarely need either time, because the last shuttle bus at "
                  '23:21 stops you first.'),
        revision='revised 2026-04-01', src_name='Fukuoka City Subway: Fukuoka Airport station timetable',
        src2_name='Same, official PDF timetable (weekdays / weekends and holidays)'),
     '名鐵 空港線 特急（全車一般車，往名鐵岐阜）': dict(
        name='Meitetsu Airport Line limited express (all regular cars, to Meitetsu Gifu)', to='Meitetsu Gifu',
        arr='Otagawa 23:49 / Jingu-mae 23:58 / Kanayama 0:01 / Meitetsu Nagoya 0:06',
        cut_note=("The last train goes straight through, stopping at Kanayama and Meitetsu Nagoya, and it's a limited express with all regular cars, "
                  'so no special ticket is needed. Watch out for a few trains in the 21:00 hour that only go to Otagawa (in Tokai City, not Nagoya); '
                  "if you see Otagawa, don't get on."),
        revision='as of 2026-09-23', src_name='Meitetsu: Chubu International Airport station timetable'),
     '名鐵 μ-SKY（全車特別車，往名鐵名古屋）': dict(
        name='Meitetsu μ-SKY (all special cars, to Meitetsu Nagoya)', to='Meitetsu Nagoya',
        arr='Jingu-mae 22:28 / Kanayama 22:31 / Meitetsu Nagoya 22:36',
        fare_note=('Every μ-SKY car is a special car, so you buy a μ ticket on top of the fare; the last train at 23:31, a limited express with all '
                   "regular cars, needs only the fare. The official site doesn't give the two amounts on the same page."),
        cut_note=('This is the worst deal on the page: μ-SKY stops 84 minutes before the last train but is only 6 minutes faster. The 22:07 reaches '
                  'Meitetsu Nagoya at 22:36 (29 minutes), and the last limited express at 23:31 arrives at 0:06 (35 minutes). The extra charge buys a '
                  'guaranteed seat, not time, and the last train costs nothing extra.'),
        revision='as of 2026-09-23', src_name='Meitetsu: Chubu International Airport station timetable'),
     'JR 千歲線 特別快速 Airport（往手稻，經札幌）': dict(
        name='JR Chitose Line special rapid Airport (to Teine, via Sapporo)', to='Teine',
        cut_note=("The last train goes straight through, via Sapporo to Teine. JR Hokkaido says New Chitose Airport to Sapporo takes about 30 minutes "
                  'without changing. Evening trains are the same on weekdays, weekends and holidays: 22:05, 22:17, 22:36, 22:53, then this 23:21.'),
        revision='timetables for 2026-09-23 and 09-24 compared train by train; evenings are the same',
        src_name='JR Hokkaido: New Chitose Airport station departures', src2_name='New Chitose Airport: JR access guide'),
     '沖繩都市單軌電車 ゆいレール（往 てだこ浦西）': dict(
        name='Okinawa Urban Monorail, Yui Rail (to Tedako-Uranishi)', to='Tedako-Uranishi',
        arr='Kenchomae 23:42 / Makishi 23:46 / Shuri 23:57',
        fare_note=('¥290 is the regular fare to Kenchomae (¥150 for children). This is the only one of the seven where the official site lists the '
                   'fare and standard time to every station at once.'),
        cut_note=('The last train goes to the end of the line, calling at Kenchomae, Makishi and Shuri, with no stopping short. Evening trains run '
                  'every 15 minutes, 23:00, 23:15, 23:30, the same on weekdays and holidays. The only issue is that 23:30 is early among the seven '
                  'airports: Haneda 0:10, Kansai 23:55 and Chubu 23:31 are all later.'),
        revision='weekdays revised 2025-09-01 / holidays revised 2026-09-06',
        src_name='Yui Rail weekday timetable (official PDF)', src2_name='Same, holiday timetable'),
    }
    _ELT_B = {
     '深夜早朝アクセスバス 羽田空港 → 新宿・池袋（東京空港交通）': dict(
        name='Late-night access bus, Haneda Airport → Shinjuku and Ikebukuro (Airport Transport Service)',
        runs_note=('These are departures from Terminal 3, four in all. The first bus also leaves Terminal 2 at 0:05 and Terminal 1 at 0:10, in a '
                   'different order from the other three.'),
        stop='Terminal 3, 1st floor, stop 3', src_name='Airport Transport Service: Haneda late-night and early-morning access bus'),
     '深夜早朝アクセスバス 羽田空港 → 東京駅・銀座・秋葉原・淺草（京急巴士）': dict(
        name='Late-night access bus, Haneda Airport → Tokyo Station, Ginza, Akihabara and Asakusa (Keikyu Bus)',
        runs_note=("The route exists (it's on the Tokyo Bus Association's official route list), but the late-night times are only in a PDF, not on "
                   'the web page.'),
        src_name='Keikyu Bus: Haneda Airport to Tokyo Station',
        src2_name='Tokyo Bus Association: Haneda late-night and early-morning access bus routes'),
     'Airport Bus 東京・成田（成田空港 → 東京駅・銀座）': dict(
        name='Airport Bus Tokyo-Narita (Narita Airport → Tokyo Station and Ginza)',
        runs_note="The official site only offers a PDF timetable; the late-night times aren't on the web page.",
        fare_note='¥1,500 one way at normal times; early-morning and late-night buses cost double, ¥3,000 (¥1,500 for children).',
        mins_note='The official site says about 68 minutes to Tokyo Station and about 81 to Ginza, 65 at the fastest; longer in traffic.',
        src_name='Airport Bus Tokyo-Narita: official timetable'),
     '利木津巴士 關西機場 → 大阪駅前（梅田）': dict(
        name='Limousine bus, Kansai Airport → Osaka Station (Umeda)',
        runs_note=('The two times are the Terminal 2 / Terminal 1 departures (Terminal 2 leaves first). The 0:02 / 0:15 is a late-night bus that '
                   "only takes electronic payment, with no extra bus if it's full."),
        fare_note=("¥1,800 one way for adults, ¥900 for children; the late-night bus costs a different amount, but the official site doesn't give it. "
                   'No reservation needed, first come first served. The official site says about 60 minutes from Terminal 1 to Osaka Station.'),
        src_name='Kansai Airport Transportation Enterprise: Osaka Station line timetable and fares'),
     '利木津巴士 關西機場 → 南海難波駅（深夜巴士）': dict(
        name='Limousine bus, Kansai Airport → Nankai Namba Station (late-night bus)',
        runs_note=("The official site marks it as suspended. So after the last Nankai train at 23:55 there's no late-night bus straight to Namba, "
                   'only the Osaka Station line.'),
        src_name='Kansai Airport Transportation Enterprise: timetables for all routes'),
     '西鐵巴士 國際線航廈 → 博多駅（直行）': dict(
        name='Nishitetsu bus, international terminal → Hakata Station (direct)',
        runs_note=("The only way into the city straight from the international terminal without the shuttle first, but 21:00 is the last bus, on "
                   'weekdays, Saturdays, Sundays and holidays alike. It leaves from stops 6 and 7 at the international terminal. Times are from after '
                   "Nishitetsu's timetable change on 2026-10-01."),
        src_name='Nishitetsu bus: Fukuoka Airport international terminal timetable'),
     '機場連絡巴士 新千歲機場 → 札幌市中心（北都交通／北海道中央巴士）': dict(
        name='Airport bus, New Chitose Airport → central Sapporo (Hokuto Kotsu / Hokkaido Chuo Bus)',
        runs_note=("Stop 84 on the 1st floor of the international terminal has buses to central Sapporo, so you don't need to walk to the domestic "
                   "side. But check the last bus times on the two operators' own timetables."),
        src_name='New Chitose Airport: bus timetables and stops'),
    }
    _ELT_PEND = {
     '成田 京成本線（快速特急・特急）的末班車': ('Narita: the last Keisei Main Line trains (Rapid Limited Express and Limited Express)',
                                     "Keisei's Narita Airport timetable site only covers the Sky Access Line; Main Line trains aren't on it."),
     "成田 JR 成田特快 N'EX 的末班車與車資": ("Narita: the last JR Narita Express (N'EX) and its fare", "Not yet checked on JR East's official site."),
     '成田 深夜巴士的實際發車時刻': ('Narita: actual late-night bus departure times', 'The official site only gives a PDF.'),
     '羽田 京急線末班車抵達品川的時刻': ('Haneda: when the last Keikyu train reaches Shinagawa', "Keikyu's simple timetable only lists departure times."),
     '羽田 → 東京駅 深夜巴士的時刻與深夜票價': ('Haneda to Tokyo Station: late-night bus times and fares', "They aren't on the official web page."),
     '關西 南海與 JR 的車資': ('Kansai: Nankai and JR fares',
                         ("Nankai's fare search is an interactive form and JR's fare page doesn't list them all at once; only the Rapi:t limited express "
                          'charge and discount tickets are confirmed.')),
     '關西 深夜利木津巴士的實際票價': ('Kansai: the actual late-night limousine bus fare',
                            'The official site only says late-night buses cost a different amount, without the figure.'),
     '福岡 地下鐵到博多、天神的車資與所需時間': ('Fukuoka: subway fares and times to Hakata and Tenjin',
                                ('The official fare search only works one station at a time; this page has only confirmed that Hakata is the second stop '
                                 'from the airport.')),
     '福岡 國際線航廈往天神的西鐵巴士末班': ('Fukuoka: the last Nishitetsu bus from the international terminal to Tenjin',
                               "Only the direct bus to Hakata has been checked; the last Tenjin bus (limited express) hasn't."),
     '中部 第 1↔第 2 航廈連絡通路的開放時間': ('Chubu: opening hours of the walkway between Terminals 1 and 2',
                                 ("The official site only says it's a 10-minute walk, not when it closes. Whether you can walk across after the "
                                  "connecting bus stops at 21:45 is the key question for Terminal 2 passengers, and there's no official answer.")),
     '中部 名鐵的車資與 μ 票金額': ('Chubu: Meitetsu fares and the μ ticket price',
                          "Meitetsu's site only gives them through its journey search, with no fixed page."),
     '中部 有沒有往名古屋市區的機場巴士': ("Chubu: whether there's an airport bus to central Nagoya",
                              "The airport's bus page link was broken (404), and the right page hasn't been found yet."),
     '新千歲 國際線↔國內線連絡設施的步行時間與開放時間': ('New Chitose: walking time and opening hours of the link between the international and domestic terminals',
                                     ("The official page only says there's a connecting facility with moving walkways, without minutes or a closing "
                                      "time. That's the key stretch for knowing whether you'll make it after an international arrival.")),
     '新千歲 往札幌的機場巴士末班': ('New Chitose: the last airport bus to Sapporo',
                          "The two operators' timetables haven't been checked reliably yet, so no time is given rather than a guess."),
     '新千歲 JR 到札幌的車資': ('New Chitose: JR fare to Sapporo', "JR Hokkaido's fare table is a PDF that hasn't been checked yet."),
     '那霸 國際線航廈走到單軌電車站要幾分鐘': ('Naha: walking time from the international terminal to the monorail station',
                                "The official site only says to head to the domestic area, without a distance or time."),
     '那霸 機場利木津巴士的末班': ('Naha: the last airport limousine bus',
                         'Not checked yet. After the monorail stops at 23:30, the only option confirmed so far is a taxi.'),
    }
    _ELT_PEND_SKIP = {'中部機場（名鐵 μ-SKY）', '福岡機場（地下鐵空港線）', '新千歲（JR 快速 Airport）', '那霸（Yui Rail）'}

    def _elt_t(s):
        # 00:08 → 0:08（只動時刻，不動其他數字）
        return re.sub(r'(?<![\d:])0(\d:\d\d)', r'\1', s) if s else s

    def _elt_get(table, key, where):
        e = table.get(key)
        if e is None:
            _en_todo.append(f'機場末班車：{where}「{key}」沒有英文')
        return e

    def _elt_srcs(x, e):
        out = (f'Source: <a href="{html.escape(x["src"])}" rel="nofollow noopener" target="_blank">{html.escape(e.get("src_name", "official page"))}</a>'
               + (f', <a href="{html.escape(x["src2"])}" rel="nofollow noopener" target="_blank">{html.escape(e.get("src2_name", "official page"))}</a>'
                  if x.get('src2') else ''))
        return f'<p class="disc">{out} (in Japanese unless noted), checked on {LT["checked"]}.</p>'

    _LSM_E = '<br><small style="color:var(--dim)">'

    def _elt_dep(r):
        wd, hol = r.get('dep_wd'), r.get('dep_hol')
        if wd and hol and wd == hol:
            return f'<b>{_elt_t(wd)}</b>{_LSM_E}Same on weekdays and holidays</small>'
        parts = []
        if wd:
            parts.append(f'Weekdays <b>{_elt_t(wd)}</b>')
        if hol:
            parts.append(f'Weekends and holidays <b>{_elt_t(hol)}</b>')
        return '<br>'.join(parts) if parts else '–'

    def _elt_cut(r, e):
        c = r.get('cut') or ''
        if re.fullmatch(r'\d\d:\d\d', c):
            return _elt_t(c)
        if 'cut' not in e:
            _en_todo.append(f'機場末班車：「{r["name"]}」的 cut 沒有英文')
            return ''
        return e['cut'][0].upper() + e['cut'][1:]

    def _elt_table(ap):
        rows = ''
        for r in ap['rail']:
            e = _elt_get(_ELT_R, r['name'], '路線')
            if not e:
                continue
            direct = r.get('direct', r.get('cut') == r.get('dep_wd'))
            fare = f'¥{r["fare"]:,}' if r.get('fare') else '–'
            meta = [html.escape(e['revision'])] if r.get('revision') and e.get('revision') else []
            meta.append(f'<a href="{html.escape(r["src"])}" rel="nofollow noopener" target="_blank">Official timetable →</a>')
            to = e.get('to', '')
            rows += (f'<tr><td><b>{html.escape(e["name"])}</b>{_LSM_E}{" · ".join(meta)}</small></td>'
                     f'<td>{_elt_dep(r)}</td>'
                     f'<td class="{"" if direct else "lose"}">{html.escape(to[0].upper() + to[1:] if to else to)}</td>'
                     f'<td class="{"win" if direct else ""}"><b>{html.escape(_elt_cut(r, e))}</b></td>'
                     f'<td>{fare}</td></tr>')
        return ('<div class="tw"><table><thead><tr><th>Line</th><th>Last departure</th>'
                '<th>Last train goes to</th><th>Last direct train into the city</th><th>Fare</th>'
                '</tr></thead><tbody>' + rows + '</tbody></table></div>')

    def _elt_notes(ap):
        out = ''
        for r in ap['rail']:
            e = _ELT_R.get(r['name'])
            if not e:
                continue
            out += f'<h3>{html.escape(e["name"])}</h3><p class="lede">{html.escape(e["cut_note"])}</p>'
            if r.get('last_any'):
                if e.get('last_any'):
                    out += f'<p class="lede">The very last train on the line is {html.escape(e["last_any"])}. {html.escape(e["last_any_note"])}</p>'
                else:
                    _en_todo.append(f'機場末班車：「{r["name"]}」的 last_any 沒有英文')
            if r.get('arr'):
                arr = e.get('arr') or (_elt_t(r['arr']) if re.fullmatch(r'\d\d:\d\d', r['arr']) else None)
                if arr:
                    out += f'<p class="lede">Arrival times: {html.escape(arr)}.</p>'
                else:
                    _en_todo.append(f'機場末班車：「{r["name"]}」的 arr 沒有英文')
            if r.get('fare_note'):
                if e.get('fare_note'):
                    out += f'<p class="lede">{html.escape(e["fare_note"])}</p>'
                else:
                    _en_todo.append(f'機場末班車：「{r["name"]}」的 fare_note 沒有英文')
            out += _elt_srcs(r, e)
        return out

    def _elt_bus(ap, A):
        out = ''
        for b in ap.get('bus', []):
            e = _elt_get(_ELT_B, b['name'], '巴士')
            if not e:
                continue
            out += f'<h3>{html.escape(e["name"])}</h3>'
            if b.get('runs'):
                dest = list(b.get('arr') or {})
                dn = [(_ELT_STN.get(d) or _elt_get(_ELT_STN, d, '站名') or d) for d in dest]
                head_ = ''.join(f'<th>{html.escape(d)}</th>' for d in dn)
                body = ''
                for i, t in enumerate(b['runs']):
                    cells = ''.join(f'<td>{_elt_t(b["arr"][d][i]) if b["arr"][d][i] else "–"}</td>' for d in dest)
                    body += f'<tr><td><b>Bus {i + 1}</b></td><td><b>{html.escape(_elt_t(t))}</b></td>{cells}</tr>'
                out += ('<div class="tw"><table><thead><tr><th></th><th>Leaves the airport</th>' + head_ + '</tr></thead><tbody>'
                        + body + '</tbody></table></div>'
                        f'<p class="disc"><a href="{html.escape(b["src"])}" rel="nofollow noopener" target="_blank">Official timetable →</a></p>')
                if b.get('fare'):
                    out += f'<p class="lede">¥{b["fare"]:,} one way.' + (f' {html.escape(e["stop"])}.' if b.get('stop') and e.get('stop') else '') + '</p>'
            for k in ('runs_note', 'fare_note', 'mins_note'):
                if b.get(k):
                    if e.get(k):
                        out += f'<p class="lede">{html.escape(e[k])}</p>'
                    else:
                        _en_todo.append(f'機場末班車：「{b["name"]}」的 {k} 沒有英文')
            out += _elt_srcs(b, e)
        o = ap.get('bus_other')
        if o and A.get('bus_other'):
            n, routes, sn = A['bus_other']
            if len(routes) != len(o['routes']):
                _en_todo.append(f'機場末班車：{ap["code"]} 的 bus_other 路線數對不上')
            out += (f'<p class="lede">{html.escape(n)}' + '; '.join(html.escape(x) for x in routes) + '. '
                    f'(<a href="{html.escape(o["src"])}" rel="nofollow noopener" target="_blank">{html.escape(sn)}</a>, in Japanese)</p>')
        t = ap.get('taxi')
        if t and A.get('taxi'):
            out += (f'<h3>Taxi</h3><p class="lede">{html.escape(A["taxi"][0])}</p>'
                    f'<p class="disc">Source: <a href="{html.escape(t["src"])}" rel="nofollow noopener" target="_blank">{html.escape(A["taxi"][1])}</a>'
                    f' (in Japanese), checked on {LT["checked"]}.</p>')
        if ap.get('stay') and A.get('stay'):
            out += f'<p class="lede">{html.escape(A["stay"])}</p>'
        return out

    def _elt_fares_ref(ap, A):
        f = ap.get('fares_ref')
        if not f or not A.get('fares_ref'):
            return ''
        def cell(v):
            if isinstance(v, int):
                return f'¥{v:,}'
            v = re.sub(r'(\d[\d,]*) 円（(\d+)）', r'¥\1 (\2)', str(v))
            v = re.sub(r'(\d+) 分$', r'\1 min', v)
            return html.escape(v)
        cols = [(_ELT_STN.get(c) or c) for c in f.get('cols', ['到站', 'IC card', 'Ticket'])]
        if 'cols' not in f:
            cols = ['To', 'IC card', 'Ticket']
        head_ = ''.join(f'<th>{html.escape(c)}</th>' for c in cols)
        rows = ''.join(f'<tr><td>{html.escape(_ELT_STN.get(r["to"]) or _elt_get(_ELT_STN, r["to"], "站名") or r["to"])}</td>'
                       f'<td>{cell(r["ic"])}</td><td>{cell(r["ticket"])}</td></tr>' for r in f['rows'])
        return (f'<p class="lede">{html.escape(A["fares_ref"][0])}</p>'
                '<div class="tw narrow"><table><thead><tr>' + head_ + '</tr></thead><tbody>' + rows + '</tbody></table></div>'
                f'<p class="disc">Source: <a href="{html.escape(f["src"])}" rel="nofollow noopener" target="_blank">{html.escape(A["fares_ref"][1])}</a>'
                f' (in Japanese), checked on {LT["checked"]}.</p>')

    def _elt_notes_extra(ap, A):
        out = ''
        ns = ap.get('note_blocks', [])
        es = A.get('notes', [])
        if len(ns) != len(es):
            _en_todo.append(f'機場末班車：{ap["code"]} 的 note_blocks 數量對不上')
            return ''
        for n, (t, x, sn) in zip(ns, es):
            out += (f'<h3 class="grp">{html.escape(t)}</h3><p class="lede">{html.escape(x)}</p>'
                    f'<p class="disc">Source: <a href="{html.escape(n["src"])}" rel="nofollow noopener" target="_blank">{html.escape(sn)}</a>, '
                    f'checked on {LT["checked"]}.</p>')
        return out

    def _elt_shuttle(ap, A):
        s = ap.get('shuttle')
        if not s:
            return ''
        if not A.get('shuttle'):
            _en_todo.append(f'機場末班車：{ap["code"]} 的 shuttle 沒有英文')
            return ''
        t, note, late, trap, rev, sn = A['shuttle']
        if bool(late) != bool(s.get('late')) or (late and len(late) != len(s['late'])):
            _en_todo.append(f'機場末班車：{ap["code"]} 的 shuttle late 對不上')
            late = None
        return (f'<h3 class="grp">{html.escape(t)}</h3><p class="lede">{html.escape(note)}</p>'
                + (f'<p class="lede">Late-evening departures: ' + '; '.join(html.escape(x) for x in late) + '.'
                   + (' Free.' if s.get('free') else '') + '</p>' if late else '')
                + f'<p class="lede"><b>{html.escape(trap)}</b></p>'
                f'<p class="disc">Source: <a href="{html.escape(s["src"])}" rel="nofollow noopener" target="_blank">{html.escape(sn)}</a> ({html.escape(rev)}), '
                f'checked on {LT["checked"]}.</p>')

    _elt_body = ''
    _elt_toc = []
    for ap in LT['airports']:
        A = _elt_get(_ELT_AP, ap['code'], '機場')
        if not A:
            continue
        _elt_toc.append(A['name'])
        _elt_body += (f'<h2 id="{ap["code"].lower()}">{html.escape(A["name"])}<span class="tag">{ap["code"]}</span></h2>'
                      f'<p class="lede">Checked at {html.escape(A["station"])}.</p>'
                      f'<p class="lede"><b>{html.escape(A["verdict"])}</b></p>'
                      + _elt_notes_extra(ap, A)
                      + _elt_shuttle(ap, A)
                      + _elt_table(ap)
                      + '<p class="disc">Green in "last direct train into the city" means the last train itself reaches the city. A destination in red '
                        'means the last train only goes part of the way, so the time in that column is earlier than the last departure.</p>'
                      + '<h3 class="grp">Each line in detail</h3>' + _elt_notes(ap)
                      + _elt_fares_ref(ap, A)
                      + '<h3 class="grp">If you miss it</h3>' + _elt_bus(ap, A))

    if len(LT['rule']['steps']) != len(_ELT_STEPS):
        _en_todo.append('機場末班車：rule.steps 步驟數對不上')
    _elt_steps = ''.join(f'<li>{html.escape(s)}</li>' for s in _ELT_STEPS)
    _elt_pending = ''
    for p in LT['pending']['items']:
        if p['what'] in _ELT_PEND_SKIP:
            continue
        e = _elt_get(_ELT_PEND, p['what'], '待查')
        if e:
            _elt_pending += f'<li><b>{html.escape(e[0])}</b><br><small style="color:var(--dim)">{html.escape(e[1])}</small></li>'

    _elt_faq = [
     ('After a late landing, how long until I reach the station?',
      "There's no official figure, so this is only a rule of thumb: allow 40 to 60 minutes for immigration and baggage, then 5 to 10 minutes to walk from "
      'the terminal to the station. In other words, your scheduled landing should be about an hour and a half before the last train to be safe. '
      'A 30-minute flight delay can upset everything, so check the last trains before you book a late-night arrival.'),
     ("Why is the last train time different from what my journey planner app says?",
      'Usually because the last train only goes part of the way. This page splits "last departure" and "last direct train into the city" into two '
      "columns because the two are often far apart. Narita's last Access Express is 23:11, but it only goes to Keisei Takasago; JR's last train from "
      "Kansai at 23:43 only goes to Hineno; Keikyu's very last train from Haneda at 0:13 only goes to Keikyu Kamata. There's also something journey "
      "planners won't warn you about: at Kansai, Fukuoka and Chubu, the terminal low-cost carriers use has no station at all, so you have to allow for "
      'a shuttle bus, which often stops earlier than the trains.'),
     ('Haneda or Narita for a late-night arrival?',
      'On last trains alone, Haneda is far more forgiving: trains run past 0:10, and after that there are still four late-night buses to Shinjuku and '
      'Ikebukuro. At Narita, the last train straight into the city is the 23:03 Skyliner at ¥2,470, and the cheaper trains stop earlier. If the fares '
      'are similar, Haneda leaves much more room for a late landing.'),
     ("Are Kansai Airport's last trains generous or tight?",
      'The trains are fairly generous: the Nankai Airport Express leaves at 23:55 and goes straight to Namba, arriving 0:39, and the last train itself '
      "reaches the city with no stopping short. JR needs care, though: the last train at 23:43 and the one before at 23:24 both only go to Hineno, and "
      'the last one into the city is the 23:09 Kansai Airport Rapid. And if you land with Peach at Terminal 2, allow for the 7-minute shuttle bus first.'),
     ('How often do these times change?',
      "Japanese railways change timetables about once a year, usually in March, though some recent changes have been in December, and companies don't "
      'change on the same day. On this page, Keikyu and Keisei are as revised on 2026-11-21, JR West as revised on 2026-03-14, Nankai as of 2024-12-21, '
      'the Fukuoka City Subway as revised on 2026-04-01, Meitetsu and JR Hokkaido as of 2026-09-23, the Yui Rail as of 2025-09-01 on weekdays and '
      "2026-09-06 on holidays, and Nishitetsu buses as changed on 2026-10-01. That's why each line links to its company's official timetable; "
      'check it again before you travel.'),
     ("Fukuoka is so close to the city. Why does it need this page?",
      "Because what's close is the domestic terminal. The subway reaches Hakata two stops from the airport, the closest of any major airport in Japan, "
      'but international flights use the international terminal on the other side of the runway, which has no station, so you first take a free '
      'shuttle bus. The last shuttle is at 23:21, while the last subway is 0:35 on weekdays and 0:00 on weekends and holidays. The shuttle is what '
      'really stops you. And the only bus that goes straight from the international terminal to Hakata, without the shuttle, stops at 21:00.'),
     ('Landing at Chubu Terminal 2: what should I watch for?',
      'Terminal 2 has no station. Meitetsu\'s Chubu International Airport station is in the Access Plaza next to Terminal 1, and the free connecting '
      'bus between the terminals stops at 21:45, nearly two hours before the last Meitetsu train at 23:31. The official site says you can walk it in '
      "10 minutes, but doesn't say when that walkway closes, so don't treat it as a sure backup. Terminal 2 itself closes at 23:00, while the Access "
      'Plaza at Terminal 1 is open 24 hours.'),
     ('Which of the seven airports is least likely to leave me stranded?',
      'New Chitose. It is the only one where you can walk from the international terminal to the station, through a connecting facility with moving '
      "walkways, with no shuttle bus to wait for and so no last bus to miss. JR Hokkaido says the 23:21 special rapid is there for late-arriving "
      "flights, but the same page says it leaves on time whether or not flights are delayed, so it won't wait for you."),
     ("Is Naha's last train late or early?",
      "On the early side. Naha's is 23:30, while Haneda's 0:10, Kansai's 23:55 and Chubu's 23:31 are all later. The good news is that it's the simplest: "
      'the last train runs to the end of the line, calling at Kenchomae, Makishi and Shuri; evening times are the same on weekdays and holidays, every '
      '15 minutes; and the official fares are all listed, ¥290 and 13 minutes to Kenchomae. After an international arrival you walk to the domestic '
      "side for the station, but through indoor passages, with no shuttle bus."),
    ]
    _elt_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _elt_faq]},
                         ensure_ascii=False)

    write('en/japan-airport-last-train/index.html',
      en_head('Last Trains from Japan\'s Airports: Can You Still Get into the City After a Late Landing? (Seven Airports, Official Timetables)',
              'Last trains after a late-night landing at Haneda, Narita, Kansai, Fukuoka, Chubu, New Chitose and Naha, checked train by train against '
              "official timetables. Narita's last direct train into the city is the 23:03 Skyliner; JR's last train from Kansai only goes to Hineno; "
              'at Fukuoka and Chubu the terminal shuttle bus, not the train, is what strands people. Every line links to its official timetable.',
              '/japan-airport-last-train/', '<script type="application/ld+json">' + _elt_ld + '</script>')
      + en_topnav('/japan-airport-last-train/')
      + '<h1>After you land, can you still get into the city?</h1>'
      + f'<p class="lede">{html.escape(_ELT_INTRO)}</p>'
      + f'<div class="today"><div class="tday">Last trains from seven airports, checked train by train against each company\'s official timetable on '
        f'{LT["checked"]}</div>'
        '<div class="tans">What catches you out isn\'t the last train, it\'s <b>a last train that only goes part of the way</b></div>'
        "<div class=\"tsub\">Narita's last Access Express at 23:11 sounds late, but it only goes to Keisei Takasago, short of central Tokyo. "
        'The last train that really gets into the city is the 23:03 Skyliner, at ¥2,470. Keikyu\'s very last train from Haneda, at 0:13, is the same: '
        'it only goes to Keikyu Kamata.</div>'
        '<div class="tbuf">Another surprise: <b>the express you pay extra for isn\'t always worth it</b>. At Narita, after 20:38 on weekends and '
        "holidays there's no train straight into the city without the extra charge. Kansai is the opposite: the Rapi:t, which costs extra, stops almost "
        'an hour before the free Airport Express. Chubu is the most extreme: μ-SKY stops 84 minutes before the last train but is only 6 minutes faster, '
        "and the last train costs nothing extra.</div>"
        '<div class="tbuf">One more thing that only shows up after checking all seven: <b>at three airports the station isn\'t in the terminal '
        'low-cost carriers use</b>. At Kansai the station connects to Terminal 1, so from Terminal 2 (used by Peach) you take a 7-minute shuttle, and '
        "to catch Nankai's last train at 23:55 the latest shuttle is the 23:39. At Fukuoka the subway station is at the domestic terminal, while "
        'international flights use the international terminal across the runway; the last shuttle bus is at 23:21. Chubu is earliest of all: Terminal 2 '
        'has no station, and its connecting bus stops at <b>21:45</b>, 1 hour 46 minutes before the last Meitetsu train. At these three, the shuttle '
        "decides whether you get home, not the train. New Chitose and Naha don't have this problem: after an international arrival you walk indoors "
        'to the station.</div></div>'
      + '<h2>How to use these tables</h2>'
      + f'<ol class="lede">{_elt_steps}</ol>'
      + f'<p class="disc">{html.escape(_ELT_RULE_NOTE)}</p>'
      + _elt_body
      + "<h2>What hasn't been checked yet</h2>"
      + "<p class=\"lede\">These have no official answer found yet, so they aren't in the tables. Nothing not found is given as a number.</p>"
      + f'<ul class="lede">{_elt_pending}</ul>'
      + faq_visible(_elt_faq, 'FAQ')
      + '<p class="disc">Timetables change, usually once a year for each railway. This page was checked on '
        f'{LT["checked"]}; before you travel, go by the official timetable linked on each line. Late-night buses can be delayed by traffic, and fixed '
        'taxi fares exclude expressway tolls. This page is an independent summary of public information and has no connection with any of these '
        'companies or airports.</p>'
      + en_foot())
    pages.append(('/en/japan-airport-last-train/', 0.6))
