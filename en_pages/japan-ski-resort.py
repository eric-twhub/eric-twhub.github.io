# page: /japan-ski-resort/ | Ski lift prices: early-bird tickets vs official on-site prices | Winter and seasonal events
# 雪場官網現場價英文版。資料同 skiresort.json；中文區塊沒有日期運算，英文也只照資料排。
# 英文翻譯以雪場的日文短名（n）、中文原句開頭對應；_ESR_OF 是翻譯當時整份 skiresort.json（不含 _ 開頭的說明欄）的雜湊，
# 中文改了建置會印「英文版待更新」，對不到的列英文頁先不放。
# 不放：台灣飛札幌機票、雪具託運互連；頁尾「不寫台幣」那句。
# KKday：中文頁的商品來自 ads.json 的頁面專屬版位（japan-ski-resort），英文頁在 FAQ 前放同四個商品的英文版位（_ESR_KK）。
if 'SR' in globals():
    _ESR_OF = '3cae76ba'
    _esr_h = hashlib.sha1(json.dumps({k: v for k, v in SR.items() if not k.startswith('_')}, ensure_ascii=False,
                                     sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _esr_h != _ESR_OF:
        _en_todo.append(f'雪場官網價：skiresort.json 改過（新雜湊 {_esr_h}），對照英文模組更新後改 _ESR_OF')

    _esr_sm = '<br><small style="color:var(--dim)">'

    def _esr_miss(what):
        _en_todo.append(f'雪場官網價：「{what[:20]}」沒有英文')

    _ESR_N = {
     'ノルンみなかみ': 'Norn Minakami', 'ホワイトピアたかす': 'Whitepia Takasu', '竜王': 'Ryuoo', '石打丸山': 'Ishiuchi Maruyama',
     'めいほう': 'Meiho', '立山山麓': 'Tateyama Sanroku', '佐久パラダ': 'Saku Parada', 'みやぎ蔵王えぼし': 'Miyagi Zao Eboshi',
     '白馬さのさか': 'Hakuba Sanosaka', '舞子': 'Maiko', '池の平アルペンブリック': 'Ikenotaira Alpen Blick', '富士見パノラマ': 'Fujimi Panorama',
     '福井和泉': 'Fukui Izumi', '天元台高原': 'Tengendai Kogen', 'だいくら': 'Daikura', '札幌国際': 'Sapporo Kokusai', 'キロロ': 'Kiroro',
     '札幌テイネ': 'Sapporo Teine', '星野リゾート トマム': 'Hoshino Resorts Tomamu', 'ルスツ': 'Rusutsu', 'ニセコアンヌプリ': 'Niseko Annupuri',
     'グラン・ヒラフ': 'Grand Hirafu', '富良野': 'Furano', 'サホロ': 'Sahoro', '網張温泉': 'Amihari Onsen', 'パルコール嬬恋': 'Palcall Tsumagoi',
     '赤倉観光': 'Akakura Kanko', 'ニノックス': 'Ninox', 'キューピットバレイ': 'Cupid Valley', '爺ガ岳': 'Jiigatake',
     '軽井沢スノーパーク': 'Karuizawa Snow Park', 'つがいけ': 'Tsugaike', '恐羅漢': 'Osorakan',
    }
    _ESR_PREF = {'群馬': 'Gunma', '岐阜': 'Gifu', '長野': 'Nagano', '新潟': 'Niigata', '富山': 'Toyama', '福井': 'Fukui', '宮城': 'Miyagi',
                 '山形': 'Yamagata', '福島': 'Fukushima', '岩手': 'Iwate', '広島': 'Hiroshima', '北海道': 'Hokkaido',
                 '占冠村': 'Shimukappu', '札幌市': 'Sapporo', '留寿都村': 'Rusutsu', '赤井川村': 'Akaigawa', 'ニセコ町': 'Niseko'}

    def _esr_nm(n):
        e = _ESR_N.get(n)
        if not e:
            _esr_miss(n)
        return e

    def _esr_y(v):
        return f'¥{v:,}' if v else ''

    def _esr_dep(v):
        if v is None:
            return '<span class="nm"><small>Not found on the official site</small></span>'
        return 'None (stated)' if v == 0 else f'¥{v:,}'

    _ESR_FIND = {
     'ノルンみなかみ': ('Opening price (オープニング料金), Dec 18 to 20, 2026',
        'On the three opening days, the official on-site price is ¥900 less than the early-bird ticket. If your trip falls on those days, '
        'the early-bird ticket costs you more.'),
     'ホワイトピアたかす': ('Half-price day (半額デー): every Friday from Nov 28 to Mar 28 (except Jan 1)',
        'Every Friday, buying on site is ¥1,000 cheaper than the early-bird ticket, and the season has more than ten Fridays. This early-bird ticket '
        'is on sale until Mar 28, 2027, so you can buy it all season, but all season there are Fridays cheaper than it.'),
     '竜王': ('Weekdays in early season (初滑り, Dec 5 to 18) and spring skiing (春スキー, Mar 23 to closing)',
        'The early-bird ticket saves only ¥200, and the official site charges a separate ¥500 deposit for the IC card. Count the deposit and buying '
        "on site comes out cheaper. The deposit is refunded when you return the card, though, so it isn't a pure cost."),
     '石打丸山': ('Advance web (domestic) flex-time 1-day ticket (事前WEB（国内）), the lowest tier of its variable pricing',
        "The official site's own online advance sales use day-by-day variable prices from ¥5,200 to ¥6,800. The lowest tier is ¥600 cheaper than "
        "the early-bird ticket, the highest ¥1,000 more. The official site doesn't publish which day falls in which tier."),
    }
    _ESR_HON = {
     '舞子': ('Opens Dec 19, 2026 (planned); closing date not found on the official site',
        'The official site has a single price, ¥7,300, so the early-bird ticket really does save ¥2,700'),
     '竜王': ('Dec 5, 2026 (planned) to Apr 4, 2027', 'Weekdays in early season and spring skiing are only ¥4,700, so the early-bird saves just ¥200'),
     '富士見パノラマ': ('Dec 12, 2026 to Apr 4, 2027',
        "The official site also sells its own early-bird ticket for ¥4,500 (Sep 12 to Oct 31), the same as the retailer's"),
     '佐久パラダ': ('Not found on the official site; the resort says 2026-27 information is being prepared',
        'Official super early-bird ¥4,000 (Sep 1 to Oct 31) and early-bird ¥5,000 (Nov 1 to 30); the retailer sells at the super early-bird price'),
     'ノルンみなかみ': ('Dec 18, 2026 to late March 2027 (planned)',
        'On the three opening days, Dec 18 to 20, the on-site price is ¥3,800, ¥900 less than the early-bird. Prices stated as tax-included'),
     '池の平アルペンブリック': ('Opens Dec 19, 2026; closing date not found on the official site',
        "Prices stated as tax-included. There's also a ¥6,900 ticket for holders of a My Number Card (マイナンバーカード)"),
     '石打丸山': ('Dec 18, 2026 to Apr 4, 2027',
        'The official site has four prices; the advance web (domestic) ticket varies day by day from ¥5,200 to ¥6,800'),
     'めいほう': ('Not found on the official site', 'Weekdays ¥5,300; peak days ¥6,300 (December, January, March, April) and ¥6,500 (February)'),
     'ホワイトピアたかす': ('Nov 28, 2026 (planned) to Mar 28, 2027', 'Half-price Fridays at ¥2,800, ¥1,000 less than the early-bird'),
     '立山山麓': ('Not found on the official site',
        'The columns in the official price list are unclear; weekday ¥5,000 and holiday ¥5,400 were read from the order of the text'),
     '福井和泉': ('Not found on the official site',
        'The official site says weekend-and-holiday prices apply from Dec 29 to Jan 4, but its price list shows only one price'),
     '白馬さのさか': ('Dec 18, 2026 to Mar 22, 2027 (planned)', 'The official online advance price is ¥5,300; the early-bird is only ¥400 less'),
     'みやぎ蔵王えぼし': ('Not found on the official site; the resort says 2026-27 information will be updated in November',
        "The resort's own advance price, ¥4,400 (Aug 29 to Nov 30), is the same as the retailer's. The deposit is from last season's page"),
     '天元台高原': ('Nov 28, 2026 to May 5, 2027',
        "The full official price list couldn't be read as text; ¥6,000 is the regular price taken from the season pass description"),
     'だいくら': ('Not found on the official site',
        "The official price list doesn't give a season, so it can't be confirmed as 2026-27. Nango wasn't checked"),
    }
    _ESR_KIND = {'最高的那一格': 'The highest box', '中間那一格': 'A middle box', '四種票裡的一種': 'One of four ticket types',
                 '兩種票裡的窗口價': 'The counter price, of two ticket types', '官網只有單一價': 'The official site has one price',
                 '官網的常規期間價': 'The official regular-season price'}
    _ESR_BASE = {
     'めいほう': ('Official: weekdays ¥5,300, peak days (Dec, Jan, Mar, Apr) ¥6,300, peak days (Feb) ¥6,500',
        'The early-bird ¥4,400 is 32% off the February peak price, but only 17% off the weekday price'),
     '立山山麓': ('Official: weekdays ¥5,000, holidays ¥5,400', 'The early-bird ¥4,200 is 22% off the holiday price and 16% off the weekday price'),
     '佐久パラダ': ('Official regular season: weekdays ¥5,600, weekends and holidays ¥5,900',
        "The retailer's ¥4,000 is the resort's own super early-bird price (Sep 1 to Oct 31): the same price"),
     'みやぎ蔵王えぼし': ("The official 2026-27 notice says 'regular adult 1-day ticket (weekends and holidays) ¥6,200 → ¥4,400'. "
                   "Last season's page said weekdays ¥5,700, holidays ¥6,000",
        "The retailer's ¥4,400 is the resort's own advance price (Aug 29 to Nov 30): the same price"),
     '竜王': ('Official regular season: weekdays ¥6,000, weekends and holidays ¥6,200; early season and spring skiing: weekdays ¥4,700, '
             'weekends and holidays ¥4,900', 'Neither the highest nor the lowest price'),
     '石打丸山': ('Official: flex-time 1-day ticket at the counter ¥8,500, all-day 1-day ticket at the counter ¥9,400, advance web (general) ¥7,900, '
              'advance web (domestic) varying from ¥5,200 to ¥6,800', "It's the counter price of the shorter ticket"),
     '白馬さのさか': ('Official: counter ¥5,700, online advance ¥5,300',
        'The early-bird ¥4,900 is 14% off the counter price and 8% off the official online price'),
     '舞子': ('Official 1-day ticket ¥7,300', 'The same on both sides'),
     '池の平アルペンブリック': ('Official 1-day ticket ¥7,400; also ¥6,900 for My Number Card holders', 'The same on both sides'),
     '富士見パノラマ': ('Official 1-day ticket ¥6,000 all season; the resort also sells its own early-bird at ¥4,500 (Sep 12 to Oct 31)',
        "The retailer's ¥4,500 is the same as the resort's own early-bird"),
     'ホワイトピアたかす': ('Official: ¥5,600 both in the opening period (Nov 28 to Dec 13) and after (Dec 14 to Mar 28); also half-price Fridays at ¥2,800',
        'The same on both sides, but the official Friday half price is cheaper than the early-bird'),
     '福井和泉': ('Official 1-day ticket ¥5,200', 'The same on both sides'),
     '天元台高原': ('Official passport 1-day ticket (パスポート一日券), regular price ¥6,000',
        "The same on both sides. The full official price list is an image or loads separately, so its text couldn't be read"),
     'だいくら': ("Official 1-day ticket ¥5,500, but the list gives no season, so it can't be confirmed as 2026-27", 'The same on both sides'),
     'ノルンみなかみ': ("Official: opening (Dec 18 to 20) ¥3,800; regular ¥6,300, but that row is labelled with last season's dates, Dec 22, 2025 to Mar 22, 2026",
        "The resort itself says the page partly shows last season's information"),
    }
    _ESR_DEP = {
     '竜王': 'The official site says a ¥500 IC card deposit (cash) is required',
     '池の平アルペンブリック': "The official site says it's refunded when you return the card",
     'めいほう': "The official site says it's refunded when you return the card",
     'ホワイトピアたかす': 'The official site says no refund if the card is damaged, bent or lost',
     '札幌国際': "The official site says it's refunded when you return the card",
     'キロロ': 'The official English page says refundable',
     'みやぎ蔵王えぼし': "From last season's page; the resort says 2026-27 information will be updated in November",
     '札幌テイネ': 'The official site says there is no deposit',
     '星野リゾート トマム': 'The official site says there is no deposit, and you can keep the card',
     '石打丸山': "The official site says IC cards are sold for ¥500 at the central entrance; that's a price, not a deposit, and whether it's refunded isn't stated",
    }
    _esr_nofound = 'No early-bird day ticket found on the official site'
    _ESR_HKD = {
     '星野リゾート トマム': (_esr_nofound, 'Early-bird season pass, Oct 1 to Nov 30: ¥76,000 against ¥98,000 regular'),
     '札幌テイネ': (_esr_nofound, 'Early-bird season pass (valid at four Kamori resorts), until Nov 3'),
     '札幌国際': (_esr_nofound, "The season pass page wasn't read; not found on the official site"),
     'ルスツ': (_esr_nofound + ". There's an advance 25-hour ticket, but that isn't a 1-day ticket",
              'Early-bird season pass K-WINTER PASS until Nov 3: ¥95,000 against ¥119,000 regular'),
     'キロロ': (_esr_nofound, 'Early-bird season pass, Sep 1 to Dec 13: ¥72,000 against ¥103,000 regular'),
    }
    _ESR_PLAB = {
     'アーリーシーズン 12/1–12/20': 'Early season, Dec 1 to 20', '一般期間': 'Regular period', 'スプリング 3/29–4/5': 'Spring, Mar 29 to Apr 5',
     '初すべり 開幕–12/18': 'Early season, opening to Dec 18', 'レギュラー 12/19–3/7': 'Regular, Dec 19 to Mar 7',
     '春スキー 3/8–3/28': 'Spring skiing, Mar 8 to 28', '特別春スキー 3/29–5/5': 'Special spring skiing, Mar 29 to May 5',
     '通常 11/20–3/31': 'Regular, Nov 20 to Mar 31', 'スプリング 4/1–5/5': 'Spring, Apr 1 to May 5',
     '初滑り① 11/28–12/11': 'Early season 1, Nov 28 to Dec 11', '初滑り② 12/12–12/18': 'Early season 2, Dec 12 to 18',
     'レギュラー 12/19–3/14': 'Regular, Dec 19 to Mar 14', '春スキー 3/15–3/31': 'Spring skiing, Mar 15 to 31',
     'EARLY／SPRING 11/28–12/11、4/12–5/5': 'EARLY/SPRING, Nov 28 to Dec 11 and Apr 12 to May 5', 'HIGH 12/12–4/11': 'HIGH, Dec 12 to Apr 11',
    }
    _ESR_HKT = {
     '星野リゾート トマム': ('Dec 1, 2026 to Apr 5, 2027', 'Direct bus from New Chitose, ¥6,000 (booking required, by 18:00 the day before)',
        "The official site has two price tables, ¥9,200 and ¥9,500, and doesn't make clear which is the online price and which the counter price"),
     '札幌テイネ': ('Nov 21, 2026 (planned) to May 5, 2027',
        'No direct bus from New Chitose. JR to Teine Station (51 minutes at the fastest, ¥1,400), then a bus, 16 minutes, ¥1,000',
        "These are online advance prices; counter prices are ¥1,000 more each. The official site says there's no IC card deposit"),
     '札幌国際': ('Nov 20, 2026 (planned) to May 5, 2027',
        "Buses need booking, and the official site warns you may not get on the return bus without one. Fares are in an image that couldn't be read",
        'These are online prices; counter prices are ¥7,000 and ¥6,500. The official site says prices include tax'),
     'ルスツ': ('Operating period not stated on the official site; the periods shown are for tickets',
        'Big Lands bus (ビッグランズ号) from New Chitose, 120 minutes: ¥5,000 booked online, ¥5,500 otherwise; book 7 days ahead',
        'The regular-season counter price is ¥16,700 and the online price ¥13,200, ¥3,500 apart. The official site says early-season tickets are only sold at the counter'),
     'キロロ': ('Nov 28, 2026 to May 5, 2027 (planned)',
        'No direct bus from New Chitose in 2026-27. The official site lists routes from Otaru, Sapporo and Niseko',
        'The official English page says prices include tax. Buying online saves up to 5%'),
     'ニセコアンヌプリ': ('Nov 28, 2026 (planned) to May 5, 2027, split into five periods on the official site',
        "The official site says about 3 hours from New Chitose; fares and the winter timetable weren't found on the official site",
        'The official lift price page returned HTTP 404, so this row has no prices'),
    }
    _ESR_CON = {
     '舞子': ('The overview says 26 runs in total (全26コース)', 'The three areas list 14, 5 and 8, which adds up to 27',
            "The same page says the information shown is from last season"),
     '竜王': ('The heading says the longest run is about 6,000 m', 'The longest run in the course table is 1,370 m',
            "6,000 m may be several runs skied in a row, but the official site doesn't say"),
     '富士見パノラマ': ('The facility overview says 7 runs and a maximum gradient of 27 degrees',
        'The course page lists 8 items, A to H, and gives Linden (リンデン) a maximum gradient of 29 degrees',
        "Neither number matches. The map file on the course page is named for last season"),
     'ノルンみなかみ': ('Says the longest run is 2 km (C to D)', 'The longest single run, D, is 1,080 m',
        "2 km is probably C and D skied in a row, but the official site doesn't say so"),
     '池の平アルペンブリック': ("The introduction says 'a 4 km cruise'", 'The longest of its 16 runs is 1,800 m',
        "The official site doesn't explain how 4 km is measured"),
     'ホワイトピアたかす': ('The price page says 13 runs in total', 'The course page lists 15', 'The two pages differ'),
     '立山山麓': ('The headings for both areas, Raicho Valley (らいちょうバレー) and Gokurakuzaka (極楽坂), say the longest run is 3,000 m',
              'The longest runs in the two tables are 2,000 m and 1,500 m', 'Neither area matches'),
     'みやぎ蔵王えぼし': ("The features section says '10 varied runs'", 'The difficulty table lists 5 + 4 + 3, 12 in all',
        "The resort says the whole winter page is last season's information, to be updated for 2026-27 in November"),
     '天元台高原': ("Says 'a 6,000 m downhill'", 'The Yunodaira course (湯の平コース) is described as 3,000 m long',
        "The official site doesn't explain how the two relate"),
     '札幌国際': ('The page header says the longest run is 3.6 km, with 7 runs in total', 'The longest run in the course table is 2.4 km',
        'The descriptions of both the Rinkan and Märchen runs (林間, メルヘン) say 3.6 km, but the table gives 1.2 km and 2.4 km'),
     'キロロ': ('A widget on the home page says 10 lifts and 24 runs', 'The status list says 9 and 22',
        "Both lists are marked 'Last updated 2023-04-13', so neither can be taken as this season's numbers"),
    }
    _ESR_UR = {'網域解析失敗': "Domain didn't resolve", 'TLS 憑證與網域不符': "TLS certificate didn't match the domain", 'HTTP 503': 'HTTP 503',
               '站方公告維護中，暫停公開': 'The site said it was under maintenance and not public', 'HTTP 503，兩次都是': 'HTTP 503, twice',
               '回應成功但頁面內容幾乎是空的': 'Responded, but the page was almost empty', 'TLS 憑證過期': 'TLS certificate expired'}
    _ESR_UNV = [
     ('官網價與早鳥價的查證日不同', 'The official and early-bird prices were checked on different dates: early-bird and retailer list prices on Sep 28, 2026, '
                          'official prices on Oct 22, 2026. Whether the retailer changed its prices in between was not rechecked.'),
     ('本站沒有查到售票通路對', "The retailer's definition of 'suggested retail price' couldn't be found, so how it's chosen is unknown. "
                       'The tables only put the two sets of numbers side by side.'),
     ('多數雪場的官網沒有寫價格含不含稅', "Most official sites don't say whether prices include tax. Only four state that they do: Norn Minakami, "
                            'Ikenotaira Alpen Blick, Sapporo Kokusai and Kiroro.'),
     ('立山山麓 的官網價目表', "The columns in Tateyama Sanroku's official price list are unclear: weekday ¥5,000 and holiday ¥5,400 were read from the "
                     "order of the text, not from labels on the official site."),
     ('天元台高原 的完整料金表', "Tengendai Kogen's full price list is an image or loads separately; the only figure that could be read is the regular "
                      'price of ¥6,000 mentioned in the season pass description.'),
     ('だいくら 的價目表沒有標年度', "Daikura's price list gives no season, so it can't be confirmed as 2026-27. Nango wasn't checked."),
     ('有 12 個雪場的官網', "12 resorts' official sites couldn't be opened on Oct 22, 2026, so their rows have no official prices."),
     ('雪場的接駁巴士', "Most resorts' shuttle bus pages only show last season's timetable, or put the timetable in an image. 2026-27 schedules and "
                  'fares were not found on most official sites.'),
     ('本頁只比一日券', 'This page only compares 1-day tickets. Season passes, hour tickets, multi-day tickets and multi-resort passes are not covered.'),
    ]
    _ESR_FAQ = {
     '早鳥票到底該不該買？': ('Should I buy early-bird lift tickets at all?',
        "First know which period you'll go in. Most official sites split the season into early season (初滑り), regular and spring skiing (春スキー), "
        'and the price gaps between them are bigger than early-bird discounts. If your trip falls in the cheaper periods, an early-bird ticket may not '
        'be worth it. If it falls in peak season, the early-bird ticket is usually cheaper.'),
     '為什麼同一張早鳥票，折扣率看起來差很多？': ('Why do early-bird discounts look so different from one ticket to another?',
        "Because which box in the official price list the retailer's 'list price' matches differs from resort to resort. Of the 15 Honshu resorts "
        'checked, 4 use the highest box and 7 only have one official price anyway. Those using the highest box naturally show a better-looking discount.'),
     'IC 卡保證金要算進成本嗎？': ('Should I count the IC card deposit as a cost?',
        "If it's refunded when you return the card, it isn't a pure cost, but you pay it up front. 6 resorts clearly charge ¥500 and 2 clearly "
        "charge nothing; the rest don't say. Early-bird prices from retailers usually don't show it."),
     '北海道為什麼買不到早鳥票？': ("Why can't I buy early-bird tickets for Hokkaido?",
        "Of 5 Hokkaido resorts' official sites checked, none sells an early-bird day ticket, but 4 sell early-bird season passes. Hokkaido cuts prices "
        "through period pricing: Kiroro's EARLY/SPRING period is ¥3,400 cheaper than peak, and Rusutsu's first early-season price is ¥8,800 cheaper "
        'than its peak counter price, with no need to buy in advance.'),
     '官網寫的雪道數和最長距離可以信嗎？': ('Can I trust the number of runs and the longest run on official sites?',
        "Of the 21 resorts whose sites could be read, 11 give two sets of numbers on their own sites: for example, the total doesn't match the sum "
        "of the areas, or the longest run in the heading doesn't match the course table. Both are listed here. When you compare resorts by these "
        'two numbers, you may be comparing two different ways of measuring.'),
     '為什麼有些雪場整列沒有價格？': ('Why do some resorts have no prices at all?',
        "Those 12 resorts' official sites couldn't be opened on Oct 22, 2026; 6 of them had domains that didn't resolve. Aggregator sites list prices "
        "for them, but those figures can't be traced back to an official source, so they aren't used. 'Not found' and 'no such price' are two different things."),
    }

    def _esr_rows(rows, table, fn):
        out = ''
        for r in rows:
            nm = _esr_nm(r['n'])
            e = table.get(r['n'])
            if not nm or not e:
                if nm:
                    _esr_miss(r['n'])
                continue
            out += fn(r, nm, e)
        return out

    def _esr_pf(p):
        e = _ESR_PREF.get(p)
        if e is None:
            _esr_miss(p)
            return ''
        return e

    def _esr_diff(r):
        gap = r['early'] - r['site']
        return ('win', f'¥{gap:,} cheaper on site') if gap > 0 else ('lose', f'Early-bird ¥{-gap:,} cheaper')

    def _esr_find_row(r, nm, e):
        cls, txt = _esr_diff(r)
        return (f'<tr><td><b>{html.escape(nm)}</b>{_esr_sm}{_esr_pf(r["pref"])} · {html.escape(r["jp"])}</small></td>'
                f'<td>{_esr_y(r["early"])}</td><td><b>{_esr_y(r["site"])}</b>{_esr_sm}{html.escape(e[0])}</small></td>'
                f'<td class="{cls}"><b>{txt}</b></td><td>{html.escape(e[1])}</td></tr>')

    def _esr_hon_row(r, nm, e):
        rng = _esr_y(r['lo']) + ((' to ' + _esr_y(r['hi'])) if r['hi'] != r['lo'] else '')
        return (f'<tr><td><b>{html.escape(nm)}</b>{_esr_sm}{_esr_pf(r["pref"])} · {html.escape(r["jp"])}</small></td>'
                f'<td><b>{_esr_y(r["early"])}</b></td><td>{_esr_y(r["chan"])}</td>'
                f'<td class="{"win" if r["lo"] < r["early"] else ""}">{rng}</td><td>{_esr_dep(r["dep"])}</td>'
                f'<td class="nm"><small>{html.escape(e[0])}</small></td><td>{html.escape(e[1])}</td></tr>')

    def _esr_base_row(r, nm, e):
        k = _ESR_KIND.get(r['kind'])
        if not k:
            _esr_miss(r['kind'])
            return ''
        return (f'<tr><td><b>{html.escape(nm)}</b></td><td>{_esr_y(r["chan"])}</td><td class="nm">{html.escape(k)}</td>'
                f'<td>{html.escape(e[0])}</td><td>{html.escape(e[1])}</td></tr>')

    def _esr_dep_row(r, nm, e):
        return f'<tr><td><b>{html.escape(nm)}</b></td><td>{_esr_dep(r["yen"])}</td><td>{html.escape(e)}</td></tr>'

    def _esr_hkd_row(r, nm, e):
        return f'<tr><td><b>{html.escape(nm)}</b></td><td class="lose">{html.escape(e[0])}</td><td>{html.escape(e[1])}</td></tr>'

    def _esr_hk_row(r, nm, e):
        ps = []
        for lab, v in r['p']:
            el = _ESR_PLAB.get(lab)
            if not el:
                _esr_miss(lab)
                continue
            ps.append(f'{html.escape(el)}: <b>{_esr_y(v)}</b>')
        return (f'<tr><td><b>{html.escape(nm)}</b>{_esr_sm}{_esr_pf(r["pref"])}</small></td>'
                f'<td>' + ('<br>'.join(ps) or '<span class="nm">Not found on the official site</span>') + '</td>'
                f'<td>{_esr_dep(r["dep"])}</td><td class="nm"><small>{html.escape(e[0])}</small></td>'
                f'<td>{html.escape(e[1])}</td><td>{html.escape(e[2])}</td></tr>')

    def _esr_con_row(r, nm, e):
        return (f'<tr><td><b>{html.escape(nm)}</b></td><td>{html.escape(e[0])}</td><td>{html.escape(e[1])}</td>'
                f'<td>{html.escape(e[2])}</td></tr>')

    _esr_un = ''
    for _r in SR['unreachable']['rows']:
        _nm, _w = _esr_nm(_r['n']), _ESR_UR.get(_r['why'])
        if not _nm or not _w:
            if _nm:
                _esr_miss(_r['why'])
            continue
        _esr_un += (f'<tr><td><b>{html.escape(_nm)}</b>{_esr_sm}{_esr_pf(_r["pref"])}</small></td>'
                    f'<td class="nm"><small>{html.escape(_r["url"])}</small></td><td>{html.escape(_w)}</td></tr>')

    _esr_unv = ''
    for _x in SR['unverified']:
        _hit = [e for p, e in _ESR_UNV if _x.startswith(p)]
        if not _hit:
            _esr_miss(_x)
            continue
        _esr_unv += f'<li>{html.escape(_hit[0])}</li>'

    _esr_faq = []
    for _q, _a in SR['faq']:
        _e = _ESR_FAQ.get(_q)
        if not _e:
            _esr_miss(_q)
            continue
        _esr_faq.append(_e)
    _esr_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _esr_faq]}, ensure_ascii=False)

    _ESR_KK = [{'provider': 'kkday', 'id': i, 'url': f'https://www.kkday.com/en/product/{i}', 'name': n, 'area': a, 'note': ''} for i, n, a in (
        ('152445', 'Sapporo Kokusai ski day tour, rental optional', 'From Sapporo'),
        ('634994', 'Private ski lessons at Sapporo Kokusai or Sapporo Teine (English available)', 'Sapporo'),
        ('531288', 'Ski lessons at Nozawa Onsen', 'Nagano'),
        ('4035', 'Biwako Valley ski day trip', 'From Osaka or Kyoto'))]

    _ESR_H = {'finding': 'Four early-bird tickets that cost more than the official on-site price',
              'honshu': '15 resorts on Honshu: early-bird price against official on-site price',
              'base': "Which box in the price list the retailer's 'list price' is",
              'deposit': "IC card deposits: a cost you don't see",
              'hokkaido': 'Hokkaido: no early-bird day tickets, but early-bird season passes',
              'contradict': 'More than half of the readable official sites give conflicting numbers',
              'unreachable': "12 official sites that couldn't be opened on the day"}

    def _esr_h2(k):
        return f'<h2 id="{_hid(_ESR_H[k])}">{html.escape(_ESR_H[k])}</h2>'

    _esr_ck = datetime.date.fromisoformat(SR['checked'])
    _esr_ckt = f'{_EN_MON[_esr_ck.month - 1]} {_esr_ck.day}, {_esr_ck.year}'

    _esr_html = (
      en_head("Are Early-bird Ski Lift Tickets Really Cheaper? Official On-site Prices at 33 Japanese Ski Resorts, Checked One by One",
              "The price lists on ski resorts' own official sites, next to the list prices early-bird retailers quote. At least four resorts' early-bird "
              "tickets cost more than some of the resort's own tickets, and which box in the official price list the retailer's 'list price' matches "
              'differs from resort to resort.',
              '/japan-ski-resort/', '<script type="application/ld+json">' + _esr_ld + '</script>')
      + en_topnav('/japan-ski-resort/')
      + '<h1>Are early-bird lift tickets really cheaper?</h1>'
      + '<p class="lede">The discounts on early-bird lift ticket pages are calculated from the retailer\'s \'suggested retail price\' (希望小売価格). '
        'This page swaps that number for the on-site prices each resort publishes on its own official site, and compares again.</p>'
      + f'<div class="today"><div class="tday">Official prices checked on {_esr_ckt} · {html.escape(SR["season"])} season</div>'
        "<div class=\"tans\">Not always. Of 21 resorts whose official sites could be read, at least four sold early-bird tickets that cost more than "
        "some of the resort's own tickets.</div>"
        "<div class=\"tsub\">Which box in the resort's price list the retailer's 'list price' matches differs from resort to resort.</div></div>"

      + _esr_h2('finding')
      + '<p class="lede">Every official price below is copied from the resort\'s own price list, and every early-bird price from SURF&amp;SNOW. '
        'They were checked on different dates: early-bird prices on Sep 28, 2026, official prices on Oct 22, 2026.</p>'
      + '<div class="tw"><table><thead><tr><th>Resort</th><th>Early-bird</th><th>Cheaper official ticket</th><th>Difference</th>'
        "<th>What's going on</th></tr></thead><tbody>" + _esr_rows(SR['finding']['rows'], _ESR_FIND, _esr_find_row) + '</tbody></table></div>'
      + "<p class=\"disc\">These four aren't the only ones, just the ones where the gap is clear enough to compare directly. "
        'The other resorts are in the big table below.</p>'

      + _esr_h2('honshu')
      + '<p class="lede">Early-bird and retailer list prices were checked on Sep 28, 2026, official prices on Oct 22, 2026. Where the official site '
        'has different prices by period, or for weekdays and holidays, the lowest and highest are shown.</p>'
      + '<div class="tw"><table><thead><tr><th>Resort</th><th>Early-bird</th><th>Retailer\'s list price</th><th>Official on-site price</th>'
        '<th>IC card deposit</th><th>Season</th><th>Notes</th></tr></thead><tbody>'
      + _esr_rows(SR['honshu']['rows'], _ESR_HON, _esr_hon_row) + '</tbody></table></div>'

      + _esr_h2('base')
      + "<p class=\"lede\">Of the 15 Honshu resorts whose price lists could be found on their official sites, the retailer's list price matched the "
        'official prices in four different ways. That directly changes how attractive the discount looks.</p>'
      + '<div class="tw"><table><thead><tr><th>Resort</th><th>Retailer\'s list price</th><th>Which box it is</th><th>Full official price list</th>'
        '<th>So</th></tr></thead><tbody>' + _esr_rows(SR['base']['rows'], _ESR_BASE, _esr_base_row) + '</tbody></table></div>'
      + '<div class="tldr"><ul><li><b>Four kinds of match: the highest box for 4 resorts, a middle box or one ticket type for 3, a single official price '
        "for 7, and a box labelled with last season's dates for 1.</b></li></ul></div>"
      + "<p class=\"disc\">The retailer's definition of 'suggested retail price', and how it is chosen, couldn't be found. The table only puts the two sets "
        "of numbers side by side, without guessing at the retailer's intentions.</p>"

      + _esr_h2('deposit')
      + "<p class=\"lede\">At most resorts the lift ticket is an IC card, with a separate deposit that's refunded when you return it. Early-bird prices from "
        "retailers usually don't show it.</p>"
      + '<div class="tw"><table><thead><tr><th>Resort</th><th>Deposit</th><th>What the official site says</th></tr></thead><tbody>'
      + _esr_rows(SR['deposit']['rows'], _ESR_DEP, _esr_dep_row) + '</tbody></table></div>'
      + "<p class=\"disc\">The official sites of Maiko, Fujimi Panorama, Saku Parada, Norn Minakami, Tateyama Sanroku, Fukui Izumi, Hakuba Sanosaka, "
        "Tengendai Kogen, Daikura, Rusutsu and Niseko Annupuri don't mention a deposit. That means not found on the official site, not confirmed as none.</p>"

      + _esr_h2('hokkaido')
      + '<p class="lede">Earlier checks found almost no Hokkaido tickets at early-bird retailers, which raised the question of whether the resorts sell '
        'them on their own sites instead. Checking the official sites one by one, the answer is no.</p>'
      + '<div class="tw"><table><thead><tr><th>Resort</th><th>Early-bird day ticket</th><th>Early-bird season pass</th></tr></thead><tbody>'
      + _esr_rows(SR['hokkaido']['rows'], _ESR_HKD, _esr_hkd_row) + '</tbody></table></div>'
      + '<div class="tldr"><ul><li><b>None of the five Hokkaido resorts that could be checked sells an early-bird day ticket on its official site, but '
        'four sell early-bird season passes. So in Hokkaido, early-bird pricing is a season pass market, not a day ticket market. If you want to cut '
        "your daily cost with an early-bird ticket, Hokkaido doesn't offer that option.</b></li></ul></div>"
      + "<p class=\"lede\">Hokkaido resorts cut prices with period pricing and online prices instead. Sapporo Teine's early-season online price of ¥8,400 "
        "is less than its peak online price of ¥8,800; Kiroro's EARLY/SPRING price of ¥5,800 is ¥3,400 less than its peak ¥9,200; Rusutsu's first "
        'early-season price of ¥7,900 is ¥8,800 less than its peak counter price of ¥16,700. Those gaps are much bigger than early-bird discounts on '
        "Honshu, and you don't have to buy in advance.</p>"
      + "<p class=\"disc\">Grand Hirafu's official site returned HTTP 503 twice, Furano's returned an almost empty page, Sahoro's certificate had "
        "expired, and Niseko Annupuri's lift price page returned 404, so whether these four sell early-bird day tickets couldn't be confirmed. "
        "The 'none' above covers only the five that could be checked.</p>"
      + '<h3>6 resorts in Hokkaido: official period pricing</h3>'
      + '<p class="lede">Hokkaido has no early-bird day tickets; prices come down through period pricing and online prices. '
        'Everything below is the official price.</p>'
      + '<div class="tw"><table><thead><tr><th>Resort</th><th>Official prices</th><th>IC card deposit</th><th>Season</th>'
        '<th>From New Chitose Airport</th><th>Notes</th></tr></thead><tbody>'
      + _esr_rows(SR['hokkaido_table']['rows'], _ESR_HKT, _esr_hk_row) + '</tbody></table></div>'

      + _esr_h2('contradict')
      + '<p class="lede">The number of runs and the longest run are the two figures most often quoted from ski resort pages. Reading the pages one by '
        'one, 11 of the 21 resorts that could be checked give two different sets of numbers on their own sites. Both are listed here, without trying '
        'to reconcile them.</p>'
      + '<div class="tw"><table><thead><tr><th>Resort</th><th>The official site says</th><th>It also says</th><th>Notes</th></tr></thead><tbody>'
      + _esr_rows(SR['contradict']['rows'], _ESR_CON, _esr_con_row) + '</tbody></table></div>'
      + '<p class="lede">No conflicts found at Sapporo Teine (15 runs, longest about 6 km, area totals match), Hoshino Resorts Tomamu (29 runs, '
        'longest 4,200 m), Meiho (12 runs, longest 5,000 m) or Daikura (12 runs, longest 1,500 m).</p>'
      + "<div class=\"tldr\"><ul><li><b>This isn't about picking holes in the resorts. It means that when you compare resorts by these two numbers, "
        'you may be comparing two different ways of measuring.</b></li></ul></div>'

      + _esr_h2('unreachable')
      + "<p class=\"lede\">Only figures from the resorts' official sites are used here. These couldn't be read on Oct 22, 2026, so their rows have no "
        "official prices. Aggregator sites list prices for these resorts, but those figures can't be traced back to an official source, so they aren't used.</p>"
      + '<div class="tw"><table><thead><tr><th>Resort</th><th>Address tried</th><th>What happened</th></tr></thead><tbody>'
      + _esr_un + '</tbody></table></div>'
      + "<div class=\"tldr\"><ul><li><b>That's a takeaway in itself: if you want to compare official on-site prices with early-bird prices yourself, "
        "more than a third of the resort sites couldn't be opened on the day. Six failed to resolve their domain, which usually isn't a passing "
        'connection problem.</b></li></ul></div>'

      + "<h2>What this page couldn't find</h2>"
      + "<p class=\"lede\">'Not on the official site' and 'doesn't exist' are two different things. Where something couldn't be found, this page says so.</p>"
      + f'<div class="tldr"><ul>{_esr_unv}</ul></div>'
      + adbox_tickets(_ESR_KK, 'en_japan-ski-resort', 'Ski day trips, rentals and lessons',
                      'This page compares lift ticket prices; these cost extra. Sapporo Kokusai and Sapporo Teine are in the tables above',
                      "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)
      + faq_visible(_esr_faq, 'FAQ'))
    _esr_see = [(u, t, s) for u, t, s in (
        ('/japan-ski-lift-ticket/', '🎟️ Early-bird lift tickets', 'Discounts, deadlines and the snowfall forecast'),
        ('/japan-burton-rental/', '🏂 Burton snowboard rental by delivery', 'Sent to your hotel, sent back after'),
        ) if EN_PAGES.get(u)]
    if _esr_see:
        _esr_html += ('<h2>See also</h2><div class="cities">'
                      + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{t}</b><s>{s}</s></a>' for u, t, s in _esr_see) + '</div>')
    _esr_html += (f'<p class="disc">Official prices were checked on {_esr_ckt}; early-bird and retailer list prices come from the early-bird ticket '
                  'page and were checked on Sep 28, 2026, so the two dates differ. Resort prices, seasons and operating status can change at any time; '
                  "check each resort's official site before you go. This site has no relationship with any ticket retailer mentioned.</p>"
                  + en_foot(True))
    write('en/japan-ski-resort/index.html', _esr_html)
    pages.append(('/en/japan-ski-resort/', 0.6))
