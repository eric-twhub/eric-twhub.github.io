# page: /japan-flight-fuji/ | Seeing Mt Fuji from the plane: which side to sit on | Trains and getting around
# 搭飛機看富士山英文版。資料同 fuji.json；英文翻譯放在這個檔，以中文的原文字串（城市名、段落、表格列）對應。
# _EFJ_OF 是翻譯當時 fuji.json（不含 checked）加上中文 FAQ 的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _EFJ_OF 換成建置印出的新雜湊。
# 刻意不放：台灣飛日本那一節的「左去右回」社群說法與台北飛名古屋／大阪那一段、FAQ 裡的社群說法、「順便看看」三個台灣向連結。
# 國際線那一節只留 JAL／ANA 官方工具只列日本國內機場、華航長榮星宇官網沒有說明、航路會變三件事。
# 頁面上的 KKday 版位來自 _ad_inject（activity2），不是這一節自己的，所以英文頁沒有廣告。
if 'FJ' in globals():
    _EFJ_OF = '1453f157'

    _efj_src = {k: v for k, v in FJ.items() if k != 'checked'}
    _efj_h = hashlib.sha1(json.dumps([_efj_src, fj_faq], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _efj_h != _EFJ_OF:
        _en_todo.append(f'看富士山：fuji.json 或中文 FAQ 改過（新雜湊 {_efj_h}），對照英文更新後改 _EFJ_OF')

    def _efj_ja(t):
        return f'<span lang="ja">{t}</span>'

    def _efj_lk(u, t):
        return f'<a href="{html.escape(u)}" rel="nofollow noopener" target="_blank" hreflang="ja">{t}</a> (in Japanese)'

    # 中文城市／機場名 → 英文
    _EFJ_CITY = {
        '伊丹': 'Itami', '關西': 'Kansai', '南紀白浜': 'Nanki-Shirahama', '德島': 'Tokushima', '高知': 'Kochi',
        '宮崎': 'Miyazaki', '鹿兒島': 'Kagoshima', '奄美大島': 'Amami Oshima', '那霸': 'Naha', '宮古': 'Miyako',
        '石垣': 'Ishigaki', '福岡': 'Fukuoka', '廣島': 'Hiroshima', '出雲': 'Izumo', '小松': 'Komatsu',
        '名古屋（中部）': 'Nagoya (Chubu)', '名古屋': 'Nagoya', '長崎': 'Nagasaki', '北九州': 'Kitakyushu',
        '熊本': 'Kumamoto', '大分': 'Oita', '松山': 'Matsuyama', '岡山': 'Okayama', '高松': 'Takamatsu',
        '山口宇部': 'Yamaguchi Ube', '青森': 'Aomori', '秋田': 'Akita', '山形': 'Yamagata', '函館': 'Hakodate',
        '花卷': 'Hanamaki', '新潟': 'Niigata', '三澤': 'Misawa', '仙台': 'Sendai', '新千歲': 'New Chitose',
        '中部': 'Chubu', '神戶': 'Kobe', '米子': 'Yonago', '鳥取': 'Tottori', '萩・石見': 'Hagi-Iwami',
        '岩國': 'Iwakuni', '佐賀': 'Saga', '富山': 'Toyama', '能登': 'Noto', '宮古島': 'Miyakojima',
        '石垣島': 'Ishigaki', '羽田': 'Haneda', '茨城': 'Ibaraki', '宮古（下地島）': 'Miyako (Shimojishima)',
    }
    _EFJ_AIR = {'日本航空': 'Japan Airlines', '全日空': 'ANA', '天馬航空': 'Skymark Airlines'}
    _EFJ_DIR = {
        '羽田出發': 'Departing Haneda', '飛回羽田': 'Flying into Haneda', '成田出發': 'Departing Narita',
        '伊丹往東北與北海道': 'Itami to Tohoku and Hokkaido',
        '左側（A 席）': 'Left side (seat A)', '右側（H 席）': 'Right side (seat H)',
    }
    _EFJ_SIDE = {'左側': 'Left side', '右側': 'Right side', '看不到': 'Not visible',
                 '看不到（從正上方飛過）': 'Not visible (flies almost directly over)'}
    _EFJ_SRC = {
        '日本航空官方工具 富士山どっち？': "Japan Airlines' official tool " + _efj_ja('富士山どっち？') + ' (Which side is Mt Fuji?)',
        '日本航空 富士山どっち？': 'Japan Airlines: ' + _efj_ja('富士山どっち？') + ' (Which side is Mt Fuji?)',
        '全日空 富士山 どっち側で見られる？': 'ANA: ' + _efj_ja('富士山 どっち側で見られる？') + ' (Which side can you see Mt Fuji from?)',
        '天馬航空官方問答 富士山が見える席': 'Skymark official Q&amp;A: ' + _efj_ja('富士山が見える席') + ' (Seats with a view of Mt Fuji)',
        '靜岡縣富士市 富士山可見日數定點觀測': 'Fuji City, Shizuoka: fixed-point observation of days Mt Fuji is visible',
        '日本航空官方問答': 'Japan Airlines official Q&amp;A',
    }
    _EFJ_HOUR = {'早上 8 點': '8 am', '中午 12 點': 'Noon', '下午 4 點': '4 pm'}
    _EFJ_TIPQ = {
        '什麼時候會出現': ('When does it appear?', 'About 10 to 15 minutes after leaving Haneda.'),
        '看得到山頂積雪的期間': ('When is there snow on the summit?', 'From around late October to around late June.'),
        '晚上看得到嗎': ('Can you see it at night?', "No. You can't see Mt Fuji after sunset or on night flights."),
        '冬天真的比較清楚嗎': ('Is it really clearer in winter?',
            'The airline says winter air holds less moisture and is clearer than in summer, so Mt Fuji may look sharper in winter. '
            "It also says that in bad weather, with cloud in the way, you won't see it in any season."),
        '飛多高': ('How high is the plane?',
            'About 2 to 3 times the height of Mt Fuji. When passing close to the mountain you can even see the crater.'),
        '還會看到什麼': ('What else can you see?',
            'The Fuji Five Lakes, the Izu Peninsula and Miho no Matsubara. About 5 minutes after Mt Fuji, the Southern Alps come into view.'),
    }
    _EFJ_WHO = {
        '日本航空、全日空、中華航空、長榮航空、星宇航空': 'Japan Airlines, ANA, China Airlines, EVA Air, STARLUX Airlines',
        '台灣虎航、樂桃、捷星日本、星悅航空': 'Tigerair Taiwan, Peach, Jetstar Japan, StarFlyer',
        '天馬航空（只有這一家）': 'Skymark Airlines (the only one)',
    }
    _EFJ_CFR = {
        '羽田到岡山、高松、松山、山口宇部、北九州、熊本、大分': 'Haneda to Okayama, Takamatsu, Matsuyama, Yamaguchi Ube, Kitakyushu, Kumamoto, Oita',
        '鹿兒島到羽田、宮崎到羽田': 'Kagoshima to Haneda, Miyazaki to Haneda',
        '羽田到廣島、福岡、長崎': 'Haneda to Hiroshima, Fukuoka, Nagasaki',
        '羽田到伊丹、關西、鹿兒島、那霸': 'Haneda to Itami, Kansai, Kagoshima, Naha',
    }
    # 段落：中文原文 → 英文（HTML，已手動跳脫）
    _EFJ_T = {
     FJ['why']['body']:
        'There are six westbound routes near Haneda Airport. With Mt Fuji as the dividing line, the four routes to its north '
        '(Y884, Y18, Y20, Y28) give a view of Mt Fuji from the left-side windows, and the two to its south (Y56, Y58) from the right side. '
        "So when you leave Haneda, it depends on which route your flight takes; there's no single answer.",
     '但是從西邊飛回羽田的班機全部走富士山南側，所以一律從左側窗戶看得到。回程比去程好抓，這點是官方寫的。':
        "But flights back to Haneda from the west all pass south of Mt Fuji, so it's always visible from the left-side windows. "
        "The flight back is easier to plan than the flight out, and that's the airline's own statement.",
     '實際搭乘時會因氣象狀況與時間帶改變航路，可能看不到。季節性航班與和 FDA 的聯營班機不在這份資料裡。':
        'On the day, routes change with the weather and time of day, so you may not see it. '
        "Seasonal flights and flights operated jointly with FDA aren't in this data.",
     '航路本來就會變。JAL 官方寫明會因氣象狀況與時間帶改變航路而看不到，ANA 官方寫明會因天候與航管影響變更飛行路徑、圖中路線與實際飛行路徑不同。所以就算某一天從某一側看到了，也不保證下一班同樣。':
        'Routes change anyway. JAL says routes change with the weather and time of day, so you may not see it; ANA says flight paths '
        'change with the weather and air traffic control, and that the routes in its diagram differ from actual flight paths. '
        "So even if you saw it from one side one day, there's no guarantee the next flight will be the same.",
     '官方提供逐航線查詢，共 82 條航線。工具雖然有早上、中午、傍晚、夜間的選項，但時間帶只換示意圖、不影響左右判定。':
        'JAL has an official route-by-route lookup covering 82 routes. The tool has options for morning, midday, evening and night, '
        "but the time of day only changes the illustration; it doesn't change the left or right answer.",
     '官方原文寫這幾條幾乎從富士山正上方飛過去，所以窗外看不到，但也註明依當日飛行條件，左側座位仍有可能看得到。':
        "JAL says these routes pass almost directly over Mt Fuji, so you can't see it from the windows, but also notes that depending on "
        "the day's flight conditions, it may still be visible from left-side seats.",
     '官方資料裡所有飛往羽田的航線都標左側，伊丹、關西、福岡、廣島、鹿兒島、宮崎、熊本、大分、松山、岡山、高松、山口宇部、那霸、宮古、石垣、奄美、小松、名古屋、長崎、出雲、高知、德島、南紀白浜全部在內。飛成田的福岡、伊丹、名古屋也都是左側。':
        'In the official data every route into Haneda is marked left side, including Itami, Kansai, Fukuoka, Hiroshima, Kagoshima, '
        'Miyazaki, Kumamoto, Oita, Matsuyama, Okayama, Takamatsu, Yamaguchi Ube, Naha, Miyako, Ishigaki, Amami, Komatsu, Nagoya, '
        'Nagasaki, Izumo, Kochi, Tokushima and Nanki-Shirahama. Flights into Narita from Fukuoka, Itami and Nagoya are left side too.',
     '反方向從這些地方飛伊丹則是左側。':
        'In the other direction, flights from these airports to Itami are left side.',
     '官方另有查詢工具「空から見える景色のご案内」。官方圖解以粉紅代表左側、深藍代表右側、灰色代表看不到。':
        'ANA also has an official lookup tool, ' + _efj_ja('空から見える景色のご案内') + ' (Views from the sky). '
        "In ANA's official diagram, pink means the left side, dark blue the right side and grey not visible.",
     '官方註明會因天候與航管影響變更飛行路徑，圖中的路線與實際飛行路徑不同。':
        'ANA notes that flight paths change with the weather and air traffic control, and that the routes in the diagram differ from '
        'actual flight paths.',
     '這家的座位字母和其他家不同：左側是 A 席，右側是 H 席，不是 K。官方 737-800 座位圖是 A B C 與 F G H。':
        "Skymark's seat letters differ from other airlines': the left side is seat A and the right side is seat H, not K. "
        'Its official 737-800 seat map is A B C and F G H.',
     '官方對新千歲到中部、新千歲到羽田、茨城到神戶、仙台到神戶幾條另註「天氣晴朗時可能在遠處看到」，不是穩定看得到。':
        "For New Chitose to Chubu, New Chitose to Haneda, Ibaraki to Kobe and Sendai to Kobe, Skymark adds 'may be visible in the "
        "distance on clear days', so it isn't a reliable view.",
     '官方註明會因當日天候與各種狀況而改變。':
        "Skymark notes that this can change with the day's weather and other conditions.",
     FJ['conflict']['body']:
        'On the same city pairs, JAL and ANA give different answers, because the two airlines fly different routes. '
        "That means saying 'on this route, sit on this side' is wrong to begin with.",
     FJ['conflict']['how']:
        "So check the airline you're actually flying: on JAL, use JAL's page; on ANA, use ANA's page. Both official links are above.",
     FJ['season']['how']:
        'Since May 1990, the general affairs department of Fuji City in Shizuoka has observed Mt Fuji three times a day, at 8 am, noon '
        'and 4 pm, from the 8th floor of the city hall, by fixed camera or by eye. Each observation is recorded as whole mountain visible, '
        'partly visible, or not visible. Below is the share of days the whole mountain was visible at 8 am, over 35 years.',
     FJ['season']['official_says']:
        'Over the 35 years, Mt Fuji is visible on the most days from November to February and on the fewest from June to August. '
        'The share is also low from March to May, when spring haze is common, and in September, the typhoon season.',
     FJ['season']['hours_says']:
        'The whole mountain is most often visible at 8 am, and it gets harder to see as the day goes on. Compared year by year over '
        'the 35 years from 1991 to 2025, 8 am came out highest every single year, without exception.',
     FJ['season']['trap']:
        'The city notes that from May to September, even when it is sunny on the ground, Mt Fuji is often hidden by surrounding cloud '
        'or mist. Over the 35 years, August had 582 sunny days but the whole mountain was visible on only 158 of them, about 27%; '
        'December had 782 sunny days and the whole mountain was visible on 669, about 86%. On a sunny day, the hit rate in winter is '
        'three times that in summer.',
     FJ['season']['caveat']:
        "The official dataset also has an 'annual average' row of days. By our calculation its divisor is 34, not 35, so it seems not "
        "to have been updated for the latest year. That's why this page quotes the percentages, not that row's day counts.",
     FJ['letters']['rule']:
        'The left window seat is always A; none of the nine airlines checked is an exception. But the letter of the right window seat '
        'depends on the airline: among the nine airlines checked, three systems exist.',
     FJ['letters']['warn']:
        'For a right window seat: on Japan Airlines, ANA, China Airlines, EVA Air and STARLUX Airlines choose K; on Tigerair Taiwan, '
        'Peach, Jetstar Japan and StarFlyer choose F; on Skymark Airlines choose H. The left window is always A.',
     FJ['letters']['note']:
        'There are three systems because different letters are skipped. The first skips D, E, F, G and I; the third skips D, E and I. '
        "ANA says I isn't used because it's easily mistaken for the number 1. The middle block on wide-body aircraft also differs "
        "between the two: ANA's 787-9 uses D F G, JAL's 787 and A350 use D E G. This doesn't affect the window seats, which are A and "
        'K on both airlines.',
     FJ['letters']['attribution']:
        'A note on how solid this is: no airline states in words on its website that seat A is on the left in the direction of travel. '
        "There are two pieces of evidence. One is the official seat maps themselves: ANA's map has the nose pointing up with A B C "
        "printed along the left edge, JAL's has the nose pointing left with C B A along the bottom edge; rotated, both put A on the "
        'same side. The other is ANA saying in an interview ' + _efj_ja('「左の窓側を A 席、右の窓側を K 席」')
        + " (the left window side is seat A, the right window side seat K). The two agree, so this site uses them, but it's a "
        "conclusion from the seat map orientation and ANA's explanation, not a written rule from the airlines.",
     FJ['letters']['unverified']:
        "Jetstar Japan's D, E and F have no official evidence: its website has no seat map images anywhere, seat maps only appear "
        'during booking, and the official text only goes as far as 1ABC. The A B C | D E F listed here comes from third-party seat map '
        "websites and is shown for reference; it isn't verified. China Airlines hasn't put seat maps for its 787-8 and 787-9 on its "
        "website yet, so their letters couldn't be checked. Also, Skymark's row numbers are offset between the two sides: officially "
        'the left side has 30 rows numbered 1 to 31 and the right side 29 rows numbered 2 to 31, so when talking about row numbers you '
        'have to say which side.',
     FJ['wing']['official']:
        'Official sources only say to avoid seats directly over the wing; no airline or organisation says whether to sit in front of '
        'it or behind it.',
     FJ['wing']['jl']:
        "JAL's website says seats without windows and seats directly over the wing give a poor view outside, and that you can check "
        "which seats these are when choosing your seat. In other words, the airline's own advice is to look at the seat map, not to "
        'memorise row numbers.',
     FJ['wing']['proof']:
        "One example from a single airline and aircraft type shows why row numbers don't work: JAL's 737-800 has two cabin layouts. "
        "In the V32 layout the overwing exits are at rows 22 and 23; in the V35 layout, updated in November 2025, they're at rows 14 "
        'and 15. Same airline, same aircraft, 8 rows apart.',
     FJ['wing']['no_rows']:
        'Of the nine airlines checked, only Skymark states in official text that the wing covers rows 12 to 21. The others\' official '
        "seat maps either draw the wing outline or don't draw it at all (JAL's domestic 787-8 layout has no wing on it), and none give "
        "row numbers. So wing row ranges shared online can't be treated as a rule; the only reliable way is to look at the actual seat "
        'map for your flight on the seat selection page when you book.',
     FJ['wing']['eva']:
        'EVA Air is one of the few airlines that publishes its windowless seat numbers: 72A and 72K on the 787-9, 53A and 53K on the '
        '787-10, 25A and 25K on the A330-300. STARLUX has also published seats without a full window view: 3A, 3K, 7A and 7K on the '
        'A350-900, plus 11A and 11K on the A350-1000. These seats look like window seats but have no window or only a partial view.',
    }
    # 國際線一節：只留官方工具與三家航空的查證（中文 evidence 原文 → 英文 HTML）
    _EFJ_EVI = {
     'JAL 的富士山どっち？，出發地與到達地的下拉選單實際讀取後只有 35 個日本國內機場，沒有任何海外機場，頁面本身也歸在國內線底下。':
        "JAL's " + _efj_lk(FJ['why']['src'], _efj_ja('富士山どっち？')) + ' tool: we read its departure and arrival menus, and they '
        'list only 35 domestic Japanese airports, no overseas airports. The page itself sits in the domestic flights section.',
     'ANA 的空から見える景色のご案内，機場清單同樣全部是日本國內機場；ANA 自家圖解的標題也寫明是國內線航線。':
        "ANA's " + _efj_ja('空から見える景色のご案内') + ' (Views from the sky): its airport list is also domestic Japanese airports only, '
        "and the title of ANA's own diagram says it shows domestic routes.",
     '中華航空、長榮航空、星宇航空官網都查不到任何富士山座位說明。':
        'The websites of China Airlines, EVA Air and STARLUX Airlines have no Mt Fuji seat guidance at all.',
    }

    def _efj_t(zh, where):
        e = _EFJ_T.get(zh)
        if e is None:
            _en_todo.append(f'看富士山：{where}「{zh[:16]}」沒有英文')
        return e

    def _efj_city(x, where):
        if '到' in x:
            a, b = x.split('到', 1)
            if a in _EFJ_CITY and b in _EFJ_CITY:
                return f'{_EFJ_CITY[a]} to {_EFJ_CITY[b]}'
        elif x in _EFJ_CITY:
            return _EFJ_CITY[x]
        _en_todo.append(f'看富士山：{where}「{x}」沒有英文')
        return None

    def _efj_list(xs, where):
        return ', '.join(html.escape(e) for e in (_efj_city(x, where) for x in xs) if e)

    def _efj_group(g, where):
        d = _EFJ_DIR.get(g['dir'])
        if not d:
            _en_todo.append(f'看富士山：{where}方向「{g["dir"]}」沒有英文')
            return ''
        out = f'<h4>{html.escape(d)}</h4>'
        if g.get('all_left'):
            w = _efj_t(g['all_left_why'], where)
            return out + '<p class="lede"><b class="win">All on the left side.</b> ' + (w or '') + '</p>'
        bits = [(_EFJ_SIDE[zl], _efj_list(g[k], where)) for k, zl in (('left', '左側'), ('right', '右側'), ('none', '看不到'))
                if g.get(k)]
        out += ('<div class="tw"><table><tbody>'
                + ''.join(f'<tr><td><b>{l}</b></td><td class="nm">{v}</td></tr>' for l, v in bits if v)
                + '</tbody></table></div>')
        if g.get('none_why'):
            w = _efj_t(g['none_why'], where)
            if w:
                out += f'<p class="disc">{w}</p>'
        return out

    _efj_air = ''
    for a in FJ['airlines']:
        an = _EFJ_AIR.get(a['name'])
        if not an:
            _en_todo.append(f'看富士山：航空「{a["name"]}」沒有英文')
            continue
        note = _efj_t(a['note'], an)
        dis = _efj_t(a['disclaimer'], an) if a.get('disclaimer') else None
        sn = _EFJ_SRC.get(a['src_name'])
        if not sn:
            _en_todo.append(f'看富士山：出處「{a["src_name"]}」沒有英文')
        _efj_air += (f'<h3>{html.escape(an)}<span class="tag">{a["code"]}</span></h3>'
                     + (f'<p class="lede">{note}</p>' if note else '')
                     + ''.join(_efj_group(g, an) for g in a['groups'])
                     + (f'<p class="disc">{dis}</p>' if dis else '')
                     + (f'<p class="disc">Source: {_efj_lk(a["src"], sn)}, checked on {FJ["checked"]}.</p>' if sn else ''))

    _efj_mname = lambda m: _EN_MONTH[int(re.match(r'\d+', m).group()) - 1]
    _efj_best = (_efj_mname(_fjbest[0]), _fjbest[1])
    _efj_worst = (_efj_mname(_fjworst[0]), _fjworst[1])
    _efj_mon = ''.join(
        f'<tr><td><b>{_efj_mname(m)}</b></td>'
        f'<td class="{"win" if p >= 50 else ""}">{p}%</td>'
        f'<td class="nm">{"Best stretch of the year" if p >= 50 else ("Hardest to see" if p < 20 else "")}</td>'
        f'</tr>' for m, p in _SE['months'])
    _efj_hrs = []
    for i, (h, a, b) in enumerate(_SE['hours']):
        if h not in _EFJ_HOUR:
            _en_todo.append(f'看富士山：時段「{h}」沒有英文')
            continue
        _efj_hrs.append((i, _EFJ_HOUR[h], a, b))
    _efj_hour = ''.join(f'<tr><td><b>{h}</b></td><td class="{"win" if i == 0 else ""}">{a}%</td><td>{b}%</td></tr>'
                        for i, h, a, b in _efj_hrs)
    _efj_h0, _efj_h2 = _SE['hours'][0], _SE['hours'][2]
    _efj_h0n = _EFJ_HOUR.get(_efj_h0[0], _efj_h0[0])

    _efj_cf = ''
    for r, j, n in _CF['rows']:
        if r not in _EFJ_CFR or j not in _EFJ_SIDE or n not in _EFJ_SIDE:
            _en_todo.append(f'看富士山：打架表「{r[:16]}」沒有英文')
            continue
        _efj_cf += (f'<tr><td class="nm">{html.escape(_EFJ_CFR[r])}</td><td class="nm">{_EFJ_SIDE[j]}</td>'
                    f'<td class="nm">{_EFJ_SIDE[n]}</td></tr>')

    _efj_lt = ''
    for s, l, r, who in _LT['rows']:
        if who not in _EFJ_WHO:
            _en_todo.append(f'看富士山：座位字母「{who}」沒有英文')
            continue
        _efj_lt += (f'<tr><td><b>{html.escape(s.replace("｜", " | "))}</b></td><td class="win">{html.escape(l)}</td>'
                    f'<td><b>{html.escape(r)}</b></td><td class="nm">{html.escape(_EFJ_WHO[who])}</td></tr>')

    _efj_tips = ''
    for q, a in FJ['jl_tips']['rows']:
        if q not in _EFJ_TIPQ:
            _en_todo.append(f'看富士山：官方問答「{q}」沒有英文')
            continue
        _efj_tips += f'<tr><td><b>{html.escape(_EFJ_TIPQ[q][0])}</b></td><td class="nm">{html.escape(_EFJ_TIPQ[q][1])}</td></tr>'

    _efj_evi = []
    for e in _IN['evidence']:
        if e not in _EFJ_EVI:
            _en_todo.append(f'看富士山：國際線查證「{e[:16]}」沒有英文')
            continue
        _efj_evi.append(_EFJ_EVI[e])

    def _efj_p(zh, where, cls='lede', pre=''):
        e = _efj_t(zh, where)
        return f'<p class="{cls}">{pre}{e}</p>' if e else ''

    def _efj_b(zh, where):
        e = _efj_t(zh, where)
        return f'<div class="tldr"><ul><li><b>{e}</b></li></ul></div>' if e else ''

    _efj_ratio = round(_fjbest[1] / _fjworst[1])
    _efj_faq = [
        ('On an international flight into Tokyo, which side should I sit on?',
         "There's no official answer. We checked the official lookup tools of Japan Airlines and ANA and read their airport menus: "
         'they list only domestic Japanese airports, no overseas ones. The websites of China Airlines, EVA Air and STARLUX Airlines '
         'have no Mt Fuji seat guidance either.'),
        ('Is the flight back to Tokyo really a safer bet?',
         "On domestic flights, yes, and that's the airline's own statement. Japan Airlines' website says flights returning to Haneda "
         "from the west all pass south of Mt Fuji, so it's always visible from the left-side windows. It's the flight out of Haneda "
         "where it depends on which route you take. For international flights there's no official basis either."),
        ('Why do some guides say to always sit on the right when leaving Haneda?',
         "That's an oversimplification. Japan Airlines' website says there are six westbound routes near Haneda: with Mt Fuji as the "
         'dividing line, the four routes to the north give a view from the left side and the two to the south from the right side. '
         "So leaving Haneda, it depends on which route your flight takes; JAL's own route-by-route data for flights from Haneda shows "
         'left side, right side and not visible.'),
        ('Why do Japan Airlines and ANA give different answers?',
         'Because the two airlines fly different routes. For Haneda to Okayama, Takamatsu, Matsuyama, Yamaguchi Ube, Kitakyushu, '
         "Kumamoto and Oita, JAL says the flights pass almost directly over the mountain so you can't see it, while ANA says look left; "
         "for Kagoshima and Miyazaki back to Haneda it's the other way round. So saying 'on this route, sit on this side' doesn't "
         "work; check the airline you're actually flying."),
        ('Which month and time of day give the best chance of seeing Mt Fuji?',
         'Fuji City has observed the mountain at three fixed times every day since 1990. Over 35 years, the whole mountain was visible '
         f'at 8 am on {_SE["hours"][0][1]}% of days, at noon on {_SE["hours"][1][1]}% and at 4 pm on {_SE["hours"][2][1]}%, and 8 am '
         f'came out highest in every one of the 35 years. By month, {_efj_best[0]} is highest at {_efj_best[1]}% and {_efj_worst[0]} '
         f'lowest at only {_efj_worst[1]}%, about {_efj_ratio} times less. So early flights in winter have the best odds.'),
        ('If the forecast says sunny, will I see it?',
         'Not necessarily, and the difference is large. Fuji City notes that from May to September, even when it is sunny on the ground, '
         'Mt Fuji is often hidden by surrounding cloud or mist. Over 35 years, August had 582 sunny days but the whole mountain was '
         'visible on only 158, about 27%; December had 782 sunny days and the whole mountain was visible on 669, about 86%. '
         'On a sunny day, the hit rate in winter is three times that in summer.'),
        ('Should I sit in front of the wing or behind it?',
         "There's no official answer. Official sources only say to avoid seats directly over the wing. Japan Airlines' website says "
         'seats without windows and seats directly over the wing give a poor view outside, and that you can check which seats these are '
         "when choosing your seat. There's no general number for which rows the wing covers; even on the same aircraft type, such as "
         "the 787, airlines number their rows differently, so the only way is to look at your flight's actual seat map on the seat "
         'selection page when booking.'),
        ('Which letter is the right window seat?',
         'It depends on the airline; among the nine airlines checked, three systems exist. Japan Airlines, ANA, China Airlines, EVA Air '
         'and STARLUX Airlines use A B C with H J K, so the right window is K; Tigerair Taiwan, Peach, Jetstar Japan and StarFlyer use '
         'A B C with D E F, so it is F; Skymark Airlines uses A B C with F G H, so it is H. The left window is always A, with no '
         "exception among the nine airlines. So 'the right side is K' and 'the right side is F' are each only half right; check the "
         'airline first.'),
        ('Does a window seat always have a window?',
         'No. EVA Air publishes its windowless seat numbers: 72A and 72K on the 787-9, 53A and 53K on the 787-10, 25A and 25K on the '
         'A330-300. STARLUX has also published seats without a full window view: 3A, 3K, 7A and 7K on the A350-900, plus 11A and 11K '
         'on the A350-1000. These seats look like window seats on the seat map but have no window or only a partial view. Most other '
         "airlines don't publish this, so check the seat selection page yourself."),
    ]
    _efj_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _efj_faq]}, ensure_ascii=False)

    _efj_why_sn = _EFJ_SRC.get(FJ['why']['src_name'])
    _efj_se_sn = _EFJ_SRC.get(_SE['src_name'])
    _efj_tip_sn = _EFJ_SRC.get(FJ['jl_tips']['src_name'])
    for _x in (FJ['why']['src_name'], _SE['src_name'], FJ['jl_tips']['src_name']):
        if _x not in _EFJ_SRC:
            _en_todo.append(f'看富士山：出處「{_x}」沒有英文')
    _efj_dis = _efj_t(FJ['why']['disclaimer'], '航路')
    _efj_trap = _efj_t(_SE['trap'], '晴天')
    _efj_cav = _efj_t(_SE['caveat'], '資料來源')
    _efj_off = _efj_t(_SE['official_says'], '官方說法')
    _efj_jl = [_efj_t(FJ['wing']['official'], '機翼'), _efj_t(FJ['wing']['jl'], '機翼')]
    _efj_eva = _efj_t(FJ['wing']['eva'], '無窗座位')

    write('en/japan-flight-fuji/index.html',
      en_head('Mt Fuji from the Plane: Left or Right Seat? Route-by-Route Answers from JAL, ANA and Skymark',
              'Which side to sit on to see Mt Fuji from the plane: the official route-by-route left/right answers from Japan Airlines, '
              'ANA and Skymark, where JAL and ANA disagree, which seat letter is the window, and 35 years of Fuji City observations by '
              f'month and time of day (best {_efj_best[0]} {_efj_best[1]}%, worst {_efj_worst[0]} {_efj_worst[1]}%).',
              '/japan-flight-fuji/', '<script type="application/ld+json">' + _efj_ld + '</script>')
      + en_topnav('/japan-flight-fuji/')
      + '<h1>Seeing Mt Fuji from the plane: which flights, and which side to sit on</h1>'
      + "<p class=\"lede\">Many online guides say 'sit on the right when leaving Haneda'. But Japan Airlines' own route-by-route data "
        'gives three different results for flights from Haneda: left side, right side and <b>not visible at all</b>. '
        'This page uses only official airline information and official observation data.</p>'
      + f'<div class="today"><div class="tday">Checked on {FJ["checked"]}</div>'
        f'<div class="tans">Early flights in {_efj_best[0]} have the best odds; at {_efj_h0n} the whole mountain is visible on '
        f'{_efj_h0[1]}% of days</div>'
        f'<div class="tsub">At the same observation point, {_efj_worst[0]} is only {_efj_worst[1]}%, and the figure drops to '
        f'{_efj_h2[1]}% at 4 pm. Pick the month and time first, then the side.</div></div>'
      + '<h2>Check the route first, not the side</h2>'
      + _efj_p(FJ['why']['body'], '航路')
      + _efj_b(FJ['why']['key'], '航路')
      + (f'<p class="disc">Source: {_efj_lk(FJ["why"]["src"], _efj_why_sn)}. {_efj_dis or ""}</p>' if _efj_why_sn else '')
      + '<h2>International flights: no official guidance found</h2>'
      + '<p class="lede">For international flights into Japan, we found no official seat guidance for seeing Mt Fuji. '
        "There's no table in this section, because there's no official data to put in one. These are the places we checked.</p>"
      + '<div class="tldr"><ul>' + ''.join(f'<li>{e}</li>' for e in _efj_evi) + '</ul></div>'
      + _efj_p(_IN['why_vary'], '國際線', 'disc')
      + '<h2>Domestic flights in Japan: what three airlines say, route by route</h2>'
      + "<p class=\"lede\">Only what the airlines themselves publish. Use the section for the airline you're flying, because JAL and "
        'ANA give different answers on some routes; the reason is in the next section.</p>'
      + _efj_air
      + '<h2>Where Japan Airlines and ANA disagree</h2>'
      + _efj_p(_CF['body'], '打架')
      + '<div class="tw"><table><thead><tr><th>Route</th><th>Japan Airlines says</th>'
        '<th>ANA says</th></tr></thead><tbody>' + _efj_cf + '</tbody></table></div>'
      + _efj_b(_CF['how'], '打架')
      + '<h2>Which month and time of day give the best odds</h2>'
      + _efj_p(_SE['how'], '月份')
      + '<div class="tw"><table><thead><tr><th>Month</th><th>Whole mountain visible</th>'
        '<th>Note</th></tr></thead><tbody>' + _efj_mon + '</tbody></table></div>'
      + f'<p class="disc">Whole year: {_SE["year_rate"]}%. The city says: {_efj_off or ""}</p>'
      + '<div class="tw"><table><thead><tr><th>Time</th><th>Whole mountain visible</th>'
        '<th>Partly or fully visible</th></tr></thead><tbody>' + _efj_hour + '</tbody></table></div>'
      + _efj_p(_SE['hours_says'], '時段', 'disc')
      + (f'<div class="tldr"><ul><li><b>Sunny on the ground doesn\'t mean you\'ll see it.</b> {_efj_trap}</li></ul></div>'
         if _efj_trap else '')
      + (f'<p class="disc">Data source: {_efj_lk(_SE["src"], _efj_se_sn)}, checked on {FJ["checked"]}. {_efj_cav or ""}</p>'
         if _efj_se_sn else '')
      + '<h2>Seat letters: the left window is always A, the right window varies</h2>'
      + _efj_p(_LT['rule'], '座位字母')
      + _efj_b(_LT['warn'], '座位字母')
      + '<div class="tw"><table><thead><tr><th>Letters in a row</th><th>Left window</th><th>Right window</th>'
        '<th>Airlines</th></tr></thead><tbody>' + _efj_lt + '</tbody></table></div>'
      + _efj_p(_LT['note'], '座位字母')
      + _efj_p(_LT['attribution'], '座位字母', 'disc')
      + _efj_p(_LT['unverified'], '座位字母', 'disc')
      + "<h2>The wing blocks the view, but there's no general answer to which rows</h2>"
      + f'<p class="lede">{" ".join(x for x in _efj_jl if x)}</p>'
      + _efj_b(FJ['wing']['proof'], '機翼')
      + _efj_p(FJ['wing']['no_rows'], '機翼')
      + (f'<div class="tldr"><ul><li><b>A window seat doesn\'t always have a window.</b> {_efj_eva}</li></ul></div>'
         if _efj_eva else '')
      + '<h2>Other details from the official Q&amp;A</h2>'
      + '<div class="tw"><table><tbody>' + _efj_tips + '</tbody></table></div>'
      + (f'<p class="disc">Source: {_efj_lk(FJ["jl_tips"]["src"], _efj_tip_sn)}, checked on {FJ["checked"]}.</p>'
         if _efj_tip_sn else '')
      + faq_visible(_efj_faq, 'FAQ')
      + '<p class="disc">Routes are adjusted for the weather and air traffic control, and every airline includes this disclaimer, '
        "so the left and right answers above are what normally happens, not a guarantee. "
        f'Checked on {FJ["checked"]}.</p>'
      + en_foot())
    pages.append(('/en/japan-flight-fuji/', 0.6))
