# page: /japan-keiba/ | Horse racing: admission, betting and the Arima Kinen | Shows and entertainment
# 賽馬英文版。資料同 keiba.json；英文翻譯放在這個檔：G1 以 ja 名稱、其他以中文 name（各段分開）對應。
# 注意：gen.py 的歌舞伎區塊與賽馬區塊都用 KB 這個變數名，這裡自己讀 keiba.json，不用 KB。
# _EKE_OF 是翻譯當時 keiba.json（不含 checked、tw_law）的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _EKE_OF 換成建置印出的新雜湊。
# 英文頁不放台灣刑法那一題（tw_law）；只寫規定和買法，不寫預測。
if os.path.exists('keiba.json'):
    _EKE = json.load(open('keiba.json', encoding='utf-8'))
    _EKE_OF = 'c6c095cc'
    _eke_h = hashlib.sha1(json.dumps({k: v for k, v in _EKE.items() if k not in ('checked', 'tw_law')}, ensure_ascii=False,
                                     sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eke_h != _EKE_OF:
        _en_todo.append(f'賽馬：keiba.json 改過（新雜湊 {_eke_h}），對照英文（G1、入場、規定、買法）更新後改 _EKE_OF')

    # G1：ja → (英文賽名, 英文賽程距離, 英文 fee_note)
    _EKE_G1 = {
        'ジャパンカップ': ('Japan Cup', 'Turf 2,400m', ''),
        'チャンピオンズカップ': ('Champions Cup', 'Dirt 1,800m', ''),
        '阪神ジュベナイルフィリーズ': ('Hanshin Juvenile Fillies', 'Turf 1,600m (outer course)', ''),
        '朝日杯フューチュリティステークス': ('Asahi Hai Futurity Stakes', 'Turf 1,600m (outer course)', ''),
        '中山大障害・ホープフルステークス': ('Nakayama Daishogai and Hopeful Stakes', 'Hopeful Stakes: turf 2,000m',
                                   'Admission tickets are also sold at the gate on the day'),
        '有馬記念': ('Arima Kinen', 'Turf 2,500m', ''),
    }
    _EKE_VENUE = {'東京競馬場': 'Tokyo Racecourse', '中山競馬場': 'Nakayama Racecourse', '中京競馬場': 'Chukyo Racecourse',
                  '阪神競馬場': 'Hanshin Racecourse', '京都競馬場': 'Kyoto Racecourse'}
    _EKE_RACE = {'有馬記念': 'Arima Kinen'}
    _EKE_NEXT_NOTE = {"JRA 2027 年開催日割表，要經農林水產大臣認可才正式確定":
                      "from JRA's 2027 racing calendar, which becomes final only once the Minister of Agriculture, Forestry and Fisheries approves it"}
    # 各段清單：段名 → {中文 name → (英文 name, 英文 text, 出處標籤, 出處 2 標籤)}
    _EKE_TX = {
        'jc': {
            '只有網路買到票的人能進場': ('Only people with tickets bought online can get in',
                "On Japan Cup day, only people who bought a reserved seat or admission ticket online can enter; the racecourse doesn't sell "
                'same-day admission.', None, None),
            '入場券 1,000 円、80,000 張': ('Admission ¥1,000, 80,000 tickets',
                '¥1,000 per person, sold online only, with a cap on how many people can enter in each time slot.', None, None),
            '剩下的票 11/25 18:00 起賣到當天 15:00': ('Remaining tickets from Nov 25, 18:00 until 15:00 on race day',
                'Any reserved seats or admission tickets left can be bought online until 15:00 on the day.', None, None),
            '回數券不能用': ("Multi-entry tickets aren't valid",
                "JRA's multi-entry racecourse admission tickets, and the emergency admission tickets issued when racing was cancelled on "
                "Feb 7, 2026, can't be used that day.", None, None),
        },
        'arima': {
            '只有網路買到票的人能進場': ('Only people with tickets bought online can get in',
                'On Arima Kinen day, only people who bought a reserved seat or admission ticket online can enter. No admission tickets are '
                'sold at the gate that day (they are on the other days of the 5th Nakayama meeting).', None, None),
            '入場券 1,000 円、50,000 名': ('Admission ¥1,000, for 50,000 people',
                'Entry is split into 15 time slots, from slot 1 at 7:30 (1,000 people) to slot 15 at 10:00 (6,000 people).', 'Entry times (PDF)', None),
            '指定席一人最多 2 席': ('Up to 2 reserved seats per person',
                'On Dec 26 and 27, each person can buy at most 2 reserved seats. One member can buy admission tickets for up to 4 people, '
                'and companions aged 15 and over also need one.', None, None),
            '指定席價格': ('Reserved seat prices',
                'On Arima Kinen day (admission included): Smart Seat ¥1,500, K-Seat Lite and B-Seat ¥5,000, A, V and K-Seat ¥8,000, '
                'G-Seat ¥10,000, and a 4-person box ¥16,000 per table. On regular race days an A-Seat is ¥3,000.', 'Price list (PDF)', None),
            '入場門': ('Gates',
                'To enter at your booked time, use the Central Gate or the Hoten Gate. The South Gate only opens from 10:00 that day, '
                'and the Main Gate opens from 10:00 for online bookers only.', None, None),
            'QR 票當天 0 點出現': ('Your QR ticket appears at midnight',
                'The QR ticket for entry can be displayed from 0:00 on race day, and a screenshot works too. Send companions their tickets '
                'beforehand with the ticket-sharing function (チケット分配).', None, None),
            '前一天 12/26 現場能買票': ('Tickets at the gate the day before, Dec 26',
                'Dec 26 (Sat) has the Nakayama Daishogai and the Hopeful Stakes, also G1 races, but admission tickets are sold at the gate '
                'that day, ¥500 per person.', None, None),
        },
        'free': {
            '11/30（一）東京競馬場免費入場': ('Nov 30 (Mon): free entry at Tokyo Racecourse',
                "An extra race day at Tokyo the day after the Japan Cup is a 'free pass day' (フリーパスの日): free entry, gates open at 9:00.",
                'JRA notice', None),
            '12/5（六）中山競馬場免費入場': ('Dec 5 (Sat): free entry at Nakayama Racecourse',
                "The first day of the 5th Nakayama meeting is a 'free pass day': free entry, and reserved seats are cheaper than usual (A-Seat ¥2,000).",
                'Nakayama reserved seat prices (PDF)', None),
        },
        'rules': {
            '20 歲才能買馬券': ('You must be 20 to bet',
                'Article 28 of the Horse Racing Act: anyone under 20 may not buy or receive betting tickets.', 'JRA betting rules', None),
            '外國觀光客可以買嗎': ('Can foreign tourists bet?',
                "The law and JRA only set an age limit, with no restriction by nationality, and JRA's English FAQ says anyone aged 20 or over "
                'can buy. But nothing official says outright that foreigners can.', 'JRA English FAQ', None),
            '現場買馬券用現金': ('Bet with cash at the track',
                'You can bet with cash at racecourses and WINS (off-track betting sites). At the machines, insert cash with a filled-in mark card '
                "(マークカード) or a QR code. JRA doesn't say whether transit IC cards or credit cards can be used directly.", 'JRA: how to buy', None),
            '當日入場券只收現金': ('Same-day admission is cash only',
                'On regular race days you buy admission from machines at the entrance, cash only. On crowded days such as G1 days, same-day '
                'tickets may not be sold.', 'JRA admission fees', None),
            '網路預約要會員和本人名義信用卡': ('Booking online needs membership and a credit card in your name',
                'Booking reserved seats or admission online requires registering as a JRA general member with an email address, personal details '
                "and a credit card in your own name. Membership is free, and under-20s can't register. The listed card brands are JCB, MASTER, "
                'VISA and Diners; debit cards with an international brand also work (with some exceptions). If payment fails, 3D Secure may not be set up.',
                'JRA general membership', 'JRA online booking FAQ'),
            '指定席全部抽選': ('Reserved seats are all by lottery',
                'At racecourses holding races, all reserved seats and admission tickets are sold by lottery. If you win, you must choose seats and '
                'pay by the deadline, or it counts as cancelled. Anything left is sold first come first served until 15:00 on the day. '
                'Cancelling during the cancellation period costs 20% of the reserved seat price.', 'JRA sales schedule', None),
            '入場時可能核對證件': ('Your ID may be checked at the gate',
                "For tickets booked online, staff may check the name on the ticket against an ID and can refuse entry if they don't match. "
                "JRA's examples are a driver's license and a My Number card; a passport isn't mentioned.", 'JRA member terms', None),
            '免費英文出馬表': ('Free English race cards',
                "Information desks hand out free English race cards and a 'How To Bet' guide.", 'JRA English guide', None),
        },
        'buy': {
            '最低 100 円': ('¥100 minimum', 'Every bet type starts at ¥100, except at a few WINS.', 'JRA English FAQ', None),
            '發走前 2 分鐘截止': ('Sales close 2 minutes before the start',
                'Windows at the track stop selling 2 minutes before each race starts.', 'JRA betting rules', None),
            '中獎要在 60 天內兌換': ('Cash winning tickets within 60 days',
                'Winning and refund tickets must be cashed within 60 days. From June 21, 2027, no JRA location will pay out on weekdays.',
                'JRA betting rules', 'Notice ending weekday payouts'),
            '英文 QR 投票': ('English QR betting',
                "JRA's smartphone QR betting (スマッピー) has an English interface: fill in your bets, generate a QR code, then scan it at a "
                'machine and pay in cash.', 'JRA English: how to bet', None),
            'UMACA 卡': ('UMACA card',
                "JRA's cashless betting IC card, one per person aged 20 and over. To register, your age is checked against an ID, and you register "
                "your palm vein pattern and a 4-digit PIN. Money loaded on it can only be used for betting and can't be withdrawn, but winnings can. "
                "JRA's example IDs are a driver's license and a My Number card; a passport isn't mentioned.",
                'UMACA registration guide', 'JRA cashless betting'),
            '網路投票要日本銀行帳戶': ('Online betting needs a Japanese bank account',
                'Soku-PAT (即PAT) online betting needs an account at a JRA-designated Japanese bank (PayPay Bank, Rakuten Bank, SMBC, MUFG, '
                "Japan Post Bank and others) or a PayPay account with identity verification done. JRA doesn't say whether foreigners or "
                'non-residents can open one.', 'Soku-PAT guide', None),
            '獎金可能要報稅': ('Winnings may be taxable',
                'JRA says winnings may be taxed under Japanese tax law and may require filing a tax return.', 'JRA betting rules', None),
        },
        'night': {
            '大井競馬場（TCK）夜間賽': ('Night racing at Ohi Racecourse (TCK)',
                "Local (non-JRA) racing in Tokyo, known for its 'Twinkle Race' night racing, which started in 1986. Entry is ¥100, and it's a "
                '2-minute walk from Oi Keibajo-mae Station on the Tokyo Monorail. On race days free shuttle buses run to JR Omori and Oimachi '
                'stations, and in the night racing season to Kinshicho too.', 'JRA English page', None),
        },
        'help': {
            'JRA 依存症對策': ('JRA gambling addiction measures',
                'You or your family can apply to ban you from racecourses and WINS, suspend online betting, or set a spending limit.',
                'JRA addiction measures', None),
            'JRA 諮詢電話': ('JRA phone line',
                'JRA Information Desk, 050-3536-0066, Monday to Friday 10:00 to 17:00 (except national holidays and the New Year period).',
                'JRA betting rules', None),
            '小心代購與預測業者': ('Beware of betting agents and tipsters',
                'JRA warns about shady tipster services, investment scams, illegal agents that place bets for you, and online gambling operators, '
                'none of which have anything to do with JRA.', 'JRA warning', None),
        },
    }
    # 入場費表：中文 place → (英文 place, 英文 fee, 英文 note)
    _EKE_FEE = {
        '東京、中山、京都、阪神、中京': ('Tokyo, Nakayama, Kyoto, Hanshin, Chukyo', '¥200',
                            'In 2026, half price if booked online on regular race days; not on G1 days'),
        '札幌、函館、福島、新潟、小倉': ('Sapporo, Hakodate, Fukushima, Niigata, Kokura', '¥100', ''),
        '未滿 15 歲': ('Under 15', 'Free', 'Must be with a parent or guardian'),
        'G1 當天': ('G1 race days', 'May differ', 'Japan Cup and Arima Kinen: ¥1,000, online only'),
        '沒有比賽的日子': ('Days without racing', 'Free', 'The racecourse operates as an off-track betting site (Park WINS)'),
    }
    # 券種：日文名 → (英文名, 猜什麼)
    _EKE_BET = {
        '単勝': ('Win', 'The winner'),
        '複勝': ('Place', 'One horse that finishes in the top 3 (top 2 if there are 7 or fewer runners)'),
        '応援馬券': ("'Support' ticket", 'Win and place on the same horse, bought together'),
        '枠連': ('Bracket quinella', 'The bracket (枠) numbers of the 1st and 2nd horses'),
        '馬連': ('Quinella', 'The horse numbers of the 1st and 2nd horses, in any order'),
        '馬単': ('Exacta', 'The 1st and 2nd horses, in order'),
        'ワイド': ('Quinella place (wide)', 'Any 2 of the top 3 horses'),
        '3連複': ('Trio', 'The top 3 horses, in any order'),
        '3連単': ('Trifecta', 'The top 3 horses, in order'),
        'WIN5': ('WIN5', 'The winners of 5 races chosen by JRA (online or UMACA only)'),
    }
    _EKE_UNK = {
        '外國人能不能買馬券：只寫 20 歲，沒寫國籍，也沒寫外國人可以':
            'Whether foreigners can bet: JRA only says you must be 20, says nothing about nationality, and never says foreigners can',
        '海外發行的信用卡能不能用在網路預約': 'Whether cards issued outside Japan work for online booking',
        '護照能不能當入場核對、UMACA 登錄的證件': 'Whether a passport is accepted for the ID check at the gate or for UMACA registration',
        '外國人能不能開網路投票帳戶': 'Whether foreigners can open an online betting account',
        '交通 IC 卡、信用卡能不能直接買馬券': 'Whether transit IC cards or credit cards can be used directly to bet',
        '一般開催日當日現金入場要不要出示證件': 'Whether you need to show ID when paying cash for admission on a regular race day',
    }

    _EKE_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    _eke_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _eke_d = lambda s: datetime.date.fromisoformat(s)
    _eke_md = lambda s: f'{_en_md(s)} ({_EKE_WD[_eke_d(s).weekday()]})'
    _eke_live = lambda xs: [x for x in xs if not x.get('until') or _eke_d(x['until']) >= _eke_today]
    _eke_days = lambda n: '1 day' if n == 1 else f'{n} days'

    def _eke_lk(u, t):
        en = 'japanracing.jp' in u
        return (f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{"en" if en else "ja"}">{html.escape(t)}</a>'
                + ('' if en else ' (in Japanese)'))

    def _eke_list(xs, sec):
        out = []
        for x in xs:
            e = _EKE_TX[sec].get(x['name'])
            if not e:
                _en_todo.append(f'賽馬：{sec}「{x["name"]}」沒有英文')
                continue
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>'
                       + (f'<div class="xw">{_eke_lk(x["src"], e[2] or "Official site")}'
                          + (f' · {_eke_lk(x["src2"], e[3] or "Source 2")}' if x.get('src2') else '') + '</div>' if x.get('src') else '')
                       + '</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    _eke_g = []
    for _g in _EKE['g1']:
        _e = _EKE_G1.get(_g['ja'])
        if not _e or _g['venue'] not in _EKE_VENUE:
            _en_todo.append(f'賽馬：G1「{_g["ja"]}」沒有英文')
            continue
        _eke_g.append((_g, _e))
    _eke_up = [(g, e) for g, e in _eke_g if _eke_d(g['date']) >= _eke_today]
    _eke_nx = _eke_up[0] if _eke_up else None
    _eke_ar = next(g for g in _EKE['g1'] if g['ja'] == '有馬記念')
    _eke_ar_up = _eke_d(_eke_ar['date']) >= _eke_today
    _eke_jc_show = _eke_d(_EKE['jc']['date']) >= _eke_today
    _eke_free = _eke_live(_EKE.get('free_days') or [])
    _eke_ar_show = _eke_d(_EKE['arima']['date']) >= _eke_today
    _eke_NX = _EKE['next']
    _eke_nx_name = _EKE_RACE.get(_eke_NX['name'], '')
    _eke_nx_note = _EKE_NEXT_NOTE.get(_eke_NX['note'], '')
    if not _eke_nx_name or not _eke_nx_note:
        _en_todo.append(f'賽馬：next（{_eke_NX["name"]}、{_eke_NX["note"]}）沒有英文')
    _eke_nx_txt = (f"JRA's {_eke_NX['season_from'][:4]} calendar starts on {_eke_md(_eke_NX['season_from'])}, and the {_eke_nx_name or 'Arima Kinen'} "
                f'is scheduled for {_eke_md(_eke_NX["date"])}, {_eke_NX["date"][:4]}' + (f' ({_eke_nx_note})' if _eke_nx_note else '') + '.')

    if _eke_nx:
        _g, _e = _eke_nx
        _n = (_eke_d(_g['date']) - _eke_today).days
        _eke_tans = f'{_e[0]}{" is today" if _n == 0 else f" in {_eke_days(_n)}"}'
        _eke_tsub = (f'{_eke_md(_g["date"])} at {_EKE_VENUE[_g["venue"]]}. '
                     + ('On the day, only people who bought a reserved seat or admission ticket online in advance can get in; nothing is sold at the gate.'
                        if _g.get('online_only') else (_e[2] + '.') if _e[2]
                        else "It isn't on JRA's list of online-only days; check the racecourse's announcement for how entry works."))
    elif _eke_today < _eke_d(_eke_NX['season_from']):
        _eke_tans = "This year's G1 races are over"
        _eke_tsub = _eke_nx_txt
    else:
        _eke_tans = "See JRA's site for G1 dates"
        _eke_tsub = f"JRA's yearly schedule is in its {_eke_lk(_eke_NX['src'], 'racing calendar')}."

    _eke_g1_tbl = ('<div class="tw"><table><thead><tr><th>Date</th><th>Race</th><th>Racecourse</th><th>Entry on the day</th></tr></thead><tbody>'
                   + ''.join(f'<tr><td>{_eke_md(g["date"])}</td><td>{html.escape(e[0])}<br><small>{html.escape(g["ja"])} · {html.escape(e[1])}</small></td>'
                             f'<td>{_EKE_VENUE[g["venue"]]}</td>'
                             f'<td>{"Online only, " if g.get("online_only") else ""}'
                             + (f'¥{g["fee"]:,}' if g.get('fee') else 'Announced separately')
                             + (f'<br><small>{html.escape(e[2])}</small>' if e[2] else '') + '</td></tr>'
                             for g, e in _eke_up)
                   + '</tbody></table></div>') if _eke_up else ''

    _eke_fee_rows = ''
    for _f in _EKE['fees']:
        _e = _EKE_FEE.get(_f['place'])
        if not _e:
            _en_todo.append(f'賽馬：入場費「{_f["place"]}」沒有英文')
            continue
        _eke_fee_rows += f'<tr><td>{html.escape(_e[0])}</td><td>{html.escape(_e[1])}</td><td>{html.escape(_e[2]) or "-"}</td></tr>'
    _eke_fee_tbl = ('<div class="tw"><table><thead><tr><th>Racecourse / who</th><th>Admission</th><th>Notes</th></tr></thead><tbody>'
                    + _eke_fee_rows + '</tbody></table></div>')
    _eke_bet_rows = ''
    for _a, _b in _EKE['bets']:
        _e = _EKE_BET.get(_a)
        if not _e:
            _en_todo.append(f'賽馬：券種「{_a}」沒有英文')
            continue
        _eke_bet_rows += f'<tr><td>{html.escape(_a)}</td><td>{html.escape(_e[0])}</td><td>{html.escape(_e[1])}</td></tr>'
    _eke_bet_tbl = ('<div class="tw"><table><thead><tr><th>On the machine</th><th>In English</th><th>What you pick</th></tr></thead><tbody>'
                    + _eke_bet_rows + '</tbody></table></div>')
    _eke_unk = []
    for _u in _EKE['unknown']:
        if _u not in _EKE_UNK:
            _en_todo.append(f'賽馬：官方沒寫「{_u[:12]}」沒有英文')
            continue
        _eke_unk.append(_EKE_UNK[_u])

    _eke_ar_ans = (f'The {_eke_ar["date"][:4]} Arima Kinen is on {_eke_md(_eke_ar["date"])} at Nakayama Racecourse. On the day, only people who '
                   'bought a reserved seat or admission ticket online in advance can get in; nothing is sold at the gate. Admission is '
                   f'¥{_eke_ar["fee"]:,} per person for 50,000 people, entering in 15 time slots from 7:30. Booking online requires JRA general '
                   "membership and a credit card in your own name; JRA doesn't say whether cards issued outside Japan work.") if _eke_ar_up else (
                   f"JRA's calendar schedules the next {_eke_nx_name or 'Arima Kinen'} for {_eke_md(_eke_NX['date'])}, {_eke_NX['date'][:4]}"
                   + (f' ({_eke_nx_note})' if _eke_nx_note else '') + '. In recent years only people with tickets bought online have been let in on '
                   'Arima Kinen day, so register as a JRA general member before tickets go on sale.')
    _eke_faq = [
        ('Can tourists bet on horse racing in Japan?',
         "The Horse Racing Act only bars under-20s from buying betting tickets, with no restriction by nationality, and JRA's English FAQ says "
         "anyone aged 20 or over can buy. But nothing official says outright that foreigners can. At the track you bet with cash at the machines, from ¥100."),
        ('How do I get in on Arima Kinen day?', _eke_ar_ans),
        ('How much is admission to a Japanese racecourse?',
         '¥200 at Tokyo, Nakayama, Kyoto, Hanshin and Chukyo; ¥100 at Sapporo, Hakodate, Fukushima, Niigata and Kokura; free for under-15s. '
         'Prices can differ on G1 days: the Japan Cup and the Arima Kinen are ¥1,000, online only.'),
        ('How do I place a bet?',
         "At a racecourse or WINS, use the machines: insert cash with a filled-in mark card, or make a QR code with JRA's English QR betting and "
         'scan it. Sales close 2 minutes before each race, and winnings must be collected within 60 days. Online betting needs a Japanese bank account.'),
        ('Is there horse racing at night?',
         "JRA races are in the daytime. Ohi Racecourse in Tokyo (local racing) holds 'Twinkle Race' night races; entry is ¥100, a 2-minute walk "
         'from Oi Keibajo-mae Station on the Tokyo Monorail.'),
    ]
    _eke_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _eke_faq]},
                         ensure_ascii=False)
    _eke_title_ev = (f'Arima Kinen ({_en_md(_eke_ar["date"])}) Entry Rules, ' if _eke_ar_up else 'the Arima Kinen, ')
    write('en/japan-keiba/index.html',
      en_head(f'Horse Racing in Japan: {_eke_title_ev}Admission, How to Bet and the Age-20 Rule',
              'How visitors can go to JRA horse racing in Japan: online-only entry on Japan Cup and Arima Kinen days, ¥200 admission and free '
              'for under-15s, betting from age 20 and from ¥100, the 10 bet types explained, and night racing at Ohi. All from JRA, no tips.',
              '/japan-keiba/', '<script type="application/ld+json">' + _eke_ld + '</script>')
      + en_topnav('/japan-keiba/')
      + '<h1>Horse racing in Japan: getting in, betting and the Arima Kinen</h1>'
      + '<p class="lede">Horse racing (keiba, 競馬) in Japan is run by JRA, and on an ordinary race day a racecourse is like a big park, with '
        'admission of just ¥100 to ¥200. But on big race days such as the Japan Cup and the Arima Kinen, only people who bought tickets online in '
        "advance can get in; nothing is sold at the gate. Below are JRA's official rules on entry, betting and age limits, "
        f"checked on {_EKE['checked']}. This page gives no tips or predictions.</p>"
      + f'<div class="today"><div class="tday">Next G1 race</div><div class="tans">{html.escape(_eke_tans)}</div><div class="tsub">{_eke_tsub}</div></div>'
      + '<div class="tldr"><ul>'
        '<li><b>You must be 20 to bet:</b> Article 28 of the Horse Racing Act. Under-15s get in free with a parent or guardian.</li>'
        '<li><b>Book big race days online:</b> you need JRA general membership and a credit card in your own name, and everything is by lottery.</li>'
        '<li><b>Bet with cash at the track:</b> from ¥100, and the information desk has free English race cards.</li>'
        '</ul></div>'
      + (f'<h2>Upcoming G1 races</h2>{_eke_g1_tbl}<p class="disc">Dates and racecourses from JRA\'s G1 pages; \'online only\' from a '
         f'{_eke_lk(_EKE["online_only_src"], "JRA notice")}.</p>' if _eke_up else '')
      + (f'<h2>How to get in on Japan Cup day, {_eke_md(_EKE["jc"]["date"])}</h2>' + _eke_list(_eke_live(_EKE['jc']['items']), 'jc')
         + f'<p class="disc">From the {_eke_lk(_EKE["jc"]["src"], "JRA Japan Cup entry notice")}.</p>' if _eke_jc_show else '')
      + (f'<h2>How to get in on Arima Kinen day, {_eke_md(_EKE["arima"]["date"])}</h2>' + _eke_list(_eke_live(_EKE['arima']['items']), 'arima')
         + "<p>JRA hasn't published a separate notice on the lottery application dates for Arima Kinen reserved seats and admission tickets "
           '(the schedule is only an image).</p>'
         + f'<p class="disc">From the {_eke_lk(_EKE["arima"]["src"], "JRA Nakayama Racecourse entry guide")}.</p>' if _eke_ar_show else
         f'<h2>The {_eke_NX["date"][:4]} Arima Kinen</h2><p>{_eke_nx_txt} ({_eke_lk(_eke_NX["src"], "JRA racing calendar")})</p>')
      + '<h2>Admission</h2>' + _eke_fee_tbl + f'<p class="disc">From {_eke_lk(_EKE["fees_src"], "JRA admission fees")}.</p>'
      + ('<h3>Upcoming free entry days</h3>' + _eke_list(_eke_free, 'free') if _eke_free else '')
      + '<h2>Rules visitors should know</h2>' + _eke_list(_EKE['rules'], 'rules')
      + '<h2>Types of bets</h2><p>The machines and mark cards use the Japanese names, so here they are side by side.</p>' + _eke_bet_tbl
      + f'<p class="disc">From {_eke_lk(_EKE["bets_src"], "JRA bet types")}.</p>'
      + '<h2>How to bet and collect winnings</h2>' + _eke_list(_EKE['buy'], 'buy')
      + '<h2>Racing at night</h2>' + _eke_list(_EKE['night'], 'night')
      + "<h2>What JRA doesn't say</h2><p>Neither JRA's Japanese site nor its English site covers the points below, so they can't be confirmed "
        'either way. Ask at the information desk on the day.</p>'
      + '<ul class="pick">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _eke_unk) + '</ul>'
      + "<h2>If you can't stop</h2>" + _eke_list(_EKE['help'], 'help')
      + faq_visible(_eke_faq, 'FAQ')
      + f'<p class="disc">Rules as on JRA\'s official sites and posted at the racecourse, checked on {_EKE["checked"]}.</p>'
      + en_foot())
    pages.append(('/en/japan-keiba/', 0.6))
