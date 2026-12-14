# page: /about/ | About this site: who writes it, sources and how it's funded | About this site
# 關於本站的英文版。中文版在 gen.py「# ---------- 關於本站 ----------」，是寫死的文字，沒有 json。
# 英文版只放英文讀者會碰到的部分：機票價格那段不放（英文頁沒有票價）、信用卡分潤那句不放（英文頁沒有信用卡）。
# 中文那段改了要人工對一次；_EAB_OF 是中文區段原始碼的雜湊，對不上會印「英文版待更新」（英文照常產生）。
# 分潤平台依英文頁實際有的版位寫：KKday（adbox_tickets en=True）；車站美食英文版在的話加 Trip.com。
# 總覽頁的「About this site」分類排在最後（gen.py 英文總覽那段）。
_EAB_OF = 'cf3e9f4f'


def _eab_check():
    src = open('gen.py', encoding='utf-8').read()
    a = src.find('# ---------- 關於本站 ----------')
    b = src.find("pages.append(('/about/', 0.3))", a)
    if a < 0 or b < 0:
        _en_todo.append('關於本站：gen.py 找不到中文區段，英文版要人工對一次')
        return
    h = hashlib.sha1(src[a:b].encode('utf-8')).hexdigest()[:8]
    if h != _EAB_OF:
        _en_todo.append(f'關於本站：中文版改過，英文版對一次後把 _EAB_OF 換成 {h}')


_eab_check()
_eab_plat = ['KKday'] + (['Trip.com'] if os.path.exists('en_pages/station-food.py') else [])
_eab_ld = json.dumps({'@context': 'https://schema.org', '@type': 'AboutPage',
                      'name': 'About jptripcard.com', 'url': f'{SITE}{U("/en/about/")}',
                      'inLanguage': 'en'}, ensure_ascii=False)
_eab_social = ' · '.join(f'<a href="{u}" target="_blank" rel="me noopener">{n}</a>' for n, u in SOCIAL)
write('en/about/index.html',
  en_head('About jptripcard.com: Who Writes It, Where the Facts Come From and How It Is Funded',
          'jptripcard.com is a one-person site about travel in Japan. How facts are checked against official sources, '
          'how check dates are shown, how the English guides are made, how the site is funded, which links are ads, and how to report a mistake.',
          '/about/', '<script type="application/ld+json">' + _eab_ld + '</script>')
  + en_topnav('/about/')
  + '<h1>About jptripcard.com</h1>'
  + '<p class="lede">This site is put together by one person who lives in Taiwan and flies to Japan often. '
    "It is not a travel agency, and it is not the official site of any bank, airline, venue or shop.</p>"
  + '<p>Most of the site is written in Traditional Chinese. The English guides are versions of selected pages, '
    'for things in Japan whose official information is mostly in Japanese.</p>'
  + '<h2>Where the facts come from</h2>'
  + '<p>Prices, opening days, rules and conditions are taken from what the venue, operator, shop or government office '
    'publishes. Each section gives the date it was checked and links to the source, so you can read the original.</p>'
  + "<p>Claims that circulate online are checked against the original source first. When something hasn't been "
    "announced yet, or can't be found, the page says it's not announced or not confirmed; it doesn't say \"no\".</p>"
  + '<p>Conditions change often, and one set of terms can be split across several pages, so mistakes and gaps are possible. '
    'Before you go or book, go by the official announcement.</p>'
  + '<h2>How the English guides are made</h2>'
  + '<p>Each English guide is based on the same data and sources as its Chinese page. Prices are given in Japanese yen as '
    'the source lists them, and dates that change (seasons, opening periods, deadlines) are recalculated every time the site '
    "is rebuilt. When a Chinese page is updated and the English translation hasn't caught up yet, the changed part is left "
    'off the English page until it has.</p>'
  + '<h2>How the site is funded</h2>'
  + f'<p>The site is funded by affiliate commissions. On some English guides, boxes marked Ad link to {" and ".join(_eab_plat)}; '
    "if you book through them, this site may earn a commission at no extra cost to you. Pages without those boxes have no "
    'affiliate links.</p>'
  + '<h2>Privacy</h2>'
  + '<p>This site has no analytics tool installed. When you click through to a partner platform, that platform records the '
    'click to calculate the commission.</p>'
  + '<h2>Found a mistake?</h2>'
  + f'<p>Send a direct message to @jptripcard on {_eab_social}, with the page, the sentence, and the source you saw.</p>'
  + "<p class=\"disc\">This site summarises public information. It isn't financial advice, and it doesn't book tickets "
    'or anything else on your behalf.</p>'
  + en_foot())
pages.append(('/en/about/', 0.3))
