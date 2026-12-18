# 車站美食英文版的缺漏檢查（建置不執行：沒有 page 檔頭）。
# 用法：python3 en_pages/station_food_check.py
# station-food.json 每月回查後跑一次，列出 en_pages/data/station-food-en.json 要補的：
#   站名／路線（_of 對不上）、新店家的英文店名（附 Tabelog 英文版網址，店名照那一頁的標題）、
#   新出現的類型與車站名、沒有英文名的住宿（附 Trip.com 英文版網址，名稱照那一頁的標題）。
# 補完把 stations 的 _of 換成這裡印出的新雜湊。
import hashlib, json, os, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
FD = json.load(open('station-food.json', encoding='utf-8'))
E = json.load(open('en_pages/data/station-food-en.json', encoding='utf-8'))
PREF = {'nagoya': 'aichi', 'sapporo': 'hokkaido'}  # 同 gen.py 的 _FD_PREF：Tabelog 網址的都道府縣代碼
DAYS = {'星期一', '星期二', '星期三', '星期四', '星期五', '星期六', '星期日', '節假日', '節假日後'}


def h8(x):
    return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]


n = 0
for s, F in FD['stations'].items():
    city = F.get('city', 'tokyo')
    S = E['stations'].get(s)
    of = h8({k: F.get(k) for k in ('station', 'station_ja', 'lines', 'name', 'city')})
    if not S:
        print(f'[站] {s}：data 檔沒有這一站，另外 en_pages/station-food.py 要加 # page: /{city}/{s}-food/ 一行'); n += 1
    elif S.get('_of') != of:
        print(f'[站] {s}：站名或路線改了，中文現在是「{F.get("name") or F["station"]}／{F["lines"]}」，改完 _of 換成 {of}'); n += 1
    for r in F['main'] + F['sweets']:
        e = E['shops'].get(r['id'])
        if not e or e[0] != r['ja']:
            print(f'[店] {s} {r["id"]} {r["ja"]}：https://tabelog.com/en/{PREF.get(city, city)}/{r["area"][:5]}/{r["area"]}/{r["id"]}/'); n += 1
        for g in r['genre']:
            if g not in E['genres']:
                print(f'[類型] {g}（{s} {r["id"]}）'); n += 1
        if r['near'] not in E['near'].get(city, {}):
            print(f'[車站] {city} {r["near"]}（{s} {r["id"]}）：near 是分城市的'); n += 1
        for w in filter(None, r['holiday'].split('、')):
            if w not in DAYS:
                print(f'[公休] {r["holiday"]}（{s} {r["id"]}）：en_pages/station-food.py 的 _ESF_DAY 要加'); n += 1
    for h in F['hotels']:
        if not h[1] and h[2] not in E['hotels']:
            print(f'[住宿] {s} {h[0]}：https://www.trip.com/hotels/detail/?hotelId={h[2]}&locale=en-US'); n += 1
print(f'共 {n} 項要補' if n else '英文翻譯齊全')
sys.exit(1 if n else 0)
