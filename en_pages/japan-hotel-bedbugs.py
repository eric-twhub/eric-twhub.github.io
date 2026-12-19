# page: /japan-hotel-bedbugs/ | Bed bugs in Japanese hotels: how to check before you book, and what to do | Where to stay
# 日本飯店床蝨頁的英文版（中文：gen.py「日本飯店床蝨怎麼查」區段，資料 bedbugs.json）。
# 英文全文在 en_pages/data/bedbugs-en.json；_of 是翻譯當時 bedbugs.json（去掉 _說明）的雜湊，
# 中文改了整頁英文先不放並印「英文版待更新」，對照改完英文後把 _of 換成印出的新值。
# 英文頁不放台灣環境部的段落與台灣相關內容；BED BUGS JAPAN 連英文版，介面描述照英文版寫。
# 和中文頁一樣不掛版位、不列任何被回報的飯店名稱。全域變數一律 _ebb_ 開頭。
if os.path.exists('bedbugs.json') and os.path.exists('en_pages/data/bedbugs-en.json'):
    _ebb_B = json.load(open('bedbugs.json', encoding='utf-8'))
    _ebb_B.pop('_說明', None)
    _ebb_h = hashlib.sha1(json.dumps(_ebb_B, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    _ebb = json.load(open('en_pages/data/bedbugs-en.json', encoding='utf-8'))
    if _ebb.get('_of') != _ebb_h:
        _en_todo.append(f'英文床蝨頁：bedbugs.json 改過（新 _of {_ebb_h}），對照更新 en_pages/data/bedbugs-en.json 後改 _of')
        EN_PAGES.pop('/japan-hotel-bedbugs/', None)
        EN_HUB[:] = [h for h in EN_HUB if h[1] != '/en/japan-hotel-bedbugs/']
    else:
        _e = lambda s: html.escape(s)
        _ebb_hd = _ebb['headline']
        _ebb_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ebb['faq']]},
            ensure_ascii=False)
        _ebb_see = ''.join(
            f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
            for z, t, s in (('/japan-hotel-check/', '🔎 Oshimaland (大島てる)', 'Checking an address before you stay'),
                            ('/tokyo/hostel/', '🛏️ Cheap places to stay in Tokyo', '8 areas compared'),
                            ('/japan-weather/', '🌤️ Japan weather', 'Forecasts for 72 cities'))
            if z in EN_PAGES)
        _ebb_ja = lambda s: f'<span lang="ja">{_e(s)}</span>'
        write('en/japan-hotel-bedbugs/index.html',
          en_head(_ebb['title'], _ebb['desc'], '/japan-hotel-bedbugs/',
                  '<script type="application/ld+json">' + _ebb_ld + '</script>')
          + en_topnav('/japan-hotel-bedbugs/')
          + crumbs([('English guides', '/en/'), ('Bed bugs in Japanese hotels', None)])
          + f'<h1>{_e(_ebb["h1"])}</h1>'
          + f'<p class="lede">{_e(_ebb["why"])}</p>'
          + f'<div class="today"><div class="tday">Checked on {_ebb["checked"]}</div>'
            f'<div class="tans">{_e(_ebb_hd["a"])}</div>'
            f'<div class="tsub">{_e(_ebb_hd["q"])} {_e(_ebb_hd["sub"])}</div></div>'

          + f'<h2 id="{_hid(_ebb["site"]["title"])}">{_e(_ebb["site"]["title"])}</h2>'
          + f'<p class="lede">{_e(_ebb["site"]["intro"])}</p>'
          + '<div class="tldr"><ul>' + ''.join(f'<li>{_e(x)}</li>' for x in _ebb['site']['facts']) + '</ul></div>'

          + f'<h2 id="{_hid(_ebb["how"]["title"])}">{_e(_ebb["how"]["title"])}</h2>'
          + f'<p class="lede">{_e(_ebb["how"]["intro"])}</p>'
          + '<div class="grid">' + ''.join(f'<div class="card"><b>{i}. {_e(s["t"])}</b><small>{_e(s["b"])}</small></div>'
                                           for i, s in enumerate(_ebb['how']['steps'], 1)) + '</div>'
          + f'<p class="lede">{_e(_ebb["how"]["list"])}</p>'
          + '<a class="cta" href="https://bedbugsjapan.com/bed-bug-map/" target="_blank" rel="nofollow noopener">'
            '<span class="ci">🛏️</span><span class="ct"><b>Open the BED BUGS JAPAN map</b>'
            '<s>Search by hotel name in English or Japanese</s></span><span class="ca">→</span></a>'

          + f'<h2 id="{_hid(_ebb["read"]["title"])}">{_e(_ebb["read"]["title"])}</h2>'
          + ''.join(f'<h3>{_e(p["t"])}</h3><p class="lede">{_e(p["b"])}</p>' for p in _ebb['read']['points'])

          + f'<h2 id="{_hid(_ebb["official"]["title"])}">{_e(_ebb["official"]["title"])}</h2>'
          + f'<p class="lede">{_e(_ebb["official"]["stats"])}</p>'
          + f'<p class="disc">{_e(_ebb["official"]["stats_note"])}</p>'
          + f'<p class="lede">{_e(_ebb["official"]["rule"])}</p>'
          + f'<p class="lede">{_e(_ebb["official"]["disease"])}</p>'

          + f'<h2 id="{_hid(_ebb["look"]["title"])}">{_e(_ebb["look"]["title"])}</h2>'
          + '<div class="tw"><table class="kv"><tbody>'
          + ''.join(f'<tr><td><b>{_e(a)}</b></td><td>{_e(b)}</td></tr>' for a, b in _ebb['look']['rows'])
          + '</tbody></table></div>'
          + f'<p class="disc">Sources: {_e(_ebb["look"]["src"])}</p>'

          + f'<h2 id="{_hid(_ebb["checkin"]["title"])}">{_e(_ebb["checkin"]["title"])}</h2>'
          + f'<p class="lede">{_e(_ebb["checkin"]["intro"])}</p>'
          + '<div class="grid">' + ''.join(f'<div class="card"><b>{i}. {_e(s["t"])}</b><small>{_e(s["b"])}</small></div>'
                                           for i, s in enumerate(_ebb['checkin']['steps'], 1)) + '</div>'

          + f'<h2 id="{_hid(_ebb["ja"]["title"])}">{_e(_ebb["ja"]["title"])}</h2>'
          + f'<p class="lede">{_e(_ebb["ja"]["intro"])}</p>'
          + '<div class="tw"><table><thead><tr><th>What you want to say</th><th>Japanese</th></tr></thead><tbody>'
          + ''.join(f'<tr><td>{_e(a)}</td><td class="jq">{_ebb_ja(b)}</td></tr>'
                    for a, b in _ebb['ja']['rows'])
          + '</tbody></table></div>'
          + f'<p class="disc">{_e(_ebb["ja"]["note"])}</p>'

          + f'<h2 id="{_hid(_ebb["home"]["title"])}">{_e(_ebb["home"]["title"])}</h2>'
          + f'<p class="lede">{_e(_ebb["home"]["intro"])}</p>'
          + '<div class="tw"><table><thead><tr><th>Who says it</th><th>What to do</th></tr></thead><tbody>'
          + ''.join(f'<tr><td><b>{_e(a)}</b></td><td>{_e(b)}</td></tr>'
                    for a, b in _ebb['home']['heat_rows'])
          + '</tbody></table></div>'
          + f'<p class="lede">{_e(_ebb["home"]["bite"])}</p>'

          + f'<h2 id="{_hid(_ebb["chains"]["title"])}">{_e(_ebb["chains"]["title"])}</h2>'
          + f'<p class="lede">{_e(_ebb["chains"]["route"])}</p>'
          + f'<p class="lede">{_e(_ebb["chains"]["other"])}</p>'
          + f'<p class="lede">{_e(_ebb["chains"]["valpas"])} '
            '<a href="https://bedbugsjapan.com/bed-bug-protection-hotels-japan-valpas/" rel="nofollow noopener" target="_blank">See the list</a>.</p>'

          + '<h2>Not confirmed yet</h2><div class="tldr"><ul>' + ''.join(f'<li>{_e(x)}</li>' for x in _ebb['unverified']) + '</ul></div>'
          + '<h2>Sources</h2><div class="tldr"><ul>' + ''.join(
              f'<li><a href="{_e(u)}" rel="nofollow noopener" target="_blank">{_e(t)}</a></li>' for t, u in _ebb['sources']) + '</ul></div>'
          + (f'<h2>See also</h2><div class="cities">{_ebb_see}</div>' if _ebb_see else '')
          + faq_visible(_ebb['faq'], 'FAQ')
          + f'<p class="disc">This page was checked on {_ebb["checked"]}. The map site\'s interface and reports change all the time, '
            'and official guidance may be updated, so check each original page before relying on it. This page does not rate any '
            'particular hotel; for health concerns, see a doctor or pharmacist.</p>'
          + en_foot(False))
        pages.append(('/en/japan-hotel-bedbugs/', 0.6))
