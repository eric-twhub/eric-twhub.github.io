# page: /nagoya/burlesque/ | Burlesque shows in Nagoya: NAGOYA de SHOW! and BARLESQUE NAGOYA compared | Shows and entertainment
# 名古屋栄兩家 burlesque 秀場的英文版。資料同 nagoya-shows.json，模組自己重讀：中文段落的 NG、_nd 這兩個全域名稱
# 後面被觀景台與夜生活段落重用，英文模組執行時已經不是秀場資料，不能拿來用。
# 防呆：每一段要翻譯的中文都記了翻譯當時的雜湊（_ENG_T 第一欄）。對不上就印「英文版待更新」附新雜湊，那一項先不放。
# 逐日場次（nds.cal）、價格、日期都直接讀 json 算；cal 每月重抓不影響英文。
# 不放：台幣換算、飛名古屋的機票、中文頁的「順便看看」（改成英文頁互連）；KKday 相似商品改連 kkday.com/en/。
if '_ng_faq' in globals() and os.path.exists('nagoya-shows.json'):
    # 全部包在函式裡：暫存變數不外流到 gen.py 的全域
    def _eng_main():
        _ENG = json.load(open('nagoya-shows.json', encoding='utf-8'))
        nd, bn = _ENG['nds'], _ENG['bn']
        e = html.escape
        WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
        todo = []

        def h8(x):
            return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]

        _ENG_T = {
         'nd_plan/ノーマル（一般席）': ('740f58b2', ('Normal (ノーマル), regular seat', 'A seat with a view of the whole stage; 1 drink + 10 PIRICA')),
         'nd_plan/前方列確定（保證前排）': ('532d8001', ('Front rows guaranteed (前方列確定)', 'A front-row seat in the regular area; 1 drink + 10 PIRICA')),
         'nd_plan/超ど迫力（最前排）': ('b9173b9d', ('Super do-hakuryoku (超ど迫力), very front row',
                                       'Guaranteed seat in the very front row; 1 drink + 10 PIRICA + a light stick. The official site marks it as the most popular')),
         'nd_vip': ('19b7b0ec', 'VIP sofa seats are ¥11,000 per person plus tax and last until the end of that show. Drinks and champagne are extra and paid '
                        'when you leave (cards accepted); extending costs ¥11,100 plus tax'),
         'nd_girls': ('a30adad0', "女子会プラン (girls' night plan), ¥3,000, women only. Seats are assigned on the day and are sometimes in the very front row; "
                          'not available on birthdays, anniversaries and similar days'),
         'nd_adv_rule': ('584aacd8', "The official 'advance booking' (事前予約) price needs booking at least 1 week before your visit. Prices include tax "
                             '(except VIP sofa seats), and every plan includes 1 drink'),
         'nd_group': ('ab83efa7', 'The booking page also has group plans for 5 or more'),
         'nd_cancel_extra': ('747bade9', "No refunds after paying by card, or if you don't show up; call to change the number of people"),
         'nd_home_times': ('82b2ce69', 'The official homepage says two shows Monday to Thursday at 20:00 and 22:00, three shows on Fridays and Saturdays '
                               'at 19:00, 21:00 and 23:00, and closed on Sundays'),
         'nd_cal_note': ('487e149c', 'The shows open on the booking page differ from the homepage: weeknights also have a 3rd show at 24:00, some Sundays and '
                             'Mondays are open, and some Mondays are closed. This page follows the booking page.'),
         'nd_addr': ('63cfb2d2', 'Minex88 Building 8F, 3-18-12 Nishiki, Naka-ku, Nagoya'),
         'nd_access': ('1da9c0f3', '5 min walk from Sakae Station'),
         'bn_price_note': ('1ae2c99f', "Prices include consumption tax, plus a 20% service charge. When it's full you may have to share a table. "
                               'JCB and Diners are not accepted'),
         'bn_station': ('be1fee33', '1 min walk from Exit 4 of Hisaya-odori Station, or 5 min from Exit 1 of Sakae Station'),
         'bn_addr': ('a03c97ae', 'K2 Building 1F, 3-4-26 Nishiki, Naka-ku, Nagoya'),
         'nd_show/表演類型': ('e37b9105', ('What kind of show',
            'The official site describes a live show by burlesque dancers, pole dancers, singers and other performers that you watch over a drink; '
            'the recruiting page is looking for pole dancers, female singers, aerial performers and burlesque dancers')),
         'nd_show/一晚三場': ('71d212e0', ('Three shows a night',
            'Weeknights at 20:00, 22:00 and 24:00; Fridays, Saturdays and some event days at 19:00, 21:00 and 23:00, with doors 30 minutes earlier. '
            "The official site doesn't say how long a show lasts or how many parts it has")),
         'nd_show/表演者': ('1820b19a', ('Performers', 'The official site lists 20')),
         'nd_show/觀眾可以做什麼': ('11228447', ('What the audience can do',
            "Every plan includes '10 PIRICA'. The official site doesn't explain what PIRICA is, but the recruiting page mentions that the venue has "
            'its own tipping system. The very-front-row plan comes with a light stick, and the birthday surprise (¥2,000 extra) gets you a souvenir '
            'photo on stage')),
         'nd_show/拍照': ('d40a541d', ('Photos', 'The official Q&A says photos are basically fine, but a few numbers are no-photo')),
         'nd_show/適合誰': ('d570ad6c', ("Who it's for",
            "The Q&A says plenty of customers are women, and there is a 女子会プラン (girls' night plan). There's no dress code. The official site and "
            'booking page are also in Traditional Chinese, and you can get in touch on WhatsApp')),
         'bn_show/表演類型': ('8c03b30f', ('What kind of show',
            "The official site says it's not just for watching: men and women can party together. There's an aerial cube act (エアリアルキューブ) "
            'performed overhead, which the site says you can only see here in Japan, plus male dancers and a live band on drums, guitar and bass. '
            'The recruiting page lists pole, K-POP, jazz, idol, GOGO and sexy dance styles')),
         'bn_show/一晚三場': ('5f6eec8b', ('Three shows a night',
            'Three main shows every day, about 40 minutes each; the homepage gives start times of 20:30, 22:00 and 23:20, with half-time shows '
            'and surprise performances between them')),
         'bn_show/表演者': ('f5561d87', ('Performers', 'The official CAST page lists 12')),
         'bn_show/觀眾可以做什麼': ('7e5449fb', ('What the audience can do',
            'Tips start at ¥1,000 for 10 notes, bought from the staff; you can shout the name of your favorite performer; a venue-only towel is '
            '¥2,000; a drink for a performer starts at ¥1,000')),
         'bn_show/不能拍': ('fd77e541', ('No photos',
            'No photos or video at all during the main shows and half-time shows, not even of your own group. If someone is caught the show stops, '
            'and serious or repeat offenders have to leave. No touching the performers; after a second warning you have to leave')),
         'bn_show/適合誰': ('d8d98e91', ("Who it's for",
            "The official site says it's often used for girls' nights, birthdays, year-end and New Year parties and farewells. Surprises can be "
            "arranged in advance; booked on the day, there's less they can do")),
         'bn_show/11 月底': ('c6c63af7', ('Late November', 'Nov 24 to 28 is the 14th-anniversary special show')),
         'bn_show_note': ('bf6bf9eb', 'The homepage gives show 3 at 23:20 while the price image says 23:30; the price image says each show is about 40 minutes, '
                              "the recruiting page about 35. The official site doesn't give a minimum age, language support, or whether entry includes a drink."),
         'voices_none': ('11929b0d', ("We haven't found first-hand reviews with a link for either venue on PTT, Dcard or Threads yet; we'll add a summary here if we do.",
                              '63 ANGEL in Roppongi, also burlesque-style, has more reviews:')),
         'un/PIRICA 是什麼': ('715815f4', ('What PIRICA is', "Every NAGOYA de SHOW! plan includes 10 PIRICA, and the official site doesn't explain it.")),
         'un/NAGOYA de SHOW! 一場多長': ('bd66de2c', ('How long a NAGOYA de SHOW! show lasts', "The official site doesn't say.")),
         'un/NAGOYA de SHOW! 平日到底幾場': ('7dad9697', ('How many shows NAGOYA de SHOW! has on weeknights',
            'The homepage says two shows Monday to Thursday and closed on Sundays; the booking page has three weeknight shows, and some Sundays can be booked.')),
         'un/BARLESQUE NAGOYA 幾歲可以進': ('57bbc2fa', ('Minimum age at BARLESQUE NAGOYA',
            "The new official site doesn't say. The old site's entry page asked under-18s to leave, but that was about viewing the website.")),
         'un/BARLESQUE NAGOYA 入場費含不含飲料': ('52cb72cd', ('Whether BARLESQUE NAGOYA entry includes a drink',
            "The price image only lists seat charges and all-you-can-drink, not whether the basic charge includes one drink.")),
         'un/BARLESQUE NAGOYA 能不能網路預約': ('879373dc', ('Whether BARLESQUE NAGOYA takes online bookings',
            'The official site has no online booking, only a phone number.')),
         'un/兩家是不是同一間公司': ('11e55528', ('Whether the two are the same company',
            "NAGOYA de SHOW! is run by roman株式会社; BARLESQUE NAGOYA's site doesn't name its operator, and neither site mentions the other.")),
        }
        # 短詞直接以中文對應（中文一改就對不到，同樣進待更新）
        _ENG_S = {
         '飲み放題（無限暢飲）': 'All-you-can-drink (飲み放題)', '生日驚喜（上台拍紀念照）': 'Birthday surprise (a souvenir photo on stage)',
         '來店日 6 天前為止': 'Up to 6 days before your visit', '來店日 3 天前為止': 'Up to 3 days before your visit',
         '前一天與當天': 'The day before, or on the day', '免費': 'Free', '50%': '50%', '100%': '100%',
         'テーブル席（桌席）': 'Table seat (テーブル席)', 'ソファ席（沙發席）': 'Sofa seat (ソファ席)', 'VIP 席': 'VIP seat',
         '週日、國定假日': 'Sundays and public holidays',
        }
        _ENG_SRC = {'NAGOYA de SHOW! 官網': 'NAGOYA de SHOW! official site', '方案頁': 'Plans', '招募頁': 'Recruiting page',
                    'BARLESQUE NAGOYA 官網': 'BARLESQUE NAGOYA official site', 'SYSTEM 頁價目與玩法圖': 'Price and how-to images',
                    '官網新聞': 'Official news'}
        _ENG_KK = {
         579514: ('World Idol Republic: illusion idol show', 'Sakae, Nagoya'),
         572414: ('Maidreamin magic dessert plan (parfait and a show)', 'Osu, Nagoya'),
         550004: ('Burlesque annex YAVAY dancer show', 'Roppongi, Tokyo'),
         580054: ('Tantra Tokyo adult show (dancers, pole dance and dinner)', 'Roppongi, Tokyo'),
        }

        def t(key, src):
            x = _ENG_T.get(key)
            h = h8(src)
            if not x or x[0] != h:
                todo.append(f'名古屋 burlesque 英文：{key} 的中文改過或沒有英文（新雜湊 {h}），對照中文改 en_pages/nagoya-burlesque.py')
                return None
            return x[1]

        def s(zh):
            if zh not in _ENG_S:
                todo.append(f'名古屋 burlesque 英文：短詞「{zh}」沒有英文，對照中文改 en_pages/nagoya-burlesque.py')
                return None
            return _ENG_S[zh]

        def hr(x):
            """'20:00～翌 1:00' → '20:00 to 1:00 a.m.'；'17:00～26:00' → '17:00 to 2:00 a.m.'"""
            x = re.sub(r'(?:凌晨|翌)\s*(\d{1,2}:\d{2})', r'\1 a.m.', x)
            x = re.sub(r'\b(2[4-9]):(\d\d)\b', lambda m: f'{int(m.group(1)) - 24}:{m.group(2)} a.m.', x).replace('～', ' to ')
            if re.search(r'[぀-ヿ一-鿿]', x):
                todo.append(f'名古屋 burlesque 英文：時間「{x}」轉不成英文，對照中文改 en_pages/nagoya-burlesque.py')
                return None
            return x

        def y(v):
            return f'¥{v:,}'

        def intl(tel):
            return '+81 ' + tel[1:] if tel.startswith('0') else tel

        def lk(u, txt):
            return f'<a href="{e(u)}" target="_blank" rel="nofollow noopener" hreflang="ja">{e(txt)}</a>'

        def ja_addr(v):
            m = re.search(r'(\d+)\s*樓$', v['addr'])
            return v['map_q'] + (f' {m.group(1)}F' if m else '')

        def gmap(q):
            return ('<a href="https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(q, safe='')
                    + '" target="_blank" rel="nofollow noopener">📍 Open in Google Maps</a>')

        def show_block(v, pre, name):
            sh = v.get('show') or {}
            its = [x for x in (t(f'{pre}_show/' + a, [a, b]) for a, b in sh.get('items', [])) if x]
            if not its:
                return ''
            nt = t(f'{pre}_show_note', sh['note']) if sh.get('note') else None
            srcs = [(_ENG_SRC.get(n, 'Official page'), u) for n, u in sh.get('src', [])]
            return (f'<h2>{e(name)}: the show as the official site describes it</h2><div class="tldr"><ul>'
                    + ''.join(f'<li><b>{e(a)}.</b> {e(b)}.</li>' for a, b in its) + '</ul></div>'
                    + (f'<p class="disc">{e(nt)}</p>' if nt else '')
                    + ('<p class="disc">Sources (in Japanese): ' + ', '.join(lk(u, n) for n, u in srcs) + '</p>' if srcs else ''))

        # ---- NAGOYA de SHOW! 逐日場次（同中文頁的算法，標籤換英文） ----
        t0 = datetime.date.fromisoformat(TODAY)
        last = datetime.date.fromisoformat(nd['cal_to'])
        days = [t0 + datetime.timedelta(days=i) for i in range(91)]
        TBD = 'Not yet open for booking'

        def md(d):
            return f'{WD[d.weekday()]}, {_en_md(d.isoformat())}'

        def day(d):
            v = nd['cal'].get(d.isoformat())
            if v == '休':
                return 'closed', None
            if isinstance(v, dict):
                return 'open', v
            if d > last:
                return 'tbd', None
            return 'none', None

        def opn(hm):
            hh, mm = map(int, hm.split(':'))
            x = hh * 60 + mm - 30
            return f'{x // 60}:{x % 60:02d}'

        def cells(d):
            st, v = day(d)
            if st == 'open':
                return [[opn(x), x] for x in v['s']]
            txt = {'closed': 'Closed', 'tbd': TBD, 'none': 'Not listed'}[st]
            return [[txt, ''] for _ in range(3)]

        def note(d):
            st, v = day(d)
            if st == 'closed':
                return 'The booking page marks this day as closed (休).'
            if st == 'tbd':
                return f"Online booking currently only runs to {md(last)}, so show times for this day haven't been released."
            if st == 'none':
                return 'The booking page lists no shows for this day, so it may no longer be bookable online; call if you want to go.'
            return (f'Theme day: {v["ev"]}. ' if v['ev'] else '') + 'Times are from the official booking page.'

        data = {d.isoformat(): [md(d), note(d), cells(d)] for d in days}
        c0 = cells(t0)
        pk = ('<div class="tdpk" id="ngpk" hidden><b>Which day are you going?</b><div class="tdch" id="ngch"></div>'
              '<label class="tdmore">Later dates<input type="date" id="ngdt"></label>'
              f'<p class="disc">Online booking currently runs to {md(last)}; later dates show "{TBD}".</p></div>'
              '<div class="tw narrow" id="ngtb"><table><thead><tr><th>Show</th><th>Doors</th><th id="ngth">Starts today</th></tr></thead><tbody>'
              + ''.join(f'<tr><td><b>Show {i}</b></td><td>{e(c[0])}</td><td>{e(c[1])}</td></tr>' for i, c in enumerate(c0, 1))
              + '</tbody></table></div>'
              + f'<p class="disc" id="ngnote">Today in Japan, {md(t0)}: {e(note(t0))}</p>')
        js = ('<script>(function(){var D=' + json.dumps(data, ensure_ascii=False, separators=(',', ':'))
              + ';var pk=document.getElementById("ngpk");if(!pk)return;'
              'var t=new Date(Date.now()+324e5).toISOString().slice(0,10);'
              'var ks=Object.keys(D).sort().filter(function(k){return k>=t});if(!ks.length)return;'
              'var ch=document.getElementById("ngch"),inp=document.getElementById("ngdt"),th=document.getElementById("ngth"),'
              'nt=document.getElementById("ngnote"),rs=document.querySelectorAll("#ngtb tbody tr"),bs=[];'
              'function show(k){var v=D[k];if(!v)return;'
              'for(var i=0;i<rs.length&&i<v[2].length;i++){rs[i].cells[1].textContent=v[2][i][0];rs[i].cells[2].textContent=v[2][i][1];}'
              'th.textContent=k===t?"Starts today":"Starts "+v[0];'
              'nt.textContent=(k===t?"Today in Japan, "+v[0]:v[0])+": "+v[1];'
              'bs.forEach(function(b){b.className=b.getAttribute("data-k")===k?"on":""});inp.value=k;}'
              'ks.slice(0,14).forEach(function(k){var b=document.createElement("button");b.type="button";'
              'b.setAttribute("data-k",k);b.textContent=k===t?"Today":D[k][0].replace(", "," ");'
              'b.onclick=function(){show(k)};ch.appendChild(b);bs.push(b);});'
              'inp.min=ks[0];inp.max=ks[ks.length-1];inp.onchange=function(){if(D[inp.value])show(inp.value)};'
              'pk.hidden=false;show(ks[0]);})();</script>')
        css = ('<style>'
               '.tdpk{border:2px dashed var(--edge);border-radius:14px;padding:12px 14px;margin:10px 0 14px;background:var(--paper)}'
               '.tdpk>b{color:var(--ink);font-size:1.02rem}'
               '.tdch{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}'
               '.tdch button{font:inherit;font-size:.88rem;padding:5px 10px;border:1.5px solid var(--edge);border-radius:999px;'
               'background:var(--card);color:var(--ink);cursor:pointer}'
               '.tdch button.on{background:#c2410c;border-color:#c2410c;color:#fff;font-weight:700}'
               '.tdmore{display:flex;align-items:center;gap:8px;font-size:.9rem;flex-wrap:wrap}'
               '.tdmore input{font:inherit;font-size:16px;padding:5px 8px;border:1.5px solid var(--edge);border-radius:8px;background:var(--card)}'
               '.tdpk .disc{margin:8px 0 0}'
               '</style>')

        # ---- 價格 ----
        nd_rows = ''
        for n, a, b, w in nd['plans']:
            x = t('nd_plan/' + n, [n, w])
            if x:
                nd_rows += (f'<tr><td class="nm"><b>{e(x[0])}</b><br><small>{e(x[1])}</small></td>'
                            f'<td class="nm">{y(a)}</td><td class="nm">{y(b)}</td></tr>')
        nd_min = nd['plans'][0][1]
        sc = 1 + bn['sc'] / 100
        bn_rows = ''
        for n, p, ext in bn['seats']:
            nn = s(n)
            if nn:
                bn_rows += (f'<tr><td class="nm"><b>{e(nn)}</b></td><td class="nm">{y(p)}</td>'
                            f'<td class="nm"><b>{y(round(p * sc))}</b></td><td class="nm">{y(ext)}</td></tr>')
        bn_min = round(bn['seats'][0][1] * sc)
        nd_opts = ''.join(f'<li><b>{e(s(n))}.</b> {y(p)} extra</li>' for n, p in nd['options'] if s(n))
        cancel = ''.join(f'<li><b>{e(s(a))}.</b> {e(s(b))}</li>' for a, b in nd['cancel'] if s(a) and s(b))
        vip, girls, adv, grp = (t('nd_vip', nd['vip']), t('nd_girls', nd['girls']), t('nd_adv_rule', nd['adv_rule']),
                                t('nd_group', nd['group']))
        cx, ht, cn = t('nd_cancel_extra', nd['cancel_extra']), t('nd_home_times', nd['home_times']), t('nd_cal_note', nd['cal_note'])
        bpn = t('bn_price_note', bn['price_note'])
        b_hours, b_closed, tel_h = hr(bn['hours']), s(bn['closed']), hr(nd['tel_hours'])
        nd_addr, nd_acc = t('nd_addr', nd['addr']), t('nd_access', nd['access'])
        bn_addr, bn_st = t('bn_addr', bn['addr']), t('bn_station', bn['station'])
        gm = re.search(r'¥([\d,]+)', nd['girls'])
        girls_p = '¥' + gm.group(1) if gm else ''

        # ---- 去過的人怎麼說（目前兩家都沒找到） ----
        vo = _ENG.get('voices') or {}
        voice = ''
        if vo.get('none'):
            x = t('voices_none', vo['none'])
            if x:
                ea = EN_PAGES.get('/tokyo/63angel/')
                voice = (f'<h2>What visitors say</h2><p>{e(x[0])}'
                         + (f' {e(x[1])} <a href="{U(ea)}">63 ANGEL guide</a>.' if ea else '')
                         + f'</p><p class="disc">Last checked {vo.get("checked", "")}.</p>')

        un = ''.join(f'<li><b>{e(x[0])}:</b> {e(x[1])}</li>' for x in (t('un/' + u['what'], u) for u in _ENG['unverified']) if x)

        kk = []
        for it in (_ENG.get('similar') or {}).get('items', []):
            x = _ENG_KK.get(it['id'])
            if not x:
                todo.append(f'名古屋 burlesque 英文：KKday 商品 {it["id"]} 沒有英文名稱，對照中文改 en_pages/nagoya-burlesque.py')
                continue
            kk.append({'provider': 'kkday', 'id': it['id'], 'url': f'https://www.kkday.com/en/product/{it["id"]}',
                       'name': x[0], 'area': x[1], 'note': ''})
        ad = (adbox_tickets(kk, 'en_nagoya/burlesque', 'Shows you can book ahead on KKday',
                            "Neither venue can be booked on any platform. If you'd rather book in advance, there are idol and maid cafe shows "
                            "near Sakae in Nagoya, and similar dancer shows in Roppongi if you're going to Tokyo.",
                            "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if kk else '')

        def more(zhs):
            lab = dict(_EN_NAV)
            lab.update({u: tt for g, u, tt in EN_HUB})
            cards = ''.join(f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{e(lab[EN_PAGES[z]])}</b></a>'
                            for z in zhs if z in EN_PAGES and EN_PAGES[z] in lab and z != '/nagoya/burlesque/')
            return f'<h2>More nights out</h2><div class="cities">{cards}</div>' if cards else ''

        faq = [
            ('Is there a 63 ANGEL in Nagoya?',
             "63 ANGEL's official site doesn't list a venue in Nagoya. Sakae in Nagoya has two venues of the same kind: NAGOYA de SHOW! "
             '(formerly バーレスクTS) and BARLESQUE NAGOYA (バーレスク名古屋). Neither official site mentions 63 ANGEL, or each other.'),
            ('How much is NAGOYA de SHOW!?',
             f'A regular seat is {y(nd_min)} if you book on the official site at least 1 week ahead, or {y(nd["plans"][0][2])} after that or on the day, '
             f'tax and one drink included. Front rows guaranteed is {y(nd["plans"][1][1])} and the very front row {y(nd["plans"][2][1])} '
             '(1-week-ahead prices).' + (f" The girls' plan is {girls_p}." if girls_p else '')),
            ('How much is BARLESQUE NAGOYA?',
             f'You pay for a seat by time, {bn["set_min"]} minutes per set: table seat {y(bn["seats"][0][1])}, sofa seat {y(bn["seats"][1][1])}, '
             f'VIP seat {y(bn["seats"][2][1])}. Prices include consumption tax, but a {bn["sc"]}% service charge is added, so a table seat comes to '
             f'about {y(bn_min)}. All-you-can-drink is {y(bn["nomi"][0])} more.'),
            ('Can I take photos?',
             "NAGOYA de SHOW!'s official site says photos are basically fine, with a few no-photo numbers. BARLESQUE NAGOYA bans photos and video "
             'during the main shows and half-time shows, even of your own group.'),
            ('What is the minimum age?',
             "NAGOYA de SHOW!'s official site says no one under 20 is admitted, and ID may be checked at the door. BARLESQUE NAGOYA's new "
             "official site doesn't say; bringing your passport is the safe option."),
            ('How do I book?',
             f'NAGOYA de SHOW! takes online bookings on its official site, or call {nd["tel"]} ({intl(nd["tel"])} from outside Japan). '
             f'BARLESQUE NAGOYA has no online booking, only a phone number: {bn["tel"]} ({intl(bn["tel"])} from outside Japan). '
             'Neither KKday nor Klook lists either venue.'),
        ]
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                         'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
                        ensure_ascii=False)

        nd_show, bn_show = show_block(nd, 'nd', nd['name']), show_block(bn, 'bn', bn['name'])
        for x in todo:
            _en_todo.append(x)
        write('en/nagoya/burlesque/index.html',
          en_head('Is There a 63 ANGEL in Nagoya? NAGOYA de SHOW! and BARLESQUE NAGOYA in Sakae: Prices and Show Times',
                  f'Two burlesque-style shows in Sakae, Nagoya. NAGOYA de SHOW! (formerly バーレスクTS): regular seat {y(nd_min)} booked 1 week ahead, '
                  f'with show times by date. BARLESQUE NAGOYA: table seat {y(bn["seats"][0][1])} for {bn["set_min"]} minutes plus a {bn["sc"]}% '
                  'service charge. The shows, photo rules and how to book.',
                  '/nagoya/burlesque/', '<script type="application/ld+json">' + ld + '</script>' + css)
          + en_topnav('/nagoya/burlesque/')
          + lang_toggle('/nagoya/burlesque/', 'en')
          + '<h1>Is there a 63 ANGEL in Nagoya? Two burlesque shows in Sakae</h1>'
          + "<p class=\"lede\">63 ANGEL's official site has no venue in Nagoya. Sakae in Nagoya has two venues of the same kind, where women dance "
            f'on stage for you: <b>{e(nd["name"])}</b> (formerly <span lang="ja">{e(nd["old"])}</span>) and <b>{e(bn["name"])}</b> '
            f'(<span lang="ja">{e(bn["name_ja"])}</span>), about 10 minutes\' walk apart. Neither official site mentions the other.</p>'
          + '<div class="today">'
            f'<div class="tday">Official prices, checked {_ENG["checked"]}</div>'
            f'<div class="tans">Cheapest single visit: NAGOYA de SHOW! <b>{y(nd_min)}</b>, BARLESQUE NAGOYA about <b>{y(bn_min)}</b></div>'
            f'<div class="tsub">NAGOYA de SHOW! is the regular-seat price booked 1 week ahead, with 1 drink; BARLESQUE NAGOYA is a table seat for '
            f'{bn["set_min"]} minutes plus the {bn["sc"]}% service charge, with drinks extra (all-you-can-drink is {y(bn["nomi"][0])} more).</div></div>'
          + '<h2>How the two compare</h2>'
          + '<div class="tw"><table><tr><th></th><th>NAGOYA de SHOW!</th><th>BARLESQUE NAGOYA</th></tr>'
            '<tr><td class="nm"><b>How you pay</b></td><td class="nm">One price per show, 1 drink included</td>'
            f'<td class="nm">A seat for {bn["set_min"]} minutes per set, plus a {bn["sc"]}% service charge</td></tr>'
            f'<tr><td class="nm"><b>Cheapest</b></td><td class="nm">{y(nd_min)} (booked 1 week ahead)</td><td class="nm">About {y(bn_min)} (table seat)</td></tr>'
            '<tr><td class="nm"><b>Shows</b></td><td class="nm">Three a night, times depend on the day</td>'
            '<td class="nm">Three main shows of about 40 minutes, with half-time shows between</td></tr>'
            '<tr><td class="nm"><b>Highlights</b></td><td class="nm">Burlesque, pole dance, singing</td><td class="nm">Aerial cube, male dancers, live band</td></tr>'
            '<tr><td class="nm"><b>Photos</b></td><td class="nm">Basically allowed, a few numbers excepted</td><td class="nm">Never during shows</td></tr>'
            '<tr><td class="nm"><b>Booking</b></td><td class="nm">Online on the official site</td><td class="nm">Phone only</td></tr>'
            '<tr><td class="nm"><b>Age</b></td><td class="nm">No one under 20</td><td class="nm">Not on the official site</td></tr>'
            '</table></div>'
          + nd_show
          + f'<h2>{e(nd["name"])} prices: booking 1 week ahead is cheaper</h2>'
          + '<div class="tw"><table><tr><th>Plan</th><th>Booked 1 week ahead</th><th>Later, or on the day</th></tr>' + nd_rows + '</table></div>'
          + (f'<p class="disc">{e(adv)}.</p>' if adv else '')
          + '<div class="tldr"><ul>'
          + (f'<li><b>VIP sofa seats.</b> {e(vip)}.</li>' if vip else '')
          + (f"<li><b>Girls' plan.</b> {e(girls)}.</li>" if girls else '')
          + nd_opts
          + (f'<li><b>Groups.</b> {e(grp)}.</li>' if grp else '')
          + '</ul></div>'
          + f'<h2>{e(nd["name"])} show times by date</h2>'
          + pk + js
          + ('<p class="disc">' + (f'{e(ht)}. ' if ht else '') + (e(cn) if cn else '') + '</p>' if ht or cn else '')
          + '<h3>Cancellation policy</h3><div class="tldr"><ul>' + cancel + (f'<li>{e(cx)}.</li>' if cx else '') + '</ul></div>'
          + f'<p class="lede">Official: <a href="{nd["site"]}" rel="nofollow noopener" target="_blank" lang="ja">homepage</a>'
            f' · <a href="{nd["system"]}" rel="nofollow noopener" target="_blank" lang="ja">plans</a>'
            f' · <a href="{nd["booking"]}" rel="nofollow noopener" target="_blank" lang="ja">online booking</a> (in Japanese)'
            f' · <a href="{nd["instagram"]}" rel="nofollow noopener" target="_blank">Instagram</a></p>'
          + bn_show
          + f'<h2>{e(bn["name"])} prices: {bn["set_min"]} minutes per set</h2>'
          + f'<div class="tw"><table><tr><th>Seat</th><th>{bn["set_min"]} minutes</th><th>With {bn["sc"]}% service charge</th>'
            f'<th>Extra {bn["ext_min"]} minutes</th></tr>' + bn_rows + '</table></div>'
          + '<p class="disc">' + (f'{e(bpn)}. ' if bpn else '') + 'Extension prices are as listed; the service charge is added to them too.</p>'
          + '<div class="tldr"><ul>'
            f'<li><b>All-you-can-drink for {bn["set_min"]} minutes.</b> {y(bn["nomi"][0])} extra, or {y(bn["nomi"][1])} per extra {bn["ext_min"]} minutes; '
            "beer, shochu with water, whisky, highballs and lemon sours, or green tea and oolong tea if you don't drink.</li>"
            f'<li><b>When your time is up.</b> After {bn["set_min"]} minutes the staff ask whether you want to extend, and you pay at your seat.</li>'
            '<li><b>Tips and drinks for performers.</b> Tips start at ¥1,000 for 10 notes, and a drink for a performer starts at ¥1,000; both are extra.</li>'
          + (f'<li><b>Hours.</b> {b_hours}' + (f', closed on {b_closed[0].lower() + b_closed[1:]}' if b_closed else '') + '.</li>' if b_hours else '')
          + '</ul></div>'
          + f'<p class="lede">Official: <a href="{bn["site"]}" rel="nofollow noopener" target="_blank" lang="ja">homepage</a>'
            f' · <a href="{bn["system"]}" rel="nofollow noopener" target="_blank" lang="ja">prices and how it works (images)</a>'
            f' · <a href="{bn["news"]}" rel="nofollow noopener" target="_blank" lang="ja">news</a> (in Japanese)</p>'
          + voice + ad
          + '<h2>Addresses</h2><div class="tldr"><ul>'
            f'<li><b>{e(nd["name"])}.</b> ' + (f'{e(nd_addr)}' if nd_addr else '') + (f', {e(nd_acc)}' if nd_acc else '') + '. '
            f'In Japanese, to show a taxi driver: <span lang="ja">{e(ja_addr(nd))}</span>. {gmap(nd["map_q"])}'
            f'<br>Phone {nd["tel"]} ({intl(nd["tel"])} from outside Japan)' + (f', {tel_h}' if tel_h else '') + '</li>'
            f'<li><b>{e(bn["name"])}.</b> ' + (f'{e(bn_addr)}' if bn_addr else '') + (f', {e(bn_st)}' if bn_st else '') + '. '
            f'In Japanese, to show a taxi driver: <span lang="ja">{e(ja_addr(bn))}</span>. {gmap(bn["map_q"])}'
            f'<br>Phone {bn["tel"]} ({intl(bn["tel"])} from outside Japan)</li>'
            '</ul></div>'
          + _en_venue_stay('nagoya/burlesque')
          + (f"<h2>What we couldn't confirm</h2><div class=\"tldr\"><ul>{un}</ul></div>" if un else '')
          + faq_visible(faq, 'FAQ')
          + more(['/tokyo/63angel/', '/osaka/burlesque/', '/osaka/splash/', '/nagoya/nightlife/', '/nagoya/observation-decks/'])
          + f'<p class="disc">Based on the NAGOYA de SHOW! official site and online booking page and the BARLESQUE NAGOYA official site, checked {_ENG["checked"]}. '
            'Prices, show times and rules can change at any time, so check the official sites before you go. '
            'This page is an independent summary of public information and has no connection with either venue.</p>'
          + en_foot(bool(ad)))
        pages.append(('/en/nagoya/burlesque/', 0.6))

    _eng_main()
