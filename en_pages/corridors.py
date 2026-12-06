# page: /tokyo/tokyo-to-kawaguchiko/ | Tokyo to Kawaguchiko: Fuji Excursion or highway bus | Trains and getting around
# page: /tokyo/tokyo-to-nikko/ | Tokyo to Nikko: SPACIA X, Kegon or JR | Trains and getting around
# page: /osaka/osaka-to-kyoto/ | Osaka to Kyoto: JR, Hankyu, Keihan or Shinkansen | Trains and getting around
# page: /osaka/kyoto-osaka-to-nara/ | Kyoto and Osaka to Nara: Kintetsu or JR | Trains and getting around
# page: /tokyo/tokyo-to-karuizawa/ | Tokyo to Karuizawa: Shinkansen or highway bus | Trains and getting around
# page: /tokyo/tokyo-to-kamakura/ | Tokyo to Kamakura and Enoshima: JR, Odakyu or Enoden | Trains and getting around
# page: /sapporo/sapporo-to-asahikawa/ | Sapporo to Asahikawa and Asahiyama Zoo: JR or highway bus | Trains and getting around
# page: /fukuoka/fukuoka-to-dazaifu/ | Fukuoka to Dazaifu: Nishitetsu train or Tabito bus | Trains and getting around
# page: /fukuoka/fukuoka-to-yufuin/ | Fukuoka to Yufuin: Yufuin no Mori, Yufu or highway bus | Trains and getting around
# page: /nagoya/nagoya-to-takayama/ | Nagoya to Takayama: Limited Express Hida or highway bus | Trains and getting around
# page: /sapporo/sapporo-to-otaru/ | Sapporo to Otaru: JR or highway bus | Trains and getting around
# page: /hiroshima/hiroshima-to-miyajima/ | Hiroshima to Miyajima: JR and ferry, Hiroden or direct boat | Trains and getting around
# page: /osaka/osaka-to-kobe/ | Osaka to Kobe: JR, Hankyu, Hanshin or Shinkansen | Trains and getting around
# page: /kyoto/kyoto-to-arashiyama/ | Kyoto to Arashiyama: JR, Hankyu, Randen or city bus | Trains and getting around
# 城市之間怎麼去十四頁的英文版。資料同 corridors.json：車資、時間、首末班、優惠票價格、upcoming 日期都直接讀 json，
# 結論句與 FAQ 裡的數字也當場拿（算法照 gen.py「城市之間怎麼去」區段的 _cr_page）；中文頁結論句寫死的數字
# （巴士每天幾班、網路價、特急券差價、到站時間、江之電車程車資、綠色車廂價、動物園巴士與太宰府巴士段票價、散策きっぷ差價、uシート加價、宮島訪問稅、直通班數等）這裡改從 json 的文字欄位用正規式抓，抓不到那一句就不放。
# 顯示的文字在 en_pages/data/corridors-en.json：corridors 底下 options 以 key、routes 以「from|opt|dest_station_en」、
# discounts 以中文 name；首末班站名、時間補充、首末班補充、unverified、upcoming 以中文原文、conflicts 以中文 what 對應。
# 少一項就印「英文版待更新」、那一項英文頁先不放（不會印出中文）。
# corridors-en.json 的 _of 是翻譯當時 corridors.json（不含 _ 開頭與 checked）的雜湊：中文改了建置會印「英文版待更新」，
# 對照改完英文後把 _of 換成建置印出的新雜湊。中文頁寫死在 gen.py 的結論句、FAQ 照意思寫在這個檔，改中文那段要記得一起改。
# 英文頁拿掉的：「拿台灣護照」的說法（改照 who 原文寫資格）、城市麵包屑、中文站的河口湖住宿連結；只寫 ¥，沒有 Klook／平台商品。
# 全部全域變數用 _ecr_ 開頭，json 一律重新從檔案讀（不靠中文區段留下的 CRD 與 _cr_ 函式）。
if os.path.exists('corridors.json') and os.path.exists('en_pages/data/corridors-en.json'):
    _ecr_D = json.load(open('corridors.json', encoding='utf-8'))
    _ecr_E = json.load(open('en_pages/data/corridors-en.json', encoding='utf-8'))
    _ecr_src = {k: v for k, v in _ecr_D.items() if not k.startswith('_') and k != 'checked'}
    _ecr_h = hashlib.sha1(json.dumps(_ecr_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ecr_h != _ecr_E.get('_of'):
        _en_todo.append(f'城市之間：corridors.json 改過（新雜湊 {_ecr_h}），對照 en_pages/data/corridors-en.json 更新英文後改 _of')

    _ecr_es = html.escape
    _ecr_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date().isoformat()
    _ecr_chk = _ecr_D['checked']
    _ecr_chk_txt = f'{_EN_MON[int(_ecr_chk[5:7]) - 1]} {int(_ecr_chk[8:10])}, {_ecr_chk[:4]}'
    _ECR = {c['id']: c for c in _ecr_D['corridors']}

    def _ecr_ny_resv():
        # Hida all-reserved New Year period, read from the seat field; dropped after its end date
        o = next((o for o in _ECR['nagoya-takayama']['options'] if o['key'] == 'hida'), {})
        m = re.search(r'～(\d{4})/(\d+)/(\d+) 全車對號座', o.get('seat') or '')
        return bool(m) and _ecr_today <= f'{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}'
    _ECR_ICON = {'train': '🚆', 'bus': '🚌', 'car': '🚗', 'ferry': '⛴️'}
    _ECR_IC = {'yes': 'Yes', 'no': 'No', 'partial': 'Partly', 'unknown': 'Not stated by the operator'}
    _ecr_cjk = re.compile(r'[぀-ヿ㐀-鿿！-～]')

    def _ecr_tr(d, key, what):
        t = (d or {}).get(key)
        if not t:
            _en_todo.append(f'城市之間：{what}「{key}」沒有英文，英文頁先不放')
        return t

    def _ecr_yen(n):
        return f'¥{n:,}'

    def _ecr_hm(t):
        return re.sub(r'^0(\d):', r'\1:', t) if t else t

    def _ecr_re(pat, s, g=1):
        m = re.search(pat, s or '')
        return m.group(g) if m else None

    def _ecr_n(pat, s):
        # 抓數字（去掉千分位），抓不到回 None
        v = _ecr_re(pat, s)
        return int(v.replace(',', '')) if v else None

    def _ecr_min(r):
        n = re.search(r'\d+', str(r.get('mins') or ''))
        return int(n.group()) if n else None

    def _ecr_mins(r):
        # 算法同中文頁 _cr_mins：約、最短／最快、範圍
        m = r.get('mins')
        if m is None:
            return 'not yet confirmed'
        k = r.get('mins_kind') or ''
        s = str(m).replace('約 ', '約').replace('～', '–')
        if s.startswith('約'):
            return f'about {s[1:]} min'
        if '最短' in k or '最快' in k:
            return f'fastest {s} min'
        if k.startswith('官方寫約'):
            return f'about {s} min'
        return f'{s} min'

    def _ecr_mk(r):
        # mins_kind 括號裡的補充，日期、時段拿掉；同中文頁 _cr_mk
        m = re.search(r'（(.*)）', r.get('mins_kind') or '')
        if not m:
            return ''
        s = re.sub(r'\d{4}-\d{2}-\d{2}( \d+ 時台)?[，、；]?', '', m.group(1)).strip('，、； ')
        return (_ecr_tr(_ecr_E['mk'], s, '時間補充') or '') if s else ''

    def _ecr_fare(r):
        return _ecr_yen(r['fare']) if r and r.get('fare') is not None else 'not yet confirmed'

    def _ecr_ud(d):
        return f'{_EN_MON[int(d[5:7]) - 1]} {int(d[8:])}, {d[:4]}'

    def _ecr_add(t, m):
        # 「9:34」加 m 分鐘
        if not t or m is None:
            return None
        h, mm = map(int, t.split(':'))
        x = h * 60 + mm + m
        return f'{x // 60 % 24}:{x % 60:02d}'

    def _ecr_cap(s):
        return s[:1].upper() + s[1:]

    def _ecr_page(P):
        zu = P['url']
        cs = [_ECR[i] for i in P['corridors']]
        CE = _ecr_E['corridors']
        opts, ocid = {}, {}
        for c in cs:
            for o in c['options']:
                if o['key'] not in opts:
                    opts[o['key']] = o
                    ocid[o['key']] = c['id']

        def OT(k):
            return (CE.get(ocid.get(k), {}).get('options') or {}).get(k) or {}

        for k in opts:
            _ecr_tr(CE.get(ocid[k], {}).get('options'), k, f'{ocid[k]} 交通方式')

        def oname(k):
            return OT(k).get('name') or opts.get(k, {}).get('en') or k

        def oshort(k):
            return OT(k).get('short') or oname(k)

        def R(cid, opt, frm=None, to=None):
            return next((r for r in _ECR[cid]['routes'] if r['opt'] == opt and (frm is None or r['from'] == frm)
                         and (to is None or r['to'] == to)), None)

        def fare(cid, opt, frm=None, to=None):
            return _ecr_fare(R(cid, opt, frm, to))

        def mins(cid, opt, frm=None, to=None):
            r = R(cid, opt, frm, to)
            return _ecr_mins(r) if r else 'not yet confirmed'

        def FL(cid, opt, frm_kw, day='平日'):
            return next((x for x in _ECR[cid]['first_last'] if x['opt'] == opt and frm_kw in x['from_station']
                         and x['day'] in (day, '每天')), None)

        def disc(cid, kw):
            return next((x for x in _ECR[cid]['discounts'] if kw in x['name']), None)

        def O(cid, k):
            return next((o for o in _ECR[cid]['options'] if o['key'] == k), {})

        def RT(cid, r):
            return (CE.get(cid, {}).get('routes') or {}).get(f'{r["from"]}|{r["opt"]}|{r["dest_station_en"]}')

        def dest(cid, r):
            return (RT(cid, r) or {}).get('to') or r.get('dest_station_en') or ''

        ctx = dict(R=R, fare=fare, mins=mins, FL=FL, disc=disc, O=O, oname=oname, oshort=oshort)

        def _grp(i, label, cid, keys):
            rs = [r for r in _ECR[cid]['routes'] if r['from'] in keys]
            if not rs:
                return ''
            # 最便宜、最快只在主要目的地之間比，而且要有兩種以上的方式；同中文頁
            main = [r for r in rs if not P.get('main_to') or r['to'] in P['main_to']]
            priced = [r for r in main if r.get('fare') is not None]
            timed = [r for r in main if _ecr_min(r) is not None]
            sm = []
            ch = min(priced, key=lambda r: r['fare']) if len({r['opt'] for r in priced}) > 1 else None
            fa = min(timed, key=_ecr_min) if len({r['opt'] for r in timed}) > 1 else None
            # 兩種方式同價或同時間就不說誰最便宜、最快（同中文頁）
            if ch and any(r['opt'] != ch['opt'] and r['fare'] == ch['fare'] for r in priced):
                ch = None
            if fa and any(r['opt'] != fa['opt'] and _ecr_min(r) == _ecr_min(fa) for r in timed):
                fa = None
            bus_note = ('; bus times are timetable times and traffic can make them longer'
                        if fa and opts.get(fa['opt'], {}).get('kind') == 'bus' else '')
            if ch and fa and ch is fa:
                sm.append(f'Cheapest and fastest: {_ecr_es(oshort(ch["opt"]))} ({_ecr_yen(ch["fare"])}, {_ecr_mins(ch)}{bus_note})')
            else:
                if ch:
                    sm.append(f'Cheapest: {_ecr_es(oshort(ch["opt"]))} ({_ecr_yen(ch["fare"])}, to {_ecr_es(dest(cid, ch))})')
                if fa:
                    sm.append(f'Fastest: {_ecr_es(oshort(fa["opt"]))} ({_ecr_mins(fa)}, to {_ecr_es(dest(cid, fa))}{bus_note})')
            rows = ''
            for r in sorted(rs, key=lambda r: (r.get('fare') is None, r.get('fare') or 0)):
                o = opts.get(r['opt'], {})
                t = _ecr_tr(CE.get(cid, {}).get('routes'), f'{r["from"]}|{r["opt"]}|{r["dest_station_en"]}', f'{cid} 路線') or {}
                sub = _ecr_es(t.get('from') or r.get('from_station_en') or '') + ' → ' + _ecr_es(t.get('to') or r.get('dest_station_en') or '')
                fn = r.get('fare_note') or ''
                if fn in ('只需車資', '只付運賃，不用特急券'):
                    fn = 'No limited express ticket needed'
                elif fn == '同上':
                    fn = ''
                elif fn:
                    if not t.get('fn'):
                        _en_todo.append(f'城市之間：{cid} 路線「{r["from"]}|{r["opt"]}|{r["dest_station_en"]}」的 fare_note 沒有英文')
                    fn = t.get('fn') or ''
                tn = r.get('transfer_note') or ''
                if tn and tn != '不用換車':
                    if not t.get('tn'):
                        _en_todo.append(f'城市之間：{cid} 路線「{r["from"]}|{r["opt"]}|{r["dest_station_en"]}」的 transfer_note 沒有英文')
                    tn = t.get('tn') or ''
                else:
                    tn = ''
                ic = (f'<small>IC {_ecr_yen(r["fare_ic"])}</small>'
                      if r.get('fare') and r.get('fare_ic') and r['fare_ic'] != r['fare'] else '')
                tr = r.get('transfers')
                trs = 'Not yet confirmed' if tr is None else ('Direct' if not tr else f'{tr} change' + ('s' if tr > 1 else ''))
                mk = _ecr_mk(r)
                fa_ = f'<b>{_ecr_yen(r["fare"])}</b>' if r.get('fare') is not None else 'Not yet confirmed'
                rows += (f'<div class="apr"><div class="apm">{_ECR_ICON.get(o.get("kind"), "")} <b>{_ecr_es(oname(r["opt"]))}</b>'
                         f'<small>{sub}</small>' + (f'<small>{_ecr_es(fn)}</small>' if fn else '') + '</div>'
                         f'<div class="apv" data-l="Fare">{fa_}{ic}</div>'
                         f'<div class="apv" data-l="Time">{_ecr_cap(_ecr_mins(r))}' + (f'<small>{_ecr_es(mk)}</small>' if mk else '') + '</div>'
                         f'<div class="apv" data-l="Changes">{trs}' + (f'<small>{_ecr_es(tn)}</small>' if tn else '') + '</div></div>')
            return (f'<h3 id="g-{i}">{_ecr_es(label)}</h3>'
                    + (f'<p class="apsm">{"; ".join(sm)}</p>' if sm else '')
                    + f'<div class="aprs">{rows}</div>')

        def st(s):
            return _ecr_tr(_ecr_E['stations'], s, '首末班站名') or ''

        def fln(s):
            return _ecr_tr(_ecr_E['fl_notes'], s, '首末班補充') or ''

        def _fl_sec(c):
            byk = {}
            for x in c['first_last']:
                byk.setdefault((x['opt'], x['from_station'], x['to_station']), []).append(x)
            rows = ''
            for (opt, f, t), xs in byk.items():
                wd = next((x for x in xs if x['day'] in ('平日', '每天')), None)
                we = next((x for x in xs if x['day'] == '土休日'), None)

                def cell(x):
                    if not x:
                        return 'Not listed'
                    a, b = _ecr_hm(x.get('first')), _ecr_hm(x.get('last'))
                    if a and b and a == b:
                        return a
                    return f'First {a or "not yet confirmed"}<br>Last {b or "not yet confirmed"}'
                same = wd and we and cell(wd) == cell(we)
                nw = (wd or {}).get('last_note') or ''
                ne = (we or {}).get('last_note') or ''
                if nw and ne and nw != ne and wd['day'] != '每天':
                    notes = [x for x in (('Weekdays: ' + fln(nw)) if fln(nw) else '',
                                         ('Weekends and holidays: ' + fln(ne)) if fln(ne) else '') if x]
                else:
                    notes = [fln(n) for n in (nw or ne,) if n and fln(n)]
                o = opts.get(opt, {})
                every = wd and wd['day'] == '每天'
                rows += (f'<div class="apr flr"><div class="apm">{_ECR_ICON.get(o.get("kind"), "")} <b>{_ecr_es(oname(opt))}</b>'
                         f'<small>{_ecr_es(st(f))} → {_ecr_es(st(t))}</small>'
                         + ''.join(f'<small>{_ecr_es(n)}</small>' for n in notes) + '</div>'
                         + (f'<div class="apv fl2" data-l="{"Every day" if every else "Weekdays, weekends and holidays"}">{cell(wd)}</div>'
                            if same or every else
                            f'<div class="apv" data-l="Weekdays">{cell(wd)}</div><div class="apv" data-l="Weekends and holidays">{cell(we)}</div>')
                         + '</div>')
            return rows

        def _opt_card(o):
            t = OT(o['key'])
            rows = []
            for lab, f in (('Seats', 'seat'), ('Frequency', 'freq'), ('IC cards', None), ('Booking', 'reserve'), ('Where to buy', 'buy')):
                if f is None:
                    if o.get('kind') == 'car':
                        continue
                    if o.get('ic_note') and not t.get('ic_note'):
                        _en_todo.append(f'城市之間：{o["key"]} 的 ic_note 沒有英文')
                    rows.append((lab, (_ECR_IC.get(o.get('ic_ok')) or 'Not stated by the operator')
                                 + (': ' + t['ic_note'] if o.get('ic_note') and t.get('ic_note') else '')))
                elif o.get(f):
                    if t.get(f):
                        rows.append((lab, t[f]))
                    else:
                        _en_todo.append(f'城市之間：{o["key"]} 的 {f} 沒有英文')
            if o.get('notes') and not t.get('notes'):
                _en_todo.append(f'城市之間：{o["key"]} 的 notes 沒有英文')
            return (f'<div class="memo"><b class="mt">{_ECR_ICON.get(o.get("kind"), "")} {_ecr_es(oname(o["key"]))}</b><dl>'
                    + ''.join(f'<dt>{k}</dt><dd>{_ecr_es(v)}</dd>' for k, v in rows)
                    + '</dl>' + (f'<p class="wnn">{_ecr_es(t["notes"])}</p>' if o.get('notes') and t.get('notes') else '')
                    + (f'<p class="lk"><a href="{_ecr_es(o["src"])}" target="_blank" rel="nofollow noopener">Official site</a></p>' if o.get('src') else '')
                    + '</div>')

        def _disc_card(cid, x):
            t = _ecr_tr(CE.get(cid, {}).get('discounts'), x['name'], f'{cid} 優惠票')
            if not t:
                return ''
            if x.get('price_text'):
                price = t.get('price_text') or ''
                if not price:
                    _en_todo.append(f'城市之間：優惠票「{x["name"]}」的 price_text 沒有英文')
            elif x.get('price'):
                price = _ecr_yen(x['price'])
            else:
                price = 'Not stated by the operator'
            for f in ('who', 'valid', 'where', 'note'):
                if x.get(f) and not t.get(f):
                    _en_todo.append(f'城市之間：優惠票「{x["name"]}」的 {f} 沒有英文')
            rows = [('Price', price), ('Who can buy', t.get('who')), ('What you get', t.get('valid')), ('Where to buy', t.get('where'))]
            return (f'<div class="memo"><b class="mt">{_ecr_es(t.get("name") or x.get("en") or x["name"])}</b><dl>'
                    + ''.join(f'<dt>{k}</dt><dd>{_ecr_es(v)}</dd>' for k, v in rows if v)
                    + '</dl>' + (f'<p class="wnn">{_ecr_es(t["note"])}</p>' if x.get('note') and t.get('note') else '')
                    + f'<p class="lk"><a href="{_ecr_es(x["src"])}" target="_blank" rel="nofollow noopener">Official site</a></p></div>')

        # 接下來會變的：篩法同中文頁（on／until 過了就收；from 一直留著，到期提醒由中文頁印）
        ups = []
        for c in cs:
            for u in c.get('upcoming') or []:
                d, k = u['date'], u.get('kind', 'from')
                if k in ('on', 'until') and d < _ecr_today:
                    continue
                ups.append(u)
        ups.sort(key=lambda u: u['date'])
        nxt = ''
        for u in ups:
            w = _ecr_tr(_ecr_E['upcoming'], u['what'], '接下來會變的')
            if w:
                d, k = _ecr_ud(u['date']), u.get('kind', 'from')
                lab = {'on': f'On {d}', 'until': f'Until {d}', 'from': f'From {d}'}[k]
                nxt += f'<li><b>{lab}</b>: {_ecr_es(w)}.</li>'

        # 同一頁重複的優惠票只留第一張（同中文頁，以中文 name 判斷）
        discs, seen = [], set()
        for c in cs:
            for x in c['discounts']:
                if x['name'] not in seen:
                    seen.add(x['name'])
                    discs.append((c['id'], x))
        discs = [(cid, x) for cid, x in discs if not x.get('until') or x['until'] >= _ecr_today]  # 期間限定票過了停售日就不列（同中文頁）
        dhtml = ''.join(_disc_card(cid, x) for cid, x in discs)

        picks = [p for p in P['picks'](ctx) if p]
        faq = [(q, a_) for q, a_ in P['faq'](ctx) if a_]
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                         'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a_}}
                                        for q, a_ in faq]}, ensure_ascii=False)
        dest_html = ''.join(_grp(i, g[1], g[0], g[2]) for i, g in enumerate(P['groups']))
        links = ''.join(f'<a href="#g-{i}">{_ecr_es(g[1])}</a>' for i, g in enumerate(P['groups']))
        conf = ''
        for c in cs:
            for x in c.get('conflicts') or []:
                t = _ecr_tr(_ecr_E['conflicts'], x['what'], '官方寫法不一致')
                if t:
                    conf += f'<li><b>{_ecr_es(t["what"])}</b>: {_ecr_es(t["text"])}</li>'
        unv = []
        for c in cs:
            for u in c.get('unverified') or []:
                if u not in unv:
                    unv.append(u)
        unv = ''.join(f'<li>{_ecr_es(t)}</li>' for t in (_ecr_tr(_ecr_E['unverified'], u, '還沒確認') for u in unv) if t)
        srcs = []
        for k, o in opts.items():
            if o.get('src') and o['src'] not in [s for _, s in srcs]:
                srcs.append((oname(k), o['src']))
        extra = P['extra'](ctx) if P.get('extra') else ''
        fl_html = ''.join((f'<h3>{_ecr_es(c["from_en"])} ↔ {_ecr_es(c["to_en"])}</h3>' if len(cs) > 1 else '')
                          + f'<div class="aprs">{_fl_sec(c)}</div>' for c in cs)
        see = P['see_also']()
        body = (
            f'<h1>{_ecr_es(P["h1"])}</h1>'
            f'<p class="by">Updated {_ecr_chk} · from each operator\'s official site and timetables</p>'
            f'<p class="ap">{_ecr_es(P["lede"](ctx))}</p>'
            '<div class="pick"><b>The short answer</b><ul>' + ''.join(f'<li>{p}</li>' for p in picks) + '</ul></div>'
            '<nav class="atoc"><b>On this page</b><ol>'
            '<li><a href="#dest">By starting point</a></li><li><a href="#firstlast">First and last trains</a></li>'
            '<li><a href="#opts">Each way to travel</a></li>'
            + (f'<li><a href="#extra">{_ecr_es(P["extra_title"])}</a></li>' if extra else '')
            + ('<li><a href="#disc">Discount tickets</a></li>' if dhtml else '')
            + ('<li><a href="#next">Coming changes</a></li>' if nxt else '')
            + '<li><a href="#faq">FAQ</a></li></ol></nav>'
            '<h2 id="dest">By starting point: fare, time and changes</h2>'
            '<p class="ap">Fares are one-way adult fares, including any limited express ticket or paid seat; the small print '
            'underneath breaks them down. Times are from the official sites or worked out from the official timetables, and a '
            'range covers the difference between departures.</p>'
            + f'<p class="lk apj">{links}</p>' + dest_html
            + '<h2 id="firstlast">First and last trains</h2>'
            '<p class="ap">Ordinary weekday and weekend times. Most operators run special timetables from Dec 31 to Jan 3; '
            'check their notices for those days.</p>'
            + fl_html
            + '<h2 id="opts">Each way to travel: seats, IC cards, where to buy</h2>'
            '<div class="memos">' + ''.join(_opt_card(o) for o in opts.values()) + '</div>'
            + (f'<h2 id="extra">{_ecr_es(P["extra_title"])}</h2>' + extra if extra else '')
            + (f'<h2 id="disc">Discount tickets</h2><div class="memos">{dhtml}</div>' if dhtml else '')
            + (f'<h2 id="next">Coming changes</h2><ul>{nxt}</ul>' if nxt else '')
            + (f'<p class="ap">{see}</p>' if see else '')
            + '<div id="faq"></div>' + faq_visible(faq, 'FAQ')
            + (f'<details class="more"><summary>Where the official sources disagree</summary><ul>{conf}</ul></details>' if conf else '')
            + (f'<details class="more"><summary>Not yet confirmed</summary><ul>{unv}</ul></details>' if unv else '')
            + '<details class="more"><summary>Sources</summary><ul>'
            + ''.join(f'<li>{_ecr_es(n)}: <a href="{_ecr_es(s)}" rel="nofollow noopener" target="_blank">'
                      f'{_ecr_es(s.split("//")[1].split("/")[0])}</a></li>' for n, s in srcs)
            + '</ul></details>'
            + f'<p class="disc">The operators\' official notices are what count for fares and times, and this summary may miss something. '
              f'Checked on {_ecr_chk_txt}; if the operators change anything later, this page may not catch up straight away. '
              'This page is an independent summary and has no connection with any of these companies.</p>'
        )
        page = (en_head(P['title'], P['desc'](ctx), zu, '<script type="application/ld+json">' + ld + '</script>')
                + en_topnav(zu) + _ecr_css + '<article class="art">' + body + '</article>' + en_foot())
        _left = sorted(set(_ecr_cjk.findall(re.sub(r'<script.*?</script>|<head>.*?</head>', '', body, flags=re.S))))
        if _left:
            _en_todo.append(f'城市之間：{EN_PAGES[zu]} 還有中日文字元 {"".join(_left)[:20]}')
        write(EN_PAGES[zu].lstrip('/') + 'index.html', page)
        pages.append((EN_PAGES[zu], 0.6))

    _ecr_css = ('<style>.lk.apj{display:flex;flex-wrap:wrap;row-gap:4px}.aprs{margin:.3em 0 1.2em;border-top:1px solid var(--line)}'
                '.apr{display:grid;grid-template-columns:minmax(0,1fr) 7.5em 7em 7.5em;gap:2px 12px;'
                'padding:9px 0;border-bottom:1px solid var(--line);align-items:start}'
                '.apr.flr{grid-template-columns:minmax(0,1fr) 9em 9em}.apr .fl2{grid-column:2/-1}'
                '.apr small{display:block;color:var(--dim);font-size:.78rem;font-weight:400;line-height:1.45}'
                '.apv{font-size:.95rem}'
                '@media(max-width:600px){.apr{grid-template-columns:repeat(3,minmax(0,1fr))}.apr.flr{grid-template-columns:repeat(2,minmax(0,1fr))}'
                '.apr .fl2{grid-column:1/-1}.apm{grid-column:1/-1}'
                '.apv::before{content:attr(data-l);display:block;color:var(--dim);font-size:.74rem}}'
                '.apsm{margin:.2em 0 .5em;font-size:.9rem;color:var(--dim)}'
                '.wnn{font-size:.86rem;color:var(--dim);margin:.4em 0 0}</style>')

    def _ecr_link(zh, label):
        u = EN_PAGES.get(zh)
        return f'<a href="{U(u)}">{_ecr_es(label)}</a>' if u else ''

    def _ecr_last(x, k='last'):
        return _ecr_hm((x or {}).get(k)) or 'not yet confirmed'

    # 「1 個月前上午 10 點」→「10:00, one month before」
    def _ecr_sale(s):
        m = re.search(r'(\d+) 個月前上午 (\d+) 點', s or '')
        if not m:
            return None
        return f'{m.group(2)}:00, {"one month" if m.group(1) == "1" else m.group(1) + " months"} before'

    # ---- Tokyo to Kawaguchiko ----
    def _ecr_kw_nums(c):
        K = 'tokyo-kawaguchiko'
        bs = c['R'](K, 'bus_shinjuku')
        tw = c['disc'](K, 'TOKYO Wide')
        return dict(
            online=_ecr_n(r'網路付款 ([\d,]+)', (bs or {}).get('fare_note')),
            nbus=_ecr_n(r'每天 (\d+) 個出發時刻', c['O'](K, 'bus_shinjuku').get('freq')),
            nfx=_ecr_n(r'每天 (\d+) 班定期車', c['O'](K, 'fuji_excursion').get('freq')),
            nnrt=_ecr_n(r'每天 (\d+) 班往河口湖', c['O'](K, 'bus_narita').get('freq')),
            sale=_ecr_sale(c['O'](K, 'fuji_excursion').get('reserve')),
            tw=tw, twd=_ecr_n(r'連續 (\d+) 天', (tw or {}).get('valid')),
            fl_down=c['FL'](K, 'fuji_excursion', '新宿'),
            fl_up=c['FL'](K, 'fuji_excursion', '河口湖'),
            fl_up_we=c['FL'](K, 'fuji_excursion', '河口湖', '土休日'),
            fl_bus=c['FL'](K, 'bus_shinjuku', '河口湖'),
        )

    def _ecr_kw_lede(c):
        n = _ecr_kw_nums(c)
        return ('There are two ways to get to Kawaguchiko: a highway bus straight there, or a train along the JR Chuo Line onto '
                'the Fujikyu Line. The bus is cheaper and more frequent but can get stuck in traffic; the Fuji Excursion avoids '
                'traffic' + (f' but has only {n["nfx"]} regular trains a day' if n['nfx'] else '')
                + ". Every number comes from the operator's own site or official timetable.")

    def _ecr_kw_picks(c):
        K = 'tokyo-kawaguchiko'
        n = _ecr_kw_nums(c)
        fx_to = c['fare'](K, 'fuji_excursion', to='kawaguchiko')
        nr = c['R'](K, 'bus_narita')
        return [
            f'<b>Cheapest, most frequent</b>: the highway bus from Busta Shinjuku to Kawaguchiko Station, {c["fare"](K, "bus_shinjuku")}'
            + (f' ({_ecr_yen(n["online"])} if you pay online)' if n['online'] else '')
            + f', {c["mins"](K, "bus_shinjuku")}' + (f', {n["nbus"]} departures a day' if n['nbus'] else '')
            + '; expect traffic on weekends and long weekends.',
            f'<b>To avoid traffic</b>: JR Limited Express Fuji Excursion runs straight from Shinjuku to Kawaguchiko, {fx_to}, '
            f'{c["mins"](K, "fuji_excursion", to="kawaguchiko")}'
            + (f', but there are only {n["nfx"]} regular trains a day' if n['nfx'] else '')
            + (f' (leaving Shinjuku {_ecr_last(n["fl_down"], "first")} to {_ecr_last(n["fl_down"])})' if n['fl_down'] else '')
            + (f'; <mark>tickets go on sale at {n["sale"]} the travel date</mark>, so book early for weekends' if n['sale'] else '')
            + '.',
            f'<b>Fuji Excursion full</b>: take the Azusa or Kaiji to Otsuki and change to the Fujikyu Line, from '
            f'{c["fare"](K, "chuo_ltd_transfer")}.',
            f'<b>From Tokyo Station, Shibuya or Haneda</b>: all have direct buses: Tokyo Station {c["fare"](K, "bus_tokyo")}, '
            f'Shibuya {c["fare"](K, "bus_shibuya")}, Haneda Airport {c["fare"](K, "bus_haneda")}'
            + (f'; from Narita Airport it\'s from {_ecr_yen(nr["fare"])}' if nr and nr.get('fare') else '')
            + (f', with only {n["nnrt"]} buses a day' if n['nnrt'] else '') + '.',
            f'<b>Last trip back</b>: the last Fuji Excursion leaves Kawaguchiko at {_ecr_last(n["fl_up"])}; the last bus to '
            f'Busta Shinjuku leaves Kawaguchiko Station at {_ecr_last(n["fl_bus"])}.',
            (f'<b>Visiting Japan on a non-Japanese passport</b>: the JR TOKYO Wide Pass ({_ecr_yen(n["tw"]["price"])}'
             + (f', {n["twd"]} days' if n['twd'] else '')
             + ') covers both the JR and the Fujikyu sections of the Fuji Excursion at no extra charge.') if n['tw'] else '',
        ]

    def _ecr_kw_faq(c):
        K = 'tokyo-kawaguchiko'
        n = _ecr_kw_nums(c)
        fx = c['O'](K, 'fuji_excursion')
        ft = (_ecr_E['corridors'][K]['options'].get('fuji_excursion') or {})
        arr_wd = _ecr_re(r'新宿 (\d+:\d+) 到', (n['fl_up'] or {}).get('last_note'))
        arr_we = _ecr_re(r'新宿 (\d+:\d+) 到', (n['fl_up_we'] or {}).get('last_note'))
        arr = ''
        if arr_wd and arr_we and arr_wd != arr_we:
            arr = f', arriving Shinjuku at {arr_wd} on weekdays and {arr_we} on weekends and holidays'
        elif arr_wd:
            arr = f', arriving Shinjuku at {arr_wd}'
        book = ' '.join(x for x in (ft.get('reserve') if fx.get('reserve') else '',
                                     ('Where to buy: ' + ft['buy'] + '.') if fx.get('buy') and ft.get('buy') else '',
                                     ft.get('seat') if fx.get('seat') else '') if x)
        return [
            ('How do I get from Tokyo to Kawaguchiko?',
             'There are two main ways: a highway bus straight to Kawaguchiko Station, or a train along the JR Chuo Line onto the '
             f'Fujikyu Line. The bus from Busta Shinjuku is {c["fare"](K, "bus_shinjuku")} and {c["mins"](K, "bus_shinjuku")}; the '
             f'Fuji Excursion from Shinjuku is {c["fare"](K, "fuji_excursion", to="kawaguchiko")} and '
             f'{c["mins"](K, "fuji_excursion", to="kawaguchiko")} with no change. There are also direct buses from Tokyo Station '
             f'({c["fare"](K, "bus_tokyo")}), Shibuya ({c["fare"](K, "bus_shibuya")}) and Haneda Airport ({c["fare"](K, "bus_haneda")}).'),
            ('Fuji Excursion vs highway bus: which is better?',
             f'The bus is cheaper and more frequent: {c["fare"](K, "bus_shinjuku")} and {c["mins"](K, "bus_shinjuku")} from Busta '
             'Shinjuku' + (f', {n["nbus"]} departures a day' if n['nbus'] else '') + ', but it can get stuck in traffic. '
             f'The Fuji Excursion is {c["fare"](K, "fuji_excursion", to="kawaguchiko")} and '
             f'{c["mins"](K, "fuji_excursion", to="kawaguchiko")} and isn\'t affected by traffic'
             + (f', but there are only {n["nfx"]} regular trains a day, so book early.' if n['nfx'] else '.')),
            ('How do I book the Fuji Excursion, and when do tickets go on sale?', book),
            ('Can I use Suica on the Fuji Excursion?',
             'You can pay the fare with Suica, PASMO or another transit IC card, but you always need a separate limited express '
             'ticket. If you ride through Otsuki on an IC card without leaving the station, the operators don\'t clearly say how '
             'the JR and Fujikyu fares are charged, so buying a ticket is the safest option.'),
            ('How long does it take from Tokyo to Kawaguchiko?',
             f'Fuji Excursion from Shinjuku: {c["mins"](K, "fuji_excursion", to="kawaguchiko")}. Highway bus: '
             f'{c["mins"](K, "bus_shinjuku")} from Busta Shinjuku, {c["mins"](K, "bus_tokyo")} from Tokyo Station; longer in traffic.'),
            ('What time is the last train or bus back to Tokyo from Kawaguchiko?',
             f'The last Fuji Excursion to Shinjuku leaves Kawaguchiko at {_ecr_last(n["fl_up"])}{arr}. The last highway bus to '
             f'Busta Shinjuku leaves Kawaguchiko Station at {_ecr_last(n["fl_bus"])}.'),
            ('Does the JR Pass cover the Fuji Excursion?',
             ((f'The JR TOKYO Wide Pass ({_ecr_yen(n["tw"]["price"])}' + (f', {n["twd"]} days' if n['twd'] else '')
               + ', sold only to holders of non-Japanese passports) covers reserved ordinary-car seats on the Fuji Excursion, with '
               'nothing extra to pay on either the JR or the Fujikyu section. ') if n['tw'] else '')
             + 'Whether the nationwide Japan Rail Pass covers it, and how much you pay for the Fujikyu section with it, isn\'t confirmed yet.'),
        ]

    # ---- Tokyo to Nikko ----
    def _ecr_nk_nums(c):
        K = 'tokyo-nikko'
        loc = c['R'](K, 'tobu_local')
        kg = c['R'](K, 'kegon', 'asakusa', 'tobu_nikko')
        sx = c['R'](K, 'spacia_x', 'asakusa', 'tobu_nikko')
        base = (loc or {}).get('fare')
        fk = c['FL'](K, 'kegon', '東武日光')
        jd = c['FL'](K, 'jr_direct', 'JR 新宿')
        jdr = c['R'](K, 'jr_direct', 'shinjuku', 'tobu_nikko')
        sh = c['FL'](K, 'shinkansen', 'JR 日光')
        wh, al = c['disc'](K, 'world heritage'), c['disc'](K, 'all area')
        bp = c['disc'](K, '巡迴巴士')
        return dict(
            base=base,
            kg_lex=(kg['fare'] - base) if kg and kg.get('fare') and base else None,
            sx_lex=(sx['fare'] - base) if sx and sx.get('fare') and base else None,
            prem=_ecr_n(r'Premium Seat 特急券 ([\d,]+)', (sx or {}).get('fare_note')),
            busy=_ecr_n(r'繁忙期特急券加 (\d+)', (sx or {}).get('fare_note')),
            quiet=_ecr_n(r'閑散期減 (\d+)', (sx or {}).get('fare_note')),
            nsx=_ecr_n(r'往東武日光 (\d+) 班', c['O'](K, 'spacia_x').get('freq')),
            sale=_ecr_sale(c['O'](K, 'spacia_x').get('reserve')),
            fk=fk, fk_arr=_ecr_re(r'末班[^。]*?淺草 (\d+:\d+) 到', (fk or {}).get('last_note')),
            jd=jd, jd_arr=_ecr_add(_ecr_hm((jd or {}).get('first')), _ecr_min(jdr) if jdr else None),
            jd_once=bool(jd and jd.get('first') and jd.get('first') == jd.get('last')),
            sh=sh, sh_utsu=_ecr_re(r'接宇都宮 (\d+:\d+) 發', (sh or {}).get('last_note')),
            sh_train=_ecr_re(r'やまびこ (\d+) 號', (sh or {}).get('last_note')),
            sh_tokyo=_ecr_re(r'東京 (\d+:\d+) 到', (sh or {}).get('last_note')),
            wh=wh, whd=_ecr_n(r'(\d+) 天', (wh or {}).get('valid')),
            al=al, ald=_ecr_n(r'(\d+) 天', (al or {}).get('valid')),
            bp=bp,
        )

    def _ecr_nk_lede(c):
        return ('Most people go to Nikko on Tobu trains, straight from Asakusa or Kita-Senju. From Shinjuku or Ikebukuro there\'s '
                'a JR-Tobu through limited express, and JR pass holders can take the Shinkansen and change to the JR Nikko Line. '
                "Every number comes from the operator's own site or official timetable.")

    def _ecr_nk_picks(c):
        K = 'tokyo-nikko'
        n = _ecr_nk_nums(c)
        # until／on 過期的那筆不會出現在「Coming changes」，就不要指過去（同中文頁 1/7 後拿掉那句）
        busy_up = any('繁忙期' in u['what'] and not (u.get('kind', 'from') in ('on', 'until') and u['date'] < _ecr_today)
                      for u in _ECR[K].get('upcoming') or [])
        return [
            f'<b>Simplest</b>: a Tobu limited express from Asakusa straight to Tobu-Nikko: Kegon or Revaty Kegon '
            f'{c["fare"](K, "kegon", "asakusa", "tobu_nikko")}, SPACIA X Standard Seat {c["fare"](K, "spacia_x", "asakusa", "tobu_nikko")}, '
            f'{c["mins"](K, "kegon", "asakusa", "tobu_nikko")}, no change.',
            f'<b>Cheapest</b>: Tobu local and rapid trains, fare only, {c["fare"](K, "tobu_local")}, with no limited express ticket, '
            'but you change trains on the way.',
            (f'<b>Staying in Shinjuku or Ikebukuro</b>: the JR-Tobu through Limited Express SPACIA Nikko '
             + ('runs once a day, ' if n['jd_once'] else '')
             + f'leaving JR Shinjuku at {_ecr_hm(n["jd"]["first"])}'
             + (f' and arriving Tobu-Nikko at {n["jd_arr"]}' if n['jd_arr'] else '')
             + "; <mark>IC cards aren't accepted</mark>, so buy your tickets first.") if n['jd'] and n['jd'].get('first') else '',
            (f'<b>Visiting Japan on a foreign passport</b>: NIKKO PASS World Heritage Area is {_ecr_yen(n["wh"]["price"])}'
             + (f' ({n["whd"]} days)' if n['whd'] else '')
             + ' and includes one round trip between Asakusa and Shimo-Imaichi plus Tobu buses around the shrines and temples; '
               'limited express tickets are extra.') if n['wh'] else '',
            f'<b>Getting back</b>: the last Tobu limited express that runs every day leaves Tobu-Nikko at {_ecr_last(n["fk"])}'
            + (f', arriving Asakusa at {n["fk_arr"]}' if n['fk_arr'] else '')
            + '; later than that, take the JR Nikko Line to Utsunomiya and change to the Shinkansen.',
            (f'<b>Busy and quiet days</b>: Tobu limited express tickets cost {_ecr_yen(n["busy"])} more on busy days and '
             + (f'{_ecr_yen(n["quiet"])} less on quiet days' if n['quiet'] else 'less on quiet days')
             + ('; this season\'s dates are under Coming changes below.' if busy_up else ', following Tobu\'s seasonal fare calendar.'))
            if n['busy'] else '',
        ]

    def _ecr_nk_faq(c):
        K = 'tokyo-nikko'
        n = _ecr_nk_nums(c)
        ts = _ECR[K].get('to_shrine') or {}
        omote = next((f['fare'] for f in ts.get('fares', []) if f['stop'] == '表參道'), None)
        lex = []
        if n['kg_lex']:
            lex.append(f'{_ecr_yen(n["kg_lex"])} for the Kegon or Revaty Kegon')
        if n['sx_lex']:
            lex.append(f'{_ecr_yen(n["sx_lex"])} for a SPACIA X Standard Seat')
        if n['prem']:
            lex.append(f'{_ecr_yen(n["prem"])} for a Premium Seat')
        worth = []
        if n['wh']:
            worth.append(f'World Heritage Area: {_ecr_yen(n["wh"]["price"])}' + (f', {n["whd"]} days' if n['whd'] else '')
                         + '; it includes one round trip between Asakusa and Shimo-Imaichi, Tobu trains between Shimo-Imaichi, '
                           'Tobu-Nikko and Shin-Fujiwara, and Tobu buses in the World Heritage area.')
        if n['al']:
            worth.append(f'All Area: {_ecr_yen(n["al"]["price"])}' + (f', {n["ald"]} days' if n['ald'] else '')
                         + '; it adds all Tobu buses around Nikko (Lake Chuzenji, Yumoto) and the Lake Chuzenji cruise boat.')
        if n['base']:
            worth.append(f'Without a pass, the Asakusa to Tobu-Nikko fare is {_ecr_yen(n["base"])} each way '
                         f'({_ecr_yen(n["base"] * 2)} return)'
                         + (f' and the World Heritage Sightseeing Bus day pass is {_ecr_yen(n["bp"]["price"])}' if n['bp'] else '') + '.')
        return [
            ('How do I get from Tokyo to Nikko for a day trip?',
             f'Take a Tobu limited express from Asakusa or Kita-Senju straight to Tobu-Nikko: Kegon '
             f'{c["fare"](K, "kegon", "asakusa", "tobu_nikko")}, SPACIA X Standard Seat {c["fare"](K, "spacia_x", "asakusa", "tobu_nikko")}, '
             f'{c["mins"](K, "kegon", "asakusa", "tobu_nikko")} from Asakusa. From Shinjuku or Ikebukuro there\'s a JR-Tobu through '
             f'limited express. Coming back, the last Tobu limited express that runs every day leaves Tobu-Nikko at {_ecr_last(n["fk"])}'
             + (f' and arrives Asakusa at {n["fk_arr"]}.' if n['fk_arr'] else '.')),
            ("SPACIA X vs Kegon: what's the difference?",
             ((f'The fare is the same, {_ecr_yen(n["base"])}; the difference is the limited express ticket: ' + ', '.join(lex)
               + '. SPACIA X also has private rooms and other special seats. ') if n['base'] and lex else '')
             + (f'SPACIA X has {n["nsx"]} regular trains a day to Tobu-Nikko, fewer than the Kegon. ' if n['nsx'] else '')
             + (f'Limited express tickets for both go on sale at {n["sale"]} the travel date.' if n['sale'] else '')),
            ('Can I use the JR Pass to get to Nikko?',
             'The JR TOKYO Wide Pass covers the JR-Tobu through limited expresses (SPACIA Nikko, Kinugawa), and the Tohoku '
             'Shinkansen to Utsunomiya with the JR Nikko Line; it doesn\'t cover Tobu limited expresses that start and end at Tobu '
             'stations (SPACIA X, Kegon). Whether the nationwide Japan Rail Pass covers the through limited expresses isn\'t '
             'confirmed yet.'),
            ('Is the NIKKO PASS worth it?',
             ('It depends on your plans, so here are the numbers to compare. ' + ' '.join(worth)
              + ' Both passes are sold only to foreign visitors; limited express tickets and shrine and temple admission are extra.')
             if worth else ''),
            ('How do I get from the station to Toshogu Shrine?',
             'World Heritage Sightseeing Buses (Tobu Bus) leave from outside both Tobu-Nikko and JR Nikko stations'
             + (f'; it\'s {_ecr_yen(omote)} to Omotesando' if omote else '')
             + (f', and a day pass is {_ecr_yen(n["bp"]["price"])}.' if n['bp'] else '.')),
            ('What time is the last train from Nikko to Tokyo?',
             f'The last Tobu limited express that runs every day leaves Tobu-Nikko at {_ecr_last(n["fk"])}'
             + (f', arriving Asakusa at {n["fk_arr"]}.' if n['fk_arr'] else '.')
             + ((f' Later, the JR Nikko Line leaves Nikko at {_ecr_last(n["sh"])}'
                 + (f'; change at Utsunomiya to Shinkansen Yamabiko {n["sh_train"]} at {n["sh_utsu"]}' if n['sh_train'] and n['sh_utsu'] else '')
                 + (f', arriving Tokyo at {n["sh_tokyo"]}.' if n['sh_tokyo'] else '.')) if n['sh'] else '')),
        ]

    def _ecr_nk_extra(c):
        ts = _ECR['tokyo-nikko'].get('to_shrine')
        T = _ecr_E.get('to_shrine') or {}
        if not ts:
            return ''
        li = ''
        for f in ts['fares']:
            s = _ecr_tr(T.get('stops'), f['stop'], '東照宮巴士站名')
            if s:
                li += f'<li>{_ecr_es(s)}: {_ecr_yen(f["fare"])}</li>'
        if ts.get('notes') and not T.get('notes'):
            _en_todo.append('城市之間：to_shrine 的 notes 沒有英文')
        return (f'<p class="ap">The {_ecr_es(T.get("name") or ts.get("en") or "")} leaves from outside both Tobu-Nikko and JR Nikko '
                'stations. Fares from the station:</p><ul>' + li + '</ul>'
                + (f'<p class="wnn">{_ecr_es(T["notes"])}</p>' if ts.get('notes') and T.get('notes') else '')
                + f'<p class="lk"><a href="{_ecr_es(ts["src"])}" target="_blank" rel="nofollow noopener">Tobu Bus official site</a></p>')

    # ---- Osaka to Kyoto ----
    def _ecr_ok_nums(c):
        K = 'osaka-kyoto'
        hk = c['O'](K, 'hankyu_kyoto')
        mp = c['disc'](K, '迷你')
        hkr = c['R'](K, 'hankyu_kyoto', to='kawaramachi_gion')
        khr = c['R'](K, 'keihan_main', 'yodoyabashi', 'kawaramachi_gion')
        return dict(
            garaku=_ecr_n(r'每天 (\d+) 個來回', hk.get('notes')),
            pv=_ecr_n(r'PRiVACE 另加 (\d+) 円', (hkr or {}).get('fare_note')),
            pv_days=_ecr_n(r'(\d+) 天前 0 時', hk.get('reserve')),
            pc=_ecr_n(r'プレミアムカー另加 (\d+) 円', (khr or {}).get('fare_note')),
            subway=_ecr_n(r'淀屋橋（約 (\d+) 分鐘）', c['O'](K, 'keihan_main').get('notes')),
            mp=mp, mpd=_ecr_n(r'連續 (\d+) 天', (mp or {}).get('valid')),
        )

    def _ecr_ok_lede(c):
        return ('Three railways link Osaka and Kyoto, and the difference is where they arrive: JR goes to Kyoto Station, Hankyu to '
                'Shijo-Kawaramachi, and Keihan to Gion, Sanjo and Demachiyanagi. Decide which part of Kyoto you\'re heading for, '
                "then check the tables below; every number comes from the operator's own site or official timetable.")

    def _ecr_ok_picks(c):
        K = 'osaka-kyoto'
        n = _ecr_ok_nums(c)
        return [
            f'<b>To Kyoto Station</b>: the JR Special Rapid runs straight from Osaka Station, {c["fare"](K, "jr_special_rapid")}, '
            f'{c["mins"](K, "jr_special_rapid")}, with no limited express ticket.',
            f'<b>To Kawaramachi or Gion</b>: Hankyu from Osaka-umeda to Kyoto-kawaramachi, {c["fare"](K, "hankyu_kyoto", to="kawaramachi_gion")}, '
            f'{c["mins"](K, "hankyu_kyoto", to="kawaramachi_gion")}; Keihan from Yodoyabashi to Gion-shijo, '
            f'{c["fare"](K, "keihan_main", "yodoyabashi", "kawaramachi_gion")}, the handiest for Gion and Kiyomizu-dera.',
            f'<b>From Shin-Osaka</b>: the Shinkansen to Kyoto is {c["fare"](K, "jr_shinkansen")} (unreserved), '
            f'{c["mins"](K, "jr_shinkansen")}, but you have to get to Shin-Osaka first.',
            (f'<b>Weekends</b>: Hankyu\'s sightseeing train Kyo-train Garaku runs only on weekends and holidays, {n["garaku"]} round '
             'trips a day, at the ordinary fare.') if n['garaku'] else '',
            f'<b>Last trains</b>: JR from Osaka toward Kyoto {_ecr_last(c["FL"](K, "jr_special_rapid", "大阪"))}, Hankyu from '
            f'Osaka-umeda {_ecr_last(c["FL"](K, "hankyu_kyoto", "大阪梅田"))}, Keihan from Yodoyabashi '
            f'{_ecr_last(c["FL"](K, "keihan_main", "淀屋橋"))} (weekdays).',
            (f'<b>Visiting Japan on a foreign passport</b>: the JR Kansai Mini Pass is {_ecr_yen(n["mp"]["price"])}'
             + (f' ({n["mpd"]} days)' if n['mpd'] else '')
             + ' and covers JR trains between Osaka, Kyoto, Nara and Kobe, but not the Shinkansen.') if n['mp'] else '',
        ]

    def _ecr_ok_faq(c):
        K = 'osaka-kyoto'
        n = _ecr_ok_nums(c)
        F = c['FL']
        jr_l, hk_l, kh_l = F(K, 'jr_special_rapid', '大阪'), F(K, 'hankyu_kyoto', '大阪梅田'), F(K, 'keihan_main', '淀屋橋')
        jr_b, hk_b, kh_b = F(K, 'jr_special_rapid', '京都'), F(K, 'hankyu_kyoto', '京都河原町'), F(K, 'keihan_main', '祇園')
        three = [('Hankyu from Osaka-umeda to Kyoto-kawaramachi', c['R'](K, 'hankyu_kyoto', to='kawaramachi_gion')),
                 ('Keihan from Yodoyabashi to Gion-shijo', c['R'](K, 'keihan_main', 'yodoyabashi', 'kawaramachi_gion')),
                 ('JR from Osaka to Kyoto', c['R'](K, 'jr_special_rapid'))]
        three = sorted([(l, r) for l, r in three if r and r.get('fare') is not None], key=lambda x: x[1]['fare'])
        no_lex = all((r.get('fare_note') or '').startswith('只需車資') for _, r in three)
        khr = c['R'](K, 'keihan_main', 'yodoyabashi', 'kawaramachi_gion')
        return [
            ('What is the cheapest way from Osaka to Kyoto?',
             ('Cheapest first: ' + '; '.join(f'{l}, {_ecr_yen(r["fare"])}' for l, r in three) + '.'
              + (' None of these needs a limited express ticket.' if no_lex else '')) if three else ''),
            ('How long does it take from Osaka to Kyoto?',
             f'JR Special Rapid from Osaka to Kyoto: {c["mins"](K, "jr_special_rapid")}. Hankyu Limited Express from Osaka-umeda to '
             f'Kyoto-kawaramachi: {c["mins"](K, "hankyu_kyoto", to="kawaramachi_gion")}. Shinkansen from Shin-Osaka to Kyoto: '
             f'{c["mins"](K, "jr_shinkansen")}.'),
            ('What time is the last train from Osaka to Kyoto?',
             f'On weekdays the last JR train from Osaka toward Kyoto is at {_ecr_last(jr_l)}, the last Hankyu from Osaka-umeda to '
             f'Kyoto-kawaramachi at {_ecr_last(hk_l)}, and the last Keihan from Yodoyabashi at {_ecr_last(kh_l)}. In the other '
             f'direction: JR from Kyoto toward Osaka {_ecr_last(jr_b)}, Hankyu from Kyoto-kawaramachi to Osaka-umeda '
             f'{_ecr_last(hk_b)}, Keihan from Gion-shijo to Yodoyabashi {_ecr_last(kh_b)}.'),
            ('What time is the first train from Osaka to Kyoto?',
             f'On weekdays: JR from Osaka toward Kyoto {_ecr_last(jr_l, "first")}, Hankyu from Osaka-umeda '
             f'{_ecr_last(hk_l, "first")}, Keihan from Yodoyabashi {_ecr_last(kh_l, "first")}.'),
            ('When does the Kyo-train Garaku run, and does it cost extra?',
             (f'Hankyu\'s Kyo-train Garaku runs only on weekends and holidays, {n["garaku"]} round trips a day between Osaka-umeda '
              'and Kyoto-kawaramachi, at the ordinary fare with nothing extra to pay.') if n['garaku'] else ''),
            ('How much are the Keihan Premium Car and Hankyu PRiVACE?',
             ' '.join(x for x in (
                 (f'Keihan Premium Car: {_ecr_yen(n["pc"])} on top of the fare from Yodoyabashi to Gion-shijo, Sanjo or '
                  'Demachiyanagi.') if n['pc'] else '',
                 (f'Hankyu PRiVACE: {_ecr_yen(n["pv"])} on top of the fare'
                  + (f', bookable online from 0:00, {n["pv_days"]} days before travel.' if n['pv_days'] else '.')) if n['pv'] else '',
             ) if x)),
            ('How do I get from Namba to Kyoto?',
             (f'There\'s no direct train from Namba. Take the Osaka Metro Midosuji Line to Yodoyabashi (about {n["subway"]} minutes) '
              f'and change to Keihan; Yodoyabashi to Gion-shijo is {_ecr_fare(khr)}.') if n['subway'] else ''),
        ]

    # ---- Kyoto and Osaka to Nara ----
    def _ecr_na_lede(c):
        return ('There are two railways to Nara, Kintetsu and JR. Kintetsu-Nara Station is closer to Nara Park and Todaiji; the '
                "JR Nara Line lets you stop at Fushimi Inari on the way. Every number comes from the operator's own site or "
                'official timetable.')

    def _ecr_na_picks(c):
        KN, ON = 'kyoto-nara', 'osaka-nara'
        return [
            '<b>Pick your station first</b>: for Nara Park, Todaiji and Kasuga Taisha, Kintetsu-Nara Station is closer than JR Nara Station.',
            f'<b>From Kyoto</b>: Kintetsu Express to Kintetsu-Nara, {c["fare"](KN, "kintetsu_express")}, {c["mins"](KN, "kintetsu_express")}; '
            f'Kintetsu Limited Express {c["fare"](KN, "kintetsu_ltd")}, {c["mins"](KN, "kintetsu_ltd")}. Many Express trains go to Tenri '
            'or Kashiharajingu-mae and you change at Yamato-Saidaiji, so check the destination before boarding.',
            f'<b>Fushimi Inari on the way</b>: on the JR Nara Line, Kyoto to Inari is {c["fare"](KN, "jr_nara_line", "kyoto_st", "inari")}, '
            f'{c["mins"](KN, "jr_nara_line", "kyoto_st", "inari")}; after your visit, Inari to JR Nara is '
            f'{c["fare"](KN, "jr_nara_line", "inari", "jr_nara")}.',
            f'<b>From Osaka-Namba</b>: Kintetsu Rapid Express to Kintetsu-Nara, {c["fare"](ON, "kintetsu_nara_line")}, '
            f'{c["mins"](ON, "kintetsu_nara_line")}, no change.',
            f'<b>From Osaka Station (Umeda)</b>: JR Yamatoji Rapid to JR Nara, {c["fare"](ON, "jr_yamatoji", "osaka_jr")}, '
            f'{c["mins"](ON, "jr_yamatoji", "osaka_jr")}; the last direct train back from Nara to Osaka Station is at '
            f'{_ecr_last(c["FL"](ON, "jr_yamatoji", "奈良"))}, and after that you change at Tennoji or another station.',
            f'<b>Sightseeing Limited Express Aoniyoshi</b>: Kyoto to Kintetsu-Nara {c["fare"](KN, "aoniyoshi")}; as a rule it runs '
            'every day except Thursdays, and you need to book.',
        ]

    def _ecr_na_faq(c):
        KN, ON = 'kyoto-nara', 'osaka-nara'
        F = c['FL']
        kn_l, jn_l = F(KN, 'kintetsu_express', '近鐵奈良'), F(KN, 'jr_nara_line', '奈良')
        on_l, oj_l = F(ON, 'kintetsu_nara_line', '近鐵奈良'), F(ON, 'jr_yamatoji', '奈良')
        ao = c['R'](KN, 'aoniyoshi')
        aom = re.search(r'車資 (\d+) 円＋特急券 (\d+) 円＋特別車両券 (\d+) 円', (ao or {}).get('fare_note') or '')
        kp = c['disc'](KN, '近鐵')
        mp = c['disc'](KN, '迷你')
        mpd = _ecr_n(r'連續 (\d+) 天', (mp or {}).get('valid'))
        osk = [('Kintetsu from Osaka-Namba to Kintetsu-Nara', c['R'](ON, 'kintetsu_nara_line')),
               ('JR from Osaka Station to Nara', c['R'](ON, 'jr_yamatoji', 'osaka_jr')),
               ('JR from Tennoji to Nara', c['R'](ON, 'jr_yamatoji', 'tennoji'))]
        osk = sorted([(l, r) for l, r in osk if r and r.get('fare') is not None], key=lambda x: x[1]['fare'])
        kin_n, kin_k = c['R'](ON, 'kintetsu_nara_line'), c['R'](KN, 'kintetsu_express')
        return [
            ('Kyoto to Nara: Kintetsu or JR?',
             f'For Nara Park and Todaiji, take Kintetsu: Kintetsu-Nara Station is closer. The Kintetsu Express is '
             f'{c["fare"](KN, "kintetsu_express")} and {c["mins"](KN, "kintetsu_express")}. To stop at Fushimi Inari on the way, take '
             f'the JR Nara Line: {c["fare"](KN, "jr_nara_line", "kyoto_st", "jr_nara")} and {c["mins"](KN, "jr_nara_line", "kyoto_st", "jr_nara")} '
             'to JR Nara, calling at Inari Station.'),
            ('How long does it take from Kyoto to Nara?',
             f'Kintetsu Limited Express {c["mins"](KN, "kintetsu_ltd")}, Kintetsu Express {c["mins"](KN, "kintetsu_express")}, '
             f'JR Miyakoji Rapid {c["mins"](KN, "jr_nara_line", "kyoto_st", "jr_nara")}.'),
            ('How much is the Aoniyoshi sightseeing train?',
             f'Kyoto to Kintetsu-Nara is {c["fare"](KN, "aoniyoshi")}'
             + (f' (fare ¥{int(aom.group(1)):,} + limited express ticket ¥{int(aom.group(2)):,} + special car ticket ¥{int(aom.group(3)):,})' if aom else '')
             + f'; Osaka-Namba to Kintetsu-Nara is {c["fare"](ON, "aoniyoshi")}. As a rule it runs every day except Thursdays; '
               "check Kintetsu's operating calendar for other days it doesn't run."),
            ('What is the cheapest way from Osaka to Nara?',
             ('Cheapest first: ' + '; '.join(f'{l}, {_ecr_yen(r["fare"])}' for l, r in osk)
              + '. None of these needs a limited express ticket.') if osk else ''),
            ('What time is the last train from Nara back to Kyoto or Osaka?',
             f'On weekdays the last direct Kintetsu train from Kintetsu-Nara to Kyoto is at {_ecr_last(kn_l)} (after that, change at '
             f'Yamato-Saidaiji), and the last JR from Nara to Kyoto is at {_ecr_last(jn_l)}. The last Kintetsu from Kintetsu-Nara to '
             f'Osaka-Namba is at {_ecr_last(on_l)}; the last direct JR to Osaka Station is at {_ecr_last(oj_l)}, and later trains mostly '
             'go to JR Namba.'),
            ('Is there a rail pass for a day trip to Nara?',
             ' '.join(x for x in (
                 (f'KINTETSU RAIL PASS 1day: {_ecr_yen(kp["price"])}, for temporary visitors entering Japan for sightseeing; '
                  'limited expresses are extra.') if kp else '',
                 (f'JR Kansai Mini Pass: {_ecr_yen(mp["price"])}' + (f' for {mpd} days' if mpd else '')
                  + ', for foreign passport holders on a short-term stay; it covers the JR Nara and Yamatoji lines.') if mp else '',
                 (f'For comparison, single fares to Kintetsu-Nara are {_ecr_fare(kin_n)} from Osaka-Namba and {_ecr_fare(kin_k)} '
                  'from Kyoto.') if kin_n and kin_k else '',
             ) if x)),
            ('Can I visit Fushimi Inari on the way from Kyoto to Nara?',
             f'Yes, on the JR Nara Line: Inari Station is right outside Fushimi Inari Taisha. Kyoto to Inari is '
             f'{c["fare"](KN, "jr_nara_line", "kyoto_st", "inari")} and {c["mins"](KN, "jr_nara_line", "kyoto_st", "inari")}; Inari to '
             f'JR Nara is {c["fare"](KN, "jr_nara_line", "inari", "jr_nara")} and {c["mins"](KN, "jr_nara_line", "inari", "jr_nara")} '
             'on the Miyakoji Rapid.'),
        ]

    # ---- Tokyo to Karuizawa ----
    def _ecr_kz_nums(c):
        K = 'tokyo-karuizawa'
        tw = c['disc'](K, 'TOKYO Wide')
        bus = c['R'](K, 'seibu_chikuma', 'ikebukuro', 'karuizawa')
        # 千曲線依乘車日三種票價，從 fare_note 抓最低與最高（中文頁寫「X 円起」，X 其實是最高的 A 票價）
        lv = re.search(r'依乘車日 ([\d,]+)／([\d,]+)／([\d,]+)', (bus or {}).get('fare_note') or '')
        lv = sorted(int(x.replace(',', '')) for x in lv.groups()) if lv else None
        return dict(
            nwd=_ecr_n(r'平日 (\d+) 班', c['O'](K, 'hokuriku_shinkansen').get('freq')),
            nsh=_ecr_n(r'每天 (\d+) 班', c['O'](K, 'shibuya_kusatsu_bus').get('freq')),
            tw=tw if tw and tw.get('price') else None, twd=_ecr_n(r'連續 (\d+) 天', (tw or {}).get('valid')),
            rt=(c['R'](K, 'hokuriku_shinkansen', 'tokyo') or {}).get('fare'),
            bus=(f'{_ecr_yen(lv[0])} to {_ecr_yen(lv[-1])}' if lv and lv[0] != lv[-1]
                 else c['fare'](K, 'seibu_chikuma', 'ikebukuro', 'karuizawa')),
        )

    def _ecr_kz_lede(c):
        return ('The fastest way to Karuizawa is the Hokuriku Shinkansen, straight from Tokyo Station with no change. To save '
                'money, there are highway buses from Ikebukuro and Shinjuku, which you need to book. Every number comes from '
                "the operator's own site or official timetable.")

    def _ecr_kz_picks(c):
        K = 'tokyo-karuizawa'
        n = _ecr_kz_nums(c)
        shb = c['fare'](K, 'shibuya_kusatsu_bus', 'shibuya')
        return [
            f'<b>From Tokyo Station</b>: the Hokuriku Shinkansen runs straight to Karuizawa, {c["fare"](K, "hokuriku_shinkansen", "tokyo")} '
            f'(Shinkansen eTicket reserved seat), {c["mins"](K, "hokuriku_shinkansen", "tokyo")}'
            + (f', {n["nwd"]} trains on weekdays' if n['nwd'] else '') + ', no change.',
            f'<b>Board at Ueno or Omiya</b> for a lower price: from Ueno {c["fare"](K, "hokuriku_shinkansen", "ueno")}, from Omiya '
            f'{c["fare"](K, "hokuriku_shinkansen", "omiya")}.',
            f'<b>On a budget</b>: the Chikuma Line highway bus from Ikebukuro or Busta Shinjuku is {n["bus"]} depending on the travel '
            f'date, {c["mins"](K, "seibu_chikuma", "ikebukuro")} from Ikebukuro, and you need to book; '
            + (f'the bus from Shibuya runs only {"once" if n["nsh"] == 1 else str(n["nsh"]) + " times"} a day, {shb}.' if n['nsh']
               else f'the bus from Shibuya is {shb}.'),
            f'<b>Last trains</b>: the last Shinkansen from Tokyo to Karuizawa leaves at {_ecr_last(c["FL"](K, "hokuriku_shinkansen", "東京"))}; '
            f'the last from Karuizawa back to Tokyo leaves at {_ecr_last(c["FL"](K, "hokuriku_shinkansen", "輕井澤"))}.',
            (f'<b>Visiting Japan on a non-Japanese passport</b>: the JR TOKYO Wide Pass ({_ecr_yen(n["tw"]["price"])}'
             + (f', {n["twd"]} consecutive days' if n['twd'] else '') + ') covers Karuizawa.') if n['tw'] else '',
        ]

    def _ecr_kz_faq(c):
        K = 'tokyo-karuizawa'
        n = _ecr_kz_nums(c)
        tk_l, kz_l = c['FL'](K, 'hokuriku_shinkansen', '東京'), c['FL'](K, 'hokuriku_shinkansen', '輕井澤')
        bs_l = c['FL'](K, 'seibu_chikuma', '輕井澤')
        q = [
            ('How much is the Shinkansen from Tokyo to Karuizawa?',
             f'Tokyo to Karuizawa is {c["fare"](K, "hokuriku_shinkansen", "tokyo")}, from Ueno {c["fare"](K, "hokuriku_shinkansen", "ueno")} '
             f'and from Omiya {c["fare"](K, "hokuriku_shinkansen", "omiya")}. These are regular-season prices for a Shinkansen eTicket '
             'reserved seat on Eki-net (fare plus limited express ticket). Paper tickets bought at a station window cost a different '
             'amount, and unreserved seats are priced separately.'),
            ('How long does it take from Tokyo to Karuizawa?',
             f'By Shinkansen, {c["mins"](K, "hokuriku_shinkansen", "tokyo")} from Tokyo and {c["mins"](K, "hokuriku_shinkansen", "omiya")} '
             f'from Omiya. By highway bus, {c["mins"](K, "seibu_chikuma", "ikebukuro")} from Ikebukuro, and longer in traffic.'),
            ('What time is the last train back from Karuizawa to Tokyo?',
             f'On weekdays the last Shinkansen from Karuizawa to Tokyo leaves at {_ecr_last(kz_l)}. The last Chikuma Line highway bus '
             f'back leaves at {_ecr_last(bs_l)}, and you need to book it.'),
            ('What time is the first train from Tokyo to Karuizawa?',
             f'The first Shinkansen leaves Tokyo Station at {_ecr_last(tk_l, "first")}.'),
        ]
        if n['tw'] and n['rt']:
            p = n['tw']['price']
            q.append(('Is the JR TOKYO Wide Pass worth it for Karuizawa?',
                      f'The JR TOKYO Wide Pass is {_ecr_yen(p)}' + (f' for {n["twd"]} consecutive days' if n['twd'] else '')
                      + f', and Karuizawa is within its area. The Shinkansen from Tokyo to Karuizawa is {_ecr_yen(n["rt"])} one way, '
                      f'{_ecr_yen(n["rt"] * 2)} return' + (', so a single round trip already costs more than the pass.' if n['rt'] * 2 > p else '.')
                      + ' Only holders of a non-Japanese passport can buy it.'))
        return q

    # ---- Tokyo to Kamakura and Enoshima ----
    def _ecr_km_nums(c):
        K = 'tokyo-kamakura'
        fp, nr = c['disc'](K, 'Free Pass'), c['disc'](K, 'のりおりくん')
        ke = re.search(r'鎌倉～江之島 ([\d,]+) 日圓[^，；]*，約 (\d+) 分鐘', c['O'](K, 'enoden').get('notes') or '')
        # 綠色車廂價：從各路線 fare_note 抓（Suica／紙本／公里級距），同級距的出發站併成一句
        bands = {}
        for lab, opt, frm in (('Tokyo', 'jr_yokosuka', 'tokyo'), ('Shinagawa', 'jr_yokosuka', 'shinagawa'),
                              ('Shinjuku', 'jr_shonan_shinjuku', 'shinjuku'), ('Shibuya', 'jr_shonan_shinjuku', 'shibuya')):
            m = re.search(r'綠色車廂另付 Suica ([\d,]+)／紙本 ([\d,]+)（(\d+) 公里以內）',
                          (c['R'](K, opt, frm, 'kamakura') or {}).get('fare_note') or '')
            if m:
                bands.setdefault((int(m.group(3)), int(m.group(1).replace(',', '')), int(m.group(2).replace(',', ''))), []).append(lab)
        return dict(
            fp=fp if fp and fp.get('price') else None, nr=nr if nr and nr.get('price') else None,
            rc=_ecr_n(r'平日 (\d+) 班', c['O'](K, 'odakyu_romancecar').get('freq')),
            every=_ecr_n(r'大約每 (\d+) 分鐘一班', c['O'](K, 'jr_yokosuka').get('freq')),
            ke_fare=int(ke.group(1).replace(',', '')) if ke else None, ke_min=int(ke.group(2)) if ke else None,
            bands=sorted(bands.items(), key=lambda x: -x[0][0]),
        )

    def _ecr_km_lede(c):
        return ('JR is the most direct way to Kamakura: the Yokosuka Line from Tokyo Station or Shinagawa, the Shonan-Shinjuku '
                'Line from Shinjuku or Shibuya. To start at Enoshima, take Odakyu; between Kamakura and Enoshima, take the Enoden. '
                "Every number comes from the operator's own site or official timetable.")

    def _ecr_km_picks(c):
        K = 'tokyo-kamakura'
        n = _ecr_km_nums(c)
        rc = ('shinjuku_odakyu', 'katase_enoshima')
        return [
            f'<b>From Tokyo Station or Shinagawa</b>: the JR Yokosuka Line runs straight to Kamakura, '
            f'{c["fare"](K, "jr_yokosuka", "tokyo")} from Tokyo ({c["mins"](K, "jr_yokosuka", "tokyo")}) and '
            f'{c["fare"](K, "jr_yokosuka", "shinagawa")} from Shinagawa. Just tap in with Suica.',
            f'<b>From Shinjuku or Shibuya</b>: Shonan-Shinjuku Line trains bound for Zushi run straight to Kamakura, '
            f'{c["fare"](K, "jr_shonan_shinjuku", "shinjuku")} from Shinjuku ({c["mins"](K, "jr_shonan_shinjuku", "shinjuku")}); '
            'on other trains, change at Ofuna.',
            f'<b>Enoshima first</b>: Odakyu from Shinjuku to Katase-Enoshima is {c["fare"](K, "odakyu_local", *rc)} with no limited '
            f'express ticket (most trains need a change at Fujisawa); the Romancecar runs direct, {c["fare"](K, "odakyu_romancecar", *rc)}, '
            f'{c["mins"](K, "odakyu_romancecar", *rc)}' + (f', but there are only {n["rc"]} on weekdays' if n['rc'] else '') + '.',
            (f'<b>Kamakura and Enoshima in one day</b>: Odakyu\'s Enoshima-Kamakura Freepass from Shinjuku is {_ecr_yen(n["fp"]["price"])}, '
             'covering a round trip from Shinjuku to Fujisawa and unlimited Enoden rides for the day'
             + (f'; if you only ride the Enoden, the Noriorikun 1-day pass is {_ecr_yen(n["nr"]["price"])}' if n['nr'] else '')
             + '.') if n['fp'] else '',
            f'<b>Last trains</b>: the last Yokosuka Line train from Kamakura back to Tokyo leaves at '
            f'{_ecr_last(c["FL"](K, "jr_yokosuka", "鎌倉"))}; the last direct Shonan-Shinjuku Line train back to Shinjuku leaves at '
            f'{_ecr_last(c["FL"](K, "jr_shonan_shinjuku", "鎌倉"))}.',
        ]

    def _ecr_km_faq(c):
        K = 'tokyo-kamakura'
        n = _ecr_km_nums(c)
        rc = ('shinjuku_odakyu', 'katase_enoshima')
        ft = (_ecr_E['corridors'][K].get('discounts') or {}).get((n['fp'] or {}).get('name'), {})

        def names(ls):
            return ', '.join(ls[:-1]) + ' or ' + ls[-1] if len(ls) > 1 else ls[0]
        green = '; '.join(f'from {names(ls)} to Kamakura (up to {km} km), {_ecr_yen(su)} with Suica or {_ecr_yen(pa)} on paper'
                          for (km, su, pa), ls in n['bands'])
        q = [
            ("What's the easiest way from Tokyo to Kamakura?",
             f'From Tokyo Station, take the JR Yokosuka Line straight to Kamakura: {c["fare"](K, "jr_yokosuka", "tokyo")}, '
             f'{c["mins"](K, "jr_yokosuka", "tokyo")}' + (f', about every {n["every"]} minutes in the daytime' if n['every'] else '')
             + '. Just tap in with Suica.'),
            ('Do I need to change trains from Shinjuku to Kamakura?',
             f'Not on Shonan-Shinjuku Line trains bound for Zushi: {c["fare"](K, "jr_shonan_shinjuku", "shinjuku")}, '
             f'{c["mins"](K, "jr_shonan_shinjuku", "shinjuku")}. Trains bound for Odawara or Hiratsuka need a change to the Yokosuka '
             'Line at Ofuna.'),
            ('How do I get from Kamakura to Enoshima?',
             ('Take the Enoden: Kamakura to Enoshima Station is about ' f'{n["ke_min"]} minutes and {_ecr_yen(n["ke_fare"])}. '
              if n['ke_min'] and n['ke_fare'] else 'Take the Enoden from Kamakura to Enoshima Station. ')
             + f'To go straight from Tokyo to Enoshima, JR to Kamakura then the Enoden is {c["fare"](K, "enoden", "tokyo", "enoshima_enoden")} '
             f'in total; or take JR to Ofuna and the Shonan Monorail to Shonan-Enoshima, {c["fare"](K, "shonan_monorail", "tokyo", "shonan_enoshima")} in total.'),
            ('How much is the Green Car to Kamakura?',
             ('Both the Yokosuka Line and the Shonan-Shinjuku Line have Green Cars (unreserved seats), paid on top of the fare: '
              + green + '.') if green else ''),
        ]
        if n['fp']:
            q.append(('Is the Enoshima-Kamakura Freepass worth it?',
                      f'From Shinjuku it costs {_ecr_yen(n["fp"]["price"])}'
                      + (f'. {ft["valid"]}' if ft.get('valid') else '')
                      + f'. The Odakyu fare from Shinjuku to Katase-Enoshima is {c["fare"](K, "odakyu_local", *rc)} one way, so whether '
                        'it pays off depends on how many Enoden rides you take that day; the Romancecar needs a separate limited express ticket.'
                      + (f' If you only travel between Kamakura and Enoshima, the Enoden 1-day pass Noriorikun is {_ecr_yen(n["nr"]["price"])}.'
                         if n['nr'] else '')))
        q.append(('What time is the last train from Kamakura back to Tokyo?',
                  f'On weekdays the last Yokosuka Line train from Kamakura to Tokyo leaves at {_ecr_last(c["FL"](K, "jr_yokosuka", "鎌倉"))}; '
                  f'the last direct Shonan-Shinjuku Line train to Shinjuku leaves at {_ecr_last(c["FL"](K, "jr_shonan_shinjuku", "鎌倉"))}.'))
        return q

    # ---- Sapporo to Asahikawa (Asahiyama Zoo) ----
    def _ecr_as_nums(c):
        K = 'sapporo-asahikawa'
        nb = _ecr_re(r'每天 ([\d～]+) 班', c['O'](K, 'bus_asahikawa').get('freq'))
        zf = c['FL'](K, 'zoo_bus', '旭川')
        ap = c['disc'](K, 'Furano')
        return dict(
            jr=c['R'](K, 'jr_ltd', 'sapporo', 'asahikawa'), bs=c['R'](K, 'bus_asahikawa', 'sapporo_bus', 'asahikawa_bus'),
            loc=c['R'](K, 'jr_local', 'sapporo', 'asahikawa'),
            njr=_ecr_n(r'每天 (\d+) 班', c['O'](K, 'jr_ltd').get('freq')),
            nbs=nb.replace('～', ' to ') if nb else None,
            zb=_ecr_n(r'動物園線巴士 ([\d,]+) 日圓', (c['R'](K, 'jr_ltd', 'sapporo', 'zoo') or {}).get('fare_note')),
            zf=zf, zback=_ecr_re(r'回程動物園末班 (\d+:\d+)', (zf or {}).get('last_note')),
            zwinter='冬季' in ((zf or {}).get('last_note') or ''),
            znoic='不能用' in (c['O'](K, 'zoo_bus').get('ic_note') or ''),
            ap=ap if ap and ap.get('price') else None, apd=_ecr_n(r'連續 (\d+) 天', (ap or {}).get('valid')),
            ap_adv='事先購買' in ((ap or {}).get('price_text') or ''),
        )

    def _ecr_as_lede(c):
        return ('There are three ways from Sapporo to Asahikawa: a JR limited express, a highway bus or local trains. For '
                'Asahiyama Zoo, go to Asahikawa first and change to the zoo bus outside Asahikawa Station. Every number comes '
                "from the operator's own site or official timetable.")

    def _ecr_as_picks(c):
        K = 'sapporo-asahikawa'
        n = _ecr_as_nums(c)
        jr, bs, loc = n['jr'], n['bs'], n['loc']
        out = [
            f'<b>Fastest</b>: JR Limited Express Lilac or Kamui, {c["fare"](K, "jr_ltd", "sapporo", "asahikawa")} (fare plus reserved-seat '
            f'limited express ticket), {c["mins"](K, "jr_ltd", "sapporo", "asahikawa")}'
            + (f', {n["njr"]} trains a day' if n['njr'] else '') + '; all seats are reserved.',
            f'<b>Cheapest</b>: the highway bus Kosoku Asahikawa-go, {c["fare"](K, "bus_asahikawa", "sapporo_bus", "asahikawa_bus")}, '
            f'{c["mins"](K, "bus_asahikawa", "sapporo_bus", "asahikawa_bus")}' + (f', {n["nbs"]} buses a day' if n['nbs'] else '')
            + '; board outside Sapporo Station, no seat reservations.',
            f'<b>Local trains</b> cost only the fare, {c["fare"](K, "jr_local", "sapporo", "asahikawa")}, but take '
            f'{c["mins"](K, "jr_local", "sapporo", "asahikawa")} with a change at Iwamizawa; '
            + (f'that\'s {_ecr_yen(loc["fare"] - bs["fare"])} more than the bus, and slower.'
               if loc and bs and loc.get('fare') and bs.get('fare') and loc['fare'] > bs['fare'] else 'they take much longer.'),
        ]
        if n['zb']:
            zf = n['zf']
            out.append(f'<b>On to Asahiyama Zoo</b>: change at stop 6 outside Asahikawa Station to the Asahikawa Denki Kido bus, '
                       f'{_ecr_yen(n["zb"])}'
                       + ((f'; {"in winter " if n["zwinter"] else ""}it leaves Asahikawa Station {_ecr_last(zf, "first")} to {_ecr_last(zf)}')
                          if zf else '')
                       + (f', and the last bus back from the zoo is at {n["zback"]}' if n['zback'] else '') + '.'
                       + (' Suica and Kitaca can\'t be used on this bus.' if n['znoic'] else ''))
        out.append(f'<b>Last trains</b>: the last JR limited express from Sapporo to Asahikawa leaves at '
                   f'{_ecr_last(c["FL"](K, "jr_ltd", "札幌"))}, and from Asahikawa back to Sapporo at {_ecr_last(c["FL"](K, "jr_ltd", "旭川"))}; '
                   f'the last highway bus from Asahikawa to Sapporo leaves at {_ecr_last(c["FL"](K, "bus_asahikawa", "旭川"))}.')
        if n['ap'] and jr and jr.get('fare'):
            p, rt = n['ap']['price'], jr['fare'] * 2
            out.append(f'<b>Visiting Japan on a non-Japanese passport</b>: the Sapporo-Furano Area Pass is {_ecr_yen(p)}'
                       + (' bought in advance' if n['ap_adv'] else '') + (f' ({n["apd"]} consecutive days)' if n['apd'] else '')
                       + f'; a JR limited express return trip is {_ecr_yen(rt)}'
                       + (', so one return trip already covers it.' if rt >= p else
                          ', so one return trip alone doesn\'t cover it; it pays off if you also ride another leg, to Furano for example.'))
        return out

    def _ecr_as_faq(c):
        K = 'sapporo-asahikawa'
        z1, z2 = c['R'](K, 'jr_ltd', 'sapporo', 'zoo'), c['R'](K, 'bus_asahikawa', 'sapporo_bus', 'zoo')
        CO = _ecr_E['corridors'][K]['options']
        q = [
            ('How long does it take from Sapporo to Asahikawa?',
             f'JR limited express {c["mins"](K, "jr_ltd", "sapporo", "asahikawa")}; highway bus Kosoku Asahikawa-go '
             f'{c["mins"](K, "bus_asahikawa", "sapporo_bus", "asahikawa_bus")}, longer when snow slows traffic; local trains '
             f'{c["mins"](K, "jr_local", "sapporo", "asahikawa")}.'),
            ('What is the cheapest way from Sapporo to Asahikawa?',
             f'The highway bus Kosoku Asahikawa-go, {c["fare"](K, "bus_asahikawa", "sapporo_bus", "asahikawa_bus")}. The JR limited '
             f'express is {c["fare"](K, "jr_ltd", "sapporo", "asahikawa")} and local trains {c["fare"](K, "jr_local", "sapporo", "asahikawa")}.'),
        ]
        if z1 and z2 and z1.get('fare') and z2.get('fare'):
            q.append(('How do I get from Sapporo to Asahiyama Zoo?',
                      f'Go to Asahikawa first, then change to the zoo bus outside Asahikawa Station. JR limited express plus the bus is '
                      f'{_ecr_yen(z1["fare"])} in total; highway bus plus the zoo bus is {_ecr_yen(z2["fare"])}. The total time depends on '
                      'how long you wait for the zoo bus at Asahikawa Station.'))
        if c['O'](K, 'zoo_bus').get('ic_note') and (CO.get('zoo_bus') or {}).get('ic_note'):
            q.append(('Can I use Suica on the Asahiyama Zoo bus?', _ecr_cap(CO['zoo_bus']['ic_note'])))
        if c['O'](K, 'bus_asahikawa').get('ic_note') and (CO.get('bus_asahikawa') or {}).get('ic_note'):
            q.append(('Can I use an IC card on the Kosoku Asahikawa-go?', _ecr_cap(CO['bus_asahikawa']['ic_note'])))
        q.append(('What time is the last train or bus from Asahikawa back to Sapporo?',
                  f'The last JR limited express leaves at {_ecr_last(c["FL"](K, "jr_ltd", "旭川"))}; the last highway bus leaves at '
                  f'{_ecr_last(c["FL"](K, "bus_asahikawa", "旭川"))}.'))
        return q

    # ---- Fukuoka to Dazaifu ----
    def _ecr_dz_nums(c):
        K = 'fukuoka-dazaifu'
        sk = c['disc'](K, '散策')
        dp = c['disc'](K, '1DAY')
        tn = c['O'](K, 'tabito').get('notes')
        return dict(
            nt=c['R'](K, 'nishitetsu', 'tenjin'), tb=c['R'](K, 'tabito', 'hakata_bt'),
            jb=_ecr_n(r'太宰府段 ([\d,]+) 日圓', (c['R'](K, 'jr_bus', 'hakata_jr') or {}).get('fare_note')),
            fl=_ecr_n(r'博多巴士總站 (\d+) 樓 \d+ 號乘車處', tn), pf=_ecr_n(r'博多巴士總站 \d+ 樓 (\d+) 號乘車處', tn),
            sk=sk if sk and sk.get('price') else None, dp=dp if dp and dp.get('price') else None,
            tbw=c['FL'](K, 'tabito', '博多'), tbe=c['FL'](K, 'tabito', '博多', '土休日'),
            ic=c['O'](K, 'nishitetsu').get('ic_ok') == 'yes',
        )

    _ecr_LAB = {'seat': 'Seats: ', 'buy': 'Where to buy: '}

    def _ecr_low(t):
        # 標籤後面接的句子首字改小寫（JR、ICOCA 這類全大寫開頭的不動）
        return t[:1].lower() + t[1:] if len(t) > 1 and t[1].islower() else t

    def _ecr_ord(n):
        return f'{n}{"st" if n == 1 else "nd" if n == 2 else "rd" if n == 3 else "th"}'

    def _ecr_dz_lede(c):
        return ("Which way to Dazaifu depends on where you're staying: near Tenjin, take the Nishitetsu train; near Hakata, take "
                'the direct Tabito bus. The bus runs only in the daytime, so in the evening the train is the only way back. Every '
                "number comes from the operator's own site or official timetable.")

    def _ecr_dz_picks(c):
        K = 'fukuoka-dazaifu'
        n = _ecr_dz_nums(c)
        tb, tbw, tbe, nt = n['tb'], n['tbw'], n['tbe'], n['nt']
        out = [
            f'<b>From Tenjin</b>: the Nishitetsu train, {c["fare"](K, "nishitetsu", "tenjin")}, {c["mins"](K, "nishitetsu", "tenjin")}; most '
            'trains need a change to the Dazaifu Line at Nishitetsu Futsukaichi'
            + ('. Suica and other transit IC cards are accepted.' if n['ic'] else '.'),
            f'<b>From Hakata</b>: the direct Tabito bus, {c["fare"](K, "tabito", "hakata_bt")}'
            + (f' ({_ecr_yen(tb["fare_ic"])} by IC card or contactless credit card)' if tb and tb.get('fare_ic') else '')
            + f', {c["mins"](K, "tabito", "hakata_bt")}, no change; board at '
            + (f'platform {n["pf"]} on the {_ecr_ord(n["fl"])} floor of ' if n['fl'] and n['pf'] else '') + 'Hakata Bus Terminal. '
            + (f'It runs only in the daytime: on weekdays from {_ecr_last(tbw, "first")} to {_ecr_last(tbw)}'
               + (f', on weekends and holidays until {_ecr_last(tbe)}' if tbe else '') + '.' if tbw else 'It runs only in the daytime.'),
        ]
        if n['jb']:
            out.append(f'<b>With a JR Pass</b>: take the JR Kagoshima Main Line to Futsukaichi, then a Nishitetsu bus '
                       f'({_ecr_yen(n["jb"])} for the bus).')
        out.append(f'<b>Last trips back</b>: the last Nishitetsu train from Dazaifu to Tenjin leaves at '
                   f'{_ecr_last(c["FL"](K, "nishitetsu", "太宰府"))} on weekdays; the last Tabito back to Hakata leaves at '
                   f'{_ecr_last(c["FL"](K, "tabito", "太宰府"))} on weekdays and {_ecr_last(c["FL"](K, "tabito", "太宰府", "土休日"))} '
                   'on weekends and holidays.')
        if n['sk'] and nt and nt.get('fare'):
            p, rt = n['sk']['price'], nt['fare'] * 2
            out.append(f'<b>Dazaifu Sansaku Ticket</b>, {_ecr_yen(p)}: a round-trip train ticket between Tenjin and Dazaifu plus an '
                       f'umegae-mochi voucher; '
                       + (f'that\'s {_ecr_yen(p - rt)} more than buying the return trip separately ({_ecr_yen(rt)}).' if p > rt else
                          f'that\'s {_ecr_yen(rt - p)} less than buying the return trip separately ({_ecr_yen(rt)}).' if p < rt else
                          f'the same as buying the return trip separately ({_ecr_yen(rt)}).'))
        return out

    def _ecr_dz_faq(c):
        K = 'fukuoka-dazaifu'
        n = _ecr_dz_nums(c)
        CO = _ecr_E['corridors'][K]
        nt, sk, dp = n['nt'], n['sk'], n['dp']
        q = [
            ('How do I get from Hakata to Dazaifu?',
             f'From Hakata Bus Terminal, take the direct Tabito bus: {c["fare"](K, "tabito", "hakata_bt")}, '
             f'{c["mins"](K, "tabito", "hakata_bt")}, no change. Or go to Tenjin and take the Nishitetsu train: '
             f'{c["fare"](K, "nishitetsu", "tenjin")}, {c["mins"](K, "nishitetsu", "tenjin")}.'),
            ('Do I need to change trains from Tenjin to Dazaifu?',
             ((CO['options'].get('nishitetsu') or {}).get('freq') if c['O'](K, 'nishitetsu').get('freq') else '')
             or 'Most trains need a change at Nishitetsu Futsukaichi.'),
            ('What time is the last train or bus from Dazaifu back to Fukuoka?',
             f'On weekdays the last Nishitetsu train leaves at {_ecr_last(c["FL"](K, "nishitetsu", "太宰府"))} (change at Futsukaichi); '
             f'the last Tabito bus leaves at {_ecr_last(c["FL"](K, "tabito", "太宰府"))} on weekdays, so in the evening the train is the '
             'only way back.'),
            ('Can I use Suica on the Nishitetsu train?',
             (_ecr_cap(CO['options']['nishitetsu']['ic_note']) if c['O'](K, 'nishitetsu').get('ic_note')
              and (CO['options'].get('nishitetsu') or {}).get('ic_note') else "This isn't confirmed yet.")),
        ]
        if sk and nt and nt.get('fare'):
            p, rt = sk['price'], nt['fare'] * 2
            q.append(('What does the Dazaifu Sansaku Ticket include?',
                      f'It costs {_ecr_yen(p)} and includes a round-trip train ticket between Tenjin and Dazaifu, one umegae-mochi '
                      f'voucher and discount coupons for places around Dazaifu. Buying the return trip separately is {_ecr_yen(rt)}, '
                      + (f'a difference of {_ecr_yen(p - rt)}.' if p > rt else
                         f'so the Sansaku Ticket is {_ecr_yen(rt - p)} cheaper.' if p < rt else 'the same price.')))
        dpt = (CO.get('discounts') or {}).get((dp or {}).get('name'), {})
        if dp and dpt.get('note') and dp.get('note'):
            q.append(('Does the FUKUOKA 1DAY PASS cover Dazaifu?', f'Yes, it costs {_ecr_yen(dp["price"])}. {dpt["note"]}'))
        return q

    # ---- Fukuoka to Yufuin ----
    def _ecr_yf_nums(c):
        K = 'fukuoka-yufuin'
        rp = c['disc'](K, 'KYUSHU') or c['disc'](K, '九州鐵路')
        return dict(
            yn=_ecr_n(r'每天 (\d+) 往返', c['O'](K, 'yufuinnomori').get('freq')),
            yfs=_ecr_n(r'坐指定席是 ([\d,]+) 日圓', (c['R'](K, 'yufu', 'hakata') or {}).get('fare_note')),
            bn=_ecr_n(r'每天 (\d+) 往返', c['O'](K, 'bus_yufuin').get('freq')),
            bw=_ecr_n(r'WEB 早割 7 是 ([\d,]+) 日圓', (c['R'](K, 'bus_yufuin', 'hakata_bt') or {}).get('fare_note')),
            rp=rp if rp and rp.get('price') else None,
            rpd=_ecr_n(r'(\d+) 天大人', (rp or {}).get('price_text')),
            rpfee=_ecr_n(r'每段另收 ([\d,]+) 日圓', (rp or {}).get('note')),
            ym=c['R'](K, 'yufuinnomori', 'hakata'),
        )

    def _ecr_yf_lede(c):
        return ('There are three ways from Hakata to Yufuin: the Yufuin no Mori sightseeing train, the regular Limited Express '
                'Yufu and a highway bus. Both the Yufuin no Mori and the bus need booking. Every number comes from the '
                "operator's own site or official timetable.")

    def _ecr_yf_picks(c):
        K = 'fukuoka-yufuin'
        n = _ecr_yf_nums(c)
        out = [
            f'<b>For the sightseeing train</b>: Limited Express Yufuin no Mori, {c["fare"](K, "yufuinnomori", "hakata")}, '
            f'{c["mins"](K, "yufuinnomori", "hakata")}' + (f', {n["yn"]} round trips a day' if n['yn'] else '')
            + '; all seats are reserved, so book ahead.',
            f'<b>Regular limited express</b>: the Yufu, {c["fare"](K, "yufu", "hakata")} unreserved'
            + (f' or {_ecr_yen(n["yfs"])} reserved' if n['yfs'] else '') + f', {c["mins"](K, "yufu", "hakata")}.',
            f'<b>Cheapest</b>: the highway bus Yufuin-go, {c["fare"](K, "bus_yufuin", "hakata_bt")}'
            + (f' ({_ecr_yen(n["bw"])} with the Web Hayawari 7 early-booking fare)' if n['bw'] else '')
            + f', {c["mins"](K, "bus_yufuin", "hakata_bt")}' + (f', {n["bn"]} round trips a day' if n['bn'] else '')
            + '; booking required.',
            f'<b>Last trips back</b>: from Yufuin, the last Yufuin no Mori leaves at {_ecr_last(c["FL"](K, "yufuinnomori", "由布院"))}, '
            f'the last Yufu at {_ecr_last(c["FL"](K, "yufu", "由布院"))} and the last highway bus at '
            f'{_ecr_last(c["FL"](K, "bus_yufuin", "由布院"))}.',
        ]
        ym = n['ym']
        if n['rp'] and ym and ym.get('fare'):
            p, rt = n['rp']['price'], ym['fare'] * 2
            out.append(f'<b>Visiting Japan as a short-term tourist</b>: the JR KYUSHU RAIL PASS (Northern Kyushu Area) is {_ecr_yen(p)}'
                       + (f' for {n["rpd"]} days' if n['rpd'] else '') + f'; a Yufuin no Mori return trip is {_ecr_yen(rt)}'
                       + (', so one return trip already covers it' if rt >= p else '')
                       + '. Booking the Yufuin no Mori online in advance costs '
                       + (f'{_ecr_yen(n["rpfee"])} extra per journey' if n['rpfee'] else 'an extra fee per journey')
                       + '; see Discount tickets below.')
        return out

    def _ecr_yf_faq(c):
        K = 'fukuoka-yufuin'
        CO = _ecr_E['corridors'][K]['options']

        def both(key, a, b):
            o, t = c['O'](K, key), CO.get(key) or {}
            ps = [_ecr_LAB[f] + _ecr_low(t[f].rstrip('.')) for f in (a, b) if o.get(f) and t.get(f)]
            return ('. '.join(ps) + '.') if ps else "This isn't confirmed yet."
        return [
            ('How do I get from Hakata to Yufuin?',
             f'JR Limited Express Yufuin no Mori {c["fare"](K, "yufuinnomori", "hakata")}, Limited Express Yufu unreserved '
             f'{c["fare"](K, "yufu", "hakata")}, or the highway bus Yufuin-go {c["fare"](K, "bus_yufuin", "hakata_bt")}.'),
            ('How do I book the Yufuin no Mori?', both('yufuinnomori', 'buy', 'seat')),
            ('What time is the last train or bus from Yufuin back to Hakata?',
             f'The last Limited Express Yufu leaves at {_ecr_last(c["FL"](K, "yufu", "由布院"))}, the last Yufuin no Mori at '
             f'{_ecr_last(c["FL"](K, "yufuinnomori", "由布院"))} and the last highway bus at {_ecr_last(c["FL"](K, "bus_yufuin", "由布院"))}.'),
            ('Do I need to book the Yufuin-go highway bus?', both('bus_yufuin', 'seat', 'buy')),
        ]

    # ---- Nagoya to Takayama ----
    def _ecr_ty_nums(c):
        K = 'nagoya-takayama'
        tp = c['disc'](K, '高山・北陸')
        return dict(
            hx=_ecr_n(r'特急券（普通車指定席，通常期）([\d,]+) 日圓', (c['R'](K, 'hida', 'nagoya') or {}).get('fare_note')),
            hn=_ecr_n(r'名古屋往高山每天 (\d+) 班', c['O'](K, 'hida').get('freq')),
            bn=_ecr_n(r'往高山每天 (\d+) 班', c['O'](K, 'bus_takayama').get('freq')),
            bw=_ecr_n(r'網路價 ([\d,]+) 日圓', (c['R'](K, 'bus_takayama', 'meitetsu_bc') or {}).get('fare_note')),
            tp=tp if tp and tp.get('price') else None, tpd=_ecr_n(r'連續 (\d+) 天', (tp or {}).get('valid')),
            tp_skg='白川鄉' in ((tp or {}).get('note') or ''),
        )

    def _ecr_ty_lede(c):
        return ('There are two ways from Nagoya to Takayama, the JR Limited Express Hida and a highway bus, and neither needs a '
                'change. The bus is cheaper but needs booking; the Hida is faster. Every number comes from the operator\'s own '
                'site or official timetable.')

    def _ecr_ty_picks(c):
        K = 'nagoya-takayama'
        n = _ecr_ty_nums(c)
        out = [
            f'<b>By train</b>: JR Limited Express Hida, {c["mins"](K, "hida", "nagoya")}' + (f', {n["hn"]} trains a day' if n['hn'] else '')
            + (f'; the reserved-seat limited express ticket is {_ecr_yen(n["hx"])}, and the fare is extra' if n['hx'] else '') + '.',
            f'<b>By bus</b>: the Takayama to Nagoya highway bus, {c["fare"](K, "bus_takayama", "meitetsu_bc")}'
            + (f' ({_ecr_yen(n["bw"])} online)' if n['bw'] else '')
            + f', {c["mins"](K, "bus_takayama", "meitetsu_bc")} from Meitetsu Bus Center' + (f', {n["bn"]} buses a day' if n['bn'] else '')
            + '; all seats are reserved, so book ahead.',
            f'<b>Last trips back</b>: the last Hida from Takayama to Nagoya leaves at {_ecr_last(c["FL"](K, "hida", "高山"))}; the last '
            f'highway bus at {_ecr_last(c["FL"](K, "bus_takayama", "高山"))}.',
        ]
        if n['tp']:
            out.append(f'<b>Visiting Japan as a short-term tourist</b>: the Takayama-Hokuriku Area Tourist Pass is {_ecr_yen(n["tp"]["price"])}'
                       + (f' ({n["tpd"]} consecutive days)' if n['tpd'] else '')
                       + (' and also covers Nohi Bus routes to Shirakawa-go' if n['tp_skg'] else '')
                       + '; if you\'re going on to Shirakawa-go or Kanazawa, see Discount tickets below.')
        return out

    def _ecr_ty_faq(c):
        K = 'nagoya-takayama'
        n = _ecr_ty_nums(c)
        CO = _ecr_E['corridors'][K]['options']
        bo, bt = c['O'](K, 'bus_takayama'), CO.get('bus_takayama') or {}
        ho, ht = c['O'](K, 'hida'), CO.get('hida') or {}
        bk = [_ecr_LAB[f] + _ecr_low(bt[f].rstrip('.')) for f in ('seat', 'buy') if bo.get(f) and bt.get(f)]
        q = [
            ('How long does it take from Nagoya to Takayama?',
             f'JR Limited Express Hida {c["mins"](K, "hida", "nagoya")}; highway bus {c["mins"](K, "bus_takayama", "meitetsu_bc")} from '
             f'Meitetsu Bus Center and {c["mins"](K, "bus_takayama", "nagoya_bus")} from JR Nagoya Station, and possibly longer in snow.'),
            ('How much is it from Nagoya to Takayama?',
             f'The highway bus is {c["fare"](K, "bus_takayama", "meitetsu_bc")}. On the Hida, '
             + (f'the reserved-seat limited express ticket is {_ecr_yen(n["hx"])}, and ' if n['hx'] else '')
             + 'you pay the fare on top.'),
            ('What time is the last train or bus from Takayama back to Nagoya?',
             f'The last Hida leaves at {_ecr_last(c["FL"](K, "hida", "高山"))}; the last highway bus leaves at '
             f'{_ecr_last(c["FL"](K, "bus_takayama", "高山"))}.'),
            ('Do I need to book the highway bus?',
             ('. '.join(bk) + '.') if bk else "This isn't confirmed yet."),
        ]
        if ho.get('seat') and ht.get('seat'):
            q.append(('Does the Hida have unreserved seats?', 'Seats: ' + _ecr_low(ht['seat'].rstrip('.')) + '.'))
        return q

    def _ecr_fle(K, opt, st):
        # 首末班站名完全相符、平日或每天（同中文頁 _cr_fle）
        return next((x for x in _ECR[K]['first_last'] if x['opt'] == opt and x['from_station'] == st
                     and x['day'] in ('平日', '每天')), None)

    def _ecr_who(x, K):
        # 購買資格：判斷同中文頁 _cr_who；外國旅客票照 who 原文的英文寫，不寫哪國護照
        w = x.get('who') or ''
        if '不限' in w or '任何人' in w:
            return 'Anyone can buy it'
        if '外國' in w or '非日本' in w or '短期' in w or 'visitors' in w or '訪日' in w:
            t = ((_ecr_E['corridors'].get(K) or {}).get('discounts') or {}).get(x['name']) or {}
            return ('Only for ' + _ecr_low(t['who'])) if t.get('who') else ''
        return ''

    def _ecr_dname(K, x):
        t = ((_ecr_E['corridors'].get(K) or {}).get('discounts') or {}).get(x['name']) or {}
        return t.get('name') or x.get('en') or ''

    def _ecr_dfield(K, x, f):
        if not x.get(f):
            return ''
        return (((_ecr_E['corridors'].get(K) or {}).get('discounts') or {}).get(x['name']) or {}).get(f) or ''

    # ---- Sapporo to Otaru ----
    def _ecr_ot_nums(c):
        K = 'sapporo-otaru'
        ap, lo, bs = c['O'](K, 'jr_airport'), c['O'](K, 'jr_local'), c['O'](K, 'bus_otaru')
        dn = re.search(r'札幌往小樽方向以快速身分直通的有 (\d+) 班（札幌 ([\d:]+)～([\d:]+) 發）', ap.get('freq') or '')
        mo = next((d for d in _ECR[K].get('destinations') or [] if d['key'] == 'minami_otaru'), {})
        area_zh = _ecr_re(r'（(.+)）', mo.get('name'))
        area = None
        if area_zh:
            area = ((_ecr_E['corridors'][K].get('destinations') or {}).get(mo['name']) or {}).get('area')
            if not area:
                _en_todo.append(f'城市之間：{K} 目的地「{mo["name"]}」沒有英文，英文頁先不放那一句')
        return dict(
            dn=dn,
            us=_ecr_n(r'uシート 另加 ([\d,]+) 円', (c['R'](K, 'jr_airport', 'sapporo', 'otaru') or {}).get('fare_note')),
            cn=_ecr_n(r'新千歲機場直達小樽一天 (\d+) 班', ap.get('freq')),
            ln=_ecr_n(r'札幌往小樽方向每天 (\d+) 班', lo.get('freq')),
            rt=_ecr_n(r'往返 ([\d,]+) 円', bs.get('notes')),
            area=area,
        )

    def _ecr_ot_lede(c):
        return ('There are two ways from Sapporo to Otaru: JR or the highway bus. On JR, the Rapid Airport and local trains cost '
                'the same and differ only in time; the bus is a little cheaper but slower. For Sakaimachi-dori and the Otaru Music '
                "Box Museum, Minami-Otaru Station is closer. Every number comes from the operator's own site or official timetable.")

    def _ecr_ot_picks(c):
        K = 'sapporo-otaru'
        n = _ecr_ot_nums(c)
        dn = n['dn']
        return [
            f'<b>Fastest</b>: JR Rapid Airport trains running through to Otaru, {c["fare"](K, "jr_airport", "sapporo", "otaru")}, '
            f'{c["mins"](K, "jr_airport", "sapporo", "otaru")}'
            + (f', {dn.group(1)} through trains a day from Sapporo ({dn.group(2)} to {dn.group(3)})' if dn else '')
            + (f'; for a reserved seat, add {_ecr_yen(n["us"])} for the u-Seat' if n['us'] else '') + '.',
            f'<b>Local trains, same fare</b>: {c["fare"](K, "jr_local", "sapporo", "otaru")}, {c["mins"](K, "jr_local", "sapporo", "otaru")}'
            + (f', {n["ln"]} trains a day (including the Airport trains that run through)' if n['ln'] else '')
            + '; just tap in with Suica or another transit IC card.',
            f'<b>Cheapest</b>: the highway bus Kosoku Otaru-go, {c["fare"](K, "bus_otaru", "sapporo", "otaru")}'
            + (f' ({_ecr_yen(n["rt"])} return)' if n['rt'] else '')
            + f', {c["mins"](K, "bus_otaru", "sapporo", "otaru")}; board outside Sapporo Station.',
            f'<b>Straight from New Chitose Airport</b>: JR through trains to Otaru, {c["fare"](K, "jr_airport", "new_chitose", "otaru")}, '
            f'{c["mins"](K, "jr_airport", "new_chitose", "otaru")}' + (f', {n["cn"]} trains a day' if n['cn'] else '') + '.',
            f'<b>Last trips</b>: the last train from Sapporo to Otaru leaves at {_ecr_last(c["FL"](K, "jr_local", "札幌"))}; from Otaru '
            f'back to Sapporo, the last JR train leaves at {_ecr_last(c["FL"](K, "jr_local", "小樽"))} and the last highway bus at '
            f'{_ecr_last(c["FL"](K, "bus_otaru", "小樽"))}.',
        ]

    def _ecr_ot_faq(c):
        K = 'sapporo-otaru'
        n = _ecr_ot_nums(c)
        aq = c['disc'](K, '水族館')
        mo_r, ot_r = c['R'](K, 'jr_local', 'sapporo', 'minami_otaru'), c['R'](K, 'jr_local', 'sapporo', 'otaru')
        same = mo_r and ot_r and mo_r.get('fare') is not None and mo_r.get('fare') == ot_r.get('fare')
        q = [
            ('Should I take JR or the bus from Sapporo to Otaru?',
             f'JR is {c["fare"](K, "jr_local", "sapporo", "otaru")}: {c["mins"](K, "jr_airport", "sapporo", "otaru")} on the Rapid Airport, '
             f'{c["mins"](K, "jr_local", "sapporo", "otaru")} on a local train. The highway bus Kosoku Otaru-go is '
             f'{c["fare"](K, "bus_otaru", "sapporo", "otaru")}, {c["mins"](K, "bus_otaru", "sapporo", "otaru")}: cheaper but slower, and '
             'bus times are timetable times, so bad road conditions can make the trip longer.'),
            ('Should I get off at Otaru or Minami-Otaru?',
             (f'Minami-Otaru Station is closer to {n["area"]}. ' if n['area'] else '')
             + f'JR from Sapporo to Minami-Otaru is {c["fare"](K, "jr_local", "sapporo", "minami_otaru")}, '
             f'{c["mins"](K, "jr_airport", "sapporo", "minami_otaru")} on the Rapid Airport'
             + (', the same fare as to Otaru Station.' if same else '.')),
            ('Can I go straight from New Chitose Airport to Otaru?',
             f'Yes. Some JR Rapid Airport trains run through to Otaru: {c["fare"](K, "jr_airport", "new_chitose", "otaru")}, '
             f'{c["mins"](K, "jr_airport", "new_chitose", "otaru")}. Check that the train is bound for Otaru before you board.'),
            ('What time is the last train or bus from Otaru back to Sapporo?',
             f'The last JR train leaves at {_ecr_last(c["FL"](K, "jr_local", "小樽"))}; the last Kosoku Otaru-go leaves at '
             f'{_ecr_last(c["FL"](K, "bus_otaru", "小樽"))}.'),
        ]
        if aq and aq.get('price'):
            nm, va = _ecr_dname(K, aq), _ecr_dfield(K, aq, 'valid')
            if nm and va:
                wm = re.search(r'冬季（(\d{4})/(\d+)/(\d+)～(\d{4})/(\d+)/(\d+) 使用）大人 ([\d,]+) 円.*其他期間大人 ([\d,]+) 円', aq.get('price_text') or '')
                pr = f'costs {_ecr_yen(aq["price"])}'
                if wm:
                    w0 = datetime.date(int(wm.group(1)), int(wm.group(2)), int(wm.group(3)))
                    w1 = datetime.date(int(wm.group(4)), int(wm.group(5)), int(wm.group(6)))
                    _t = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
                    wv, nv = int(wm.group(7).replace(',', '')), int(wm.group(8).replace(',', ''))
                    pr = (f'costs {_ecr_yen(wv)} for adults at the winter price (for use until {_EN_MON[w1.month - 1]} {w1.day}; {_ecr_yen(nv)} after that)' if w0 <= _t <= w1 else
                          f'costs {_ecr_yen(nv)} for adults ({_ecr_yen(wv)} at the winter price, for use from {_EN_MON[w0.month - 1]} {w0.day} to {_EN_MON[w1.month - 1]} {w1.day})' if _t < w0 else
                          f'costs {_ecr_yen(nv)} for adults')
                q.append(('Is there a ticket that includes transport?', f'The {nm} {pr}. {_ecr_cap(va)}.'))
        return q

    # ---- Hiroshima to Miyajima ----
    def _ecr_mj_nums(c):
        K = 'hiroshima-miyajima'
        jn = c['O'](K, 'jr_ferry').get('notes') or ''
        taxs = _ecr_re(r'(上島要另付宮島訪問稅[^。]*。)', jn)
        hd = c['disc'](K, '一日乘車乘船')
        return dict(
            tax=_ecr_n(r'宮島訪問稅 (\d+) 円', (c['R'](K, 'jr_ferry', 'miyajimaguchi') or {}).get('fare_note')),
            jq=_ecr_re(r'土休日快速 ([\d～]+) 分鐘', (c['R'](K, 'jr_sanyo', 'hiroshima_st') or {}).get('transfer_note')),
            jl=_ecr_fle(K, 'jr_ferry', '宮島'), ml=_ecr_fle(K, 'matsudai', '宮島'),
            hd=hd if hd and hd.get('price') else None,
            hr=c['R'](K, 'hiroden', 'hiroshima_st'), fr=c['R'](K, 'matsudai', 'miyajimaguchi'),
            jrpass='JR Pass' in jn,
            taxs=taxs, taxn=_ecr_n(r'宮島訪問稅 (\d+) 円', taxs), taxic='IC' in (taxs or ''),
            rt=_ecr_n(r'往返 ([\d,]+) 円', c['O'](K, 'aqua_heritage').get('notes')),
        )

    def _ecr_mj_lede(c):
        return ('To reach Miyajima, either go to Miyajimaguchi and take a ferry across, or take the direct boat from Peace Memorial '
                'Park. From Hiroshima Station, JR is fastest; from around the Atomic Bomb Dome, the Hiroden streetcar saves you '
                'going back to Hiroshima Station first. Everyone landing on the island pays the Miyajima visitor tax. Every number '
                "comes from the operator's own site or official timetable.")

    def _ecr_mj_picks(c):
        K = 'hiroshima-miyajima'
        n = _ecr_mj_nums(c)
        jl, ml, hd, hr, fr = n['jl'], n['ml'], n['hd'], n['hr'], n['fr']
        jlast, mlast = (jl or {}).get('last'), (ml or {}).get('last')
        jf, mf = c['R'](K, 'jr_ferry', 'miyajimaguchi'), fr
        if jf and mf and jf.get('fare') is not None and jf.get('fare') == mf.get('fare'):
            ferry = f'JR West Miyajima Ferry and Miyajima Matsudai Kisen both charge {_ecr_yen(jf["fare"])}'
        else:
            ferry = (f'JR West Miyajima Ferry charges {_ecr_fare(jf)} and Miyajima Matsudai Kisen {_ecr_fare(mf)}')
        tail = []
        if n['jrpass']:
            tail.append('A JR Pass covers the JR ferry.')
        if jlast and mlast and jlast > mlast:
            tail.append(f'The last boats back from Miyajima are JR at {_ecr_last(jl)} and Matsudai at {_ecr_last(ml)}, '
                        'so take JR in the evening.')
        out = [
            f'<b>From Hiroshima Station</b>: JR Sanyo Line to Miyajimaguchi, {c["fare"](K, "jr_sanyo", "hiroshima_st")}, '
            f'{c["mins"](K, "jr_sanyo", "hiroshima_st")}'
            + (f' ({n["jq"].replace("～", "–")} min by Rapid on weekends and holidays)' if n['jq'] else '')
            + f', then the ferry, {c["fare"](K, "jr_ferry", "miyajimaguchi")}, {c["mins"](K, "jr_ferry", "miyajimaguchi")}'
            + (f'; landing on the island costs another {_ecr_yen(n["tax"])} for the Miyajima visitor tax' if n['tax'] else '') + '.',
            f'<b>From around the Atomic Bomb Dome</b>: Hiroden Line 2 to Hiroden-miyajima-guchi, {c["fare"](K, "hiroden", "genbaku_dome")}, '
            f'{c["mins"](K, "hiroden", "genbaku_dome")}, with the ferry pier right next to the stop; or the World Heritage Sea Route boat '
            f'from Motoyasu Bridge straight to Miyajima, {c["fare"](K, "aqua_heritage", "peace_park")}, {c["mins"](K, "aqua_heritage", "peace_park")}.',
            f'<b>Two ferry companies</b>: {ferry}.' + (' ' + ' '.join(tail) if tail else ''),
            f'<b>Last trips back to Hiroshima</b>: JR from Miyajimaguchi at {_ecr_last(c["FL"](K, "jr_sanyo", "宮島口"))}; Hiroden from '
            f'Hiroden-miyajima-guchi at {_ecr_last(c["FL"](K, "hiroden", "廣電宮島口"))}.',
        ]
        nm = _ecr_dname(K, hd) if hd else ''
        if hd and nm and hr and hr.get('fare') and fr and fr.get('fare'):
            single = hr['fare'] * 2 + fr['fare'] * 2 + int(n['tax'] or 0)
            df = hd['price'] - single
            out.append(f'<b>{_ecr_es(nm)}</b>, {_ecr_yen(hd["price"])}: all Hiroden lines plus a Matsudai Kisen return trip and the '
                       f'Miyajima visitor tax; riding only Hiroden and the Matsudai ferry to Miyajima and back costs {_ecr_yen(single)} '
                       'bought separately'
                       + (f', so the pass costs {_ecr_yen(df)} more and pays off if you take one more Hiroden ride in the city that day.'
                          if 0 < df < hr['fare'] else
                          f', so the pass saves {_ecr_yen(-df)}.' if df < 0 else f', so the pass costs {_ecr_yen(df)} more.' if df > 0 else ', the same price.'))
        return out

    def _ecr_mj_faq(c):
        K = 'hiroshima-miyajima'
        n = _ecr_mj_nums(c)
        if n['taxs'] and n['taxn']:
            tax_a = (f'Each person pays {_ecr_yen(n["taxn"])} every time they land on the island. You pay it together with your ferry '
                     'ticket' + (', and if you go through the ferry gate with a transit IC card, the tax is deducted along with the fare.'
                                 if n['taxic'] else '.'))
        else:
            tax_a = 'Everyone landing on the island pays the Miyajima visitor tax; you pay it together with your ferry ticket.'
        return [
            ('What is the fastest way from Hiroshima to Miyajima?',
             f'From Hiroshima Station, take the JR Sanyo Line to Miyajimaguchi ({c["mins"](K, "jr_sanyo", "hiroshima_st")}), then the '
             f'ferry ({c["mins"](K, "jr_ferry", "miyajimaguchi")}). From Peace Memorial Park, take the World Heritage Sea Route boat '
             f'straight across, {c["mins"](K, "aqua_heritage", "peace_park")}.'),
            ('How do I pay the Miyajima visitor tax?', tax_a),
            ('Can I use a JR Pass on the Miyajima ferry?',
             'Yes, on the JR West Miyajima Ferry; the Miyajima visitor tax is extra.' if n['jrpass'] else "This isn't confirmed yet."),
            ('How much is the World Heritage Sea Route boat?',
             f'{_ecr_cap(c["fare"](K, "aqua_heritage", "peace_park"))} one way' + (f', {_ecr_yen(n["rt"])} return' if n['rt'] else '')
             + f', {c["mins"](K, "aqua_heritage", "peace_park")}; the Miyajima visitor tax is extra.'),
            ('What time is the last ferry and train back from Miyajima to Hiroshima?',
             f'The last JR ferry leaves Miyajima at {_ecr_last(n["jl"])} and the last Matsudai Kisen boat at {_ecr_last(n["ml"])}; the '
             f'last JR train from Miyajimaguchi to Hiroshima leaves at {_ecr_last(c["FL"](K, "jr_sanyo", "宮島口"))}.'),
        ]

    # ---- Osaka to Kobe ----
    def _ecr_kb_two(c, K, a, b, la, lb, frm, to):
        # 兩家同價就說「都是」，不同價分開寫
        ra, rb = c['R'](K, a, frm, to), c['R'](K, b, frm, to)
        if ra and rb and ra.get('fare') is not None and ra.get('fare') == rb.get('fare'):
            return f'{la} and {lb} both cost {_ecr_yen(ra["fare"])}'
        return f'{la} costs {_ecr_fare(ra)} and {lb} {_ecr_fare(rb)}'

    def _ecr_kb_picks(c):
        K = 'osaka-kobe'
        mp = c['disc'](K, '關西迷你')
        mpv = _ecr_dfield(K, mp, 'valid') if mp else ''
        mpn = _ecr_dname(K, mp) if mp else ''
        who = _ecr_who(mp, K) if mp else ''
        return [
            f'<b>Fastest</b>: the JR Special Rapid from Osaka to Sannomiya, {c["fare"](K, "jr_kobe", "osaka_umeda", "sannomiya")}, '
            f'{c["mins"](K, "jr_kobe", "osaka_umeda", "sannomiya")}.',
            f'<b>Cheapest</b>: from Osaka-umeda to Kobe-sannomiya, '
            + _ecr_kb_two(c, K, 'hankyu_kobe', 'hanshin_main', 'Hankyu', 'Hanshin', 'osaka_umeda', 'sannomiya')
            + f'; the Hankyu Limited Express takes {c["mins"](K, "hankyu_kobe", "osaka_umeda", "sannomiya")}, Hanshin '
            f'{c["mins"](K, "hanshin_main", "osaka_umeda", "sannomiya")}. The two companies\' Umeda stations are separate stations.',
            f'<b>To Motomachi and Nankinmachi (Chinatown)</b>: Hanshin runs direct to Motomachi, '
            f'{c["fare"](K, "hanshin_main", "osaka_umeda", "motomachi")}, {c["mins"](K, "hanshin_main", "osaka_umeda", "motomachi")}; '
            'the JR Special Rapid doesn\'t stop at Motomachi, so change at Sannomiya.',
            f'<b>Staying in Namba</b>: the Hanshin Namba Line Rapid Express runs direct to Kobe-sannomiya, '
            f'{c["fare"](K, "hanshin_namba", "namba", "sannomiya")}, {c["mins"](K, "hanshin_namba", "namba", "sannomiya")}.',
            f'<b>Shinkansen</b> from Shin-Osaka to Shin-Kobe: {c["fare"](K, "jr_shinkansen", "shin_osaka", "shin_kobe")}, '
            f'{c["mins"](K, "jr_shinkansen", "shin_osaka", "shin_kobe")}; Shin-Kobe is a different station from Sannomiya.',
            f'<b>Last trains back to Osaka</b>: JR from Sannomiya at {_ecr_last(c["FL"](K, "jr_kobe", "三ノ宮"))}, Hankyu from '
            f'Kobe-sannomiya at {_ecr_last(c["FL"](K, "hankyu_kobe", "神戸三宮"))} and Hanshin from Kobe-sannomiya at '
            f'{_ecr_last(c["FL"](K, "hanshin_main", "神戸三宮"))}.',
            (f'<b>{_ecr_es(mpn)}</b>, {_ecr_yen(mp["price"])}: {_ecr_low(_ecr_es(mpv))}.' + (f' {_ecr_es(who)}.' if who else '')
             if mp and mp.get('price') and mpn and mpv else ''),
        ]

    def _ecr_kb_faq(c):
        K = 'osaka-kobe'
        return [
            ('What is the cheapest way from Osaka to Kobe?',
             f'Hankyu or Hanshin, {c["fare"](K, "hankyu_kobe", "osaka_umeda", "sannomiya")} from Osaka-umeda to Kobe-sannomiya; JR is '
             f'{c["fare"](K, "jr_kobe", "osaka_umeda", "sannomiya")}.'
             if (c['R'](K, 'hankyu_kobe', 'osaka_umeda', 'sannomiya') or {}).get('fare') == (c['R'](K, 'hanshin_main', 'osaka_umeda', 'sannomiya') or {}).get('fare')
             else _ecr_kb_two(c, K, 'hankyu_kobe', 'hanshin_main', 'Hankyu', 'Hanshin', 'osaka_umeda', 'sannomiya')
             + f' from Osaka-umeda to Kobe-sannomiya; JR is {c["fare"](K, "jr_kobe", "osaka_umeda", "sannomiya")}.'),
            ('How long does it take from Osaka to Kobe?',
             f'JR Special Rapid from Osaka to Sannomiya: {c["mins"](K, "jr_kobe", "osaka_umeda", "sannomiya")}; Hankyu Limited Express: '
             f'{c["mins"](K, "hankyu_kobe", "osaka_umeda", "sannomiya")}.'),
            ('Which station should I use for Nankinmachi?',
             f'Motomachi. Hanshin runs direct to Motomachi for {c["fare"](K, "hanshin_main", "osaka_umeda", "motomachi")}; the JR '
             f'Special Rapid doesn\'t stop at Motomachi, so change at Sannomiya ({c["mins"](K, "jr_kobe", "osaka_umeda", "motomachi")}).'),
            ('Is Shin-Kobe the same station as Sannomiya?',
             'No. The Shinkansen stops at Shin-Kobe, which is a different station from Sannomiya.'),
            ('How do I get from Namba to Kobe?',
             f'The Hanshin Namba Line Rapid Express runs direct to Kobe-sannomiya, {c["fare"](K, "hanshin_namba", "namba", "sannomiya")}, '
             f'{c["mins"](K, "hanshin_namba", "namba", "sannomiya")}; other trains need a change at Amagasaki.'),
            ('What time is the last train from Kobe back to Osaka?',
             f'The last JR train leaves Sannomiya at {_ecr_last(c["FL"](K, "jr_kobe", "三ノ宮"))}; from Kobe-sannomiya, the last Hankyu '
             f'leaves at {_ecr_last(c["FL"](K, "hankyu_kobe", "神戸三宮"))} and the last Hanshin at '
             f'{_ecr_last(c["FL"](K, "hanshin_main", "神戸三宮"))}.'),
        ]

    # ---- Kyoto to Arashiyama ----
    def _ecr_ar_nums(c):
        K = 'kyoto-arashiyama'
        rd = c['disc'](K, '嵐電 1 日')
        return dict(
            jq=_ecr_re(r'快速、Ｅ快速 ([\d～]+) 分鐘', (c['R'](K, 'jr_sagano', 'kyoto_st') or {}).get('transfer_note')),
            rd=rd if rd and rd.get('price') else None, rdn=_ecr_dname(K, rd) if rd else '',
            rr=c['R'](K, 'randen', 'shijo_omiya'),
            bus_we='土曜與休日' in (c['O'](K, 'city_bus_28').get('notes') or ''),
        )

    def _ecr_ar_lede(c):
        return ('Arashiyama has three stations: JR Saga-Arashiyama, Randen Arashiyama and Hankyu Arashiyama. From Kyoto Station, '
                'take JR; from Kawaramachi or Karasuma, take Hankyu; from Shijo-Omiya or around Kitano Tenmangu, take the Randen '
                "tram. Every number comes from the operator's own site or official timetable.")

    def _ecr_ar_picks(c):
        K = 'kyoto-arashiyama'
        n = _ecr_ar_nums(c)
        out = [
            f'<b>From Kyoto Station</b>: JR Sagano Line to Saga-Arashiyama, {c["fare"](K, "jr_sagano", "kyoto_st")}, '
            f'{c["mins"](K, "jr_sagano", "kyoto_st")}' + (f' ({n["jq"].replace("～", "–")} min by Rapid)' if n['jq'] else '') + '.',
            f'<b>From Kawaramachi or Karasuma</b>: Hankyu Kyoto Line to Katsura, then change to the Arashiyama Line, '
            f'{c["fare"](K, "hankyu_arashiyama", "kawaramachi")}, {c["mins"](K, "hankyu_arashiyama", "kawaramachi")}, arriving at Hankyu '
            'Arashiyama Station.',
            f'<b>From Shijo-Omiya</b>: the Randen tram runs direct to Randen Arashiyama Station (in front of Tenryu-ji), '
            f'{c["fare"](K, "randen", "shijo_omiya")}, {c["mins"](K, "randen", "shijo_omiya")}.',
            f'<b>City Bus 28</b>: direct from Kyoto Station to Arashiyama, {c["fare"](K, "city_bus_28", "kyoto_st")}, '
            f'{c["mins"](K, "city_bus_28", "kyoto_st")}, slower than the train'
            + ('; on weekends and holidays, buses back don\'t stop at the Arashiyama Tenryuji-mae stop' if n['bus_we'] else '') + '.',
            f'<b>Last trains back</b>: JR from Saga-Arashiyama at {_ecr_last(c["FL"](K, "jr_sagano", "嵯峨嵐山"))}, Randen from '
            f'Arashiyama to Shijo-Omiya at {_ecr_last(c["FL"](K, "randen", "嵐山"))}, and the Hankyu Arashiyama Line to Katsura at '
            f'{_ecr_last(c["FL"](K, "hankyu_arashiyama", "嵐山"))} (it only goes as far as Katsura).',
        ]
        rd, rr = n['rd'], n['rr']
        if rd and n['rdn'] and rr and rr.get('fare'):
            k = -(-rd['price'] // rr['fare'])
            out.append(f'<b>{_ecr_es(n["rdn"])}</b>, {_ecr_yen(rd["price"])}; a single ride is {_ecr_yen(rr["fare"])}, so it\'s cheaper '
                       f'if you ride {k} or more times in a day.')
        return out

    def _ecr_ar_faq(c):
        K = 'kyoto-arashiyama'
        n = _ecr_ar_nums(c)
        q = [
            ('How do I get from Kyoto Station to Arashiyama?',
             f'JR Sagano Line to Saga-Arashiyama, {c["fare"](K, "jr_sagano", "kyoto_st")}, {c["mins"](K, "jr_sagano", "kyoto_st")}; or City '
             f'Bus 28 direct to Arashiyama, {c["fare"](K, "city_bus_28", "kyoto_st")}, {c["mins"](K, "city_bus_28", "kyoto_st")}.'),
            ('How do I get from Kawaramachi to Arashiyama?',
             f'Take the Hankyu Kyoto Line to Katsura and change to the Arashiyama Line: {c["fare"](K, "hankyu_arashiyama", "kawaramachi")}, '
             f'{c["mins"](K, "hankyu_arashiyama", "kawaramachi")}.'),
            ('Arashiyama has three stations. What is the difference?',
             'JR Saga-Arashiyama, Randen Arashiyama (in front of Tenryu-ji) and Hankyu Arashiyama are three separate stations; which '
             'one you use depends on where you start and which line you take.'),
            ('What time is the last train from Arashiyama back to Kyoto?',
             f'The last JR train leaves Saga-Arashiyama at {_ecr_last(c["FL"](K, "jr_sagano", "嵯峨嵐山"))}; the last Randen tram to '
             f'Shijo-Omiya at {_ecr_last(c["FL"](K, "randen", "嵐山"))}; the last Hankyu Arashiyama Line train to Katsura at '
             f'{_ecr_last(c["FL"](K, "hankyu_arashiyama", "嵐山"))} (it only goes as far as Katsura).'),
        ]
        rd, rr = n['rd'], n['rr']
        if rd and n['rdn'] and rr and rr.get('fare'):
            q.append((f'Is the {n["rdn"]} worth it?',
                      f'It costs {_ecr_yen(rd["price"])} and a single ride is {_ecr_yen(rr["fare"])}, so it\'s cheaper if you ride '
                      f'{-(-rd["price"] // rr["fare"])} or more times in a day.'))
        return q

    def _ecr_see(*parts):
        return lambda: ' '.join(p for p in (f() for f in parts) if p)

    def _ecr_s1(pre, items, post='.'):
        # items 只留有英文版的連結，一個都沒有就整句不放
        def f():
            ls = [x for x in (_ecr_link(z, l) for z, l in items) if x]
            if not ls:
                return ''
            return pre + (', '.join(ls[:-1]) + ' and ' + ls[-1] if len(ls) > 1 else ls[0]) + post
        return f

    _ECR_PAGES = [
        dict(url='/tokyo/tokyo-to-kawaguchiko/', corridors=['tokyo-kawaguchiko'],
             title='How to Get from Tokyo to Kawaguchiko (2026): Fuji Excursion vs Highway Bus, Fares, Times and Last Trains',
             h1='Tokyo to Kawaguchiko: Fuji Excursion or highway bus?',
             desc=lambda c: (f'Every way from Tokyo to Lake Kawaguchiko: highway bus from Busta Shinjuku '
                             f'{c["fare"]("tokyo-kawaguchiko", "bus_shinjuku")}, Fuji Excursion '
                             f'{c["fare"]("tokyo-kawaguchiko", "fuji_excursion", to="kawaguchiko")}. Fares, times, departures a day, '
                             'how and when to book the Fuji Excursion, last trips back and passes for foreign visitors.'),
             lede=_ecr_kw_lede, main_to={'kawaguchiko'},
             groups=[('tokyo-kawaguchiko', 'From Shinjuku', {'shinjuku_jr', 'busta'}),
                     ('tokyo-kawaguchiko', 'From Tokyo Station', {'tokyo'}),
                     ('tokyo-kawaguchiko', 'From Shibuya', {'shibuya'}),
                     ('tokyo-kawaguchiko', 'From Haneda or Narita Airport', {'hnd', 'nrt'})],
             picks=_ecr_kw_picks, faq=_ecr_kw_faq,
             see_also=_ecr_see(_ecr_s1('Flying in? See ', [('/tokyo/narita-airport-to-city/', 'Narita Airport to Tokyo'),
                                                            ('/tokyo/haneda-airport-to-city/', 'Haneda Airport to central Tokyo')]),
                               _ecr_s1('Another trip from Tokyo: ', [('/tokyo/tokyo-to-nikko/', 'Tokyo to Nikko')]))),
        dict(url='/tokyo/tokyo-to-nikko/', corridors=['tokyo-nikko'],
             title='Tokyo to Nikko Day Trip (2026): SPACIA X vs Kegon vs JR, Fares, Times, Last Trains and NIKKO PASS',
             h1='Tokyo to Nikko: Tobu limited express, JR through train or Shinkansen?',
             desc=lambda c: (f'How to get from Tokyo to Nikko: Tobu Kegon from Asakusa '
                             f'{c["fare"]("tokyo-nikko", "kegon", "asakusa", "tobu_nikko")}, SPACIA X '
                             f'{c["fare"]("tokyo-nikko", "spacia_x", "asakusa", "tobu_nikko")}, the JR-Tobu through train and the '
                             'Shinkansen. Fares, times, first and last trains, whether NIKKO PASS and JR passes cover them, and '
                             'getting from the station to Toshogu.'),
             lede=_ecr_nk_lede, main_to={'tobu_nikko', 'jr_nikko'},
             groups=[('tokyo-nikko', 'From Asakusa (Tobu)', {'asakusa'}),
                     ('tokyo-nikko', 'From Kita-Senju (Tobu)', {'kitasenju'}),
                     ('tokyo-nikko', 'From Shinjuku or Ikebukuro (JR through train)', {'shinjuku', 'ikebukuro'}),
                     ('tokyo-nikko', 'From Tokyo Station (Shinkansen)', {'tokyo'})],
             picks=_ecr_nk_picks, faq=_ecr_nk_faq, extra=_ecr_nk_extra, extra_title='From the station to Toshogu',
             see_also=_ecr_see(_ecr_s1('Another trip from Tokyo: ', [('/tokyo/tokyo-to-kawaguchiko/', 'Tokyo to Kawaguchiko')]),
                               _ecr_s1('Staying into January? See ', [('/japan-winter-illumination/', 'winter illuminations in Japan')]))),
        dict(url='/osaka/osaka-to-kyoto/', corridors=['osaka-kyoto'],
             title='Osaka to Kyoto (2026): Cheapest Train, JR vs Hankyu vs Keihan vs Shinkansen, First and Last Trains',
             h1='Osaka to Kyoto: JR, Hankyu, Keihan or Shinkansen?',
             desc=lambda c: (f'Every way from Osaka to Kyoto: JR Special Rapid {c["fare"]("osaka-kyoto", "jr_special_rapid")}, '
                             f'Hankyu to Kyoto-kawaramachi {c["fare"]("osaka-kyoto", "hankyu_kyoto", to="kawaramachi_gion")}, '
                             f'Keihan to Gion-shijo {c["fare"]("osaka-kyoto", "keihan_main", "yodoyabashi", "kawaramachi_gion")}. '
                             'Fares and times by starting station, first and last trains, the Kyo-train Garaku and paid reserved seats.'),
             lede=_ecr_ok_lede,
             groups=[('osaka-kyoto', 'From Umeda (Osaka Station)', {'osaka_umeda'}),
                     ('osaka-kyoto', 'From Shin-Osaka', {'shin_osaka'}),
                     ('osaka-kyoto', 'From Yodoyabashi or Kyobashi (Keihan)', {'yodoyabashi', 'kyobashi'})],
             picks=_ecr_ok_picks, faq=_ecr_ok_faq,
             see_also=_ecr_see(_ecr_s1('Going on to Nara? See ', [('/osaka/kyoto-osaka-to-nara/', 'Kyoto and Osaka to Nara')]),
                               _ecr_s1('Flying into Kansai? See ', [('/osaka/kansai-airport-to-city/', 'Kansai Airport to Osaka and Kyoto')]))),
        dict(url='/osaka/kyoto-osaka-to-nara/', corridors=['kyoto-nara', 'osaka-nara'],
             title='Kyoto and Osaka to Nara (2026): Kintetsu vs JR, Fares, Times, Last Trains and the Aoniyoshi',
             h1='Kyoto and Osaka to Nara: Kintetsu or JR?',
             desc=lambda c: (f'Kyoto to Nara: Kintetsu Express {c["fare"]("kyoto-nara", "kintetsu_express")}, JR Nara Line '
                             f'{c["fare"]("kyoto-nara", "jr_nara_line", "kyoto_st", "jr_nara")}; Osaka-Namba to Nara '
                             f'{c["fare"]("osaka-nara", "kintetsu_nara_line")}. Fares, times, first and last trains, stopping at '
                             'Fushimi Inari on the way, and the Aoniyoshi sightseeing train.'),
             lede=_ecr_na_lede, main_to={'kintetsu_nara', 'jr_nara'},
             groups=[('kyoto-nara', 'From Kyoto Station', {'kyoto_st'}),
                     ('kyoto-nara', 'From Inari (Fushimi Inari)', {'inari'}),
                     ('osaka-nara', 'From Osaka-Namba (Kintetsu)', {'namba'}),
                     ('osaka-nara', 'From Osaka Station or Tennoji (JR)', {'osaka_jr', 'tennoji'})],
             picks=_ecr_na_picks, faq=_ecr_na_faq,
             see_also=_ecr_see(_ecr_s1('Between Osaka and Kyoto: see ', [('/osaka/osaka-to-kyoto/', 'Osaka to Kyoto')]))),
        dict(url='/tokyo/tokyo-to-karuizawa/', corridors=['tokyo-karuizawa'],
             title='Tokyo to Karuizawa (2026): Hokuriku Shinkansen vs Highway Bus, Fares, Times, First and Last Trains and Rail Passes',
             h1='Tokyo to Karuizawa: Shinkansen or highway bus?',
             desc=lambda c: (f'Tokyo to Karuizawa: Hokuriku Shinkansen {c["fare"]("tokyo-karuizawa", "hokuriku_shinkansen", "tokyo")}, '
                             f'{c["mins"]("tokyo-karuizawa", "hokuriku_shinkansen", "tokyo")}, cheaper from Ueno or Omiya; highway buses '
                             f'from Ikebukuro and Shinjuku {_ecr_kz_nums(c)["bus"]}. First and last trains and JR passes.'),
             lede=_ecr_kz_lede, main_to={'karuizawa'},
             groups=[('tokyo-karuizawa', 'From Tokyo Station', {'tokyo'}),
                     ('tokyo-karuizawa', 'From Ueno or Omiya', {'ueno', 'omiya'}),
                     ('tokyo-karuizawa', 'From Ikebukuro or Shinjuku (highway bus)', {'ikebukuro', 'busta'}),
                     ('tokyo-karuizawa', 'From Shibuya (highway bus)', {'shibuya'})],
             picks=_ecr_kz_picks, faq=_ecr_kz_faq,
             see_also=_ecr_see(_ecr_s1('More trips from Tokyo: ', [('/tokyo/tokyo-to-kamakura/', 'Tokyo to Kamakura and Enoshima'),
                                                                   ('/tokyo/tokyo-to-nikko/', 'Tokyo to Nikko'),
                                                                   ('/tokyo/tokyo-to-kawaguchiko/', 'Tokyo to Kawaguchiko')]))),
        dict(url='/tokyo/tokyo-to-kamakura/', corridors=['tokyo-kamakura'],
             title='Tokyo to Kamakura and Enoshima (2026): JR, Odakyu and Enoden Fares, Times, Last Trains and Day Passes',
             h1='Tokyo to Kamakura and Enoshima: JR Yokosuka Line, Shonan-Shinjuku Line or Odakyu?',
             desc=lambda c: (f'Tokyo to Kamakura: JR Yokosuka Line {c["fare"]("tokyo-kamakura", "jr_yokosuka", "tokyo")}, '
                             f'{c["mins"]("tokyo-kamakura", "jr_yokosuka", "tokyo")}; Shonan-Shinjuku Line from Shinjuku '
                             f'{c["fare"]("tokyo-kamakura", "jr_shonan_shinjuku", "shinjuku")}; Odakyu to Katase-Enoshima '
                             f'{c["fare"]("tokyo-kamakura", "odakyu_local", "shinjuku_odakyu", "katase_enoshima")}. The Enoden, the '
                             'Enoshima-Kamakura Freepass, last trains and Green Cars.'),
             lede=_ecr_km_lede, main_to={'kamakura'},
             groups=[('tokyo-kamakura', 'From Tokyo Station or Shinagawa', {'tokyo', 'shinagawa'}),
                     ('tokyo-kamakura', 'From Shinjuku or Shibuya (JR)', {'shinjuku', 'shibuya'}),
                     ('tokyo-kamakura', 'From Shinjuku (Odakyu)', {'shinjuku_odakyu'})],
             picks=_ecr_km_picks, faq=_ecr_km_faq,
             see_also=_ecr_see(_ecr_s1('More trips from Tokyo: ', [('/tokyo/tokyo-to-karuizawa/', 'Tokyo to Karuizawa'),
                                                                   ('/tokyo/tokyo-to-nikko/', 'Tokyo to Nikko'),
                                                                   ('/tokyo/tokyo-to-kawaguchiko/', 'Tokyo to Kawaguchiko')]))),
        dict(url='/sapporo/sapporo-to-asahikawa/', corridors=['sapporo-asahikawa'],
             title='Sapporo to Asahikawa (2026): JR Limited Express vs Highway Bus, Fares, Times, Last Trains and the Bus to Asahiyama Zoo',
             h1='Sapporo to Asahikawa and Asahiyama Zoo: JR limited express or highway bus?',
             desc=lambda c: (f'Sapporo to Asahikawa: JR Limited Express Lilac or Kamui {c["fare"]("sapporo-asahikawa", "jr_ltd", "sapporo", "asahikawa")}, '
                             f'{c["mins"]("sapporo-asahikawa", "jr_ltd", "sapporo", "asahikawa")}; highway bus Kosoku Asahikawa-go '
                             f'{c["fare"]("sapporo-asahikawa", "bus_asahikawa", "sapporo_bus", "asahikawa_bus")}. The bus from Asahikawa '
                             'Station to Asahiyama Zoo, first and last trains and rail passes.'),
             lede=_ecr_as_lede, main_to={'asahikawa', 'asahikawa_bus'},
             groups=[('sapporo-asahikawa', 'From Sapporo', {'sapporo', 'sapporo_bus'})],
             picks=_ecr_as_picks, faq=_ecr_as_faq,
             see_also=_ecr_see(_ecr_s1('For the zoo itself, including opening hours and the penguin walk, see ',
                                       [('/japan-asahiyama-zoo/', 'Asahiyama Zoo')]),
                               _ecr_s1('Flying in? See ', [('/sapporo/new-chitose-airport-to-city/', 'New Chitose Airport to Sapporo')]))),
        dict(url='/fukuoka/fukuoka-to-dazaifu/', corridors=['fukuoka-dazaifu'],
             title='Fukuoka to Dazaifu (2026): Nishitetsu Train vs Tabito Bus, Fares, Times, Last Trains and the Dazaifu Sansaku Ticket',
             h1='Fukuoka to Dazaifu: Nishitetsu from Tenjin or the direct bus from Hakata',
             desc=lambda c: (f'Fukuoka to Dazaifu: Nishitetsu train from Tenjin {c["fare"]("fukuoka-dazaifu", "nishitetsu", "tenjin")}, '
                             f'{c["mins"]("fukuoka-dazaifu", "nishitetsu", "tenjin")}; direct Tabito bus from Hakata Bus Terminal '
                             f'{c["fare"]("fukuoka-dazaifu", "tabito", "hakata_bt")}. First and last trains, the Dazaifu Sansaku Ticket '
                             'and the FUKUOKA 1DAY PASS.'),
             lede=_ecr_dz_lede, main_to={'dazaifu', 'dazaifu_bus'},
             groups=[('fukuoka-dazaifu', 'From Tenjin', {'tenjin'}),
                     ('fukuoka-dazaifu', 'From Hakata', {'hakata_bt', 'hakata_jr'})],
             picks=_ecr_dz_picks, faq=_ecr_dz_faq,
             see_also=_ecr_see(_ecr_s1('Another popular trip from Fukuoka: ', [('/fukuoka/fukuoka-to-yufuin/', 'Fukuoka to Yufuin')]),
                               _ecr_s1('Flying in? See ', [('/fukuoka/fukuoka-airport-to-city/', 'Fukuoka Airport to Hakata and Tenjin')]))),
        dict(url='/fukuoka/fukuoka-to-yufuin/', corridors=['fukuoka-yufuin'],
             title='Fukuoka to Yufuin (2026): Yufuin no Mori, Limited Express Yufu or Highway Bus, Fares, Times and Last Trains',
             h1='Fukuoka to Yufuin: Yufuin no Mori, Limited Express Yufu or highway bus?',
             desc=lambda c: (f'Hakata to Yufuin: Yufuin no Mori {c["fare"]("fukuoka-yufuin", "yufuinnomori", "hakata")}, Limited Express '
                             f'Yufu unreserved {c["fare"]("fukuoka-yufuin", "yufu", "hakata")}, highway bus '
                             f'{c["fare"]("fukuoka-yufuin", "bus_yufuin", "hakata_bt")}. Times, departures, last trips back and the '
                             'JR KYUSHU RAIL PASS.'),
             lede=_ecr_yf_lede, main_to={'yufuin', 'yufuin_bc'},
             groups=[('fukuoka-yufuin', 'From Hakata', {'hakata', 'hakata_bt'}),
                     ('fukuoka-yufuin', 'From Tenjin (highway bus)', {'tenjin_bt'})],
             picks=_ecr_yf_picks, faq=_ecr_yf_faq,
             see_also=_ecr_see(_ecr_s1('Another popular trip from Fukuoka: ', [('/fukuoka/fukuoka-to-dazaifu/', 'Fukuoka to Dazaifu')]),
                               _ecr_s1('Flying in? See ', [('/fukuoka/fukuoka-airport-to-city/', 'Fukuoka Airport to Hakata and Tenjin')]))),
        dict(url='/nagoya/nagoya-to-takayama/', corridors=['nagoya-takayama'],
             title='Nagoya to Takayama (2026): Limited Express Hida vs Highway Bus, Times, Fares, Last Trains and Rail Passes',
             h1='Nagoya to Takayama: Limited Express Hida or highway bus?',
             desc=lambda c: (f'Nagoya to Takayama: JR Limited Express Hida {c["mins"]("nagoya-takayama", "hida", "nagoya")}; highway bus '
                             f'{c["fare"]("nagoya-takayama", "bus_takayama", "meitetsu_bc")}, '
                             f'{c["mins"]("nagoya-takayama", "bus_takayama", "meitetsu_bc")}. First and last trains, '
                             + ('all-reserved Hida over the New Year, ' if _ecr_ny_resv() else '') + 'and the Takayama-Hokuriku Area Tourist Pass.'),
             lede=_ecr_ty_lede, main_to={'takayama', 'takayama_bc'},
             groups=[('nagoya-takayama', 'From Nagoya', {'nagoya', 'meitetsu_bc', 'nagoya_bus'})],
             picks=_ecr_ty_picks, faq=_ecr_ty_faq,
             see_also=_ecr_see(_ecr_s1('Going on to Shirakawa-go? See ', [('/japan-takayama-shirakawago-bus/', 'Takayama to Shirakawa-go bus')]),
                               _ecr_s1('Flying in? See ', [('/nagoya/chubu-airport-to-city/', 'Chubu Centrair Airport to Nagoya')]))),
        dict(url='/sapporo/sapporo-to-otaru/', corridors=['sapporo-otaru'],
             title='Sapporo to Otaru (2026): JR Rapid Airport vs Local Train vs Highway Bus, Fares, Times and Last Trains',
             h1='Sapporo to Otaru: JR or the Kosoku Otaru-go bus?',
             desc=lambda c: (f'Sapporo to Otaru: JR {c["fare"]("sapporo-otaru", "jr_local", "sapporo", "otaru")} (Rapid Airport '
                             f'{c["mins"]("sapporo-otaru", "jr_airport", "sapporo", "otaru")}); highway bus Kosoku Otaru-go '
                             f'{c["fare"]("sapporo-otaru", "bus_otaru", "sapporo", "otaru")}. JR through trains from New Chitose Airport, '
                             'Minami-Otaru Station, last trains and rail passes.'),
             lede=_ecr_ot_lede, main_to={'otaru'},
             groups=[('sapporo-otaru', 'From Sapporo', {'sapporo'}),
                     ('sapporo-otaru', 'From New Chitose Airport', {'new_chitose'})],
             picks=_ecr_ot_picks, faq=_ecr_ot_faq,
             see_also=_ecr_see(_ecr_s1('Going in winter? See ', [('/sapporo/otaru-snow-light-path/', 'Otaru Snow Light Path')]),
                               _ecr_s1('Flying in? See ', [('/sapporo/new-chitose-airport-to-city/', 'New Chitose Airport to Sapporo')]))),
        dict(url='/hiroshima/hiroshima-to-miyajima/', corridors=['hiroshima-miyajima'],
             title='Hiroshima to Miyajima (2026): JR and Ferry, Hiroden or the Direct Boat, Fares, Times, Last Ferries and the Visitor Tax',
             h1='Hiroshima to Miyajima (Itsukushima Shrine): JR, Hiroden or the direct boat?',
             desc=lambda c: (f'Hiroshima to Miyajima: JR to Miyajimaguchi {c["fare"]("hiroshima-miyajima", "jr_sanyo", "hiroshima_st")} plus '
                             f'the ferry {c["fare"]("hiroshima-miyajima", "jr_ferry", "miyajimaguchi")}; Hiroden streetcar '
                             f'{c["fare"]("hiroshima-miyajima", "hiroden", "hiroshima_st")}; direct boat from Peace Memorial Park '
                             f'{c["fare"]("hiroshima-miyajima", "aqua_heritage", "peace_park")}. The Miyajima visitor tax, last ferries '
                             'from both companies and one-day passes.'),
             lede=_ecr_mj_lede, main_to={'miyajimaguchi', 'miyajima'},
             groups=[('hiroshima-miyajima', 'From Hiroshima Station', {'hiroshima_st'}),
                     ('hiroshima-miyajima', 'From the Atomic Bomb Dome or Peace Memorial Park', {'genbaku_dome', 'peace_park'}),
                     ('hiroshima-miyajima', 'Miyajimaguchi to Miyajima (ferry)', {'miyajimaguchi'})],
             picks=_ecr_mj_picks, faq=_ecr_mj_faq,
             see_also=_ecr_see(_ecr_s1('Flying in? See ', [('/hiroshima/hiroshima-airport-to-city/', 'Hiroshima Airport to the city')]))),
        dict(url='/osaka/osaka-to-kobe/', corridors=['osaka-kobe'],
             title='Osaka to Kobe (2026): JR Special Rapid vs Hankyu vs Hanshin vs Shinkansen, Fares, Times and Last Trains',
             h1='Osaka to Kobe: JR, Hankyu, Hanshin or Shinkansen?',
             desc=lambda c: (f'Osaka to Kobe Sannomiya: JR Special Rapid {c["fare"]("osaka-kobe", "jr_kobe", "osaka_umeda", "sannomiya")}, '
                             f'{c["mins"]("osaka-kobe", "jr_kobe", "osaka_umeda", "sannomiya")}; Hankyu and Hanshin '
                             f'{c["fare"]("osaka-kobe", "hankyu_kobe", "osaka_umeda", "sannomiya")}. Motomachi and Nankinmachi, Kobe '
                             'Station, starting from Namba, the Shinkansen and last trains.'),
             lede=lambda c: ('Osaka and Kobe are linked by three railways, JR, Hankyu and Hanshin, plus the Shinkansen. JR is fastest, '
                             'Hankyu and Hanshin are cheaper; for Motomachi and Nankinmachi, Hanshin runs direct, and if you\'re staying '
                             "in Namba, take the Hanshin Namba Line. Every number comes from the operator's own site or official timetable."),
             main_to={'sannomiya'},
             groups=[('osaka-kobe', 'From Umeda (Osaka Station)', {'osaka_umeda'}),
                     ('osaka-kobe', 'From Namba', {'namba'}),
                     ('osaka-kobe', 'From Shin-Osaka (Shinkansen)', {'shin_osaka'})],
             picks=_ecr_kb_picks, faq=_ecr_kb_faq,
             see_also=_ecr_see(_ecr_s1('More trips from Osaka: ', [('/osaka/osaka-to-kyoto/', 'Osaka to Kyoto'),
                                                                   ('/osaka/kyoto-osaka-to-nara/', 'Kyoto and Osaka to Nara')]))),
        dict(url='/kyoto/kyoto-to-arashiyama/', corridors=['kyoto-arashiyama'],
             title='Kyoto to Arashiyama (2026): JR Sagano Line, Hankyu, Randen or City Bus 28, Fares, Times and Last Trains',
             h1='Kyoto to Arashiyama: JR, Hankyu, Randen or bus?',
             desc=lambda c: (f'Kyoto to Arashiyama: JR from Kyoto Station {c["fare"]("kyoto-arashiyama", "jr_sagano", "kyoto_st")}, '
                             f'{c["mins"]("kyoto-arashiyama", "jr_sagano", "kyoto_st")}; Hankyu from Kawaramachi '
                             f'{c["fare"]("kyoto-arashiyama", "hankyu_arashiyama", "kawaramachi")}; Randen from Shijo-Omiya '
                             f'{c["fare"]("kyoto-arashiyama", "randen", "shijo_omiya")}. How Arashiyama\'s three stations differ, last '
                             'trains and one-day passes.'),
             lede=_ecr_ar_lede,
             groups=[('kyoto-arashiyama', 'From Kyoto Station', {'kyoto_st'}),
                     ('kyoto-arashiyama', 'From Kawaramachi or Karasuma', {'kawaramachi'}),
                     ('kyoto-arashiyama', 'From Shijo-Omiya or Kitano-Hakubaicho (Randen)', {'shijo_omiya', 'kitano'})],
             picks=_ecr_ar_picks, faq=_ecr_ar_faq,
             see_also=_ecr_see(_ecr_s1('Coming from Osaka? See ', [('/osaka/osaka-to-kyoto/', 'Osaka to Kyoto')]))),
    ]
    for _ecr_P in _ECR_PAGES:
        if all(i in _ECR for i in _ecr_P['corridors']):
            _ecr_page(_ecr_P)
