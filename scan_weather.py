"""抓日本氣象廳與台灣中央氣象署的天氣預報，寫進 weather-jp.json、weather-tw.json。

給 /japan-weather/ 與 /taiwan-weather/ 用（gen.py 產頁）。每輪建置跑一次。

日本：氣象廳 bosai 的公開 JSON，不用金鑰。
- forecast/data/forecast/<府県予報区>.json：[0] 今明後天（天氣代碼、6 小時降雨機率、當地氣溫），
  [1] 一週（天氣代碼、降雨機率、最高最低溫）。
- warning/data/r8/<府県予報区>.json：2026/5 新制的警報・注意報。舊的 warning/data/warning/ 停在 2026-05-28，
  不要再用。陣列裡每一筆是一種情報（dataTypeCode VPWW55～61）各自的最新一報，
  狀態「発表」「継続」的才是現在有效的。
台灣：中央氣象署開放資料 API，要授權碼（環境變數 CWA_API_KEY，放在 GitHub Secrets）。沒有就跳過。

抓失敗的地區保留上一次的資料（各自帶 report 時間），整支程式一律 exit 0，
gen.py 看日期判斷資料夠不夠新，過期的就不顯示數字。
"""
import json, os, time, datetime, urllib.request, urllib.parse

TZ = datetime.timezone(datetime.timedelta(hours=8))
JST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(TZ)
UA = 'Mozilla/5.0 (compatible; jptripcard-weather/1.0)'

# 城市清單：(代號, 中文名, 地區, 府県予報区, 今明後天用的一次細分區序號, 氣溫測站名, 一週預報區序號, 一週氣溫測站序號或 None)
# 一週氣溫只有各區代表測站才有（例如十勝只有釧路的），沒有的就填 None，第 3 天以後不顯示氣溫。
CITIES = [
    ('wakkanai', '稚內', '北海道', '011000', 0, '稚内', 0, 0),
    ('asahikawa', '旭川', '北海道', '012000', 0, '旭川', 0, 0),
    ('abashiri', '網走', '北海道', '013000', 0, '網走', 0, 0),
    ('kushiro', '釧路', '北海道', '014100', 0, '釧路', 0, 0),
    ('obihiro', '帶廣', '北海道', '014100', 2, '帯広', 0, None),
    ('sapporo', '札幌', '北海道', '016000', 0, '札幌', 0, 0),
    ('kutchan', '俱知安（二世古）', '北海道', '016000', 2, '倶知安', 0, None),
    ('muroran', '室蘭', '北海道', '015000', 0, '室蘭', 0, 0),
    ('hakodate', '函館', '北海道', '017000', 0, '函館', 0, 0),
    ('aomori', '青森', '東北', '020000', 0, '青森', 0, 0),
    ('hirosaki', '弘前', '東北', '020000', 0, '弘前', 0, None),
    ('morioka', '盛岡', '東北', '030000', 0, '盛岡', 0, 0),
    ('sendai', '仙台', '東北', '040000', 0, '仙台', 0, 0),
    ('akita', '秋田', '東北', '050000', 0, '秋田', 0, 0),
    ('yamagata', '山形', '東北', '060000', 0, '山形', 0, 0),
    ('fukushima', '福島', '東北', '070000', 0, '福島', 0, 0),
    ('aizu', '會津若松', '東北', '070000', 2, '若松', 1, 1),
    ('mito', '水戶', '關東', '080000', 0, '水戸', 0, 0),
    ('utsunomiya', '宇都宮', '關東', '090000', 0, '宇都宮', 0, 0),
    ('maebashi', '前橋', '關東', '100000', 0, '前橋', 0, 0),
    ('minakami', '水上', '關東', '100000', 1, 'みなかみ', 1, 1),
    ('saitama', '埼玉', '關東', '110000', 1, 'さいたま', 0, None),
    ('chiba', '千葉', '關東', '120000', 0, '千葉', 0, None),
    ('tokyo', '東京', '關東', '130000', 0, '東京', 0, 0),
    ('yokohama', '橫濱', '關東', '140000', 0, '横浜', 0, 0),
    ('niigata', '新潟', '中部・北陸', '150000', 0, '新潟', 0, 0),
    ('yuzawa', '湯澤', '中部・北陸', '150000', 1, '湯沢', 0, None),
    ('toyama', '富山', '中部・北陸', '160000', 0, '富山', 0, 0),
    ('kanazawa', '金澤', '中部・北陸', '170000', 0, '金沢', 0, 0),
    ('fukui', '福井', '中部・北陸', '180000', 0, '福井', 0, 0),
    ('kofu', '甲府', '中部・北陸', '190000', 0, '甲府', 0, 0),
    ('kawaguchiko', '河口湖', '中部・北陸', '190000', 1, '河口湖', 0, None),
    ('nagano', '長野', '中部・北陸', '200000', 0, '長野', 0, 0),
    ('matsumoto', '松本', '中部・北陸', '200000', 1, '松本', 1, 1),
    ('karuizawa', '輕井澤', '中部・北陸', '200000', 1, '軽井沢', 1, None),
    ('gifu', '岐阜', '中部・北陸', '210000', 0, '岐阜', 0, 0),
    ('takayama', '高山', '中部・北陸', '210000', 1, '高山', 1, 1),
    ('shizuoka', '靜岡', '中部・北陸', '220000', 0, '静岡', 0, 0),
    ('nagoya', '名古屋', '中部・北陸', '230000', 0, '名古屋', 0, 0),
    ('tsu', '津（三重）', '近畿', '240000', 0, '津', 0, 0),
    ('otsu', '大津', '近畿', '250000', 0, '大津', 0, 0),
    ('kyoto', '京都', '近畿', '260000', 0, '京都', 0, 0),
    ('osaka', '大阪', '近畿', '270000', 0, '大阪', 0, 0),
    ('kobe', '神戶', '近畿', '280000', 0, '神戸', 0, 0),
    ('himeji', '姬路', '近畿', '280000', 0, '姫路', 0, None),
    ('nara', '奈良', '近畿', '290000', 0, '奈良', 0, 0),
    ('wakayama', '和歌山', '近畿', '300000', 0, '和歌山', 0, 0),
    ('tottori', '鳥取', '中國', '310000', 0, '鳥取', 0, 0),
    ('yonago', '米子', '中國', '310000', 1, '米子', 0, None),
    ('matsue', '松江', '中國', '320000', 0, '松江', 0, 0),
    ('okayama', '岡山', '中國', '330000', 0, '岡山', 0, 0),
    ('hiroshima', '廣島', '中國', '340000', 0, '広島', 0, 0),
    ('shimonoseki', '下關', '中國', '350000', 0, '下関', 0, 0),
    ('tokushima', '德島', '四國', '360000', 0, '徳島', 0, 0),
    ('takamatsu', '高松', '四國', '370000', 0, '高松', 0, 0),
    ('matsuyama', '松山', '四國', '380000', 0, '松山', 0, 0),
    ('kochi', '高知', '四國', '390000', 0, '高知', 0, 0),
    ('fukuoka', '福岡', '九州', '400000', 0, '福岡', 0, 0),
    ('kitakyushu', '北九州', '九州', '400000', 1, '八幡', 0, None),
    ('saga', '佐賀', '九州', '410000', 0, '佐賀', 0, 0),
    ('nagasaki', '長崎', '九州', '420000', 0, '長崎', 0, 0),
    ('kumamoto', '熊本', '九州', '430000', 0, '熊本', 0, 0),
    ('aso', '阿蘇', '九州', '430000', 1, '阿蘇乙姫', 0, None),
    ('oita', '大分', '九州', '440000', 0, '大分', 0, 0),
    ('miyazaki', '宮崎', '九州', '450000', 0, '宮崎', 0, 0),
    ('kagoshima', '鹿兒島', '九州', '460100', 0, '鹿児島', 0, 0),
    ('yakushima', '種子島・屋久島', '九州', '460100', 2, '種子島', 0, None),
    ('amami', '奄美', '九州', '460100', 3, '名瀬', 1, 1),
    ('naha', '那霸', '沖繩', '471000', 0, '那覇', 0, 0),
    ('nago', '名護', '沖繩', '471000', 1, '名護', 0, None),
    ('miyako', '宮古島', '沖繩', '473000', 0, '宮古島', 0, 0),
    ('ishigaki', '石垣島', '沖繩', '474000', 0, '石垣島', 0, 0),
]


def get_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def _int(v):
    try:
        return int(round(float(v)))
    except (TypeError, ValueError):
        return None


def jp_city(fc, c):
    _, zh, region, office, i10, tname, iw, iwt = c
    ts = fc[0]['timeSeries']
    a0 = ts[0]['areas'][i10]
    area_code = a0['area']['code']
    days = {}

    def day(d):
        return days.setdefault(d, {'d': d, 'code': None, 'pop': None, 'min': None, 'max': None})

    for t, code in zip(ts[0]['timeDefines'], a0['weatherCodes']):
        day(t[:10])['code'] = code
    # 6 小時降雨機率：同一天取最大值
    pa = next(x for x in ts[1]['areas'] if x['area']['code'] == area_code)
    for t, p in zip(ts[1]['timeDefines'], pa['pops']):
        p = _int(p)
        if p is not None:
            dd = day(t[:10])
            dd['pop'] = max(dd['pop'] or 0, p)
    ta = next((x for x in ts[2]['areas'] if x['area']['name'] == tname), None)
    report = fc[0]['reportDatetime']
    today = report[:10]
    if ta:
        for t, v in zip(ts[2]['timeDefines'], ta['temps']):
            d, hh = t[:10], t[11:13]
            if hh == '00' and d != today:      # 當天的最低溫過了早上就不準，氣象廳也只留占位值
                day(d)['min'] = _int(v)
            elif hh == '09':
                day(d)['max'] = _int(v)
    w = fc[1]['timeSeries']
    wa = w[0]['areas'][iw]
    wt = w[1]['areas'][iwt] if iwt is not None else None
    for k, t in enumerate(w[0]['timeDefines']):
        d = t[:10]
        dd = day(d)
        if dd['code'] is None:
            dd['code'] = wa['weatherCodes'][k]
        p = _int(wa['pops'][k])
        if p is not None and d not in [x[:10] for x in ts[1]['timeDefines']]:
            dd['pop'] = p
        if wt:
            if dd['min'] is None:
                dd['min'] = _int(wt['tempsMin'][k])
            if dd['max'] is None:
                dd['max'] = _int(wt['tempsMax'][k])
    jst_today = datetime.datetime.now(JST).strftime('%Y-%m-%d')   # 過了日本午夜，前一天 17 時那一報的第一天已經是昨天
    return {'id': c[0], 'zh': zh, 'region': region, 'office': office, 'area': area_code,
            'station': ta['area']['code'] if ta else None,
            'report': report, 'days': [days[k] for k in sorted(days) if k >= jst_today][:7]}


def jp_warn(office):
    """回傳 {一次細分區代碼: [有效的警報代碼…]}"""
    out = {}
    for rep in get_json(f'https://www.jma.go.jp/bosai/warning/data/r8/{office}.json'):
        for it in rep.get('warning', {}).get('class10Items', []):
            for k in it.get('kinds', []):
                if k.get('status') in ('発表', '継続') and k.get('code'):
                    out.setdefault(it['areaCode'], [])
                    if k['code'] not in out[it['areaCode']]:
                        out[it['areaCode']].append(k['code'])
    return out


def scan_jp():
    path = 'weather-jp.json'
    old = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {'cities': []}
    oldc = {c['id']: c for c in old.get('cities', [])}
    cities, fail = [], []
    offices = sorted({c[3] for c in CITIES})
    fcs, warns = {}, {}
    for o in offices:
        try:
            fcs[o] = get_json(f'https://www.jma.go.jp/bosai/forecast/data/forecast/{o}.json')
        except Exception as e:
            print(f'  ⚠ 氣象廳預報 {o} 抓不到：{e}')
            fail.append(o)
        try:
            warns[o] = jp_warn(o)
        except Exception as e:
            print(f'  ⚠ 氣象廳警報 {o} 抓不到：{e}')
        time.sleep(0.3)
    # 測站座標（雪場頁找最近的城市用）：AMeDAS 測站表，度＋分
    try:
        amd = get_json('https://www.jma.go.jp/bosai/amedas/const/amedastable.json')
    except Exception as e:
        print(f'  ⚠ 氣象廳測站表抓不到：{e}')
        amd = {}
    for c in CITIES:
        try:
            x = jp_city(fcs[c[3]], c)
            st = amd.get(x.get('station') or '')
            if st:
                x['lat'] = round(st['lat'][0] + st['lat'][1] / 60, 4)
                x['lon'] = round(st['lon'][0] + st['lon'][1] / 60, 4)
            elif c[0] in oldc and 'lat' in oldc[c[0]]:
                x['lat'], x['lon'] = oldc[c[0]]['lat'], oldc[c[0]]['lon']
        except Exception as e:
            if c[3] in fcs:
                print(f'  ⚠ {c[1]} 解析失敗：{e}')
            if c[0] in oldc:
                cities.append(oldc[c[0]])
            continue
        if c[3] in warns:
            x['warn'] = warns[c[3]].get(x['area'], [])
            x['warn_at'] = NOW.isoformat(timespec='minutes')
        elif c[0] in oldc and 'warn' in oldc[c[0]]:
            x['warn'], x['warn_at'] = oldc[c[0]]['warn'], oldc[c[0]].get('warn_at')
        cities.append(x)
    json.dump({'fetched': NOW.isoformat(timespec='minutes'), 'src': 'https://www.jma.go.jp/bosai/forecast/',
               'cities': cities, 'fail': fail},
              open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(f'  日本天氣：{len(cities)} 個城市，失敗的預報區 {fail or "無"}')


# ---- 台灣（中央氣象署）----
TW_ORDER = ['基隆市', '臺北市', '新北市', '桃園市', '新竹市', '新竹縣', '苗栗縣', '臺中市', '彰化縣', '南投縣', '雲林縣',
            '嘉義市', '嘉義縣', '臺南市', '高雄市', '屏東縣', '宜蘭縣', '花蓮縣', '臺東縣', '澎湖縣', '金門縣', '連江縣']


def cwa(dataset, key, **q):
    q['Authorization'] = key
    q.setdefault('format', 'JSON')
    return get_json(f'https://opendata.cwa.gov.tw/api/v1/rest/datastore/{dataset}?' + urllib.parse.urlencode(q))


def _k(d, *names):
    for n in names:
        if n in d:
            return d[n]
    return None


def scan_tw():
    key = os.environ.get('CWA_API_KEY', '').strip()
    if not key:
        print('  台灣天氣：沒有 CWA_API_KEY，跳過')
        return
    out = {'fetched': NOW.isoformat(timespec='minutes'), 'src': 'https://www.cwa.gov.tw/', 'cities': {}, 'alerts': []}
    # 今明 36 小時（F-C0032-001）：Wx 天氣、PoP 降雨機率、MinT/MaxT、CI 舒適度，三個 12 小時時段
    try:
        d = cwa('F-C0032-001', key)
        for loc in d['records']['location']:
            el = {e['elementName']: e['time'] for e in loc['weatherElement']}
            per = []
            for k, t in enumerate(el['Wx']):
                per.append({'start': t['startTime'], 'end': t['endTime'],
                            'wx': t['parameter']['parameterName'], 'wxc': t['parameter'].get('parameterValue'),
                            'pop': _int(el['PoP'][k]['parameter']['parameterName']),
                            'min': _int(el['MinT'][k]['parameter']['parameterName']),
                            'max': _int(el['MaxT'][k]['parameter']['parameterName']),
                            'ci': el['CI'][k]['parameter']['parameterName']})
            out['cities'].setdefault(loc['locationName'], {})['p36'] = per
    except Exception as e:
        print(f'  ⚠ 中央氣象署 36 小時預報抓不到：{e}')
    # 一週（F-D0047-091，2024 年後的新格式：records.Locations[0].Location[]，元素名稱是中文）
    try:
        d = cwa('F-D0047-091', key)
        locs = _k(d['records'], 'Locations', 'locations')[0]
        for loc in _k(locs, 'Location', 'location'):
            name = _k(loc, 'LocationName', 'locationName')
            els = {}
            for e in _k(loc, 'WeatherElement', 'weatherElement'):
                els[_k(e, 'ElementName', 'elementName')] = _k(e, 'Time', 'time')
            days = {}
            for nm, field, keyname in [('天氣現象', 'Weather', 'wx'), ('最高溫度', 'MaxTemperature', 'max'),
                                       ('最低溫度', 'MinTemperature', 'min'), ('12小時降雨機率', 'ProbabilityOfPrecipitation', 'pop')]:
                for t in els.get(nm, []):
                    st = _k(t, 'StartTime', 'startTime')
                    hh = st[11:13]
                    dd = days.setdefault(st[:10], {'d': st[:10]})
                    v = _k(t, 'ElementValue', 'elementValue')[0]
                    v = _k(v, field, 'value')
                    if keyname == 'wx':
                        if hh == '06' or 'wx' not in dd:
                            dd['wx'] = v
                    elif keyname == 'max':
                        dd['max'] = max(_int(v), dd.get('max') if dd.get('max') is not None else -99) if _int(v) is not None else dd.get('max')
                    elif keyname == 'min':
                        dd['min'] = min(_int(v), dd.get('min') if dd.get('min') is not None else 99) if _int(v) is not None else dd.get('min')
                    else:
                        if _int(v) is not None:
                            dd['pop'] = max(_int(v), dd.get('pop') or 0)
            out['cities'].setdefault(name, {})['week'] = [days[k] for k in sorted(days)][:7]
    except Exception as e:
        print(f'  ⚠ 中央氣象署一週預報抓不到：{e}')
    # 天氣特報（W-C0033-001）：各縣市目前有效的特報
    try:
        d = cwa('W-C0033-001', key)
        for loc in d['records']['location']:
            for h in loc.get('hazardConditions', {}).get('hazards', []):
                info = h.get('info', {})
                out['alerts'].append({'city': loc['locationName'], 'phen': info.get('phenomena'),
                                      'sig': info.get('significance'),
                                      'start': h.get('validTime', {}).get('startTime'),
                                      'end': h.get('validTime', {}).get('endTime')})
    except Exception as e:
        print(f'  ⚠ 中央氣象署天氣特報抓不到：{e}')
    if not any('p36' in v or 'week' in v for v in out['cities'].values()):
        print('  台灣天氣：一筆都沒抓到，保留上一次的檔案')
        return
    json.dump(out, open('weather-tw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(f'  台灣天氣：{len(out["cities"])} 個縣市，特報 {len(out["alerts"])} 則')


if __name__ == '__main__':
    for f in (scan_jp, scan_tw):
        try:
            f()
        except Exception as e:
            print(f'  ⚠ {f.__name__} 失敗：{e}')
