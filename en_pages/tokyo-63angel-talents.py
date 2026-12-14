# page: /tokyo/63angel/talents/ | 63 ANGEL performers and their Instagram and X accounts | Shows and entertainment
# 63 ANGEL 在籍表演者名單英文版。資料同 angel63.json 的 talents（gen.py 讀進來的 AG）；
# 卡片樣式與 Instagram 浮層沿用中文頁的 _tl_css／_tl_js（只把關閉鈕的 aria-label 換成英文）。
# _E63T_OF 是翻譯當時 talents 的說明文字（不含 items 與 _查證）的雜湊：說明改了就印「英文版待更新」。
# 名單本身（items）不用翻譯，直接跟著中文頁的資料走，人數與失效帳號數也從資料算。
# 不翻 _實測（在使用者瀏覽器實測的過程紀錄）。
if 'AG' in globals() and AG.get('talents') and '_tl_js' in globals():
    _E63T_OF = '52b47601'
    _TLe = AG['talents']
    _e63t_items = sorted(_TLe['items'], key=lambda x: (not x['leader'],))
    _e63t_src = {k: v for k, v in _TLe.items() if k not in ('items', '_查證', '_實測')}
    _e63t_h = hashlib.sha1(json.dumps(_e63t_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _e63t_h != _E63T_OF:
        _en_todo.append(f'63 ANGEL 女孩名單：angel63.json talents 的說明文字改過（新雜湊 {_e63t_h}），對照英文更新後改 _E63T_OF')

    _e63t_dead = sum(1 for t in _e63t_items if t.get('ig') and not t.get('ig_ok'))
    _e63t_ok = sum(1 for t in _e63t_items if t.get('ig') and t.get('ig_ok'))
    _e63t_lead = sum(1 for t in _e63t_items if t['leader'])

    def _e63t_card(t):
        ig = t.get('ig', '') if t.get('ig_ok') else ''
        xh = t.get('x', '')
        links = []
        if ig:
            links.append(f'<a href="https://www.instagram.com/{html.escape(ig)}/" target="_blank" rel="nofollow noopener">Instagram</a>')
        if xh:
            links.append(f'<a href="https://x.com/{html.escape(xh)}" target="_blank" rel="nofollow noopener">X</a>')
        handle = (f'<div class="tgi">@{html.escape(ig)}</div>' if ig
                  else ('<div class="tgi tgd">The Instagram account on the official site no longer works</div>' if t.get('ig') else ''))
        peek = (f'<button type="button" class="tgp" data-ig="{html.escape(ig)}" data-nm="{html.escape(t["name"])}">See photos</button>'
                if ig else '')
        return ('<div class="tgc"' + (f' data-ig="{html.escape(ig)}"' if ig else '') + '><div class="tgh"><b lang="ja">'
                + html.escape(t['name']) + '</b>' + ('<span class="tag">Leader</span>' if t['leader'] else '') + '</div>' + handle
                + '<div class="tgl">' + ' · '.join(links) + ((' · ' + peek) if peek else '') + '</div></div>')

    _e63t_grid = '<div class="tg">' + ''.join(_e63t_card(t) for t in _e63t_items) + '</div>'
    _e63t_js = _tl_js.replace('aria-label="關閉"', 'aria-label="Close"')
    _e63t_main = EN_PAGES.get('/tokyo/63angel/')

    write('en/tokyo/63angel/talents/index.html',
      en_head(f'63 ANGEL Performers: {len(_e63t_items)} Current Dancers and Their Instagram and X Accounts',
              f'The {len(_e63t_items)} performers currently listed on the ROKUSAN ANGEL (63 ANGEL) official site in Roppongi, including the {_e63t_lead} '
              f'marked as Leader, with each one\'s Instagram and X. Taken from the official TALENT page, checked {_TLe["_查證"]}.',
              '/tokyo/63angel/talents/', _tl_css)
      + en_topnav('/tokyo/63angel/talents/')
      + lang_toggle('/tokyo/63angel/talents/', 'en')
      + '<h1>Who performs at 63 ANGEL</h1>'
      + '<p class="lede">The list and each performer\'s social accounts come from the TALENT page of the official site and each performer\'s profile page, '
        f'nothing collected elsewhere. The {_e63t_lead} the official site marks as Leader come first; the rest follow the official order. '
        "X accounts are taken from the follow links on the official profile pages, and we haven't checked one by one that they still exist.</p>"
      + '<div class="today">'
        f'<div class="tday">List from the official TALENT page, checked {_TLe["_查證"]}</div>'
        f'<div class="tans"><b>{len(_e63t_items)} performers</b> currently listed</div>'
        '<div class="tsub">On a computer, hover over any card to load that performer\'s official Instagram embed in a pop-up; phones and tablets have no hover, '
        "so each card gets a 'See photos' button that opens the same pop-up. The pop-up doesn't take you to another page; for the full profile, use the "
        'Instagram link on the card. Only one loads at a time, because putting all of them on the page at once gets rate-limited by Instagram and nothing loads. '
        'Until you hover, this page sends no requests to Instagram; the moment you do, Meta receives a request. If you\'d rather not, just follow the link '
        "on the card. This site doesn't copy or hotlink Instagram images: the copyright belongs to the performers, and the image links expire.</div></div>"
      + _e63t_grid + _e63t_js
      + (f'<p class="disc">Every Instagram account listed on the official site was checked: {_e63t_dead} no longer work (Instagram shows the page '
         f'isn\'t available), so those performers only have an X link and are marked. The other {_e63t_ok} work.</p>' if _e63t_dead else '')
      + f'<p class="disc">The list and accounts are from the <a href="{_TLe["_來源"]}" target="_blank" rel="nofollow noopener" hreflang="ja">'
        'ROKUSAN ANGEL official site: TALENT</a> (in Japanese). The line-up changes; the official site is what counts.</p>'
      + ('<h2>More on 63 ANGEL</h2><div class="cities">'
         f'<a class="ct" href="{U(_e63t_main)}"><b>🎭 63 ANGEL booking guide</b><s>Seat plans, add-ons and cancellation rules</s></a></div>'
         if _e63t_main else '')
      + '<p class="disc">This page is an independent summary of public information and has no connection with the venue.</p>'
      + en_foot())
    pages.append(('/en/tokyo/63angel/talents/', 0.5))
