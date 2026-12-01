# page: /japan-ghibli-museum/ | Ghibli Museum, Mitaka: buying tickets from abroad | Tickets and attractions
# 吉卜力美術館英文版。資料同 ghibli-museum.json，開賣月份沿用中文段算好的 _gm_months／_gm_next；英文翻譯放在這個檔。
# _EGM_OF 是翻譯當時 ghibli-museum.json（不含 checked、closed、_回查）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 票種用中文 n 對應英文（_EGM_TK），對不上的那一種英文頁先不放。
# 英文頁不放台幣、虎航票價、Klook；海外購票照官網寫的兩個方法：Lawson Ticket 英文版與 JTB（Sunrise Tours）巴士團，
# JTB 連 json 來源裡的 Sunrise Tours 英文頁。中文段沒有 KKday 商品，英文頁也沒有版位。
if 'GM' in globals() and '_gm_months' in globals():
    _EGM_OF = '1a344b3d'
    _egm_src = {k: v for k, v in GM.items() if k not in ('checked', 'closed', '_回查')}
    _egm_h = hashlib.sha1(json.dumps(_egm_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _egm_h != _EGM_OF:
        _en_todo.append(f'吉卜力美術館：ghibli-museum.json 改過（新雜湊 {_egm_h}），對照英文更新後改 _EGM_OF')

    _egm_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _egm_md(d):
        return f'{_egm_wd[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _egm_closed(y, m):
        c = GM['closed'].get(f'{y}-{m:02d}')
        if c is None:
            return 'Not announced yet'
        mon = _EN_MON[m - 1]
        out, i = [], 0
        while i < len(c):
            j = i
            while j + 1 < len(c) and c[j + 1] == c[j] + 1:
                j += 1
            if j - i >= 2:
                out.append(f'{mon} {c[i]}–{c[j]}')
            else:
                out += [f'{mon} {c[k]}' for k in range(i, j + 1)]
            i = j + 1
        return ', '.join(out)

    _EGM_TK = {
     '大人、大學生': ('Adults and university students', '19 and over'),
     '高中、國中生': ('High school and junior high students', '13 to 18'),
     '小學生': ('Elementary school children', '7 to 12'),
     '4 歲以上幼兒': ('Young children', '4 to 6'),
    }
    _egm_price = ''
    for t in GM['price']:
        e = _EGM_TK.get(t['n'])
        if not e:
            _en_todo.append(f'吉卜力美術館：票種「{t["n"]}」沒有英文')
            continue
        _egm_price += (f'<tr><td class="nm"><b>{html.escape(e[0])}</b><br><small style="color:var(--dim)">{html.escape(e[1])}</small></td>'
                       f'<td class="nm">¥{t["p"]:,}</td></tr>')

    _egm_rows = ''.join(
        f'<tr><td class="nm"><b>{_EN_MONTH[x["m"] - 1]} {x["y"]}</b></td>'
        f'<td class="nm">{"On sale now" if x["sale"] < _gm_today else _egm_md(x["sale"]) + ", 10:00"}</td>'
        f'<td class="nm"><small>{_egm_closed(x["y"], x["m"])}</small></td></tr>'
        for x in _gm_months)

    _egm_sale_rule = ('Tickets for a whole month go on sale at 10:00 Japan time on the 10th of the month before. '
                      'For example, tickets for January go on sale on December 10.')
    _egm_slots = ('There are seven entry times: 10:00, 11:00, 12:00, 13:00, 14:00, 15:00 and 16:00. You must enter within an hour of the time on your ticket. '
                  "Visits aren't timed: once you're in, you can stay until closing.")
    _egm_closed_note = ('As a rule the museum closes on Tuesdays, plus a New Year break and maintenance closures that vary each year. '
                        'It was closed for maintenance from November 4 to 18, 2026, and reopened on November 19.')
    _egm_price_note = 'Children under 4 are free and need no booking. There are no group tickets or discounts of any kind.'
    _egm_fee = ('The museum announced that from tickets for November 2026, it uses a new QR-code ticket system with a ¥110 system fee per ticket.')
    _egm_lawson_how = ("The museum's English page links to Lawson Ticket's English site. You pay by credit card, and you have to accept Lawson's terms of use first.")
    _egm_lawson_pickup = 'How you collect your tickets and get in is explained at checkout on the English ticket page; follow what it says there.'
    _egm_lawson_jp = ('The Japanese version requires a Lawson WEB membership and phone verification. Its e-tickets are only for people living in Japan '
                      '(you need a Japanese mobile number starting 090, 080 or 070 that can receive texts), and paper tickets have to be collected from a machine in a Lawson store in Japan. '
                      'For overseas visitors, the English site is the practical option.')
    _egm_jtb_what = ("An English-guided bus day trip of about 8.5 hours, meeting on the 3rd floor of the Keio Plaza Hotel's main building in Shinjuku. "
                     'It spends about 2.5 hours at the museum, also visits the Edo-Tokyo Open Air Architectural Museum, includes lunch, and gives everyone a museum teacup.')
    _egm_jtb_watch = ("The guide doesn't go into the museum or guide you inside. You can't meet the tour at the museum or join partway. "
                      "JTB says the tour is for overseas visitors, so people living in Japan can't book it.")
    _egm_rules = [
        "Tickets are in your name: the buyer's name is printed on them. Book with the account of someone who is actually going; you can't buy for people who won't be there.",
        "Once bought, the name and date can't be changed, and tickets can't be refunded.",
        'Each account can buy once a month, up to 6 tickets. Sales stop when tickets sell out.',
        'Everyone in the group enters together with the buyer. ID may be checked at the entrance, so bring your passport.',
        "The museum doesn't sell tickets at the door, so you can't buy on the day.",
        'Resold tickets are refused at the entrance, and the official site says buying tickets to resell may be against the law.',
    ]
    _egm_inside = [
        "No photos or video inside the museum.",
        "No re-entry.",
        "Strollers are left in the stroller area; you can't push them inside.",
        'There are 96 free lockers: put in a ¥100 coin, which you get back. Ask staff about bags too big for them.',
        "No eating or drinking inside. Food from the Straw Hat Cafe is eaten in the cafe or on the terrace in front.",
        "The Catbus inside is only for children of elementary school age and younger.",
        'In bad weather the rooftop (where the robot soldier stands) may be closed.',
        'The shop, cafe and reading room take credit cards, e-money and QR-code payments.',
    ]
    _egm_access = [
        'From Shinjuku, the JR Chuo Line rapid train takes about 20 minutes to Mitaka Station.',
        "From Mitaka Station's south exit it's about a 15-minute walk along the Tamagawa Josui canal, with signs to the museum on the way.",
        "Or take the community bus from stop 9 at Mitaka Station's south exit, about 5 minutes. Adults ¥230 (cash or IC card); children ¥120 cash or ¥50 by IC card. "
        "It doesn't run on closing days, and round-trip tickets are no longer sold.",
        'From Kichijoji Station or Inokashira-koen Station, it is about a 15-minute walk through Inokashira Park.',
        'There is no parking.',
    ]

    _egm_park = EN_PAGES.get('/japan-ghibli-park/')

    if _gm_next:
        _egm_left = (_gm_next['sale'] - _gm_today).days
        _egm_tans = (f'Tickets for {_EN_MONTH[_gm_next["m"] - 1]} {_gm_next["y"]} go on sale {_egm_md(_gm_next["sale"])}, 10:00 Japan time, '
                     + ('today' if _egm_left == 0 else ('tomorrow' if _egm_left == 1 else f'in {_egm_left} days')))
    else:
        _egm_tans = _egm_sale_rule

    _egm_faq = [
     ('When do Ghibli Museum tickets go on sale?',
      _egm_sale_rule + (f' The next sale is on {_EN_MON[_gm_next["sale"].month - 1]} {_gm_next["sale"].day}, '
                        f'for visits in {_EN_MONTH[_gm_next["m"] - 1]} {_gm_next["y"]}. It is first come, first served, not a lottery.' if _gm_next else '')),
     ('How can overseas visitors buy tickets?',
      "The museum's official site gives two ways to buy from abroad: Lawson Ticket's English site for tickets on their own, or a JTB bus day trip. "
      + _egm_lawson_jp),
     ('What if tickets are sold out?',
      "The museum doesn't sell tickets at the door, so you can't buy on the day. Look at JTB's bus day trip, which bundles a ticket with transport and lunch. "
      "Be careful with tickets from anywhere else: they carry the buyer's name, and resold tickets are refused at the entrance."),
     ('Can I get a refund or change the date?', "No. The official site says the name and date can't be changed and tickets can't be refunded."),
     ('What ID do I need?', 'The buyer\'s identity may be checked at the entrance, so bring your passport. Everyone in the group enters with the buyer.'),
     ('Can I take photos inside?', 'No. The official site says photos and video are not allowed inside the museum.'),
     ('Do children need tickets?', 'Children 4 and over need a ticket; ages 4 to 6 are ¥100. ' + _egm_price_note),
     ('Are the Ghibli Museum and Ghibli Park the same place?',
      "No. The Ghibli Museum is in Mitaka, Tokyo. Ghibli Park in Aichi Prefecture is a different place, with separate tickets that aren't interchangeable."),
    ]
    _egm_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _egm_faq]},
                         ensure_ascii=False)

    write('en/japan-ghibli-museum/index.html',
      en_head('Ghibli Museum Tickets: How to Buy From Abroad, When They Go on Sale, and What to Do if They Sell Out',
              'Ghibli Museum tickets in Mitaka, Tokyo go on sale at 10:00 Japan time on the 10th for the following month. '
              "Overseas visitors buy on Lawson Ticket's English site or join JTB's bus day trip. Prices, name and passport rules, closed days and how to get there.",
              '/japan-ghibli-museum/', '<script type="application/ld+json">' + _egm_ld + '</script>')
      + en_topnav('/japan-ghibli-museum/')
      + '<h1>Ghibli Museum tickets: how to buy from abroad</h1>'
      + '<p class="lede">The Ghibli Museum, Mitaka sits beside Inokashira Park in Mitaka, western Tokyo. Every visit is booked in advance for a set date and time, '
        "and the museum doesn't sell tickets at the door. The rules and prices below are from the museum's official site and its official ticket seller, Lawson Ticket, "
        f'checked on {GM["checked"]}.</p>'
      + '<div class="today">'
        f'<div class="tday">From the official site, checked on {GM["checked"]}</div>'
        f'<div class="tans">{_egm_tans}</div>'
        "<div class=\"tsub\">First come, first served, not a lottery. From abroad, buy on Lawson Ticket's English site; "
        "tickets can't be refunded or changed.</div></div>"
      + '<div class="tldr"><ul>'
        '<li><b>Tickets carry your name</b>: book with the account of someone who is going. ID may be checked, and the group enters together.</li>'
        '<li><b>One purchase per account per month, up to 6 tickets</b>: buy for the whole group at once.</li>'
        '<li><b>No photos inside</b>, and no re-entry.</li>'
        '</ul></div>'
      + '<h2>Which months are on sale</h2>'
      + '<div class="tw"><table><tr><th>Month of visit</th><th>On sale (Japan time)</th><th>Closed days</th></tr>'
      + _egm_rows + '</table></div>'
      + f'<p class="disc">Sale dates are worked out from the official rule. Open {GM["hours"]}. {html.escape(_egm_slots)} '
        f'{html.escape(_egm_closed_note)}</p>'
      + '<h2>Prices</h2>'
      + '<div class="tw"><table><tr><th>Ticket</th><th>Price</th></tr>' + _egm_price + '</table></div>'
      + f'<p class="disc">{html.escape(_egm_price_note)} {html.escape(_egm_fee)} Prices include tax.</p>'
      + '<h2>Where to buy</h2>'
      + "<p class=\"lede\">The museum's official site says there are only two ways to buy from abroad: Lawson Ticket's English site, or JTB's bus day trip.</p>"
      + "<div class=\"card\"><h3>Tickets only: Lawson Ticket's English site</h3><ul>"
        f'<li><b>How:</b> {html.escape(_egm_lawson_how)}</li>'
        f'<li><b>On sale:</b> {html.escape(_egm_sale_rule)}</li>'
        f'<li><b>Collecting tickets:</b> {html.escape(_egm_lawson_pickup)}</li>'
        f'<li><b>Japanese version:</b> {html.escape(_egm_lawson_jp)}</li></ul>'
        f'<a class="cta" href="{html.escape(GM["lawson_en"]["url"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🎟️</span><span class="ct"><b>Buy on Lawson Ticket (English)</b>'
        "<s>The ticket page the museum's site links to, at the official yen price</s></span><span class=\"ca\">→</span></a></div>"
      + '<div class="card"><h3>Sold out: JTB Ghibli Museum bus day trip</h3><ul>'
        f'<li><b>The tour:</b> {html.escape(_egm_jtb_what)}</li>'
        f'<li><b>Good to know:</b> {html.escape(_egm_jtb_watch)}</li></ul>'
        f'<a class="cta" href="{html.escape(GM["_來源"]["jtb"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🚌</span><span class="ct"><b>JTB Sunrise Tours: the Ghibli Museum bus tour</b>'
        '<s>Ticket, transport and lunch together; costs more than a ticket on its own</s></span><span class="ca">→</span></a></div>'
      + '<p class="disc">Lawson Ticket and JTB Sunrise Tours are the official channels; this site earns nothing from them.</p>'
      + '<h2>Rules to know before you buy</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(r)}</li>' for r in _egm_rules) + '</ul>'
      + '<h2>On the day</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(r)}</li>' for r in _egm_inside) + '</ul>'
      + '<h2>Getting there</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(r)}</li>' for r in _egm_access) + '</ul>'
      + (f'<p class="lede">Going to Ghibli Park in Aichi Prefecture too? See <a href="{U(_egm_park)}">how to get Ghibli Park tickets</a>.</p>'
         if _egm_park else '')
      + faq_visible(_egm_faq, 'FAQ')
      + '<p class="disc">Sale rules, prices and entry rules are as stated by the official Ghibli Museum site.</p>'
      + en_foot())
    pages.append(('/en/japan-ghibli-museum/', 0.6))
