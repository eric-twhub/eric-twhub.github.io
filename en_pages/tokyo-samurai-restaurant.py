# page: /tokyo/samurai-restaurant/ | SAMURAI RESTAURANT, Shinjuku: show times and daily prices | Tickets and attractions
# 新宿武士餐廳英文版。資料同 samurai.json；逐日價格沿用中文段的 _sr_day／_sr_days／_sr_last／_sr_drop，選日期的小工具照中文版另做一份英文的（日本時間）。
# _ESR_OF 是翻譯當時 samurai.json（不含 checked、periods、closed、bookable_to、voices、_說明）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 英文頁不放台幣、機票、「去過的人怎麼說」（只有中文論壇）與 63 ANGEL 互連；KKday 只放中文段本來就有的 533653（英文商品頁）。
# 注意：全域的 SR 後面被滑雪場段（skiresort.json）重用，這裡自己重讀 samurai.json，逐日判斷也自己做一份（邏輯同中文段 _sr_day）。
if os.path.exists('samurai.json') and '_sr_days' in globals():
    _ESRD = json.load(open('samurai.json', encoding='utf-8'))

    def _esr_day(d):
        iso = d.isoformat()
        for a, b in _ESRD['closed']:
            if a <= iso <= b:
                return 'closed', None
        if d > _sr_last:
            return 'tbd', None
        for pr in _ESRD['periods']:
            if pr['from'] <= iso <= pr['to']:
                return 'price', pr['p']
        return 'none', None

    _ESR_OF = 'cca28a49'
    _esr_src = {k: v for k, v in _ESRD.items() if k not in ('checked', 'periods', 'closed', 'bookable_to', 'voices', '_說明')}
    _esr_h = hashlib.sha1(json.dumps(_esr_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _esr_h != _ESR_OF:
        _en_todo.append(f'武士餐廳：samurai.json 改過（新雜湊 {_esr_h}），對照英文更新後改 _ESR_OF')

    _esr_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _esr_md(d):
        return f'{_esr_wd[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    _ESR_TBD = 'Not open for booking yet'

    def _esr_cells(d):
        st, p = _esr_day(d)
        if st == 'price':
            return [[f'¥{x:,}', ''] for x in p]
        txt = {'closed': 'No bookings', 'tbd': _ESR_TBD, 'none': 'Not stated'}[st]
        return [[txt, ''] for _ in _ESRD['shows']]

    def _esr_note(d):
        st, p = _esr_day(d)
        if st == 'closed':
            return "The official booking system doesn't take bookings for this day (New Year period)."
        if st == 'tbd':
            return f"Official booking is only open up to {_esr_md(_sr_last)}; this day's price isn't out yet."
        if st == 'none':
            return "The official site doesn't give a price for this day."
        return f'Official online price: show 1 ¥{p[0]:,}, shows 2 and 3 ¥{p[1]:,}.'

    _esr_data = {d.isoformat(): [_esr_md(d), _esr_note(d), _esr_cells(d)] for d in _sr_days}
    _esr_c0 = _esr_cells(_sr_t)
    _ESR_SHOW = {'第 1 場': 'Show 1', '第 2 場': 'Show 2', '第 3 場': 'Show 3'}
    _esr_shows = []
    for _n, _o, _s, _e in _ESRD['shows']:
        if _n not in _ESR_SHOW:
            _en_todo.append(f'武士餐廳：場次「{_n}」沒有英文')
        _esr_shows.append((_ESR_SHOW.get(_n, f'Show {len(_esr_shows) + 1}'), _o, _s, _e))

    _esr_pk = (
        '<div class="tdpk" id="srpk" hidden><b>Which day are you going?</b><div class="tdch" id="srch"></div>'
        '<label class="tdmore">A later date<input type="date" id="srdt"></label>'
        f'<p class="disc">You can pick up to {_esr_md(_sr_days[-1])}. Official booking is open up to {_esr_md(_sr_last)}; '
        f'later days show "{_ESR_TBD}".</p></div>'
        '<div class="tw" id="srtb"><table><thead><tr><th>Show</th><th>Doors</th><th>Show time</th>'
        "<th id=\"srth\">Today's online price</th></tr></thead><tbody>"
        + ''.join(f'<tr><td><b>{n}</b></td><td>{o}</td><td>{s}–{e}</td><td>{html.escape(c[0])}</td></tr>'
                  for (n, o, s, e), c in zip(_esr_shows, _esr_c0))
        + '</tbody></table></div>'
        + f'<p class="disc" id="srnote">Today in Japan, {_esr_md(_sr_t)}: {html.escape(_esr_note(_sr_t))}</p>')

    _esr_js = ('<script>(function(){var D=' + json.dumps(_esr_data, ensure_ascii=False, separators=(',', ':'))
      + ';var pk=document.getElementById("srpk");if(!pk)return;'
      'var t=new Date(Date.now()+324e5).toISOString().slice(0,10);'
      'var ks=Object.keys(D).sort().filter(function(k){return k>=t});if(!ks.length)return;'
      'var ch=document.getElementById("srch"),inp=document.getElementById("srdt"),th=document.getElementById("srth"),'
      'nt=document.getElementById("srnote"),rs=document.querySelectorAll("#srtb tbody tr"),bs=[];'
      'function show(k){var v=D[k];if(!v)return;'
      'for(var i=0;i<rs.length&&i<v[2].length;i++){rs[i].cells[3].textContent=v[2][i][0];}'
      'th.textContent=(k===t?"Today\'s":v[0]+":")+" online price";'
      'nt.textContent=(k===t?"Today in Japan, "+v[0]:v[0])+": "+v[1];'
      'bs.forEach(function(b){b.className=b.getAttribute("data-k")===k?"on":""});inp.value=k;}'
      'ks.slice(0,14).forEach(function(k){var b=document.createElement("button");b.type="button";'
      'b.setAttribute("data-k",k);b.textContent=k===t?"Today":D[k][0].replace(",","");'
      'b.onclick=function(){show(k)};ch.appendChild(b);bs.push(b);});'
      'inp.min=ks[0];inp.max=ks[ks.length-1];inp.onchange=function(){if(D[inp.value])show(inp.value)};'
      'pk.hidden=false;show(ks[0]);})();</script>')

    _esr_css = ('<style>'
      '.tdpk{border:2px dashed var(--edge);border-radius:14px;padding:12px 14px;margin:10px 0 14px;background:var(--paper)}'
      '.tdpk>b{color:var(--ink);font-size:1.02rem}'
      '.tdch{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}'
      '.tdch button{font:inherit;font-size:.88rem;padding:5px 10px;border:1.5px solid var(--edge);border-radius:999px;'
      'background:var(--card);color:var(--ink);cursor:pointer}'
      '.tdch button.on{background:#c2410c;border-color:#c2410c;color:#fff;font-weight:700}'
      '.tdmore{display:flex;align-items:center;gap:8px;font-size:.9rem;flex-wrap:wrap}'
      '.tdmore input{font:inherit;font-size:16px;padding:5px 8px;border:1.5px solid var(--edge);border-radius:8px;background:var(--card)}'
      '.tdpk .disc{margin:8px 0 0}'
      '@media(max-width:600px){#srtb thead{display:none}#srtb table,#srtb tbody,#srtb tr,#srtb td{display:block;width:auto}'
      '#srtb tr{border:1px solid var(--line);border-radius:10px;margin:0 0 10px;padding:8px 12px;background:var(--card)}'
      '#srtb td{border:0;padding:2px 0}#srtb td:first-child{font-size:1.02rem}'
      '#srtb td:nth-child(2)::before{content:"Doors: ";color:var(--dim);font-size:.8rem}'
      '#srtb td:nth-child(3)::before{content:"Show time: ";color:var(--dim);font-size:.8rem}'
      '#srtb td:nth-child(4)::before{content:"Online price: ";color:var(--dim);font-size:.8rem}}'
      '</style>')

    _esr_kk = _ESRD['kkday']
    _esr_ad = adbox_tickets(
        [{'provider': 'kkday', 'id': _esr_kk['id'], 'url': f'https://www.kkday.com/en/product/{_esr_kk["id"]}',
          'name': 'Samurai show ticket at SAMURAI RESTAURANT', 'area': 'Kabukicho, Shinjuku', 'note': 'Free cancellation up to 2 days before'}],
        'en_tokyo-samurai-restaurant', 'Book ahead on KKday',
        'Plans with drinks, sweets, sushi or an izakaya meal; more flexible cancellation than the official site.',
        "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    _esr_kk_cancel = 'free cancellation up to 2 days before the date of use'
    _esr_kk_plans = [
        'Show + 2 drink tickets + matcha and Japanese sweets',
        'Show + 3 drink tickets',
        'Show + sushi + 1 drink ticket',
        'Show + 2 drinks + lunch or dinner at a nearby izakaya (some only at weekends)',
    ]
    _esr_seat = ("KKday's product page says you can reserve a specific seat in advance, but the official booking page says seats can't be chosen; "
                 'the two disagree.')
    _esr_includes = ('The official price includes entry plus a choice of a bento or 2 drinks (one choice per person; the bento comes with a bottle of water)')
    _esr_entry = 'the entrance is the door of GIRA GIRA GIRLS'
    _esr_addr = 'B1F, 1-7-7 Kabukicho, Shinjuku-ku, Tokyo'
    _esr_rules = [
        'No one under 18. Age is checked at the door, so bring ID that shows your age, such as a passport; without it you may be turned away',
        'No alcohol for under-20s',
        'The official site says the show has no adult content',
        'Drunk guests may be refused entry',
        'Check in at least 15 minutes before the show starts',
        'No outside food or drink; extra orders on site are cash only',
        'Free lockers; large luggage can be left at the counter',
        'Halal and vegetarian meals are available; let them know in advance if you use a wheelchair',
    ]
    _esr_terms = [
        'Official online bookings are paid by credit card or bank transfer',
        "You can't choose your seat",
        'No refunds or date changes for personal reasons; refunds only if the show is cancelled because of a natural disaster or equipment failure',
        "The official FAQ says you can turn up without booking, but you may not get in if it's full",
    ]
    _esr_bento = ['Sukiyaki beef bento', 'Vegetarian bento', 'Samurai sushi', 'Samurai ramen', 'Vegetarian ramen', 'Samurai udon', 'Samurai BBQ']
    _ESR_SHOWINFO = {
        '表演類型': ('What kind of show',
            'The official site describes a light-and-sound show with samurai, dancers and robots performing together. Its column mentions taiko drums, '
            "a live band and tate (殺陣, stage sword fighting); the costumes are modern rather than traditional armour, and you don't need Japanese to follow it"),
        '新節目': ('New program',
            "On Nov 12 the official site announced a new program, 'ETERNAL STAND-OFF'; the one from Oct 22 was called 'PHOENIX'. "
            'The announcements are just a poster, with no breakdown of the content'),
        '一場多長': ('How long', 'The FAQ says about 90 minutes with a short break; the show-times page gives 100-minute slots'),
        '觀眾可以做什麼': ('What the audience does',
            'The column says you get a colored LED light stick at entry, and the audience is encouraged to cheer and pick a favorite performer (oshi, 推し). '
            "You can borrow a happi coat to wear, and there's a merchandise area. The official site says nothing about tipping"),
        '不是成人秀': ('Not an adult show',
            'The official site says shows in this time slot have no adult content, and the FAQ says it suits all ages; '
            "but because it's held in the GIRA GIRA GIRLS venue, only 18 and over are admitted"),
        '拍照': ('Photos', "The official site doesn't say whether you can take photos; on Oct 19 it announced a new 'AI Photo' service"),
    }
    _ESR_SRCN = {'SAMURAI RESTAURANT 官網': 'SAMURAI RESTAURANT official site', '官網專欄': 'Official column', '場次': 'Show times'}
    _ESR_UNV = {
        '哪幾天固定公休': ('Regular closing days',
            "The official site doesn't list any. When the booking system was checked on Nov 21, up to Jan 31 only Dec 31 to Jan 4 couldn't be booked."),
        '2 月以後的價格與場次': ('Prices and shows from February', 'Official booking is only open until Jan 31.'),
        '現場直接買票多少錢': ('The price at the door', "The show-times page only gives 'from' prices for booking online, not door prices."),
        '表演多長': ('Show length', 'The FAQ says about 90 minutes including a break; the show-times page gives 100 minutes.'),
        '能不能拍照': ('Photos', 'Not stated on the official site.'),
        '跟以前的機器人餐廳是什麼關係': ('Any link with the former Robot Restaurant', "The official site doesn't mention the Robot Restaurant."),
    }
    _ESR_SEC = 'The show: how the official site describes it'
    _esr_show = ''
    _shw = _ESRD.get('show') or {}
    if _shw.get('items'):
        _li = ''
        for _t, _d in _shw['items']:
            if _t not in _ESR_SHOWINFO:
                _en_todo.append(f'武士餐廳：表演介紹「{_t}」沒有英文')
                continue
            _li += f'<li><b>{html.escape(_ESR_SHOWINFO[_t][0])}.</b> {html.escape(_ESR_SHOWINFO[_t][1])}.</li>'
        _esr_show = (f'<h2>{_ESR_SEC}</h2><div class="tldr"><ul>' + _li + '</ul></div>'
                     + ('<p class="disc">Sources: ' + ', '.join(
                         f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener">{html.escape(_ESR_SRCN.get(n, "Source"))}</a>'
                         for n, u in _shw.get('src', [])) + '</p>' if _shw.get('src') else ''))
    _esr_un = ''
    for _u in _ESRD['unverified']:
        if _u['what'] not in _ESR_UNV:
            _en_todo.append(f'武士餐廳：查不到的「{_u["what"]}」沒有英文')
            continue
        _esr_un += f'<li><b>{html.escape(_ESR_UNV[_u["what"]][0])}</b>: {html.escape(_ESR_UNV[_u["what"]][1])}</li>'
    if (len(_ESRD['rules']) != len(_esr_rules) or len(_ESRD['official_terms']) != len(_esr_terms)
            or len(_ESRD['bento']) != len(_esr_bento) or len(_esr_kk['plans']) != len(_esr_kk_plans)):
        _en_todo.append('武士餐廳：rules／official_terms／bento／KKday plans 的條數和英文對不上')

    _esr_shows_txt = ', '.join(f'{s} ({o} doors)' for n, o, s, e in _esr_shows)
    _esr_drop_s = (f'From {_esr_md(_sr_drop[0])} the official price drops to ¥{_sr_drop[1][0]:,} for show 1 and ¥{_sr_drop[1][1]:,} for shows 2 and 3. '
                   if _sr_drop else '')
    _esr_cl_s = ''.join(f"The official booking system doesn't take bookings from {_esr_md(a)} to {_esr_md(b)}. " for a, b in _sr_cl)

    _esr_faq = [
        ('How much is SAMURAI RESTAURANT?',
         (f"Today's ({_esr_md(_sr_t)}) official online price is ¥{_sr_p0[0]:,} for show 1 and ¥{_sr_p0[1]:,} for shows 2 and 3. "
          if _sr_st0 == 'price' else '')
         + f'{_esr_includes}. ' + _esr_drop_s + 'Prices can change from day to day; pick a date at the top of this page to check.'),
        ('What time are the shows?',
         f'The official site lists three shows a day, all in the daytime: {_esr_shows_txt}. Check in at least 15 minutes before the show starts.'),
        ('Is there an age limit?',
         'The official site says no one under 18 is admitted. Age is checked at the door, so bring ID that shows your age, such as a passport. '
         'No alcohol is served to under-20s.'),
        ('Can I just turn up without booking?',
         "The official FAQ says you can, but you may not get in if it's full. Official bookings are paid by credit card or bank transfer, "
         "with no refunds or date changes for personal reasons."),
        ('Should I book on the official site or KKday?',
         "Official bookings can't be refunded or changed for personal reasons. The KKday product offers " + _esr_kk_cancel
         + ', and different plans (with matcha sweets, sushi or a meal at a nearby izakaya). See the KKday page for its prices; this site doesn\'t list them. '
         + _esr_seat),
        ('Is this the old Robot Restaurant?',
         "The official site doesn't mention the Robot Restaurant, and doesn't say how the two are related. This page only covers what SAMURAI RESTAURANT's own site says."),
    ]
    _esr_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _esr_faq]},
                         ensure_ascii=False)

    _esr_decks = EN_PAGES.get('/tokyo/observation-decks/')

    write('en/tokyo/samurai-restaurant/index.html',
      en_head('SAMURAI RESTAURANT Shinjuku: Show Times, Daily Prices and Booking',
              'SAMURAI RESTAURANT in Kabukicho, Shinjuku, has three daytime shows, at '
              + ', '.join(s for n, o, s, e in _esr_shows)
              + '. Pick a date to see the official online price; it includes a bento or two drinks. No entry under 18, no refunds on official bookings, '
              'and how the KKday plans differ.',
              '/tokyo/samurai-restaurant/', '<script type="application/ld+json">' + _esr_ld + '</script>' + _esr_css)
      + en_topnav('/tokyo/samurai-restaurant/')
      + '<h1>SAMURAI RESTAURANT in Shinjuku: what to know before you go</h1>'
      + '<p class="lede">SAMURAI RESTAURANT is in a basement in Kabukicho, Shinjuku. All three shows a day are in the daytime, and the ticket price '
        f'covers entry plus a choice of a bento or 2 drinks. The official site says {html.escape(_esr_entry)}.</p>'
      + ('<div class="today">'
         f'<div class="tday">Today in Japan, {_esr_md(_sr_t)}: official online price</div>'
         f'<div class="tans">Show 1 <b>¥{_sr_p0[0]:,}</b>, shows 2 and 3 ¥{_sr_p0[1]:,}</div>'
         '<div class="tsub">Includes entry and a bento or 2 drinks. ' + _esr_drop_s + _esr_cl_s + '</div></div>'
         if _sr_st0 == 'price' else '')
      + _esr_show
      + '<h2>Prices by date</h2>'
      + _esr_pk
      + f'<p class="disc">Prices are from the official booking system (checked on {_ESRD["checked"]}), per person, booking online. '
        f'{html.escape(_esr_includes)}. The official site doesn\'t give a price for buying at the door.</p>'
      + '<h2>How to book</h2><div class="tldr"><ul>'
        '<li><b>Official online booking.</b> Choose the date, show and number of people, and pay by credit card or bank transfer.</li>'
        + ''.join(f'<li>{html.escape(r)}.</li>' for r in _esr_terms)
        + f'<li><b>Phone.</b> {_ESRD["tel"]} ({_ESRD["tel_hours"].replace("～", " to ")}).</li>'
        '</ul></div>'
      + f'<p class="lede">Official: <a href="{_ESRD["site"]}" rel="nofollow noopener" target="_blank">samurai-restaurant.tokyo</a>'
        f' · <a href="{_ESRD["showhours"]}" rel="nofollow noopener" target="_blank">show times</a>'
        f' · <a href="{_ESRD["resv"]}" rel="nofollow noopener" target="_blank">online booking</a>'
        f' · <a href="{_ESRD["food"]}" rel="nofollow noopener" target="_blank">food and drinks</a>'
        f' · <a href="{_ESRD["instagram"]}" rel="nofollow noopener" target="_blank">Instagram</a></p>'
      + '<h3>KKday plans</h3>'
      + f"<p class=\"lede\">KKday sells tickets for the show ({html.escape(_esr_kk_cancel)}), with plans that differ from the official site's:</p>"
      + '<div class="tldr"><ul>' + ''.join(f'<li>{html.escape(x)}</li>' for x in _esr_kk_plans) + '</ul></div>'
      + f'<p class="disc">{html.escape(_esr_seat)}</p>'
      + _esr_ad
      + '<h2>House rules</h2><div class="tldr"><ul>' + ''.join(f'<li>{html.escape(r)}.</li>' for r in _esr_rules) + '</ul></div>'
      + '<h3>Bento choices</h3>'
      + '<p class="lede">The bento on the official food page: ' + ', '.join(html.escape(b) for b in _esr_bento)
        + f'. Each comes with a bottle of water, or you can choose 2 drinks instead. For extra orders and prices, see the '
        f'<a href="{_ESRD["food"]}" rel="nofollow noopener" target="_blank">official food page</a>.</p>'
      + '<h2>Address</h2><div class="tldr"><ul>'
        f'<li><b>Address.</b> {html.escape(_esr_addr)} '
        f'<a href="https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(_ESRD["map_q"], safe="")}" '
        'target="_blank" rel="nofollow noopener">📍 Open in Google Maps</a></li>'
        f'<li><b>Entrance.</b> The official site says {html.escape(_esr_entry)}.</li>'
        f'<li><b>Hours.</b> {_ESRD["hours"].replace("～", " to ")}</li>'
        '</ul></div>'
      + "<h2>What this page couldn't confirm</h2><div class=\"tldr\"><ul>" + _esr_un + '</ul></div>'
      + faq_visible(_esr_faq, 'FAQ')
      + (f'<div class="cities"><a class="ct" href="{U(_esr_decks)}"><b>🌃 Tokyo observation decks</b>'
         '<s>Pick a date for opening hours and prices</s></a></div>' if _esr_decks else '')
      + f'<p class="disc">Based on the SAMURAI RESTAURANT official site and its booking system, checked on {_ESRD["checked"]}. '
        'Prices, show times and rules can change at any time; the official site is what counts. This page has no connection with the venue.</p>'
      + _esr_js
      + en_foot(True))
    pages.append(('/en/tokyo/samurai-restaurant/', 0.6))
