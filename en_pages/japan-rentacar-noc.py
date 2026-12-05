# page: /japan-rentacar-noc/ | Car rental NOC: why you still pay ¥20,000 to ¥50,000 with a damage waiver | Trains and getting around
# 日本租車 NOC 英文版。資料同 rentacar-noc.json（中文區段的 NOC）與中文 FAQ（nc_faq）；英文翻譯放在這個檔。
# 一般段落直接翻；清單項目以中文的 case／name／t／what 與 FAQ 題目對應，對不上的那一項英文頁先不放、建置時印出來。
# _ENC_OF 是翻譯當時 rentacar-noc.json（不含 checked、_說明、slug）加上中文 FAQ 的雜湊：中文改了建置會印「英文版待更新」，
# 對照改完英文後把 _ENC_OF 換成建置印出的新雜湊。
# 英文頁拿掉的：租車 cta（台灣讀者的分潤連結）、中文分享圖卡六張（圖上是中文）、
# 「順便看看」的駕照日文譯本（台灣駕照）、沖繩機票（台灣出發票價）、eSIM 比較；機場末班車有英文版才連。
# 「透過 Klook、Trip.com 等平台預訂」那一條改成不點名 Klook 的寫法。英文裡的 [[…]] 會變成 <span lang="ja">…</span>（FAQ 只去掉括號）。
if NOC:
    _ENC_OF = '6e95a160'
    _enc_src = {k: v for k, v in NOC.items() if k not in ('checked', '_說明', 'slug')}
    _enc_h = hashlib.sha1(json.dumps([_enc_src, nc_faq], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _enc_h != _ENC_OF:
        _en_todo.append(f'租車 NOC：rentacar-noc.json 或中文 FAQ 改過（新雜湊 {_enc_h}），對照 en_pages/japan-rentacar-noc.py 更新英文後改 _ENC_OF')

    def _enc_x(s):
        """英文字串轉 HTML：先跳脫，再把 [[日文]] 換成 lang=ja 的 span"""
        return re.sub(r'\[\[(.+?)\]\]', r'<span lang="ja">\1</span>', html.escape(s))

    def _enc_plain(s):
        return re.sub(r'\[\[(.+?)\]\]', r'\1', s)

    def _enc_get(d, k, what):
        if k not in d:
            _en_todo.append(f'租車 NOC：{what}「{k[:20]}」沒有英文')
            return None
        return d[k]

    def _enc_src_p(o, name):
        return (f'<p class="disc">Source: <a href="{html.escape(o["src"])}" rel="nofollow noopener" target="_blank" hreflang="ja">'
                f'{html.escape(name)}</a> (in Japanese), checked on {NOC["checked"]}.</p>')

    _ENC_TOYOTA_SRC = 'Toyota Rent a Car: insurance and compensation'

    # amounts：中文情況 → 英文
    _ENC_AMT = {
     '自己開回原本要還車的店': 'You drive the car back to the store you were due to return it to',
     '開不回去、沒有還到原店': "The car can't be driven back, or isn't returned to that store",
     '車子還能開，但被丟在路邊沒還回店裡': "The car can still be driven, but is left by the road instead of returned to the store",
    }
    # table：中文業者名 → 英文欄位
    _ENC_TBL = {
     '豐田租車 Toyota': {'name': 'Toyota Rent a Car', 'noc': '¥20,000 / ¥50,000', 'cdw': 'Damage waiver ¥1,100 per 24 hours',
        'waiver': 'Anshin W plan ¥1,650 per 24 hours',
        'extra': 'Only ¥550 more than the damage waiver, and also covers repair or replacement for a flat tyre, hubcaps and wheel damage',
        'src_name': 'Toyota Rent a Car: insurance and compensation'},
     '日本租車 Nippon': {'name': 'Nippon Rent-A-Car', 'noc': '¥20,000 / ¥50,000', 'cdw': 'Basic cover, with a deductible of up to ¥150,000',
        'waiver': 'Full Support from ¥2,200 per day', 'extra': 'Includes waiving the deductible, waiving the NOC and free roadside assistance',
        'src_name': 'Nippon Rent-A-Car: Full Support cover'},
     'ORIX 租車': {'name': 'ORIX Rent-A-Car', 'noc': '¥20,000 / ¥50,000', 'cdw': 'Damage waiver ¥1,100 per 24 hours',
        'waiver': 'Anshin Pack (RAP) ¥660 per 24 hours', 'extra': 'The Anshin Pack is an add-on, not a replacement for the damage waiver',
        'src_name': 'ORIX Rent-A-Car: insurance and compensation'},
    }
    # notes：中文小標 → (英文小標, 英文內文)
    _ENC_NOTES = {
     '爆胎本來就不在基本補償裡': ("Flat tyres aren't covered by the basic cover",
        'Toyota lists "[[タイヤのパンク]]" (flat tyre) and "[[ホイールキャップのみの紛失・損傷]]" (loss of or damage to a hubcap only) under '
        "\"other costs paid by the customer\". Damage to the wheel itself falls under the NOC. The Anshin W plan makes repairing a flat or replacing the "
        'tyre, a lost hubcap and a damaged wheel free.'),
     '沒有報警就可能整個不賠': ("If you don't report to the police, you may get nothing",
        "Toyota and ORIX both list \"not reporting to the police / no accident certificate\" as a case where the insurance doesn't apply. Nippon "
        "Rent-A-Car's page says more generally that the customer pays when the insurance and compensation system doesn't apply, without naming this "
        'case, but in Japan you should report an accident to the police first anyway. If you deal with the rental company without reporting to the '
        'police, you may not be able to use any of the cover.'),
     '出發時沒登記的人開車，出事不賠': ("Drivers not registered at pick-up aren't covered",
        'Toyota states that "[[出発時にお申し出いただいた方以外の方が運転して起こした事故]]" (accidents caused while someone other than the people '
        'declared at departure was driving) are not covered. If you plan to take turns driving, register every driver when you pick up the car.'),
    }
    # unverified：中文 what → (英文 what, 英文 why)
    _ENC_UNV = {
     '沖繩在地租車業者（例如 OTS）的 NOC 與免除方案': ('NOC and waiver plans at local Okinawa rental companies (such as OTS)',
        "This page covers three national companies. Okinawa has many local companies whose terms may differ; we didn't check them one by one, so we don't cover them."),
     '透過 Klook、Trip.com 等平台預訂時能不能一起加購免除方案': ('Whether you can add a waiver plan when booking through a platform such as Trip.com',
        "Each platform's process is different; before booking, check what the one you use says."),
    }
    # faq：中文題目 → (英文題目, 英文回答)
    _ENC_FAQ = {
     '我買了免責補償，還要付 NOC 嗎？': ('I bought the damage waiver. Do I still have to pay the NOC?',
        'Yes. The damage waiver waives the insurance deductible; the NOC is a separate charge for lost business. The companies sell the two as '
        "separate products. Toyota's damage waiver is ¥1,100; to waive the NOC too, you need the ¥1,650 Anshin W plan."),
     'NOC 是多少錢？': ('How much is the NOC?',
        "The three national companies we checked charge the same: ¥20,000 if you drive the car back to the original store yourself, and ¥50,000 if "
        "it can't be driven back or isn't returned to that store. Leaving a car that can still be driven by the road also counts as ¥50,000."),
     '沒有出車禍也要付嗎？': ("Do I have to pay even if there wasn't an accident?",
        'You may. The official wording is when "[[事故・盗難・故障・汚損等]]" (an accident, theft, breakdown, soiling and so on) means the car needs '
        '"[[修理・清掃]]" (repair or cleaning). Vomit, spilled drinks and smoking in a non-smoking car, anything that needs special cleaning, all count.'),
     '那個免除 NOC 的加購方案值得買嗎？': ('Is the NOC waiver add-on worth it?',
        "Taking Toyota as the example, it costs ¥550 more per 24 hours: ¥2,750 for 5 days, against a minimum NOC of ¥20,000. That works out as worth "
        "it if you think there's a 14% or higher chance of scratching, soiling or breaking down on the trip. ORIX's Anshin Pack is ¥660 per 24 hours "
        "and Nippon Rent-A-Car's Full Support is from ¥2,200 per day, so it varies a lot between companies."),
     '買了免除方案就一定不用付嗎？': ('If I buy the waiver plan, am I sure not to pay?',
        "Not necessarily. Toyota states that it isn't waived for acts prohibited by the rental terms, deliberate accidents, or soiling that is found "
        '(including smoking in a non-smoking car). Also, the ¥50,000 for "a car that can still be driven but is left by the road" is still listed under '
        "the waiver plan's description; it's a large amount, so it's worth asking at the counter."),
     '出了事故要先做什麼？': ('What should I do first after an accident?',
        'Call the police. Toyota and ORIX both list "not reporting to the police, no accident certificate" as a case where the insurance doesn\'t apply. '
        'If you deal with the rental company first without reporting to the police, you may not be able to use any of the cover.'),
    }

    _enc_amt = ''.join(f'<tr><td class="nm">{_enc_x(e)}</td><td class="lose"><b>{html.escape("¥" + a["amt"].replace(" 円", ""))}</b></td></tr>'
                       for a, e in ((a, _enc_get(_ENC_AMT, a['case'], '金額')) for a in NOC['amounts']) if e)
    _enc_rows = [(t, _enc_get(_ENC_TBL, t['name'], '業者')) for t in NOC['table']]
    _enc_rows = [(t, e) for t, e in _enc_rows if e]
    _enc_tbl = ''.join(
        f'<tr><td class="nm"><b><a href="{html.escape(t["src"])}" rel="nofollow noopener" target="_blank" hreflang="ja">{html.escape(e["name"])}</a></b>'
        f'<br><small>{html.escape(e["src_name"])} (in Japanese)</small></td>'
        f'<td class="lose"><b>{_enc_x(e["noc"])}</b></td><td>{_enc_x(e["cdw"])}</td>'
        f'<td class="win"><b>{_enc_x(e["waiver"])}</b></td><td>{_enc_x(e["extra"])}</td></tr>' for t, e in _enc_rows)
    _enc_notes = ''.join(f'<h3>{_enc_x(e[0])}</h3><p class="lede">{_enc_x(e[1])}</p>'
                         for e in (_enc_get(_ENC_NOTES, n['t'], '注意事項') for n in NOC['notes']) if e)
    _enc_un = ''.join(f'<li><b>{_enc_x(e[0])}</b><br><small style="color:var(--dim)">{_enc_x(e[1])}</small></li>'
                      for e in (_enc_get(_ENC_UNV, u['what'], '查不到的') for u in NOC['unverified']) if e)
    _enc_faq = [(_enc_plain(e[0]), _enc_plain(e[1])) for e in (_enc_get(_ENC_FAQ, q, 'FAQ') for q, a in nc_faq) if e]
    _enc_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _enc_faq]},
                         ensure_ascii=False)

    _enc_more = [(u, t, s) for u, t, s in (('/japan-airport-last-train/', '🚉 Last trains from the airports', 'Not driving? When to be at the station'),)
                 if EN_PAGES.get(u)]
    _enc_more_h = ('<h2>See also</h2><div class="cities">'
                   + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{html.escape(t)}</b><s>{html.escape(s)}</s></a>' for u, t, s in _enc_more)
                   + '</div>') if _enc_more else ''

    write('en/japan-rentacar-noc/index.html',
      en_head("Japan Car Rental NOC Explained: Why You Still Pay ¥20,000 to ¥50,000 Even With the Damage Waiver",
              "The easiest charge to miss when renting a car in Japan: the NOC (non-operation charge), ¥20,000 or ¥50,000, which the damage waiver "
              "doesn't cover. The official wording includes soiling, so you don't need a crash; getting the car dirty enough to need cleaning is enough. "
              'Amounts and waiver plans at Toyota, Nippon Rent-A-Car and ORIX compared.',
              '/japan-rentacar-noc/', '<script type="application/ld+json">' + _enc_ld + '</script>')
      + en_topnav('/japan-rentacar-noc/')
      + "<h1>Renting a car in Japan: you bought the damage waiver, so why do you still pay?</h1>"
      + "<p class=\"lede\">Buying the damage waiver doesn't mean you won't pay. Japanese car rental has another charge called the NOC, a "
        "compensation for lost business of ¥20,000 to ¥50,000, and it doesn't need a crash: getting the car dirty enough to need cleaning is enough.</p>"
      + f'<div class="today"><div class="tday">Official terms from Toyota, Nippon Rent-A-Car and ORIX, checked on {NOC["checked"]}</div>'
        "<div class=\"tans\">The NOC is a <b>separate</b> charge that the damage waiver doesn't cover</div>"
        "<div class=\"tsub\">All three companies charge the same: ¥20,000 if you drive the car back to the original store yourself, ¥50,000 if it can't "
        "be driven back or isn't returned there. The damage waiver only waives the insurance deductible, and the two are sold as separate products.</div>"
        '<div class="tbuf">The trigger is what people miss most. The official wording is "' + _enc_x('[[事故・盗難・故障・汚損等]]')
        + '" (accident, theft, breakdown, <b>soiling</b> and so on) leading to the car needing "' + _enc_x('[[修理・清掃]]')
        + "\" (repair or <b>cleaning</b>). You don't need to crash: vomit, spilled drinks and smoking in a non-smoking car all count. "
        'At Toyota, the add-on that waives it costs just ¥550 more per 24 hours.</div></div>'

      + '<h2>What the NOC is</h2>'
      + '<p class="lede">' + _enc_x("While the car is being repaired or cleaned, the rental company can't rent it out. That lost business is charged as "
        "the [[ノンオペレーションチャージ]] (non-operation charge, NOC). It is separate from the repair bill, and separate from the damage waiver "
        "([[免責補償]], menseki hosho).") + '</p>'
      + f'<blockquote class="q"><span lang="ja">{html.escape(NOC["what"]["quote"])}</span>'
        '<cite>If an accident, theft, breakdown, soiling or similar means the car needs repair or cleaning, the customer pays the amount below as '
        'compensation for lost business during that period.</cite></blockquote>'
      + '<p class="lede"><b>' + _enc_x('Note the words "[[汚損]]" (soiling) and "[[清掃]]" (cleaning). It isn\'t only crashes: vomit, spilled drinks or '
        'smoking in a non-smoking car, anything that needs special cleaning, brings the NOC into play.') + '</b></p>'
      + _enc_src_p(NOC['what'], _ENC_TOYOTA_SRC)
      + '<h2>How much you pay</h2>'
      + '<div class="tw narrow"><table><thead><tr><th>Situation</th><th>Amount</th></tr></thead><tbody>' + _enc_amt + '</tbody></table></div>'
      + '<h2>Amounts and waiver plans at three companies</h2>'
      + '<div class="tw"><table><thead><tr><th>Company</th><th>NOC</th><th>Damage waiver</th><th>Also waives the NOC</th><th>Notes</th></tr></thead><tbody>'
        + _enc_tbl + '</tbody></table></div>'
      + '<p class="disc">Red is what you may have to pay; green is what it costs to waive it. The NOC is the same at all three, but the waiver plans '
        "differ quite a bit: Toyota adds ¥550 on top of the damage waiver, ORIX's Anshin Pack is ¥660 per 24 hours, and Nippon Rent-A-Car's Full "
        'Support is from ¥2,200 per day (and includes more).</p>'
      + '<h2>Is it worth buying? Do the maths</h2>'
      + '<p class="lede">Taking Toyota as the example, waiving the NOC costs ¥550 more per 24 hours. Five days is ¥2,750, while the lower NOC is ¥20,000.</p>'
      + "<div class=\"tldr\"><ul><li><b>2,750 ÷ 20,000 ≈ 14%. In other words, if you think there's a 14% or higher chance of scratching, soiling or "
        'breaking down on this trip, the add-on pays off.</b></li>'
        "<li>And the NOC's threshold is lower than most people think. It doesn't need a crash, only a car that needs special cleaning. On trips "
        "with children, long drives, or eating in the car, the chance isn't small.</li></ul></div>"
      + '<h2>Even the waiver plan may not waive it</h2>'
      + "<p class=\"lede\">Toyota's notes on the Anshin W plan are clear: acts prohibited by the rental terms, deliberate accidents, and soiling that "
        'is found (the brackets say "including smoking in a non-smoking car") are cases where the NOC is not waived.</p>'
      + f'<blockquote class="q"><span lang="ja">{html.escape(NOC["exclusions"]["quote"])}</span>'
        '<cite>If there was an act prohibited by the rental terms, a deliberate accident, or soiling is found (including smoking in a non-smoking car), '
        'payment of the NOC is not waived.</cite></blockquote>'
      + '<p class="lede">' + _enc_x('Also, under the NOC waiver item of Anshin W, Toyota still notes "[[走行可能でも店舗に返却されなかった場合（路上放置等）は50,000円を申し受けます]]" '
        '(if the car can be driven but is not returned to the store, for example left by the road, ¥50,000 is charged). A car that still runs but is '
        "left by the road appears to be charged even with the add-on. It's a large amount, so it's worth asking at the counter.") + '</p>'
      + _enc_src_p(NOC['exclusions'], _ENC_TOYOTA_SRC)
      + '<h2>Other things people miss</h2>' + _enc_notes
      + "<h2>What this page couldn't confirm</h2>"
      + f'<ul class="lede">{_enc_un}</ul>'
      + _enc_more_h
      + faq_visible(_enc_faq, 'FAQ')
      + f'<p class="disc">Each company\'s terms and amounts may change at any time. The wording quoted here was checked on {NOC["checked"]}; before '
        "renting, go by the company's official page and the rental terms at the counter. This page only covers three national companies; local "
        "companies' terms may differ.</p>"
      + en_foot())
    pages.append(('/en/japan-rentacar-noc/', 0.6))
