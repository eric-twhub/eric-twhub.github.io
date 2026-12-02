# page: /japan-new-year-hours/ | New Year opening hours 2026-27: stores, trains, ATMs, sights | Winter and seasonal events
# 跨年營業時間頁的英文版。資料同 newyear.json（哪一天休、誰通宵、誰還沒公布都從中文資料算，算法同 gen.py 的中文區段）；
# 顯示的文字在 en_pages/data/newyear-en.json，以中文 name（衝突清單用 item）對應，沒有英文的那一項英文頁先不放。
# newyear-en.json 的 _of 是翻譯當時 newyear.json（不含 _ 開頭與 checked）的雜湊：中文改了建置會印「英文版待更新」，
# 對照改完英文後把 _of 換成建置印出的新雜湊。每一項另有 _h（days、summary、note、kind、last_year_announced 的雜湊），
# 對不上的那一項英文頁先不放（免得英文頁留著舊時間），改完英文把 _h 換成建置印出的新值。
# 中文頁 gen.py 寫死的段落（各段說明、FAQ、通宵一覽裡 JR 那一行）英文頁改成從資料算或照翻，改中文那段要記得一起看。
# 英文頁拿掉的：福袋頁（有英文版才連）、機場到市區與冬季點燈（有英文版才連）。中文頁沒有平台商品，英文頁也不放。
# 全部全域變數用 _eny_ 開頭，json 一律重新從檔案讀。
if os.path.exists('newyear.json') and os.path.exists('en_pages/data/newyear-en.json'):
    _eny_D = json.load(open('newyear.json', encoding='utf-8'))
    _eny_E = json.load(open('en_pages/data/newyear-en.json', encoding='utf-8'))
    _eny_src = {k: v for k, v in _eny_D.items() if not k.startswith('_') and k != 'checked'}
    _eny_h = hashlib.sha1(json.dumps(_eny_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eny_h != _eny_E.get('_of'):
        _en_todo.append(f'跨年營業時間：newyear.json 改過（新雜湊 {_eny_h}），對照 en_pages/data/newyear-en.json 更新英文後改 _of')

    def _eny_ih(x):
        return hashlib.sha1(json.dumps({k: x.get(k) for k in ('days', 'summary', 'note', 'kind', 'last_year_announced')},
                                       ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]

    _eny_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _eny_iso = _eny_today.isoformat()
    _eny_es = html.escape
    _eny_MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    _eny_WD = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    _eny_chk = datetime.date.fromisoformat(_eny_D['checked'])
    _eny_chk_txt = f'{_eny_MON[_eny_chk.month - 1]} {_eny_chk.day}, {_eny_chk.year}'

    def _eny_md(iso, wd=True):
        d = datetime.date.fromisoformat(iso)
        return f'{_eny_MON[d.month - 1]} {d.day}' + (f' ({_eny_WD[d.weekday()]})' if wd else '')

    _ENY_CITY = [('tokyo', 'Tokyo'), ('yokohama', 'Yokohama'), ('osaka', 'Osaka'), ('kyoto', 'Kyoto'), ('kobe', 'Kobe'), ('nara', 'Nara'),
                 ('nagoya', 'Nagoya'), ('sapporo', 'Sapporo'), ('fukuoka', 'Fukuoka'), ('all', 'Nationwide')]
    _eny_cn = dict(_ENY_CITY)
    _ENY_SEC = [('dept', 'Department stores and outlets', ['dept', 'outlet']),
                ('shops', 'Electronics stores, Don Quijote, drugstores and convenience stores', ['electronics', 'discount', 'drug', 'cvs']),
                ('rail', "Trains: all-night service on New Year's Eve and holiday timetables", ['rail', 'subway', 'airport']),
                ('bank', 'Banks, ATMs and post offices', ['bank', 'post']),
                ('sight', 'Sights, observation decks and theme parks', ['sight', 'deck', 'theme'])]

    # 中文 name → 英文；沒有英文或中文改過的不放
    _eny_T = {}
    for _eny_x in _eny_D['items']:
        _eny_t = _eny_E['items'].get(_eny_x['name'])
        if not _eny_t:
            _en_todo.append(f'跨年營業時間：「{_eny_x["name"]}」沒有英文，英文頁先不放')
        elif _eny_t.get('_h') != _eny_ih(_eny_x):
            _en_todo.append(f'跨年營業時間：「{_eny_x["name"]}」中文改過（新 _h {_eny_ih(_eny_x)}），英文頁先不放這一項')
        else:
            _eny_T[_eny_x['name']] = _eny_t
    _eny_it = [x for x in _eny_D['items'] if x['name'] in _eny_T]

    def _eny_nm(x):
        return _eny_T[x['name']]['name']

    def _eny_sn(x):
        t = _eny_T[x['name']]
        return t.get('short') or t['name']

    def _eny_d(x, iso):
        return x['days'].get(iso, '')

    def _eny_closed(v):
        # 判斷用中文原文（同中文頁 _nyh_day）
        return v.startswith('休') or v.startswith('全館休') or v.startswith('一般休業')

    def _eny_day(x, iso):
        s = _eny_es(_eny_T[x['name']]['days'].get(iso, ''))
        return f'<b class="nyx">{s}</b>' if _eny_closed(x['days'][iso]) else s

    def _eny_jp(x):
        t = _eny_T[x['name']]
        jp = t['jp'] if 'jp' in t else x['jp']
        return ' · '.join(p for p in (jp, _eny_cn.get(x['city'], '')) if p)

    def _eny_a(url, label):
        return (f'<a href="{_eny_es(url)}" target="_blank" rel="nofollow noopener" hreflang="ja">{_eny_es(label)}</a>'
                ' (in Japanese)')

    def _eny_card(x):
        t = _eny_T[x['name']]
        rows = ''.join(f'<dt>{_eny_md(k)}</dt><dd>{_eny_day(x, k)}</dd>' for k in sorted(x['days']))
        tag = 'Standing rule' if x['kind'] == 'rule' else (f'Announced {_eny_md(x["announced"], False)}' if x.get('announced') else 'Official notice')
        return (f'<div class="memo nyc" data-c="{x["city"]}"><b class="mt">{_eny_es(t["name"])}</b>'
                f'<p class="wnjp">{_eny_es(_eny_jp(x))}</p>'
                + (f'<dl>{rows}</dl>' if rows else '')
                + (f'<p class="wnn">{_eny_es(t["summary"])}</p>' if x.get('summary') and t.get('summary') else '')
                + f'<p class="lk">{_eny_a(x["src"], "Official site")}<span class="nytag">{tag}</span></p></div>')

    def _eny_pend(x):
        t = _eny_T[x['name']]
        note = t.get('note') if x.get('note') else None
        if not note:
            note = 'Not announced yet' + (f"; last year's notice came out on {_eny_md(x['last_year_announced'], False)}"
                                          if x.get('last_year_announced') else '')
        lk = (x.get('src') or x.get('last_year_src') or '').split(' ; ')[0].strip()
        return (f'<li data-c="{x["city"]}"><b>{_eny_es(t["name"])}</b> · <span class="nyj">{_eny_es(_eny_jp(x))}</span>: {_eny_es(note)}.'
                + (f' {_eny_a(lk, "Official site")}' if lk else '') + '</li>')

    # ---- 從資料算的清單（算法同中文頁） ----
    _eny_dept = [x for x in _eny_it if x['cat'] == 'dept' and x['kind'] != 'unverified']
    _eny_open2 = [_eny_nm(x) for x in _eny_dept if _eny_d(x, '2027-01-02') and not _eny_d(x, '2027-01-02').startswith('休')]
    _eny_shut2 = [_eny_nm(x) for x in _eny_dept if _eny_d(x, '2027-01-02').startswith('休')]
    _eny_open1_dept = [_eny_nm(x) for x in _eny_dept if _eny_d(x, '2027-01-01') and not _eny_d(x, '2027-01-01').startswith('休')]
    _eny_open1_out = [_eny_nm(x) for x in _eny_it if x['cat'] == 'outlet' and _eny_d(x, '2027-01-01')
                      and not _eny_d(x, '2027-01-01').startswith('休')]
    _eny_dept_pend = [_eny_sn(x) for x in _eny_it if x['cat'] == 'dept' and x['kind'] == 'unverified']
    _eny_rails = [x for x in _eny_it if x['cat'] in ('rail', 'subway') and x['kind'] == 'announced']
    # 「末班後有臨時車」的（JR 東西）另列一行，不算有通宵也不算不通宵
    _eny_extra = [x for x in _eny_rails if '臨時車' in _eny_d(x, '2026-12-31') + (x.get('summary') or '') and 'JR' in x['name']]
    _eny_alln = [x for x in _eny_rails if x not in _eny_extra and '通宵' in _eny_d(x, '2026-12-31')
                 and not any(w in _eny_d(x, '2026-12-31') for w in ('無通宵', '不通宵', '不是通宵'))]
    _eny_nonn = [x for x in _eny_rails if x not in _eny_extra
                 and ('無通宵' in _eny_d(x, '2026-12-31') or '不通宵' in (x.get('summary') or ''))]
    _eny_prail = [x for x in _eny_it if x['cat'] in ('rail', 'subway') and x['kind'] == 'unverified' and '新幹線' not in x['name']]
    _eny_past = _eny_iso > '2027-01-04'
    _eny_n_ann = sum(1 for x in _eny_it if x['kind'] != 'unverified')

    def _eny_join(xs):
        xs = list(xs)
        return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1] if xs else ''

    def _eny_extra_txt(xs):
        return '; '.join(_eny_T[x['name']].get('extra') or _eny_sn(x) for x in xs)

    _ENY_TK = ('tokyo', 'yokohama')
    _ENY_KS = ('osaka', 'kyoto', 'kobe', 'nara')
    _eny_keisei = next((x for x in _eny_alln if x['name'] == '京成電鐵'), None)

    def _eny_rail_faq(cities, area):
        al = [_eny_sn(x) for x in _eny_alln if x['city'] in cities]
        no = [_eny_sn(x) for x in _eny_nonn if x['city'] in cities]
        ex = [x for x in _eny_extra if x['city'] in cities]
        pd = [_eny_sn(x) for x in _eny_prail if x['city'] in cities]
        if al:
            a = (f'Only partly. Of the operators that have announced, the one{"s" if len(al) > 1 else ""} running all night in the {area} area '
                 f'{"are" if len(al) > 1 else "is"} {_eny_join(al)}. ')
        else:
            a = f'No operator in the {area} area has announced all-night trains. '
        if _eny_keisei and _eny_keisei['city'] in cities:
            a += "Keisei's all-night trains only go as far as Keisei Narita Station, not Narita Airport. "
        if no:
            a += f'No all-night service: {_eny_join(no)}. '
        if ex:
            a += f'Extra trains after the last regular ones, but not all night: {_eny_extra_txt(ex)}. '
        if pd:
            a += f'Not announced yet: {_eny_join(pd)}.'
        return a.strip()

    _eny_faq = []
    if _eny_rails:
        _eny_faq.append(("Are trains running all night on New Year's Eve in Tokyo?", _eny_rail_faq(_ENY_TK, 'Tokyo and Yokohama')))
        _eny_faq.append(("Are trains running all night on New Year's Eve in Osaka?", _eny_rail_faq(_ENY_KS, 'Osaka, Kyoto and Kobe')))
    _eny_ngy = next((x for x in _eny_alln if x['city'] == 'nagoya' and x['cat'] == 'subway'), None)
    if _eny_ngy:
        _eny_faq.append(("Does the Nagoya subway run all night on New Year's Eve?",
                         f'Yes. {_eny_T[_eny_ngy["name"]]["days"]["2026-12-31"]}. {_eny_T[_eny_ngy["name"]]["summary"]}.'))
    if _eny_dept:
        _eny_faq.append(('Are department stores open on January 1?', (
            ('None of the department stores on this page open on Jan 1. ' if not _eny_open1_dept else
             f'Open on Jan 1: {_eny_join(_eny_open1_dept)}. ')
            + (f'Closed only on Jan 1 and open again on Jan 2: {_eny_join(_eny_open2)}. ' if _eny_open2 else '')
            + (f'Closed on both Jan 1 and Jan 2: {_eny_join(_eny_shut2)}. ' if _eny_shut2 else '')
            + (f'Outlets open on Jan 1: {_eny_join(_eny_open1_out)}. ' if _eny_open1_out else '')
            + (f'Not announced yet: {_eny_join(_eny_dept_pend)}.' if _eny_dept_pend else '')).strip()))
    _eny_by = {x['name']: x for x in _eny_it}
    _eny_jpb = _eny_by.get('郵儲銀行 ATM')
    _eny_svn = _eny_by.get('Seven 銀行 ATM')
    if _eny_jpb and _eny_jpb['kind'] != 'unverified':
        _eny_faq.append(("Can I use an ATM on New Year's Eve?",
            'Japan Post Bank ATMs pause from 21:00 on Dec 31 until 7:00 on Jan 1, except the small ATMs inside convenience stores, '
            'and from Jan 1 to 3 the Japan Post Bank ATMs in stations, shopping centres and convenience stores charge a fee all day. '
            + ("Whether Seven Bank ATMs pause over New Year isn't confirmed yet. " if _eny_svn and _eny_svn['kind'] == 'unverified' else '')
            + 'If you need cash, taking it out before 21:00 on Dec 31 is the safer bet.'))
    if '銀行（窗口）' in _eny_by:
        _eny_faq.append(('Can I change money at a bank over New Year?',
            'No. Bank counters are closed by law from Dec 31 to Jan 3, and that includes their foreign-exchange counters. '
            "Currency exchange counters at airports aren't covered by that rule and announce their own hours."))
    _eny_dq = _eny_by.get('唐吉訶德')
    _eny_bic = _eny_by.get('Bic Camera')
    if _eny_dq:
        if _eny_dq['kind'] == 'unverified':
            _a = ("Don Quijote hasn't announced its New Year opening yet. Last year's notice came out on "
                  f'{_eny_md(_eny_dq["last_year_announced"], False) if _eny_dq.get("last_year_announced") else "late December"}, '
                  "and about 660 stores opened on Jan 1 then; this year's number isn't known yet.")
        else:
            _a = (_eny_T['唐吉訶德'].get('summary') or '') + '.'
        if _eny_bic and _eny_bic['kind'] == 'unverified':
            _a += (" Bic Camera's notice isn't out either" + (f' (last year it came out on {_eny_md(_eny_bic["last_year_announced"], False)})'
                                                               if _eny_bic.get('last_year_announced') else '') + '.')
        _eny_faq.append(("Is Don Quijote open on New Year's Day?", _a))
    _eny_sg = [x for x in _eny_it if x['cat'] in ('sight', 'deck', 'theme') and x['kind'] != 'unverified' and _eny_d(x, '2027-01-01')]
    _eny_sg_shut = []
    for _x in _eny_sg:
        if _eny_closed(_eny_d(_x, '2027-01-01')):
            _nx = next((k for k in sorted(_x['days']) if k > '2027-01-01' and not _eny_closed(_x['days'][k])), None)
            _ls = max(k for k in _x['days'] if _eny_closed(_x['days'][k]))
            _eny_sg_shut.append(f'{_eny_sn(_x)} (' + (f'open again {_eny_md(_nx, False)}' if _nx else f'closed through {_eny_md(_ls, False)}') + ')')
    _eny_sg_open = [_eny_sn(x) for x in _eny_sg if not _eny_closed(_eny_d(x, '2027-01-01'))]
    _eny_sg_pend = [_eny_sn(x) for x in _eny_it if x['cat'] in ('sight', 'deck', 'theme') and x['kind'] == 'unverified']
    if _eny_sg_shut:
        _eny_faq.append(('Which sights are closed on January 1?', (
            f'Closed on Jan 1: {_eny_join(_eny_sg_shut)}. '
            + (f'Open on Jan 1 (see each card for the hours): {_eny_join(_eny_sg_open)}. ' if _eny_sg_open else '')
            + (f'Not confirmed yet: {_eny_join(_eny_sg_pend)}.' if _eny_sg_pend else '')).strip()))
    _eny_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _eny_faq]}, ensure_ascii=False)

    # ---- 各段 ----
    _eny_fb = EN_PAGES.get('/japan-fukubukuro/')
    _eny_secs = ''
    for _k, _lab, _cats in _ENY_SEC:
        _xs = [x for x in _eny_it if x['cat'] in _cats]
        _ok = [x for x in _xs if x['kind'] != 'unverified']
        _pd = [x for x in _xs if x['kind'] == 'unverified']
        _intro = ''
        if _k == 'rail':
            _intro = ('<div class="pick"><b>All-night trains on New Year\'s Eve at a glance</b><ul>'
                      + (f'<li><b>Running all night</b>: {_eny_es(_eny_join(_eny_sn(x) for x in _eny_alln))}</li>' if _eny_alln else '')
                      + (f'<li><b>No all-night service</b>: {_eny_es(_eny_join(_eny_sn(x) for x in _eny_nonn))}</li>' if _eny_nonn else '')
                      + (f'<li><b>Extra trains after the last regular ones (not all night)</b>: {_eny_es(_eny_extra_txt(_eny_extra))}</li>'
                         if _eny_extra else '')
                      + (f'<li><b>Not announced yet</b>: {_eny_es(_eny_join(_eny_sn(x) for x in _eny_prail))}</li>' if _eny_prail else '')
                      + '</ul></div>'
                      '<p class="ap">"Weekend/holiday timetable" (土休日ダイヤ in Japanese notices) means the railway runs its Saturday and Sunday '
                      'schedule: fewer trains in what would be the weekday rush hours. Check the operator\'s timetable search for the day you travel.</p>')
        if _k == 'dept':
            _intro = ('<p class="ap">On Dec 31 most department stores close at 17:00 or 18:00. If you want tax-free shopping, go early: '
                      'tax-free counters stop taking applications before closing time (at Takashimaya Yokohama, 17:30 on Dec 31).'
                      + (f' For the lucky bags that go on sale at the first sale of the year, see <a href="{U(_eny_fb)}">lucky bags (fukubukuro) '
                         'visitors can buy</a>.' if _eny_fb else '') + '</p>')
        _eny_secs += (f'<h2 id="{_k}">{_lab}</h2>' + _intro
                      + (f'<div class="memos">{"".join(_eny_card(x) for x in _ok)}</div>' if _ok else '')
                      + (f'<h3>Not announced yet</h3><ul class="nyp">{"".join(_eny_pend(x) for x in _pd)}</ul>' if _pd else ''))

    _eny_css = ('<style>.nyx{color:var(--acc)}.nytag{font-size:.76rem;color:var(--dim);margin-left:.6em}'
                '.nyc dl{display:grid;grid-template-columns:auto 1fr;gap:2px 10px;margin:.4em 0}.nyc dt{color:var(--dim);font-size:.86rem;white-space:nowrap}'
                '.nyc dd{margin:0}.nyj{font-size:.84rem;color:var(--dim)}.wnjp{font-size:.8rem;color:var(--dim);margin:.1em 0 .3em}'
                '.wnn{font-size:.86rem;color:var(--dim);margin:.4em 0 0}'
                '.nyf{display:flex;flex-wrap:wrap;gap:6px;margin:.6em 0 1em}.nyf button{border:1px solid var(--line);background:var(--card);'
                'border-radius:999px;padding:4px 12px;font:inherit;font-size:.88rem;cursor:pointer;color:inherit}'
                '.nyf button[aria-pressed="true"]{background:var(--acc);color:#fff;border-color:var(--acc)}'
                '.nyhide{display:none!important}</style>')
    _eny_js = ('<script>(function(){var f=document.querySelector(".nyf");if(!f)return;'
               'f.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var c=b.dataset.c;'
               'f.querySelectorAll("button").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});'
               'document.querySelectorAll(".nyc,.nyp li").forEach(function(el){var k=el.dataset.c;'
               'el.classList.toggle("nyhide",!(c==="all"||k===c||k==="all"))});});})();</script>')
    _eny_used = {x['city'] for x in _eny_it}

    # 結論
    _eny_alln_n = [_eny_sn(x) for x in _eny_alln]
    _eny_tk_no = [_eny_sn(x) for x in _eny_nonn if x['city'] in _ENY_TK and x['cat'] == 'subway'] + \
                 [_eny_sn(x) for x in _eny_extra if x['city'] in _ENY_TK]
    _eny_key = ''
    if _eny_open2 or _eny_shut2:
        _eny_key += ('<li><b>Department stores</b>: almost all are closed on Jan 1. '
                     + (f'{_eny_es(_eny_join(_eny_open2))} open again on Jan 2; ' if _eny_open2 else '')
                     + (f'{_eny_es(", ".join(_eny_shut2[:5]) + " and others" if len(_eny_shut2) > 5 else _eny_join(_eny_shut2))} are closed on both Jan 1 and Jan 2. '
                        if _eny_shut2 else '')
                     + 'On Dec 31 most close at 17:00 or 18:00.</li>')
    if _eny_alln_n:
        _eny_key += (f'<li><b>Trains</b>: the only operators running all night on New Year\'s Eve are {_eny_es(_eny_join(_eny_alln_n))}'
                     + (' (Keisei only as far as Keisei Narita Station, not Narita Airport)' if _eny_keisei else '') + '. '
                     + (f'{_eny_es(_eny_join(_eny_tk_no))} don\'t run all night. ' if _eny_tk_no else '')
                     + 'From Dec 30 to Jan 3 most operators run their weekend/holiday timetable.</li>')
    if _eny_jpb and _eny_jpb['kind'] != 'unverified':
        _eny_key += ('<li><b>Money</b>: bank counters are closed Dec 31 to Jan 3; Japan Post Bank ATMs pause from 21:00 on Dec 31 '
                     'until 7:00 on Jan 1.</li>')
    if _eny_sg_shut:
        _eny_key += f'<li><b>Sights</b>: closed on Jan 1: {_eny_es(_eny_join(_eny_sg_shut))}.</li>'

    _eny_links = [(u, lab) for u, lab in (('/japan-airport-last-train/', 'last trains from the airports'),
                                          ('/tokyo/narita-airport-to-city/', 'Narita'),
                                          ('/tokyo/haneda-airport-to-city/', 'Haneda'),
                                          ('/osaka/kansai-airport-to-city/', 'Kansai Airport')) if u in EN_PAGES]
    _eny_lk_h = ''
    if _eny_links:
        _a1 = [f'<a href="{U(EN_PAGES[u])}">{lab}</a>' for u, lab in _eny_links if u == '/japan-airport-last-train/']
        _a2 = [f'<a href="{U(EN_PAGES[u])}">{lab}</a>' for u, lab in _eny_links if u != '/japan-airport-last-train/']
        _eny_lk_h = ('Landing late over New Year? Check '
                     + ' and '.join(([f'the {_a1[0]}'] if _a1 else [])
                                    + ([f'how to get into the city from {_eny_join(_a2)}'] if _a2 else []))
                     + '. ')
    _eny_wi = EN_PAGES.get('/japan-winter-illumination/')
    if _eny_wi:
        _eny_lk_h += f'Illuminations still lit in January: <a href="{U(_eny_wi)}">Japan winter illuminations 2026-27</a>.'

    _eny_conf = ''
    for _c in _eny_D.get('conflicts', []):
        _ct = _eny_E['conflicts'].get(_c['item'])
        if not _ct:
            _en_todo.append(f'跨年營業時間：官方頁面要注意的地方「{_c["item"]}」沒有英文，英文頁先不放')
            continue
        _eny_conf += (f'<li><b>{_eny_es(_ct["item"])}</b>: {_eny_es(_ct["text"])} {_eny_a(_c["src"], "Official site")}</li>')

    if _eny_it:
        write('en/japan-new-year-hours/index.html',
          en_head("Japan New Year 2026-27 Opening Hours: What's Open Dec 31 to Jan 3 (Stores, Trains, ATMs, Sights)",
                  "What's open and closed in Japan over New Year 2026-27 (Dec 29 to Jan 4): department store hours on Jan 1 and 2 "
                  '(Takashimaya, Daimaru, Isetan, Mitsukoshi), '
                  + (f"which trains run all night on New Year's Eve ({_eny_join(_eny_alln_n)}) and which don't, " if _eny_alln_n else
                     "which trains run on New Year's Eve, ")
                  + 'bank closures and Japan Post ATM pauses, and New Year hours for Tokyo Skytree, SHIBUYA SKY, Kaiyukan and Osaka Castle, '
                    "all from official notices; for what isn't announced yet, the date last year's notice came out.",
                  '/japan-new-year-hours/', '<script type="application/ld+json">' + _eny_ld + '</script>')
          + en_topnav('/japan-new-year-hours/')
          + _eny_css
          + '<article class="art">'
          + "<h1>Japan New Year 2026-27: what's open Dec 31 to Jan 3 (department stores, trains, banks, sights)</h1>"
          + f'<p class="by">Updated {_eny_chk_txt} · from official notices by each store, railway and venue</p>'
          + ('<p class="ap"><mark>The 2026-27 New Year period is over</mark>; below is what was announced at the time.</p>' if _eny_past else '')
          + '<p class="ap">Over the Japanese New Year holidays (Dec 29 to Jan 3) many places close, and Jan 1 is the day most of them do. '
            'This page covers only <mark>opening hours and train service</mark>: department stores, electronics stores, trains, banks and ATMs, '
            f'and paid sights. It has {_eny_n_ann} official notices or standing rules so far; places that haven\'t announced yet are listed at '
            'the end of each section, with the date last year\'s notice came out where there was one.</p>'
          + (f'<div class="pick"><b>The short version</b><ul>{_eny_key}</ul></div>' if _eny_key else '')
          + '<nav class="atoc"><b>On this page</b><ol>'
          + ''.join(f'<li><a href="#{k}">{lab}</a></li>' for k, lab, _ in _ENY_SEC)
          + '<li><a href="#faq">FAQ</a></li></ol></nav>'
          + '<div class="nyf" role="group" aria-label="Show one city only"><button type="button" data-c="all" aria-pressed="true">All</button>'
          + ''.join(f'<button type="button" data-c="{k}" aria-pressed="false">{v}</button>' for k, v in _ENY_CITY if k != 'all' and k in _eny_used)
          + '</div>'
          + _eny_secs
          + (f'<p class="ap">{_eny_lk_h}</p>' if _eny_lk_h else '')
          + '<div id="faq"></div>' + faq_visible(_eny_faq, 'FAQ')
          + ('<details class="more"><summary>Things to watch on the official pages</summary><ul>' + _eny_conf + '</ul></details>' if _eny_conf else '')
          + '<p class="disc">Opening hours are as each store and operator officially announces them; branches may differ, and this summary may miss '
            f'something. Checked on {_eny_chk_txt}; places not announced yet will be added once they are, but maybe not straight away.</p>'
          + '</article>' + _eny_js
          + en_foot())
        pages.append(('/en/japan-new-year-hours/', 0.6))
