# page: /tokyo/market/ | Tokyo markets: antique, flea and handmade market dates | Shopping
# page: /kyoto/market/ | Kyoto markets: To-ji, Kitano Tenmangu and handmade market dates | Shopping
# page: /osaka/market/ | Osaka markets: Shitenno-ji fair days, flea and handmade market dates | Shopping
# 東京、京都、大阪市集頁的英文版（中文：gen.py「東京、京都、大阪的市集」區段 _mk_page，資料 markets.json）。
# 英文在 en_pages/data/markets-en.json：items 以 id 為鍵，_h 是翻譯當時中文那一項 _EMK_TXT 欄位的雜湊，
# 對不上的那一項英文頁先不放、印「英文版待更新」（改完英文把 _h 換成印出的新值）。已經全部辦完的場次不用翻。
# cities.<城>.intro 的 _h 是中文 intro 的雜湊，對不上照樣出頁但印待更新；unverified 以中文字串對應，沒英文的那條先不放。
# 日期、下一場、日期按鈕、FAQ 數字都從中文資料當場算。日期按鈕的 JS 是中文那份的英文版（標籤、星期改英文）。
# 中文頁這三頁沒有聯盟連結，英文頁也不放；頁尾用 en_foot(False)。全域變數 _emk_ 開頭，json 重新從檔案讀。
if os.path.exists('markets.json') and os.path.exists('en_pages/data/markets-en.json'):
    _emk_D = json.load(open('markets.json', encoding='utf-8'))
    _emk_E = json.load(open('en_pages/data/markets-en.json', encoding='utf-8'))
    _EMK_TXT = ('zh', 'ja', 'where', 'station', 'pattern', 'time', 'fee', 'rain', 'note', 'days', 'g')
    _emk_hash = lambda o: hashlib.sha1(json.dumps(o, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    _emk_ih = lambda x: _emk_hash({k: x.get(k) for k in _EMK_TXT})
    _emk_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date().isoformat()
    _emk_DD = datetime.date.fromisoformat
    _EMK_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    _emk_d = lambda s: f'{_EMK_WD[_emk_DD(s).weekday()]}, {_EN_MON[_emk_DD(s).month - 1]} {_emk_DD(s).day}'
    _EMK_G = [('yearend', 'Year-end markets'), ('temple', 'Temple and shrine fair days'), ('antique', 'Antique markets'),
              ('flea', 'Flea markets'), ('craft', 'Handmade markets'), ('farmers', 'Farmers markets')]
    _EMK_CITY = {'tokyo': '/tokyo/market/', 'kyoto': '/kyoto/market/', 'osaka': '/osaka/market/'}

    def _emk_up(x):
        return [d for d in x['days'] if d >= _emk_today]

    def _emk_li(x, E):
        up = _emk_up(x)
        soon = (_emk_DD(up[0]) - _emk_DD(_emk_today)).days <= 7
        badge = (f'<span class="xbadge{" on" if soon else ""}">'
                 + ('Today' if up[0] == _emk_today else f'Next: {_emk_d(up[0])}') + '</span>')
        if len(up) <= 6:
            when = '<b>Dates:</b> ' + '; '.join(_emk_d(d) for d in up)
        else:
            when = (f'<b>Dates:</b> {html.escape(E["pattern"])} (next {len(up)} days: '
                    + '; '.join(_emk_d(d) for d in up[:4]) + ' …)')
        bits = [when]
        for k, lab in (('time', 'Hours'), ('fee', 'Entry'), ('rain', 'If it rains'), ('station', 'Getting there')):
            if E.get(k):
                bits.append(f'<b>{lab}:</b> ' + html.escape(E[k]))
        note = f'<div class="xt">{html.escape(E["note"])}</div>' if E.get('note') else ''
        ja = f'<span class="fdja" lang="ja">{html.escape(x["ja"])}</span>' if x.get('ja') and x['ja'] != E['name'] else ''
        src = f'<a href="{html.escape(x["src"])}" target="_blank" rel="nofollow noopener" hreflang="ja">Official page (Japanese)</a>'
        if x.get('src2'):
            src += f'　<a href="{html.escape(x["src2"])}" target="_blank" rel="nofollow noopener" hreflang="ja">Schedule</a>'
        return (f'<li data-d="{",".join(up)}"><div class="xh"><span class="xn">{html.escape(E["name"])}</span>{badge}</div>'
                f'<div class="xw">{html.escape(E["where"])}{ja}</div>'
                f'<div class="xt">{"<br>".join(bits)}</div>{note}<p class="xo">{src}</p></li>')

    _emk_css = globals().get('_mk_css', '')
    _emk_js = ('<script>(function(){var pk=document.getElementById("mkpk");if(!pk)return;'
      'var t=new Date(Date.now()+324e5).toISOString().slice(0,10);'
      'var li=[].slice.call(document.querySelectorAll("#mklist li[data-d]")),cnt={};'
      'li.forEach(function(e){e.getAttribute("data-d").split(",").forEach(function(d){if(d>=t)cnt[d]=(cnt[d]||0)+1})});'
      'var ks=Object.keys(cnt).sort();if(!ks.length)return;'
      'var ch=document.getElementById("mkch"),inp=document.getElementById("mkdt"),msg=document.getElementById("mkmsg"),bs=[],'
      'W=["Sun","Mon","Tue","Wed","Thu","Fri","Sat"],M=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];'
      'function lab(k){var d=new Date(k+"T00:00:00Z");return W[d.getUTCDay()]+", "+M[d.getUTCMonth()]+" "+d.getUTCDate()}'
      'function show(k){li.forEach(function(e){e.hidden=!!k&&e.getAttribute("data-d").split(",").indexOf(k)<0});'
      '[].forEach.call(document.querySelectorAll("#mklist .mkg"),function(g){var any=[].some.call(g.querySelectorAll("li"),function(e){return !e.hidden});g.hidden=!any});'
      'bs.forEach(function(b){b.className=b.getAttribute("data-k")===(k||"")?"on":""});'
      'msg.textContent=k?(cnt[k]?lab(k)+": "+cnt[k]+(cnt[k]>1?" markets":" market"):"No market on this page is on "+lab(k)+"."):"";inp.value=k||"";}'
      'function btn(k,txt){var b=document.createElement("button");b.type="button";b.setAttribute("data-k",k);b.innerHTML=txt;'
      'b.onclick=function(){show(k)};ch.appendChild(b);bs.push(b);}'
      'btn("","All");ks.slice(0,12).forEach(function(k){btn(k,(k===t?"Today":lab(k))+"<small>"+cnt[k]+"</small>")});'
      'inp.min=t;inp.max=ks[ks.length-1];inp.onchange=function(){show(inp.value)};pk.hidden=false;show("");})();</script>')

    def _emk_live(city):
        out = []
        for x in _emk_D['cities'][city]['items']:
            if not _emk_up(x):
                continue
            E = _emk_E['items'].get(x['id'])
            if not E:
                _en_todo.append(f'市集（{city}）：{x["id"]}（{x["zh"]}）沒有英文，加進 en_pages/data/markets-en.json')
                continue
            if E.get('_h') != _emk_ih(x):
                _en_todo.append(f'市集（{city}）：{x["id"]} 中文改過（新 _h {_emk_ih(x)}），對照更新英文後改 _h')
                continue
            out.append((x, E))
        return sorted(out, key=lambda t: _emk_up(t[0])[0])

    def _emk_page(city):
        C = _emk_D['cities'][city]
        CE = _emk_E['cities'][city]
        cname = CE['name']
        zu = _EMK_CITY[city]
        live = _emk_live(city)
        if not live:
            return
        if CE.get('_h') != _emk_hash(C.get('intro', '')):
            _en_todo.append(f'市集（{city}）：中文 intro 改過（新 _h {_emk_hash(C.get("intro", ""))}），對照更新英文後改 _h')
        last = max(_emk_up(x)[-1] for x, _ in live)
        mon = sorted({d[:7] for x, _ in live for d in _emk_up(x)})
        mon_txt = ', '.join(_EN_MONTH[int(m[5:]) - 1] for m in mon)
        mon_txt = (' and'.join(mon_txt.rsplit(',', 1)) if len(mon) > 1 else mon_txt)
        yr = sorted({m[:4] for m in mon})
        yr_txt = '-'.join(yr) if len(yr) > 1 else yr[0]
        secs = ''
        for g, gname in _EMK_G:
            L = [(x, E) for x, E in live if x['g'] == g]
            if L:
                secs += (f'<div class="mkg"><h2 id="{g}">{gname}</h2><ul class="xl">'
                         + ''.join(_emk_li(x, E) for x, E in L) + '</ul></div>')
        t0 = _emk_DD(_emk_today)
        soon = sorted({d for x, _ in live for d in _emk_up(x) if (_emk_DD(d) - t0).days <= 13})
        wk = [d for d in soon if _emk_DD(d).weekday() >= 5][:4]
        wk_txt = '; '.join(f'{_emk_d(d)}: ' + ', '.join(E['name'] for x, E in live if d in x['days']) for d in wk)
        n_free = sum(1 for x, _ in live if x.get('fee', '').startswith('免費'))
        unv = []
        for u in C.get('unverified', []):
            if u in CE.get('unverified', {}):
                unv.append(CE['unverified'][u])
            else:
                _en_todo.append(f'市集（{city}）：查不到清單「{u[:30]}…」沒有英文')
        others = ''.join(
            f'<a class="ct" href="{U(EN_PAGES[p])}"><b>🧺 Markets in {_emk_E["cities"][c]["name"]}</b><s>Dates and hours</s></a>'
            for c, p in _EMK_CITY.items() if c != city and p in EN_PAGES)
        faq = [
            (f'What markets are on in {cname} in {_EN_MONTH[int(mon[0][5:]) - 1]}?',
             f'This page lists {len(live)} markets in {cname}, covering {mon_txt}: '
             + ', '.join(f'{E["name"]} (from {_emk_d(_emk_up(x)[0])})' for x, E in live[:6])
             + (' and more' if len(live) > 6 else '') + ". Every date is checked against the organizers' official site, "
             'and past dates drop off automatically.'),
        ]
        if wk_txt:
            faq.append((f'What markets are on in {cname} this weekend?', wk_txt + '. The date buttons on this page show just one day.'))
        if n_free:
            faq.append(('Do I have to pay to get into the markets?',
                        f'Of the {len(live)} markets on this page, {n_free} say on their official site that entry is free. '
                        "The others either don't say or charge an entry fee (see each market's Entry line)."))
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
            ensure_ascii=False)
        xm = EN_PAGES.get(f'/{city}/christmas/')
        write(f'en{zu}index.html',
          en_head(f'{cname} Markets {yr_txt}, {mon_txt}: Antique, Flea and Handmade Market Dates',
                  f'Market dates in {cname} for {mon_txt}: ' + ', '.join(E['name'] for _, E in live[:5])
                  + f' and more, {len(live)} in all. Each checked against the organizer\'s site, with hours, entry fees '
                  'and what happens if it rains. Pick a date to see only that day.',
                  zu, '<script type="application/ld+json">' + ld + '</script>' + _emk_css)
          + en_topnav(zu)
          + f'<h1>{cname} markets: which days have a market in {mon_txt}</h1>'
          + f'<p class="lede">{html.escape(CE["intro"])}</p>'
          + f'<div class="today"><div class="tday">Checked on {C["checked"]}</div>'
            f'<div class="tans">{len(live)} markets, with dates through {_emk_d(last)}</div>'
          + ('<div class="tsub">Coming weekends: ' + '; '.join(
              f'{_emk_d(d)}: {sum(1 for x, _ in live if d in x["days"])}' for d in wk)
             + '. Use the buttons below to see one day.</div>' if wk else '') + '</div>'
          + '<div class="mkpk" id="mkpk" hidden><b>Which day are you going?</b><div class="mkch" id="mkch"></div>'
            '<label class="mkmore">Another date<input type="date" id="mkdt"></label><p id="mkmsg"></p></div>'
          + '<div id="mklist">' + secs + '</div>'
          + (('<h2>Not on this page</h2><p class="lede">These often come up in other guides, but we couldn\'t find dates published by '
              'the organizers, so they aren\'t in the lists above.</p><div class="tldr"><ul>'
              + ''.join(f'<li>{html.escape(u)}</li>' for u in unv) + '</ul></div>') if unv else '')
          + '<h2>See also</h2><div class="cities">' + others
          + (f'<a class="ct" href="{U(xm)}"><b>🎄 {cname} at Christmas</b><s>Christmas markets and illuminations</s></a>' if xm else '')
          + (f'<a class="ct" href="{U(EN_PAGES["/japan-secondhand-shop/"])}"><b>♻️ Secondhand shops in Japan</b>'
             '<s>Treasure hunting on days without a market</s></a>' if '/japan-secondhand-shop/' in EN_PAGES else '')
          + '</div>'
          + faq_visible(faq, 'FAQ')
          + f'<p class="disc">Dates, hours and entry fees are as announced by each organizer; this page was checked on {C["checked"]}. '
            'Outdoor markets can be called off because of the weather, so check the official page again before you go.</p>'
          + _emk_js + en_foot(False))
        pages.append((f'/en{zu}', 0.6))

    for _emk_c in ('tokyo', 'kyoto', 'osaka'):
        if _emk_c in _emk_D['cities'] and _emk_c in _emk_E['cities']:
            _emk_page(_emk_c)
