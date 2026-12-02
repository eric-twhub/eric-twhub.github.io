# page-en: /en/japan-ic-cards-and-payments/ | Suica, PASMO, ICOCA and tapping your card: paying for trains in Japan | Trains and getting around
# 只有英文、沒有中文版的頁：交通 IC 卡（Welcome Suica、TOURIST PASMO、ICOCA…）、手機錢包、信用卡感應乘車、現金與 ATM。
# 資料全在 en_pages/data/ic-cards.json（英文寫好、每項附官方出處），不讀 gen.py 的中文資料，所以沒有中文雜湊可比。
# 規則常變（2025～2026 停售、復售、新卡、感應乘車擴大），json 的 checked 超過 90 天建置會印「英文版待更新」，要整份重查。
# 沒有中文版：不能用 en_head（要 EN_PAGES 的中文網址），自己用 head() 組，canonical 是英文網址、不加 hreflang 與中英切換鈕。
# 英文頁不放 Klook／Drive（write() 自動拿掉 Drive），這頁也沒有 KKday 商品（kk_en_titles 裡沒有相關的）。
if os.path.exists('en_pages/data/ic-cards.json'):
    _eic_url = '/en/japan-ic-cards-and-payments/'
    _eic = json.load(open('en_pages/data/ic-cards.json', encoding='utf-8'))
    _eic_E = html.escape
    _eic_chk = _eic['checked']
    _eic_age = (datetime.date.fromisoformat(TODAY) - datetime.date.fromisoformat(_eic_chk)).days
    if _eic_age > 90:
        _en_todo.append(f'交通卡與付款（英文獨有頁）：en_pages/data/ic-cards.json 查證於 {_eic_chk}，已 {_eic_age} 天，請整份重查官方頁後改 checked')
    _eic_chk_txt = datetime.date.fromisoformat(_eic_chk).strftime('%-d %B %Y')

    def _eic_lk(s):
        lab, url, note = s
        return (f'<a href="{_eic_E(url)}" target="_blank" rel="nofollow noopener">{_eic_E(lab)}</a>'
                + (f' ({_eic_E(note)})' if note else ''))

    def _eic_srcs(xs):
        return '<div class="xw">' + ' · '.join(_eic_lk(s) for s in xs) + '</div>' if xs else ''

    def _eic_list(items):
        return ('<ul class="xl">' + ''.join(
            f'<li><div class="xh"><span class="xn">{_eic_E(x["title"])}</span></div>'
            f'<div class="xt">{_eic_E(x["text"])}</div>{_eic_srcs(x.get("src", []))}</li>' for x in items) + '</ul>')

    # 比較表：卡片 / 誰能買 / 哪裡買 / 押金 / 退款 / 手機 / 效期。七欄，TBL_JS 在塞不下時自動攤成卡片
    _eic_cols = [('who', 'Who can get it'), ('where', 'Where to buy'), ('deposit', 'Deposit'),
                 ('refund', 'Refund'), ('phone', 'On a phone'), ('valid', 'Valid for')]
    _eic_tbl = ('<div class="tw"><table class="ac"><thead><tr><th>Card</th>'
                + ''.join(f'<th>{_eic_E(h)}</th>' for _, h in _eic_cols) + '</tr></thead><tbody>'
                + ''.join(f'<tr><td><b>{_eic_E(c["name"])}</b><br><small>{_eic_E(c["issuer"])}</small></td>'
                          + ''.join(f'<td>{_eic_E(c[k])}</td>' for k, _ in _eic_cols) + '</tr>' for c in _eic['cards'])
                + '</tbody></table></div>')

    def _eic_card_notes(c):
        lis = ''.join(f'<li>{_eic_E(n)}</li>' for n in c.get('notes', []))
        return (f'<li><div class="xh"><span class="xn">{_eic_E(c["name"])}</span></div>'
                f'<div class="xt"><ul>{lis}</ul></div>{_eic_srcs(c["src"])}</li>')

    # 感應乘車：依地區分表
    _eic_areas = list(dict.fromkeys(o['area'] for o in _eic['tap_ops']))

    def _eic_tap_tbl(area):
        rows = [o for o in _eic['tap_ops'] if o['area'] == area]
        return ('<h3>' + _eic_E(area) + '</h3><div class="tw"><table class="ac"><thead><tr><th>Railway</th><th>Where it works</th>'
                '<th>Card brands the railway lists</th><th>Notes</th></tr></thead><tbody>'
                + ''.join(f'<tr><td><b>{_eic_E(o["name"])}</b></td><td>{_eic_E(o["where"])}</td>'
                          f'<td>{_eic_E(o["brands"]) or "None listed"}</td>'
                          f'<td>{_eic_E(o["notes"])}{"<br>" if o["notes"] else ""}<small>Source: '
                          + ' · '.join(_eic_lk(s) for s in o['src']) + '</small></td></tr>' for o in rows)
                + '</tbody></table></div>')

    # 出處總表：全部去重
    _eic_all_src = []
    for _c in _eic['cards']:
        _eic_all_src += _c['src']
    for _sec in ('phone', 'tap_rules', 'cash'):
        for _x in _eic[_sec]:
            _eic_all_src += _x.get('src', [])
    for _o in _eic['tap_ops']:
        _eic_all_src += _o['src']
    _eic_all_src += _eic['tap_more']['src']
    _eic_seen = {}
    for _s in _eic_all_src:
        _eic_seen.setdefault(_s[1], _s)

    _eic_faq = [tuple(x) for x in _eic['faq']]
    _eic_ld = ('<script type="application/ld+json">'
               + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                             'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                            for q, a in _eic_faq]}, ensure_ascii=False)
               + '</script>')
    _eic_mon = datetime.date.fromisoformat(_eic_chk).strftime('%B %Y')

    write(_eic_url.lstrip('/') + 'index.html',
      head(f'Welcome Suica, PASMO, ICOCA, Apple Wallet or Tap Your Card: Paying for Trains in Japan ({_eic_mon})',
           'Welcome Suica vs Suica vs TOURIST PASMO vs ICOCA (deposit, refund, where to buy), adding them to iPhone, why Android phones '
           'from abroad usually can\'t, which railways let you tap a Visa, Mastercard, JCB or Amex card, and cash, ATMs and PayPay. '
           'From official sources only.',
           _eic_url.lstrip('/'), '<style>.rem b::before{content:"Note"}.xt ul{margin:.2rem 0 0 1.1rem;padding:0}</style>' + _eic_ld)
      .replace('<html lang="zh-Hant">', '<html lang="en">', 1)
      + en_topnav(_eic_url)
      + '<h1>Suica, PASMO, ICOCA and tapping your card: paying for trains in Japan</h1>'
      + '<p class="lede">How to pay for trains, buses and shops in Japan as a visitor: the IC cards you can buy, putting them on your phone, '
        'paying by tapping a contactless bank card at the gate, and when you still need cash. Everything here comes from the railways\', '
        f'card companies\' and Apple\'s and Google\'s own pages, checked on {_eic_chk_txt}. Rules changed a lot in 2025 and 2026, '
        'so where a page gives a date, so do we.</p>'
      + f'<p class="note">Checked on {_eic_chk_txt}.</p>'
      + '<div class="today"><div class="tday">The short version</div><div class="tans">Get an IC card; tap your bank card where it\'s accepted</div>'
        '<div class="tsub">An IC card works on JR and on other lines that take IC cards; a contactless bank card works on many subways and private railways, but not on JR East.</div></div>'
      + '<div class="tldr"><ul>'
        '<li><b>Plastic card, no deposit:</b> Welcome Suica or TOURIST PASMO, both 28 days and not refundable, sold at Narita and Haneda.</li>'
        '<li><b>Plastic card, longer trips:</b> regular Suica, PASMO or ICOCA, with a ¥500 deposit you get back.</li>'
        '<li><b>iPhone:</b> Suica, PASMO and ICOCA go into Apple Wallet; Welcome Suica Mobile is JR East\'s iPhone app for visitors.</li>'
        '<li><b>Android from home:</b> generally can\'t hold these cards; use plastic or tap your bank card.</li>'
        '<li><b>Cash:</b> plastic IC cards top up with cash only.</li>'
        '</ul></div>'
      + '<h2>Which IC card should you get?</h2>'
      + '<p>An IC card is a stored-value card you tap at the gate; the fare comes off the balance. You can also pay with it in many shops. '
        'Suica, PASMO and ICOCA work on each other\'s trains, buses and shops, but you can\'t ride from one IC area into another in one trip, '
        'and limited expresses, Shinkansen and Green Cars need a separate ticket.</p>'
      + _eic_tbl
      + '<h3>More on each card</h3><ul class="xl">' + ''.join(_eic_card_notes(c) for c in _eic['cards'] if c.get('notes')) + '</ul>'
      + '<h2>Suica, PASMO or ICOCA on your phone</h2>' + _eic_list(_eic['phone'])
      + '<h2>Tapping a Visa, Mastercard, JCB or Amex card at the gate</h2>'
      + '<p>Many railways now let you walk through the gate by tapping a contactless credit, debit or prepaid card, or a phone or watch '
        'with one in it. This is separate from IC cards and uses a dedicated reader on the gate. The rules below are Tokyo Metro\'s; '
        'other railways have similar ones.</p>'
      + _eic_list(_eic['tap_rules'])
      + ''.join(_eic_tap_tbl(a) for a in _eic_areas)
      + f'<p>{_eic_E(_eic["tap_more"]["text"])}</p>{_eic_srcs(_eic["tap_more"]["src"])}'
      + '<h2>Cash, ATMs and other ways to pay</h2>' + _eic_list(_eic['cash'])
      + "<h2>What we couldn't confirm</h2><ul class=\"pick\">"
      + ''.join(f'<li>{_eic_E(x)}</li>' for x in _eic['unconfirmed']) + '</ul>'
      + "<p>Official pages we couldn't read:</p><ul class=\"pick\">"
      + ''.join(f'<li>{_eic_lk((l, u, r))}</li>' for l, u, r in _eic['unreadable']) + '</ul>'
      + faq_visible(_eic_faq, 'FAQ')
      + f'<h2>Sources</h2><p>All checked on {_eic_chk_txt}.</p><ul class="pick">'
      + ''.join(f'<li>{_eic_lk(s)}<br><small>{_eic_E(s[1])}</small></li>' for s in _eic_seen.values()) + '</ul>'
      + f'<p class="disc">Fares, rules and fees are as given by each official source, checked on {_eic_chk_txt}. Railways and card companies '
        'change these often; if a page here disagrees with the official one, go by the official one. This site has no link with any of them.</p>'
      + en_foot())
    pages.append((_eic_url, 0.6))
