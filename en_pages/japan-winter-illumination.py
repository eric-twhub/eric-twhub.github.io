# page: /japan-winter-illumination/ | Winter illuminations still lit after New Year: dates, hours, tickets | Winter and seasonal events
# page: /japan-snow-day-trip/ | Snow day trips from Tokyo, Osaka and Nagoya without skiing | Winter and seasonal events
# 冬季點燈與當天來回看雪的英文版。資料同 winter.json（日期、地區、要不要顯示都從中文資料算，算法同 gen.py 的中文區段）；
# 顯示的文字在 en_pages/data/winter-en.json，以中文 name（衝突清單用 item）對應，沒有英文的那一項英文頁先不放。
# winter-en.json 的 _of 是翻譯當時 winter.json（不含 _ 開頭與 checked）的雜湊：中文改了建置會印「英文版待更新」，
# 對照改完英文後把 _of 換成建置印出的新雜湊。中文頁 gen.py 寫死的段落（FAQ、說明）也照翻，改中文那段要記得一起改。
# 英文頁拿掉的：連到中文頁的「站上整理」（只連有英文版的）、各地聖誕跨年頁（有英文版才連）。這兩頁中文版沒有平台商品。
# 全部全域變數用 _ewn_ 開頭（gen.py 後面會蓋掉 _ss、_hc 這類短名），json 一律重新從檔案讀。
if os.path.exists('winter.json') and os.path.exists('en_pages/data/winter-en.json'):
    _ewn_W = json.load(open('winter.json', encoding='utf-8'))
    _ewn_E = json.load(open('en_pages/data/winter-en.json', encoding='utf-8'))
    _ewn_src = {k: v for k, v in _ewn_W.items() if not k.startswith('_') and k != 'checked'}
    _ewn_h = hashlib.sha1(json.dumps(_ewn_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ewn_h != _ewn_E.get('_of'):
        _en_todo.append(f'冬季點燈／當天來回看雪：winter.json 改過（新雜湊 {_ewn_h}），對照 en_pages/data/winter-en.json 更新英文後改 _of')

    _ewn_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _ewn_iso = _ewn_today.isoformat()
    _ewn_es = html.escape
    _ewn_MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    _ewn_chk = datetime.date.fromisoformat(_ewn_W['checked'])
    _ewn_chk_txt = f'{_ewn_MON[_ewn_chk.month - 1]} {_ewn_chk.day}, {_ewn_chk.year}'

    def _ewn_md(iso):
        d = datetime.date.fromisoformat(iso)
        return f'{_ewn_MON[d.month - 1]} {d.day}'

    def _ewn_ymd(iso):
        d = datetime.date.fromisoformat(iso)
        return f'{_ewn_MON[d.month - 1]} {d.day}, {d.year}'

    def _ewn_rng(a, b):
        if not a and not b:
            return ''
        if a and b and a[:4] == b[:4]:
            return f'{_ewn_md(a)} to {_ewn_ymd(b)}'
        if not b:
            return f'From {_ewn_ymd(a)} (end date not given)'
        if not a:
            return f'Until {_ewn_ymd(b)} (start date not given)'
        return f'{_ewn_ymd(a)} to {_ewn_ymd(b)}'

    def _ewn_a(url, label, lang='ja'):
        note = {'ja': ' (in Japanese)', 'zh': ' (in Chinese)', 'en': ''}[lang]
        return (f'<a href="{_ewn_es(url)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">'
                f'{_ewn_es(label)}</a>{note}')

    def _ewn_tr(sec, key, what):
        t = _ewn_E[sec].get(key)
        if not t:
            _en_todo.append(f'冬季點燈／當天來回看雪：{what}「{key}」沒有英文，英文頁先不放')
        return t

    # ---------- 點燈頁 ----------
    _EWN_REG = [('hokkaido', 'Hokkaido'), ('tohoku', 'Tohoku'), ('kanto', 'Tokyo and around'),
                ('chubu', 'Central Japan (Nagoya, Shizuoka, Gifu)'), ('kansai', 'Kansai'), ('kyushu', 'Kyushu')]
    _ewn_lights = []
    for _ewn_x in _ewn_W['lights']:
        if _ewn_x['to'] >= _ewn_iso:
            _ewn_t = _ewn_tr('lights', _ewn_x['name'], '燈飾')
            if _ewn_t:
                _ewn_lights.append((_ewn_x, _ewn_t))
    _ewn_lights.sort(key=lambda p: (p[0]['from'], p[0]['to']))
    _ewn_n = len(_ewn_lights)
    _ewn_now = [p for p in _ewn_lights if p[0]['from'] <= _ewn_iso]
    _ewn_late = sorted(_ewn_lights, key=lambda p: p[0]['to'])[-3:][::-1]

    def _ewn_guide(zh):
        u = EN_PAGES.get(zh or '')
        return f'<a href="{U(u)}">Our guide</a>' if u else ''

    # 只在指定日點燈的：日期清單用站上既有的資料（藏王 zao.json、白川鄉 shirakawago.json）
    _ewn_days = {}
    if os.path.exists('zao.json'):
        _ewn_days['/japan-zao-juhyo/'] = json.load(open('zao.json', encoding='utf-8'))['lightup']['dates']
    if os.path.exists('shirakawago.json'):
        _ewn_days['/japan-shirakawago-lightup/'] = json.load(open('shirakawago.json', encoding='utf-8'))['dates']

    def _ewn_card(x, t):
        dd = _ewn_days.get(x.get('page') or '')
        attr = (f' data-d="{",".join(dd)}"' if dd else '') + (f' data-w="{",".join(map(str, x["wd"]))}"' if x.get('wd') else '')
        rows = [('Dates', _ewn_rng(x['from'], x['to']))]
        if x.get('time') and t.get('time'):
            rows.append(('Lights on', _ewn_es(t['time'])))
        if x.get('closed') and t.get('closed'):
            rows.append(('Closed', _ewn_es(t['closed'])))
        rows.append(('Entry', _ewn_es(t['fee']) if x.get('fee') and t.get('fee') else "The official site doesn't mention a charge"))
        if x.get('access') and t.get('access'):
            rows.append(('Getting there', _ewn_es(t['access'])))
        return (f'<div class="memo wnc" data-f="{x["from"]}" data-t="{x["to"]}"{attr}>'
                f'<b class="mt">{_ewn_es(t["name"])} <span class="wnon" hidden>Lit on this day</span></b>'
                f'<p class="wnjp">{_ewn_es(x["jp"])} · {_ewn_es(t["city"])}</p><dl>'
                + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows) + '</dl>'
                + (f'<p class="wnn">{_ewn_es(t["note"])}</p>' if x.get('note') and t.get('note') else '')
                + f'<p class="lk">{_ewn_a(x["src"], "Official site", t.get("src_lang", "ja"))}{_ewn_guide(x.get("page"))}</p></div>')

    _ewn_secs = ''
    for _ewn_k, _ewn_lab in _EWN_REG:
        _ewn_xs = [p for p in _ewn_lights if p[0]['region'] == _ewn_k]
        if _ewn_xs:
            _ewn_secs += (f'<h2 id="r-{_ewn_k}">{_ewn_lab} ({len(_ewn_xs)})</h2><div class="memos">'
                          + ''.join(_ewn_card(x, t) for x, t in _ewn_xs) + '</div>')

    _ewn_ord = lambda n: f'{n}{"th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")}'

    def _ewn_pend_li(p, t, last=True):
        out = f'<li><b>{_ewn_es(t["name"])}</b> ({_ewn_es(p["jp"])}, {_ewn_es(t["city"])}): {_ewn_es(t["why"])}'
        ly = p.get('last_year') or {}
        if last and ly.get('from'):
            m = re.search(r'第\s*(\d+)\s*回', ly.get('edition', ''))
            out += (f' Last year it ran {_ewn_rng(ly.get("from"), ly.get("to"))}'
                    + (f' (the {_ewn_ord(int(m.group(1)))} edition)' if m else '')
                    + "; this year's dates are whatever the official site announces.")
        return out + f' {_ewn_a(p["src"], "Official site")}</li>'

    _ewn_pend = []
    for _ewn_p in _ewn_W['pending']:
        if 'スキー' not in _ewn_p['jp']:
            _ewn_t = _ewn_tr('pending', _ewn_p['name'], '日期未公布')
            if _ewn_t:
                _ewn_pend.append((_ewn_p, _ewn_t))
    _ewn_pend_h = ''.join(_ewn_pend_li(p, t) for p, t in _ewn_pend)

    # 12 月就結束的聖誕燈飾：中文頁連各地聖誕跨年頁（xmas-ny.json 在的時候）或聖誕活動頁；英文只連有英文版的
    if os.path.exists('xmas-ny.json'):
        _ewn_xm = [(u, n) for u, n in (('/tokyo/christmas-newyear/', 'Tokyo'), ('/osaka/christmas-newyear/', 'Osaka'),
                                        ('/kyoto/christmas-newyear/', 'Kyoto'), ('/nagoya/christmas-newyear/', 'Nagoya'),
                                        ('/hokkaido/christmas-newyear/', 'Hokkaido'), ('/fukuoka/christmas-newyear/', 'Fukuoka'),
                                        ('/okinawa/christmas-newyear/', 'Okinawa')) if u in EN_PAGES]
    else:
        _ewn_xm = [(u, n) for u, n in (('/japan-seasonal-event/', 'Christmas events in Japan'),
                                        ('/tokyo/christmas-market/', 'Tokyo Christmas markets')) if u in EN_PAGES]
    _ewn_xm_h = ', '.join(f'<a href="{U(EN_PAGES[u])}">{n}</a>' for u, n in _ewn_xm)

    # 選日期
    _ewn_max = max(p[0]['to'] for p in _ewn_lights) if _ewn_lights else _ewn_iso
    _ewn_pk = ('<div class="tdpk" id="wnpk" hidden><b>Which day will you be in Japan?</b>'
               '<label class="tdmore">Pick a date<input type="date" id="wndt"></label>'
               '<p class="disc" id="wnsum"></p>'
               '<p class="disc">Shirakawa-go and Zao count only the light-up days announced on their official sites, and the '
               'Yunishigawa riverbank only Fridays to Sundays. Everything else goes by its run dates, so check each one\'s '
               '"Closed" line for days off.</p></div>')
    _ewn_js = ('<script>(function(){var pk=document.getElementById("wnpk");if(!pk)return;'
               'var M=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];'
               'var t=new Date(Date.now()+324e5).toISOString().slice(0,10),inp=document.getElementById("wndt"),'
               's=document.getElementById("wnsum"),cs=document.querySelectorAll(".wnc");'
               'function show(k){var n=0,w=new Date(k+"T00:00:00Z").getUTCDay();cs.forEach(function(c){var on=c.getAttribute("data-f")<=k&&k<=c.getAttribute("data-t"),'
               'dd=c.getAttribute("data-d"),dw=c.getAttribute("data-w");if(on&&dd)on=dd.split(",").indexOf(k)>=0;'
               'if(on&&dw)on=dw.split(",").indexOf(String(w))>=0;'
               'c.querySelector(".wnon").hidden=!on;c.classList.toggle("wnoff",!on);if(on)n++;});'
               'var p=k.split("-"),d=M[+p[1]-1]+" "+(+p[2]);'
               's.textContent=(k===t?"Today in Japan ("+d+")":"On "+d)+": "+n+(n===1?" place is":" places are")+" lit. They are the ones marked \\u201cLit on this day\\u201d below.";}'
               f'inp.min=t;inp.max="{_ewn_max}";inp.value=t;inp.onchange=function(){{if(inp.value)show(inp.value)}};'
               'pk.hidden=false;show(t);})();</script>')
    _ewn_css = ('<style>'
      '.tdpk{border:2px dashed var(--edge);border-radius:14px;padding:12px 14px;margin:10px 0 14px;background:var(--paper)}'
      '.tdpk>b{color:var(--ink);font-size:1.02rem;display:block;margin-bottom:6px}'
      '.tdmore{display:flex;align-items:center;gap:8px;font-size:.9rem;flex-wrap:wrap}'
      '.tdmore input{font:inherit;font-size:16px;padding:5px 8px;border:1.5px solid var(--edge);border-radius:8px;background:var(--card)}'
      '.tdpk .disc{margin:8px 0 0}'
      '.wnjp{margin:-4px 0 8px;font-size:.86rem;color:#8a6d55}'
      '.wnn{margin:8px 0 0;font-size:.92rem}'
      '.wnon{display:inline-block;font-size:.78rem;background:#16a34a;color:#fff;border-radius:999px;padding:1px 8px;vertical-align:middle}'
      '.wnon[hidden]{display:none}.wnc.wnoff{opacity:.55}'
      '</style>')

    # FAQ：算法同中文頁（免費的判斷用中文的 fee 欄位，顯示英文）
    _ewn_free = [(x, t) for x, t in _ewn_lights if not x.get('fee') or x['fee'].startswith(('街上燈飾免費', '東遊園地'))]
    _ewn_sp = next(((x, t) for x, t in _ewn_lights if x['name'].startswith('札幌白色燈樹節')), None)
    _ewn_kb = next(((x, t) for x, t in _ewn_lights if x['name'].startswith('神戶光之祭典')), None)
    _ewn_ot = next(((p, t) for p, t in _ewn_pend if p['name'] == '小樽雪燈之路'), None)
    _ewn_by_page = {x.get('page'): (x, t) for x, t in _ewn_lights if x.get('page')}
    _ewn_faq = []
    if _ewn_late:
        _ewn_faq.append(('Are there still illuminations in Japan after Christmas?',
            f'Yes. All {_ewn_n} places on this page are still lit after Jan 5, for example '
            + ', '.join(f'{t["name"]} (until {_ewn_md(x["to"])})' for x, t in _ewn_late)
            + '. Christmas illuminations that end on Dec 25 (Midosuji, Osaka Hikari Renaissance, Tokyo Disney\'s Christmas and so on) '
              'aren\'t included here.'))
    _ewn_free_paid = [t['name'] for x, t in _ewn_free if x.get('fee')]
    _ewn_free_none = [t['name'] for x, t in _ewn_free if not x.get('fee')]
    _ewn_extra = [n for z, n in (('/japan-shirakawago-lightup/', 'Shirakawa-go'), ('/japan-zao-juhyo/', 'Zao')) if z in _ewn_by_page]
    if _ewn_free:
        _ewn_faq.append(('Which winter illuminations in Japan are free?', (
            ('Free, or charged only in part, according to the official sites: ' + ', '.join(_ewn_free_paid) + '. ' if _ewn_free_paid else '')
            + (('The official sites for ' + ', '.join(_ewn_free_none) + ' don\'t mention any charge, so this page says just that. ')
               if _ewn_free_none else '')
            + (' and '.join(_ewn_extra) + (' charge nothing for the light-up itself' if len(_ewn_extra) > 1 else ' charges nothing for the light-up itself')
               + ', but you have to sort out parking, a tour or the ropeway fare.' if _ewn_extra else '')).strip()))
    if _ewn_sp:
        _ewn_faq.append(('Is Sapporo White Illumination still on after Christmas?',
            'The main Odori site closes on Dec 25, but other sites stay lit: ' + _ewn_sp[1]['note'].split(': ', 1)[-1]))
    if _ewn_kb:
        _kx, _kt = _ewn_kb
        _ewn_faq.append((f'When is Kobe Luminarie {_kx["from"][:4]}, and do you need a ticket?',
            f'{_ewn_rng(_kx["from"], _kx["to"])}. {_kt["note"].split(". ")[0].rstrip(".")}. {_kt["fee"]}.'))
    if _ewn_ot:
        _ewn_faq.append(('When is the Otaru Snow Light Path 2027?',
            f'On {_ewn_chk_txt} the official site still hadn\'t announced dates for the 29th edition (2027); it only had posts from last year\'s '
            '28th edition, which ended on Feb 14. We don\'t treat last year\'s dates as this year\'s, and will add them once they are announced.'))
    _ewn_sw = [d for d in _ewn_days.get('/japan-shirakawago-lightup/', []) if d >= _ewn_iso]
    _ewn_zw = [d for d in _ewn_days.get('/japan-zao-juhyo/', []) if d >= _ewn_iso]
    _ewn_sz = []
    if '/japan-shirakawago-lightup/' in _ewn_by_page and _ewn_sw:
        _ewn_sz.append(f'Shirakawa-go is lit on only {len(_ewn_sw)} evening{"s" if len(_ewn_sw) > 1 else ""} '
                       f'({", ".join(_ewn_md(d) for d in _ewn_sw)}), and you need to sort out parking or a bus tour first.')
    if '/japan-zao-juhyo/' in _ewn_by_page and _ewn_zw:
        _ewn_sz.append(f'The Zao snow monster light-up is only on set days ({len(_ewn_zw)} still to come, the last on {_ewn_md(_ewn_zw[-1])}); '
                       'in January they are mostly weekends and three-day weekends.')
    if _ewn_sz:
        _ewn_g = [z for z in ('/japan-shirakawago-lightup/', '/japan-zao-juhyo/') if z in _ewn_by_page and z in EN_PAGES]
        _ewn_faq.append(('Are the Shirakawa-go and Zao light-ups on every night?',
            'No. ' + ' '.join(_ewn_sz) + (' Each has its own guide on this site on how to get there.' if len(_ewn_g) == 2 else '')))
    _ewn_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _ewn_faq]}, ensure_ascii=False)

    _ewn_conf = ''
    for _ewn_c in _ewn_W['conflicts']:
        if _ewn_c['item'] == '箱館山從大阪過去要多久':
            continue
        _ewn_t = _ewn_tr('conflicts', _ewn_c['item'], '官方寫法不一致')
        if _ewn_t:
            _ewn_conf += (f'<li><b>{_ewn_es(_ewn_t["item"])}</b>: {_ewn_es(_ewn_t["a"])}; {_ewn_es(_ewn_t["b"])}. '
                          f'{_ewn_es(_ewn_t.get("note", ""))}</li>')

    # 描述裡點名的（中文頁 head 寫死的那串），只列還在頁上的
    _ewn_desc_names = [t['name'] for x, t in _ewn_lights if x['name'].split('（')[0].split(' 20')[0] in (
        '丸之內燈飾', '東京巨蛋城冬季燈飾', '相模湖 Illumillion', '足利花卉公園「光之花庭」', '名花之里冬季燈海',
        '伊豆高原 Granillumi 第 12 季', '神戶光之祭典', '札幌白色燈樹節', '函館冬季燈光 Hakodate Winter Lights',
        '層雲峽溫泉冰瀑祭', '弘前城雪燈籠祭', '豪斯登堡「光之王國」', '長崎燈會')]
    _ewn_desc_names = [re.sub(r'\s*\((\d+)(st|nd|rd|th)\)$|\s+20\d\d(-20\d\d)?$|, 12th season$', '', n) for n in _ewn_desc_names]

    _ewn_has_snow = any(not x.get('season_to') or x['season_to'] >= _ewn_iso for x in _ewn_W['snow'])
    if _ewn_lights:
        write('en/japan-winter-illumination/index.html',
          en_head(f'Japan Winter Illuminations 2026-27: {_ewn_n} Still Lit in January and February (Dates, Hours, Tickets)',
                  f'{_ewn_n} winter illuminations in Japan still lit after Christmas'
                  + (': ' + ', '.join(_ewn_desc_names) if _ewn_desc_names else '')
                  + '. Dates, lighting hours, tickets and access for each, from the official sites; pick a date to see which are lit that day.',
                  '/japan-winter-illumination/', '<script type="application/ld+json">' + _ewn_ld + '</script>')
          + en_topnav('/japan-winter-illumination/')
          + _ewn_css
          + '<article class="art">'
          + f'<h1>Winter illuminations in Japan 2026-27: {_ewn_n} you can still see after New Year</h1>'
          + f'<p class="by">Updated {_ewn_W["checked"]} · from each organizer\'s and venue\'s official site</p>'
          + '<p class="ap">Many illuminations come down as soon as Christmas is over, so people visiting Japan in January or February often miss out. '
            'This page only lists the ones <mark>still lit after Jan 5</mark>. For each one we went back to the official site for the dates, '
            'the lighting hours and whether you need a ticket.</p>'
          + f'<p class="ap">Already running now (Japan time, {_ewn_md(_ewn_iso)}): {len(_ewn_now)}. '
            f'The one that runs longest is {_ewn_es(_ewn_late[0][1]["name"])}, until {_ewn_ymd(_ewn_late[0][0]["to"])}.</p>'
          + _ewn_pk
          + '<nav class="atoc"><b>On this page</b><ol>'
          + ''.join(f'<li><a href="#r-{k}">{lab}</a></li>' for k, lab in _EWN_REG if any(p[0]['region'] == k for p in _ewn_lights))
          + ('<li><a href="#pending">Dates not announced yet</a></li>' if _ewn_pend else '')
          + '<li><a href="#faq">FAQ</a></li></ol></nav>'
          + _ewn_secs
          + (('<h2 id="pending">2027 dates not announced yet</h2>'
              f'<p class="ap">These are held every year, but on {_ewn_chk_txt} their official sites didn\'t yet show this year\'s dates. '
              'We don\'t treat last year\'s dates as this year\'s.</p>'
              f'<ul>{_ewn_pend_h}</ul>') if _ewn_pend else '')
          + (f'<p class="ap">For Christmas illuminations that end in December (shopping centre Christmas trees and the like), see: {_ewn_xm_h}.</p>'
             if _ewn_xm else '')
          + (f'<p class="ap">Want to touch snow or go sledding this winter? <a href="{U(EN_PAGES["/japan-snow-day-trip/"])}">'
             'Snow day trips from Tokyo, Osaka and Nagoya</a>.</p>' if _ewn_has_snow else '')
          + '<div id="faq"></div>' + faq_visible(_ewn_faq, 'FAQ')
          + ('<details class="more"><summary>Where the official sources disagree</summary><ul>' + _ewn_conf + '</ul></details>' if _ewn_conf else '')
          + '<details class="more"><summary>Sources</summary><ul>'
          + ''.join(f'<li>{_ewn_es(t["name"])}: {_ewn_a(x["src"], t.get("src_name") or x["src"].split("//")[1].split("/")[0], t.get("src_lang", "ja"))}</li>'
                    for x, t in _ewn_lights)
          + '</ul></details>'
          + f'<p class="disc">The official pages are what count for dates and times, and this summary may miss something. Checked on {_ewn_chk_txt}; '
            'if the organizers change anything later, this page may not catch up straight away.</p>'
          + '</article>' + _ewn_js
          + en_foot())
        pages.append(('/en/japan-winter-illumination/', 0.6))

    # ---------- 當天來回看雪 ----------
    _EWN_FROM = [('tokyo', 'From Tokyo'), ('osaka', 'From Osaka'), ('nagoya', 'From Nagoya')]
    _EWN_SNOW = {'artificial': 'Artificial (as the official site says)', 'natural': 'Natural snow', 'both': 'Natural and artificial'}

    def _ewn_season(x, t):
        if x.get('season_text'):
            return _ewn_es(t.get('season_text') or '')
        if x.get('season_from') or x.get('season_to'):
            return _ewn_rng(x.get('season_from'), x.get('season_to')) + (' (planned)' if x.get('est') else '')
        return 'Not a ski area, so there is no season'

    def _ewn_scard(x, t):
        rows = [('Getting there', _ewn_es(t['how'])), ('Season', _ewn_season(x, t))]
        if x.get('season_note') and t.get('season_note'):
            rows.append(('Note', _ewn_es(t['season_note'])))
        if x.get('snow'):
            rows.append(('Snow', _EWN_SNOW.get(x['snow'], '')))
        rows.append(('What to do', _ewn_es(t['what'])))
        rows.append(('Cost', _ewn_es(t['fee'])))
        if x.get('rental') and t.get('rental'):
            rows.append(('Rental', _ewn_es(t['rental'])))
        return (f'<div class="memo"><b class="mt">{_ewn_es(t["name"])}</b>'
                f'<p class="wnjp">{_ewn_es(x["jp"])}</p><dl>'
                + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows) + '</dl>'
                + (f'<p class="wnn">{_ewn_es(t["note"])}</p>' if x.get('note') and t.get('note') else '')
                + f'<p class="lk">{_ewn_a(x["src"], "Official site")}{_ewn_guide(x.get("page"))}</p></div>')

    _ewn_ws = []
    for _ewn_x in _ewn_W['snow']:
        if not _ewn_x.get('season_to') or _ewn_x['season_to'] >= _ewn_iso:
            _ewn_t = _ewn_tr('snow', _ewn_x['name'], '看雪地點')
            if _ewn_t:
                _ewn_ws.append((_ewn_x, _ewn_t))
    _ewn_wsn = len(_ewn_ws)
    _ewn_ssecs = ''
    for _ewn_k, _ewn_lab in _EWN_FROM:
        _ewn_xs = [p for p in _ewn_ws if p[0]['from'] == _ewn_k]
        if _ewn_xs:
            _ewn_ssecs += (f'<h2 id="f-{_ewn_k}">{_ewn_lab} ({len(_ewn_xs)})</h2><div class="memos">'
                           + ''.join(_ewn_scard(x, t) for x, t in _ewn_xs) + '</div>')
    _ewn_sfree = [t['name'] for x, t in _ewn_ws if '免費' in x['fee'] and '玩雪' in x['fee'] or 'キッズピア免費' in x['fee']]
    _ewn_spend = []
    for _ewn_p in _ewn_W['pending']:
        if 'スキー' in _ewn_p['jp']:
            _ewn_t = _ewn_tr('pending', _ewn_p['name'], '開放日未公布')
            if _ewn_t:
                _ewn_spend.append((_ewn_p, _ewn_t))
    _ewn_sfaq = [
        ('Where is the closest place to see snow near Tokyo?',
         'The closest is Sayama Ski Area in Tokorozawa: indoors, with artificial snow, right outside the ticket gate at Seibukyujo-mae Station; '
         'entry is ¥1,200 for adults. For a real snowy mountain, GALA Yuzawa is on the Joetsu Shinkansen line, and JR East\'s travel site says '
         'the fastest trip from Tokyo Station takes 71 minutes; the station is the ski area.'),
        ('Is a snow day trip worth it if you don\'t ski?',
         f'Every one of the {_ewn_wsn} places on this page has something for non-skiers (sledding, a snow play area or snowy scenery), '
         'and apart from Shirakawa-go, each official site says you can rent snow wear or sleds.'),
        ('Where can you play in the snow for free?',
         ('The official sites say the snow play area is free at: ' + ', '.join(_ewn_sfree) + '. ' if _ewn_sfree else '')
         + 'At Hakodateyama you only pay for the gondola round trip; the children\'s snow area at White Pia Takasu is free, but you have to get '
           'there yourself (the official site lists a bus tour from Nagoya).'),
        ('How long does a snow day trip from Osaka take? Can you trust the times on official sites?',
         'Read them carefully. Rokkosan Snow Park\'s official site says "about 60 minutes from central Osaka", which is a driving time. '
         'Hakodateyama\'s site gives three different figures (80, 70 and 78 minutes), and 78 minutes appears to be just the train to '
         'Omi-Imazu Station. This page only gives the routes from the official sites and doesn\'t add up the times for you.'),
        ('Is it real snow or artificial snow?',
         'Sayama is an indoor slope, and Karuizawa Prince\'s official site says its slopes rely on snowmaking machines and snow guns, so they '
         'don\'t depend on snowfall. Neither gives you snowy mountain scenery. GALA Yuzawa, Hakodateyama and Biwako Valley are up in the mountains, and '
         'their official sites say opening depends on the snow.'),
    ]
    _ewn_sld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                           'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                          for q, a in _ewn_sfaq]}, ensure_ascii=False)
    _ewn_ill_u = EN_PAGES.get('/japan-winter-illumination/') if _ewn_lights else None
    _ewn_ski_u = EN_PAGES.get('/japan-ski-resort/')

    if _ewn_ws:
        write('en/japan-snow-day-trip/index.html',
          en_head(f'Snow Day Trips from Tokyo, Osaka and Nagoya: {_ewn_wsn} Places to Play in the Snow Without Skiing (2026-27)',
                  'Where to see and play in snow in Japan on a day trip, no skiing needed: GALA Yuzawa, Sayama indoor slope, Karuizawa Prince, '
                  'Fujiten and Yeti from Tokyo; Rokkosan, Biwako Valley and Hakodateyama from Osaka; White Pia Takasu and Shirakawa-go from Nagoya. '
                  'Season dates, how to get there by train and bus, snow play fees and snow wear rental, from the official sites.',
                  '/japan-snow-day-trip/', '<script type="application/ld+json">' + _ewn_sld + '</script>')
          + en_topnav('/japan-snow-day-trip/')
          + _ewn_css
          + '<article class="art">'
          + f'<h1>Snow day trips from Tokyo, Osaka and Nagoya: {_ewn_wsn} places to play in the snow without skiing</h1>'
          + f'<p class="by">Updated {_ewn_W["checked"]} · from each ski area\'s and tourist office\'s official site</p>'
          + '<p class="ap">Staying in a big city, with only one free day, and want the family to touch real snow? This page is for you. '
            'It only lists places you can reach and get back from in a day by public transport, with <mark>an area where you can play in the '
            'snow without skiing</mark>. Season dates, snow play fees and snow wear rental are as the official sites give them.</p>'
          + '<p class="ap">Most opening dates are marked "planned" and depend on the snow, so check the official site again the day before you go.</p>'
          + '<nav class="atoc"><b>On this page</b><ol>'
          + ''.join(f'<li><a href="#f-{k}">{lab}</a></li>' for k, lab in _EWN_FROM if any(p[0]['from'] == k for p in _ewn_ws))
          + '<li><a href="#faq">FAQ</a></li></ol></nav>'
          + _ewn_ssecs
          + (('<h2>Opening date not announced yet</h2><ul>' + ''.join(
                f'<li><b>{_ewn_es(t["name"])}</b> ({_ewn_es(t["city"])}): {_ewn_es(t["why"])} {_ewn_a(p["src"], "Official site")}</li>'
                for p, t in _ewn_spend) + '</ul>') if _ewn_spend else '')
          + (('<p class="ap">'
              + (f'For lights in the evening: <a href="{U(_ewn_ill_u)}">Japan winter illuminations 2026-27</a> (only those still lit after New Year). '
                 if _ewn_ill_u else '')
              + (f'If you want to ski: <a href="{U(_ewn_ski_u)}">ski lift prices in Japan</a>.' if _ewn_ski_u else '')
              + '</p>') if (_ewn_ill_u or _ewn_ski_u) else '')
          + '<div id="faq"></div>' + faq_visible(_ewn_sfaq, 'FAQ')
          + '<details class="more"><summary>Sources</summary><ul>'
          + ''.join(f'<li>{_ewn_es(t["name"])}: {_ewn_a(x["src"], x["src"].split("//")[1].split("/")[0])}</li>' for x, t in _ewn_ws)
          + '</ul></details>'
          + f'<p class="disc">The official pages are what count for seasons and prices, and this summary may miss something. Checked on {_ewn_chk_txt}; '
            'if anything changes later, this page may not catch up straight away.</p>'
          + '</article>'
          + en_foot())
        pages.append(('/en/japan-snow-day-trip/', 0.6))
