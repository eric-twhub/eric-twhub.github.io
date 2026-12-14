# page: /japan-hotel-check/ | Oshimaland (大島てる): checking a Japanese address before you stay, and what the law requires | Before you go: taxes and rules
# 大島てる 英文版。資料同 hotelcheck.json（中文區段的 HC）；英文翻譯放在這個檔。
# 一般段落直接翻；清單項目以中文的標題（t／q／case／doc）或整句中文對應，對不上的那一項英文頁先不放、建置時印出來。
# _EHC_OF 是翻譯當時 hotelcheck.json（不含 checked、_說明）的雜湊：中文改了建置會印「英文版待更新」，
# 對照改完英文後把 _EHC_OF 換成建置印出的新雜湊。
# 英文頁拿掉的：「台灣常叫它日本凶宅網」「中文圈的說明偏少」這類只對中文讀者成立的說法；
# 「凶宅 vs 事故物件」改寫成「事故物件不只是案件」（同一個國土交通省分類的事實）；
# 「順便看看」的山梨飯店事件頁（中文事件追蹤頁，本頁沒有陳述該事件）與訂房比價頁（台灣讀者取向）不放，去日本的新制度有英文版才連。
# 跟中文版一樣不放任何廣告與分潤連結。英文裡的 [[…]] 會變成 <span lang="ja">…</span>（FAQ 只去掉括號）。
if 'HC' in globals():
    _EHC_OF = '010b6070'
    _ehc_src = {k: v for k, v in HC.items() if k not in ('checked', '_說明')}
    _ehc_h = hashlib.sha1(json.dumps(_ehc_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ehc_h != _EHC_OF:
        _en_todo.append(f'大島てる：hotelcheck.json 改過（新雜湊 {_ehc_h}），對照 en_pages/japan-hotel-check.py 更新英文後改 _EHC_OF')

    def _ehc_x(s):
        """英文字串轉 HTML：先跳脫，再把 [[日文]] 換成 lang=ja 的 span"""
        return re.sub(r'\[\[(.+?)\]\]', r'<span lang="ja">\1</span>', html.escape(s))

    def _ehc_plain(s):
        return re.sub(r'\[\[(.+?)\]\]', r'\1', s)

    def _ehc_get(d, k, what):
        if k not in d:
            _en_todo.append(f'大島てる：{what}「{k[:20]}」沒有英文')
            return None
        return d[k]

    # site.facts：整句中文 → 英文
    _EHC_FACTS = {
     '資料來源是使用者投稿，不是公家登記。任何人都可以投稿。':
        'The data comes from user submissions, not from any public register. Anyone can submit.',
     '站方同時出版書籍、舉辦活動。查證當天站上掛著四場活動的公告，其中三場標示販售中、一場受理報名（10/23 橫濱、12/1 東京、12/24 大阪、12/31 東京）。站上的公告沒有標年份。':
        'The operator also publishes books and runs events. On the day we checked, the site listed four events, three marked as on sale and one taking '
        'sign-ups (23 October Yokohama, 1 December Tokyo, 24 December Osaka, 31 December Tokyo). The notices did not give a year.',
     '地圖涵蓋範圍不只日本，歐洲、非洲、南美洲都看得到標記。':
        'The map is not limited to Japan; there are markers in Europe, Africa and South America too.',
     '站上有一個標題為「国土交通省ガイドラインについて」的連結，但它指向的是一篇外部媒體文章，不是官方頁面，也不是站方自己的方針說明。':
        'The site has a link titled "[[国土交通省ガイドラインについて]]" (about the MLIT guideline), but it points to an outside media article, not to '
        "an official page or to the operator's own policy.",
    }
    # how.steps：中文步驟標題 → (英文標題, 英文說明)
    _EHC_STEPS = {
     '先拿到日文地址': ('Get the Japanese address',
        'Every booking site shows the Japanese address on the property page: Booking.com, Agoda, Trip.com and Rakuten Travel all do. Copy the whole '
        'address, including the prefecture.'),
     '打開 oshimaland.co.jp': ('Open oshimaland.co.jp',
        'The search box at the top of the page has the placeholder text "[[住所を指定して移動]]" (go to an address). That is telling you it takes addresses.'),
     '貼上地址送出': ('Paste the address and search',
        'The map moves to that spot. An address that only goes down to the town or chome block also works; the map stops on that area and you zoom in yourself.'),
     '看那一棟，不是看附近': ('Look at the building, not the neighbourhood',
        "Zoom in until you can make out single buildings, then check whether a marker sits on the building you're staying in. This is the step people "
        'most often misread; the reason is in the next section.'),
    }
    # read.points：中文小標 → (英文小標, 英文內文)
    _EHC_POINTS = {
     '都會區整片都是標記，所以「附近有」幾乎沒有資訊量': ("Cities are covered in markers, so 'there's one nearby' tells you almost nothing",
        'Zoom into any block in central Tokyo and the screen is full of flame icons. The density is high to begin with, so seeing markers nearby means '
        "little. What matters is whether a marker is on the building you're staying in."),
     '投稿未經查證，站方自己的留言區就看得到爭議': ("Submissions aren't verified, and the site's own comment section shows the disputes",
        'The site has a "[[最近のコメント]]" (recent comments) section that publicly shows comments on submissions and requests to remove them. On '
        '2026-10-22, 6 of the 10 most recent comments were requests to delete or correct an entry. That does not mean the data is false, but it does '
        "mean that when you see a marker, you can't tell which kind it is."),
     '標記記的是「這裡發生過事情」，不是「這個地方本來就有問題」': ("A marker records 'something happened here', not 'this place has a problem'",
        'Submissions usually come after the event, so a new marker may have nothing to do with the building or the business; the event simply happened at '
        "that address. Reading a marker as 'this accommodation has a problem' is the easiest way to get this kind of map backwards."),
    }
    # read.comments：日文留言原文 → 英文說明
    _EHC_COM = {
     'いたずらの為、削除希望': 'A user other than the submitter calls it a prank and asks for deletion',
     'ニュース等を探しましたが、この件に関連すると思われるものが見当たりません':
        "Says they can't find any matching news report; the same comment also points out that the entry named a minor",
     '人の死に関連していない為、削除希望': "Says the entry isn't related to anyone's death and asks for deletion",
     '管理会社に確認しましたが、そういった事実はないようですので削除をお願い':
        'Says they checked with the management company, which said nothing of the kind happened, and asks for deletion',
     '当物件大家です。そのような事実は一切ございません':
        "Someone saying they're the landlord states nothing of the kind ever happened, and mentions they're considering legal action",
    }
    # law.re_quotes：日文原文 → 英文
    _EHC_REQ = {
     'そのことだけをもって直ちに宅地建物取引業法違反となるものではないが、宅地建物取引業者の対応を巡ってトラブルとなった場合には、行政庁における監督に当たって、本ガイドラインが参考にされることとなる':
        "Not following the guideline isn't in itself a breach of the Real Estate Brokerage Act, but if a dispute arises, regulators will refer to it when supervising",
     '本ガイドラインに基づく対応を行った場合であっても、当該宅地建物取引業者が民事上の責任を回避できるものではない':
        "Following the guideline doesn't guarantee the agent escapes civil liability",
    }
    # law.table：中文情形 → (英文情形, 買賣, 租賃)
    _EHC_TAB = {
     '老衰、病死等自然死': ('Natural death, such as old age or illness', 'In principle, no need to disclose', 'In principle, no need to disclose'),
     '日常生活中的意外（在家跌落樓梯、泡澡溺水或跌倒、進食噎到）': (
        'Accidents of everyday life (falling down the stairs at home, drowning or slipping in the bath, choking on food)',
        'In principle, no need to disclose', 'In principle, no need to disclose'),
     '上面兩種，但長期無人發現、做過特殊清掃（遺體長期未被發現後，為恢復原狀而進行的除臭消毒與清潔）或大規模翻修': (
        'Either of the above, but the body went undiscovered for a long time and special cleaning (deodorising, disinfecting and cleaning to restore '
        'the unit after a body lay undiscovered for a long time) or major renovation was done',
        "Back to the general rule: disclose if it would significantly affect the buyer's decision", 'Disclose for about 3 years from discovery'),
     '上述以外的死亡': ('Any other death', 'The guideline gives no time limit', 'Disclose for about 3 years from the death or its discovery'),
     '隔壁住戶，或買方租方日常不使用的共用部分': ("A neighbouring unit, or shared areas the buyer or tenant doesn't use day to day",
        'In principle, no need to disclose', 'In principle, no need to disclose'),
     '日常會用到的共用部分（共用玄關、電梯、走廊、樓梯、可專用的陽台）': (
        'Shared areas used day to day (shared entrance, lift, corridors, stairs, a balcony for the unit\'s own use)',
        'Treated the same as the unit itself', 'Treated the same as the unit itself'),
     '買方或租方主動問起': ('The buyer or tenant asks', 'Must disclose, however long ago and whatever the cause', 'Must disclose, however long ago and whatever the cause'),
    }
    # stay.checked：中文文件名 → (英文文件名, 查到什麼)
    _EHC_DOCS = {
     '旅館業法（透過厚生労働省研修冊子確認條文）': ('Hotel Business Act ([[旅館業法]]), text checked through a Ministry of Health, Labour and Welfare training booklet',
        'The word for death ([[死]]) appears 0 times. Article 5 (limits on refusing guests) and Article 6 (guest register) deal with guests with '
        'specified infectious diseases, illegal acts and public morals, certain demands, and the property having no room.'),
     '旅館業における衛生等管理要領（令和8年1月20日改正）': ('Hygiene management guidelines for the hotel business ([[旅館業における衛生等管理要領]]), revised 20 January 2026',
        'About 45,000 characters; "[[告知]]" (disclosure), "[[死亡]]" (death), "[[人の死]]" (a person\'s death), "[[瑕疵]]" (defect) and '
        '"[[重要事項]]" (material facts) all appear 0 times.'),
     'モデル宿泊約款（観光庁刊載，令和5年12月13日最終改正）': ('Model accommodation terms ([[モデル宿泊約款]]), published by the Japan Tourism Agency, last revised 13 December 2023',
        '"[[死亡]]", "[[人の死]]" and "[[瑕疵]]" appear 0 times. "[[告知]]" appears only twice, both about notice of the deposit due date and of cancellation charges.'),
     '観光庁 旅館業法について': ('Japan Tourism Agency page on the Hotel Business Act ([[旅館業法について]])',
        'Clearly separates the hotel business from the room-letting business. A stay is an accommodation contract, not a real estate transaction.'),
     '東京都旅館業法施行条例': ("Tokyo's ordinance enforcing the Hotel Business Act ([[東京都旅館業法施行条例]])",
        '"[[告知]]" appears 0 times and "[[死]]" 0 times. It covers grounds for refusing guests, building and equipment standards, and rules operators must follow.'),
    }
    _EHC_TWO = {
     '住宿沒有告知義務，所以這類投稿網站幾乎是唯一查得到的地方。':
        "Accommodation has no disclosure duty, so user-submitted sites like this are almost the only place you can check.",
     '同一份官方文件說這類網站的正確性難以確認，連業者都不被要求去查。':
        "The same official document says the accuracy of such sites is hard to confirm, and doesn't even require agents to check them.",
    }
    _EHC_UNV = {
     '旅館業法與住宅宿泊事業法的法令原文沒有直讀到。e-Gov 法令検索在 2026-10-22 查證當天整站維護中，這兩部法律的條文文字來自厚生労働省冊子與観光庁施行要領裡照抄的引用。':
        "We didn't read the statute texts of the Hotel Business Act or the Private Lodging Business Act directly. e-Gov's law search was down for "
        'maintenance on the day we checked (2026-10-22), so the wording of those two laws comes from quotations in the Ministry of Health, Labour and '
        "Welfare booklet and the Japan Tourism Agency's implementation guidelines.",
     '宅地建物取引業法的條文用的是国土交通省自站的 PDF，那是平成30年4月1日施行版，不保證是現行最新版。':
        'For the Real Estate Brokerage Act we used the PDF on the MLIT site, which is the version in force from 1 April 2018; it may not be the latest.',
     '都道府縣層級只抽查了東京都。其餘 46 個都道府縣的旅館業法施行条例與細則沒查，旅館業法施行令與施行規則全文、保健所層級的事務處理要領、厚生労働省歷年通知全集也沒查。':
        "At prefecture level we only checked Tokyo. We didn't check the other 46 prefectures' ordinances and rules under the Hotel Business Act, the full "
        "text of the Act's enforcement order and regulations, public health centre procedures, or the Ministry of Health, Labour and Welfare's past notices.",
     '住宿設施內發生死亡時向警方或保健所的通報義務，本頁沒查，所以不下任何結論。':
        "We didn't check what an accommodation must report to the police or public health centre when a death happens on site, so we draw no conclusion on it.",
     '官方有沒有檢討過「宿泊施設版」的告知規則，沒有查到相關官方文件。':
        "We found no official document on whether the authorities have considered disclosure rules for accommodation.",
     '大島てる 的投稿總數、審核流程與刪除標準，站方沒有公開說明，本站無從確認。':
        "Oshimaland doesn't publish its total number of entries, its review process or its deletion criteria, so we can't confirm them.",
     '大島てる 這類投稿網站的法律定位，官方文件既沒有賦予地位也沒有做評價，唯一相關的敘述就是上面那段關於業者調查義務的內容。':
        "Official documents neither give sites like Oshimaland any legal status nor assess them; the only relevant passage is the one above about agents' duty to investigate.",
    }
    # faq：中文題目 → (英文題目, 英文回答)
    _EHC_FAQ = {
     '大島てる 可以用飯店名稱搜尋嗎？': ('Can I search Oshimaland by hotel name?',
        'No. The search box placeholder reads "[[住所を指定して移動]]" (go to an address), meaning it only takes addresses. A hotel name returning nothing '
        "doesn't mean the address has no marker; find the address first, then search."),
     '凶宅和日文的事故物件是一樣的意思嗎？': ("Does jiko bukken (事故物件) only mean a place where a crime happened?",
        'No. Under the categories in the MLIT guideline, even a natural death from old age or illness falls within what must be disclosed if the body '
        'went undiscovered for a long time and special cleaning or major renovation was done, and no crime is involved. So a marker on this site does '
        "not mean a crime happened at that address."),
     '飯店有義務告訴我房間以前發生過什麼嗎？': ('Does a hotel in Japan have to tell me what happened in my room before?',
        "We checked the Hotel Business Act, the hotel hygiene management guidelines, the model accommodation terms, the Japan Tourism Agency's hotel "
        "business page and Tokyo's ordinance under the Hotel Business Act, and found no such rule. The legal duties to explain things to guests cover "
        "hygiene, the reasons for refusing a stay, and matters like noise, rubbish and fire. Note that \"we found nothing\" and \"there is definitely "
        "nothing\" are different; what we didn't check is listed in the last section of the page."),
     '那買房或租房呢？': ('What about buying or renting a home?',
        'There are rules. A 2021 MLIT guideline sets out what real estate agents must disclose: for rentals, a death that was not natural must be '
        'disclosed for about 3 years, while for sales no time limit is given. And however long ago and whatever the cause, if the buyer or tenant '
        'asks, the agent must say.'),
     '看到標記就不要住嗎？': ('Should I avoid a place if it has a marker?',
        "This page doesn't decide for you. Three things to know: markers are dense in cities, so look at the building rather than the area; "
        "submissions aren't verified, and the site's comment section shows deletion and correction requests; and submissions usually come after the "
        "event, so a marker records that something happened at the address, not that the place itself has a problem."),
     '那個網站的資料可信嗎？': ("Can I trust the site's data?",
        "It is neither false nor verified. On 2026-10-22, 6 of the 10 most recent comments in the site's \"[[最近のコメント]]\" (recent comments) "
        "section were deletion or correction requests, including claims that an entry was a prank, that no matching news could be found, that the "
        "management company said nothing happened, and a self-described landlord saying nothing of the kind ever happened. The site doesn't publish "
        "its review process, so from outside you can't tell how those requests were handled."),
     '民宿或 Airbnb 的規定一樣嗎？': ('Is it the same for private lodging and Airbnb?',
        'Private lodging falls under the Private Lodging Business Act, and what hosts must explain to guests is a closed list set by ministerial '
        'ordinance: noise, rubbish, fire, and other matters needed for the surrounding residents\' living environment. In the full implementation '
        'guidelines, "[[人の死]]" (a person\'s death), "[[事故物件]]" and "[[自殺]]" (suicide) appear 0 times. Platforms must give guests '
        '"[[安全性等の情報]]" (safety information) in advance, but the guidelines define that as safety information the authorities have issued for '
        "the area, not the property's history."),
     '日本官方怎麼看這類網站？': ('What do Japanese authorities say about sites like this?',
        "The only relevant passage in official documents is in the real estate guideline: agents are in principle not required to investigate websites, "
        'because "[[正確性の確認が難しいこと]]" (their accuracy is hard to confirm) and out of concern for the families of the deceased. The '
        'authorities have not given any particular site a status or an assessment.'),
    }

    _EHC_SITE_T, _EHC_HOW_T = 'What the site is', 'How to check where you are staying'
    _EHC_READ_T, _EHC_LAW_T = "What a marker means, and what it doesn't", 'What Japanese law says'
    _EHC_STAY_T = 'Accommodation: no disclosure duty found in official documents'

    _ehc_facts = ''.join(f'<li>{_ehc_x(e)}</li>' for e in (_ehc_get(_EHC_FACTS, x, '網站說明') for x in HC['site']['facts']) if e)
    _ehc_steps, _ehc_n = '', 0
    for s in HC['how']['steps']:
        e = _ehc_get(_EHC_STEPS, s['t'], '步驟')
        if not e:
            continue
        _ehc_n += 1
        _ehc_steps += f'<div class="card"><b>{_ehc_n}. {_ehc_x(e[0])}</b><small>{_ehc_x(e[1])}</small></div>'
    _ehc_points = ''.join(f'<h3>{_ehc_x(e[0])}</h3><p class="lede">{_ehc_x(e[1])}</p>'
                          for e in (_ehc_get(_EHC_POINTS, p['t'], '判讀') for p in HC['read']['points']) if e)
    _ehc_com = ''
    for c in HC['read']['comments']:
        e = _ehc_get(_EHC_COM, c['q'], '留言')
        if e:
            _ehc_com += f'<tr><td class="jq"><span lang="ja">「{html.escape(c["q"])}」</span></td><td>{_ehc_x(e)}</td></tr>'
    _ehc_req = ''
    for q in HC['law']['re_quotes']:
        e = _ehc_get(_EHC_REQ, q['q'], '指引引文')
        if e:
            _ehc_req += f'<blockquote class="q"><span lang="ja">{html.escape(q["q"])}</span><cite>{_ehc_x(e)}</cite></blockquote>'
    _ehc_tab = ''.join(f'<tr><td>{_ehc_x(e[0])}</td><td>{_ehc_x(e[1])}</td><td>{_ehc_x(e[2])}</td></tr>'
                       for e in (_ehc_get(_EHC_TAB, r['case'], '告知表') for r in HC['law']['table']) if e)
    _ehc_docs = ''.join(f'<tr><td>{_ehc_x(e[0])}</td><td>{_ehc_x(e[1])}</td></tr>'
                        for e in (_ehc_get(_EHC_DOCS, d['doc'], '查過的文件') for d in HC['stay']['checked']) if e)
    _ehc_two = ''.join(f'<li><b>{_ehc_x(e)}</b></li>' for e in (_ehc_get(_EHC_TWO, x, '兩句話') for x in HC['stay']['two']) if e)
    _ehc_unv = ''.join(f'<li>{_ehc_x(e)}</li>' for e in (_ehc_get(_EHC_UNV, x, '查不到的') for x in HC['unverified']) if e)
    _ehc_faq = [(_ehc_plain(e[0]), _ehc_plain(e[1])) for e in (_ehc_get(_EHC_FAQ, q, 'FAQ') for q, a in HC['faq']) if e]
    _ehc_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ehc_faq]},
                         ensure_ascii=False)

    _ehc_more = [(u, t, s) for u, t, s in (('/japan-travel-rules/', '📋 Departure tax and accommodation tax', 'The new rules, with a calculator'),)
                 if EN_PAGES.get(u)]
    _ehc_more_h = ('<h2>See also</h2><div class="cities">'
                   + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{html.escape(t)}</b><s>{html.escape(s)}</s></a>' for u, t, s in _ehc_more)
                   + '</div>') if _ehc_more else ''

    _ehc_src_a = (f'<a href="{html.escape(HC["law"]["src"])}" rel="nofollow noopener" target="_blank" hreflang="ja">'
                  'MLIT guideline on disclosing deaths in real estate transactions</a> (in Japanese)')

    write('en/japan-hotel-check/index.html',
      en_head("Oshimaland (大島てる): How to Check a Japanese Address Before You Stay, and What Japan's Disclosure Rules Cover",
              'Oshimaland (大島てる), the Japanese map of stigmatised properties (jiko bukken, 事故物件), only searches by address, not hotel name. How to '
              'check where you are staying, how to read a marker, and what Japanese rules require: real estate agents have disclosure rules, while for '
              'hotels and private lodging we found none.',
              '/japan-hotel-check/', '<script type="application/ld+json">' + _ehc_ld + '</script>')
      + en_topnav('/japan-hotel-check/')
      + '<h1>Oshimaland (<span lang="ja">大島てる</span>): how to check an address in Japan, and what a marker really means</h1>'
      + '<p class="lede">This page covers how to check a place yourself on Oshimaland, how to read what you find, and what Japanese law actually '
        'requires about disclosing past deaths.</p>'
      + f'<div class="today"><div class="tday">Checked on {HC["checked"]}</div>'
        '<div class="tans">Oshimaland, a user-submitted map site, lets you search by address. It takes addresses only, not hotel names.</div>'
        '<div class="tsub">Want to know what happened at the place you\'re staying? Being on the map doesn\'t mean it has been verified; this page '
        'covers how to search and how to read the results separately.</div></div>'

      + f'<h2 id="{_hid(_EHC_SITE_T)}">{_EHC_SITE_T}</h2>'
      + '<p class="lede">' + _ehc_x('Oshimaland ([[大島てる]], read Oshima Teru) is a privately run, user-submitted map site at oshimaland.co.jp. Flame icons on the map mark '
               'places where submitters believe someone has died; the data comes from users.') + '</p>'
      + '<h3>First: jiko bukken (<span lang="ja">事故物件</span>) is a wider category than crime scenes</h3>'
      + '<p class="lede">' + _ehc_x('The Japanese term for these places is jiko bukken ([[事故物件]]), often rendered as "stigmatised properties", and it '
        "covers more than crimes. Under the categories in the Ministry of Land, Infrastructure, Transport and Tourism (MLIT) guideline, even a natural "
        'death from old age or illness falls within what must be disclosed if the body went undiscovered for a long time and special cleaning was done, '
        "and that involves no crime at all. So a marker doesn't mean a crime happened there.") + '</p>'
      + '<p class="disc">This difference matters when you read the map; it comes up again under "What a marker means".</p>'
      + f'<div class="tldr"><ul>{_ehc_facts}</ul></div>'
      + '<p class="lede">' + _ehc_x('You can see how many entries are added. The site\'s "[[新着情報]]" (new entries) list is sorted by date: from '
        '2026-10-19 to 10-21, 13, 12 and 15 entries were added across Japan.') + '</p>'
      + '<p class="disc">It is not a government or public system, and no official Japanese document gives it any status. Where it sits legally is '
        'covered under "What Japanese law says" below.</p>'

      + f'<h2 id="{_hid(_EHC_HOW_T)}">{_EHC_HOW_T}</h2>'
      + '<p class="lede">The key to the whole process is the address. The search box only accepts addresses; hotel, ryokan or guesthouse names find nothing.</p>'
      + f'<div class="grid">{_ehc_steps}</div>'
      + '<p class="lede">A flame icon is a single marker; a number is a cluster, which splits into individual markers as you zoom in.</p>'
      + "<p class=\"lede\">If the booking site only shows the area and you can't get the full address, look the hotel up by name on a map service "
        'to get the Japanese address, then paste that in.</p>'
      + "<div class=\"tldr\"><ul><li><b>A hotel name finding nothing doesn't mean the address has no marker. Keep those two apart.</b></li></ul></div>"

      + f'<h2 id="{_hid(_EHC_READ_T)}">{_EHC_READ_T}</h2>'
      + '<p class="lede">This matters more than the steps. The same screen can lead to opposite conclusions, depending on how you read it.</p>'
      + _ehc_points
      + "<h3>What the site's comment section actually says</h3>"
      + '<p class="lede">' + _ehc_x('These five comments appeared in "[[最近のコメント]]" (recent comments) on 2026-10-22, all publicly shown. They are '
        "quoted to show what kind of data the site holds.") + '</p>'
      + '<div class="tw"><table><thead><tr><th>Comment (Japanese)</th><th>What it says</th></tr></thead><tbody>' + _ehc_com + '</tbody></table></div>'
      + "<p class=\"disc\">The site doesn't publish its review process or deletion criteria, so from outside you can't tell how these requests were handled.</p>"

      + f'<h2 id="{_hid(_EHC_LAW_T)}">{_EHC_LAW_T}</h2>'
      + '<p class="lede">Japan does have official rules on whether a death must be disclosed, but they cover buying and renting property, not '
        'accommodation. The two need to be kept apart.</p>'
      + '<h3>Buying and renting property: there are rules, but they are an administrative guideline</h3>'
      + '<p class="lede">' + _ehc_x('The document is MLIT\'s "[[宅地建物取引業者による人の死の告知に関するガイドライン]]" (guideline for real estate '
        'agents on disclosing a person\'s death), issued on 8 October 2021; as of 2026-10-22 its text had not been revised.') + '</p>'
      + '<p class="lede">' + _ehc_x("It isn't a law. The duty itself is in Article 47(1) of the Real Estate Brokerage Act ([[宅地建物取引業法]]), which "
        'bars agents from deliberately hiding facts from, or misinforming, the other party; the guideline only sets out how that article is interpreted.') + '</p>'
      + _ehc_req
      + '<p class="lede">' + _ehc_x('It applies to real estate agents, and only to residential property ([[居住用不動産]]); offices and other '
        'non-residential property are expressly excluded. The words for inns, hotels and lodging facilities ([[旅館]], [[ホテル]], [[宿泊施設]]) do '
        'not appear anywhere in it.') + '</p>'
      + '<h3>Which deaths must be disclosed</h3>'
      + '<div class="tw"><table><thead><tr><th>Case</th><th>Sale</th><th>Rental</th></tr></thead><tbody>' + _ehc_tab + '</tbody></table></div>'
      + '<p class="disc">The "in principle, no need to disclose" rows have an exception: they don\'t apply to cases with a particularly strong '
        'element of crime, public notoriety or social impact, and the same goes for the 3-year period.</p>'
      + '<h3>The most useful rule: if you ask, they must tell you</h3>'
      + '<p class="lede">Section 4 (3) of the guideline says that however long ago it was discovered and whatever the cause, once a buyer or tenant '
        'asks whether such a case exists, the agent must tell them what they have found out. So when buying or renting, asking does work.</p>'
      + f'<blockquote class="q"><span lang="ja">{html.escape(HC["law"]["ask"]["quote"])}</span><cite>Guideline, section 4 (3)</cite></blockquote>'
      + '<h3>The only official line about user-submitted sites</h3>'
      + '<p class="lede">Section 3 (1) of the same guideline says agents are in principle not obliged to ask neighbours themselves, or to look into '
        'websites. The reason is given in the text.</p>'
      + f'<blockquote class="q"><span lang="ja">{html.escape(HC["law"]["noweb"]["quote"])}</span>'
        '<cite>Guideline, section 3 (1): no duty to carry out voluntary checks such as looking into websites</cite></blockquote>'
      + '<p class="lede">' + _ehc_x('The reasons the guideline gives are "[[正確性の確認が難しいこと]]" (accuracy is hard to confirm) and concern for the '
        "reputation and peace of the deceased's family. This is the only place in the official documents we found that touches on user-submitted "
        'sites, and what it says is that agents are not required to check them and should treat them with caution. No official document assesses any '
        'particular site.') + '</p>'
      + '<p class="lede">The guideline also says that even when disclosure is required, the name, age, address and family make-up of the deceased, '
        'and the specific manner of death and how the body was found, need not be revealed.</p>'
      + '<p class="disc">Cases the guideline itself excludes: land transactions after the building has been demolished, deaths in hospital after '
        f'being taken there, and the start and landing points of a fatal fall are not currently covered. Source: {_ehc_src_a}.</p>'

      + f'<h2 id="{_hid(_EHC_STAY_T)}">{_EHC_STAY_T}</h2>'
      + '<p class="lede">' + _ehc_x('Hotels, ryokan and simple lodgings ([[簡易宿所]], hostel-type accommodation) fall under the Hotel Business Act '
        '([[旅館業法]]); private lodging and short-term rentals fall under the Private Lodging Business Act ([[住宅宿泊事業法]], known as the minpaku '
        'law). Neither is part of the real estate rules. We went through the official documents on this side one by one and found no rule that '
        'guests must be told about a death that happened in a room.') + '</p>'
      + '<h3>Documents we checked</h3>'
      + '<div class="tw"><table><thead><tr><th>Document</th><th>What we found</th></tr></thead><tbody>' + _ehc_docs + '</tbody></table></div>'
      + '<p class="lede">On this side, the only legal duties to explain things to guests are hygiene management, the reasons for refusing a stay, '
        'and living-environment matters such as noise, rubbish and fire prevention.</p>'
      + '<h3>Private lodging and short-term rentals are the same</h3>'
      + '<p class="lede">' + _ehc_x('Article 9 of the Private Lodging Business Act does require hosts to explain things to guests, but the items are a '
        'closed list set by ministerial ordinance: preventing noise, rubbish disposal, fire prevention, and other matters needed for the surrounding '
        'residents\' living environment. In the full implementation guidelines (about 81,000 characters), "[[人の死]]" (a person\'s death), '
        '"[[事故物件]]" (stigmatised property), "[[自殺]]" (suicide) and "[[瑕疵]]" (defect) all appear 0 times.') + '</p>'
      + '<p class="lede">The guidelines define that last item, "other necessary matters", as reminders drawn from past complaints, such as not '
        "using adult services inside the property; it is not about the property's history.</p>"
      + '<p class="lede">' + _ehc_x('When a platform such as Airbnb arranges private lodging in Japan, it counts as a private lodging intermediary. '
        'The items it must give guests in writing beforehand include "[[安全性等の情報]]" (safety information), but the implementation guidelines '
        "define that as safety information the authorities have issued specifically for the area, not the property's history.") + '</p>'
      + "<h3>So a hotel not telling you isn't hiding anything</h3>"
      + '<p class="lede">We found no law, ministerial ordinance, administrative guideline or model terms requiring accommodation operators to '
        "disclose this. But \"a document doesn't mention it\" is not the same as \"there is no such rule\": what we checked is the list above, and what "
        "we didn't check is in the last section.</p>"
      + '<h3>Both of these are true at once</h3>'
      + f'<div class="tldr"><ul>{_ehc_two}</ul></div>'
      + '<p class="lede"><b>Leave out either one and you are being misled.</b></p>'

      + "<h2>What this page couldn't confirm</h2>"
      + "<p class=\"lede\">\"Not in the official documents\" and \"doesn't exist\" are different things. Where we couldn't find something, we say so.</p>"
      + f'<div class="tldr"><ul>{_ehc_unv}</ul></div>'
      + _ehc_more_h
      + faq_visible(_ehc_faq, 'FAQ')
      + f'<p class="disc">Checked on {HC["checked"]}. The site\'s interface and data change at any time, and Japanese laws and administrative '
        'guidelines may be revised; check each official source before relying on this. This page does not assess any particular accommodation and '
        'does not judge for you whether a place is safe to stay.</p>'
      + en_foot())
    pages.append(('/en/japan-hotel-check/', 0.6))
