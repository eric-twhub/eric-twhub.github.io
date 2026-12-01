# page: /japan-pachinko/ | Pachinko: the rules, the cash question and parlor etiquette | Shows and entertainment
# 柏青哥英文版。資料同 pachinko.json；英文翻譯放在這個檔（_EPK），以中文的 name 對應。
# _EPK_OF 是翻譯當時 pachinko.json（不含 checked、tw_law）的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _EPK_OF 換成建置印出的新雜湊。
# 英文頁不放台灣法規那一題（tw_law），也不放任何商品（中文頁在 _NO_KLOOK、沒有版位）。
if 'PK' in globals():
    _EPK_OF = '4cdf782c'
    _EPK = {
     # 中文 name → (英文 name, 英文 text, src_t, src2_t)
     '法律上是「風俗營業」': ("Legally, it's an 'adult entertainment business'",
        "Article 2 of the Act on Control and Improvement of Amusement Business (the Fueiho) lists mahjong parlors and pachinko parlors "
        "as businesses 'that install equipment for games that may arouse a gambling spirit'. They need a license from the prefectural public safety commission.",
        'The Act', None),
     '未滿 18 歲不能進店': ('No one under 18 allowed in',
        'Article 22 of the Act: these businesses may not let anyone under 18 into the premises as a customer.', 'Article 22', None),
     '半夜 0 點到 6 點不能營業': ('Closed from midnight to 6:00',
        'Article 13 of the Act: these businesses may not open between midnight and 6:00, and each prefecture can restrict opening hours further by ordinance.',
        'Article 13', None),
     '店家不能給現金、不能買回景品': ("No cash prizes, and the parlor can't buy prizes back",
        "Article 23 of the Act: a pachinko parlor may not give out cash or securities as prizes, buy back the prizes it gave out, let customers take balls "
        "out of the parlor, or give customers a written note saying it is holding their balls for them.", 'Article 23', None),
     '一顆鋼珠最多 4 円': ('¥4 per ball at most',
        "Article 36 of the Act's enforcement regulations: a pachinko ball can cost at most ¥4, and a pachislot token at most ¥20 (plus consumption tax). "
        'Prizes must be worth the same as the balls exchanged for them, up to ¥9,600 per prize (plus consumption tax).', 'Enforcement regulations', None),
     '第三者買回獎品「不直接」違法': ("A third party buying prizes back is 'not directly' a violation",
        "A 2015 government written answer: when a third party other than the pachinko operator buys back prizes that customers won, that does 'not directly' "
        'violate Article 23(1)(ii). But if the third party is effectively the same as the operator, it may be a violation.',
        'House of Councillors answer No. 152', None),
     '由偵查機關個別判斷': ('Decided case by case by investigators',
        "A follow-up answer the same year explained why: whether a crime has been committed is for investigators to decide case by case, based on the evidence. "
        "A 2017 House of Representatives answer repeated that it may be a violation if the third party is effectively the same as the operator.",
        'House of Councillors answer No. 168', 'House of Representatives answer No. 398'),
     '政府沒寫「三店方式」，也沒說合法或違法': ("The government never names the 'three-shop system' or rules on it",
        "The phrase 'three-shop system' (santen hoshiki) doesn't appear in any of these answers, and none of them concludes that it is legal or illegal.",
        'House of Representatives answer No. 398', None),
     '鋼珠是借的，不能帶出店': ("The balls are on loan; don't take them out",
        "Balls and tokens are lent to you by the parlor and must be returned. Taking them outside is not allowed, and neither is bringing in balls from another parlor.",
        'Dynam glossary', 'Industry beginner site: etiquette'),
     '不能邊喝酒邊玩、不能同時佔兩台': ('No drinking while you play, no hogging two machines',
        "Etiquette listed on the industry's beginner site: don't drink alcohol while playing, and don't occupy two machines at once.",
        'Industry beginner site: etiquette', None),
     '1 円柏青哥': ('1-yen pachinko',
        "'Low-rate' machines where a ball costs about ¥1; there are also ¥2 and ¥0.5 machines. The industry's beginner site says you can play with ¥1,000.",
        'Dynam glossary', 'Industry beginner site'),
     '沒換完的鋼珠': ("Balls you haven't exchanged",
        "The receipt or card you get when you cash out can only be exchanged for prizes the same day. To exchange another day you have to store the balls "
        "at the parlor (chodama), which means signing up as that parlor's member first.", 'Industry beginner site FAQ', 'English FAQ'),
     'ダイナム有繁中介紹站': ('Dynam has a guide for visitors',
        "The chain Dynam runs a page for overseas visitors (in Traditional Chinese). It says no one under 18 may play, and that its parlors have restrooms, "
        'Wi-Fi and designated smoking areas.', 'Dynam visitor site', None),
     '東京金町有新手體驗團': ("There's a beginner tour in Kanamachi, Tokyo",
        "Dynam's tour meets at the south exit of Kanamachi Station. After a briefing on the basics, you play at Dynam's Kanamachi parlor with 20 minutes "
        'of coaching. It is booked through Tripadvisor.', 'Dynam visitor site', None),
     '英文說明寫的年齡不一樣': ('The English guide gives a different age',
        "The industry beginner site's English page says no one 'under 17' may enter, but the Japanese page and the law both say under 18. The law is what counts.",
        'Industry beginner site (English)', 'Japanese version'),
     '原則室內禁菸': ('Smoke-free indoors as a rule',
        "Japan's Health Promotion Act makes facilities smoke-free indoors as a rule, with smoking rooms allowed if they meet the requirements. "
        "Anyone under 20 may not enter a smoking area, even if they don't smoke.", 'Ministry of Health, Labour and Welfare', None),
     'ダイナム幾乎全席禁菸': ('Dynam is almost entirely non-smoking',
        "Since April 2020 Dynam has separated smokers: apart from some parlors, almost every seat is non-smoking, and some parlors have rooms just for heated tobacco. "
        "The ministry's guidance doesn't single out pachinko parlors, so for other chains check each parlor's notice.", "Dynam's smoking policy", None),
     'RSN 免費電話諮詢': ('RSN free helpline',
        "Recovery Support Network runs a free phone line (you pay only the call charge) for people with pachinko problems and their families: "
        'weekdays 10:00 to 22:00 (calls taken until 21:30), 050-5846-3952. It is in Japanese.', 'RSN', None),
     '自己申告、家族申告': ('Self-exclusion and family requests',
        "At member parlors you can set a daily spending limit, a monthly visit limit or a daily playing time, or ban yourself from that parlor. "
        'A spouse or adult relative within the second degree can apply too.', 'Self-declaration program', None),
     '線上柏青哥是違法的': ('Online pachinko is illegal',
        'RSN warns that online pachinko is illegal, and that people who take part can be charged with gambling.', 'RSN', None),
    }
    _EPK_UNK = {
     '入店時要不要出示證件、店家怎麼確認年齡': 'Whether you have to show ID at the door, and how parlors check age',
     '各都道府縣條例另外限制的營業時間': 'The extra opening-hour limits set by each prefecture',
    }
    _epk_src = {k: v for k, v in PK.items() if k not in ('checked', 'tw_law')}
    _epk_h = hashlib.sha1(json.dumps(_epk_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _epk_h != _EPK_OF:
        _en_todo.append(f'柏青哥：pachinko.json 改過（新雜湊 {_epk_h}），對照 _EPK 更新英文後改 _EPK_OF')

    def _epk_lk(u, t):
        # 出處多半是日文；Dynam 給外國人的頁是中文、業界新手站有英文版
        lang, note = (('zh', ' (in Chinese)') if '/cn/' in u else ('en', '') if '/pc/en/' in u else ('ja', ' (in Japanese)'))
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    def _epk_list(xs):
        out = []
        for x in xs:
            e = _EPK.get(x['name'])
            if not e:
                _en_todo.append(f'柏青哥：「{x["name"]}」沒有英文')
                continue
            w = ''
            if x.get('src'):
                w = _epk_lk(x['src'], e[2] or 'Source') + (' · ' + _epk_lk(x['src2'], e[3] or 'Source 2') if x.get('src2') else '')
                w = f'<div class="xw">{w}</div>'
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>{w}</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    _epk_faq = [
        ('Can tourists play pachinko?',
         "Yes. The law only bars under-18s from entering, with no restriction by nationality. The chain Dynam has an information page for overseas visitors, "
         "and there's a beginner tour in Kanamachi, Tokyo. Nothing official says whether you need to show ID to get in."),
        ('How old do you have to be to go into a pachinko parlor?',
         "18. Article 22 of the Act bars anyone under 18 from entering as a customer. The industry beginner site's English page says 'under 17', which doesn't match "
         'its Japanese page or the law; the law is what counts.'),
        ('Can you exchange pachinko winnings for cash?',
         "Not at the parlor. Article 23 of the Act bars parlors from giving cash as prizes or buying prizes back. A government written answer says a third party "
         "other than the operator buying prizes back is 'not directly' a violation, but may be one if that third party is effectively the same as the operator, "
         "and that whether a crime has been committed is for investigators to decide case by case. The answers don't say whether it is legal or illegal."),
        ('How much does pachinko cost?',
         "By law a ball costs at most ¥4 (plus consumption tax), and there are also '1-yen pachinko' machines at about ¥1 a ball. "
         "The industry's beginner site says ¥1,000 is enough to play."),
        ('Is online pachinko legal?',
         "No. Japan's pachinko addiction helpline RSN warns that online pachinko is illegal and that people who take part can be charged with gambling."),
    ]
    _epk_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _epk_faq]},
                         ensure_ascii=False)
    write('en/japan-pachinko/index.html',
      en_head('Pachinko in Japan: the Under-18 Rule, Why Parlors Can\'t Pay Cash, and Parlor Etiquette (From the Law)',
              "What visitors should know about pachinko in Japan: no entry under 18, no opening from midnight to 6:00, parlors can't give cash or buy prizes back, "
              "¥4 a ball at most, what the government has said about exchanging prizes, etiquette, smoking and where to get help. No tips on winning.",
              '/japan-pachinko/', '<script type="application/ld+json">' + _epk_ld + '</script>')
      + en_topnav('/japan-pachinko/')
      + '<h1>Pachinko in Japan: the rules, the cash question and parlor etiquette</h1>'
      + '<p class="lede">Pachinko (パチンコ) is a game where you fire small steel balls into a machine, and under Japanese law it counts as an '
        "'adult entertainment business'. That sets it apart from an ordinary arcade: there's an age limit, limits on opening hours, and rules on how prizes are exchanged. "
        f'This page only covers what the law, government written answers and industry and parlor websites say, checked on {PK["checked"]}. '
        "It won't tell you how to win or which machines to play.</p>"
      + '<div class="today"><div class="tday">The one rule to know</div><div class="tans">No one under 18 allowed in</div>'
        '<div class="tsub">Article 22 of the Act. Nothing official says whether you\'ll be asked for ID; if staff ask, do as they say.</div></div>'
      + '<div class="tldr"><ul>'
        "<li><b>The balls are on loan.</b> You can't take them out, or bring in balls from another parlor.</li>"
        "<li><b>The parlor won't give you cash.</b> The law bars parlors from giving cash prizes or buying prizes back.</li>"
        '<li><b>¥4 a ball at most.</b> Cheaper machines at about ¥1 a ball exist too.</li>'
        '</ul></div>'
      + '<h2>What the law says</h2>' + _epk_list(PK['law'])
      + "<h2>Can you turn winnings into cash?</h2><p>This is what visitors ask most. Below are only the government's own words; "
        "this page doesn't say whether it is legal or illegal.</p>" + _epk_list(PK['exchange'])
      + '<h2>Parlor etiquette</h2>' + _epk_list(PK['manners'])
      + '<h2>For overseas visitors</h2>' + _epk_list(PK['foreign'])
      + '<h2>Smoking</h2>' + _epk_list(PK['smoke'])
      + "<h2>What official sources don't say</h2><ul class=\"pick\">"
      + ''.join(f'<li>{html.escape(_EPK_UNK[x])}</li>' for x in PK['unknown'] if x in _EPK_UNK) + '</ul>'
      + "<h2>If you can't stop</h2>" + _epk_list(PK['help'])
      + faq_visible(_epk_faq, 'FAQ')
      + f'<p class="disc">Laws are as currently in force on e-Gov, the Japanese government\'s law database, checked on {PK["checked"]}. '
        'This page is a summary, not legal advice.</p>'
      + en_foot())
    pages.append(('/en/japan-pachinko/', 0.6))
