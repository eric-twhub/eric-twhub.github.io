# page: /japan-ski/ | Japan ski lift tickets: the cheaper ways to buy, resort by resort | Winter and seasonal events
# 雪場纜車票英文版：總覽＋每個雪場一頁。資料同 ski-resorts.json（中文段落讀進來的 SKR）。
# 每一場的翻譯在 en_pages/data/ski/<slug>.json（只放文字，結構同中文），gen.py 開頭的 _SKI_EN 已經合併好、
# 檢查過雜湊與漏掉的中文；不在 _SKI_EN 的雪場沒有英文頁（中文頁也不會有切換鈕）。
# 總覽的文字在 en_pages/data/ski/_top.json，_h 是翻譯當時中文總覽欄位的雜湊，對不上照樣建、印待更新。
# 不放：KKday／Klook 版位（商品名是中文、連中文站）、氣象廳小區塊（文字是中文）。住宿與租車連 Trip.com 英文版。
# 「台灣旅客要注意的事」英文叫 Good to know；翻譯時台灣限定的內容（從台灣出發的航班之類）改寫成對所有旅客都成立的說法。
if 'SKR' in globals() and _SKI_EN and '/japan-ski/' in EN_PAGES:
    _ESK_TOPK = ('checked', 'season', 'desc', 'lede', 'answer', 'ways', 'faq')
    _esk_top_h = hashlib.sha1(json.dumps({k: SKR[k] for k in _ESK_TOPK}, ensure_ascii=False, sort_keys=True)
                              .encode('utf-8')).hexdigest()[:8]
    _ESK_T = json.load(open('en_pages/data/ski/_top.json', encoding='utf-8'))
    if _ESK_T.get('_h') != _esk_top_h:
        _en_todo.append(f'雪場英文總覽：中文總覽文字改過（新雜湊 {_esk_top_h}），對照改 en_pages/data/ski/_top.json')
    _en_todo.extend(_SKI_EN_TODO)
    _ESK_REG = _ESK_T['regions']

    def _esk_t(s):
        """[ja:国内] → lang=ja 的 span，其他照常跳脫。"""
        out, i = '', 0
        for m in re.finditer(r'\[ja:([^\]]*)\]', s):
            out += html.escape(s[i:m.start()]) + f'<span lang="ja">{html.escape(m.group(1))}</span>'
            i = m.end()
        return out + html.escape(s[i:])

    def _esk_pl(s):
        """純文字用（FAQ、meta description）：[ja:国内] 只留括號裡的字。"""
        return re.sub(r'\[ja:([^\]]*)\]', r'\1', s)

    def _esk_lk(u, t='Source'):
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener">{t}</a>' if u else ''

    def _esk_src(src):
        if not src:
            return ''
        if isinstance(src, str):
            return _esk_lk(src)
        return ' · '.join(_esk_lk(u, f'Source {i}') for i, u in enumerate(src, 1))

    _ESK_DIM = ('not listed', 'not found', "doesn't say", 'not announced', 'not published', "couldn't", 'not on sale',
                'not sold', 'no online', 'unknown')

    def _esk_p(v):
        if v is None or v == '':
            return '<small style="color:var(--dim)">Not listed</small>'
        if isinstance(v, (int, float)):
            return f'¥{int(v):,}'
        s = str(v)
        if re.fullmatch(r'[\d,]+', s):
            return f'¥{int(s.replace(",", "")):,}'
        if any(k in s.lower() for k in _ESK_DIM):
            return f'<small style="color:var(--dim)">{_esk_t(s)}</small>'
        return _esk_t(s)

    def _esk_trip(q, sub):
        q = dict(q)
        q.update({k: v for k, v in urllib.parse.parse_qsl(urllib.parse.urlsplit(P['hotel']['template']).query)
                  if k in ('Allianceid', 'SID', 'trip_sub3')})
        q['trip_sub1'] = sub
        return q

    def _esk_stay(R, E):
        lm = R.get('trip_lm')
        out = ''
        if lm:
            _id, _la, _lo, _n = lm
            q = _esk_trip({'countryId': 78, 'searchType': 'LM', 'optionId': _id, 'searchWord': _n, 'destName': _n,
                           'searchValue': f'13|{_id}*13*{_la}|{_lo}|{_n}|{_id}|1*1', 'listFilters': '17~5*17*5',
                           'crn': 1, 'adult': 2, 'curr': 'JPY', 'locale': 'en-US'}, f'en_ski_{R["slug"]}_hotel')
            u = 'https://www.trip.com/hotels/list?' + urllib.parse.urlencode(q)
            out += (f'<a class="cta" href="{html.escape(u)}" target="_blank" rel="nofollow noopener sponsored">'
                    f'<span class="ci">🏨</span><span class="ct"><b>Stay near {html.escape(E["name"])}</b>'
                    f'<s>Places to stay on Trip.com, closest to the resort first. Pick your dates there</s></span>'
                    f'<span class="ca">→</span></a>')
        _t = json.dumps(R.get('access'), ensure_ascii=False) + json.dumps(R.get('tips'), ensure_ascii=False)
        _car = bool(re.search('開車|自駕|租車|ドライブ|IC ', _t))
        if _car:
            q = _esk_trip({'locale': 'en-US', 'curr': 'JPY'}, f'en_ski_{R["slug"]}_car')
            u = 'https://www.trip.com/carhire/?' + urllib.parse.urlencode(q)
            out += (f'<a class="cta" href="{html.escape(u)}" target="_blank" rel="nofollow noopener sponsored">'
                    f'<span class="ci">🚗</span><span class="ct"><b>Drive to {html.escape(E["name"])}</b>'
                    f'<s>Compare rental cars on Trip.com. In winter, check the car comes with snow tires</s></span>'
                    f'<span class="ca">→</span></a>')
        if not out:
            return ''
        _h = ('Where to stay and driving there' if lm and _car else 'Where to stay' if lm else 'Driving there')
        return (f'<h2>{_h}</h2>' + out
                + '<p class="disc">Ad / partner links: these buttons go to Trip.com search results, and this site may earn a commission '
                  'if you book, at no extra cost to you.'
                + (' Distances in the hotel list are straight-line distances calculated by Trip.com, not walking or driving distances.'
                   if lm else '') + '</p>')

    def _esk_after(E):
        E = dict(E)
        for a in sorted(E.get('after') or [], key=lambda a: a['from']):
            if TODAY >= a['from']:
                E['ov'] = {**E['ov'], **(a.get('ov') or {})}
                for k in ('answer', 'desc'):
                    if a.get(k):
                        E[k] = a[k]
        return E

    _ESK = [(SKR['resorts'][s], _esk_after(_SKI_EN[s])) for s in SKR['order'] if s in _SKI_EN]
    _esk_foot_a = ('Prices on this page are in Japanese yen, as listed by each official source. Boxes marked Ad link to KKday; '
                   "if you book through them, this site may earn a commission at no extra cost to you.")
    _esk_foot_b = ('Prices on this page are in Japanese yen, as listed by each resort or ticket seller. Buttons marked as partner links go to Trip.com; '
                   "if you book through them, this site may earn a commission at no extra cost to you.")

    for R, E in _ESK:
        sl = R['slug']
        _zu = f'/japan-ski/{sl}/'
        _nm = E['name']
        _day = ''.join(
            f'<tr><td class="nm"><b>{_esk_t(r["period"])}</b></td>'
            f'<td>{_esk_p(r.get("window"))}</td><td>{_esk_p(r.get("online"))}</td>'
            f'<td class="nm"><small>{_esk_src(r.get("src"))}</small></td></tr>'
            for r in E.get('day_adult') or [])
        _oth = ''.join(
            f'<tr><td class="nm"><b>{_esk_t(r["name"])}</b></td><td>{_esk_p(r.get("price"))}</td>'
            f'<td class="nm"><small>{_esk_src(r.get("src"))}</small></td></tr>'
            for r in E.get('other_tickets') or [])
        _ways = '<ul class="xl">' + ''.join(
            f'<li><div class="xh"><span class="xn">{_esk_t(w["way"])}</span></div>'
            f'<div class="xt">{_esk_t(w["detail"])}</div>'
            f'<div class="xw">{_esk_src(w.get("src"))}</div></li>'
            for w in E.get('cheap_ways') or []) + '</ul>'
        _chan = ''.join(
            f'<tr><td class="nm"><b>{_esk_t(c["channel"])}</b></td>'
            '<td class="nm">' + (f'<b>{_esk_t(c["status"])}</b>' if c['status'].startswith('On sale')
                                 else f'<small style="color:var(--dim)">{_esk_t(c["status"])}</small>') + '</td>'
            f'<td>{_esk_p(c.get("price")) if c["status"].startswith("On sale") and c.get("price") else ""}</td>'
            f'<td>{_esk_t(c.get("cond") or "")}'
            + (f' {_esk_lk(c.get("url"), "Seller page")}' if c.get('url') else '') + '</td></tr>'
            for c in E.get('jp_channels') or [])
        _acc = ''.join(
            f'<tr><td class="nm"><b>{_esk_t(a["from"])}</b></td><td>{_esk_t(a["how"])}</td>'
            f'<td class="nm">{_esk_t(str(a.get("time") or ""))}</td><td>{_esk_p(a.get("price"))}</td>'
            f'<td>{_esk_t(a.get("reserve") or "")}</td>'
            f'<td class="nm"><small>{_esk_src(a.get("src"))}</small></td></tr>'
            for a in E.get('access') or [])
        _tips = '<div class="tldr"><ul>' + ''.join(
            f'<li>{_esk_t(t["text"])} {_esk_src(t.get("src"))}</li>' for t in E.get('tips') or []) + '</ul></div>'
        _unv = ''.join(f'<li>{_esk_t(x)}</li>' for x in E.get('unverified') or [])
        _faq = [(_esk_pl(q), _esk_pl(a)) for q, a in (E.get('faq') or [])]
        _sib = [(o, oe) for o, oe in _ESK if o['slug'] != sl and o['region'] == R['region']]
        _reg = _ESK_REG.get(R['region'], R['region'])
        _foot = en_foot(True)
        if _esk_foot_a not in _foot:
            _en_todo.append(f'{_zu} 英文版：en_foot 的分潤說明文字改了，頁尾要跟著改')
        write(f'en{_zu}index.html',
          en_head(f'{_nm} lift tickets: the cheaper ways to buy them ({SKR["season"]} season)', _esk_pl(E['desc']), _zu,
                  _alp_ld(_faq) if _faq else '')
          + en_topnav(_zu)
          + crumbs([('English guides', '/en/'), ('Japan ski lift tickets', '/en/japan-ski/'), (html.escape(_nm), None)])
          + f'<h1>{html.escape(_nm)} lift tickets: how to pay less</h1>'
          + f'<p class="lede">{_esk_t(E["lede"])}</p>'
          + f'<div class="today"><div class="tday"><span lang="ja">{html.escape(R["jp"])}</span> · {html.escape(_reg)}'
            f' · official prices checked on {_en_md(R["checked"])}</div>'
            f'<div class="tans">{_esk_t(E["answer"])}</div>'
            f'<div class="tsub">Season: {_esk_t(E["season"]["text"])} {_esk_src(E["season"].get("src"))}</div></div>'

          + '<h2>Adult 1-day ticket: ticket window vs online</h2>'
          + (f'<p class="lede">{_esk_t(E["day_note"])}</p>' if E.get('day_note') else '')
          + '<div class="tw"><table><thead><tr><th>Period</th><th>Ticket window</th><th>Online in advance</th><th>Source</th>'
            '</tr></thead><tbody>' + _day + '</tbody></table></div>'
          + (('<h3>Other tickets</h3><div class="tw"><table><thead><tr><th>Ticket</th><th>Price</th><th>Source</th>'
              '</tr></thead><tbody>' + _oth + '</tbody></table></div>') if _oth else '')

          + '<h2>Cheaper ways to buy</h2>' + _ways

          + '<h2>Do Japanese ticket sites sell it?</h2>'
          + "<p class=\"lede\">The presale sites people in Japan use. 'Not found' may just mean it isn't listed yet: search again once the season starts. "
            "Some of these sites are in Japanese only.</p>"
          + '<div class="tw"><table><thead><tr><th>Site</th><th>Status</th><th>Price</th><th>Conditions</th>'
            '</tr></thead><tbody>' + _chan + '</tbody></table></div>'

          + '<h2>IC card deposit, children and seniors</h2><div class="tldr"><ul>'
          + f'<li><b>IC card deposit.</b> {_esk_t(E["deposit"]["text"])} {_esk_src(E["deposit"].get("src"))}</li>'
          + f'<li><b>Children, students and seniors.</b> {_esk_t(E["kids_senior"]["text"])} {_esk_src(E["kids_senior"].get("src"))}</li>'
          + f'<li><b>Multi-resort passes.</b> {_esk_t(E["passes"]["text"])} {_esk_src(E["passes"].get("src"))}</li>'
          + '</ul></div>'

          + '<h2>Getting there</h2>'
          + '<div class="tw"><table><thead><tr><th>From</th><th>How</th><th>Time</th><th>Price</th>'
            '<th>Booking</th><th>Source</th></tr></thead><tbody>' + _acc + '</tbody></table></div>'
          + _esk_stay(R, E)

          + '<h2>Good to know</h2>' + _tips
          + ('<h2>Not confirmed yet</h2>' f'<div class="tldr"><ul>{_unv}</ul></div>' if _unv else '')

          + '<h2>See also</h2><div class="cities">'
          + f'<a class="ct" href="{U("/en/japan-ski/")}"><b>🎿 All ski resorts</b><s>Official prices and the cheaper way to buy, {len(_ESK)} resorts</s></a>'
          + ''.join(f'<a class="ct" href="{U("/en/japan-ski/" + o["slug"] + "/")}"><b>⛷️ {html.escape(oe["name"])}</b>'
                    f'<s>Also in {html.escape(_reg)}</s></a>' for o, oe in _sib[:4])
          + (f'<a class="ct" href="{U(EN_PAGES["/japan-ski-lift-ticket/"])}"><b>🎟️ Early-bird lift tickets</b><s>Discounts and deadlines by resort</s></a>'
             if '/japan-ski-lift-ticket/' in EN_PAGES else '')
          + (f'<a class="ct" href="{U(EN_PAGES["/japan-ski-resort/"])}"><b>🔍 Are early-bird tickets really cheaper?</b><s>Official on-site prices compared</s></a>'
             if '/japan-ski-resort/' in EN_PAGES else '')
          + '</div>'
          + (faq_visible(_faq, 'FAQ') if _faq else '')
          + f'<p class="disc">{_esk_t(E.get("tax", ""))} Prices and dates are from the {html.escape(_nm)} official website and each ticket seller, '
            f'checked on {_en_md(R["checked"])}. Prices are in Japanese yen as the resort lists them; whether tax is included is as the official site shows. '
            'Resorts change opening dates and prices depending on snow, so check the official site before you go.</p>'
          + _foot.replace(_esk_foot_a, _esk_foot_b))
        pages.append((f'/en{_zu}', 0.6))

    # 總覽：只列有英文版的雪場
    _ovrow = lambda R, E: (
        f'<tr><td class="nm"><a href="{U("/en/japan-ski/" + R["slug"] + "/")}"><b>{html.escape(E["name"])}</b></a>'
        f'<br><small style="color:var(--dim)" lang="ja">{html.escape(R["jp"])}</small></td>'
        f'<td>{_esk_t(E["ov"]["price"])}</td><td>{_esk_t(E["ov"]["how"])}</td></tr>')
    _regs = []
    for R, E in _ESK:
        if R['region'] not in _regs:
            _regs.append(R['region'])
    _n = len(_ESK)
    _ovf = [(_esk_pl(q), _esk_pl(a)) for q, a in _ESK_T['faq']]
    write('en/japan-ski/index.html',
      en_head(f'Japan ski lift tickets: the cheaper ways to buy at {_n} resorts ({SKR["season"]} season)',
              _esk_pl(_ESK_T['desc']), '/japan-ski/', _alp_ld(_ovf))
      + en_topnav('/japan-ski/')
      + crumbs([('English guides', '/en/'), ('Japan ski lift tickets', None)])
      + '<h1>Japan ski lift tickets: how to pay less</h1>'
      + f'<p class="lede">{_esk_t(_ESK_T["lede"])}</p>'
      + f'<div class="today"><div class="tday">Official prices checked on {_en_md(SKR["checked"])} · {SKR["season"]} season</div>'
        f'<div class="tans">{_esk_t(_ESK_T["answer"])}</div></div>'
      + '<h2>The ways to buy a lift ticket</h2><ul class="xl">' + ''.join(
          f'<li><div class="xh"><span class="xn">{_esk_t(w["way"])}</span></div>'
          f'<div class="xt">{_esk_t(w["detail"])}</div></li>' for w in _ESK_T['ways']) + '</ul>'
      + f'<h2>{_n} resorts</h2>'
      + "<p class=\"lede\">Prices are each resort's official adult 1-day ticket. Most resorts price by period, so this shows the lowest to the highest; "
        'click a resort for every period and every way to buy.</p>'
      + '<nav class="toc"><b>By region</b><div>' + ''.join(
          f'<a href="#sk-{i}">{html.escape(_ESK_REG.get(rg, rg))} ({sum(R["region"] == rg for R, _ in _ESK)})</a>'
          for i, rg in enumerate(_regs)) + '</div></nav>'
      + ''.join(f'<h3 id="sk-{i}">{html.escape(_ESK_REG.get(rg, rg))}</h3>'
                '<div class="tw"><table><thead><tr><th>Resort</th><th>Official adult 1-day ticket</th>'
                '<th>Cheaper way to buy</th></tr></thead><tbody>'
                + ''.join(_ovrow(R, E) for R, E in _ESK if R['region'] == rg)
                + '</tbody></table></div>' for i, rg in enumerate(_regs))
      + '<h2>See also</h2><div class="cities">'
      + (f'<a class="ct" href="{U(EN_PAGES["/japan-ski-lift-ticket/"])}"><b>🎟️ Early-bird lift tickets</b><s>Discounts and deadlines by resort</s></a>'
         if '/japan-ski-lift-ticket/' in EN_PAGES else '')
      + (f'<a class="ct" href="{U(EN_PAGES["/japan-ski-resort/"])}"><b>🔍 Are early-bird tickets really cheaper?</b><s>Official on-site prices compared</s></a>'
         if '/japan-ski-resort/' in EN_PAGES else '')
      + '</div>'
      + faq_visible(_ovf, 'FAQ')
      + f'<p class="disc">Prices are from each resort\'s official website, checked on {_en_md(SKR["checked"])}, in Japanese yen. '
        'Resorts change opening dates and prices depending on snow, so check the official site before you go.</p>'
      + en_foot(False))
    pages.append(('/en/japan-ski/', 0.7))
