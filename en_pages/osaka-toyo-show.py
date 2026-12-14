# page: /osaka/toyo-show/ | Toyo Show Theater, Osaka: tickets, show times and photo rules | Shows and entertainment
# 東洋ショー劇場英文版。資料同 toyo-show.json（模組自己重讀，不靠中文段落的區域變數）；英文翻譯放在這個檔。
# 防呆：每一段要翻譯的中文都記了翻譯當時的雜湊（_ETS_T 第一欄）。對不上就印「英文版待更新」附新雜湊，那一項先不放。
# 檔期（seasons）每 10 天換一批：日期、人數直接讀 json；檔名只認「N 月上旬／中旬／下旬檔」與「新年檔」，認不得就只寫日期。
# 表演內容裡的「這一檔」每次換檔都會變，對不上時那一點先不放，記得跟著改英文。
# 不放：台幣換算、飛大阪的機票、官網中文頁連結、中文頁的「順便看看」（改成英文頁互連）；KKday 相似商品改連 kkday.com/en/。
# 心得裡「韓國、台灣、中國的旅客不少」英文寫成東亞旅客，不提台灣。
if 'TS' in globals() and os.path.exists('toyo-show.json'):
    # 全部包在函式裡：暫存變數不外流到 gen.py 的全域
    def _ets_main():
        TS0 = json.load(open('toyo-show.json', encoding='utf-8'))
        e = html.escape
        todo = []

        def h8(x):
            return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]

        _ETS_T = {
         'price_note': ('6fd59d35', "A photo is ¥500 each, and a drink (soft or alcoholic) ¥500. There's also a book of 30 photo tickets for ¥12,000 "
                            '(valid until the end of January 2027) and a ¥20,000 prepaid card worth ¥25,000. The official price list has no rates '
                            "for women, seniors or students, and doesn't say whether cards are accepted"),
         'length': ('7589e386', 'Each show is about 2 hours 20 minutes (the last one about 2 hours), and the theater is cleared between shows for seat '
                        'changes and cleaning'),
         'station': ('c0f45590', 'JR Loop Line Tenma Station (the official English site says 5 min walk), or Exit 1 of Tenjinbashisuji 6-chome Station on '
                         'the subway. The official site says to look for the Gyomu Super (業務スーパー) supermarket; the theater is on the 3rd floor'),
         'addr': ('ddb18306', '3F, 11-1 Ikedacho, Kita-ku, Osaka (above the Gyomu Super supermarket)'),
         'show/表演類型': ('4d66c1de', ('What kind of show',
            'The official site describes Japanese strip as a form of popular entertainment that grew up on its own: dancers in elaborate costumes '
            'dance and undress to music, telling a story or creating a world. One act can include showy dance, Japanese dance and, in the later part, '
            "a slow-dance section on the revolving stage that the site calls the 'bed show' (ベッドショー)")),
         'show/一場怎麼排': ('bdd4bc21', ('How a show runs',
            'Four shows a day with five dancers each, about 18 minutes per dancer: the first half is dance, then she removes her costume and moves '
            'to the revolving stage. At the end the dancers come out to greet the audience, with an encore. The first show starts at 12:00, and '
            'each runs about 2 hours 20 minutes')),
         'show/拍照時間': ('438095db', ('Photo time',
            "There's a photo session after the 3rd dancer and another after the 5th, at ¥500 a photo; you take the voucher to the front desk to "
            'collect the print. The official site says it makes a nice keepsake and you can chat with the dancer a little')),
         'show/這一檔': ('fb575c94', ('This run',
            'Dec 1 to Dec 10 has 5 dancers, 2 of them marking their debut anniversary with new anniversary pieces; Dec 11 to Dec 20 has 4 announced '
            'so far; Dec 21 to Dec 30, the last run of the year, has 5; Dec 31 to Jan 10 is the New Year run, with 5')),
         'show/劇場': ('21df1d3f', ('The theater',
            'The official site says it has 129 seats, the largest in western Japan, with one of the widest stages in the country, a revolving stage, '
            "moving lights and projectors. There's a standing bar, CHACO, whose decor changes with the seasons; drinks, soft or alcoholic, are ¥500 each. "
            "The official blog often mentions lighting and video designed for each dancer's run, and new lighting gear was added recently")),
         'show/適合誰': ('d7e437c4', ("Who it's for",
            'One ticket covers the whole day, so you can stay from noon into the evening if you want to take your time. If you are only free at night, '
            'late entry after 20:45 is ¥3,000 and gets you the later part of the last show')),
         'voice/實際花多少': ('1f4904c0', ('What it actually costs',
            'Visitors in 2026 say entry is ¥5,000 and a photo is still ¥500. Before the closure, entry was ¥4,500 with a free photo ticket; '
            'freebies like that stopped after the reopening')),
         'voice/要不要提早排': ('44833e61', ('Should you queue early?',
            'To sit near the front you have to queue early for every show. One visitor found the first weekday show around noon about half full '
            '(40 to 50 people) and still only got the second row despite arriving early; another found the first show full, with half the audience '
            'standing; early in the year, weekdays were quiet')),
         'voice/一張票看整天，但要重新排': ('65d66cd7', ('One ticket for the day, but you queue again',
            'The ticket is good all day, but you leave after each show and queue again to get back in; you get a wristband if you step out. '
            'One visitor watched from noon to 10 p.m., four shows in a row')),
         'voice/拍照怎麼進行': ('dc052569', ('How the photo sessions work',
            "One session after the first three dancers and another after the last two. The theater's camera is used; you can be in the photo with "
            'the dancer or ask her for a pose, staff help out, and you collect the print at the front desk with your ticket. If you skip the photos, '
            'the break is just longer')),
         'voice/表演感覺': ('152d269b', ('What the show feels like',
            'Each dancer starts with one or two themed dances (tap dance, a little drama, an aerial hoop) before a slow song leads into the second half. '
            'The shows on the same day are much the same. Regulars especially praise the lighting and video, which got an upgrade after the reopening; '
            'some felt the start was a bit cold and it warmed up as it went on')),
         'voice/應援與小遊戲': ('6a541ace', ('Cheering and games',
            'Since the reopening, ribbons, tambourines and light sticks are banned for cheering; you can only clap. At the curtain call there are '
            'little games like rock-paper-scissors or a ball toss, and the winner gets a photo with the dancer')),
         'voice/女生和外國人': ('1a7240b1', ('Women and overseas visitors',
            'A 2024 visitor saw an audience aged from their 20s to 70, with plenty of tourists from Korea, China and elsewhere in East Asia; '
            'in early 2025 someone wrote that there were quite a few women and female fans; a woman from the Kansai area who goes regularly has '
            'written several reviews on note')),
         'voice/不會日文、小提醒': ('c4a0fcd2', ('No Japanese? And a few tips',
            "If you don't speak Japanese, just clap along with everyone else. Staff will ask you to put your phone away even if you're only holding it. "
            'The air conditioning is strong, so bring a light jacket even in summer')),
         'voice/跟其他劇場比': ('9e9fe872', ('Compared with other theaters',
            'One visitor finds the interior and seats better than Kosei (晃生) in Higashiosaka, but Asakusa Rock-za (ロック座) still slightly ahead on venue, '
            'dancers and equipment overall; someone who went to both DX Toji (DX東寺) in Kyoto and Toyo in 2024 strongly prefers Toyo')),
         'voice_note': ('1dfc7495', 'The theater only reopened on January 8, 2026, so reviews from 2024 and earlier (for example ¥4,500 entry, a free photo '
                            "ticket, free photos at the early show) no longer apply, and prices are only taken from 2026 reviews. Write-ups on adult "
                            'entertainment info sites such as fujoho are left out. Someone asked in a thread whether the show got tamer after the '
                            'reopening; nobody gave a clear answer.'),
         'un/公休日': ('2605bdaa', ('Closing days', "The official site doesn't say; the events calendar on the homepage marks no closing days in December.")),
         'un/能不能刷卡': ('7e715a26', ('Card payment', "The official site doesn't say; visitors say tickets are bought from a ticket machine.")),
         'un/女性、長者、學生票': ('0d6d3f47', ('Tickets for women, seniors or students', 'The official price list only has regular and late entry.')),
         'un/12/11～12/20 第 5 位舞者': ('ac6e6da0', ('The 5th dancer for Dec 11 to Dec 20', 'The official notice only introduces 4 so far.')),
         'un/座位數': ('942a51b0', ('Number of seats', 'The official site says 129 and Japanese Wikipedia says 87; this page goes with the official site.')),
         'un/電話': ('51df10c8', ('Phone number', "The official site gives 06-6358-0370; the Trip.com attraction page lists 06-6358-6084, which doesn't match. "
                                         'This page goes with the official site.')),
         'un/入場要不要帶證件': ('a38e6072', ('Whether to bring ID', "The official site only says no one under 18 is admitted, not whether ID is checked.")),
         'un/停業處分的期間': ('28680457', ('How long the suspension lasted',
            "The official site only says it reopened on January 8, 2026 after a long closure; the news reports found don't mention a business "
            'suspension order or how long it was.')),
         'raid': ('7448a4fa', {
            'items': [
             'In November 2024, Osaka Prefectural Police raided the theater on suspicion of public indecency and arrested 10 people: '
             'the operator, staff and dancers.',
             'The reports, quoting the police, gave reasons including dancers exposing their lower bodies, lighting held on them for long periods, '
             "and audiences being allowed to take photos with digital cameras provided by the theater.",
             'The people arrested, according to the reports, were the operator, staff and dancers; audience members are not mentioned. However, '
             'a 2021 Bengo4.com report found that more than 450 people were arrested in raids on strip theaters across Japan between 1998 and '
             'April 2021, audience members among them.',
             'The theater then closed for a long time, and the official site announced it would reopen on January 8, 2026, without giving a reason '
             'for the closure. Since the reopening, what the official site says now is what counts.'],
            'faq': "Yes. In November 2024, Osaka Prefectural Police arrested 10 people, the operator, staff and dancers, on suspicion of public "
                   "indecency; the reports don't mention audience members. The theater then closed for a long time, and the official site "
                   'announced it would reopen on January 8, 2026.'}),
        }
        _ETS_S = {
         '入場（買一次可看一整天）': 'Entry (good for the whole day)', '深夜入場（20:45 以後）': 'Late entry (after 20:45)',
         '未滿 18 歲不能入場': 'No one under 18 admitted', '場內禁止使用手機': 'No phones inside',
         '不要聊天或做會打擾其他觀眾的事': "Don't chat or do anything that disturbs other people in the audience",
         '每場之間會清場換座位、打掃': 'The theater is cleared between shows for seat changes and cleaning',
         '中途想出去要到櫃台拿外出券': 'To step out during the day, get a pass-out ticket at the front desk',
        }
        _ETS_SRC = {'ストリップとは': 'What is strip', '営業時間、公演時間': 'Hours and show times', '入場料金': 'Admission',
                    '場內、ステージ': 'Seating and stage', 'フロント': 'Front desk', 'スタンディングBar CHACO': 'Standing bar CHACO',
                    '營業再開公告': 'Reopening notice', 'ABEMA TIMES': 'ABEMA TIMES', '弁護士ドットコム': 'Bengo4.com',
                    '官網營業再開公告': 'Official reopening notice'}
        _ETS_KK = {
         565010: ('EBIKEN stage show, evenings only', 'Dotonbori, Osaka'),
         589488: ('Muscle Entertainment Bar', 'Shinsaibashi, Osaka'),
         618899: ('Muscle girl bar, 80 minutes', 'Osaka'),
         528866: ('Osaka nightlife: 2-hour, two-bar local tour', 'Osaka'),
        }
        _ETS_REF = {'部落格': 'Blog'}

        def t(key, src):
            x = _ETS_T.get(key)
            h = h8(src)
            if not x or x[0] != h:
                todo.append(f'東洋ショー英文：{key} 的中文改過或沒有英文（新雜湊 {h}），對照中文改 en_pages/osaka-toyo-show.py')
                return None
            return x[1]

        def s(zh):
            if zh not in _ETS_S:
                todo.append(f'東洋ショー英文：短詞「{zh}」沒有英文，對照中文改 en_pages/osaka-toyo-show.py')
                return None
            return _ETS_S[zh]

        def y(v):
            return f'¥{v:,}'

        def show_n(x):
            m = re.fullmatch(r'第 (\d+) 場', x)
            return f'Show {m.group(1)}' if m else None

        def ref_lang(u):
            if re.search(r'ptt\.cc|dcard\.tw|threads\.(com|net)', u):
                return 'zh'
            if re.search(r'ameblo\.jp|note\.com', u):
                return 'ja'
            return ''

        def season_name(n):
            m = re.fullmatch(r'(\d+) 月(上旬|中旬|下旬)檔', n)
            if m:
                return f'{dict(上旬="Early ", 中旬="Mid-", 下旬="Late ")[m.group(2)]}{_EN_MONTH[int(m.group(1)) - 1]} run'
            return 'New Year run' if n == '新年檔' else None

        tel = TS0['tel']
        tel_intl = '+81 ' + tel[1:] if tel.startswith('0') else tel
        full, late = TS0['prices'][0][1], TS0['prices'][1][1]
        lm = re.search(r'(\d{1,2}:\d{2})', TS0['prices'][1][0])
        late_t = lm.group(1) if lm else ''

        # 表演內容
        sh = TS0.get('show') or {}
        its = [x for x in (t('show/' + a, [a, b]) for a, b in sh.get('items', [])) if x]
        show = ''
        if its:
            show = ('<h2>The show: how the official site describes it</h2><div class="tldr"><ul>'
                    + ''.join(f'<li><b>{e(a)}.</b> {e(b)}.</li>' for a, b in its) + '</ul></div>'
                    + '<p class="disc">Sources (in Japanese): ' + ', '.join(
                        f'<a href="{e(u)}" target="_blank" rel="nofollow noopener" hreflang="ja">{e(_ETS_SRC.get(n, "Official page"))}</a>'
                        for n, u in sh.get('src', [])) + '</p>')

        # 價格、場次、檔期
        prices = ''.join(f'<tr><td class="nm"><b>{e(s(n))}</b></td><td class="nm">{y(p)}</td></tr>' for n, p in TS0['prices'] if s(n))
        shows = ''.join(f'<tr><td class="nm"><b>{show_n(n)}</b></td><td class="nm">{a}</td><td class="nm">{b}</td></tr>'
                        for n, a, b in TS0['shows'] if show_n(n))
        starts = ' and '.join(', '.join(a for n, a, b in TS0['shows']).rsplit(', ', 1))
        pn, ln = t('price_note', TS0['price_note']), t('length', TS0['length'])
        ss = [x for x in TS0['seasons'] if x['to'] >= TODAY]
        last = TS0['seasons'][-1]['to']
        season = ''.join(
            f'<li><b>{_en_md(x["from"])} to {_en_md(x["to"])}'
            + (f': {season_name(x["name"])}' if season_name(x['name']) else '') + '.</b> '
            + (f'{x["leads"]} dancers per show.' if x['leads'] == x['scenes'] else
               f'{x["leads"]} dancers announced so far ({x["scenes"]} per show).') + '</li>'
            for x in ss) or "<li>All the runs announced on the official site have ended; check the official schedule for the next one.</li>"
        rules = ''.join(f'<li>{e(s(r))}.</li>' for r in TS0['rules'] if s(r))

        # 取締
        rd = TS0['raid']
        rx = t('raid', {k: v for k, v in rd.items() if k != 'src'})
        raid = ''
        if rx:
            raid = ('<h2>Police raid in 2024</h2><div class="tldr"><ul>' + ''.join(f'<li>{e(x)}</li>' for x in rx['items']) + '</ul></div>'
                    + '<p class="disc">Sources (in Japanese): ' + ' · '.join(
                        f'<a href="{e(u)}" rel="nofollow noopener" target="_blank" hreflang="ja">{e(_ETS_SRC.get(n, n))} ({d})</a>'
                        for n, u, d in rd['src']) + '</p>')

        # 去過的人怎麼說
        vo = TS0.get('voices') or {}
        vis = [(x, it) for x, it in ((t('voice/' + it['t'], it), it) for it in vo.get('items', [])) if x]
        voice = ''
        if vis:
            vn = t('voice_note', vo['note']) if vo.get('note') else None
            voice = ('<h2>What visitors say</h2>'
                     "<p class=\"lede\">A summary of first-hand reviews posted online, not the theater's own claims, and everyone's experience is different. "
                     'The original posts are in Chinese or Japanese, as marked on each link, with the date.</p><div class="tldr"><ul>'
                     + ''.join(f'<li><b>{e(x[0])}{"" if x[0][-1] in "?!." else "."}</b> {e(x[1])}.'
                               + ''.join(f' <a class="vref" href="{e(u)}" target="_blank" rel="nofollow noopener"'
                                         + (f' hreflang="{ref_lang(u)}"' if ref_lang(u) else '') + '>'
                                         + f'{e(_ETS_REF.get(n, n))} {e(d)}'
                                         + {'zh': ' (in Chinese)', 'ja': ' (in Japanese)'}.get(ref_lang(u), '') + '</a>'
                                         for n, u, d in it.get('refs', []))
                               + '</li>' for x, it in vis)
                     + '</ul></div>'
                     + (f'<p class="disc">{e(vn)}</p>' if vn else '')
                     + f'<p class="disc">Summarized on {vo.get("checked", "")}.</p>')

        un = ''.join(f'<li><b>{e(x[0])}:</b> {e(x[1])}</li>' for x in (t('un/' + u['what'], u) for u in TS0['unverified']) if x)
        st, addr = t('station', TS0['station']), t('addr', TS0['addr'])

        kk = []
        for it in (TS0.get('similar') or {}).get('items', []):
            x = _ETS_KK.get(it['id'])
            if not x:
                todo.append(f'東洋ショー英文：KKday 商品 {it["id"]} 沒有英文名稱，對照中文改 en_pages/osaka-toyo-show.py')
                continue
            kk.append({'provider': 'kkday', 'id': it['id'], 'url': f'https://www.kkday.com/en/product/{it["id"]}',
                       'name': x[0], 'area': x[1], 'note': ''})
        ad = (adbox_tickets(kk, 'en_osaka/toyo-show', 'Other shows in Osaka you can book ahead',
                            "Toyo Show Theater can't be booked on any platform; tickets are sold at the door only. If you'd rather book in advance, "
                            'these are evening shows and bars in Osaka.',
                            "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if kk else '')

        def more(zhs):
            lab = dict(_EN_NAV)
            lab.update({u: tt for g, u, tt in EN_HUB})
            cards = ''.join(f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{e(lab[EN_PAGES[z]])}</b></a>'
                            for z in zhs if z in EN_PAGES and EN_PAGES[z] in lab and z != '/osaka/toyo-show/')
            return f'<h2>More nights out</h2><div class="cities">{cards}</div>' if cards else ''

        faq = [
            ('How much is Toyo Show Theater?',
             f'Entry is {y(full)} on the official site, and one ticket covers the whole day; late entry'
             + (f' after {late_t}' if late_t else '') + f' is {y(late)}. Photos are ¥500 each and drinks ¥500 each, on top.'),
            ('Can I book tickets in advance?',
             'The official site has no online booking; you buy your ticket at the theater on the day. Neither KKday nor Klook sells it, and '
             'Trip.com only has an information page with no tickets.'),
            ('Is Toyo Show Theater in Juso?',
             'No. The official address is 11-1 Ikedacho, Kita-ku, Osaka, near JR Tenma Station and Tenjinbashisuji 6-chome subway station, '
             'on the 3rd floor above a Gyomu Super supermarket.'),
            ('What time are the shows?',
             f'Doors open at {TS0["open"]}, and there are four shows a day, starting at {starts}. The theater is cleared between shows, '
             'and you queue again to go back in.'),
            ('Can I take photos?',
             "You can't use your phone inside. The official site says there's a photo session after the 3rd and after the 5th dancer at every show, "
             "using the theater's camera, at ¥500 a photo; you collect the print at the front desk."),
        ]
        if rx:
            faq.append(('Has the theater been raided by the police?', rx['faq']))
        faq.append(('What is the minimum age?', 'The official site says no one under 18 is admitted.'))
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                         'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
                        ensure_ascii=False)

        for x in todo:
            _en_todo.append(x)
        write('en/osaka/toyo-show/index.html',
          en_head('Toyo Show Theater Osaka (東洋ショー劇場): Tickets, Show Times, Photo Rules and Visitor Reviews',
                  f'Toyo Show Theater in Tenma, Osaka: {y(full)} for the whole day, {y(late)} for late entry, no booking. Four shows a day with '
                  '5 dancers each, ¥500 photos. Not in Juso; raided by police in 2024, reopened January 2026.',
                  '/osaka/toyo-show/', '<script type="application/ld+json">' + ld + '</script>')
          + en_topnav('/osaka/toyo-show/')
          + lang_toggle('/osaka/toyo-show/', 'en')
          + '<h1>Toyo Show Theater in Osaka: what to know before you go</h1>'
          + f'<p class="lede">Toyo Show Theater (<span lang="ja">{e(TS0["name"])}</span>) is a strip theater in Tenma, Osaka. The official site says '
            'it is the largest in western Japan, with a revolving stage. There are four shows a day, with five dancers taking the stage in turn '
            'at each. Below are the official prices, show times, photo rules and house rules, plus what visitors have written.</p>'
          + '<div class="today">'
            f'<div class="tday">Official prices, checked {TS0["checked"]} · No one under 18 admitted</div>'
            f'<div class="tans">Entry <b>{y(full)}</b> for the whole day' + (f', {y(late)} after {late_t}' if late_t else '') + '</div>'
            "<div class=\"tsub\">No online booking, and no booking platform sells it. It's in Tenma (Ikedacho, Kita-ku), not Juso.</div></div>"
          + show
          + '<h2>Prices</h2>'
          + '<div class="tw narrow"><table><tr><th>Ticket</th><th>Official price</th></tr>' + prices + '</table></div>'
          + (f'<p class="disc">{e(pn)}.</p>' if pn else '')
          + '<h2>Four shows a day</h2>'
          + '<div class="tw narrow"><table><tr><th>Show</th><th>Starts</th><th>Ends</th></tr>' + shows + '</table></div>'
          + f'<p class="disc">Doors open at {TS0["open"]}.' + (f' {e(ln)}.' if ln else '') + " The official site doesn't list closing days.</p>"
          + f'<h3>Runs</h3><div class="tldr"><ul>{season}</ul></div>'
          + f'<p class="disc">The official site has announced runs up to {_en_md(last)}; each run lasts 10 days, with a new line-up of dancers.</p>'
          + '<h2>House rules</h2><div class="tldr"><ul>' + rules + '</ul></div>'
          + raid
          + f'<p class="lede">Official: <a href="{TS0["site"]}" rel="nofollow noopener" target="_blank" lang="ja">homepage</a>'
            f' · <a href="{TS0["price_page"]}" rel="nofollow noopener" target="_blank" lang="ja">admission</a>'
            f' · <a href="{TS0["hours_page"]}" rel="nofollow noopener" target="_blank" lang="ja">show times</a> (in Japanese)</p>'
          + voice + ad
          + '<h2>Address and getting there</h2><div class="tldr"><ul>'
            '<li><b>Address.</b> ' + (f'{e(addr)}. ' if addr else '')
            + f'In Japanese, to show a taxi driver: <span lang="ja">{e(TS0["map_q"])}</span>. '
            f'<a href="https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(TS0["map_q"], safe="")}" '
            'target="_blank" rel="nofollow noopener">📍 Open in Google Maps</a></li>'
            + (f'<li><b>Getting there.</b> {e(st)}.</li>' if st else '')
            + f'<li><b>Phone.</b> {tel} ({tel_intl} from outside Japan)</li>'
            '</ul></div>'
          + _en_venue_stay('osaka/toyo-show')
          + (f"<h2>What we couldn't confirm</h2><div class=\"tldr\"><ul>{un}</ul></div>" if un else '')
          + faq_visible(faq, 'FAQ')
          + more(['/osaka/splash/', '/osaka/burlesque/', '/tokyo/rockza/', '/osaka/nightlife/'])
          + f'<p class="disc">Based on the Toyo Show Theater official site and news reports, checked {TS0["checked"]}. '
            'Prices, show times and rules can change at any time, so check the official site before you go. '
            'This page is an independent summary of public information and has no connection with the theater.</p>'
          + en_foot(bool(ad)))
        pages.append(('/en/osaka/toyo-show/', 0.6))

    _ets_main()
