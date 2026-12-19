# page: /japan-weather/ | Japan weather forecast for 72 cities | Before you go: taxes and rules
# 日本各地天氣頁的英文版（中文：gen.py「日本各地天氣（/japan-weather/）」區段，資料 weather-jp.json，每輪建置前 scan_weather.py 抓）。
# 英文對照在 en_pages/data/weather-en.json：城市名、地區名、氣象廳天氣代碼英文（官方 TELOPS 第 5 欄整理過）、警報英文。
# 天氣、氣溫、降雨機率、警報都是當場從 weather-jp.json 算，英文檔只有固定的名稱對照；
# 缺英文的城市整張卡片不放、缺英文的天氣代碼那格不寫文字，都印「英文版待更新」。
# 中文頁 gen.py 寫死的前言、FAQ、說明照翻，改了中文那段要記得一起改。全域變數一律 _ewx_ 開頭。
if _wx_load('jp') and os.path.exists('en_pages/data/weather-en.json'):
    _ewx_D = _wx_load('jp')
    _ewx_E = json.load(open('en_pages/data/weather-en.json', encoding='utf-8'))
    _ewx_fresh = _wx_age_h(_ewx_D.get('fetched')) <= _WX_STALE
    _ewx_cs = [c for c in _ewx_D['cities'] if _wx_jp_ok(c)] if _ewx_fresh else []
    _ewx_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    _ewx_rep = max((c['report'] for c in _ewx_cs), default='')
    _ewx_rep_t = (f'{_EN_MON[int(_ewx_rep[5:7]) - 1]} {int(_ewx_rep[8:10])}, {_ewx_rep[11:16]}' if _ewx_rep else '')

    def _ewx_days(c):
        today = _wx_jst_today()
        out = []
        for x in c['days']:
            if x['d'] < today:
                continue
            code = x.get('code') or ''
            zh = _WX['codes']['telops'].get(code, '')
            en = _ewx_E['telops'].get(code)
            if code and en is None:
                _en_todo.append(f'英文天氣頁：天氣代碼 {code}（{zh}）沒有英文，加進 en_pages/data/weather-en.json')
            out.append({'d': x['d'], 'txt': en or '', 'emo': _wx_emo(zh, code), 'max': x.get('max'),
                        'min': x.get('min'), 'pop': x.get('pop'), 'snow': '雪' in zh})
        return out[:7], today

    def _ewx_rel(d, today):
        k = (datetime.date.fromisoformat(d) - datetime.date.fromisoformat(today)).days
        return {0: 'Today', 1: 'Tomorrow', 2: 'Day after'}.get(k)

    def _ewx_cells(days, today):
        out = []
        for x in days:
            dt = datetime.date.fromisoformat(x['d'])
            rel = _ewx_rel(x['d'], today)
            md = f'{dt.month}/{dt.day}'
            wd = _ewx_WD[dt.weekday()]
            hi = f'<u class="hi">{x["max"]}°</u>' if x.get('max') is not None else '<u class="na">-</u>'
            lo = f'<u class="lo">{x["min"]}°</u>' if x.get('min') is not None else '<u class="na">-</u>'
            pop = f'<em>{x["pop"]}%</em>' if x.get('pop') is not None else '<em class="na">-</em>'
            t = html.escape(x['txt'])
            out.append(f'<div class="wd{" sn" if x.get("snow") else ""}{" nr" if rel else ""}">'
                       f'<i>{"Today" if rel == "Today" else "Tmrw" if rel == "Tomorrow" else md}</i><s>{md + " " if rel in ("Today", "Tomorrow") else ""}{wd}</s>'
                       f'<b title="{t}" aria-label="{t}">{x["emo"]}</b>{hi}{lo}{pop}</div>')
        return '<div class="wdays">' + ''.join(out) + '</div>'

    def _ewx_text(days, today):
        return ' · '.join(f'{_ewx_rel(x["d"], today)}: {x["txt"]}' for x in days if _ewx_rel(x['d'], today) and x['txt'])

    def _ewx_warn(c):
        out = []
        for k, lv in ((k, _WX['codes']['warnings'][k]['level']) for k in (c.get('warn') or []) if k in _WX['codes']['warnings']):
            if _wx_age_h(c.get('warn_at')) > _WX_STALE:
                break
            n = _ewx_E['warnings'].get(k)
            if not n:
                _en_todo.append(f'英文天氣頁：警報代碼 {k} 沒有英文')
                continue
            out.append((n, lv))
        return sorted(out, key=lambda z: -z[1])

    def _ewx_wear(mx, snow=False):
        if mx is None:
            return ''
        t = ('T-shirt weather; bring sun protection' if mx >= 26 else 'Short sleeves, with a light jacket' if mx >= 21
             else 'Long sleeves and a light jacket' if mx >= 16 else 'A sweater and a jacket' if mx >= 11
             else 'A heavy coat, plus a scarf in the morning and evening' if mx >= 6 else 'A down jacket, gloves and a warm hat')
        return t + ('; roads may be icy, so wear shoes with good grip' if snow and mx <= 5 else '')

    _ewx_alert, _ewx_snow, _ewx_cards = [], [], {}
    for c in _ewx_cs:
        nm = _ewx_E['cities'].get(c['id'])
        if not nm:
            _en_todo.append(f'英文天氣頁：城市 {c["id"]}（{c["zh"]}）沒有英文名')
            continue
        days, today = _ewx_days(c)
        if not days:
            continue
        w = _ewx_warn(c)
        if any(lv >= 30 for _, lv in w):
            _ewx_alert.append((c, nm, [n for n, lv in w if lv >= 30]))
        near = [x for x in days if _ewx_rel(x['d'], today)]
        if any(x['snow'] for x in near):
            _ewx_snow.append((c, nm))
        mx = next((x['max'] for x in near if x.get('max') is not None), None)
        wear = _ewx_wear(mx, any(x['snow'] for x in near))
        txt = _ewx_text(days, today)
        _ewx_cards.setdefault(c['region'], []).append(
            f'<div class="wx" id="{c["id"]}"><div class="wxh"><h3>{html.escape(nm)}</h3>'
            f'<a href="{_wx_jp_off(c)}" target="_blank" rel="nofollow noopener" hreflang="ja">JMA forecast (Japanese)</a></div>'
            + ('<div class="wxw">' + ''.join(f'<span class="wl l{lv}">{html.escape(n)}</span>' for n, lv in w) + '</div>' if w else '')
            + _ewx_cells(days, today)
            + (f'<div class="wxt">{html.escape(txt)}</div>' if txt else '')
            + (f'<div class="wxc">What to wear: {wear}</div>' if wear else '')
            + '</div>')
    _ewx_lk = lambda c, nm: f'<a href="#{c["id"]}">{html.escape(nm)}</a>'
    _ewx_faq = [
        ('Where should I check the weather forecast for Japan?',
         "Japan's official weather service is the Japan Meteorological Agency (JMA, 気象庁). By law, only the JMA issues weather warnings "
         'and advisories. The forecasts and warnings on this page all come from JMA open data; for a more detailed area, '
         'use the "JMA forecast" link on each city.'),
        ('What time is the Japanese weather forecast updated?',
         "The JMA's prefecture forecasts are issued daily at 5 am, 11 am and 5 pm Japan time (UTC+9); the weekly forecast at 11 am and 5 pm."
         + (f' The data on this page is from the forecast issued on {_ewx_rep_t} Japan time.' if _ewx_rep_t else '')),
        ('What does the chance of rain mean?',
         'It is the probability of 1 mm or more of rain (or snow) in that period. For today and tomorrow the JMA gives a figure for each '
         '6-hour block, and this page shows the highest one for the day; from the third day it is a single figure for the whole day.'),
        ('What is the difference between an advisory, a warning and an urgent warning?',
         'Since May 2026, heavy rain, landslide and storm surge alerts have four levels: advisory (level 2), warning (level 3), '
         'urgent warning (level 4, new in this system) and emergency warning (level 5). Storm, heavy snow, high wave and similar alerts '
         'still have three: advisory, warning and emergency warning. On this page, yellow is an advisory, red a warning, '
         'purple an urgent warning and black an emergency warning. The English names follow the level, not an official JMA translation.'),
        ('Why do some cities have no temperatures from the third day?',
         "The JMA's weekly forecast only gives temperatures for each area's representative station, such as Niigata city for Niigata Prefecture "
         'or Sapporo for central Hokkaido. Places like Yuzawa or Kutchan that are not representative stations show no temperature from '
         "the third day, rather than borrowing another city's."),
    ]
    _ewx_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ewx_faq]}, ensure_ascii=False)
    _ewx_regs = [('hokkaido', '北海道'), ('tohoku', '東北'), ('kanto', '關東'), ('chubu', '中部・北陸'), ('kinki', '近畿'),
                 ('chugoku', '中國'), ('shikoku', '四國'), ('kyushu', '九州'), ('okinawa', '沖繩')]
    _ewx_n = sum(len(v) for v in _ewx_cards.values())
    if _ewx_n:
        _ewx_body = (
            '<div class="tldr"><ul>'
            + ('<li><b>Warnings in effect</b>: ' + '; '.join(f'{_ewx_lk(c, nm)} ({", ".join(ns)})' for c, nm, ns in _ewx_alert) + '</li>'
               if _ewx_alert else '<li><b>No city currently has a warning</b> (advisories are shown on each city.)</li>')
            + ('<li><b>Snow in the next three days</b>: ' + ', '.join(_ewx_lk(c, nm) for c, nm in _ewx_snow) + '</li>' if _ewx_snow else '')
            + '<li><b>Jump to</b>: ' + ' · '.join(f'<a href="#{rid}">{html.escape(_ewx_E["regions"][rn])}</a>'
                                                  for rid, rn in _ewx_regs if _ewx_cards.get(rn)) + '</li>'
            + '</ul></div>'
            + ''.join(f'<h2 id="{rid}">{html.escape(_ewx_E["regions"][rn])}</h2>' + ''.join(_ewx_cards[rn])
                      for rid, rn in _ewx_regs if _ewx_cards.get(rn)))
    else:
        _ewx_body = ('<div class="today"><div class="tday">The forecast data has not updated</div>'
                     '<div class="tsub">Please check the <a href="https://www.jma.go.jp/bosai/forecast/" target="_blank" rel="nofollow noopener">'
                     'JMA weather forecast</a> directly.</div></div>')
    _ewx_see = ''.join(
        f'<a class="ct" href="{U(z)}"><b>{t}</b><s>{s}</s></a>'
        for z, t, s in (('/en/japan-ski/', '⛷️ Ski lift tickets', '100 resorts, cheapest ways to buy'),
                        ('/en/japan-winter-fireworks/', '🎆 Winter fireworks', 'December to March'),
                        ('/en/japan-new-year-hours/', '🎍 New Year opening hours', 'Stores, trains and ATMs over the holidays'),
                        ('/en/japan-ic-cards-and-payments/', '🚃 IC cards and payments', 'Suica, PASMO, ICOCA'))
        if z in set(EN_PAGES.values()) | {'/en/japan-ski/', '/en/japan-ic-cards-and-payments/'})

    write('en/japan-weather/index.html',
      en_head(f'Japan Weather Forecast: Today, Tomorrow and the Week Ahead for {_ewx_n or 72} Cities, with Warnings (JMA Data)',
              'Japan weather forecast on one page: Tokyo, Osaka, Kyoto, Sapporo, Fukuoka, Okinawa and more, 72 cities in all. '
              'Today, tomorrow and the week ahead, highs and lows, chance of rain, heavy rain and heavy snow warnings, and where it will snow. '
              'Data from the Japan Meteorological Agency, updated daily.',
              '/japan-weather/', '<script type="application/ld+json">' + _ewx_ld + '</script>')
      + en_topnav('/japan-weather/')
      + crumbs([('English guides', '/en/'), ('Japan weather', None)])
      + '<h1>Japan weather forecast for 72 cities</h1>'
      + '<p class="lede">Today, tomorrow, the day after and the week ahead for 72 cities across Japan, from the Japan Meteorological Agency (気象庁)'
        + (f', forecast issued {_ewx_rep_t} Japan time' if _ewx_rep_t else '') + '. '
        'Orange boxes are the next three days, blue boxes are days with snow forecast; each box shows, top to bottom, '
        'the date, the weather, the high, the low and the chance of rain. Temperatures are in °C.</p>'
      + _ewx_body
      + (f'<h2>See also</h2><div class="cities">{_ewx_see}</div>' if _ewx_see else '')
      + faq_visible(_ewx_faq, 'FAQ')
      + '<p class="disc">Source: Japan Meteorological Agency website (processed). The weather text is the JMA\'s own English, lightly cleaned up. '
        'Forecasts change, so check the JMA again before you head out; for warnings, the latest JMA issue takes priority. '
        '"What to wear" is a rough suggestion based on the day\'s high, not JMA data.</p>'
      + en_foot(False))
    pages.append(('/en/japan-weather/', 0.6))
    print('   英文天氣頁：', _ewx_n, '個城市')
