# page: /japan-tomamu-ice-village/ | Ice Village at TOMAMU: dates, admission and the last train to Sapporo | Winter and seasonal events
# page: /japan-snow-monkey/ | Jigokudani snow monkeys: winter hours, tickets and buses from Nagano | Winter and seasonal events
# page: /japan-drift-ice-icebreaker/ | Drift ice icebreakers: the Aurora in Abashiri or the Garinko Go in Mombetsu | Winter and seasonal events
# page: /japan-sounkyo-ice-fall-festival/ | Sounkyo Ice Fall Festival: dates, hours and the bus back to Asahikawa | Winter and seasonal events
# page: /japan-shikotsu-ice-festival/ | Lake Shikotsu Ice Festival: dates, admission and getting there | Winter and seasonal events
# page: /japan-hirosaki-yokote-snow-festival/ | Hirosaki Snow Lantern Festival and Yokote Kamakura: dates and trains from Tokyo | Winter and seasonal events
# 冬季限定景點的英文版（星野 TOMAMU 愛絲冰城、地獄谷野猿公苑、流冰破冰船、層雲峽冰瀑祭、支笏湖冰濤祭、弘前雪燈籠祭＋橫手雪屋）。
# 2026-12-02 加後四頁：破冰船、東北雪祭是一頁多地點（中文 json 的 sites），英文 json 用 sites 以中文地點 name 對應，每個地點裡的欄位同單一地點；
# 結論句與 FAQ 要用的中文片段（例如退費第一句、預約第一句、who 第一句）放在英文 json 的 bits，以中文原文對應，中文改了就對不到、那句不放。
# 原本兩頁的資料同 tomamu-icevillage.json、jigokudani.json：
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
        self._sites = {}

    def site(self, S):
        """多地點頁的一個地點 → 那個地點的對照（英文 json 的 sites 以中文 name 對應）"""
        if S is self.D:
            return self
        k = S['name']
        if k not in self._sites:
            es = (self.E.get('sites') or {}).get(k)
            if not es:
                _en_todo.append(f'{self.label}：地點「{k}」沒有英文，英文頁先不放')
            self._sites[k] = _EwsT(S, es or {}, f'{self.label}／{k}')
        return self._sites[k]

    def bit(self, zh):
        """結論句、FAQ 用的中文片段 → 英文（bits 以中文原文對應）"""
        return self.tr('bits', zh, '片段') if zh else None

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
    # 一頁一個地點用最上層欄位；一頁比兩個以上地點（破冰船、東北雪祭）用 D['sites']，每個地點自己一段（同 gen.py 的 _ws_page）
    zu = cfg['zh']
    en_url = EN_PAGES[zu]
    multi = bool(D.get('sites'))
    sites = D['sites'] if multi else [D]
    Ts = [T.site(S) for S in sites]
    _ends = [datetime.date.fromisoformat(S['season']['end']) for S in sites if S['season'].get('end')]
    s_to = max(_ends) if len(_ends) == len(sites) else None
    past = bool(s_to and _ews_today > s_to)
    hr_last = cfg.get('hr_last', True)
    picks = [p for p in cfg['picks'](D, T) if p]
    faq = [(q, a) for q, a in cfg['faq'](D, T) if a]
    chk = D['checked']
    chk_txt = f'{_EN_MON[int(chk[5:7]) - 1]} {int(chk[8:10])}, {chk[:4]}'

    def _src_host(u):
        return u.split('//')[1].split('/')[0] if '//' in u else u

    def _srcs_of(x):
        out = [x.get('src')] if isinstance(x.get('src'), str) else list(x.get('src') or [])
        return [u for u in out + list(x.get('src_also') or []) if u]

    srcs, hosts = [], set()
    for S in sites:
        for x in ([S['season']] + S['hours'] + S['fees'] + [S['reservation']] + S['highlights'] + S['passes'] + S['access']):
            for u in _srcs_of(x):
                if u not in srcs:
                    srcs.append(u)

    up_rows = []
    for u, ST in sorted([(u, ST) for S, ST in zip(sites, Ts) for u in (S.get('upcoming') or [])], key=lambda x: x[0]['date']):
        if datetime.date.fromisoformat(u['date']) < _ews_today:
            continue
        t = ST.txt('upcoming', u['what'], '接下來的日期')
        if t:
            up_rows.append(f'<li><b>{_ews_d(u["date"])}</b>: {_ews_es(t)}</li>')

    def _hr(h, ST):
        t = ST.tr('hours', h['period'], '營業時間')
        if not t:
            return ''
        note = ST.field(h, t, 'note', f'營業時間「{h["period"]}」')
        tm = f'{_ews_hm(h["open"])}–{_ews_hm(h["close"])}' if h.get('open') else 'Not announced yet'
        if h.get('open') and h['open'] == h.get('close'):
            tm = _ews_hm(h['open'])
        return (f'<div class="apr{"" if hr_last else " wsf"}"><div class="apm"><b>{_ews_es(t["period"])}</b>'
                + (f'<small>{_ews_es(note)}</small>' if note else '') + '</div>'
                f'<div class="apv" data-l="{cfg.get("hr_label", "Hours")}">{tm}</div>'
                + (f'<div class="apv" data-l="Last entry">{_ews_hm(h["last_entry"]) if h.get("last_entry") else "Not stated"}</div>'
                   if hr_last else '')
                + '</div>')

    def _fee(f, ST):
        t = ST.tr('fees', f['who'], '費用')
        if not t:
            return ''
        note = ST.field(f, t, 'note', f'費用「{f["who"]}」')
        pt = ST.field(f, t, 'price_text', f'費用「{f["who"]}」')
        if not pt:
            pt = ('Free' if f.get('price') == 0 else _ews_yen(f['price'])) if f.get('price') is not None else 'Not stated'
        return (f'<div class="apr wsf"><div class="apm"><b>{_ews_es(t["who"])}</b>'
                + (f'<small>{_ews_es(note)}</small>' if note else '') + '</div>'
                f'<div class="apv" data-l="Price">{_ews_es(pt)}</div></div>')

    def _hl(h, ST):
        t = ST.hl(h)
        if not t:
            return ''
        w = f'看點「{h["name_ja"]}」'
        what, hrs, pr = ST.field(h, t, 'what', w), ST.field(h, t, 'hours', w), ST.field(h, t, 'price', w)
        name = t.get('name') or h.get('en') or ''
        return (f'<div class="memo"><b class="mt">{_ews_es(name)}</b>'
                + (f'<p class="wnn" style="margin:.2em 0 .4em;color:inherit">{_ews_es(what)}</p>' if what else '') + '<dl>'
                + ''.join(f'<dt>{k}</dt><dd>{_ews_es(v)}</dd>' for k, v in (('When', hrs), ('Price', pr)) if v) + '</dl></div>')

    def _ac(a, ST):
        # 沒有車資也沒有時間、末班的交通列不放（同中文）
        if not (a.get('fare') is not None or a.get('fare_note') or a.get('mins') or a.get('last_back')):
            return ''
        t = ST.ac(a)
        if not t:
            return ''
        w = f'交通「{a["from"]}」'
        steps, op, fn, mins, lb = (ST.field(a, t, 'steps', w), ST.field(a, t, 'operating', w), ST.field(a, t, 'fare_note', w),
                                   ST.field(a, t, 'mins', w), ST.field(a, t, 'last_back', w))
        fare = _ews_yen(a['fare']) if a.get('fare') else ('Free' if a.get('fare') == 0 else '')
        fare_row = (fare + (': ' + fn if fn else '')) if fare else (fn or '')
        rows = [('How', steps), ('Running', op), ('Fare', fare_row), ('Time', mins),
                ('Changes', ('Direct' if not a.get('transfers') else
                             f'{a["transfers"]} change' + ('s' if a['transfers'] > 1 else '')) if a.get('fare') else None),
                ('Last ride back', lb)]
        return (f'<div class="memo"><b class="mt">{_ews_es(t.get("label") or "From " + t["from"])}</b><dl>'
                + ''.join(f'<dt>{k}</dt><dd>{_ews_es(v)}</dd>' for k, v in rows if v) + '</dl></div>')

    def _ps(p, ST, tag=''):
        t = ST.ps(p)
        if not t:
            return ''
        w = f'優惠票「{p["name"]}」'
        pt = ST.field(p, t, 'price_text', w) or (_ews_yen(p['price']) if p.get('price') else None)
        rows = [('Price', pt), ('Who can buy it', ST.field(p, t, 'who', w)),
                ('What it covers', ST.field(p, t, 'covers', w)), ('Where to buy', ST.field(p, t, 'where', w))]
        return (f'<div class="memo"><b class="mt">{_ews_es(t.get("name") or p.get("en") or "")}{_ews_es(tag)}</b><dl>'
                + ''.join(f'<dt>{k}</dt><dd>{_ews_es(v)}</dd>' for k, v in rows if v) + '</dl>'
                + (f'<p class="lk"><a href="{_ews_es(p["src"])}" target="_blank" rel="nofollow noopener">Official site</a></p>'
                   if p.get('src') else '')
                + '</div>')

    def _status(S):
        a = datetime.date.fromisoformat(S['season']['start']) if S['season'].get('start') else None
        b = datetime.date.fromisoformat(S['season']['end']) if S['season'].get('end') else None
        if a and _ews_today < a:
            return cfg.get('pre', 'This season opens on {start}, {days} days from now.').format(start=_ews_d(a), days=(a - _ews_today).days)
        if a and b and a <= _ews_today <= b:
            return cfg['in_season'].format(end=_ews_d(b))
        return ''

    def _sec(S, ST, H, p):
        st = _status(S)
        season = ST.whole('season', '開放期間說明')
        closed = ST.whole('closed_days', '公休')
        resv = ST.whole('reservation', '預約')
        hn = ST.whole('hours_note', '開放時間附註') if S.get('hours_note') else None
        pay = ST.whole('payment', '付款方式') if (S.get('payment') or {}).get('text') else None
        ven = ST.whole('venues', '會場') if (S.get('venues') or {}).get('text') else None
        ref, ref_t = S.get('refund') or {}, ST.E.get('refund') or {}
        for k in ('text', 'no_ice'):
            if ref.get(k) and not ref_t.get(k):
                _en_todo.append(f'{ST.label}：退費 refund 的 {k} 沒有英文，英文頁先不放')
        rules = ''.join(f'<li>{_ews_es(t)}</li>' for t in (ST.txt('rules', r['text'], '現場規定') for r in S['rules']) if t)
        tips = ''.join(f'<li>{_ews_es(t)}</li>' for t in (ST.txt('winter_tips', r['text'], '冬天要注意') for r in S['winter_tips']) if t)
        H2 = 'h4' if multi else 'h3'
        out = (f'<{H} id="{p}when">When it\'s open</{H}>'
               + (f'<p class="ap">{(_ews_es(st) + " ") if st and not past else ""}{_ews_es(season or "")}</p>' if st or season else '')
               + f'<div class="aprs">{"".join(_hr(h, ST) for h in S["hours"])}</div>'
               + (f'<p class="wnn">{_ews_es(hn)}</p>' if hn else '')
               + (f'<p class="ap"><b>Closing days</b>: {_ews_es(closed)}</p>' if closed else '')
               + f'<{H} id="{p}fee">Prices and booking</{H}>'
               + f'<div class="aprs">{"".join(_fee(f, ST) for f in S["fees"])}</div>'
               + (f'<p class="ap"><b>Payment</b>: {_ews_es(pay)}</p>' if pay else '')
               + (f'<p class="ap"><b>Booking</b>: {_ews_es(resv)}</p>' if resv else '')
               + (f'<p class="ap"><b>Cancellations and refunds</b>: {_ews_es(ref_t["text"])}</p>' if ref.get('text') and ref_t.get('text') else '')
               + (f'<p class="ap"><b>When there\'s no drift ice</b>: {_ews_es(ref_t["no_ice"])}</p>' if ref.get('no_ice') and ref_t.get('no_ice') else '')
               + f'<{H} id="{p}see">{_ews_es(cfg["see_h"])}</{H}>'
               + (f'<p class="ap"><b>Venues</b>: {_ews_es(ven)}</p>' if ven else '')
               + '<div class="memos">' + ''.join(_hl(h, ST) for h in S['highlights']) + '</div>'
               + f'<{H} id="{p}access">Getting there</{H}>'
               + (f'<p class="ap">{_ews_es(cfg["access_lede"])}</p>' if cfg.get('access_lede') and not multi else '')
               + '<div class="memos">' + ''.join(_ac(a, ST) for a in S['access']) + '</div>')
        if not multi and S['passes']:
            out += '<h2 id="pass">Passes</h2><div class="memos">' + ''.join(_ps(x, ST) for x in S['passes']) + '</div>'
        out += (f'<{H} id="{p}rule">Rules and winter tips</{H}>'
                + (f'<{H2}>On-site rules</{H2}><ul>{rules}</ul>' if S['rules'] else '')
                + (f'<{H2}>In winter</{H2}><ul>{tips}</ul>' if S['winter_tips'] else ''))
        return out

    # 多地點的優惠票放一起：同名同內容只列一次，同名不同內容在標題後面標地點（同中文）
    pass_html = ''
    if multi:
        seen, names = [], {}
        for i, (S, ST) in enumerate(zip(sites, Ts)):
            for x in S['passes']:
                k = (x['name'], x.get('covers'))
                if k in seen:
                    continue
                seen.append(k)
                names.setdefault(x['name'], []).append((x, ST, cfg['site_short'][i]))
        pass_html = ''.join(_ps(x, ST, f' ({sn})' if len(v) > 1 else '') for v in names.values() for x, ST, sn in v)

    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
                     "mainEntity": [{"@type": "Question", "name": q,
                                     "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}}
                                    for q, a in faq]}, ensure_ascii=False)

    def _ev_fees(S, ST):
        """offers 的適用對象換成英文；沒有英文翻譯的那一項頁面上也不放，結構化資料一樣拿掉"""
        out = []
        for f in (S.get('fees') or []):
            t = (ST.E.get('fees') or {}).get(f.get('who'))
            if t and t.get('who'):
                out.append(dict(f, who=t['who']))
        return out

    def _ev(S, name, loc, reg, place, ST):
        return _ev_more(json.dumps({"@context": "https://schema.org", "@type": "Event", "name": name,
                           "startDate": S['season']['start'], "endDate": S['season']['end'],
                           "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
                           "eventStatus": "https://schema.org/EventScheduled",
                           "location": {"@type": "Place", "name": place,
                                        "address": {"@type": "PostalAddress", "addressLocality": loc,
                                                    "addressRegion": reg, "addressCountry": "JP"}}},
                          ensure_ascii=False), en_url, cfg['desc'](D), _ev_fees(S, ST))
    evs = []
    if multi:
        for S, ST, e in zip(sites, Ts, cfg.get('events') or []):
            if e and S['season'].get('start') and S['season'].get('end'):
                evs.append(_ev(S, e[0], e[1], e[2], S.get('name_en') or e[0], ST))
    elif cfg.get('event') and D['season'].get('start') and D['season'].get('end'):
        evs.append(_ev(D, cfg['event'], cfg['locality'], cfg['region'], D.get('name_en') or cfg['event'], T))

    conf = ''
    unv = ''
    for S, ST in ([(D, T)] + (list(zip(sites, Ts)) if multi else [])):
        for c in S.get('conflicts') or []:
            t = ST.tr('conflicts', c['what'], '官方寫法不一致')
            if t:
                conf += f'<li><b>{_ews_es(t["what"])}</b>: {_ews_es(t["text"])}</li>'
        unv += ''.join(f'<li>{_ews_es(t)}</li>' for t in (ST.txt('unverified', u, '還沒確認') for u in S.get('unverified') or []) if t)
    more = [x for x in (_ews_link(z, lab) for z, lab in cfg['see_also']) if x]

    extra = cfg['extra'](D, T) if cfg.get('extra') else None
    if multi:
        toc = ([extra[0]] if extra else []) + [(f's{i}', cfg['site_short'][i]) for i in range(len(sites))]
        if pass_html:
            toc.append(('pass', 'Passes'))
        main = ''
        for i, (S, ST) in enumerate(zip(sites, Ts)):
            sn = ST.E.get('name')
            if not sn:
                _en_todo.append(f'{ST.label}：地點名稱沒有英文')
                sn = S.get('name_en') or ''
            main += f'<h2 id="s{i}">{_ews_es(sn)}</h2>' + _sec(S, ST, 'h3', f's{i}-')
        main += f'<h2 id="pass">Passes</h2><div class="memos">{pass_html}</div>' if pass_html else ''
    else:
        toc = [('when', 'Dates and hours'), ('fee', 'Prices and booking'), ('see', cfg['see_h']), ('access', 'Getting there')]
        if D['passes']:
            toc.append(('pass', 'Passes'))
        toc += [('rule', 'Rules and winter tips')]
        main = _sec(D, T, 'h2', '')
    toc += ([('next', 'Coming up')] if up_rows else []) + [('faq', 'FAQ')]
    body = (
        f'<h1>{_ews_es(cfg["h1"])}</h1>'
        f'<p class="by">Updated {chk} · {_ews_es(cfg["by"])}</p>'
        + (f'<p class="warn">{_ews_es(cfg["past"])}</p>' if past else '')
        + f'<p class="ap">{_ews_es(cfg["lede"](D))}</p>'
        + '<div class="pick"><b>The short answer</b><ul>' + ''.join(f'<li>{p}</li>' for p in picks) + '</ul></div>'
        + '<nav class="atoc"><b>On this page</b><ol>' + ''.join(f'<li><a href="#{k}">{v}</a></li>' for k, v in toc) + '</ol></nav>'
        + (extra[1] if extra else '')
        + main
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
           '.wnn{font-size:.86rem;color:var(--dim);margin:.4em 0 0}'
           '.art h4{font-size:.95rem;margin:1em 0 .3em}'
           '.wsn{width:100%;border-collapse:collapse;font-size:.9rem;margin:.4em 0 1em}.wsn td:first-child{white-space:nowrap}.wsn th,.wsn td{border-bottom:1px solid var(--line);padding:6px 4px;text-align:left;vertical-align:top}</style>')
    page = (en_head(cfg['title'], cfg['desc'](D), zu,
                    '<script type="application/ld+json">' + ld + '</script>'
                    + ''.join('<script type="application/ld+json">' + ev + '</script>' for ev in evs))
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


def _ews_md(s):
    """'01-22' → 'Jan 22'"""
    return f'{_EN_MON[int(s[:2]) - 1]} {int(s[3:])}'


def _ews_dur(s):
    """'約 4 小時 20 分' → 'about 4 hr 20 min'（中文從時間欄位抓的那一段照樣換）"""
    h, m = _ews_re(r'(\d+) ?小時', s), _ews_re(r'([\d～]+) ?分', s)
    if not (h or m):
        return None
    return 'about ' + ' '.join(x for x in ((h + ' hr') if h else '', (m.replace('～', '–') + ' min') if m else '') if x)


def _ews_ord(n):
    n = int(n)
    return f'{n}{"th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")}'


def _ews_fee(S, *kws):
    return next((f for f in S['fees'] if all(k in f['who'] for k in kws)), None)


# --- 流冰破冰船（網走 Aurora 號、紋別 Garinko 號）---
def _ews_ib_ag(D):
    return (next((s for s in D['sites'] if 'Aurora' in s['name']), None),
            next((s for s in D['sites'] if 'Garinko' in s['name']), None))


def _ews_ib_ext(D, T):
    di = D.get('drift_ice') or {}
    de = T.E.get('drift_ice') or {}
    rg = lambda r: ' to '.join(_ews_md(x) for x in r.split('～'))
    rows = ''
    for n in di.get('normals') or []:
        pl = (de.get('places') or {}).get(n['place'])
        note = T.bit(n.get('note')) if n.get('note') else ''
        if not pl:
            _en_todo.append(f'{T.label}：流冰平年值地點「{n["place"]}」沒有英文，英文頁先不放')
            continue
        rows += (f'<tr><td>{_ews_es(pl)}</td><td>{_ews_md(n["first_ice"])}<br><small>{rg(n["first_ice_range"])}</small></td>'
                 f'<td>{_ews_md(n["fast_ice"])}<br><small>{rg(n["fast_ice_range"])}</small></td>'
                 f'<td>{_ews_md(n["last_ice"])}<br><small>{_ews_es(note or "")}</small></td></tr>')
    if not rows:
        return None
    txt = T.bit('。'.join(x for x in (di.get('text') or '').split('。')[1:] if x) + '。')
    hist = ''
    for h in di.get('history') or []:
        t = (de.get('history') or {}).get(h['season'])
        if not (t and t.get('season') and t.get('text')):
            _en_todo.append(f'{T.label}：流冰紀錄「{h["season"]}」沒有英文，英文頁先不放')
            continue
        hist += f'<li><b>{_ews_es(t["season"])}</b>: {_ews_es(t["text"])}</li>'
    ts = de.get('this_season') if di.get('this_season') else None
    if di.get('this_season') and not ts:
        _en_todo.append(f'{T.label}：流冰 this_season 沒有英文')
    return (('ice', 'When the drift ice arrives'),
            '<h2 id="ice">When the drift ice arrives</h2>'
            + (f'<p class="ap">{_ews_es(txt)}</p>' if txt else '')
            + '<p class="wnn">Japan Meteorological Agency normals for 1991–2020 (the range counted as a normal year is shown under each date)</p>'
            + '<table class="wsn"><tr><th>Place</th><th>Drift ice first seen</th><th>First reaches the shore</th><th>Drift ice last seen</th></tr>'
            + rows + '</table>'
            + (f'<ul>{hist}</ul>' if hist else '')
            + (f'<p class="wnn">{_ews_es(ts)}</p>' if ts else ''))


def _ews_ib_picks(D, T):
    A, G = _ews_ib_ag(D)
    TA, TG = T.site(A), T.site(G)
    out = []
    ab = _ews_fee(A, '大人', '大型船')
    am = _ews_re(r'一趟約 (\d+) 小時', next((h['what'] for h in A['highlights'] if h['name'] == '大型船 Aurora'), ''))
    g1, g2 = _ews_fee(G, '大人', '1 月與 3 月'), _ews_fee(G, '大人', '2 月')
    if ab:
        out.append(f'<b>Aurora, Abashiri</b>: {_ews_d(A["season"]["start"])} to {_ews_d(A["season"]["end"])}, '
                   f'{_ews_yen(ab["price"])} for adults on the large ship' + (f', about {am} hour per trip' if am else '')
                   + '; it crushes the drift ice under its own weight.')
    if g1 and g2:
        out.append(f'<b>Garinko Go, Mombetsu</b>: {_ews_d(G["season"]["start"])} to {_ews_d(G["season"]["end"])}, adults '
                   f'{_ews_yen(g1["price"])} in January and March, {_ews_yen(g2["price"])} in February; the screws on its bow drill '
                   'through the ice as it goes.')
    nm = {n['place']: n for n in (D.get('drift_ice') or {}).get('normals') or []}
    if '網走' in nm:
        n = nm['網走']
        h = ((D.get('drift_ice') or {}).get('history') or [None])[0]
        ht = ((T.E.get('drift_ice') or {}).get('history') or {}).get(h['season']) if h else None
        out.append(f'<b>Drift ice isn\'t guaranteed</b>: in a normal year, drift ice is first seen off Abashiri on {_ews_md(n["first_ice"])} '
                   f'and first reaches the shore on {_ews_md(n["fast_ice"])}'
                   + (f'; in {_ews_es(ht["season"])}, {_ews_es(ht["short"])}' if ht and ht.get('short') else '') + '.')
    if (A.get('refund') or {}).get('no_ice'):
        t = T.bit(re.sub(r'^沒有流冰時，', '', A['refund']['no_ice'].split('；')[0]))
        if t:
            out.append(f'<b>When there\'s no drift ice</b>: on the Aurora, {_ews_es(t)}; the Garinko Go doesn\'t say, but if you cancel '
                       'yourself because you can\'t see drift ice, you pay the cancellation fee.')
    if A['reservation'].get('needed') == 'partial' and G['reservation'].get('needed') == 'partial':
        out.append('<b>Neither is fully reservation-only</b>: if there are seats left you can board on the day, but you\'ll be turned '
                   'away when it\'s full, and both operators recommend booking.')
    aj, gb = _ews_get(A, 'access', '札幌'), _ews_get(G, 'access', '札幌')
    if aj and aj.get('fare') and gb and gb.get('fare'):
        lb = _ews_re(r'直達札幌最晚 ([\d:]+) 網走站發', aj.get('last_back'))
        am_ = _ews_dur(_ews_re(r'^([^，]+)', aj['mins']))
        gm = _ews_dur(_ews_re(r'約 [\d 小時分]+', gb['mins'], 0) or gb['mins'])
        if am_ and gm:
            out.append(f'<b>From Sapporo</b>: to Abashiri, the JR limited express runs direct, {_ews_yen(aj["fare"])}, {am_}'
                       + (f', and the last direct train back leaves Abashiri at {lb}' if lb else '')
                       + f'; to Mombetsu, take the highway bus, {_ews_yen(gb["fare"])}, {gm}, as there\'s no JR line to Mombetsu.')
    xb = _ews_get(G, 'access', '網走')
    xs = next((u for u in G.get('upcoming') or [] if 'Express Bus' in u['what'] and u['kind'] == 'from'), None)
    xe = next((u for u in G.get('upcoming') or [] if 'Express Bus' in u['what'] and u['kind'] == 'until'), None)
    if xb and xb.get('fare') and xs and xe:
        out.append(f'<b>Between Abashiri and Mombetsu</b>: from {_ews_d(xs["date"], False)} to {_ews_d(xe["date"], False)} a winter '
                   f'Express Bus links the Aurora and Garinko Go boarding points, {_ews_yen(xb["fare"])}; book 3 days ahead.')
    return out


def _ews_ib_faq(D, T):
    A, G = _ews_ib_ag(D)
    TA, TG = T.site(A), T.site(G)
    q = []
    ab = _ews_fee(A, '大人', '大型船')
    g1, g2 = _ews_fee(G, '大人', '1 月與 3 月'), _ews_fee(G, '大人', '2 月')
    ah = next((h for h in A['highlights'] if h['name'] == '大型船 Aurora'), None)
    gh = next((h for h in G['highlights'] if '螺旋' in h['name']), None)
    if ah and gh and ab and g1:
        a1, g1t = T.bit(ah['what'].split('；')[0]), T.bit(gh['what'].split('；')[0])
        if a1 and g1t:
            q.append(('What\'s the difference between the Aurora in Abashiri and the Garinko Go in Mombetsu?',
                      f'The Aurora sails from Abashiri: {a1}; adults {_ews_yen(ab["price"])}. '
                      f'The Garinko Go sails from Mombetsu: {g1t}; adults from {_ews_yen(g1["price"])}.'))
    tip = next((t['text'] for t in A['winter_tips'] if '不保證' in t['text']), None)
    tt = TA.txt('winter_tips', tip, '冬天要注意') if tip else None
    if tt:
        q.append(('Will I definitely see drift ice?', tt))
    an, gn = (TA.E.get('refund') or {}).get('no_ice'), (TG.E.get('refund') or {}).get('no_ice')
    if (A.get('refund') or {}).get('no_ice') and (G.get('refund') or {}).get('no_ice') and an and gn:
        q.append(('Do the ships sail when there\'s no drift ice, and can I get a refund?', f'Aurora: {an} Garinko Go: {gn}'))
    st = _ews_re(r'因天候、海況停航：([^。]+)。', (A.get('refund') or {}).get('text'))
    stt = T.bit(st) if st else None
    if stt:
        q.append(('Do I get my money back if a sailing is cancelled for bad weather?',
                  f'Aurora: {stt[0].upper() + stt[1:]}. For the Garinko Go\'s regular winter sailings, the operator doesn\'t say how refunds work.'))
    ar, gr = T.bit(A['reservation']['text'].split('。')[0]), T.bit(G['reservation']['text'].split('。')[0])
    if ar and gr:
        q.append(('Do I need to book?', f'Aurora: {ar[0].upper() + ar[1:]}. Garinko Go: {gr[0].upper() + gr[1:]}.'))
    if g1 and g2 and g2['price'] > g1['price']:
        q.append(('Is February more expensive?', f'On the Garinko Go, adults pay {_ews_yen(g2["price"])} in February and '
                  f'{_ews_yen(g1["price"])} in January and March.'
                  + (f' The Aurora\'s large ship is {_ews_yen(ab["price"])} whatever the month.' if ab else '')))
    aj, gb = _ews_get(A, 'access', '札幌'), _ews_get(G, 'access', '札幌')
    ajs, gbs = _ews_en(TA, 'access', aj, 'steps'), _ews_en(TG, 'access', gb, 'steps')
    if aj and gb and ajs and gbs:
        q.append(('How do I get there from Sapporo?', f'Aurora: {ajs} Garinko Go: {gbs}'))
    ps = next((p for p in G['passes'] if '紋別沒有 JR' in (p.get('covers') or '')), None)
    if ps and '；' in ps['covers']:
        t = T.bit(ps['covers'].split('；', 1)[1])
        if t:
            q.append(('Can I use the Hokkaido Rail Pass?', f'Yes, by JR as far as Abashiri; {t}'))
    return q


# --- 層雲峽溫泉冰瀑祭 ---
def _ews_sk_hours(D):
    return (next((h for h in D['hours'] if h['period'] == '平日'), None),
            next((h for h in D['hours'] if '週六' in h['period']), None))


def _ews_sk_picks(D, T):
    out = []
    wd, we = _ews_sk_hours(D)
    ed = re.search(r'第 (\d+) 屆（(\d{4})）', D.get('edition') or '')
    if wd and we:
        out.append((f'<b>The {_ews_ord(ed.group(1))} festival ({ed.group(2)})</b> runs ' if ed else '<b>Dates</b>: ')
                   + f'{_ews_d(D["season"]["start"])} to {_ews_d(D["season"]["end"])}, '
                   f'weekdays {_ews_hm(wd["open"])}–{_ews_hm(wd["close"])}, weekends and holidays {_ews_hm(we["open"])}–{_ews_hm(we["close"])}'
                   + (f', last entry {_ews_hm(wd["last_entry"])}' if wd.get('last_entry') else '') + '.')
    f = D['fees'][0] if D['fees'] else None
    if f and f.get('price'):
        out.append(f'<b>Entry contribution</b> {_ews_yen(f["price"])}; the official site doesn\'t say whether children pay the same.')
    ak = _ews_get(D, 'access', '旭川')
    if ak and ak.get('fare'):
        dl = _ews_re(r'直達旭川最晚 ([\d:]+) 層雲峽發', ak.get('last_back'))
        kk = _ews_re(r'看完平日晚場：([\d:]+) 層雲峽發往上川', ak.get('last_back'))
        am = _ews_dur(_ews_re(r'^約 [^（]+', ak['mins'], 0) or ak['mins'])
        if am:
            out.append(f'<b>From Asahikawa</b>: the Dohoku Bus runs direct, {_ews_yen(ak["fare"])}, {am}.'
                       + (f' But the last direct bus to Asahikawa leaves Sounkyo at {dl}, and <mark>on weekdays the festival only opens at '
                          f'{_ews_hm(wd["open"])}</mark>; after an evening visit, take the {kk} bus to Kamikawa and change to JR, or stay '
                          'the night at Sounkyo Onsen.' if dl and kk and wd and dl <= wd['open'] else ''))
    sp = _ews_get(D, 'access', '札幌')
    sp_m = _ews_en(T, 'access', sp, 'mins')
    if sp and sp.get('fare') and sp_m:
        ar = _ews_re(r'([\d:]+) 到札幌', sp.get('last_back'))
        dp = _ews_re(r'^當天回札幌：([\d:]+) 層雲峽發', sp.get('last_back'))
        out.append(f'<b>From Sapporo</b>: JR limited express to Asahikawa, then the bus, {_ews_yen(sp["fare"])} one way, '
                   f'{sp_m[0].lower() + sp_m[1:]}'
                   + (f'; for a day trip, the latest you can leave Sounkyo is {dp}, reaching Sapporo at {ar}' if ar and dp else '') + '.')
    pn = [_ews_en(T, 'passes', p, 'name') for p in D['passes']]
    if D['passes'] and all(pn):
        out.append('<b>The ' + ' and the '.join(_ews_es(x) for x in pn) + '</b> cover JR to Asahikawa; the Dohoku Bus is extra.')
    return out


def _ews_sk_faq(D, T):
    q = []
    wd, we = _ews_sk_hours(D)
    if wd and we:
        q.append(('When is the Sounkyo Ice Fall Festival 2027?',
                  f'{_ews_d(D["season"]["start"])} to {_ews_d(D["season"]["end"])}. Weekdays {_ews_hm(wd["open"])}–{_ews_hm(wd["close"])}, '
                  f'Saturdays, Sundays and public holidays {_ews_hm(we["open"])}–{_ews_hm(we["close"])}'
                  + (f', last entry {_ews_hm(wd["last_entry"])}.' if wd.get('last_entry') else '.')))
    f = D['fees'][0] if D['fees'] else None
    ft = T.tr('fees', f['who'], '費用') if f else None
    if f and ft and ft.get('price_text'):
        q.append(('Do I need a ticket?', f'There\'s an entry contribution of {ft["price_text"]}'
                  + (f'; {ft["note"][0].lower() + ft["note"][1:]}' if f.get('note') and ft.get('note') else '.')))
    ak = _ews_get(D, 'access', '旭川')
    if ak:
        s, m, lb = _ews_en(T, 'access', ak, 'steps'), _ews_en(T, 'access', ak, 'mins'), _ews_en(T, 'access', ak, 'last_back')
        if s:
            q.append(('How do I get there from Asahikawa?', s + (f' The fare is {_ews_yen(ak["fare"])}, {m[0].lower() + m[1:]}.'
                                                                  if ak.get('fare') and m else '')))
        if ak.get('last_back') and lb:
            q.append(('How do I get back to Asahikawa after a weekday evening visit?', lb))
    sp = _ews_get(D, 'access', '札幌')
    sp_lb = _ews_en(T, 'access', sp, 'last_back')
    if sp and sp.get('last_back') and sp_lb:
        q.append(('Can I do it as a day trip from Sapporo?', sp_lb))
    if D['winter_tips']:
        t = (T.E.get('winter_tips') or {}).get(D['winter_tips'][0]['text'])
        if t:
            q.append(('What should I wear?', t))
    return q


# --- 千歲・支笏湖冰濤祭 ---
def _ews_sh_picks(D, T):
    out = []
    h0 = D['hours'][0] if D['hours'] else {}
    lt = _ews_re(r'點燈從 ([\d:]+) 開始', h0.get('note'))
    out.append(f'<b>Dates</b>: {_ews_d(D["season"]["start"])} to {_ews_d(D["season"]["end"])}'
               + ('' if h0.get('open') else '; opening hours for 2027 haven\'t been announced yet')
               + (f', lights on from {lt}' if lt else '') + '.')
    wd, we = _ews_fee(D, '平日'), _ews_fee(D, '週六日')
    kid = _ews_fee(D, '小學生')
    if wd and we:
        wn = (T.E.get('fees') or {}).get(we['who'], {}).get('note') if we.get('note') else None
        out.append(f'<b>Admission</b>: junior high school age and over, {_ews_yen(wd["price"])} on weekdays and {_ews_yen(we["price"])} '
                   'on weekends and holidays' + (', free for elementary school age and under' if kid and kid.get('price') == 0 else '')
                   + ' (the organiser hasn\'t published 2027 prices yet; the weekend and holiday price is what Hokkaido Chuo Bus\'s page says'
                   + (f'; {_ews_es(wn).rstrip(".")[0].lower() + _ews_es(wn).rstrip(".")[1:]}' if wn else '') + ').')
    ev = _ews_get(D, 'access', '札幌（北海道中央巴士定期觀光巴士，傍晚')
    if ev and ev.get('fare'):
        dep = _ews_re(r'([\d:]+) 札幌站北口發', ev.get('steps'))
        back = _ews_re(r'([\d:]+) 回到札幌站北口', ev.get('last_back'))
        out.append(f'<b>Easiest from Sapporo</b>: Hokkaido Chuo Bus\'s evening light-up sightseeing tour, {_ews_yen(ev["fare"])}'
                   + (f', leaving Sapporo at {dep} and getting back at {back}' if dep and back else '') + '; admission is extra.')
    tx = _ews_get(D, 'access', '新千歲機場')
    txm = _ews_en(T, 'access', tx, 'mins')
    if tx and tx.get('fare') and tx['from'] == '新千歲機場' and txm:
        out.append(f'<b>From New Chitose Airport</b>: about {_ews_yen(tx["fare"])} by taxi, {txm[0].lower() + txm[1:]}.')
    tip = next((t['text'] for t in D['winter_tips'] if '休息室' in t['text']), None)
    if tip:
        tt = T.bit(tip.split('；', 1)[1]) if '；' in tip else (T.E.get('winter_tips') or {}).get(tip)
        if tt:
            out.append('<b>No rest area or shops at the venue</b>: ' + _ews_es(tt))
    return out


def _ews_sh_faq(D, T):
    q = []
    h0 = D['hours'][0] if D['hours'] else {}
    ht = (T.E.get('hours') or {}).get(h0.get('period'), {}) if h0 else {}
    q.append(('When is the Lake Shikotsu Ice Festival 2027?', f'{_ews_d(D["season"]["start"])} to {_ews_d(D["season"]["end"])}.'
              + (' ' + ht['note'] if h0.get('note') and ht.get('note') else '')))
    wd, we = _ews_fee(D, '平日'), _ews_fee(D, '週六日')
    if wd and we:
        wn = (T.E.get('fees') or {}).get(we['who'], {}).get('note') if we.get('note') else None
        q.append(('How much is admission?', f'Junior high school age and over: {_ews_yen(wd["price"])} on weekdays, {_ews_yen(we["price"])} '
                  'on Saturdays, Sundays and public holidays; free for elementary school age and under. The organiser hasn\'t published '
                  '2027 prices yet; the weekend and holiday price is what Hokkaido Chuo Bus\'s page says.' + (' ' + wn if wn else '')))
    ev = _ews_get(D, 'access', '札幌（北海道中央巴士定期觀光巴士，傍晚')
    evs = _ews_en(T, 'access', ev, 'steps')
    if ev and evs:
        q.append(('How do I get there from Sapporo?', evs + (f' Adults {_ews_yen(ev["fare"])}; admission is extra.' if ev.get('fare') else '')))
    bl = _ews_get(D, 'access', '新千歲機場、千歲站（會期限定')
    bls, blf = _ews_en(T, 'access', bl, 'steps'), _ews_en(T, 'access', bl, 'fare_note')
    if bl and bls:
        q.append(('Is there a shuttle bus?', bls + (' ' + blf if blf else '')))
    tw = [(T.E.get('winter_tips') or {}).get(t['text']) for t in D['winter_tips'][:2]]
    if D['winter_tips'] and all(tw):
        q.append(('What should I watch out for?', ' '.join(tw)))
    return q


# --- 弘前城雪燈籠祭、橫手雪屋 ---
def _ews_th_hy(D):
    return (next((s for s in D['sites'] if '弘前' in s['name']), None),
            next((s for s in D['sites'] if '橫手' in s['name']), None))


def _ews_th_overlap(H, Y):
    a = max(H['season']['start'], Y['season']['start'])
    b = min(H['season']['end'], Y['season']['end'])
    return (a, b) if a <= b else None


def _ews_th_picks(D, T):
    H, Y = _ews_th_hy(D)
    TH, TY = T.site(H), T.site(Y)
    out = []
    ov = _ews_th_overlap(H, Y)
    out.append(f'<b>Hirosaki Castle Snow Lantern Festival</b> {_ews_d(H["season"]["start"])} to {_ews_d(H["season"]["end"])}; '
               f'<b>Yokote Kamakura</b> {_ews_d(Y["season"]["start"])} to {_ews_d(Y["season"]["end"])}'
               + (f'; both are on from {_ews_d(ov[0], False)} to {_ews_d(ov[1], False)}' if ov else '') + '.')
    lt = _ews_re(r'點燈 ([\d:]+)', H['hours'][0].get('note'))
    nl = _ews_re(r'全園約 (\d+) 座', next((h['what'] for h in H['highlights'] if h['name'] == '雪燈籠與雪像'), ''))
    nk = _ews_re(r'約 (\d+) 座迷你雪屋', next((h['what'] for h in H['highlights'] if '迷你雪屋' in h['name']), ''))
    hn = (H['fees'][0].get('note') or '') if H['fees'] else ''
    hp = [x for x in (('free entry' if H['fees'] and H['fees'][0].get('price') == 0 else ''),
                      (f'about {nl} snow lanterns and snow sculptures and about {nk} mini snow huts by the lotus pond' if nl and nk else ''),
                      (f'lit from {lt}' if lt else '')) if x]
    out.append('<b>Hirosaki</b>: ' + ', '.join(hp) + ('; the Hirosaki Castle keep is closed in winter' if '天守' in hn and '休館' in hn else '') + '.')
    ny = _ews_re(r'市內約有? ?(\d+) 座雪屋', next((h['what'] for h in Y['highlights'] if h['name'].startswith('雪屋（')), ''))
    yh = Y['hours'][0]
    out.append(f'<b>Yokote</b>: just two evenings, {_ews_hm(yh["open"])}–{_ews_hm(yh["close"])}'
               + (f', with about {ny} snow huts around the city' if ny else '')
               + ', where children invite you in for amazake (a sweet rice drink); the official site doesn\'t say whether visiting costs anything.')
    th, ty = _ews_get(H, 'access', '東京'), _ews_get(Y, 'access', '東京')
    if th and ty and th.get('fare') and ty.get('fare'):
        out.append(f'<b>From Tokyo</b>: Shinkansen then JR, {_ews_yen(th["fare"])} to Hirosaki and {_ews_yen(ty["fare"])} to Yokote '
                   '(the January reference prices shown on JR East\'s eki-net; February may differ).')
    jp = next((p for p in H['passes'] if p.get('price')), None)
    jn = _ews_en(TH, 'passes', jp, 'name')
    if jp and jn:
        w = T.bit((jp.get('who') or '').split('；')[0])
        nd = _ews_re(r'連續 (\d+) 天：大人', jp.get('price_text'))
        out.append(f'<b>The {_ews_es(jn)}</b> is {_ews_yen(jp["price"])}' + (f' for {nd} consecutive days' if nd else '') + ' and covers the Tohoku and Akita Shinkansen'
                   + (f'; {_ews_es(w)}' if w else '') + '.')
    return out


def _ews_th_faq(D, T):
    H, Y = _ews_th_hy(D)
    TH, TY = T.site(H), T.site(Y)
    q = []
    hf = H['fees'][0] if H['fees'] else None
    hft = TH.tr('fees', hf['who'], '費用') if hf else None
    if hf and hft and hft.get('price_text'):
        q.append(('Is there an admission fee for the Hirosaki Castle Snow Lantern Festival?',
                  f'{hft["price_text"]}.' + (f' {hft["note"]}' if hf.get('note') and hft.get('note') else '')))
    hrs = []
    for h in H['hours']:
        t = (TH.E.get('hours') or {}).get(h['period'])
        if not (t and (t.get('note') or not h.get('note'))):
            hrs = None
            break
        hrs.append(f'{t["period"]}: {_ews_hm(h["open"])}–{_ews_hm(h["close"])}' + (f', {t["note"][0].lower() + t["note"][1:].rstrip(".")}' if t.get('note') else ''))
    if hrs:
        q.append(('What time are the lanterns lit at Hirosaki?', '; '.join(hrs) + '.'))
    yk = next((h for h in Y['highlights'] if h['name'].startswith('雪屋（')), None)
    ykw = _ews_en(TY, 'highlights', yk, 'what')
    if yk and ykw:
        q.append(('What is Yokote Kamakura, and can I go inside?',
                  ykw + ' The official site doesn\'t say whether visiting or the amazake costs anything.'))
    ys = TY.E.get('season')
    if ys:
        q.append(('When is Yokote Kamakura 2027?', ys))
    ov = _ews_th_overlap(H, Y)
    if ov:
        q.append(('Can I see Hirosaki and Yokote on the same trip?',
                  f'Both festivals are on from {_ews_d(ov[0])} to {_ews_d(ov[1])}. Hirosaki is in Aomori Prefecture and Yokote in Akita '
                  'Prefecture; check JR timetables separately for getting between them.'))
    th, ty = _ews_get(H, 'access', '東京'), _ews_get(Y, 'access', '東京')
    ths, thm = _ews_en(TH, 'access', th, 'steps'), _ews_en(TH, 'access', th, 'mins')
    tys, tym = _ews_en(TY, 'access', ty, 'steps'), _ews_en(TY, 'access', ty, 'mins')
    if th and ty and ths and thm and tys and tym:
        q.append(('How do I get there from Tokyo?',
                  f'Hirosaki: {ths} {_ews_yen(th["fare"])}, {thm[0].lower() + thm[1:]}. '
                  f'Yokote: {tys} {_ews_yen(ty["fare"])}, {tym[0].lower() + tym[1:]}.'))
    jp = next((p for p in H['passes'] if p.get('price')), None)
    jn, jw = _ews_en(TH, 'passes', jp, 'name'), _ews_en(TH, 'passes', jp, 'who')
    if jp and jn and jw:
        q.append((f'Who can buy the {jn}?', jw))
    return q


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
    ('drift-icebreaker.json', 'en_pages/data/drift-icebreaker-en.json', '流冰破冰船', {
        'zh': '/japan-drift-ice-icebreaker/',
        'site_short': ['Aurora, Abashiri', 'Garinko Go, Mombetsu'], 'hr_last': False, 'hr_label': 'First to last sailing',
        'title': 'Hokkaido Drift Ice Icebreakers 2027: the Aurora in Abashiri and the Garinko Go in Mombetsu, Season Dates, Sailings, Fares, Booking and Getting There',
        'h1': 'Drift ice icebreakers 2027: the Aurora in Abashiri or the Garinko Go in Mombetsu',
        'by': 'from the official sites of the Aurora and the Garinko Go, JR Hokkaido and the Japan Meteorological Agency',
        'past': 'The 2027 winter season is over; below is this season\'s information, to be updated once the next season is announced.',
        'pre': 'Winter sailings start on {start}, {days} days from now.',
        'in_season': 'Winter sailings now, until {end}.',
        'lede': lambda D: ('Two sightseeing icebreakers sail the Sea of Okhotsk coast in winter: the Aurora in Abashiri crushes the drift ice '
                           'under its own weight, and the Garinko Go in Mombetsu breaks it with screws on its bow. Drift ice is a natural '
                           'phenomenon; when it arrives varies a lot from year to year, and seeing it isn\'t guaranteed.'),
        'see_h': 'What you see from the ship',
        'see_also': [('/japan-ryuhyo-monogatari/', 'the Ryuhyo Monogatari drift ice train along the Abashiri coast'),
                     ('/japan-sounkyo-ice-fall-festival/', 'Sounkyo Ice Fall Festival'),
                     ('/japan-tomamu-ice-village/', 'Ice Village at TOMAMU'),
                     ('/sapporo/snow-festival/', 'Sapporo Snow Festival')],
        'more_lab': 'More of Hokkaido in winter',
        'events': [None, None],
        'picks': _ews_ib_picks, 'faq': _ews_ib_faq, 'extra': _ews_ib_ext,
        'desc': lambda D: ('Aurora in Abashiri ' + ', Garinko Go in Mombetsu '.join(
            f'{_ews_d(s["season"]["start"], False)} to {_ews_d(s["season"]["end"], False)}' for s in D['sites'])
            + ': winter sailings, adult fares, whether to book, whether they sail without drift ice, getting there from Sapporo, '
              'and when drift ice usually arrives.'),
    }),
    ('sounkyo-icefall.json', 'en_pages/data/sounkyo-icefall-en.json', '層雲峽冰瀑祭', {
        'zh': '/japan-sounkyo-ice-fall-festival/',
        'title': 'Sounkyo Onsen Ice Fall Festival 2027: Dates, Hours, Entry Contribution, Getting There from Asahikawa and Sapporo, and Getting Back on Weekday Evenings',
        'h1': 'Sounkyo Onsen Ice Fall Festival 2027: dates, opening hours and how to get back to Asahikawa after a weekday evening',
        'by': 'from the official sites of the Sounkyo Tourism Association, Dohoku Bus and JR Hokkaido',
        'past': 'This year\'s Ice Fall Festival is over; below is this season\'s information, to be updated once the next festival is announced.',
        'pre': 'The festival starts on {start}, {days} days from now.',
        'in_season': 'On now, until {end}.',
        'lede': lambda D: ('Every winter at Sounkyo Onsen, at the foot of the Daisetsuzan mountains, a festival venue is built from ice pillars '
                           'and ice walls and lit in colour at night. The venue is next to the hot spring town and only opens in the late '
                           'afternoon on weekdays, and the direct bus back to Asahikawa stops early, so plan your way back or stay the night.'),
        'see_h': 'What\'s at the venue',
        'see_also': [('/japan-shikotsu-ice-festival/', 'Lake Shikotsu Ice Festival'),
                     ('/japan-drift-ice-icebreaker/', 'drift ice icebreakers'),
                     ('/japan-tomamu-ice-village/', 'Ice Village at TOMAMU'),
                     ('/sapporo/sapporo-to-asahikawa/', 'Sapporo to Asahikawa')],
        'more_lab': 'More of Hokkaido in winter',
        'event': 'Sounkyo Onsen Ice Fall Festival 2027', 'locality': 'Kamikawa, Kamikawa District', 'region': 'Hokkaido',
        'picks': _ews_sk_picks, 'faq': _ews_sk_faq,
        'desc': lambda D: (f'Sounkyo Onsen Ice Fall Festival 2027, {_ews_d(D["season"]["start"], False)} to {_ews_d(D["season"]["end"], False)}: '
                           'weekday and weekend hours, the entry contribution, the Dohoku Bus from Asahikawa, a day trip from Sapporo, '
                           'and how to get back to Asahikawa after a weekday evening.'),
    }),
    ('shikotsu-icefest.json', 'en_pages/data/shikotsu-icefest-en.json', '支笏湖冰濤祭', {
        'zh': '/japan-shikotsu-ice-festival/',
        'hr_last': False,
        'title': 'Chitose-Lake Shikotsu Ice Festival 2027: Dates, Admission, Light-up Times and Getting There from Sapporo and New Chitose Airport',
        'h1': 'Lake Shikotsu Ice Festival 2027: dates, admission and getting there from Sapporo and New Chitose Airport',
        'by': 'from the Hokkaido Tourism Organization, the Sapporo tourism association and Hokkaido Chuo Bus',
        'past': 'The 2027 Ice Festival is over; below is this season\'s information, to be updated once the next festival is announced.',
        'pre': 'The festival starts on {start}, {days} days from now.',
        'in_season': 'On now, until {end}.',
        'lede': lambda D: ('At the Lake Shikotsu Ice Festival, lake water is sprayed onto frames and freezes into ice sculptures large and small, '
                           'showing the blue of the lake by day and lit up at night. The venue is at Lake Shikotsu Onsen, not far from New '
                           'Chitose Airport, but there\'s no railway, so you go by bus, taxi or car.'),
        'see_h': 'What\'s at the venue',
        'see_also': [('/japan-sounkyo-ice-fall-festival/', 'Sounkyo Ice Fall Festival'),
                     ('/sapporo/snow-festival/', 'Sapporo Snow Festival'),
                     ('/sapporo/otaru-snow-light-path/', 'Otaru Snow Light Path'),
                     ('/sapporo/new-chitose-airport-to-city/', 'New Chitose Airport to Sapporo')],
        'more_lab': 'More of Hokkaido in winter',
        'event': 'Chitose-Lake Shikotsu Ice Festival 2027', 'locality': 'Chitose', 'region': 'Hokkaido',
        'picks': _ews_sh_picks, 'faq': _ews_sh_faq,
        'desc': lambda D: (f'Chitose-Lake Shikotsu Ice Festival 2027, {_ews_d(D["season"]["start"], False)} to {_ews_d(D["season"]["end"], False)}: '
                           'weekday and weekend admission, light-up times, the sightseeing bus from Sapporo, a taxi from New Chitose '
                           'Airport, and what to know before you go.'),
    }),
    ('tohoku-snow.json', 'en_pages/data/tohoku-snow-en.json', '弘前雪燈籠祭、橫手雪屋', {
        'zh': '/japan-hirosaki-yokote-snow-festival/',
        'site_short': ['Hirosaki Snow Lantern Festival', 'Yokote Kamakura'], 'hr_last': False,
        'title': 'Hirosaki Castle Snow Lantern Festival and Yokote Kamakura 2027: Dates, Light-up Times, Admission and Getting There from Tokyo',
        'h1': 'Hirosaki Castle Snow Lantern Festival and Yokote Kamakura 2027: dates, light-up times and getting there from Tokyo',
        'by': 'from the Hirosaki Convention and Visitors Association, Yokote City and JR East',
        'past': 'Both 2027 snow festivals are over; below is this season\'s information, to be updated once the next festivals are announced.',
        'pre': 'Starts on {start}, {days} days from now.',
        'in_season': 'On now, until {end}.',
        'lede': lambda D: ('Tohoku has two snow festivals in mid-February: the Snow Lantern Festival at Hirosaki Castle in Aomori Prefecture, '
                           'and the kamakura snow huts of Yokote in Akita Prefecture. Hirosaki fills the castle park with snow lanterns; '
                           'Yokote\'s lasts just two evenings, when children in the snow huts offer passers-by amazake (a sweet rice drink).'),
        'see_h': 'What to see',
        'see_also': [('/japan-zao-juhyo/', 'the Zao snow monsters'),
                     ('/japan-ginzan-onsen/', 'Ginzan Onsen'),
                     ('/japan-jr-pass/', 'reserving seats with a JR Pass')],
        'more_lab': 'More of Tohoku in winter',
        'events': [('Hirosaki Castle Snow Lantern Festival 2027', 'Hirosaki', 'Aomori'),
                   ('Yokote Snow Festival Kamakura 2027', 'Yokote', 'Akita')],
        'picks': _ews_th_picks, 'faq': _ews_th_faq,
        'desc': lambda D: ('Hirosaki Castle Snow Lantern Festival ' + ', Yokote Kamakura '.join(
            f'{_ews_d(s["season"]["start"], False)} to {_ews_d(s["season"]["end"], False)}' for s in D['sites'])
            + ': light-up times, whether it costs anything, what a kamakura is, the Shinkansen from Tokyo and the JR EAST PASS.'),
    }),
]
for _ews_jf, _ews_ef, _ews_lab, _ews_cfg in _EWS_PAGES:
    _ews_D, _ews_E = _ews_load(_ews_jf, _ews_ef, _ews_lab)
    if _ews_D is not None:
        _ews_page(_ews_D, _ews_E, _EwsT(_ews_D, _ews_E, _ews_lab), _ews_cfg)
