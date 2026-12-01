# page: /japan-shinkansen-luggage/ | Shinkansen with big luggage: when you need to reserve | Trains and getting around
# 新幹線大型行李頁英文版。資料同 shinkansen-luggage.json；清單項目以中文 name 對應 _ESL，表格列以第一欄對應，官方沒寫的事以原句對應。
# _ESL_OF 是翻譯當時 json（不含 checked 與 _ 開頭的說明欄）的雜湊：中文改了建置會印「英文版待更新」，改完英文後換成新雜湊。
# 中文版沒有商品版位，英文版也不放。
if 'SKL' in globals():
    _ESL_OF = 'aa09bb91'
    _ESL = {
     '要預約的路線': ('Lines that need a reservation',
        "Tokaido, Sanyo, Kyushu and Nishi-Kyushu Shinkansen. JR West, in Japanese: 'Only the Tokaido, Sanyo, Kyushu and Nishi-Kyushu Shinkansen require a reservation.'"),
     '在來線（一般 JR 列車）': ('Conventional lines (ordinary JR trains)', "The rule doesn't apply; no reservation needed."),
     '例外：新大阪～博多的全車自由席列車': ('Exception: all-non-reserved trains between Shin-Osaka and Hakata',
        'On the Sanyo Shinkansen between Shin-Osaka and Hakata, trains where every car (or every ordinary car) is non-reserved have no such seats, '
        'so you can bring oversized luggage on without a reservation.'),
     '不用加錢': ('No extra charge', 'The price is the same as an ordinary reserved seat or a Green Car reserved seat.'),
     '網路': ('Online',
        "You can book on Express Yoyaku (エクスプレス予約), smart EX, LINE kara EX (LINEからEX), e5489 and JR Kyushu's online train reservation."),
     '車站售票機': ('Station ticket machines',
        "After choosing your train, select 'seat with oversized baggage space' (特大荷物スペースつき座席), then pick a seat from the seat map."),
     '窗口': ('Ticket offices', 'When you buy your ticket, tell the staff you have oversized luggage.'),
     '拿 JR Pass': ('With a JR Pass',
        'JR Central says you can ask the staff at a ticket office, or book on the official JR Pass online reservation site (since June 1, 2020), '
        "at no extra cost. The JR Pass doesn't cover the Nozomi or Mizuho."),
     '只能坐自由席的周遊券': ('Rail passes valid only for non-reserved seats',
        'JR West sells a separate oversized baggage space reservation ticket for the Sanyo Shinkansen (Shin-Osaka to Hakata): '
        '¥1,000 per adult and ¥500 per child one way. You have to show your pass to buy it.'),
     '沒預約就帶上車': ('Bringing it on without a reservation',
        "JR Central says you'll be charged a ¥1,000 fee (tax included); JR West's Q&A says you can't bring oversized luggage onto a train you haven't reserved for it."),
     '自由席不能放': ('Not allowed in non-reserved cars',
        "Non-reserved cars, and reserved cars that don't have these seats, can't take oversized luggage."),
     '沒搭到預約的那班': ('Missing your reserved train',
        "With some tickets you can take a non-reserved seat on a later train if you miss yours, but oversized luggage isn't allowed in non-reserved cars, "
        'so you have to buy a new reserved limited express ticket for a seat with oversized baggage space.'),
     '行程改了': ('If your plans change', 'Change the reservation before you board.'),
     '嬰兒車、運動用品、樂器、輪椅': ('Strollers, sports equipment, musical instruments, wheelchairs',
        "No reservation needed, however big they are. If you want to put them in the space behind those seats, book that kind of seat."),
     '車廂連接處的行李放置處（不用預約）': ('Luggage areas in the vestibules (no reservation)',
        "Since July 1, 2025, as a trial on all 16-car Tokaido and Sanyo Shinkansen trains, the former 'oversized baggage corners' (特大荷物コーナー) "
        'became luggage areas that need no reservation, and seats that came with that space are not sold during the trial. '
        'JR Central says the end date will be announced separately.'),
     '在哪幾節': ('Which cars', 'In the vestibules of cars 3, 5, 7, 9, 13 and 15.'),
     '特大荷物不能放這裡': ("Oversized luggage can't go here",
        "Luggage over 160 cm still needs a reserved seat; it can't go in the vestibule area."),
     '可以上鎖': ('You can lock it', "Locking uses your own transit IC card; some IC cards and phones don't work."),
     'LUGGAGE EXPRESS（JR 東海與 JTB）': ('LUGGAGE EXPRESS (JR Central and JTB)',
        'Between some accommodation in Tokyo and some in Kyoto city, with counters at Tokyo and Kyoto stations too. '
        'Send it before 9:00 and it arrives by 18:00 or 21:00 the same day. The press release gave ¥13,200 per item for 21:00 delivery '
        "and ¥16,500 per item for 18:00 delivery (tax included); check the service's website for current prices."),
     'Same-day Delivery WEST（JR 西日本）': ('Same-day Delivery WEST (JR West)',
        'Kyoto, Osaka or Shin-Osaka to or from Hiroshima costs ¥11,000 per item, and to or from Hakata ¥12,000 per item (tax included), '
        'delivered to the station or a hotel in the city. Cut-off times depend on the station, for example 14:00 at Shin-Osaka. '
        'Up to 200 cm in total and under 30 kg per item. Hotel delivery is only for guests with a booking, and cancelling after 23:59 the day before costs the full amount.'),
    }
    _ESL_ST = {
     'JR 西日本': 'JR West', 'JR 東海': 'JR Central', 'JR 東海（英文）': 'JR Central', 'JR 西日本（英文）': 'JR West',
     'JR 東海・JR 西日本新聞稿': 'JR Central and JR West press release', '新聞稿': 'Press release',
     '2025/10/30 新聞稿': 'Press release, Oct 30, 2025', '專用網站': 'Service website',
    }
    _ESL_SIZE = {
     '160 公分以下': ('160 cm or less', 'Allowed, no reservation needed', 'Overhead rack, at your feet, or the luggage area in the vestibule.'),
     '超過 160、250 公分以內': ('Over 160 cm, up to 250 cm', "Reserve a 'seat with oversized baggage space'", 'In the space behind that row of seats.'),
     '超過 250 公分': ('Over 250 cm', 'Not allowed on the train', 'No side may be longer than 2 m either.'),
    }
    _ESL_SEAT = {
     '希望號（のぞみ）16 節': ('Nozomi (のぞみ), 16 cars', '57',
        'Ordinary: 45 seats in cars 3 to 6 and 12 to 16 (5 per car); Green Car: 12 seats in cars 8 to 10'),
     '光號（ひかり）16 節': ('Hikari (ひかり), 16 cars', '42', 'Green Car 12, ordinary 30'),
     '回聲號（こだま）16 節': ('Kodama (こだま), 16 cars', '17', 'Green Car 12, ordinary 5'),
     '瑞穗號、櫻花號（みずほ・さくら）8 節': ('Mizuho and Sakura (みずほ・さくら), 8 cars', '20',
        'Ordinary: 16 seats in cars 4, 5, 6 and 8 (4 per car); Green Car: 4 seats in car 6'),
    }
    _ESL_UNK = {
     '東北、北海道、上越、北陸、山形、秋田新幹線：JR 西日本寫只有東海道、山陽、九州、西九州要預約，JR 東日本自己的說明本站讀不到。':
        "Tohoku, Hokkaido, Joetsu, Hokuriku, Yamagata and Akita Shinkansen: JR West says only the Tokaido, Sanyo, Kyushu and Nishi-Kyushu lines need a reservation; "
        "this site couldn't access JR East's own explanation.",
     '沒預約被收 1,000 円的時候，在哪裡付、可以用什麼付。': "If you're charged the ¥1,000 fee for not reserving: where you pay it and how.",
     'JR Pass 用車站售票機能不能訂附大型行李空間的座位。': 'Whether JR Pass holders can book a seat with oversized baggage space at a station ticket machine.',
     '九州、西九州新幹線各列車的座位數和號車。': 'How many of these seats each Kyushu and Nishi-Kyushu Shinkansen train has, and in which cars.',
     '車廂連接處行李放置處的試辦什麼時候結束。': 'When the trial of vestibule luggage areas ends.',
    }

    _esl_src = {k: v for k, v in SKL.items() if k != 'checked' and not k.startswith('_')}
    _esl_h = hashlib.sha1(json.dumps(_esl_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _esl_h != _ESL_OF:
        _en_todo.append(f'新幹線大型行李：shinkansen-luggage.json 改過（新雜湊 {_esl_h}），對照 _ESL 與本檔的段落更新英文後改 _ESL_OF')

    _esl_d = lambda s: f'{_EN_MONTH[int(s[5:7]) - 1]} {int(s[8:10])}, {s[:4]}'

    def _esl_lk(u, t):
        lang, note = (('en', '') if '/en/' in u else ('zh', ' (in Chinese)') if '/tc/' in u else ('ja', ' (in Japanese)'))
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    def _esl_st(t):
        if t not in _ESL_ST:
            _en_todo.append(f'新幹線大型行李：出處標籤「{t}」沒有英文')
        return _ESL_ST.get(t, 'Source')

    def _esl_list(xs):
        out = []
        for x in xs:
            e = _ESL.get(x['name'])
            if not e:
                _en_todo.append(f'新幹線大型行李：「{x["name"]}」沒有英文')
                continue
            w = ''
            if x.get('src'):
                w = _esl_lk(x['src'], _esl_st(x.get('src_t', ''))) + (' · ' + _esl_lk(x['src2'], _esl_st(x.get('src2_t', ''))) if x.get('src2') else '')
                w = f'<div class="xw">{w}</div>'
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>{w}</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    def _esl_rows(rows, m, what):
        out = []
        for r in rows:
            if r[0] not in m:
                _en_todo.append(f'新幹線大型行李：{what}「{r[0]}」沒有英文')
                continue
            out.append(m[r[0]])
        return out

    _esl_fee = f'¥{SKL["fee"]:,}'
    _esl_sm, _esl_mx = SKL['small'], SKL['max']
    _esl_size_tbl = ('<div class="tw"><table><thead><tr><th>Total of three sides</th><th>Rule</th><th>Where it goes</th></tr></thead><tbody>'
                     + ''.join(f'<tr><td>{html.escape(a)}</td><td><b>{html.escape(b)}</b></td><td>{html.escape(c)}</td></tr>'
                               for a, b, c in _esl_rows(SKL['sizes'], _ESL_SIZE, '尺寸列'))
                     + '</tbody></table></div>')
    _esl_seat_tbl = ('<div class="tw"><table><thead><tr><th>Train</th><th>Seats</th><th>Which cars</th></tr></thead><tbody>'
                     + ''.join(f'<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td>{html.escape(c)}</td></tr>'
                               for a, b, c in _esl_rows(SKL['seats'], _ESL_SEAT, '座位列'))
                     + '</tbody></table></div>')
    _esl_calc = ('<div class="tdpk" id="slk"><b>Does your luggage need a reservation? Enter length, width and height (cm)</b>'
                 '<div class="slin"><label>L<input type="number" inputmode="numeric" min="1" id="sla" aria-label="Length in cm"></label>'
                 '<label>W<input type="number" inputmode="numeric" min="1" id="slb" aria-label="Width in cm"></label>'
                 '<label>H<input type="number" inputmode="numeric" min="1" id="slc" aria-label="Height in cm"></label></div>'
                 '<p id="slout" class="xt">Fill in all three and the answer shows here. Include the wheels and handle when you measure.</p>'
                 '<p class="disc">Only for the Tokaido, Sanyo, Kyushu and Nishi-Kyushu Shinkansen. Strollers, sports equipment, musical instruments and wheelchairs '
                 'never need a reservation, however big.</p></div>'
                 f'<script>(function(){{var S={_esl_sm},M={_esl_mx},F="{_esl_fee}";'
                 'var a=document.getElementById("sla"),b=document.getElementById("slb"),c=document.getElementById("slc"),o=document.getElementById("slout");if(!a)return;'
                 'function g(){var x=+a.value,y=+b.value,z=+c.value;if(!(x>0&&y>0&&z>0))return;var s=Math.round((x+y+z)*10)/10,L=Math.max(x,y,z);'
                 'if(s>M||L>200){o.textContent="Total "+s+" cm"+(L>200?", and the longest side is over 2 m":"")+": not allowed on the shinkansen.";return}'
                 'if(s>S){o.textContent="Total "+s+" cm: reserve a seat with oversized baggage space (no extra charge). Without one, JR Central says you pay "+F+", and JR West says you can\'t bring it on.";return}'
                 'o.textContent="Total "+s+" cm: no reservation needed. Use the overhead rack, the space at your feet or the luggage area in the vestibule."}'
                 'a.oninput=b.oninput=c.oninput=g})();</script>')
    _esl_css = ('<style>'
                '.tdpk{border:2px dashed var(--edge);border-radius:14px;padding:12px 14px;margin:10px 0 14px;background:var(--paper)}'
                '.tdpk>b{color:var(--ink);font-size:1.02rem}'
                '.slin{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}'
                '.slin label{display:flex;align-items:center;gap:6px;font-size:.9rem}'
                '.slin input{font:inherit;font-size:16px;width:5.5em;padding:5px 8px;border:1.5px solid var(--edge);border-radius:8px;background:var(--card)}'
                '.tdpk .disc{margin:8px 0 0}'
                '</style>')
    _esl_jrp = EN_PAGES.get('/japan-jr-pass/')
    _esl_faq = [
        ('Do I need to reserve to bring a big suitcase on the shinkansen?',
         f'On the Tokaido, Sanyo, Kyushu and Nishi-Kyushu Shinkansen, luggage over {_esl_sm} cm and up to {_esl_mx} cm in total (length + width + height) '
         f"needs a reserved 'seat with oversized baggage space'. Up to {_esl_sm} cm needs no reservation; over {_esl_mx} cm isn't allowed on the train."),
        ('Does a seat with oversized baggage space cost extra?',
         'No. It costs the same as an ordinary or Green Car reserved seat, and you can book it online, at ticket machines or at ticket offices.'),
        ("What happens if I bring oversized luggage without reserving?",
         f"JR Central says you'll be charged a {_esl_fee} fee (tax included); JR West's Q&A says you can't bring it onto a train you haven't reserved for it. "
         "Oversized luggage isn't allowed in non-reserved cars."),
        ('Can I book a seat with oversized baggage space with the JR Pass?',
         "JR Central says yes: ask at a ticket office, or book on the official JR Pass online reservation site, at no extra cost. The JR Pass doesn't cover the Nozomi or Mizuho."),
        ('Do I need to reserve for big luggage on the Tohoku or Hokuriku Shinkansen?',
         "JR West says only the Tokaido, Sanyo, Kyushu and Nishi-Kyushu Shinkansen need a reservation. This site couldn't access JR East's own explanation."),
        ('What if I miss the train I reserved with oversized baggage space?',
         "Oversized luggage can't go in non-reserved cars, so you have to buy a new reserved limited express ticket for a seat with oversized baggage space. "
         'If your plans change, change the reservation before boarding.'),
    ]
    _esl_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _esl_faq]},
                         ensure_ascii=False)
    write('en/japan-shinkansen-luggage/index.html',
      en_head(f'Big Suitcases on the Shinkansen: Over {_esl_sm} cm Needs a Reserved Seat, at No Extra Charge (From the Official Sites)',
              f'On the Tokaido, Sanyo, Kyushu and Nishi-Kyushu Shinkansen, luggage over {_esl_sm} cm in total needs a reserved seat with oversized baggage space, '
              f'at no extra charge; over {_esl_mx} cm is not allowed. Without a reservation JR Central charges {_esl_fee}, and non-reserved cars are off limits. '
              'Size checker, seats per train, booking with the JR Pass, and same-day luggage delivery.',
              '/japan-shinkansen-luggage/', '<script type="application/ld+json">' + _esl_ld + '</script>' + _esl_css)
      + en_topnav('/japan-shinkansen-luggage/')
      + '<h1>Big suitcases on the shinkansen: do you need to reserve, and how</h1>'
      + f'<p class="lede">On the Tokaido, Sanyo, Kyushu and Nishi-Kyushu Shinkansen, luggage over {_esl_sm} cm in total (length + width + height) '
        "needs a reserved 'seat with oversized baggage space' (tokudai nimotsu supesu tsuki zaseki, 特大荷物スペースつき座席). "
        f"This page sums up the rules on JR Central's and JR West's websites, checked on {_esl_d(SKL['checked'])}.</p>"
      + f'<div class="today"><div class="tday">Over {_esl_sm} cm in total</div><div class="tans">Reserve a seat, no extra charge</div>'
        f"<div class=\"tsub\">Over {_esl_mx} cm isn't allowed on the train. Without a reservation, JR Central says you pay {_esl_fee}.</div></div>"
      + '<div class="tldr"><ul>'
        '<li><b>Only four lines need a reservation:</b> the Tokaido, Sanyo, Kyushu and Nishi-Kyushu Shinkansen.</li>'
        "<li><b>No big luggage in non-reserved cars.</b> If you miss your reserved train, you have to buy a new ticket for this kind of seat.</li>"
        "<li><b>Strollers, sports equipment and musical instruments don't count.</b> They never need a reservation, however big.</li>"
        '</ul></div>'
      + _esl_calc
      + '<h2>How big needs a reservation</h2>' + _esl_size_tbl
      + '<p>Size is length + width + height added together. Each person may bring at most 2 items, each up to 30 kg. '
        f'({_esl_lk(SKL["src"]["west"], "JR West")} · {_esl_lk(SKL["src"]["jrc"], "JR Central")})</p>'
      + '<h2>Which lines need a reservation</h2>' + _esl_list(SKL['lines'])
      + '<h2>How to book</h2>' + _esl_list(SKL['book'])
      + (f'<p>For the other JR Pass seat reservation rules, see <a href="{U(_esl_jrp)}">JR Pass seat reservations</a>.</p>' if _esl_jrp else '')
      + '<h2>How many of these seats each train has</h2>' + _esl_seat_tbl
      + "<p class=\"disc\">Main trains as listed by JR West. For each Kyushu and Nishi-Kyushu Shinkansen train, see JR Kyushu's website. "
        f'({_esl_lk(SKL["src"]["west"], "JR West")})</p>'
      + '<h2>No reservation, missed trains, changed plans</h2>' + _esl_list(SKL['noresv'])
      + "<h2>Things that don't count as oversized luggage</h2>" + _esl_list(SKL['exempt'])
      + f'<h2>Where luggage up to {_esl_sm} cm goes</h2>'
        '<p>JR West says the overhead rack is about 42 cm deep, and luggage of about 160 cm in total (for example 30 × 50 × 80 cm) will mostly fit. '
        'At your feet in an ordinary car there is room for about 120 cm in total (for example 25 × 40 × 55 cm). Green Cars have footrests, so use the overhead rack. '
        f'({_esl_lk(SKL["src"]["west"], "JR West")})</p>'
      + _esl_list(SKL['deck'])
      + "<h2>Don't want to drag it? Same-day delivery to the next city</h2>" + _esl_list(SKL['send'])
      + "<h2>What official sources don't say</h2><ul class=\"pick\">"
      + ''.join(f'<li>{html.escape(_ESL_UNK[x])}</li>' for x in SKL['unknown'] if x in _ESL_UNK) + '</ul>'
      + faq_visible(_esl_faq, 'FAQ')
      + f"<p class=\"disc\">Each JR company's website and station notices are what count. Checked on {_esl_d(SKL['checked'])}.</p>"
      + en_foot())
    pages.append(('/en/japan-shinkansen-luggage/', 0.6))
    for _x in SKL['unknown']:
        if _x not in _ESL_UNK:
            _en_todo.append(f'新幹線大型行李：官方沒寫的「{_x}」沒有英文')
