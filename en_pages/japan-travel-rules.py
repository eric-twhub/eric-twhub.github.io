# page: /japan-travel-rules/ | Departure tax and accommodation tax: the new rules, with a calculator | Before you go: taxes and rules
# 去日本的新制度英文版。資料同 japan-rules.json（中文區段的 JR），稅率、級距、日期一律從 json 讀；英文說明放在這個檔。
# _EJR_OF 是翻譯當時 japan-rules.json（不含 checked、refund_fee）的雜湊：中文改了建置會印「英文版待更新」，
# 對照改完英文後把 _EJR_OF 換成建置印出的新雜湊。住宿稅各城市另有逐列雜湊，那一列改過、英文還沒跟上時先不放說明文字。
# 英文頁拿掉的：台幣換算（計算機與出境稅漲幅）、「本站含稅票價」、社群貼文起因、中文圖卡、
# 肉製品「日本帶回台灣」整段（台灣法規、防檢署、台灣的豬瘟公告迷思）、肉鬆那一列、和牛入境台灣那一條待查。
# 東京現行／2027 新制、沖繩的「已實施／尚未實施」依建置當天日期自動切換（中文頁 gen.py 的 _jr_cities 用同一套規則）。
if 'JR' in globals():
    _EJR_OF = '83c7527c'
    _ejr_src = {k: v for k, v in JR.items() if k not in ('checked', 'refund_fee')}
    _ejr_h = hashlib.sha1(json.dumps(_ejr_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ejr_h != _EJR_OF:
        _en_todo.append(f'去日本的新制度：japan-rules.json 改過（新雜湊 {_ejr_h}），對照 en_pages/japan-travel-rules.py 更新英文後改 _EJR_OF')

    def _ejr_ch(x):
        return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]

    _ejr_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()

    def _ejr_dt(s):
        return datetime.date.fromisoformat(s)

    def _ejr_d(d):
        if isinstance(d, str):
            d = _ejr_dt(d)
        return f'{d.day} {d.strftime("%B %Y")}'

    def _ejr_a(u, t, lang='ja'):
        note = {'ja': ' (in Japanese)', 'zh': ' (in Chinese)', 'en': ''}[lang]
        return (f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">'
                f'{html.escape(t)}</a>{note}')

    # ---------- 出境稅 ----------
    _ejr_dt_j = JR['departure_tax']
    _ejr_dt_from = _ejr_dt(_ejr_dt_j['from'])
    _ejr_dt_cut = _ejr_dt_from - datetime.timedelta(days=1)
    _ejr_dt_on = _ejr_today >= _ejr_dt_from
    _ejr_old, _ejr_new = _ejr_dt_j['old'], _ejr_dt_j['new']

    # ---------- 住宿稅 ----------
    # key → (翻譯當時那一列的雜湊, 英文地名, 適用設施, 說明, 出處名稱, 出處語言)
    _EJR_CITY = {
     'tokyo': ('e5fcfa2e', 'Tokyo', 'Ryokan and hotels',
               "Under the current system, simple lodgings (kan'i shukusho, 簡易宿所, such as hostels) and private rentals (minpaku, 民泊) are not taxed.",
               'Tokyo Metropolitan Government: approval and start date of the accommodation tax', 'ja'),
     'tokyo2027': ('dbf5b77d', 'Tokyo', 'Ryokan and hotels, plus simple lodgings (such as hostels) and private rentals (minpaku)',
               'This system swaps the flat amounts for a 3% rate and raises the exemption threshold from under ¥10,000 to under ¥13,000, '
               'for stays from 1 April 2027.',
               'Tokyo Metropolitan Government: approval and start date of the accommodation tax', 'ja'),
     'osaka': ('a2b4e249', 'Osaka Prefecture', 'Lodging facilities in the prefecture',
               'The exemption threshold dropped from under ¥7,000 to under ¥5,000, and every bracket went up. '
               'Cheap places that used to be exempt may now be taxed.',
               'Osaka Prefecture: the accommodation tax has changed', 'ja'),
     'kyoto': ('f2967d2b', 'Kyoto City', 'Lodging facilities in the city',
               'There is no exemption threshold: even the cheapest stay is taxed. The top bracket is ¥10,000 a night.',
               "Kyoto City: accommodation tax leaflet (PDF)", 'zh'),
     'okinawa': ('2c14d364', 'Okinawa Prefecture',
               'Ryokan, hotels, simple lodgings, special-zone minpaku and minpaku in the prefecture',
               'A 2% rate, capped at ¥2,000 a night. The taxable amount is capped at ¥100,000 and rounded down to the nearest ¥1,000. '
               'Motobu, Onna, Chatan, Miyakojima, Ishigaki and Nago plan to levy a municipal tax as well, but the total is still 2% '
               '(0.8% for the prefecture, capped at ¥800, plus 1.2% for the municipality, capped at ¥1,200).',
               'Okinawa Prefecture: Okinawa accommodation tax', 'ja'),
    }
    _ejr_cities_all = JR['lodging_tax']['cities']

    def _ejr_successor(c):
        # tokyo → tokyo2027：同一個地方的下一套制度
        return next((x for x in _ejr_cities_all
                     if x['key'] != c['key'] and x['key'].startswith(c['key']) and x.get('from')), None)

    _ejr_cities = []   # (city dict, 英文名, 狀態, 適用, 說明或 None, 出處連結)
    for _c in _ejr_cities_all:
        _e = _EJR_CITY.get(_c['key'])
        if not _e:
            _en_todo.append(f'去日本的新制度：住宿稅「{_c["name"]}」沒有英文')
            continue
        _nx = _ejr_successor(_c)
        if _nx and _ejr_today >= _ejr_dt(_nx['from']):
            continue        # 新制已上路，舊制不再列
        _nm = _e[1]
        if _c.get('from') and _ejr_today < _ejr_dt(_c['from']):
            _nm += f' (from {_ejr_d(_c["from"])})'
            _st = f'Announced; starts {_ejr_d(_c["from"])}'
        elif _c.get('from'):
            _st = f'In force since {_ejr_d(_c["from"])}'
        elif _nx:
            _nm += f' (until {_ejr_d(_ejr_dt(_nx["from"]) - datetime.timedelta(days=1))})'
            _st = f'Current system, until {_ejr_d(_ejr_dt(_nx["from"]) - datetime.timedelta(days=1))}'
        else:
            _st = 'Current system'
        _ok = _ejr_ch(_c) == _e[0]
        if not _ok:
            _en_todo.append(f'去日本的新制度：住宿稅「{_c["name"]}」改過（新雜湊 {_ejr_ch(_c)}），對照 _EJR_CITY 更新英文')
        _ejr_cities.append((_c, _nm, _st, _e[2], _e[3] if _ok else None, _ejr_a(_c['src'], _e[4], _e[5])))

    def _ejr_tax(c, price):
        # 和中文頁 _JR_FN 的 tax() 同一套算法（下面 JS 也是）
        if c.get('exempt_below') and price < c['exempt_below']:
            return 0
        if c['mode'] == 'rate':
            base = price
            if c.get('base_cap'):
                base = min(base, c['base_cap'])
            if c.get('base_floor'):
                base = base // c['base_floor'] * c['base_floor']
            t = base * c['rate'] / 100
            if c.get('cap'):
                t = min(t, c['cap'])
            return int(t // 1)
        r = 0
        for lo, hi, amt in c['tiers']:
            if price >= lo and (hi is None or price < hi):
                r = amt
        return r

    def _ejr_how(c):
        if c['mode'] == 'rate':
            s = f'{c["rate"]:g}% of the room-only price'
            if c.get('cap'):
                s += f', capped at ¥{c["cap"]:,} a night'
            if c.get('base_floor'):
                s += f' (taxable amount rounded down to the nearest ¥{c["base_floor"]:,})'
            return html.escape(s)
        out = []
        for lo, hi, amt in c['tiers']:
            if hi is None:
                out.append(f'¥{lo:,} and up: <b>¥{amt:,}</b>')
            elif not lo:
                out.append(f'Under ¥{hi:,}: <b>¥{amt:,}</b>')
            else:
                out.append(f'¥{lo:,} to under ¥{hi:,}: <b>¥{amt:,}</b>')
        return '<br>'.join(out)

    def _ejr_ex(c):
        return ('None: every stay is taxed' if not c.get('exempt_below')
                else f'Exempt under ¥{c["exempt_below"]:,}')

    _ejr_tbl = ('<div class="tw"><table><tr><th>Area</th><th>Tax per person per night</th><th>Exemption</th><th>Applies to</th></tr>'
                + ''.join(f'<tr><td class="nm"><b>{html.escape(nm)}</b><br><small>{html.escape(st)}</small></td>'
                          f'<td>{_ejr_how(c)}</td><td class="nm">{html.escape(_ejr_ex(c))}</td>'
                          f'<td class="nm"><small>{html.escape(ap)}</small></td></tr>'
                          for c, nm, st, ap, nt, lk in _ejr_cities)
                + '</table></div>')

    _ejr_notes = ''.join(
        f'<details class="faq"><summary>{html.escape(nm)}</summary><div>'
        + (html.escape(nt) + ' ' if nt else '') + f'Source: {lk}</div></details>'
        for c, nm, st, ap, nt, lk in _ejr_cities)

    # 計算機：預設值和中文頁一樣（8,000 円、4 晚、2 人）；先用 Python 算好一份，沒有 JS 也看得到
    _EJR_P, _EJR_N, _EJR_K = 8000, 4, 2

    def _ejr_out(p, n, k):
        rows = ''
        for c, nm, st, ap, nt, lk in _ejr_cities:
            per = _ejr_tax(c, p)
            tot = per * n * k
            cls = ' class="win"' if per == 0 else ''
            cell = 'Exempt' if per == 0 else f'¥{per:,}'
            rows += (f'<tr><td class="nm"><b>{html.escape(nm)}</b></td>'
                     f'<td{cls}>{cell}</td><td><b>¥{tot:,}</b></td></tr>')
        return (f'<div class="tw"><table><tr><th>Area</th><th>Per person per night</th>'
                f'<th>{n} night{"s" if n != 1 else ""} × {k} {"people" if k != 1 else "person"}</th></tr>'
                + rows + '</table></div>')

    _ejr_jsdata = [{'name': nm, 'mode': c['mode'], 'rate': c.get('rate'), 'cap': c.get('cap'),
                    'base_floor': c.get('base_floor'), 'base_cap': c.get('base_cap'),
                    'exempt_below': c.get('exempt_below'), 'tiers': c.get('tiers')}
                   for c, nm, st, ap, nt, lk in _ejr_cities]
    _EJR_FN = r"""
(function(){
 var $=function(i){return document.getElementById(i)};
 function esc(s){return String(s).replace(/[&<>"]/g,function(m){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]})}
 function tax(c, price){
  if(c.exempt_below && price < c.exempt_below) return 0;
  if(c.mode==='rate'){
   var base=price;
   if(c.base_cap) base=Math.min(base, c.base_cap);
   if(c.base_floor) base=Math.floor(base/c.base_floor)*c.base_floor;
   var t=base*c.rate/100;
   if(c.cap) t=Math.min(t, c.cap);
   return Math.floor(t);
  }
  var r=0;
  c.tiers.forEach(function(t){
   if(price>=t[0] && (t[1]===null || price<t[1])) r=t[2];
  });
  return r;
 }
 function run(){
  var p=+$('ejrp').value||0, n=+$('ejrn').value||0, k=+$('ejrk').value||0;
  var out='<div class="tw"><table><tr><th>Area</th><th>Per person per night</th>'
        + '<th>' + n + ' night' + (n===1?'':'s') + ' × ' + k + ' ' + (k===1?'person':'people') + '</th></tr>';
  EJRC.forEach(function(c){
   var per=tax(c,p), tot=per*n*k;
   var cls = per===0 ? ' class="win"' : '';
   out += '<tr><td class="nm"><b>'+esc(c.name)+'</b></td>'
        + '<td'+cls+'>'+(per===0?'Exempt':'¥'+per.toLocaleString('en-US'))+'</td>'
        + '<td><b>¥'+tot.toLocaleString('en-US')+'</b></td></tr>';
  });
  out += '</table></div>';
  $('ejrout').innerHTML=out;
 }
 ['ejrp','ejrn','ejrk'].forEach(function(i){
   var e=$(i); if(e){e.addEventListener('input',run); e.addEventListener('change',run);}
 });
 run();
})();
"""
    _ejr_js = '<script>var EJRC=' + json.dumps(_ejr_jsdata, ensure_ascii=False) + ';' + _EJR_FN + '</script>'

    # 頁面上用到的各城市數字（文字題目裡要寫的，從資料讀，不寫死）
    _ejr_by = {c['key']: c for c in _ejr_cities_all}
    _ejr_t27 = _ejr_by.get('tokyo2027')
    _ejr_t27_on = bool(_ejr_t27) and _ejr_today >= _ejr_dt(_ejr_t27['from'])
    _ejr_kyo = _ejr_by.get('kyoto')
    _ejr_osa = _ejr_by.get('osaka')
    _ejr_oki = _ejr_by.get('okinawa')
    _ejr_pending = sorted((c['from'], _EJR_CITY[c['key']][1]) for c, nm, st, ap, nt, lk in _ejr_cities
                          if c.get('from') and _ejr_today < _ejr_dt(c['from']))

    # ---------- 行動電源 ----------
    _ejr_pb = JR['power_bank']
    _EJR_PB = {
     1: ('No power banks in checked baggage', None),
     2: ('160Wh at most; anything bigger is not allowed',
         'Wh = capacity (Ah) × voltage (V). If the label gives mAh, divide by 1,000 first.'),
     3: ('Protect each one against short circuits',
         'Tape over the terminals, or put each in a case or pouch, and keep them out of bags with other batteries or metal.'),
     4: ("Don't put them in the overhead bin",
         'Keep them somewhere you can reach, such as the seat pocket, so you can check on them at any time.'),
     5: ('Two at most', None),
     6: ("Don't charge a power bank on board", None),
     7: ("Don't charge other devices from a power bank on board", 'Use the aircraft\'s power outlets to charge your phone.'),
    }
    _ejr_pb_rows = ''
    _ejr_pb_pen = []
    for _r in _ejr_pb['rules']:
        _e = _EJR_PB.get(_r['n'])
        if not _e:
            _en_todo.append(f'去日本的新制度：行動電源第 {_r["n"]} 點沒有英文')
            continue
        if _r['penalty']:
            _ejr_pb_pen.append(str(_r['n']))
        _ejr_pb_rows += (f'<tr><td class="nm"><b>{_r["n"]}. {html.escape(_e[0])}</b>'
                         + (f'<br><small>{html.escape(_e[1])}</small>' if _e[1] else '')
                         + '</td><td class="' + ('lose"><b>May be penalized</b>' if _r['penalty'] else 'nm">Request')
                         + '</td></tr>')
    _ejr_pb_from = _ejr_dt(_ejr_pb['from'])

    # ---------- 肉製品（只留「帶進日本」這個方向） ----------
    _ejr_qr = JR.get('quarantine') or {}
    _ejr_qo = _ejr_qr.get('outbound') or {}
    _EJR_CERT = {
     '肉與內臟，不分生鮮、冷藏、冷凍或已加熱調理': 'Meat and offal, whether fresh, chilled, frozen or cooked',
     '蛋，含蛋殼': 'Eggs, including eggshells',
     '骨、牙（2027/1/1 起）、脂肪、血液、體液、皮、毛、羽、角、喙、蹄、爪、腱（皮包、羊毛衣這類成品除外）':
         'Bones, teeth (from 1 January 2027), fat, blood, body fluids, skin, hair, feathers, horns, beaks, hooves, claws and tendons '
         '(finished goods such as leather bags and wool sweaters are not covered)',
     '生乳、精液、受精卵、未受精卵、糞、尿': 'Raw milk, semen, fertilized and unfertilized eggs, feces and urine',
     '乳製品（旅客隨身或後送行李帶的除外）': 'Dairy products (except those in travellers\' carry-on or unaccompanied baggage)',
     '蜜蜂（含蟲體的，蜂蜜不算）': 'Honeybees (anything containing the insects; honey is not covered)',
     '以上述為原料的加工品': 'Processed products made from any of the above',
     '穀物的莖稈、飼料用乾草（部分地區）': 'Grain straw and hay for animal feed (from some regions)',
    }
    _ejr_cert = ''
    for _x in _ejr_qo.get('need_cert', []):
        if _x in _EJR_CERT:
            _ejr_cert += f'<li>{html.escape(_EJR_CERT[_x])}</li>'
        else:
            _en_todo.append(f'去日本的新制度：檢疫證明書品項「{_x}」沒有英文')
    # 伴手禮對照：只翻日本這一側的依據；肉鬆是台灣伴手禮，英文頁不放。
    # 中文表的第二欄是「帶進日本」的結論，英文直接沿用；說明裡「回台灣：」那半句（台灣那一側）英文不翻。
    _EJR_ITEM_SKIP = {'肉鬆'}
    _EJR_ITEM = {
     '肉乾、牛肉乾': ('Jerky, including beef jerky', '❌', "The official list names jerky."),
     '香腸、臘肉、火腿': ('Sausages, cured pork, ham', '❌', 'Also on the list, and vacuum packing makes no difference.'),
     '含肉餡月餅、肉包': ('Meat buns (nikuman) and pastries with meat filling', '❌', 'The official list names nikuman (肉まん).'),
     '泡麵附的肉包': ('Meat sachets in instant noodles', '⚠️',
                 "Dried toppings in cup noodles, or in bagged instant noodles you only add hot water to, are outside quarantine. "
                 "A separate meat sauce pouch has to meet the criteria for cans and retort pouches; if you're not sure, don't bring it."),
     '高溫滅菌罐頭': ('Heat-sterilized canned food', '⚠️',
                 "Outside quarantine if it meets the criteria (sealed, pressure-heat sterilized or shelf-stable for 12 months or more, "
                 "industrially made), but you need to be able to show that if asked. If you can't tell, ask the Animal Quarantine Service first."),
     '乳製品、起司': ('Dairy products, cheese', '✅',
                 "Not subject to quarantine in carry-on or unaccompanied baggage; over 10 kg or for business use, a certificate is recommended."),
    }
    _ejr_items = ''
    for _nm, _mk, _nt in _ejr_qr.get('tw_items', []):
        if _nm in _EJR_ITEM_SKIP:
            continue
        _e = _EJR_ITEM.get(_nm)
        if not _e:
            _en_todo.append(f'去日本的新制度：伴手禮「{_nm}」沒有英文')
            continue
        _cls = {'✅': 'win', '❌': 'lose'}.get(_e[1], 'nm')
        _ejr_items += (f'<tr><td class="nm"><b>{html.escape(_e[0])}</b></td><td class="{_cls}"><b>{_e[1]}</b></td>'
                       f'<td><small>{html.escape(_e[2])}</small></td></tr>')

    # ---------- 沒涵蓋的 ----------
    _EJR_UN = {
     '其他縣市的住宿稅': ('Accommodation tax elsewhere in Japan',
        'More municipalities have an accommodation tax than the four areas here. Hokkaido, Fukuoka, Kanazawa and others have their own systems, '
        "which this page hasn't checked."),
     '沖繩六個市町村各自的開徵時程': ("When Okinawa's six municipal taxes start",
        "The prefectural tax {} on 1 February 2027, but the prefecture's page doesn't say whether the municipal taxes in Motobu, Onna, Chatan, "
        "Miyakojima, Ishigaki and Nago start on the same day. Check each municipality's own notice."),
     '行動電源容量上限 2027 年會不會降到 100Wh': ('Whether the power bank limit drops to 100Wh in 2027',
        "Japan Airlines' notice says IATA rule changes may limit power banks to 100Wh from January 2027. Japan's Civil Aviation Bureau "
        "hasn't announced this, so this page follows the current 160Wh limit."),
     '東京 2027 新制對訂房網站代收的影響': ("How booking sites will collect Tokyo's 2027 tax",
        'Under the current system the tax is mostly collected by booking sites. How each platform will handle it once the new system covers '
        "minpaku and simple lodgings hasn't been announced."),
     '日本「指定檢疫物以外」的逐項認定標準': ("Japan's item-by-item criteria for what falls outside quarantine",
        "The law only says 'items clearly without risk of spreading pathogens'. This site hasn't found the official page saying which cans or retort "
        "pouches qualify, so there's no list here."),
    }
    _ejr_qo_ok = next((c['from'] for c in _ejr_cities_all if c['key'] == 'okinawa' and c.get('from')), '2027-02-01')
    _EJR_UN_SKIP = {'旅客攜帶日本牛肉製品入境台灣的實務認定'}
    _ejr_un = ''
    for _u in JR.get('unverified', []) + _ejr_qr.get('unverified', []):
        if _u['what'] in _EJR_UN_SKIP:
            continue
        _e = _EJR_UN.get(_u['what'])
        if not _e:
            _en_todo.append(f'去日本的新制度：待查「{_u["what"]}」沒有英文')
            continue
        _t = _e[1].replace('{}', 'started' if _ejr_today >= _ejr_dt(_ejr_qo_ok) else 'starts') if '{}' in _e[1] else _e[1]
        _ejr_un += f'<li><b>{html.escape(_e[0])}:</b> {html.escape(_t)}</li>'

    # ---------- FAQ ----------
    _ejr_faq = [
     (f'Has Japan\'s departure tax gone up to ¥{_ejr_new:,}?',
      (f'Yes. Since {_ejr_d(_ejr_dt_from)} it has been ¥{_ejr_new:,} per departure from Japan, up from ¥{_ejr_old:,}. ' if _ejr_dt_on else
       f'Yes, from {_ejr_d(_ejr_dt_from)} it will be ¥{_ejr_new:,} per departure from Japan, up from ¥{_ejr_old:,}. ')
      + f'There is a transitional rule: tickets issued by {_ejr_d(_ejr_dt_cut)} still pay ¥{_ejr_old:,}, even if you leave after that date. '
        'Children under 2 are exempt.'),
     ('How do you pay Japan\'s departure tax?',
      "You don't pay it separately. The Japan Tourism Agency says the airline or shipping company collects it, as a rule by adding it to the ticket price, "
      "so there's nothing to pay in cash at the airport."),
     ('Is the accommodation tax included in my booking?',
      "It depends on the booking site. Kyoto City's explanation says to pay at the property, and that if you've already paid the tax to a booking site "
      "or travel agency you don't pay it again there. Other areas work in a similar way, so check whether your booking breakdown lists it."),
     ('How is the accommodation tax calculated?',
      'Per person per night, on the room-only price: meals and consumption tax are not included. So for a plan with breakfast, take off the breakfast first '
      'and then look up the bracket.'
      + (f' Okinawa also rounds the taxable amount down to the nearest ¥{_ejr_oki["base_floor"]:,}: a room-only price of ¥8,500 counts as ¥8,000, '
         f'and {_ejr_oki["rate"]:g}% of that is ¥{_ejr_tax(_ejr_oki, 8500):,}.' if _ejr_oki and _ejr_oki.get('base_floor') else '')),
    ]
    if _ejr_kyo:
        _ejr_faq.append(('How much is the accommodation tax in Kyoto?',
          (f'Since {_ejr_d(_ejr_kyo["from"])}, ' if _ejr_kyo.get('from') and _ejr_today >= _ejr_dt(_ejr_kyo['from']) else '')
          + 'Kyoto City charges per person per night by room-only price: '
          + '; '.join((f'under ¥{hi:,}: ¥{amt:,}' if not lo else f'¥{lo:,} and up: ¥{amt:,}' if hi is None
                       else f'¥{lo:,} to under ¥{hi:,}: ¥{amt:,}') for lo, hi, amt in _ejr_kyo['tiers'])
          + '. There is no exemption threshold, so even the cheapest bed is taxed.'))
    if _ejr_t27:
        _ejr_faq.append(('When does Tokyo\'s new accommodation tax start?',
          (f'It started on {_ejr_d(_ejr_t27["from"])}' if _ejr_t27_on else f'It starts on {_ejr_d(_ejr_t27["from"])}')
          + f': {_ejr_t27["rate"]:g}% of the room-only price per person per night, with stays under ¥{_ejr_t27["exempt_below"]:,} exempt, '
            'and it also covers simple lodgings (such as hostels) and private rentals (minpaku).'
          + ('' if _ejr_t27_on else ' Until then Tokyo taxes only ryokan and hotels, at flat amounts per night.')))
    _ejr_faq += [
     ('Do hostels and private rentals (minpaku) pay accommodation tax?',
      'It depends on the area and the date. '
      + ((f"Tokyo's current system only taxes ryokan and hotels, not simple lodgings or minpaku; from {_ejr_d(_ejr_t27['from'])} they are included, "
          f"with the exemption threshold raised to under ¥{_ejr_t27['exempt_below']:,}, so a bed at a few thousand yen a night is still in effect exempt. ")
         if _ejr_t27 and not _ejr_t27_on else
         (f"Tokyo has included simple lodgings and minpaku since {_ejr_d(_ejr_t27['from'])}, but stays under ¥{_ejr_t27['exempt_below']:,} are exempt, "
          'so a bed at a few thousand yen a night is in effect exempt. ') if _ejr_t27 else '')
      + (f"Osaka's exemption threshold is under ¥{_ejr_osa['exempt_below']:,}. " if _ejr_osa else '')
      + (f"Kyoto has no threshold at all: even the cheapest stay pays from ¥{_ejr_kyo['tiers'][0][2]:,}." if _ejr_kyo else '')),
     ('Can I charge a power bank on the plane?',
      (f'Not since {_ejr_d(_ejr_pb_from)}, ' if _ejr_today >= _ejr_pb_from else f'Not from {_ejr_d(_ejr_pb_from)}, ')
      + "and it works both ways: you can't charge a power bank on board, and you can't use one to charge other devices. "
        "Use the aircraft's power outlets for your phone. Charging a power bank on board is one of the points the official notice says may be penalized "
        'under the Civil Aeronautics Act.'),
     ('Can I bring meat products into Japan?',
      "No, not without an export certificate from the exporting country's government. Japan's Animal Quarantine Service lists meat and offal "
      "(fresh, chilled, frozen or cooked) and products made from them, and names beef jerky, ham, sausages, bacon and meat buns. "
      'Its notice says this applies even to souvenirs and food for personal use, with no exemption for small amounts. '
      'Food bought in a shop comes without that certificate, so in practice you can\'t bring it.'),
     ('Is the fine for bringing meat into Japan ¥1 million?',
      "No: since the Act on Domestic Animal Infectious Diseases Control was amended on 1 July 2020, it's a fine of up to ¥3 million "
      '(up to ¥50 million for companies) or up to 3 years in prison. ¥1 million was the figure before the amendment. '
      "If you're caught at the airport, the quarantine counter records your passport details, and serious cases are reported to the police."),
     ('Can I use the numbers on this page for budgeting?',
      "For the accommodation tax, yes: each is a flat amount or rate set by ordinance, so the calculation is fixed. But this page only covers four areas, "
      "and more places in Japan have an accommodation tax. What you actually pay follows the latest notice where you're staying."),
    ]
    _ejr_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _ejr_faq]}, ensure_ascii=False)

    # ---------- 互連（只連已經有英文版的） ----------
    _EJR_REL = [
     ('/japan-tax-free-2026/', "🧾 Japan's new tax-free system", 'Pay in full, refund after you leave'),
     ('/tokyo/hostel/', '🛏️ Budget stays in Tokyo', 'Simple lodgings are taxed from 2027'),
     ('/japan-airport-last-train/', '🚉 Last trains from the airport', 'Can you still get into town after you land?'),
    ]
    _ejr_rel = ''.join(f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{html.escape(t)}</b><s>{html.escape(s)}</s></a>'
                       for z, t, s in _EJR_REL if EN_PAGES.get(z))

    _ejr_pending_txt = (('New systems have been announced for ' if len(_ejr_pending) > 1 else 'A new system has been announced for ')
                        + ' and '.join(f'{n} (from {_ejr_d(f)})' for f, n in _ejr_pending) + '.') if _ejr_pending else ''

    write('en/japan-travel-rules/index.html',
      en_head(f'Japan Departure Tax (¥{_ejr_new:,}) and Accommodation Tax Calculator: Tokyo, Osaka, Kyoto, Okinawa',
              f'Japan\'s departure tax (international tourist tax) is ¥{_ejr_new:,} from {_ejr_d(_ejr_dt_from)}, and it goes by the ticket issue date. '
              'Work out the accommodation tax in Tokyo, Osaka, Kyoto and Okinawa per person per night, plus the power bank rules on planes '
              'and the rules on bringing meat into Japan, all from official sources.',
              '/japan-travel-rules/', '<script type="application/ld+json">' + _ejr_ld + '</script>')
      + en_topnav('/japan-travel-rules/')
      + "<h1>Japan's departure tax, accommodation taxes and other new rules for visitors</h1>"
      + '<p class="lede">A few rule changes in Japan affect what a trip costs and what you can pack: the departure tax, the accommodation taxes '
        'in Tokyo, Osaka, Kyoto and Okinawa, power banks on planes, and meat products. '
        f'Everything here comes from the official documents, checked on {JR["checked"]}.</p>'
      + '<div class="today">'
        f'<div class="tday">From the official documents, checked on {JR["checked"]}</div>'
        + (f'<div class="tans">The departure tax <b>is now</b> ¥{_ejr_new:,}</div>'
           f'<div class="tsub">It went up from ¥{_ejr_old:,} on {_ejr_d(_ejr_dt_from)}. '
           if _ejr_dt_on else
           f'<div class="tans">The departure tax goes up to ¥{_ejr_new:,}</div>'
           f'<div class="tsub">It goes up from ¥{_ejr_old:,} on {_ejr_d(_ejr_dt_from)}. ')
        + "The airline collects it as part of the ticket price, so there's nothing extra to pay at the airport.</div>"
        '<div class="tbuf">The tax you may pay yourself is the <b>accommodation tax</b>. '
        'Tokyo, Osaka, Kyoto and Okinawa each work it out differently, with different thresholds and brackets. '
        + html.escape(_ejr_pending_txt) + ' Enter your room price below to compare.</div></div>'
      + '<h2>Departure tax: it goes by the ticket issue date, not the travel date</h2>'
      + "<p class=\"lede\">Japan's international tourist tax (kokusai kankō ryokyaku zei, 国際観光旅客税), often called the departure tax or exit tax, "
        'is charged every time anyone leaves Japan. The Japan Tourism Agency\'s leaflet says:</p>'
      + f'<blockquote class="q">Rate: ¥{_ejr_new:,} per departure from Japan (from {_ejr_d(_ejr_dt_from)}). '
        f'A transitional measure applies the rate before the increase (¥{_ejr_old:,}) when you leave on certain air tickets and the like issued by {_ejr_d(_ejr_dt_cut)}. '
        'Infants under 2 and some others are exempt.'
        f'<cite>{_ejr_a(_ejr_dt_j["src"], "Japan Tourism Agency: international tourist tax leaflet (PDF)")}</cite></blockquote>'
      + '<div class="tldr"><ul>'
        f'<li><b>The issue date is what counts.</b> A ticket issued by {_ejr_d(_ejr_dt_cut)} pays ¥{_ejr_old:,}, even if you fly after that.</li>'
        '<li><b>Children under 2 are exempt.</b> The official leaflet lists infants under 2 as not taxed.</li>'
        "<li><b>It's already in your ticket price.</b> As a rule, the shipping company or airline collects it by adding it to the ticket price, "
        "so you don't need cash for it.</li>"
        '</ul></div>'
      + (f'<p class="disc">The notice on the rate change is a separate document: '
         f'{_ejr_a(_ejr_dt_j["src2"], "Japan Tourism Agency: expanding the international tourist tax (PDF)")}.</p>'
         if _ejr_dt_j.get('src2') else '')
      + '<h2>Accommodation tax calculator</h2>'
      + '<p class="lede">Enter the <b>room-only price per person per night</b>: what you pay for the room after taking off breakfast and consumption tax. '
        'The tax is charged per person per night, not per room.</p>'
      + '<div class="calc"><div class="sf">'
        f'<label>Room-only price per person per night (yen)<input id="ejrp" type="number" min="0" step="500" value="{_EJR_P}"></label>'
        f'<label>Nights <input id="ejrn" type="number" min="1" max="30" value="{_EJR_N}"></label>'
        f'<label>People <input id="ejrk" type="number" min="1" max="8" value="{_EJR_K}"></label>'
        f'</div></div><div id="ejrout">{_ejr_out(_EJR_P, _EJR_N, _EJR_K)}</div>'
      + '<p class="disc">Usually the tax is collected at the property, but if your booking site has already collected it you don\'t pay twice; '
        'check whether your booking breakdown lists it.</p>'
      + '<h2>Accommodation tax rates by area</h2>'
      + ('<p class="lede">Tokyo has two rows because the same city has two systems: the date you stay decides which one applies.</p>'
         if sum(1 for c, *_ in _ejr_cities if c['key'].startswith('tokyo')) > 1 else '')
      + _ejr_tbl
      + '<h2>Details and sources for each area</h2>' + _ejr_notes
      + f'<h2>Power banks on planes: the rules from {_ejr_d(_ejr_pb_from)}</h2>'
      + '<p class="lede">The international standards set by ICAO were revised as an emergency measure: adopted on 27 March 2026 and applied the same day, '
        f'with Japan following from {_ejr_d(_ejr_pb_from)}. These are the seven points the Japanese Civil Aviation Bureau gives passengers; '
        f'breaking points {", ".join(_ejr_pb_pen[:-1])} or {_ejr_pb_pen[-1]} may be penalized under the Civil Aeronautics Act.</p>'
      + '<div class="tw narrow"><table><tr><th>Rule</th><th>Type</th></tr>' + _ejr_pb_rows + '</table></div>'
      + '<p class="disc">The other points are worded as requests. The notice also says airlines may set stricter rules, '
        "so follow your airline's instructions. Source: "
        f'{_ejr_a(_ejr_pb["src"], "MLIT Civil Aviation Bureau: new rules for carrying power banks on board (PDF)")}.</p>'
      + ((f'<h2>Bringing meat products into Japan</h2>'
          f'<p class="lede">Under the Act on Domestic Animal Infectious Diseases Control (家畜伝染病予防法), as amended on {_ejr_d(_ejr_qo["from"])}, '
          'the penalty is <b>a fine of up to ¥3 million (up to ¥50 million for companies) or up to 3 years in prison</b>. '
          'You may still see a ¥1 million fine quoted: that was the figure before the amendment. In 2025 the type of prison sentence was also renamed '
          '(from chōeki, 懲役, to kōkinkei, 拘禁刑).</p>'
          '<blockquote class="q">A fine of up to ¥3 million (up to ¥50 million for a corporation) or imprisonment of up to 3 years.'
          f'<cite>{_ejr_a(_ejr_qo["src"], "Animal Quarantine Service: meat products as souvenirs")}</cite></blockquote>'
          "<p class=\"lede\">These items need an inspection certificate from the exporting country's government. Without one, you can't bring them in:</p>"
          f'<ul class="lede">{_ejr_cert}</ul>'
          "<p class=\"disc\">The official notice says this applies even to souvenirs and food for personal use: there's no exemption for small amounts or "
          'personal use. If you\'re found with them at the airport, the quarantine counter records your passport and boarding pass details, '
          'so the check takes time. The items are destroyed, and serious cases are reported to the police.</p>'
          + ('<h3>Common items</h3><div class="tw"><table><tr><th>Item</th><th>Can you bring it?</th><th>Why</th></tr>'
             + _ejr_items + '</table></div>' if _ejr_items else '')
          + '<p class="disc">The Animal Quarantine Service publishes criteria for items that, because of how they are made, are not treated as '
            'quarantine items. Three matter for food souvenirs: cans, bottles and retort pouches that are sealed in an airtight container, '
            'pressure-heat sterilized to the core after sealing (F0 of 3 or more) and industrially made (with over 40% moisture or a water activity of 0.85 or more); '
            'similar industrially made products that contain liquid, are sealed in an airtight container and keep unopened at room temperature for 12 months or more; '
            'and the dried toppings in cup noodles and bagged instant foods you only add hot water to. If asked, you need to be able to show the item meets the criteria; '
            "if you can't tell from the packaging, ask the Animal Quarantine Service first. "
            + (f'{_ejr_a(_ejr_qo["exempt_src"], "Animal Quarantine Service: criteria for items outside quarantine")}.'
               if _ejr_qo.get('exempt_src') else '') + '</p>'
          + '<p class="disc">Dairy products in a traveller\'s carry-on or unaccompanied baggage are not subject to quarantine, so no certificate is needed. '
            'For dairy products for sale or business use, over 10 kg, or for animal feed, the official page says getting a certificate is recommended. '
            f'{_ejr_a(_ejr_qo["dairy_src"], "Animal Quarantine Service: dairy products")}.</p>')
         if _ejr_qo else '')
      + "<h2>What this page doesn't cover</h2>" + f'<ul class="lede">{_ejr_un}</ul>'
      + faq_visible(_ejr_faq, 'FAQ')
      + (f'<h2>Related guides</h2><div class="cities">{_ejr_rel}</div>' if _ejr_rel else '')
      + f'<p class="disc">This page sums up systems announced by the Japanese authorities, checked on {JR["checked"]}. Rules get revised and '
        'local governments may add or change taxes, so check the latest official notice before you go. This site is not a tax or legal adviser.</p>'
      + _ejr_js + en_foot())
    pages.append(('/en/japan-travel-rules/', 0.6))
