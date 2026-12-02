# page: /japan-tomamu-ice-village/ | Ice Village at TOMAMU: dates, admission and the last train to Sapporo | Winter and seasonal events
# page: /japan-snow-monkey/ | Jigokudani snow monkeys: winter hours, tickets and buses from Nagano | Winter and seasonal events
# 冬季限定景點兩頁的英文版（星野 TOMAMU 愛絲冰城、地獄谷野猿公苑）。資料同 tomamu-icevillage.json、jigokudani.json：
# 開放期間、營業時間、票價、車資、通票價格、upcoming 日期都直接讀 json 當場算（版面與算法照 gen.py「冬季限定景點」區段的 _ws_page、
# _tm_picks、_tm_faq、_jg_picks、_jg_faq）；中文結論句裡從文字欄位抓的數字（Bus Liner 末班、霧冰平台纜車價、冰之酒店住宿價、
# Ex24 開始日與末班、步行分鐘、閉園前幾分鐘到）這裡照樣用正規式從中文 json 抓，抓不到那句就不放；雪猴通票比分開買便宜多少當場算。
# 顯示的文字在 en_pages/data/tomamu-icevillage-en.json、jigokudani-en.json：hours 以中文 period、fees 以中文 who、highlights 以 name_ja、
# access 以中文 from、passes 以中文 name、rules／winter_tips／unverified／upcoming 以中文原文、conflicts 以中文 what 對應；
# season、closed_days、reservation 是整段。少一項就印「英文版待更新」、那一項英文頁先不放（不會印出中文）。
# 兩個 -en.json 的 _of 是翻譯當時中文 json（不含 _ 開頭與 checked）的雜湊：中文改了建置會印「英文版待更新」，
# 對照改完英文後把 _of 換成建置印出的新雜湊。中文頁寫死在 gen.py 的結論句、FAQ、導言照意思寫在這個檔，改中文那段要記得一起改。
# 英文頁拿掉的：「拿台灣護照來觀光的可以買」「不限國籍」標籤（改照 who 原文寫資格）、北海道／中部麵包屑；
# 延伸連結只連有英文版的頁。只寫 ¥，沒有 Klook／平台商品。全部全域變數用 _ews_ 開頭，json 重新從檔案讀。
_ews_es = html.escape
_ews_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
_ews_cjk = re.compile(r'[぀-ヿ㐀-鿿！-～]')
_EWS_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')


def _ews_d(s, wd=True, yr=False):
    d = datetime.date.fromisoformat(s) if isinstance(s, str) else s
    return (f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if yr else '')
            + (f' ({_EWS_WD[d.weekday()]})' if wd else ''))


def _ews_hm(s):
    return re.sub(r'^0(\d)', r'\1', s or '')


def _ews_re(pat, s, g=1):
    m = re.search(pat, s or '')
    return m.group(g) if m else None


def _ews_yen(n):
    return f'¥{n:,}'


def _ews_rng(s):
    """'2027/1/20～2/14，…' → 'Jan 20 to Feb 14, 2027'"""
    m = re.search(r'(\d{4})/(\d+)/(\d+)～(\d+)/(\d+)', s or '')
    if not m:
        return None
    y, m1, d1, m2, d2 = map(int, m.groups())
    return f'{_EN_MON[m1 - 1]} {d1} to {_EN_MON[m2 - 1]} {d2}, {y}'


def _ews_link(zh, label):
    u = EN_PAGES.get(zh)
    return f'<a href="{U(u)}">{_ews_es(label)}</a>' if u else ''


def _ews_load(json_f, en_f, label):
    if not (os.path.exists(json_f) and os.path.exists(en_f)):
        return None, None
    D = json.load(open(json_f, encoding='utf-8'))
    E = json.load(open(en_f, encoding='utf-8'))
    src = {k: v for k, v in D.items() if not k.startswith('_') and k != 'checked'}
    h = hashlib.sha1(json.dumps(src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if h != E.get('_of'):
        _en_todo.append(f'{label}：{json_f} 改過（新雜湊 {h}），對照 {en_f} 更新英文後改 _of')
    return D, E


class _EwsT:
    """中文 json 的一項 → 英文對照；缺就記進 _en_todo、回傳 None。"""

    def __init__(self, D, E, label):
        self.D, self.E, self.label = D, E, label

    def tr(self, sec, key, what):
        t = (self.E.get(sec) or {}).get(key)
        if not t:
            _en_todo.append(f'{self.label}：{what}「{str(key)[:30]}」沒有英文，英文頁先不放')
        return t

    def whole(self, sec, what):
        t = self.E.get(sec)
        if not t:
            _en_todo.append(f'{self.label}：{what}（{sec}）沒有英文，英文頁先不放')
        return t

    def field(self, zh_item, en_item, f, what):
        """中文那一項有 f 欄位、英文沒有 → 記下來；回傳英文（可能 None）"""
        if zh_item.get(f) and not (en_item or {}).get(f):
            _en_todo.append(f'{self.label}：{what} 的 {f} 沒有英文')
            return None
        return (en_item or {}).get(f) if zh_item.get(f) else None

    def hl(self, h):
        return self.tr('highlights', h['name_ja'], '看點')

    def ac(self, a):
        return self.tr('access', a['from'], '交通')

    def ps(self, p):
        return self.tr('passes', p['name'], '優惠票')

    def txt(self, sec, s, what):
        return self.tr(sec, s, what)


def _ews_page(D, E, T, cfg):
    zu = cfg['zh']
    en_url = EN_PAGES[zu]
    s_from = datetime.date.fromisoformat(D['season']['start']) if D['season'].get('start') else None
    s_to = datetime.date.fromisoformat(D['season']['end']) if D['season'].get('end') else None
    past = bool(s_to and _ews_today > s_to)
    picks = [p for p in cfg['picks'](D, T) if p]
    faq = [(q, a) for q, a in cfg['faq'](D, T) if a]
    chk = D['checked']
    chk_txt = f'{_EN_MON[int(chk[5:7]) - 1]} {int(chk[8:10])}, {chk[:4]}'

    def _src_host(u):
        return u.split('//')[1].split('/')[0] if '//' in u else u

    srcs, hosts = [], set()
    for x in ([D['season']] + D['hours'] + D['fees'] + [D['reservation']] + D['highlights'] + D['passes']):
        if x.get('src') and x['src'] not in srcs:
            srcs.append(x['src'])
    for a in D['access']:
        for u in (a['src'] if isinstance(a.get('src'), list) else [a.get('src')]):
            if u and u not in srcs:
                srcs.append(u)

    up_rows = []
    for u in sorted(D.get('upcoming') or [], key=lambda u: u['date']):
        if datetime.date.fromisoformat(u['date']) < _ews_today:
            continue
        t = T.txt('upcoming', u['what'], '接下來的日期')
        if t:
            up_rows.append(f'<li><b>{_ews_d(u["date"])}</b>: {_ews_es(t)}</li>')

    hr_rows = ''
    for h in D['hours']:
        t = T.tr('hours', h['period'], '營業時間')
        if not t:
            continue
        note = T.field(h, t, 'note', f'營業時間「{h["period"]}」')
        hr_rows += (f'<div class="apr"><div class="apm"><b>{_ews_es(t["period"])}</b>'
                    + (f'<small>{_ews_es(note)}</small>' if note else '') + '</div>'
                    f'<div class="apv" data-l="Hours">{_ews_hm(h["open"])}–{_ews_hm(h["close"])}</div>'
                    f'<div class="apv" data-l="Last entry">{_ews_hm(h["last_entry"]) if h.get("last_entry") else "Not stated"}</div></div>')

    fee_rows = ''
    for f in D['fees']:
        t = T.tr('fees', f['who'], '費用')
        if not t:
            continue
        note = T.field(f, t, 'note', f'費用「{f["who"]}」')
        pt = T.field(f, t, 'price_text', f'費用「{f["who"]}」')
        if not pt:
            pt = ('Free' if f.get('price') == 0 else _ews_yen(f['price'])) if f.get('price') is not None else 'Not stated'
        fee_rows += (f'<div class="apr wsf"><div class="apm"><b>{_ews_es(t["who"])}</b>'
                     + (f'<small>{_ews_es(note)}</small>' if note else '') + '</div>'
                     f'<div class="apv" data-l="Price">{_ews_es(pt)}</div></div>')

    def _hl(h):
        t = T.hl(h)
        if not t:
            return ''
        w = f'看點「{h["name_ja"]}」'
        what, hrs, pr = T.field(h, t, 'what', w), T.field(h, t, 'hours', w), T.field(h, t, 'price', w)
        name = t.get('name') or h.get('en') or ''
        return (f'<div class="memo"><b class="mt">{_ews_es(name)}</b>'
                + (f'<p class="wnn" style="margin:.2em 0 .4em;color:inherit">{_ews_es(what)}</p>' if what else '') + '<dl>'
                + ''.join(f'<dt>{k}</dt><dd>{_ews_es(v)}</dd>' for k, v in (('When', hrs), ('Price', pr)) if v) + '</dl></div>')

    def _ac(a):
        t = T.ac(a)
        if not t:
            return ''
        w = f'交通「{a["from"]}」'
        steps, fn, mins, lb = (T.field(a, t, 'steps', w), T.field(a, t, 'fare_note', w),
                               T.field(a, t, 'mins', w), T.field(a, t, 'last_back', w))
        fare = _ews_yen(a['fare']) if a.get('fare') else ''
        fare_row = (fare + (': ' if fn else '') if fare else '') + (fn or '')
        rows = [('How', steps), ('Fare', fare_row), ('Time', mins),
                ('Changes', ('Direct' if not a.get('transfers') else
                             f'{a["transfers"]} change' + ('s' if a['transfers'] > 1 else '')) if a.get('fare') else None),
                ('Last ride back', lb)]
        return (f'<div class="memo"><b class="mt">From {_ews_es(t["from"])}</b><dl>'
                + ''.join(f'<dt>{k}</dt><dd>{_ews_es(v)}</dd>' for k, v in rows if v) + '</dl></div>')

    def _ps(p):
        t = T.ps(p)
        if not t:
            return ''
        w = f'優惠票「{p["name"]}」'
        pt = T.field(p, t, 'price_text', w) or (_ews_yen(p['price']) if p.get('price') else None)
        rows = [('Price', pt), ('Who can buy it', T.field(p, t, 'who', w)),
                ('What it covers', T.field(p, t, 'covers', w)), ('Where to buy', T.field(p, t, 'where', w))]
        return (f'<div class="memo"><b class="mt">{_ews_es(t.get("name") or p.get("en") or "")}</b><dl>'
                + ''.join(f'<dt>{k}</dt><dd>{_ews_es(v)}</dd>' for k, v in rows if v) + '</dl>'
                + (f'<p class="lk"><a href="{_ews_es(p["src"])}" target="_blank" rel="nofollow noopener">Official site</a></p>'
                   if p.get('src') else '')
                + '</div>')

    status = ''
    if s_from and _ews_today < s_from:
        status = f'This season opens on {_ews_d(s_from)}, {(s_from - _ews_today).days} days from now.'
    elif s_from and s_to and s_from <= _ews_today <= s_to:
        status = cfg['in_season'].format(end=_ews_d(s_to))

    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
                     "mainEntity": [{"@type": "Question", "name": q,
                                     "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}}
                                    for q, a in faq]}, ensure_ascii=False)
    ev = ''
    if cfg.get('event') and s_from and s_to:
        ev = json.dumps({"@context": "https://schema.org", "@type": "Event", "name": cfg['event'],
                         "startDate": D['season']['start'], "endDate": D['season']['end'],
                         "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
                         "eventStatus": "https://schema.org/EventScheduled",
                         "location": {"@type": "Place", "name": D.get('name_en') or cfg['event'],
                                      "address": {"@type": "PostalAddress", "addressLocality": cfg['locality'],
                                                  "addressRegion": cfg['region'], "addressCountry": "JP"}}},
                        ensure_ascii=False)

    season = T.whole('season', '開放期間說明')
    closed = T.whole('closed_days', '公休')
    resv = T.whole('reservation', '預約')
    rules = ''.join(f'<li>{_ews_es(t)}</li>' for t in (T.txt('rules', r['text'], '現場規定') for r in D['rules']) if t)
    tips = ''.join(f'<li>{_ews_es(t)}</li>' for t in (T.txt('winter_tips', r['text'], '冬天要注意') for r in D['winter_tips']) if t)
    conf = ''
    for c in D.get('conflicts') or []:
        t = T.tr('conflicts', c['what'], '官方寫法不一致')
        if t:
            conf += f'<li><b>{_ews_es(t["what"])}</b>: {_ews_es(t["text"])}</li>'
    unv = ''.join(f'<li>{_ews_es(t)}</li>' for t in (T.txt('unverified', u, '還沒確認') for u in D.get('unverified') or []) if t)
    more = [x for x in (_ews_link(z, lab) for z, lab in cfg['see_also']) if x]

    toc = [('when', 'Dates and hours'), ('fee', 'Prices and booking'), ('see', cfg['see_h']), ('access', 'Getting there')]
    if D['passes']:
        toc.append(('pass', 'Passes'))
    toc += [('rule', 'Rules and winter tips')] + ([('next', 'Coming up')] if up_rows else []) + [('faq', 'FAQ')]
    body = (
        f'<h1>{_ews_es(cfg["h1"])}</h1>'
        f'<p class="by">Updated {chk} · {_ews_es(cfg["by"])}</p>'
        + (f'<p class="warn">{_ews_es(cfg["past"])}</p>' if past else '')
        + f'<p class="ap">{_ews_es(cfg["lede"](D))}</p>'
        + '<div class="pick"><b>The short answer</b><ul>' + ''.join(f'<li>{p}</li>' for p in picks) + '</ul></div>'
        + '<nav class="atoc"><b>On this page</b><ol>' + ''.join(f'<li><a href="#{k}">{v}</a></li>' for k, v in toc) + '</ol></nav>'
        + '<h2 id="when">When it\'s open</h2>'
        + (f'<p class="ap">{(_ews_es(status) + " ") if status and not past else ""}{_ews_es(season or "")}</p>' if status or season else '')
        + f'<div class="aprs">{hr_rows}</div>'
        + (f'<p class="ap"><b>Closing days</b>: {_ews_es(closed)}</p>' if closed else '')
        + '<h2 id="fee">Prices and booking</h2>'
        + f'<div class="aprs">{fee_rows}</div>'
        + (f'<p class="ap"><b>Booking</b>: {_ews_es(resv)}</p>' if resv else '')
        + f'<h2 id="see">{_ews_es(cfg["see_h"])}</h2>'
        + '<div class="memos">' + ''.join(_hl(h) for h in D['highlights']) + '</div>'
        + '<h2 id="access">Getting there</h2>'
        + (f'<p class="ap">{_ews_es(cfg["access_lede"])}</p>' if cfg.get('access_lede') else '')
        + '<div class="memos">' + ''.join(_ac(a) for a in D['access']) + '</div>'
        + (('<h2 id="pass">Passes</h2><div class="memos">' + ''.join(_ps(p) for p in D['passes']) + '</div>') if D['passes'] else '')
        + '<h2 id="rule">Rules and winter tips</h2>'
        + f'<h3>On-site rules</h3><ul>{rules}</ul>'
        + f'<h3>In winter</h3><ul>{tips}</ul>'
        + (('<h2 id="next">Coming up</h2><ul>' + ''.join(up_rows) + '</ul>') if up_rows else '')
        + ((f'<p class="ap">{cfg["more_lab"]}: ' + ', '.join(more) + '.</p>') if more else '')
        + '<div id="faq"></div>' + faq_visible(faq, 'FAQ')
        + (f'<details class="more"><summary>Where the official sources disagree</summary><ul>{conf}</ul></details>' if conf else '')
        + (f'<details class="more"><summary>Not yet confirmed</summary><ul>{unv}</ul></details>' if unv else '')
        + '<details class="more"><summary>Sources</summary><ul>'
        + ''.join(f'<li><a href="{_ews_es(u)}" rel="nofollow noopener" target="_blank">{_ews_es(_src_host(u))}</a></li>'
                  for u in srcs if not (_src_host(u) in hosts or hosts.add(_src_host(u))))
        + '</ul></details>'
        + f'<p class="disc">The official notices from the venue and each operator are what count for dates, prices and fares, and this '
          f'summary may miss something. Checked on {chk_txt}; if anything changes later, this page may not catch up straight away. '
          'This page is an independent summary and has no connection with the venue or any of these companies.</p>'
    )
    css = ('<style>.aprs{margin:.3em 0 1.2em;border-top:1px solid var(--line)}'
           '.apr{display:grid;grid-template-columns:minmax(0,1fr) 7.5em 6em;gap:2px 12px;padding:9px 0;border-bottom:1px solid var(--line);align-items:start}'
           '.apr.wsf{grid-template-columns:minmax(0,1fr) 13em}'
           '.apr small{display:block;color:var(--dim);font-size:.78rem;font-weight:400;line-height:1.45}'
           '@media(max-width:600px){.apr,.apr.wsf{grid-template-columns:repeat(2,minmax(0,1fr))}.apm{grid-column:1/-1}'
           '.apv::before{content:attr(data-l);display:block;color:var(--dim);font-size:.74rem}}'
           '.wnn{font-size:.86rem;color:var(--dim);margin:.4em 0 0}</style>')
    page = (en_head(cfg['title'], cfg['desc'](D), zu,
                    '<script type="application/ld+json">' + ld + '</script>'
                    + ('<script type="application/ld+json">' + ev + '</script>' if ev else ''))
            + en_topnav(zu) + css + '<article class="art">' + body + '</article>' + en_foot())
    left = sorted(set(_ews_cjk.findall(re.sub(r'<script.*?</script>', '', body, flags=re.S))))
    if left:
        _en_todo.append(f'{T.label}：{en_url} 還有中日文字元 {"".join(left)[:20]}')
    write(en_url.lstrip('/') + 'index.html', page)
    pages.append((en_url, 0.6))


def _ews_get(D, key, kw):
    if key == 'access':
        return next((x for x in D[key] if x['from'].startswith(kw)), None)
    return next((x for x in D[key] if kw in (x.get('name') or x.get('who') or '')), None)


def _ews_en(T, sec, item, f):
    """英文對照裡某一項的某個欄位（缺就 None，_ews_page 會記到待更新）"""
    if not item:
        return None
    key = {'highlights': 'name_ja', 'access': 'from', 'passes': 'name'}[sec]
    return ((T.E.get(sec) or {}).get(item[key]) or {}).get(f)


# --- TOMAMU 愛絲冰城 ---
def _ews_tm_picks(D, T):
    h = D['hours'][0]
    fee = next((f for f in D['fees'] if f.get('price')), None)
    age = _ews_re(r'(\d+) 歲以上', (fee or {}).get('who'))
    jr = next((a for a in D['access'] if a['from'] == '札幌'), None)
    bus = _ews_get(D, 'access', '札幌（巴士')
    bus_last = _ews_re(r'([\d:]+) Resort Center 發', (bus or {}).get('last_back'))
    ch = _ews_get(D, 'highlights', '冰之教堂')
    ht = next((x for x in D['highlights'] if x['name'] == '冰之酒店'), None)
    fr = _ews_get(D, 'highlights', '霧冰平台')
    fr_p = _ews_re(r'大人（12 歲以上）([\d,]+)', (fr or {}).get('price'))
    hp = _ews_get(D, 'passes', '北海道鐵路')
    sf = _ews_get(D, 'passes', '富良野')
    out = []
    if D['season'].get('start'):
        out.append(f'<b>Open</b>: {_ews_d(D["season"]["start"])} to {_ews_d(D["season"]["end"])} (the resort calls these dates tentative), '
                   f'{_ews_hm(h["open"])}–{_ews_hm(h["close"])} every day'
                   + (f', last entry {_ews_hm(h["last_entry"])}' if h.get('last_entry') else '') + ', <mark>evenings only</mark>.')
    if fee and age:
        out.append(f'<b>You don\'t have to stay at TOMAMU</b>: admission is {_ews_yen(fee["price"])} for age {age} and over; '
                   'free for resort guests (some room plans excluded).')
    jr_mins = _ews_en(T, 'access', jr, 'mins')
    if jr and jr.get('fare') and jr_mins:
        jr_lb = re.search(r'(\d+:\d+) TOMAMU 站發.*?(\d+:\d+) 到札幌', jr.get('last_back') or '')
        out.append(f'<b>A day trip from Sapporo means JR</b>: the limited express runs straight to Tomamu Station for '
                   f'{_ews_yen(jr["fare"])}, {jr_mins.lower()}, all reserved seats'
                   + (f'; the last train back leaves Tomamu at {jr_lb.group(1)} and reaches Sapporo at {jr_lb.group(2)}.' if jr_lb else '.')
                   + (f' The last Bus Liner to Sapporo has already left at {bus_last}, before the Ice Village opens at '
                      f'{_ews_hm(h["open"])}.' if bus_last else ''))
    if ch and ht:
        ch_r, ht_r = _ews_rng(ch['hours']), _ews_rng(ht['hours'])
        ht_p = _ews_re(r'住宿每人每晚 ([\d,]+) 日圓', ht['price'])
        if ch_r and ht_r:
            out.append(f'<b>The Ice Chapel and Ice Hotel open later</b>: the chapel {ch_r}, the Ice Hotel {ht_r}'
                       + (f'; a night there is ¥{ht_p} per person, booking required.' if ht_p else '.'))
    if fr and fr_p:
        out.append(f'<b>By day, ride up to the Terrace of Frosted Tree</b>: the UNKAI Gondola is ¥{fr_p} return for adults, '
                   'and there isn\'t frost on the trees every day.')
    hp_n, sf_n = _ews_en(T, 'passes', hp, 'name'), _ews_en(T, 'passes', sf, 'name')
    if hp_n and sf_n:
        out.append(f'<b>Rail passes</b>: the {_ews_es(hp_n)} takes you to Tomamu Station; the {_ews_es(sf_n)} '
                   '<mark>doesn\'t cover Tomamu</mark>.')
    return out


def _ews_tm_faq(D, T):
    h = D['hours'][0]
    fee = next((f for f in D['fees'] if f.get('price')), None)
    age = _ews_re(r'(\d+) 歲以上', (fee or {}).get('who'))
    jr = next((a for a in D['access'] if a['from'] == '札幌'), None)
    cj = _ews_get(D, 'access', '新千歲機場（JR')
    ch = _ews_get(D, 'highlights', '冰之教堂')
    ht = next((x for x in D['highlights'] if x['name'] == '冰之酒店'), None)
    fr = _ews_get(D, 'highlights', '霧冰平台')
    hp = _ews_get(D, 'passes', '北海道鐵路')
    sf = _ews_get(D, 'passes', '富良野')
    q = []
    if fee and age:
        q.append(('Can I visit the Ice Village without staying at TOMAMU?',
                  f'Yes. Admission for non-guests age {age} and over is {_ews_yen(fee["price"])}, and day visitors can get in; '
                  'guests at Tomamu The Tower and RISONARE Tomamu get in free (some room plans excluded).'))
    jr_mins = _ews_en(T, 'access', jr, 'mins')
    if jr and jr.get('fare') and jr_mins:
        jr_lb = re.search(r'(\d+:\d+) TOMAMU 站發.*?(\d+:\d+) 到札幌', jr.get('last_back') or '')
        q.append(('Can I do the Ice Village as a day trip from Sapporo?',
                  f'Yes, but you have to go back by JR. The Ice Village only opens at {_ews_hm(h["open"])}; the limited express from '
                  f'Sapporo to Tomamu Station is {_ews_yen(jr["fare"])}, {jr_mins.lower()}'
                  + (f', and the last train back leaves Tomamu at {jr_lb.group(1)}, reaching Sapporo at {jr_lb.group(2)}.' if jr_lb else '.')
                  + ' Tomamu Station has no ticket office, so buy your return ticket in advance.'))
    cj_s, cj_m = _ews_en(T, 'access', cj, 'steps'), _ews_en(T, 'access', cj, 'mins')
    if cj and cj.get('fare') and cj_s and cj_m:
        q.append(('How do I get to TOMAMU from New Chitose Airport?',
                  f'{cj_s} The fare is {_ews_yen(cj["fare"])}, {cj_m.lower()}.'))
    ch_h, ht_h, ht_p = _ews_en(T, 'highlights', ch, 'hours'), _ews_en(T, 'highlights', ht, 'hours'), _ews_en(T, 'highlights', ht, 'price')
    if ch_h and ht_h and ht_p:
        q.append(('When are the Ice Chapel and Ice Hotel open?',
                  f'Ice Chapel: {ch_h}. Ice Hotel: {ht_h}. Ice Hotel prices: {ht_p[0].lower() + ht_p[1:]}.'))
    fr_w, fr_p = _ews_en(T, 'highlights', fr, 'what'), _ews_en(T, 'highlights', fr, 'price')
    if fr_w and fr_p:
        q.append(('How do I get up to the Terrace of Frosted Tree, and what does it cost?', f'{fr_w} Price: {fr_p}'))
    hp_n, sf_n, sf_c = _ews_en(T, 'passes', hp, 'name'), _ews_en(T, 'passes', sf, 'name'), _ews_en(T, 'passes', sf, 'covers')
    if hp_n and sf_n and sf_c:
        q.append(('Can I use a JR rail pass for foreign visitors to get to TOMAMU?',
                  f'The {hp_n} covers it; the {sf_n} doesn\'t. {sf_c}'))
    if D['winter_tips']:
        t = (T.E.get('winter_tips') or {}).get(D['winter_tips'][0]['text'])
        if t:
            q.append(('How cold is it at night, and what should I wear?', t))
    return q


def _ews_tm_lede(D):
    return ('Every winter the TOMAMU resort in Hokkaido builds a small town out of ice, with an ice chapel, a bar, a hotel and '
            'slides, open only in the evening when the lights are on. You can buy a ticket without staying at the resort, but the '
            'bus back to Sapporo stops running before the Ice Village even opens, so a day trip has to work around the last JR train.')


# --- 地獄谷野猿公苑 ---
def _ews_walk(D):
    for a in D['access']:
        w = _ews_re(r'步行 ?(\d+～\d+) ?分鐘', a.get('mins'))
        if w:
            return w.replace('～', ' to ')
    return None


def _ews_jg_picks(D, T):
    h = D['hours'][0]
    on = next((f for f in D['fees'] if '網路' in f['who'] and '大人' in f['who']), None)
    walk = next((f for f in D['fees'] if '現場' in f['who'] and '大人' in f['who']), None)
    ex = _ews_get(D, 'access', '長野站（急行巴士')
    rl = _ews_get(D, 'access', '長野站（長野電鐵')
    pr = _ews_get(D, 'passes', 'SNOW MONKEY PASS')
    pb = _ews_get(D, 'passes', 'for Bus')
    jr = _ews_get(D, 'passes', 'JR 東日本')
    out = [f'<b>Winter hours</b> {_ews_hm(h["open"])}–{_ews_hm(h["close"])}, open every day, but the park can close at short notice '
           'because of the weather or the monkeys. The park says the monkeys bathe mostly in the cold months, roughly December to '
           'March, <mark>not all day long</mark>, and they may not show up at all.']
    if on and walk:
        out.append(f'<b>Buy an online ticket first</b>: adults {_ews_yen(on["price"])} ({_ews_yen(walk["price"])} on site). '
                   'In winter online ticket holders go in first; without one you may have to wait, and when it\'s busy you may not get in.')
    if ex and ex.get('fare'):
        exs = _ews_re(r'(\d{4})/(\d+)/(\d+)～', ex.get('steps'), 0)
        exd = datetime.date(*map(int, exs.rstrip('～').split('/'))) if exs else None
        ex_m = _ews_re(r'約 ?(\d+) ?分鐘', ex.get('mins'))
        ex_lb = re.search(r'(\d+:\d+) 發、(\d+:\d+) 到', ex.get('last_back') or '')
        if ex_m:
            out.append('<b>Easiest from Nagano Station</b>: the Ex24 express bus runs straight to the Snow Monkey Park stop'
                       + (f' (from {_ews_d(exd, False)})' if exd and exd > _ews_today else '')
                       + f', {_ews_yen(ex["fare"])}, about {ex_m} min'
                       + (f'; the last bus back to Nagano leaves at {ex_lb.group(1)} (Nagano {ex_lb.group(2)})' if ex_lb else '')
                       + (f'. The bus-and-admission set ticket, with the return bus, is {_ews_yen(pb["price"])}' if pb and pb.get('price') else '')
                       + '.')
    if rl and rl.get('fare') and pr and pr.get('price') and on:
        sep = rl['fare'] * 2 + on['price']
        diff = sep - pr['price']
        out.append(f'<b>Cheapest</b>: Nagano Dentetsu plus the local bus is {_ews_yen(rl["fare"])} one way; '
                   + (f'the SNOW MONKEY PASS, {_ews_yen(pr["price"])}, covers the train for a day, the bus both ways and admission, '
                      f'{_ews_yen(diff)} less than buying them separately (return fares plus an online admission ticket, {_ews_yen(sep)}).'
                      if diff > 0 else
                      f'the SNOW MONKEY PASS, {_ews_yen(pr["price"])}, covers the train for a day, the bus both ways and admission.'))
    w = _ews_walk(D)
    if w:
        out.append(f'<b>From the bus stop it\'s still a {w} minute walk</b> on an unpaved mountain path, snowy and icy in winter; '
                   'wear snow boots and bring simple slip-on crampons.')
    if jr:
        jr_n = _ews_en(T, 'passes', jr, 'name')
        if jr_n:
            out.append(f'<b>The {_ews_es(jr_n)}</b> covers the Shinkansen to Nagano, but <mark>not Nagano Dentetsu</mark>; '
                       'you need a separate ticket for that.')
    return out


def _ews_jg_faq(D, T):
    h = D['hours'][0]
    on = next((f for f in D['fees'] if '網路' in f['who'] and '大人' in f['who']), None)
    ex = _ews_get(D, 'access', '長野站（急行巴士')
    rl = _ews_get(D, 'access', '長野站（長野電鐵')
    tk = _ews_get(D, 'access', '東京')
    pr = _ews_get(D, 'passes', 'SNOW MONKEY PASS')
    q = []
    h0 = _ews_en(T, 'highlights', D['highlights'][0], 'what')
    if h0:
        q.append(('When do the monkeys bathe in the hot spring?',
                  h0 + ' The park publishes a weekly forecast of roughly when the monkeys arrive and leave, and the official site '
                  'has a live camera, so you can check before you set off.'))
    resv = T.E.get('reservation')
    if resv:
        q.append(('Do I need to buy a ticket in advance?',
                  resv + (f' Online tickets are {_ews_yen(on["price"])} for adults.' if on else '')))
    ex_m = _ews_en(T, 'access', ex, 'mins')
    if ex and ex.get('fare') and ex_m:
        q.append(('How do I get there from Nagano Station?',
                  f'The most direct way is the Ex24 express bus from Nagano Station East Exit, {_ews_yen(ex["fare"])}, {ex_m[0].lower() + ex_m[1:]}.'
                  + (f' Or take Nagano Dentetsu to Yudanaka and change to the local bus, {_ews_yen(rl["fare"])} one way.'
                     if rl and rl.get('fare') else '')))
    tk_s, tk_f, tk_m = _ews_en(T, 'access', tk, 'steps'), _ews_en(T, 'access', tk, 'fare_note'), _ews_en(T, 'access', tk, 'mins')
    arr = _ews_re(r'閉園前 ?(\d+) ?分鐘', h.get('note'))
    if tk and tk.get('fare') and tk_s and tk_f and tk_m:
        q.append(('Can I do it as a day trip from Tokyo?',
                  f'{tk_s} The fares add up to about {_ews_yen(tk["fare"])}: {tk_f} Journey time: {tk_m[0].lower() + tk_m[1:]}.'
                  + (f' The park closes at {_ews_hm(h["close"])} and asks visitors to arrive at least {arr} minutes before closing, '
                     'so an early start makes it easier.' if arr else '')))
    pr_c, pr_w = _ews_en(T, 'passes', pr, 'covers'), _ews_en(T, 'passes', pr, 'who')
    if pr and pr_c and pr_w:
        q.append(('Is the SNOW MONKEY PASS worth it?', f'{_ews_yen(pr["price"])}: {pr_c} {pr_w}'))
    if len(D['winter_tips']) > 1:
        t0 = (T.E.get('winter_tips') or {}).get(D['winter_tips'][0]['text'])
        t1 = (T.E.get('winter_tips') or {}).get(D['winter_tips'][1]['text'])
        if t0 and t1:
            q.append(('How far is the walk, and what should I wear?', t0 + ' ' + t1))
    selfie = next((r for r in D['rules'] if '自拍棒' in r['text']), None)
    st = (T.E.get('rules') or {}).get(selfie['text']) if selfie else None
    if st:
        q.append(('Can I use a selfie stick or a drone?', 'No. ' + st))
    return q


def _ews_jg_lede(D):
    t = next((x['text'] for x in D['winter_tips'] if '公苑' in x['text']), '')
    w = _ews_re(r'約 ?(\d+) ?分鐘', t)
    return ('At Jigokudani Yaen-Koen in Yamanouchi, Nagano, wild Japanese macaques sit in a hot spring to keep warm in winter. '
            'The monkeys are wild, so there\'s no guarantee they\'ll appear'
            + (f', and from the bus stop it\'s still a walk of {w} minutes or more through the snow.' if w else '.'))


_EWS_PAGES = [
    ('tomamu-icevillage.json', 'en_pages/data/tomamu-icevillage-en.json', 'TOMAMU 愛絲冰城', {
        'zh': '/japan-tomamu-ice-village/',
        'title': 'Ice Village at Hoshino Resorts TOMAMU 2026–27: Dates, Admission, Ice Chapel and Ice Hotel, and Getting There from Sapporo',
        'h1': 'Ice Village at Hoshino Resorts TOMAMU 2026–27: when it opens, what it costs and how to do it as a day trip from Sapporo',
        'by': 'from the official sites of Hoshino Resorts TOMAMU and JR Hokkaido',
        'past': 'The 2026–27 Ice Village season is over; below is this season\'s information, to be updated once the next season\'s dates are announced.',
        'in_season': 'Open now, until {end}.',
        'lede': _ews_tm_lede,
        'see_h': 'What\'s inside',
        'access_lede': 'Only limited express trains stop at Tomamu Station; they\'re all reserved seats, and the station has no ticket '
                       'office. From the station, take the resort\'s shuttle bus (the resort doesn\'t state a fare; both guests and day '
                       'visitors can ride).',
        'see_also': [('/sapporo/snow-festival/', 'Sapporo Snow Festival 2027'),
                     ('/sapporo/otaru-snow-light-path/', 'Otaru Snow Light Path 2027'),
                     ('/japan-ryuhyo-monogatari/', 'the Ryuhyo Monogatari drift ice train'),
                     ('/sapporo/new-chitose-airport-to-city/', 'New Chitose Airport to Sapporo')],
        'more_lab': 'More of Hokkaido in winter',
        'event': 'Ice Village at Hoshino Resorts TOMAMU 2026–27', 'locality': 'Shimukappu, Yufutsu District', 'region': 'Hokkaido',
        'picks': _ews_tm_picks, 'faq': _ews_tm_faq,
        'desc': lambda D: (f'Ice Village at Hoshino Resorts TOMAMU 2026–27 runs {_ews_d(D["season"]["start"], False)} to '
                           f'{_ews_d(D["season"]["end"], False)}, {_ews_hm(D["hours"][0]["open"])}–{_ews_hm(D["hours"][0]["close"])} '
                           'every day: admission for non-guests, Ice Chapel and Ice Hotel dates, the gondola to the Terrace of Frosted '
                           'Tree, getting there from Sapporo and New Chitose Airport, and the last train back.'),
    }),
    ('jigokudani.json', 'en_pages/data/jigokudani-en.json', '地獄谷野猿公苑', {
        'zh': '/japan-snow-monkey/',
        'title': 'Jigokudani Wild Snow Monkey Park 2026–27: Winter Hours, Tickets, Online Tickets and Getting There from Nagano and Tokyo',
        'h1': 'Jigokudani Yaen-Koen (Wild Snow Monkey Park): when to see the monkeys in the hot spring, tickets, and getting there from Nagano and Tokyo',
        'by': 'from the official sites of Jigokudani Yaen-Koen, Nagano Dentetsu and Nagaden Bus',
        'past': 'This season\'s winter information has expired; below is the 2026–27 winter information, to be updated when the new season is announced.',
        'in_season': 'Winter hours apply now, until {end}.',
        'lede': _ews_jg_lede,
        'see_h': 'What to see',
        'access_lede': 'The nearest station is Yudanaka on the Nagano Dentetsu line; from Nagano Station an express bus runs straight '
                       'to the Snow Monkey Park stop below the park.',
        'see_also': [('/japan-snow-day-trip/', 'snow day trips without skiing'),
                     ('/japan-zao-juhyo/', 'the Zao snow monsters'),
                     ('/japan-ginzan-onsen/', 'Ginzan Onsen'),
                     ('/japan-jr-pass/', 'reserving seats with a JR Pass')],
        'more_lab': 'More snow in winter',
        'picks': _ews_jg_picks, 'faq': _ews_jg_faq,
        'desc': lambda D: (f'Jigokudani Yaen-Koen winter hours {_ews_hm(D["hours"][0]["open"])}–{_ews_hm(D["hours"][0]["close"])}: '
                           'when the snow monkeys bathe, online and on-site ticket prices, why online tickets go first in winter, the '
                           'Ex24 bus from Nagano Station, the SNOW MONKEY PASS, how far the walk is and what to wear.'),
    }),
]
for _ews_jf, _ews_ef, _ews_lab, _ews_cfg in _EWS_PAGES:
    _ews_D, _ews_E = _ews_load(_ews_jf, _ews_ef, _ews_lab)
    if _ews_D is not None:
        _ews_page(_ews_D, _ews_E, _EwsT(_ews_D, _ews_E, _ews_lab), _ews_cfg)
