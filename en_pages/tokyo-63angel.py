# page: /tokyo/63angel/ | 63 ANGEL, Roppongi: seat plans, prices and cancellation | Shows and entertainment
# 六本木 63 ANGEL 英文版。資料同 angel63.json（gen.py「六本木 ROKUSAN ANGEL」那段讀進來的 AG、ag_faq）；
# 英文翻譯放在這個檔，以中文（或日文方案名）為鍵對應，找不到英文的那一項英文頁先不放、列進待更新。
# _EAG_OF 是翻譯當時 angel63.json（不含 checked、klook、talents 與各段的 checked）加上翻過的中文 FAQ 的雜湊：
# 中文改了建置時會印「英文版待更新」，對照英文更新後把 _EAG_OF 換成新雜湊。
# 不放：台灣場（angel63-tw.json）、台幣換算、Klook（連結、比價、FAQ）、飛東京的機票、台灣信用卡、
# 心得裡的「台灣觀眾很多」。KKday 版位只留「名字很像的另一家」，改連 kkday.com/en/。
if 'AG' in globals() and 'ag_faq' in globals():
    _EAG_OF = '90cfb6bf'
    _e = html.escape

    def _eag_ja(t):
        return f'<span lang="ja">{_e(t)}</span>'

    def _eag_lk(u, t, ja=True):
        return (f'<a href="{_e(u)}" target="_blank" rel="nofollow noopener"'
                + (' hreflang="ja"' if ja else '') + f'>{_e(t)}</a>')

    _EAG_SHOWHEAD = {'': '', '1 部': 'Show 1', '2 部': 'Show 2', '3 部': 'Show 3',
                     '開場': 'Doors open', '演出開始': 'Show starts', '結束': 'Ends'}
    # 方案（日文名）→ (英文名, 內容, 指定座位, 條件)
    _EAG_PLAN = {
     '女子会プラン': ("Girls' night plan",
        '+1 drink', 'No',
        "Women-only groups: if even one man is in the group, it doesn't apply. Regular seats only, not on cast event days, "
        'Fridays or Saturdays, and only for Show 1.'),
     'ノーマルプラン（普通座）': ('Normal plan (regular seats)', '1 drink included', 'No', 'Seats with a view of the whole stage.'),
     'ど迫力プラン【後方】': ("'Do-hakuryoku' plan, rear", 'Front row guaranteed + 1 drink + glow stick', 'Yes (members only)', ''),
     'ど迫力プラン【前方】': ("'Do-hakuryoku' plan, front", 'Front row guaranteed + 1 drink + glow stick', 'Yes (members only)',
        "The official site says 'the front row on the stage side'."),
     '前方確定スーパーファンサ席': ('Front-row super fan-service seats', 'A seat in the 2 rows at the front of the stage guaranteed + 1 drink + glow stick',
        'Yes (members only)', 'Guaranteed up to row 1 of the regular seating area.'),
     '『超』ど迫力プラン': ("'Super' do-hakuryoku plan", 'Front row right at the stage guaranteed + 1 drink + glow stick', 'Yes (members only)', ''),
     'プレミアムプラン': ('Premium plan', 'Front row of the inner stage guaranteed + 1 drink + glow stick', 'Yes (members only)', ''),
    }
    _EAG_VIP = {
     '網路訂不到，只能打電話': "Can't be booked online, only by phone",
     '一次算到該場次結束，要續下一場每人加 12,500 円': 'Covers you until that show ends; staying for the next show is ¥12,500 more per person',
     '飲料與香檳另計': 'Drinks and champagne are extra',
     '後付，可刷卡': 'You pay afterwards, and cards are accepted',
     '舞台旁的 2 個座位另有最低消費 93,750 円': 'The 2 seats beside the stage have a separate minimum spend of ¥93,750',
     '初次預約要押代表人的證件或信用卡，結帳時可用其他卡或現金':
        'On a first booking, the person booking leaves ID or a credit card as security; at checkout you can pay with another card or cash',
    }
    _EAG_OPT = {
     'ブロマイドプラン（生寫真方案）': ('Bromide plan (photo cards)',
        '3 printed photos + an original wristband. If you book ahead, the performer brings them to you. Ask the venue which performers it covers.'),
     '飲み放題（無限暢飲）': ('All-you-can-drink (nomihodai)', ''),
     'サプライズバースデー（生日驚喜）': ('Surprise birthday', 'You can take a commemorative photo on stage.'),
    }
    _EAG_CSRC = {'預約頁': 'Booking page', '特商法頁': 'Legal notice page'}
    _EAG_CWHEN = {'來店日 6 天前為止': 'Up to 6 days before your visit', '來店日 5 天前至 2 天前': '5 to 2 days before',
                  '來店日 3 天前為止': 'Up to 3 days before', '前一天與當天': 'The day before, and on the day'}
    _EAG_HOURS = {'首頁': ('Homepage', '18:00 to 1:00'), '頁尾（每頁都有）': ('Footer (on every page)', 'Mon to Sun, 18:00 to 0:45'),
                  'Access 頁': ('Access page', '18:30 to 1:00 the next morning')}
    _EAG_SHOW = {
     '表演類型': ('Type of show',
        "The official site says it ranges from classic burlesque stage shows, pole dance and oiran (courtesan-style) numbers to pop idol-style stage shows; "
        'the recruiting page is also looking for female singers and aerial performers'),
     '舞台': ('The stage',
        'The official site stresses that it has more costumes than any other show venue, with a big screen, sets and a moving stage'),
     '一晚三部': ('Three shows a night',
        "Show 1 18:30 to 19:50, Show 2 20:30 to 22:00, Show 3 22:40 to 24:45, with doors opening 30 minutes before each; "
        "the official site doesn't say how many parts each show has or how long the performance itself runs"),
     '表演者': ('Performers',
        "The official site lists about 30 performers; it doesn't say how many appear in each show"),
     '觀眾可以做什麼': ('What the audience can do',
        'Most plans come with a glow stick. The oshi plan (推しプラン, called the bromide plan on the plans page) is ¥3,000 extra, and the performer you pick '
        'brings 3 photo cards to your seat; the surprise birthday is ¥2,000 extra and lets you take a commemorative photo on stage'),
     '拍照': ('Photos',
        "The official site doesn't ban photos outright: within common sense you can shoot, and portrait rights aren't enforced. What's explicitly banned is "
        'low-angle shots, shots of specific body parts and streaming a whole number; ignore staff and you may be asked to leave with no refund'),
     '適合誰': ('Who goes',
        'The official site says that besides groups, plenty of people come alone, as couples or as women; menus are in English, Korean and Chinese, '
        'and the booking system has a Traditional Chinese version'),
     '11、12 月的主題日': ('Theme days in November and December',
        'Nov 24: 15th-anniversary nurse theme; Nov 25 to 26, Nov 29 and Dec 6 to 8: school uniform theme; Dec 1 to 2: sportswear; Dec 14: Santa costumes. '
        "Booking for Dec 22 onward hadn't opened on the official site yet"),
    }
    _EAG_SHOW_NOTE = ("The official homepage says 'limited time: all seats ¥6,000 for Show 1', while the plans page lists the normal plan at ¥8,500. "
                      'The two pages disagree, so go by the price shown in the booking system.')
    _EAG_SRC = {'63 ANGEL 官網': '63 ANGEL official site', '方案頁': 'Plans page', '拍照指引': 'Photo guideline',
                '訂位頁活動一覽': 'Events list on the booking page'}
    # 心得：中文標題 → (英文標題, 英文摘要)。「台灣觀眾很多」只對台灣讀者有意義，不翻。
    _EAG_SKIP_VOICE = {'台灣觀眾很多'}
    _EAG_VOICE = {
     '開演前': ('Before the show',
        'Between doors opening and the start, dancers walk around greeting the audience; people who bought photo add-ons get their photos then and can chat a little'),
     '小費怎麼給': ('How tipping works',
        'Around the end of the show you raise your hand and staff swap cash for tip notes: several posts say ¥1,000 gets you 10, one says 5. '
        'You hand them straight to the dancer you like, and you can take a photo with dancers without tipping'),
     '哪段不能拍': ("Which parts you can't film",
        "The MC says at the start that you can film and post, but a few numbers are off limits: subtitles come up on the screen and staff hold up signs. "
        'One person says the banned parts are the sexier ones, with stripping'),
     '尺度': ('How far it goes',
        'People who have been say some numbers involve taking clothes off, but there is no nudity: at most, tops come off down to nipple covers. '
        "Dancers may touch the audience, but the audience can't touch the dancers"),
     '女生、情侶去': ('Women and couples',
        'Several women and couples wrote that they felt at ease, and one woman said she enjoyed it more than her boyfriend did; '
        "others point out it's a sexy show by nature, so don't push a partner who doesn't want to go"),
     '首次來店貼紙': ('First-timer sticker',
        'First-timers get a sticker (in several languages); one reply says wearing it makes you more likely to be picked for interaction on stage, '
        'and audience members are invited on stage at the end'),
     '三部不一樣': ('The three shows differ',
        "One person says the three shows have different programs, and the later the show, the longer it runs, with more time to chat and take photos with dancers; "
        "to see what's on, check the dancers' own Instagram or X"),
     '座位與訂位': ('Seats and booking',
        'It is often full, and one person saw tourists turned away at the door, so book on the official site first. The room is small, so even the back row '
        'has a decent view; with the budget, one reply recommends the front row by the stage. Seats near the stage get splashed with water in one number, '
        'so keep your phone put away'),
    }
    _EAG_VOICE_NOTE = {'整理到的心得裡沒有人提到被推銷加點。': 'None of the reviews we found mention being pushed to order more.'}
    _EAG_VS = {
     '地址': ('Address', 'B2F, Roppongi Nittaku Building, 3-8-15 Roppongi', '7F, Roppongi Urban Building, 7-13-2 Roppongi'),
     '場次': ('Shows', '3 shows: 18:30 / 20:30 / 22:40', 'Main shows 19:30 / 22:00, mini shows 21:15 / 23:30'),
     '結束': ('Last show ends', '24:45 at the latest', '24:30'),
     '指定座位': ('Choose your seat', 'Some plans (members only)', 'No'),
     '取消': ('Cancellation', "The official site's two pages contradict each other; the strictest is 100% on the day",
              'The KKday page says free cancellation up to 4 days before'),
     '年齡': ('Age', 'No one under 20', '20 and over, bring ID'),
    }
    _EAG_VS_SKIP = {'賣票平台'}   # 中文列的是官網與 Klook，英文頁不提 Klook
    _EAG_UN = {
     '最近車站與出口': ('Nearest station and exit',
        "The official Access page only gives the address and phone number, not which station or exit to use, so we don't fill it in."),
     '營業時間以哪一頁為準': ('Which opening hours are right',
        'The homepage, the footer and the Access page give three versions; not confirmed with the venue.'),
     '取消費用的中間級距': ('The middle cancellation tier',
        'The booking page says 50% from 5 to 2 days before, the legal notice page says 50% up to 3 days before; they contradict each other.'),
     '63 ANGEL 與 Burlesque Annex YAVAY 是不是同一個經營者': ('Whether 63 ANGEL and Burlesque Annex YAVAY are run by the same company',
        "Both use the Burlesque name, but their addresses and show times are completely different. Neither explains the relationship officially, "
        'so we only list the facts.'),
     '螢光棒實際怎麼發、現場有沒有人用': ('How glow sticks are handed out, and whether anyone uses them',
        "The official site lists a 'glowing stick' (光る棒) in the five front-row plans, and web archives show it has said so since at least May 2024. "
        "But it doesn't say how they're handed out or whether they're a gift or a loan, and the booking page never mentions them. "
        'There is no other source to fill this in.'),
    }
    _cs0e = json.load(open('churasun6.json', encoding='utf-8')) if os.path.exists('churasun6.json') else None
    # 中文 FAQ 題目 → 英文 (題目, 答案)。Klook 那題與台灣場那題不翻。
    _eag_min = min(AG['plans'], key=lambda p: p['p'])
    _eag_norm = next((p for p in AG['plans'] if p['n'].startswith('ノーマル')), None)
    _EAG_FAQ = {
     '63 ANGEL 一個人可以去嗎？': ('Can I go to 63 ANGEL alone?',
        'Yes. The official site says that besides groups, many people come alone, as couples or as women. '
        'No one under 20 is admitted; that line appears on every page of the official site.'),
     '最便宜的方案是哪個？': ("What's the cheapest plan?",
        f"The cheapest listed plan is the girls' night plan (女子会プラン) at ¥{_eag_min['p']:,}, but the conditions are strict: women-only groups "
        "(one man in the group and it doesn't apply), regular seats only, not on cast event days or Fridays and Saturdays, and only Show 1. "
        + (f"Otherwise the cheapest is the normal plan at ¥{_eag_norm['p']:,}, with one drink." if _eag_norm else '')),
     '票價之外還要付服務費或席料嗎？': ('Is there a service charge or seat charge on top?',
        "No. The official legal notice page lists 'costs other than the price, such as shipping and consumption tax' as 'none' (なし). "
        "Many places around Roppongi add a cover charge (チャージ); this venue's official notice says it doesn't. "
        'Extra drinks, champagne and add-ons are of course charged separately.'),
     '可以指定座位嗎？': ('Can I choose my seat?',
        "It depends on the plan. You can't with the normal or girls' night plans. The do-hakuryoku, super do-hakuryoku, premium and front-row plans "
        "let you choose, but you need to register as a member first. VIP sofa seats can't be booked online at all, only by phone."),
     '取消要付多少錢？': ('How much does it cost to cancel?',
        "The official site's two pages disagree. The booking page says 30% up to 6 days before, 50% from 5 to 2 days before, and 100% the day before "
        'and on the day; the legal notice page says 30% up to 6 days before, 50% up to 3 days before, and 100% the day before and on the day. '
        "The legal notice page also says there are no refunds for cancellations after you've applied to pay by card, or if you don't show up. "
        "The middle tier doesn't match, so we don't pick one as correct; to change your date, call the venue."),
     '店裡可以拍照嗎？': ('Can I take photos inside?',
        "The official notice bans photos and video from a 'low angle', not all photos, but there are also posted rules and a photo guideline in the venue. "
        'If you ignore staff you may be asked to leave with no refund for food and drink, and serious offenders are banned for good.'),
     '不會日文可以嗎？': ("Do I need to speak Japanese?",
        "The official site says the venue has menus in English, Korean and Chinese. The site has a language switcher in the bottom right, "
        "but it's a Google Translate plugin, not an official translation, so check prices and cancellation rules against the Japanese."),
    }
    if _cs0e and _cs0e.get('age') == '未滿 20 歲不得入場':
        _EAG_FAQ['沖繩也有 63 ANGEL 嗎？'] = ('Is there a 63 ANGEL in Okinawa?',
            "The Roppongi 63 ANGEL official site lists an Okinawa venue among its related links: Churasun6 (ちゅらさん6) in Naha, "
            f"open {_cs0e['hours'].replace(' ～ ', ' to ')}, no one under 20 admitted. It's run by {_cs0e['operator']}, a different company from Roppongi; "
            "performers from the two appear at each other's shows, but neither officially explains how the companies are related. "
            "Plans, prices and cancellation rules are separate, so don't apply Roppongi's.")
    _EAG_FAQ['大阪有 63 ANGEL 嗎？'] = ('Is there a 63 ANGEL in Osaka?',
        "The 63 ANGEL official site doesn't list an Osaka venue. In Kitashinchi, Osaka, there's a venue also called Burlesque (バーレスク大阪), "
        "but neither official site mentions the other, and their prices, show times and booking are separate."
        + (' Sakuragawa in Osaka also has Splash, with no time limit.' if os.path.exists('splash.json') else ''))
    _EAG_FAQ_SKIP = {'官網訂還是 Klook 訂？', '63 ANGEL 會來台灣嗎？'}

    _eag_src = {k: v for k, v in AG.items() if k not in ('checked', 'klook', 'talents')}
    _eag_src['voices'] = {k: v for k, v in (AG.get('voices') or {}).items() if k != 'checked'}
    _eag_src['limited'] = {k: v for k, v in (AG.get('limited') or {}).items() if k != 'checked'}
    _eag_faqzh = [[q, a] for q, a in ag_faq if q not in _EAG_FAQ_SKIP]
    _eag_h = hashlib.sha1(json.dumps([_eag_src, _eag_faqzh], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eag_h != _EAG_OF:
        _en_todo.append(f'63 ANGEL：angel63.json 或中文 FAQ 改過（新雜湊 {_eag_h}），對照英文更新後改 _EAG_OF')

    def _eag_get(d, k, where):
        x = d.get(k)
        if x is None:
            _en_todo.append(f'63 ANGEL：{where}「{k}」沒有英文，英文頁先不放這一項')
        return x

    _eag_showh = AG['shows']['head']
    _eag_shows = ('<div class="tw narrow"><table><tr>'
                  + ''.join(f'<th>{_e(_EAG_SHOWHEAD.get(h, h))}</th>' for h in _eag_showh) + '</tr>'
                  + ''.join(f'<tr><td class="nm"><b>{_e(_EAG_SHOWHEAD.get(r[0], r[0]))}</b></td>'
                            + ''.join(f'<td class="nm">{_e(c)}</td>' for c in r[1:]) + '</tr>'
                            for r in AG['shows']['rows'] if r[0] in _EAG_SHOWHEAD)
                  + '</table></div>')

    _eag_plans = ''
    for p in sorted(AG['plans'], key=lambda x: x['p']):
        x = _eag_get(_EAG_PLAN, p['n'], '方案')
        if not x:
            continue
        _eag_plans += (f'<tr><td class="nm"><b>{_e(x[0])}</b><br><small>{_eag_ja(p["n"])}</small></td>'
                       f'<td class="win"><b>¥{p["p"]:,}</b></td><td>{_e(x[1])}</td>'
                       f'<td class="nm"><small>{_e(x[2])}</small></td><td><small>{_e(x[3]) or "　"}</small></td></tr>')

    _eag_vip = ''.join(f'<li>{_e(v)}</li>' for v in (_eag_get(_EAG_VIP, x, 'VIP') for x in AG['vip']['points']) if v)
    _eag_opt = ''
    for o in AG['options']:
        x = _eag_get(_EAG_OPT, o[0], '加購')
        if x:
            _eag_opt += (f'<tr><td class="nm"><b>{_e(x[0])}</b></td><td class="nm">+¥{o[1]:,}</td>'
                         f'<td><small>{_e(x[1]) or "　"}</small></td></tr>')
    _eag_cancel = ''.join(
        f'<tr><td class="nm"><small>{_e(_EAG_CSRC[r[0]])}</small></td><td>{_e(_EAG_CWHEN[r[1]])}</td>'
        f'<td class="lose"><b>{_e(r[2])}</b></td></tr>'
        for r in AG['cancel']['rows'] if r[0] in _EAG_CSRC and r[1] in _EAG_CWHEN)
    _eag_hours = ''.join(
        f'<tr><td class="nm"><small>{_e(_EAG_HOURS[r[0]][0])}</small></td><td class="nm">{_e(_EAG_HOURS[r[0]][1])}</td></tr>'
        for r in AG['hours_conflict']['rows'] if _eag_get(_EAG_HOURS, r[0], '營業時間'))

    _eag_show = ''
    _sh = AG.get('show') or {}
    if _sh.get('items'):
        _its = [(_eag_get(_EAG_SHOW, t, '表演內容')) for t, d in _sh['items']]
        _eag_show = ('<h2>The show: how the official site describes it</h2><div class="tldr"><ul>'
                     + ''.join(f'<li><b>{_e(x[0])}.</b> {_e(x[1])}.</li>' for x in _its if x)
                     + '</ul></div>'
                     + (f'<p class="disc">{_e(_EAG_SHOW_NOTE)}</p>' if _sh.get('note') else '')
                     + ('<p class="disc">Sources (in Japanese): ' + ', '.join(
                         _eag_lk(u, _EAG_SRC.get(n, n)) for n, u in _sh.get('src', [])) + '</p>' if _sh.get('src') else ''))

    _vo = AG.get('voices') or {}
    _eag_voice = ''
    if _vo.get('items'):
        _vl = ''
        for it in _vo['items']:
            if it['t'] in _EAG_SKIP_VOICE:
                continue
            x = _eag_get(_EAG_VOICE, it['t'], '心得')
            if not x:
                continue
            _vl += (f'<li><b>{_e(x[0])}.</b> {_e(x[1])}.'
                    + ''.join(f' <a class="vref" href="{_e(u)}" target="_blank" rel="nofollow noopener" hreflang="zh">'
                              f'{_e(n)} {_e(d)} (in Chinese)</a>' if n in ('PTT', 'Dcard') else
                              f' <a class="vref" href="{_e(u)}" target="_blank" rel="nofollow noopener">{_e(n)} {_e(d)}</a>'
                              for n, u, d in it.get('refs', []))
                    + '</li>')
        _vn = _EAG_VOICE_NOTE.get(_vo.get('note', ''), '')
        if _vo.get('note') and not _vn:
            _en_todo.append('63 ANGEL：心得的 note 沒有英文')
        _eag_allzh = all(n in ('PTT', 'Dcard') for it in _vo['items'] if it['t'] not in _EAG_SKIP_VOICE for n, u, d in it.get('refs', []))
        _eag_voice = ('<h2>What visitors say</h2>'
                      "<p class=\"lede\">A summary of first-hand reviews posted online, not the venue's own claims, and everyone's night is different. "
                      + ('The original posts are in Chinese' if _eag_allzh else 'Most of the original posts are in Chinese')
                      + '; each point links to the post and its date.</p>'
                      f'<div class="tldr"><ul>{_vl}</ul></div>'
                      + (f'<p class="disc">{_e(_vn)}</p>' if _vn else '')
                      + f'<p class="disc">Summarized on {_vo.get("checked", "")}.</p>')

    _eag_vs = ('<div class="tw"><table><tr><th>　</th><th>63 ANGEL</th><th>Burlesque Annex YAVAY</th></tr>'
               + ''.join(f'<tr><td class="nm"><b>{_e(x[0])}</b></td><td><small>{_e(x[1])}</small></td><td><small>{_e(x[2])}</small></td></tr>'
                         for x in (_eag_get(_EAG_VS, r[0], '兩家比較') for r in AG['vs']['rows'] if r[0] not in _EAG_VS_SKIP) if x)
               + '</table></div>')
    _eag_un = ''.join(f'<li><b>{_e(x[0])}:</b> {_e(x[1])}</li>'
                      for x in (_eag_get(_EAG_UN, u['what'], '查不到') for u in AG['unverified']) if x)

    _eag_faq = []
    for q, a in ag_faq:
        if q in _EAG_FAQ_SKIP:
            continue
        x = _eag_get(_EAG_FAQ, q, 'FAQ')
        if x:
            _eag_faq.append(x)
    _eag_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _eag_faq]}, ensure_ascii=False)

    # KKday：名字很像的另一家（Burlesque Annex YAVAY）
    _EAG_KK = {550004: ('Burlesque Annex YAVAY', '7F, 7-13-2 Roppongi', 'A different venue: don\'t mix them up')}
    _eag_kk = []
    for it in AG['tickets']['items']:
        if it.get('provider') != 'kkday':
            continue
        x = _EAG_KK.get(it['id'])
        if not x:
            _en_todo.append(f'63 ANGEL：KKday 商品 {it["id"]} 沒有英文名稱')
            continue
        _eag_kk.append({'provider': 'kkday', 'id': it['id'], 'url': f'https://www.kkday.com/en/product/{it["id"]}',
                        'name': x[0], 'area': x[1], 'note': x[2]})
    _eag_ad = adbox_tickets(_eag_kk, 'en_tokyo/63angel', 'A different venue with a similar name',
                            "This isn't 63 ANGEL. Search for a Roppongi burlesque show and it's easy to book this one by mistake.",
                            "Prices are only shown on KKday; this page doesn't list them.", en=True)

    _eag_tel = AG['tel']
    _eag_tel_intl = '+81 ' + _eag_tel[1:] if _eag_tel.startswith('0') else _eag_tel
    _eag_addr_ja = '〒106-0032 東京都港区六本木3-8-15 六本木日拓ビル B2F'
    _eag_addr_en = 'B2F, Roppongi Nittaku Building, 3-8-15 Roppongi, Minato-ku, Tokyo 106-0032'

    def _eag_to(zh, label, fallback):
        """有英文版就連過去，沒有就只寫名稱"""
        u = EN_PAGES.get(zh)
        return f'<a href="{U(u)}">{_e(label)}</a>' if u else _e(fallback)

    _eag_tal = AG.get('talents')
    _eag_tbuf = ''
    if _eag_tal and EN_PAGES.get('/tokyo/63angel/talents/'):
        _eag_tbuf += (f'<div class="tbuf">The official site currently lists <b>{len(_eag_tal["items"])} performers</b>, '
                      'and the line-up and theme change every day. '
                      f'<a href="{U(EN_PAGES["/tokyo/63angel/talents/"])}">See who they are and their social accounts</a>.</div>')
    if _cs0e:
        _eag_tbuf += ('<div class="tbuf">In Okinawa, Naha has a venue that the 63 ANGEL official site links to: '
                      + _eag_to('/okinawa/churasun6/', 'Churasun6 (ちゅらさん6): seat plans and cancellation', 'Churasun6 (ちゅらさん6)')
                      + " (it's run by a different company from Roppongi, so its rules are separate).</div>")
    if os.path.exists('burlesque-osaka.json'):
        _eag_tbuf += ("<div class=\"tbuf\">In Osaka, the 63 ANGEL official site doesn't list a venue; Kitashinchi has "
                      + _eag_to('/osaka/burlesque/', 'Burlesque Osaka', 'Burlesque Osaka')
                      + ", which also uses the Burlesque name (neither official site mentions the other)"
                      + (', and Sakuragawa has <a href="' + U('/en/osaka/splash/') + '">Splash</a>, with no time limit'
                         if os.path.exists('splash.json') and '/osaka/splash/' in EN_PAGES else '')
                      + '.</div>')
    if os.path.exists('nagoya-shows.json'):
        _eag_tbuf += ('<div class="tbuf">In Nagoya, Sakae has two shows of the same kind: '
                      + _eag_to('/nagoya/burlesque/', 'NAGOYA de SHOW! and BARLESQUE NAGOYA', 'NAGOYA de SHOW! and BARLESQUE NAGOYA')
                      + ' (neither official site mentions 63 ANGEL).</div>')

    # 同一棟樓的 SUPER SPARK：數字從兩邊的 json 算
    _eag_ss = ''
    if 'SS' in globals():
        def _rng(ps):
            return f'¥{min(ps):,} to ¥{max(ps):,}'
        _ag_reg = [p['p'] for p in AG['plans'] if p['n'] != '女子会プラン']
        _ss_reg = [p['p'] for p in SS['plans'] if p['n'] != '女子会プラン']
        _ag_jk = [p['p'] for p in AG['plans'] if p['n'] == '女子会プラン']
        _ss_jk = [p['p'] for p in SS['plans'] if p['n'] == '女子会プラン']
        _ag_st = next((r[1:] for r in AG['shows']['rows'] if r[0] == '演出開始'), [])
        _ss_st = next((r[1:] for r in SS['shows']['rows'] if r[0] == '演出開始'), [])
        _ss_en = EN_PAGES.get('/tokyo/superspark/')
        _eag_ss = ('<h2>Same building, B1: SUPER SPARK TOKYO</h2>'
                   '<p class="lede">In the Roppongi Nittaku Building, 63 ANGEL is on B2F and SUPER SPARK TOKYO on B1, and the 63 ANGEL site lists it among its related links. '
                   "Pricing, booking and cancellation rules are different, so check which one you're booking.</p>"
                   '<div class="tw"><table><tr><th>　</th><th>63 ANGEL</th><th>SUPER SPARK TOKYO</th></tr>'
                   '<tr><td class="nm"><b>Floor</b></td><td class="nm">B2F</td><td class="nm">B1</td></tr>'
                   f'<tr><td class="nm"><b>Shows start</b></td><td class="nm">{" / ".join(_ag_st)}</td><td class="nm">{" / ".join(_ss_st)}</td></tr>'
                   f'<tr><td class="nm"><b>Regular seats</b></td><td class="nm">{_rng(_ag_reg)}<br><small style="color:var(--dim)">1 drink included</small></td>'
                   f'<td class="nm">{_rng(_ss_reg)}<br><small style="color:var(--dim)">2 drinks + tip credit included</small></td></tr>'
                   + (f"<tr><td class=\"nm\"><b>Girls' night plan</b></td><td class=\"nm\">¥{_ag_jk[0]:,}<br><small style=\"color:var(--dim)\">Women-only groups, Show 1 only</small></td>"
                      f'<td class="nm">¥{_ss_jk[0]:,}<br><small style="color:var(--dim)">Conditions not stated officially</small></td></tr>' if _ag_jk and _ss_jk else '')
                   + '<tr><td class="nm"><b>Booking</b></td><td class="nm">Online or by phone</td><td class="nm">Online only</td></tr>'
                   '<tr><td class="nm"><b>Cancellation</b></td><td class="nm">30% from 6 days before, 100% the day before and on the day<br>'
                   '<small style="color:var(--dim)">The middle tier differs between two official pages</small></td>'
                   '<td class="nm">Only says 100% the day before and on the day</td></tr>'
                   '<tr><td class="nm"><b>Age</b></td><td class="nm">No one under 20</td><td class="nm dimcell">Not stated officially</td></tr>'
                   f'<tr><td class="nm"><b>Operator</b></td><td class="nm">Cooper.Wonder.Land</td><td class="nm">{_e(SS["operator"])}</td></tr>'
                   '</table></div>'
                   '<p class="disc">Both columns come from each venue\'s official site.'
                   + (f' Plan details for SUPER SPARK and what we couldn\'t confirm are on <a href="{U(_ss_en)}">the SUPER SPARK page</a>.' if _ss_en else '')
                   + '</p>')

    _eag_more = [(u, t) for u, t in _EN_NAV] + [(u, t) for g, u, t in EN_HUB
                 if g == 'Shows and entertainment' and u.count('/') == 4]
    _eag_more = list(dict.fromkeys(x for x in _eag_more if x[0] not in ('/en/tokyo/63angel/', '/en/tokyo/63angel/talents/')))

    write('en/tokyo/63angel/index.html',
      en_head('63 ANGEL (formerly Burlesque Tokyo), Roppongi: Seat Plans, Prices and Cancellation Rules',
              f'ROKUSAN ANGEL (formerly Burlesque Tokyo) in Roppongi: seat plans from ¥{_eag_min["p"]:,} to ¥{max(p["p"] for p in AG["plans"]):,}, '
              f'VIP sofas at ¥{AG["vip"]["p"]:,}, show times, add-ons, photo rules, and the cancellation rules, which differ between two official pages. '
              'No one under 20.',
              '/tokyo/63angel/', '<script type="application/ld+json">' + _eag_ld + '</script>')
      + en_topnav('/tokyo/63angel/')
      + lang_toggle('/tokyo/63angel/', 'en')
      + '<h1>63 ANGEL (formerly Burlesque Tokyo): what to know before you book</h1>'
      + f'<p class="lede">ROKUSAN ANGEL, or 63 ANGEL ({_eag_ja(AG["jp"])}), was formerly called Burlesque Tokyo ({_eag_ja("バーレスク東京")}). '
        "It's a show club in a Roppongi basement with three shows a night. Everything below quotes the official site; "
        "prices and rules don't come from blog summaries.</p>"
      + '<div class="today">'
        f'<div class="tday">From the official site, checked {AG["checked"]} · No one under 20</div>'
        "<div class=\"tans\">The strictest cancellation fee is <b>100% on the day</b>, and two official pages disagree</div>"
        "<div class=\"tsub\">The booking page says '50% from 5 to 2 days before', the legal notice page says '50% up to 3 days before', "
        "so the middle tier doesn't match. The legal notice page also says 'no refunds after card payment or for no-shows', which looks like "
        'a different rule again from the percentage tiers. Fix your plans before booking, and call to change dates.</div>'
        + _eag_tbuf + '</div>'
      + _eag_show
      + '<h2>Show times</h2>' + _eag_shows
      + '<p class="disc">Times from the official SHOW SCHEDULE. Each show runs about 1 hour 20 minutes to 2 hours.</p>'
      + '<h2>Seat plans and prices</h2>'
      + '<div class="tw"><table><tr><th>Plan</th><th>Price</th><th>Includes</th><th>Choose your seat</th><th>Conditions</th></tr>'
      + _eag_plans + '</table></div>'
      + ('<p class="disc">The glow stick in the table is listed as it appears in the official plan details: only the five front-row plans include one, '
         "not the normal or girls' night plans. The official site only says it's included; it doesn't say whether it's handed out on entry, "
         'picked up by you or lent for the night, and the booking page never mentions it. People who have been report seeing few people using them, '
         "even in the front rows. It's listed here as the official site lists it, with no guarantee you'll get or use one.</p>"
         if AG.get('plans_note') else '')
      + "<p class=\"disc\">When we checked, the official homepage had two limited-time notices: all seats ¥6,000 for Show 1 only "
        f"({_eag_ja('1 部のみ全席 6,000 円')}) and a super girls' night plan at ¥3,000 ({_eag_ja('スーパー女子会プラン 3,000 円')}). "
        'Notices like these change, so look at the homepage yourself before you go.</p>'
      + f'<h2>VIP sofa seats: ¥{AG["vip"]["p"]:,} per person</h2>'
      + f'<blockquote class="q"><span lang="ja">{_e(AG["vip"]["quote"])}</span><br>'
        "(Online booking isn't available. Please call the venue to book.)"
        f'<cite>{_eag_lk(AG["system"], "ROKUSAN ANGEL official site: System")}</cite></blockquote>'
      + f'<ul class="lede">{_eag_vip}</ul>'
      + '<h2>Add-ons</h2>'
      + '<div class="tw narrow"><table><tr><th>Item</th><th>Extra</th><th>Details</th></tr>' + _eag_opt + '</table></div>'
      + '<h2>Cancellation: the two official pages say different things</h2>'
      + '<div class="tw narrow"><table><tr><th>Source</th><th>When you cancel</th><th>Fee</th></tr>' + _eag_cancel + '</table></div>'
      + f'<blockquote class="q"><span lang="ja">{_e(AG["cancel"]["extra_quote"])}</span>'
        f'<cite>{_eag_lk(AG["tokutei"], "ROKUSAN ANGEL official site: notice under the Act on Specified Commercial Transactions")}</cite></blockquote>'
      + "<p class=\"lede\">The legal notice page also says: no refunds for cancellations after you've applied to pay by credit card, or if you don't show up.</p>"
      + "<p class=\"lede\"><b>The middle tier doesn't match between the two pages, and 'no refunds after card payment' doesn't seem to fit the percentage tiers either. "
        "We don't pick a version here. To change or cancel, call the venue directly rather than working it out from summaries online.</b></p>"
      + '<h2>House rules</h2>'
      + f'<blockquote class="q"><span lang="ja">{_e(AG["rules"]["photo_quote"])}</span>'
        f'<cite>{_eag_lk(AG["rules"]["src"], "ROKUSAN ANGEL official homepage: in-venue photo rules (collapsed section near the bottom)")}</cite></blockquote>'
      + "<p class=\"lede\">The official site bans photos and video taken from a 'low angle'. If you ignore staff warnings you may be asked to leave, "
        'with no refund for food and drink, and serious offenders are banned for good. The venue also has posted rules, and a guideline on photographing '
        'the stage set and performers.</p>'
      + ('<p class="disc">The guideline on photographing the stage set and performers is an image on the official site: '
         + _eag_lk(AG['rules']['guideline'], 'guideline (PNG, in Japanese)') + '</p>' if AG['rules'].get('guideline') else '')
      + '<h2>Language</h2>'
      + "<p class=\"lede\">The official site has a switcher in the bottom right for English, Simplified Chinese, Traditional Chinese and Korean, but it's a Google "
        'Translate plugin, not a separately written version. For prices and cancellation rules, switch back to the Japanese original and check again.</p>'
      + '<p class="disc">The official site says the venue has menus in English, Korean and Chinese.</p>'
      + '<h2>Booking</h2>'
      + "<p class=\"lede\">Roppongi has two burlesque shows with easily confused names, sold in different places. Search for a Roppongi burlesque show "
        "and it's easy to end up booking the other one, so both are listed here.</p>"
      + '<div class="cities">'
        f'<a class="ct" href="{_e(AG["booking"])}" rel="nofollow noopener" target="_blank" hreflang="ja">'
        f'<b>{_e(AG["name"])} official booking</b><s>In Japanese, membership required · no commission for this site</s><u>All plans</u></a></div>'
      + _eag_ad
      + '<h3>How the two differ (where people book the wrong one)</h3>' + _eag_vs
      + "<p class=\"disc\">The right-hand column's show times, cancellation and age rules come from the KKday product page (product 550004): "
        "those are the platform's and supplier's terms, not the venue's official site. Neither venue says whether they're run by the same company.</p>"
      + _eag_voice
      + '<h2>Address and basics</h2><div class="tldr"><ul>'
        f'<li><b>Address.</b> {_e(_eag_addr_en)}. In Japanese, to show a taxi driver: <span lang="ja">{_e(_eag_addr_ja)}</span>. '
        f'<a href="https://www.google.com/maps/search/?api=1&query={urllib.parse.quote("東京都港区六本木3-8-15 ROKUSAN ANGEL", safe="")}" '
        'target="_blank" rel="nofollow noopener">📍 Open in Google Maps</a></li>'
        f'<li><b>Phone.</b> {_eag_tel} ({_eag_tel_intl} from outside Japan). Phone bookings from 16:30. To change the number of people, call; '
        'the official site says calls are taken 17:00 to 26:00 (2:00 the next morning).</li>'
        '<li><b>Age.</b> No one under 20 is admitted.</li>'
        f'<li><b>Operator.</b> <span lang="ja">{_e(AG["operator"])}</span></li>'
        '<li><b>Payment.</b> Online bookings are paid by credit card on the day you book. '
        'The official legal notice gives a price range of ¥4,800 to ¥3,000,000.</li>'
        f'<li><b>Official.</b> {_eag_lk(AG["site"], AG["name"] + " official site")} · {_eag_lk(AG["booking"], "online booking")} (both in Japanese)</li>'
        '</ul></div>'
      + '<h3>The official site gives three different opening hours</h3>'
      + '<div class="tw narrow"><table><tr><th>Source</th><th>Hours given</th></tr>' + _eag_hours + '</table></div>'
      + "<p class=\"disc\">The three don't match, and we don't pick one. What matters for your plans is the show times, which have only one version, listed above.</p>"
      + _en_venue_stay('tokyo/63angel')
      + "<h2>What we couldn't confirm</h2><div class=\"tldr\"><ul>" + _eag_un + '</ul></div>'
      + faq_visible(_eag_faq, 'FAQ')
      + _eag_ss
      + ('<h2>More nights out</h2><div class="cities">'
         + ''.join(f'<a class="ct" href="{U(u)}"><b>{_e(t)}</b></a>' for u, t in _eag_more) + '</div>')
      + f'<p class="disc">Based on the 63 ANGEL official site, checked {AG["checked"]}. Prices, show times and rules can change, and limited-time deals '
        'change even more often, so check the official site before you go. '
        'This page is an independent summary of public information and has no connection with the venue.</p>'
      + en_foot(bool(_eag_ad)))
    pages.append(('/en/tokyo/63angel/', 0.6))
