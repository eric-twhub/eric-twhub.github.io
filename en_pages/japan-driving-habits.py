# page: /japan-driving-habits/ | Driving in Japan: rules with fines and habits that aren't law | Trains and getting around
# 在日本開車（法規 vs 習慣）英文版。資料同 driving-habits.json；英文翻譯放在這個檔，以中文的項目標題 t 對應。
# _EDH_OF 是翻譯當時 driving-habits.json（不含 checked、_說明）加上中文 FAQ 的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _EDH_OF 換成建置印出的新雜湊。
# 英文頁拿掉的：每張卡的「台灣」那一行、日本那一行裡跟台灣比較的半句、「駕照譯本」（講台灣駕照，不改寫成國際駕照的說法）、
# Trip.com 租車 cta、連到只有中文的駕照譯本頁與 eSIM 頁。NOC 英文頁存在才連過去，否則只留文字。
if 'DH' in globals():
    _EDH_OF = '274a639e'

    _EDH_CSS = ('<style>'
                '.thc{border:1px solid var(--line);border-left:4px solid var(--acc);'
                'border-radius:10px;background:var(--card);padding:16px 18px;margin:12px 0}'
                '.thh{display:flex;align-items:baseline;justify-content:space-between;'
                'gap:10px;flex-wrap:wrap;margin-bottom:8px}'
                '.thh b{font-size:1.05rem}'
                '.thq,.thf{margin:7px 0;font-size:.9rem;line-height:1.8}'
                '.thq b,.thf b{color:var(--dim);font-weight:600}'
                '.thl{margin:11px 0 0;font-size:.85rem}'
                '.tpcat{font-size:.74rem;color:var(--dim);border:1px solid var(--line);border-radius:999px;padding:1px 9px;white-space:nowrap}'
                '</style>')

    _EDH_LAW = 'Road Traffic Act'
    _EDH_ORDER = 'Road Traffic Act Enforcement Order'
    # 項目標題 t → 英文欄位。art_en 是條號的英文；fine_en / fine2_en 是違規名稱的讀音與說明。
    _EDH_ITEM = {
     '喇叭不是想按就能按': {
        't': "Don't use the horn unless you have to",
        'jp': "Japanese law says you may not sound the horn, except on stretches where a sign tells you to, and when it's unavoidable "
              'to prevent danger.',
        'quote': 'Drivers of vehicles must not sound the horn, except where laws and regulations require it. However, this does not apply '
                 'when it is unavoidable in order to prevent danger.',
        'art_en': 'Road Traffic Act, Article 54, paragraph 2',
        'fine_en': 'keionki shiyō seigen ihan: breaking the limits on horn use',
        'note': 'Conversely, on mountain roads with a <span lang="ja">警笛鳴らせ</span> (keiteki narase, "sound your horn") sign, '
                'you must sound it; that is paragraph 1 of the same article.',
     },
     '方向燈要提前多久打': {
        't': 'How early to signal',
        'jp': 'Japan writes the timing into law: a distance for turns, a number of seconds for lane changes.',
        'nums': {'右轉、左轉、迴轉': ('Right turn, left turn, U-turn', '30 m before the intersection'),
                 '同向變換車道': ('Changing lanes', '3 seconds before you move')},
        'quote': 'When turning left: on reaching a point 30 metres before the point where the turn is to be made (for a turn at an '
                 'intersection, the near edge of that intersection). / When changing course to the left while travelling in the same '
                 'direction: 3 seconds before the change is to be made.',
        'art_en': 'Road Traffic Act Enforcement Order, Article 21',
        'fine_en': 'aizu furikō: failure to signal',
        'note': "Turn the signal off once you've finished the move. Signalling when you aren't about to make the move is also a "
                'violation (paragraph 4 of the same article).',
     },
     '超車道不能一直開': {
        't': "Don't stay in the overtaking lane",
        'jp': 'The rule is to drive in the leftmost lane. The lanes to the right are for overtaking, and you move back once you have '
              'passed. On roads with three or more lanes you may use the middle lanes according to your speed, but the rightmost lane '
              'is still only for overtaking.',
        'quote': 'On roads with marked lanes, vehicles must travel in the first lane counted from the left edge of the road.',
        'art_en': 'Road Traffic Act, Article 20, paragraph 1',
        'fine_en': 'tsūkōtai ihan: lane violation',
     },
     '車距要留多少': {
        't': 'How much following distance to keep',
        'jp': 'The law gives no distance in metres. It says: enough distance to avoid hitting the car in front if it stops suddenly. '
              "Drivers in Japan generally leave a good gap; it isn't politeness, it's this rule.",
        'quote': 'When travelling directly behind another vehicle on the same course, vehicles must keep from it the distance needed '
                 'to avoid a rear-end collision even if the vehicle in front stops suddenly.',
        'art_en': 'Road Traffic Act, Article 26',
        'fine_en': 'shakan kyori fuhoji: not keeping a safe following distance',
        'fine2_en': 'the same offence on expressways',
     },
     '天沒黑就開大燈': {
        't': 'Headlights on from sunset, not from dark',
        'jp': 'The legal duty covers "night", defined as sunset to sunrise. In tunnels without enough lighting you must also turn '
              "your lights on in the daytime. You often see Japanese cars with lights on while it's still bright: that's the early-"
              "lights campaign, not a legal duty. But the duty starts at sunset, not when it gets dark.",
        'quote': 'Vehicles on the road at night (meaning from sunset to sunrise) must turn on their headlights, side lights, tail '
                 'lights and other lights as set by Cabinet Order.',
        'art_en': 'Road Traffic Act, Article 52, paragraph 1',
        'fine_en': 'mutōka: driving without lights',
        'note': "Article 18 of the Enforcement Order is specific about tunnels: if you can't see clearly 50 m ahead on an ordinary "
                'road, or 200 m ahead on an expressway, turn your lights on.',
     },
     '隧道裡不能超車': {
        't': 'No overtaking in tunnels',
        'jp': 'The article applies to tunnels without marked lanes: overtaking is banned in those. In tunnels with marked lanes, '
              'follow the signs. The same article also bans overtaking near bends, near the top of an uphill slope and on steep '
              'downhill slopes.',
        'quote': 'In the following parts of the road, vehicles must not change course, or pass beside the vehicle in front, in order '
                 'to overtake another vehicle (other than light vehicles): 1. near bends, near the top of an uphill slope, or on a '
                 'steep downhill slope; 2. tunnels (only parts of the road without marked lanes).',
        'art_en': 'Road Traffic Act, Article 30',
        'note': "You often hear that Japanese drivers don't slow down when entering a tunnel. Speed limits are as signed, and the law "
                'has no rule saying to slow down for tunnels; but near the top of an uphill slope and on steep downhill slopes are '
                'places where the law requires you to go slowly (<span lang="ja">徐行</span>, jokō; Article 42).',
     },
     '窄路會車誰先讓': {
        't': 'Who gives way on a narrow road',
        'jp': 'You often hear "uphill has priority", because a car stopped on an uphill slope has a harder time starting again. '
              "That's how driving schools and driving etiquette teach it; it isn't in the law.",
        'verified': 'We searched the full text of the Road Traffic Act and its Enforcement Order for <span lang="ja">坂</span> '
                    '(saka, slope). Only three places concern slopes: where overtaking is banned (Article 30), where you must go '
                    'slowly (Article 42) and where stopping is banned (Article 44). There is no uphill-priority rule.',
        'note': 'The general practice is that whoever has room to pull over gives way. If you really do meet head-on, the only rule '
                'that helps is the general duty to drive safely (<span lang="ja">安全運転義務</span>, anzen unten gimu).',
     },
     '被讓之後打雙黃燈道謝': {
        't': 'Flashing the hazard lights as a thank-you',
        'jp': 'In Japan this is called <span lang="ja">サンキューハザード</span> ("thank-you hazards"). It is very common, but the '
              'law has no such use. The law does give hazard lights a stated use: you must turn them on when stopped at night on a '
              'road 5.5 m wide or more.',
        'art_en': 'Road Traffic Act Enforcement Order, Article 18, paragraph 2',
        'note': "Nothing happens if you don't, but not reacting when someone lets you through can look a little odd locally.",
     },
     '過完馬路對你點頭': {
        't': 'Pedestrians nodding after they cross',
        'jp': "Pedestrians often turn and nod once they've crossed. That's pure politeness; no law asks for it. But stopping for "
              'pedestrians is itself a duty, not a courtesy.',
        'note': 'Stopping is a legal duty: not stopping when a pedestrian is about to use a crossing is '
                '<span lang="ja">横断歩行者等妨害等</span> (ōdan hokōsha tō bōgai tō: obstructing pedestrians at a crossing; Road '
                'Traffic Act, Article 38). The fine for a standard car is ¥9,000: together with not keeping a safe distance on expressways, the heaviest on this page.',
     },
    }
    # before：以 page 對應；None 是刻意不放（駕照譯本講台灣駕照）
    _EDH_BEFORE = {
     '/japan-driving-licence/': None,
     '/japan-rentacar-noc/': ('The NOC is separate from the damage waiver',
                              'Even with the collision damage waiver you may still have to pay a non-operation charge (NOC) of '
                              '¥20,000 to ¥50,000, and it can apply without any crash.'),
    }
    _EDH_UNV = {
     '各都道府縣自己的規定': ('Prefectural rules',
        "Some speed limits and restrictions on particular roads are set by each prefecture's public safety commission. The national "
        "law texts don't cover individual roads; follow the signs on the spot."),
     '違反點數': ('Penalty points',
        'This page lists fines only. Points mean something different for short-term visitors and depend on the type of licence, so '
        "they aren't included."),
    }

    _edh_src = {k: v for k, v in DH.items() if k not in ('checked', '_說明')}
    _edh_h = hashlib.sha1(json.dumps([_edh_src, dh_faq], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _edh_h != _EDH_OF:
        _en_todo.append(f'開車習慣：driving-habits.json 或中文 FAQ 改過（新雜湊 {_edh_h}），對照英文更新後改 _EDH_OF')

    _edh_items = []
    for x in DH['items']:
        e = _EDH_ITEM.get(x['t'])
        if not e:
            _en_todo.append(f'開車習慣：項目「{x["t"]}」沒有英文')
            continue
        if x.get('nums') and any(a not in e.get('nums', {}) for a, b in x['nums']):
            _en_todo.append(f'開車習慣：「{x["t"]}」的表格沒有英文')
            continue
        _edh_items.append((x, e))
    _edh_law = [(x, e) for x, e in _edh_items if x['kind'] == 'law']
    _edh_cus = [(x, e) for x, e in _edh_items if x['kind'] == 'custom']

    def _edh_card(x, e):
        h = (f'<div class="thc"><div class="thh"><b>{html.escape(e["t"])}</b>'
             + (f'<span class="tpcat">¥{x["fine"]:,}</span>' if x.get('fine') else '')
             + '</div>')
        h += f'<p class="thf">{e["jp"]}</p>'
        if x.get('nums'):
            h += ('<div class="tw narrow"><table><tr><th>Action</th><th>Signal this early</th></tr>'
                  + ''.join(f'<tr><td class="nm">{html.escape(e["nums"][a][0])}</td>'
                            f'<td class="nm"><b>{html.escape(e["nums"][a][1])}</b></td></tr>'
                            for a, b in x['nums']) + '</table></div>')
        if x.get('quote'):
            h += (f'<blockquote class="q"><span lang="ja">{html.escape(x["quote"])}</span>'
                  f'<span class="qz">{html.escape(e["quote"])}</span>'
                  f'<cite>{html.escape(e["art_en"])} (<span lang="ja">{html.escape(x["art"].replace("條", "条"))}</span>)</cite></blockquote>')
        if x.get('verified'):
            h += f'<p class="thq"><b>What we checked</b>: {e["verified"]}</p>'
        if x.get('fine'):
            h += (f'<p class="thl">Violation: <b><span lang="ja">{html.escape(x["fine_name"])}</span></b> '
                  f'({html.escape(e["fine_en"])}). Fine for a standard car (hansokukin): <b>¥{x["fine"]:,}</b>')
            if x.get('fine2'):
                h += (f'; on expressways it is <span lang="ja">{html.escape(x["fine2_name"])}</span> '
                      f'({html.escape(e["fine2_en"])}), <b>¥{x["fine2"]:,}</b>')
            h += '.</p>'
        elif x.get('art') and not x.get('quote'):
            h += f'<p class="thl">Basis: {html.escape(e["art_en"])} (<span lang="ja">{html.escape(x["art"].replace("條", "条"))}</span>)</p>'
        if x.get('note') and e.get('note'):
            h += f'<p class="disc">{e["note"]}</p>'
        return h + '</div>'

    _edh_rev = (re.search(r'\d{4}-\d{2}-\d{2}', DH['law'].get('rev', '')) or [''])[0]
    _edh_fine = {x['t']: x.get('fine') for x in DH['items']}
    _edh_horn = _edh_fine.get('喇叭不是想按就能按')
    _edh_six = [_edh_fine.get(t) for t in ('方向燈要提前多久打', '車距要留多少', '超車道不能一直開')]
    if _edh_horn and len(set(_edh_six)) == 1 and _edh_six[0]:
        _edh_tsub = (f'The first group is what gets you a ticket. Misusing the horn is ¥{_edh_horn:,}; not signalling early '
                     f'enough, following too closely or staying in the overtaking lane are ¥{_edh_six[0]:,} each.')
    else:
        _edh_tsub = 'The first group is what gets you a ticket; the fine for each is on its card.'

    _edh_noc_en = os.path.exists('en_pages/japan-rentacar-noc.py') and EN_PAGES.get('/japan-rentacar-noc/')
    _edh_before = []
    for b in DH['before']:
        if b['page'] not in _EDH_BEFORE:
            _en_todo.append(f'開車習慣：上路之前「{b["t"]}」沒有英文')
            continue
        t = _EDH_BEFORE[b['page']]
        if t is None:
            continue
        en_u = EN_PAGES.get(b['page']) if (b['page'] != '/japan-rentacar-noc/' or _edh_noc_en) else None
        if en_u:
            _edh_before.append(f'<a class="ct" href="{U(en_u)}"><b>{html.escape(t[0])}</b><s>{html.escape(t[1])}</s></a>')
        else:
            _edh_before.append(f'<div class="ct"><b>{html.escape(t[0])}</b><s>{html.escape(t[1])}</s></div>')
    _edh_before_h2 = ('One more thing before you drive' if len(_edh_before) == 1
                      else f'{len(_edh_before)} more things before you drive')

    _edh_unv = []
    for u in DH['unverified']:
        t = _EDH_UNV.get(u['what'])
        if not t:
            _en_todo.append(f'開車習慣：查不到的部分「{u["what"]}」沒有英文')
            continue
        _edh_unv.append(f'<li><b>{html.escape(t[0])}</b>: {html.escape(t[1])}</li>')

    _edh_see = []
    if _edh_noc_en:
        _edh_see.append(f'<a class="ct" href="{U(_edh_noc_en)}"><b>🚗 Rental car NOC</b>'
                        '<s>Not always waived even with the damage waiver</s></a>')
    if EN_PAGES.get('/japan-airport-last-train/'):
        _edh_see.append(f'<a class="ct" href="{U(EN_PAGES["/japan-airport-last-train/"])}"><b>🚉 Last trains from the airport</b>'
                        "<s>If you're not driving, when to reach the station</s></a>")

    _edh_faq = [
        ('Can tourists be fined for these?',
         "Yes. A hansokukin is an administrative fine paid on the spot or afterwards, whoever issued your licence. For a rental "
         'car, the rental company receives the notice and then contacts you; some companies also charge a handling fee on top.'),
        ("Why is the fine different from what I found elsewhere?",
         'Fines depend on the vehicle class; this page gives the amounts for a standard car. Large vehicles pay more, motorcycles and '
         f'mopeds less. The full scale is in Appended Table 6 of the {_EDH_ORDER}.'),
        ("What happens if I don't follow the customs?",
         "Nothing. They have no article and no fine. They're here because not knowing them can make you look out of place, or make "
         'you think another driver is trying to tell you something.'),
    ]
    _edh_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _edh_faq]}, ensure_ascii=False)

    write('en/japan-driving-habits/index.html',
      en_head(f'Driving in Japan: {len(_edh_law)} Road Rules With Fines and {len(_edh_cus)} Habits That Aren\'t Law',
              f'{len(_edh_items)} things that surprise drivers in Japan, each checked against the Road Traffic Act: {len(_edh_law)} are '
              f'law, with the fine for each, and {len(_edh_cus)} are just custom. Covers the horn, how early to signal, following '
              'distance, the overtaking lane, headlights and tunnels.',
              '/japan-driving-habits/', _EDH_CSS + '<script type="application/ld+json">' + _edh_ld + '</script>')
      + en_topnav('/japan-driving-habits/')
      + '<h1>Driving in Japan: which rules are law and which are just habits</h1>'
      + '<div class="today">'
        f'<div class="tday">Law texts checked on {DH["checked"]}</div>'
        f'<div class="tans">{len(_edh_law)} rules with fines, {len(_edh_cus)} without</div>'
        f'<div class="tsub">{_edh_tsub}</div></div>'
      + f'<h2>{len(_edh_law)} rules with an article and a fine</h2>'
      + '<p class="lede">Amounts are the fines (hansokukin, <span lang="ja">反則金</span>) for a standard car. Each rule comes with '
        'the Japanese text and its article number; links to the full law texts are further down if you want to check them yourself.</p>'
      + ''.join(_edh_card(x, e) for x, e in _edh_law)
      + f'<h2>{len(_edh_cus)} habits that are just custom</h2>'
      + "<p class=\"lede\">These are common in Japan but aren't in the law. You won't be fined for skipping them, but knowing them "
        "helps you understand what other drivers mean.</p>"
      + ''.join(_edh_card(x, e) for x, e in _edh_cus)
      + (f'<h2>{_edh_before_h2}</h2><div class="cities">' + ''.join(_edh_before) + '</div>' if _edh_before else '')
      + "<h2>What this page doesn't cover</h2>"
      + '<ul class="lede">' + ''.join(_edh_unv) + '</ul>'
      + '<h2>The law texts</h2>'
      + '<div class="cities">'
        f'<a class="ct" href="{DH["law"]["url"]}" rel="nofollow noopener" target="_blank" hreflang="ja">'
        f'<b>{_EDH_LAW} (<span lang="ja">{html.escape(DH["law"]["name"])}</span>) →</b>'
        '<s>Act No. 105 of 1960 · e-Gov law search (in Japanese)</s></a>'
        f'<a class="ct" href="{DH["order"]["url"]}" rel="nofollow noopener" target="_blank" hreflang="ja">'
        f'<b>{_EDH_ORDER} (<span lang="ja">{html.escape(DH["order"]["name"])}</span>) →</b>'
        '<s>Cabinet Order No. 270 of 1960 · includes Appended Table 6 with the fines (in Japanese)</s></a></div>'
      + faq_visible(_edh_faq, 'FAQ')
      + ('<h2>See also</h2><div class="cities">' + ''.join(_edh_see) + '</div>' if _edh_see else '')
      + f'<p class="disc">This page quotes the original text of Japan\'s {_EDH_LAW} and {_EDH_ORDER}, as in force from {_edh_rev} '
        f'on e-Gov, checked on {DH["checked"]}. Amounts are the fines for a standard car, per Appended Table 6 of the Enforcement '
        'Order; large vehicles and motorcycles differ. Laws change, and individual roads have their own public safety commission '
        'rules; follow the signs on the spot.</p>'
      + en_foot())
    pages.append(('/en/japan-driving-habits/', 0.6))
