# page: /tokyo/overnight-onsen/ | Overnight onsen in Tokyo | Where to stay
# 東京泡湯過夜頁的英文版（中文：gen.py「東京可以泡湯過夜的地方」區段，資料 overnight-onsen.json）。
# 英文全文在 en_pages/data/overnight-onsen-en.json；_of 是翻譯當時 overnight-onsen.json（去掉 _note）的雜湊，
# 中文改了整頁英文先不放並印「英文版待更新」，對照改完英文後把 _of 換成印出的新值。
# 數字、網址、到期日（plan／notice 的 until）都從中文 json 取，英文只放文字。
# 和中文頁一樣不掛版位。全域變數一律 _eon_ 開頭。
if os.path.exists('overnight-onsen.json') and os.path.exists('en_pages/data/overnight-onsen-en.json'):
    _eon_Z = json.load(open('overnight-onsen.json', encoding='utf-8'))
    _eon_Z.pop('_note', None)
    _eon_h = hashlib.sha1(json.dumps(_eon_Z, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    _eon = json.load(open('en_pages/data/overnight-onsen-en.json', encoding='utf-8'))
    if _eon.get('_of') != _eon_h:
        _en_todo.append(f'英文泡湯過夜頁：overnight-onsen.json 改過（新 _of {_eon_h}），對照更新 en_pages/data/overnight-onsen-en.json 後改 _of')
        EN_PAGES.pop('/tokyo/overnight-onsen/', None)
        EN_HUB[:] = [h for h in EN_HUB if h[1] != '/en/tokyo/overnight-onsen/']
    else:
        _e = lambda s: html.escape(s)
        _eon_kv = lambda rows: ('<div class="tw"><table class="kv"><tbody>'
                                + ''.join(f'<tr><td><b>{_e(a)}</b></td><td>{_e(b)}</td></tr>' for a, b in rows)
                                + '</tbody></table></div>')
        _eon_hd = _eon['headline']
        _eon_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _eon['faq']]},
            ensure_ascii=False)
        _eon_pairs = list(zip(_eon_Z['facilities'], _eon['facilities']))
        _eon_cmp = ''.join(
            f'<tr><td><a href="#{z["id"]}"><b>{_e(f["name"])}</b></a><br><small>{_e(f["area"])}</small></td>'
            f'<td>{_e(f["women"])}</td><td>{_e(f["fee_short"])}</td>'
            f'<td>{_e(f["night_short"])}</td><td>{_e(f["tattoo_short"])}</td></tr>'
            for z, f in _eon_pairs)
        _eon_fac = ''
        for z, f in _eon_pairs:
            _eon_fac += (f'<h3 id="{z["id"]}">{_e(f["name"])}</h3>'
                         f'<p class="lede"><b>{_e(_eon["women_label"])}: {_e(f["women"])}.</b> {_e(f["women_how"])}.</p>'
                         + _eon_kv(f['rows']))
            if z.get('notice') and TODAY <= z['notice']['until'] and f.get('notice'):
                _eon_fac += f'<p class="disc">{_e(f["notice"])}</p>'
            if z.get('plan') and TODAY <= z['plan']['until'] and f.get('plan'):
                _eon_fac += f'<div class="tldr"><ul><li>{_e(f["plan"])}</li></ul></div>'
        _eon_A = _eon['airport']
        _eon_see = ''.join(
            f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
            for z, t, s in (('/tokyo/hostel/', '🛏️ Cheap places to stay in Tokyo', '8 areas compared'),
                            ('/japan-airport-last-train/', '🚉 Last trains from Japan\'s airports', 'When you land too late to reach the city'),
                            ('/japan-tattoo-onsen/', '♨️ Onsen with tattoos', 'Rules at each bath, from official sites'))
            if z in EN_PAGES)
        _eon_hostel = (f'<p class="lede">{_e(_eon_A["hostel"])} '
                       f'<a href="{U(EN_PAGES["/tokyo/hostel/"])}">{_e(_eon_A["hostel_link"])}</a>.</p>'
                       if '/tokyo/hostel/' in EN_PAGES else '')
        write('en/tokyo/overnight-onsen/index.html',
          en_head(_eon['title'], _eon['desc'], '/tokyo/overnight-onsen/',
                  '<script type="application/ld+json">' + _eon_ld + '</script>')
          + en_topnav('/tokyo/overnight-onsen/')
          + crumbs([('English guides', '/en/'), ('Overnight onsen in Tokyo', None)])
          + f'<h1>{_e(_eon["h1"])}</h1>'
          + f'<p class="lede">{_e(_eon["why"])}</p>'
          + f'<div class="today"><div class="tday">Checked on {_eon["checked"]}</div>'
            f'<div class="tans">{_e(_eon_hd["a"])}</div>'
            f'<div class="tsub">{_e(_eon_hd["q"])} {_e(_eon_hd["sub"])}</div></div>'

          + f'<h2 id="compare">{_e(_eon["compare_title"])}</h2>'
          + '<div class="tw"><table><thead><tr>'
          + ''.join(f'<th>{_e(c)}</th>' for c in _eon['compare_cols'])
          + '</tr></thead><tbody>' + _eon_cmp + '</tbody></table></div>'
          + f'<p class="disc">{_e(_eon["compare_note"])}</p>'

          + f'<h2 id="{_hid(_eon["pick_title"])}">{_e(_eon["pick_title"])}</h2>'
          + '<div class="tldr"><ul>' + ''.join(f'<li>{_e(x)}</li>' for x in _eon['pick']) + '</ul></div>'

          + f'<h2 id="each">{_e(_eon["each_title"])}</h2>' + _eon_fac

          + f'<h2 id="airport">{_e(_eon_A["title"])}</h2>'
          + f'<h3 id="haneda">{_e(_eon_A["haneda"]["name"])}</h3>'
          + f'<p class="lede">{_e(_eon_A["haneda"]["lede"])}</p>'
          + _eon_kv(_eon_A['haneda']['rows'])
          + f'<h3 id="narita">{_e(_eon_A["narita"]["name"])}</h3>'
          + f'<p class="lede">{_e(_eon_A["narita"]["lede"])}</p>'
          + _eon_hostel

          + f'<h2 id="capsule">{_e(_eon["capsule"]["title"])}</h2>'
          + f'<p class="lede">{_e(_eon["capsule"]["lede"])}</p>'
          + '<div class="tldr"><ul>' + ''.join(f'<li><b>{_e(a)}</b>: {_e(b)}</li>' for a, b in _eon['capsule']['items']) + '</ul></div>'

          + '<h2>Not confirmed yet</h2><div class="tldr"><ul>' + ''.join(f'<li>{_e(x)}</li>' for x in _eon['unverified']) + '</ul></div>'
          + '<h2>Sources</h2><div class="tldr"><ul>' + ''.join(
              f'<li><a href="{_e(u)}" rel="nofollow noopener" target="_blank">{_e(t)}</a></li>' for t, u in _eon['sources']) + '</ul></div>'
          + (f'<h2>See also</h2><div class="cities">{_eon_see}</div>' if _eon_see else '')
          + faq_visible(_eon['faq'], 'FAQ')
          + f'<p class="disc">This page was checked on {_eon["checked"]}. Hours, prices and rules can change; '
            'check each spa\'s official site before you go.</p>'
          + en_foot(False))
        pages.append(('/en/tokyo/overnight-onsen/', 0.6))
