# page: /japan-jr-pass/ | JR Pass: reserving seats, changes and the Nozomi | Trains and getting around
# JR Pass 劃位頁英文版。資料同 jrpass.json；清單項目以中文 name 對應 _EJR，官方沒寫的事以中文原句對應 _EJR_UNK。
# _EJR_OF 是翻譯當時 jrpass.json（不含 checked 與 _ 開頭的說明欄）的雜湊：中文改了建置會印「英文版待更新」，改完英文後換成新雜湊。
# 中文版沒有任何商品版位，英文版也不放。
if 'JRP' in globals():
    _EJR_OF = '011ef04d'
    _EJR = {
     # 中文 name → (英文 name, 英文 text)
     '車站的指定席售票機': ('Reserved-seat ticket machines at stations',
        'Scan the QR code on your JR Pass (or enter its ID number), then enter your passport number, choose the train and seat, '
        "and the machine prints your seat ticket. Some stations don't have these machines."),
     'みどりの窓口（綠色窗口）、旅行中心': ('Ticket offices (midori-no-madoguchi, みどりの窓口) and travel centers',
        'Show your JR Pass to the staff and they reserve the seat for you. Branches of JR-designated travel agencies can do it too. '
        "Unstaffed stations can't issue seat tickets."),
     'JR Pass 官方線上預約站': ('The official JR Pass online reservation site',
        'Only for people who bought their JR Pass on the official website: you can reserve shinkansen and limited express seats before you arrive in Japan. '
        'You must still collect the seat tickets at a ticket machine or ticket office before boarding. '
        "If you bought an exchange order from an overseas sales agent, you can't use it; you can reserve only after exchanging the order for the JR Pass."),
     '劃位不用加錢': ('Reserving seats is free',
        "The official site, in Japanese: 'No extra charge is needed for seat reservations' (指定席予約に追加料金は必要ありません)."),
     '一張最多 110 班': ('Up to 110 trains per pass',
        "On the online reservation site and at ticket machines, once one JR Pass has seats on more than 110 trains, you can't reserve any more. "
        "The site doesn't say whether ticket offices have a limit."),
     '時間重疊不能劃': ('No overlapping times',
        "On the same day, you can't get a new seat ticket for a train whose time overlaps with a seat ticket you already have."),
     '同一天同起訖站不能重複': ('No duplicate journeys on the same day',
        "On the online reservation site and at ticket machines, you can't book another seat on the same day between the same two stations as an existing reservation."),
     '有空位也可能訂不到': ("Empty seats don't guarantee a reservation",
        'Some trains or sections limit how many seats can be reserved, so you may not get one even when seats are empty.'),
     '不能劃的車廂': ("Cars you can't use",
        "On the shinkansen, the JR Pass can't be used in TRAIN DESK cars, cars for families with small children, or S Work cars. "
        "Supreme Class can't be reserved; if you want to sit there, ask the conductor on board."),
     '改班次、取消': ('Changing or cancelling',
        "Do it before your reserved train leaves. If you've already printed the seat ticket, go to a station ticket office to change or cancel it. "
        "The site doesn't say how many times you can change."),
     '沒搭到劃好的那班': ('Missing your reserved train',
        "The official site doesn't say what happens if you miss a reserved train with the JR Pass. What it does say: the JR Pass covers non-reserved seats anyway "
        "(except on the Nozomi and Mizuho), and once you're on board you can't switch to a reserved seat. To reserve again, ask at a ticket office."),
     '沒先出劃位票就進站': ('Going through the gates without a seat ticket',
        "JR Central says to get your seat ticket before boarding. If you've gone through without one, stand in the vestibule between ordinary cars, "
        'or take a non-reserved seat on a Hikari, Kodama, Sakura or Tsubame instead.'),
     '什麼時候買': ('When to buy',
        "From one month before your travel date up to the day itself. You can't buy it online before arriving in Japan; buy it at a ticket machine or ticket office."),
     '在哪裡買': ('Where to buy',
        'Reserved-seat ticket machines at JR stations, ticket offices (midori-no-madoguchi), travel centers and some travel agencies.'),
     '改班次': ('Changing trains',
        'Tickets for Green Car and reserved seats can be changed once before departure, to the same type of seat only. '
        'Tickets for non-reserved seats can have the travel date changed once.'),
     '普通車 JR Pass': ('Ordinary JR Pass holders',
        "If you have the ordinary JR Pass (not the Green one), you can't buy the Green Car version of this ticket."),
     '過站時': ('At the gates',
        "This ticket alone won't get you through the automatic gates; use it together with your JR Pass."),
     '護照要有「短期滞在」的章或貼紙': ("Your passport needs a 'Temporary Visitor' stamp or sticker",
        "The official site, in Japanese: only people whose passport received a 'Temporary Visitor' (tanki taizai, 短期滞在) stamp or sticker "
        'can exchange and use the pass.'),
     '走自動化通關不會蓋章': ("Automated immigration gates don't stamp your passport",
        'The official site says to use an automated gate with staff, or ask the staff for a stamp or sticker. '
        "Holders of Japan's specified registrant card (tokutei torokusha kado, 特定登録者カード) just show the card."),
     '兌換券（海外代理店買的）': ('Exchange orders (bought from overseas sales agents)',
        'Exchange the order for the JR Pass within 3 months of the purchase date, and at the earliest 1 month before the day you start using the pass. '
        "The site's example: an exchange order issued on April 15 can be exchanged until July 14."),
     '官網線上買的': ('Bought on the official website',
        'You can only pick up the JR Pass at reserved-seat ticket machines with a passport reader, '
        'and everyone on the order must show their passport when you pick it up.'),
    }
    # 出處標籤（中文 src_t → 英文）
    _EJR_ST = {
     'JR Pass 官網・指定席予約': 'JR Pass site: seat reservations', 'JR Pass 官網・線上購買': 'JR Pass site: buying online',
     '海外代理店購入': 'Buying from overseas agents', 'JR Pass 官網': 'JR Pass site', '利用規則': 'Conditions of use',
     'Conditions for use': 'Conditions for use', '可搭乘的車廂': 'Cars you can ride', '指定席予約': 'Seat reservations',
     'JR 東海': 'JR Central', 'JR Pass 官網・のぞみ・みずほ利用券': 'JR Pass site: Nozomi/Mizuho tickets',
     'Automatic ticket gates': 'Automatic ticket gates', '利用資格': 'Eligibility', 'Exchange / Pick up': 'Exchange / pick up',
     '官網線上購買': 'Buying online',
    }
    _EJR_UNK = {
     '官方線上預約站本身的說明頁（開放時間、線上改票規則）本站讀不到。':
        "The official online reservation site's own help pages (opening hours, rules for changing online): this site couldn't access them.",
     '窗口劃位有沒有次數上限。': 'Whether ticket offices limit how many seats one pass can reserve.',
     '錯過已劃位的車次，JR Pass 有沒有專門規定。': 'Whether the JR Pass has a specific rule for missing a reserved train.',
     '用售票機能不能幫 JR Pass 劃「附大型行李空間的座位」：JR 東海只寫窗口和線上預約站可以。':
        "Whether ticket machines can book 'seats with oversized baggage space' with a JR Pass: JR Central only mentions ticket offices and the online reservation site.",
     '官網線上價維持到什麼時候。': 'How long the official online price will stay the same.',
    }
    _EJR_STN = {'東京': 'Tokyo', '名古屋': 'Nagoya', '京都': 'Kyoto', '新大阪': 'Shin-Osaka', '広島': 'Hiroshima',
                '博多': 'Hakata', '鹿児島中央': 'Kagoshima-Chuo'}

    _ejr_src = {k: v for k, v in JRP.items() if k != 'checked' and not k.startswith('_')}
    _ejr_h = hashlib.sha1(json.dumps(_ejr_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ejr_h != _EJR_OF:
        _en_todo.append(f'JR Pass 劃位：jrpass.json 改過（新雜湊 {_ejr_h}），對照 _EJR 與本檔的段落更新英文後改 _EJR_OF')

    _ejr_d = lambda s: f'{_EN_MONTH[int(s[5:7]) - 1]} {int(s[8:10])}, {s[:4]}'
    _ejr_y = lambda n: f'¥{n:,}'

    def _ejr_lk(u, t):
        lang, note = (('en', '') if ('/en/' in u or u.endswith('_en.pdf')) else ('ja', ' (in Japanese)'))
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    def _ejr_st(t):
        if t not in _EJR_ST:
            _en_todo.append(f'JR Pass 劃位：出處標籤「{t}」沒有英文')
        return _EJR_ST.get(t, 'Source')

    def _ejr_list(xs):
        out = []
        for x in xs:
            e = _EJR.get(x['name'])
            if not e:
                _en_todo.append(f'JR Pass 劃位：「{x["name"]}」沒有英文')
                continue
            w = ''
            if x.get('src'):
                w = _ejr_lk(x['src'], _ejr_st(x.get('src_t', ''))) + (' · ' + _ejr_lk(x['src2'], _ejr_st(x.get('src2_t', ''))) if x.get('src2') else '')
                w = f'<div class="xw">{w}</div>'
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>{w}</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    def _ejr_route(s):
        a, b = s.split('～')
        if a not in _EJR_STN or b not in _EJR_STN:
            _en_todo.append(f'JR Pass 劃位：站名「{s}」沒有英文')
            return None
        return f'{_EJR_STN[a]} to {_EJR_STN[b]}'

    _ejr_r7 = JRP['price_rows'][0]
    _ejr_gap7 = _ejr_r7[3] - _ejr_r7[1]
    _ejr_to = dict(JRP['nozomi_prices'])['東京～新大阪']
    _ejr_cap = JRP['seat_cap']
    _ejr_price_tbl = ('<div class="tw"><table><thead><tr><th>Days</th><th>Ordinary, official website</th><th>Ordinary, overseas agent</th>'
                      '<th>Green, official website</th><th>Green, overseas agent</th></tr></thead><tbody>'
                      + ''.join(f'<tr><td>{int(r[0].split()[0])} days</td>'
                                f'<td>Adult {_ejr_y(r[1])}<br><small>Child {_ejr_y(r[2])}</small></td>'
                                f'<td>Adult {_ejr_y(r[3])}<br><small>Child {_ejr_y(r[4])}</small></td>'
                                f'<td>Adult {_ejr_y(r[5])}<br><small>Child {_ejr_y(r[6])}</small></td>'
                                f'<td>Adult {_ejr_y(r[7])}<br><small>Child {_ejr_y(r[8])}</small></td></tr>'
                                for r in JRP['price_rows'])
                      + '</tbody></table></div>')
    _ejr_noz_rows = [(_ejr_route(a), b) for a, b in JRP['nozomi_prices']]
    _ejr_noz_tbl = ('<div class="tw"><table><thead><tr><th>Route</th><th>Nozomi/Mizuho ticket (tax incl.)</th></tr></thead><tbody>'
                    + ''.join(f'<tr><td>{html.escape(a)}</td><td>{_ejr_y(b)}</td></tr>' for a, b in _ejr_noz_rows if a)
                    + '</tbody></table></div>')
    _ejr_pick = ('<div class="tdpk" id="jpk"><b>When can you reserve? Pick your travel date</b>'
                 '<label class="tdmore">Travel date<input type="date" id="jpdt"></label>'
                 '<p id="jpout" class="xt">Pick a date and the day reservations open will show here.</p>'
                 "<p class=\"disc\">The rule is 10:00 (Japan time) on the same day of the previous month, from JR Central's JR Pass Q&amp;A. "
                 'Nozomi/Mizuho tickets also go on sale one month ahead.</p></div>'
                 '<script>(function(){var i=document.getElementById("jpdt"),o=document.getElementById("jpout");if(!i)return;'
                 'function p(n){return n<10?"0"+n:""+n}'
                 'var M=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],W=["Sun","Mon","Tue","Wed","Thu","Fri","Sat"];'
                 'var t=new Date();i.min=t.getFullYear()+"-"+p(t.getMonth()+1)+"-"+p(t.getDate());'
                 'i.onchange=function(){var v=i.value.split("-");if(v.length<3)return;'
                 'var y=+v[0],m=+v[1],d=+v[2],py=m==1?y-1:y,pm=m==1?12:m-1,last=new Date(py,pm,0).getDate();'
                 'if(d>last){o.textContent="Travelling on "+M[m-1]+" "+d+": the month before has no day "+d+". Neither the JR Pass site nor JR Central says when reservations open for dates like this; ask at a station ticket office.";return}'
                 'var od=new Date(Date.UTC(py,pm-1,d,1,0)),now=new Date(),wk=W[new Date(py,pm-1,d).getDay()];'
                 'o.textContent="Travelling on "+M[m-1]+" "+d+": reservations open at 10:00 Japan time on "+wk+", "+M[pm-1]+" "+d+(od<=now?". You can already reserve.":".")}'
                 '})();</script>')
    _ejr_css = ('<style>'
                '.tdpk{border:2px dashed var(--edge);border-radius:14px;padding:12px 14px;margin:10px 0 14px;background:var(--paper)}'
                '.tdpk>b{color:var(--ink);font-size:1.02rem}'
                '.tdmore{display:flex;align-items:center;gap:8px;font-size:.9rem;flex-wrap:wrap;margin:8px 0}'
                '.tdmore input{font:inherit;font-size:16px;padding:5px 8px;border:1.5px solid var(--edge);border-radius:8px;background:var(--card)}'
                '.tdpk .disc{margin:8px 0 0}'
                '</style>')
    _ejr_lug = EN_PAGES.get('/japan-shinkansen-luggage/')
    _ejr_pf = _ejr_d(JRP['price_from'])
    _ejr_faq = [
        ('Does it cost extra to reserve seats with the JR Pass?',
         f'No. The official JR Pass site says seat reservations need no extra charge. On the online reservation site and at ticket machines, '
         f'one JR Pass can reserve up to {_ejr_cap} trains.'),
        ('Can I reserve seats with the JR Pass at a ticket machine?',
         'Yes. At a reserved-seat ticket machine, scan the QR code on your JR Pass or enter its ID number, then enter your passport number to reserve and print the ticket. '
         "Some stations don't have these machines; you can also go to a ticket office (midori-no-madoguchi)."),
        ('How early can I reserve seats with the JR Pass?',
         'From 10:00 (Japan time) on the same day of the month before you travel. If you bought the JR Pass on the official website, '
         'you can reserve on the official online reservation site before you arrive in Japan, then collect the tickets at the station before boarding.'),
        ('Can I ride the Nozomi with the JR Pass?',
         'Not with the JR Pass alone, not even in non-reserved seats; the same goes for the Mizuho. To ride one, buy a separate Nozomi/Mizuho ticket each time, '
         f'for example {_ejr_y(_ejr_to)} from Tokyo to Shin-Osaka. It is only sold at ticket machines and ticket offices in Japan.'),
        ('What if I miss the train I reserved with the JR Pass?',
         "The official JR Pass site has no specific rule for missing a reserved train. The JR Pass covers non-reserved seats anyway (except on the Nozomi and Mizuho), "
         "and once on board you can't switch to a reserved seat; to reserve again, ask at a ticket office. Changes and cancellations must be made before departure, "
         'and at a ticket office if the ticket is already printed.'),
        ("I used the automated immigration gates and didn't get a stamp. Can I still exchange the JR Pass?",
         "The JR Pass is only for people whose passport has a 'Temporary Visitor' stamp or sticker. The official site says to use an automated gate with staff, "
         "or ask the staff for a stamp or sticker; holders of Japan's specified registrant card just show the card."),
    ]
    _ejr_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ejr_faq]},
                         ensure_ascii=False)
    write('en/japan-jr-pass/index.html',
      en_head('JR Pass Seat Reservations: Ticket Machines, Ticket Offices, Online, Changes, Missed Trains and the Nozomi (From the Official Site)',
              f'Reserving seats with the nationwide JR Pass is free, up to {_ejr_cap} trains per pass: ticket machines (scan the QR code and enter your passport number), '
              f'ticket offices, or the official online site, from 10:00 one month before. The Nozomi and Mizuho need a separate ticket ({_ejr_y(_ejr_to)} Tokyo to Shin-Osaka), '
              f'automated immigration gates need a stamp, and since {_ejr_pf} overseas agents charge {_ejr_y(_ejr_gap7)} more than the official website.',
              '/japan-jr-pass/', '<script type="application/ld+json">' + _ejr_ld + '</script>' + _ejr_css)
      + en_topnav('/japan-jr-pass/')
      + '<h1>JR Pass seat reservations: how to book, change and ride the Nozomi</h1>'
      + '<p class="lede">With the Japan Rail Pass (the nationwide JR Pass) you can reserve shinkansen and limited express seats for free. '
        'There are three ways to do it: ticket machines, ticket offices and the official online reservation site, and each has its limits. '
        f'This page sums up the rules on the official JR Pass website and JR Central\'s site, checked on {_ejr_d(JRP["checked"])}.</p>'
      + f'<div class="today"><div class="tday">What reserving costs</div><div class="tans">Nothing extra, up to {_ejr_cap} trains per pass</div>'
        f'<div class="tsub">Except the Nozomi and Mizuho: buy a separate ticket each time, {_ejr_y(_ejr_to)} from Tokyo to Shin-Osaka.</div></div>'
      + '<div class="tldr"><ul>'
        '<li><b>Ticket machines are fastest.</b> Scan the QR code on your JR Pass, then enter your passport number.</li>'
        "<li><b>Only passes bought on the official website can reserve online in advance.</b> With an exchange order from an overseas agent, exchange it for the JR Pass first.</li>"
        f'<li><b>Overseas agents cost more since {_ejr_pf}.</b> Ordinary 7-day pass: {_ejr_y(_ejr_r7[3])} from an agent, {_ejr_y(_ejr_r7[1])} on the official website.</li>'
        '</ul></div>'
      + _ejr_pick
      + '<h2>Three ways to reserve</h2>' + _ejr_list(JRP['methods'])
      + '<p>The Japanese version of the site gives ticket office hours of 4:30 to 23:30 and ticket machine hours of 4:30 to 23:20 (Japan time); '
        'these are the longest the system allows, and each station sets its own hours. '
        "The site's English and Chinese versions give different times; its rules say the Japanese text prevails, so this page follows the Japanese. "
        f'({_ejr_lk(JRP["src"]["seat"], "JR Pass site: seat reservations")})</p>'
      + "<h2>Limits, and when you can't get a seat</h2>" + _ejr_list(JRP['limits'])
      + '<h2>Changing, cancelling, missing your train</h2>' + _ejr_list(JRP['change'])
      + '<h2>The Nozomi and Mizuho need a separate ticket</h2>'
        "<p>The JR Pass alone doesn't cover the Nozomi (のぞみ) or Mizuho (みずほ), not even their non-reserved seats. "
        "To ride one, buy a separate 'Nozomi/Mizuho ticket for JR Pass holders' (【ジャパン・レール・パス専用】のぞみ・みずほ利用券) before each ride. "
        'The price is the same for Green Car, reserved and non-reserved seats (tax included).</p>'
      + _ejr_noz_tbl
      + f'<p class="disc">Main routes only. For every route, see the {_ejr_lk(JRP["src"]["nozomi"], "JR Pass site")}.</p>'
      + _ejr_list(JRP['nozomi'])
      + '<h2>Big suitcases need a special seat</h2>'
        '<p>On the Tokaido, Sanyo, Kyushu and Nishi-Kyushu shinkansen, luggage over 160 cm in total (length + width + height) needs a reserved '
        "'seat with oversized baggage space'. JR Central says JR Pass holders can ask the staff at a ticket office or book on the official online reservation site, "
        f'at no extra cost ({_ejr_lk(JRP["src"]["jrc_ob"], "JR Central")}).'
      + (f' The full rules are in <a href="{U(_ejr_lug)}">Shinkansen with big luggage</a>.' if _ejr_lug else '') + '</p>'
      + '<h2>Exchanging the pass and the entry stamp</h2>' + _ejr_list(JRP['exchange'])
      + '<h2>How much the JR Pass costs</h2>' + _ejr_price_tbl
      + f'<p>From {_ejr_pf}, prices from overseas sales agents went up; the price for buying on the official website stayed the same. '
        "The site says the online price will stay the same only 'for a certain period' and hasn't said when that ends. "
        'Children are 6 to 11 when they use the pass; primary school pupils aged 12 or over pay the adult price. '
        'If you buy on the official website, a child who is 11 on the payment date still counts as a child after turning 12; '
        "if you buy from an overseas agent, it depends on the exchange order's issue date. "
        f'({_ejr_lk(JRP["src"]["price"], "Prices")} · {_ejr_lk(JRP["src"]["price_pdf"], "Price change notice")})</p>'
      + "<h2>What official sources don't say</h2><ul class=\"pick\">"
      + ''.join(f'<li>{html.escape(_EJR_UNK[x])}</li>' for x in JRP['unknown'] if x in _EJR_UNK) + '</ul>'
      + faq_visible(_ejr_faq, 'FAQ')
      + f'<p class="disc">The JR Pass website and station notices are what count. Checked on {_ejr_d(JRP["checked"])}.</p>'
      + en_foot())
    pages.append(('/en/japan-jr-pass/', 0.6))
    for _x in JRP['unknown']:
        if _x not in _EJR_UNK:
            _en_todo.append(f'JR Pass 劃位：官方沒寫的「{_x}」沒有英文')
