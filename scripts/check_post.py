#!/usr/bin/env python3
"""조간 일일 글(post.md)과 tracking.json 형식 검사.

사용법:
    python3 check_post.py <post.md> [tracking.json]

'오류'는 사이트 빌드가 깨지거나 편집 원칙에 어긋나는 것이라 반드시 고친다.
'경고'는 사람이 읽고 판단할 것. 종료 코드는 오류가 있으면 1.
PyYAML이 있으면 쓰고, 없으면 이 파일의 간이 해석기로 frontmatter를 읽는다.
"""
import json
import re
import sys
from datetime import date
from urllib.parse import urlparse

DESK_ORDER = ["rates", "energy", "geo", "tech", "etc"]
# 데스크 → 본문 섹션 제목 머리 (사이트가 이 머리로 섹션 id를 붙인다)
DESK_SECTION = {"rates": "금리", "energy": "에너지", "geo": "지정학", "tech": "IT", "etc": "그 외"}
SECTION_ORDER = ["3줄 요약", "오늘의 숫자", "금리", "시장", "에너지", "지정학", "IT", "그 외", "다음에 볼 것"]
MARKET_ROWS = ["코스피", "원/달러", "S&P 500", "미 10년물", "브렌트", "금"]
TOPIC_TAGS = {"금리", "시장", "에너지", "지정학", "테크", "부동산"}
TRENDS = {"up", "cool", "flat"}
# 열 때마다 내용이 바뀌어 근거가 될 수 없는 링크
LIVE_PAGE_PATTERNS = [
    (r"(^|\.)investing\.com$", r"^/(currencies|commodities|indices|rates-bonds|equities)/"),
    (r"(^|\.)polymarket\.com$", r".*"),
    (r"(^|\.)finance\.yahoo\.com$", r"^/quote/"),
    (r"^news\.hada\.io$", r"^/(?!topic)"),
    (r"^news\.ycombinator\.com$", r"^/(?!item)"),
]

# 개표 결과·실시간 속보처럼 시간이 지나면 다른 값을 보여 주는 페이지(경고). 2026-10-05: 브라질 대선
# 득표율을 실시간 개표 페이지에서 옮겨, 그 페이지가 최종 집계로 바뀐 뒤 글의 숫자가 남았다
# 2026-10-11: CBS live-updates와 이란인터내셔널 /liveblog/를 근거로 달았다가 항목이 밀려나 확인할 수 없게 됐다
LIVE_RESULT_PATH = re.compile(r"election-results|live-results|results-live|live-updates|/live/|live-news|liveblog|live-blog|#post-update-")

# 상대의 속내를 짐작하는 말(경고). 의도는 본인이 밝혔거나 보도가 전한 경우에만 쓴다(편집 원칙 8).
# 2026-10-02·03: "압박이 협상용에 가깝고"가 이틀 연속 나왔다
INTENT_PATTERNS = re.compile(r"협상용|노림수|떠보기|속셈|엄포용|보여주기용")

# 읽기 쉬운 길이. 넘으면 할 말이 둘인지, 결론을 받치지 않는 사실이 섞였는지 본다
PARA_MAX = 350          # 본문 단락
ATTRIB_MAX = 2          # 한 섹션의 "~에 따르면" (매체 이름은 주어·꾸밈말로 녹인다, CLAUDE.md 편집 원칙 9)
LIST_LINE_MAX = 350     # 목록 항목의 한 줄 (다음에 볼 것은 세 갈래를 줄 나눠 쓴다)
LIST_ITEM_MAX = 700     # 목록 항목 하나 전체
# 문장 끝 괄호 출처 "…했다([뉴스핌](…))." 출처는 문장의 매체 이름에 건다(docs/post-format.md 4절).
# 10/20~10/22 일일은 한 편에 35~47곳, 이름에 걸어 고친 10/23은 다섯 곳이다
TRAILING_SOURCE = re.compile(r"다\([^()\n]*\[[^\]]+\]\(https?://")
TRAILING_SOURCE_MAX = 10
ANALYSIS_MIN, ANALYSIS_MAX = 100, 180   # 1면 해설 text (결론은 lead에 있다)
# 검증 과정이 본문에 새어 나온 문구. 과정은 desk-report에, 본문에는 결과만 쓴다.
# "라고 적었다"(발언 인용)와 "입장은 확인되지 않았다"(편집 원칙 8)는 걸지 않는다.
PROCESS_PATTERNS = re.compile(
    r"기사마다|보도마다|매체마다|기사에 따라|기사별로|(?<!라)고?로 적었|적혔다"
    r"|종가라고 밝|밝힌 기사|기사도 없|기사에서도 나오지|확인하지 못했|이 글이 (?:물은|확인하자고|짚은)"
)

# 조간은 전날 일을 다음 날 아침에 싣는데, 1면 머리에는 발행일이 찍힌다. 날짜 없는 "코스피 3.65% 급락"은
# 발행일의 일로 읽힌다(2026-10-13 사용자 지적). 1면 글마다 사건 날짜를 적는다.
# "어제·간밤"은 날짜별 1면으로 남은 뒤에는 언제인지 알 수 없는 말이 된다
EVENT_DATE = re.compile(r"\d{1,2}일")
RELATIVE_DAY = re.compile(r"어제|간밤|지난밤|오늘 새벽")

errors, warnings = [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


# ── 간이 YAML 해석기 (이 블로그 frontmatter에 쓰는 문법만) ──────────────
def _split_flow(inner):
    parts, buf, depth, quote = [], "", 0, None
    for ch in inner:
        if quote:
            buf += ch
            if ch == quote and not buf.endswith("\\" + quote):
                quote = None
            continue
        if ch in "\"'":
            quote = ch
        elif ch in "[{":
            depth += 1
        elif ch in "]}":
            depth -= 1
        elif ch == "," and depth == 0:
            parts.append(buf.strip())
            buf = ""
            continue
        buf += ch
    if buf.strip():
        parts.append(buf.strip())
    return parts


def _scalar(s):
    s = s.strip()
    if s == "":
        return None
    if s.startswith('"'):
        return json.loads(s)
    if s.startswith("'"):
        return s[1:-1].replace("''", "'")
    if s.startswith("["):
        return [_scalar(p) for p in _split_flow(s[1:-1])]
    if s.startswith("{"):
        out = {}
        for p in _split_flow(s[1:-1]):
            k, _, v = p.partition(":")
            out[k.strip()] = _scalar(v)
        return out
    if s in ("true", "false"):
        return s == "true"
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    return s


_KEY = re.compile(r"^([A-Za-z_][\w-]*):(\s|$)")


def mini_yaml(text):
    lines = []
    for raw in text.split("\n"):
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        lines.append([len(raw) - len(raw.lstrip(" ")), raw.strip()])

    def block(i, indent):
        return (lst if lines[i][1].startswith("- ") else mapping)(i, indent)

    def mapping(i, indent):
        out = {}
        while i < len(lines) and lines[i][0] == indent and not lines[i][1].startswith("- "):
            m = _KEY.match(lines[i][1])
            if not m:
                raise ValueError(f"해석할 수 없는 줄: {lines[i][1]}")
            key, rest = m.group(1), lines[i][1][m.end():].strip()
            i += 1
            if rest:
                out[key] = _scalar(rest)
            elif i < len(lines) and (lines[i][0] > indent or (lines[i][0] == indent and lines[i][1].startswith("- "))):
                out[key], i = block(i, lines[i][0])
            else:
                out[key] = None
        return out, i

    def lst(i, indent):
        out = []
        while i < len(lines) and lines[i][0] == indent and lines[i][1].startswith("- "):
            content = lines[i][1][2:].strip()
            if _KEY.match(content) and not content.startswith(("{", "[", '"', "'")):
                lines[i] = [indent + 2, content]
                item, i = mapping(i, indent + 2)
                out.append(item)
            else:
                out.append(_scalar(content))
                i += 1
        return out, i

    result, _ = block(0, lines[0][0]) if lines else ({}, 0)
    return result


def load_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        err("frontmatter(--- … ---)가 없다")
        return {}, text
    fm_text, body = m.group(1), m.group(2)
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(fm_text)
    except ImportError:
        data = mini_yaml(fm_text)
    except Exception as e:  # yaml.YAMLError
        err(f"frontmatter YAML 문법 오류: {e}")
        return {}, body
    return data or {}, body


# ── 검사 ────────────────────────────────────────────────────────────────
def is_str(v):
    return isinstance(v, str) and v.strip() != ""


def check_url(url, where):
    if not re.match(r"^https?://", url or ""):
        err(f"{where}: http(s) 주소가 아니다 → {url}")
        return
    u = urlparse(url)
    host, path = u.netloc.lower(), u.path or "/"
    if path in ("", "/") and not u.query:
        err(f"{where}: 사이트 첫 화면 링크라 근거가 되지 않는다 → {url}")
    for host_re, path_re in LIVE_PAGE_PATTERNS:
        if re.search(host_re, host) and re.search(path_re, path):
            err(f"{where}: 내용이 계속 바뀌는 페이지(시세·첫 화면)라 근거가 되지 않는다 → {url}")
    if LIVE_RESULT_PATH.search(path):
        warn(f"{where}: 개표·실시간 속보 페이지일 수 있다 — 값이 바뀌므로 고정된 기사 주소를 찾아 쓴다 → {url}")


def is_weekend_edition(pub):
    """일요일·월요일판은 새 마감이 없다. 미국 시장이 주말에 쉬고 선물·외환은 한국 시간
    월요일 새벽에야 다시 열려 장중 값뿐이라, 직전 거래일(금) 마감을 반복하게 된다.
    그래서 '오늘의 숫자' 표를 만들지 않고 1면 지표의 등락도 비운다."""
    try:
        return date.fromisoformat(str(pub)).weekday() in (6, 0)  # 일=6, 월=0
    except ValueError:
        return False


def check_frontmatter(fm):
    title, desc, pub, tags = fm.get("title"), fm.get("description"), fm.get("pubDate"), fm.get("tags")
    if not is_str(title):
        err("title이 비었다")
    elif isinstance(tags, list) and tags[:1] == ["주간"]:
        # 주간 흐름: "9월 21~25일 주간 흐름 — …", 달이 걸치면 "9월 28일~10월 2일 주간 흐름 — …"
        if not re.match(r"^\d{1,2}월 \d{1,2}(일)?~(\d{1,2}월 )?\d{1,2}일 주간 흐름 — .+", title):
            warn('주간 흐름 title은 "M월 D~D일 주간 흐름 — 헤드라인" 형식이다')
    elif isinstance(tags, list) and tags[:1] == ["기획"]:
        pass  # 기획 제목은 자유
    elif not re.match(r"^\d{1,2}월 \d{1,2}일 — .+", title):
        warn('title은 "M월 D일 — 헤드라인" 형식이 기본이다')
    if not is_str(desc):
        err("description이 비었다")
    pub_s = pub.isoformat() if isinstance(pub, date) else str(pub or "")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", pub_s):
        err(f"pubDate가 YYYY-MM-DD가 아니다 → {pub}")
    if not isinstance(tags, list) or not tags or tags[0] not in ("일일", "주간", "기획"):
        err('tags는 목록이고 첫 태그가 종류("일일"·"주간"·"기획") 중 하나여야 한다')
    else:
        for t in tags[1:]:
            if t not in TOPIC_TAGS:
                warn(f"새 주제 태그 '{t}' — 필요하면 desk-report에 적는다")
    # period와 highlights는 주간·기획의 몫이다. 일일 글에 있으면 알린다
    if isinstance(tags, list) and tags[:1] == ["일일"]:
        for k in ("updatedDate", "period", "highlights"):
            if k in fm:
                warn(f"일일 글에는 보통 {k}를 쓰지 않는다")
    for text in (title or "", desc or ""):
        if "브리핑" in text:
            warn('화면 용어는 "브리핑" 대신 "일일"')
    return pub_s


def check_dated(text, where, strict=False):
    """1면 글에 사건 날짜가 있는지. 없으면 발행일의 일로 읽힌다.
    헤드라인(strict)은 그날 가장 큰 사건이라 날짜를 모를 수 없으므로 오류로 막는다. 나머지는 경고로 둔다.
    기사에 시점이 없는 사실도 있어서다. 오류로 막으면 날짜를 지어 넣게 된다. 남긴 경고는 desk-report에 까닭을 적는다"""
    report = err if strict else warn
    if not EVENT_DATE.search(text):
        report(f"{where}에 사건 날짜가 없다 — 1면은 발행일 아래 보여 오늘 일로 읽힌다. '12일', '12일(현지)'처럼 적는다"
               + ("" if strict else ". 기사에 시점이 없어 둔다면 desk-report에 까닭을 적는다"))
    m = RELATIVE_DAY.search(text)
    if m:
        report(f"{where}에 '{m.group(0)}'이 있다 — 지난 1면에서는 언제인지 알 수 없다. 날짜로 쓴다")


def check_front(fm, body):
    weekend = is_weekend_edition(fm.get("pubDate"))
    front = fm.get("front")
    if not isinstance(front, dict):
        err("front(1면 데이터)가 없다")
        return
    if not is_str(front.get("headline")):
        err("front.headline이 비었다")
    else:
        check_dated(front["headline"], "front.headline", strict=True)
        if is_str(fm.get("title")) and front["headline"] not in fm["title"]:
            warn("title과 front.headline이 다르다")

    analysis = front.get("analysis")
    if not isinstance(analysis, list) or not analysis:
        err("front.analysis가 비었다")
    else:
        if len(analysis) != 3:
            warn(f"front.analysis가 {len(analysis)}갈래다(기본은 세 갈래)")
        for n, a in enumerate(analysis, 1):
            if not (isinstance(a, dict) and is_str(a.get("lead")) and is_str(a.get("text"))):
                err(f"front.analysis[{n}]에 lead와 text가 모두 있어야 한다")
            elif len(a["text"]) < ANALYSIS_MIN:
                warn(f"front.analysis[{n}] 해설이 짧다({len(a['text'])}자) — lead의 결론을 받칠 사실과 그 뜻이 있는지 본다")
            elif len(a["text"]) > ANALYSIS_MAX:
                warn(f"front.analysis[{n}] 해설이 길다({len(a['text'])}자, {ANALYSIS_MAX}자 안) — lead가 결론이다. "
                     "text는 그 결론을 받치는 사실과 뜻만 두세 문장으로. 검증 과정과 곁가지는 뺀다")

        for n, a in enumerate(analysis, 1):
            if isinstance(a, dict) and is_str(a.get("lead")) and is_str(a.get("text")):
                check_dated(a["lead"] + " " + a["text"], f"front.analysis[{n}]")
            if isinstance(a, dict) and is_str(a.get("text")) and PROCESS_PATTERNS.search(a["text"]):
                warn(f"front.analysis[{n}]에 검증 과정 문구가 있다('{PROCESS_PATTERNS.search(a['text']).group(0)}') — 1면에는 결과만 쓴다")

    markets = front.get("markets")
    if not isinstance(markets, dict) or not is_str(markets.get("asOf")) or not isinstance(markets.get("rows"), list):
        err("front.markets에 asOf와 rows가 있어야 한다")
    else:
        rows = markets["rows"]
        names = [r.get("name") for r in rows if isinstance(r, dict)]
        expected = (["기준금리"] if names[:1] == ["기준금리"] else []) + MARKET_ROWS
        if names != expected:
            err(f"1면 지표는 {MARKET_ROWS} 순서로 고정(기준금리가 바뀐 날만 맨 앞에 추가) → 지금: {names}")
        asof = markets["asOf"]
        # 휴장이면 직전 거래일 값을 이어 싣는다. 그 값은 그날 일일 글에 있고 오늘 본문에는 없다
        carried = bool(re.search(r"휴장|직전 거래일", asof))
        for r in rows:
            if not isinstance(r, dict):
                continue
            name = r.get("name")
            value, change = str(r.get("value", "")), str(r.get("change") or "")
            if value == "—":
                continue
            if weekend:
                # 등락은 비우는 것이 맞고, 마감 수치를 본문에 다시 쓰지도 않는다
                if change:
                    warn(f"지표 '{name}'에 등락이 있다 — 일요일·월요일판은 비운다")
                continue
            if change and not re.match(r"^[+-]", change):
                err(f"지표 '{name}' 등락 '{change}'에 +/- 부호가 없다")
            if name == "미 10년물" and change and not change.endswith("%p"):
                warn(f"미 10년물 등락은 %p로 쓴다(예: +0.013%p) — 날마다 단위가 같아야 1면에서 비교된다 → {change}")
            # 등락이 빈 것은 휴장(직전 거래일 값)이거나 종가가 아닌 값(장중·범위)일 때다. 까닭은 asOf에 밝힌다
            if not change and not re.search(r"휴장|직전 거래일|장중|범위|종가.{0,6}(확인|없)", asof):
                warn(f"지표 '{name}' 등락이 비었다 — 휴장·장중값·범위라면 asOf에 그 까닭을 밝힌다")
            # "장중 5.22%", "5.16~5.20%"처럼 말이 붙은 값도 숫자만 떼어 본문과 맞춘다
            num = re.search(r"\d[\d,.~]*\d|\d", value)
            core = num.group(0) if num else ""
            if core and core not in body and not (carried and not change):
                warn(f"지표 '{name}' 값 {value}가 본문에 없다 — 본문 링크로 뒷받침되는지 확인")

    check_schedule(front.get("schedule"))

    desks = front.get("desks")
    if not isinstance(desks, list) or not desks:
        err("front.desks가 비었다")
        return
    keys = [d.get("key") for d in desks if isinstance(d, dict)]
    if any(k not in DESK_ORDER for k in keys) or keys != sorted(keys, key=DESK_ORDER.index) or len(set(keys)) != len(keys):
        err(f"front.desks 순서는 {DESK_ORDER} 중 겹치지 않게 → 지금: {keys}")
    headings = re.findall(r"^## (.+)$", body, re.M)
    for d in desks:
        if not isinstance(d, dict):
            continue
        key = d.get("key")
        items = d.get("items")
        if not isinstance(items, list) or not 1 <= len(items) <= 2:
            err(f"데스크 {key}: items는 1~2개")
            items = items if isinstance(items, list) else []
        for n, it in enumerate(items, 1):
            where = f"데스크 {key} 항목 {n}"
            if not isinstance(it, dict) or not all(is_str(it.get(f)) for f in ("title", "text", "source", "url")):
                err(f"{where}: title·text·source·url이 모두 있어야 한다")
                continue
            check_url(it["url"], where)
            check_dated(it["title"] + " " + it["text"], where)
            for num in re.findall(r"\d[\d,.]*\d|\d", it["text"]):
                if len(num) >= 3 and num not in body:
                    warn(f"{where}: 숫자 {num}이 본문에 없다 — 1면 항목 숫자는 본문에서 확인된 것이어야 한다")
            if it["url"] not in body:
                err(f"{where}: 링크가 본문에 없다 — 1면 항목은 본문에 실린 기사여야 한다 → {it['url']}")
        if not is_str(d.get("summary")):
            err(f"데스크 {key}: summary가 비었다")
        else:
            check_dated(d["summary"], f"데스크 {key} summary")
        prefix = DESK_SECTION.get(key)
        if prefix and not any(h.startswith(prefix) for h in headings):
            err(f"데스크 {key}의 1면 링크가 갈 본문 섹션('## {prefix}…')이 없다")


def check_schedule(schedule):
    """1면 '오늘 볼 일정'. 없어도 된다. 있으면 한두 개, 한국 시간, 공식 근거, 예상치 없이."""
    if schedule is None:
        return
    if not isinstance(schedule, list) or not 1 <= len(schedule) <= 2:
        err("front.schedule은 한두 개다. 해당 일정이 없는 날은 아예 두지 않는다")
        return
    for n, it in enumerate(schedule, 1):
        where = f"front.schedule[{n}]"
        if not isinstance(it, dict) or not all(is_str(it.get(f)) for f in ("when", "title", "url")):
            err(f"{where}: when·title·url이 있어야 한다")
            continue
        check_url(it["url"], where)
        if not re.match(r"^\d{1,2}/\d{1,2}\s*\([월화수목금토일]\)(\s+\d{2}:\d{2})?$", it["when"].strip()):
            warn(f"{where}: when은 한국 시간으로 '9/30(수) 21:30'처럼 쓴다(시각이 공지되지 않았으면 날짜만) → {it['when']}")
        text = it["title"] + " " + str(it.get("prev") or "")
        if re.search(r"예상|컨센서스|전망|확률|추정치", text):
            warn(f"{where}: 예상치·확률은 싣지 않는다. 지난번 값을 붙인다 → {text[:40]}")


def check_weekly(fm, body):
    """주간 흐름. 예약 작업이 혼자 쓰므로 빠지기 쉬운 자리를 본다."""
    period = fm.get("period")
    if isinstance(period, dict):
        try:
            a, b = date.fromisoformat(str(period.get("from"))), date.fromisoformat(str(period.get("to")))
            if a.weekday() != 0 or b.weekday() != 4 or (b - a).days != 4:
                warn(f"주간 흐름 period는 그 주 월요일~금요일이다 → {a} ~ {b}")
            pub = date.fromisoformat(str(fm.get("pubDate")))
            if pub <= b:
                err(f"pubDate({pub})가 다루는 기간의 끝({b})보다 앞선다")
        except ValueError:
            pass
    headings = re.findall(r"^## (.+)$", body, re.M)
    for need in ("3줄 요약", "한눈에 보는 한 주", "앞으로 볼 일정"):
        if not any(h.startswith(need) for h in headings):
            err(f"주간 흐름에 '## {need}' 섹션이 없다")
    summary = re.search(r"^## 3줄 요약\n(.*?)(?=^## )", body, re.M | re.S)
    if summary and len(re.findall(r"^\d+\. ", summary.group(1), re.M)) != 3:
        warn("3줄 요약이 세 줄이 아니다")
    figs = len(re.findall(r'<figure class="chart', body))
    if figs == 0:
        warn("차트가 없다. 네 지표의 한 주 차트(scripts/weekly_data.py --chart)를 넣는다")
    elif figs > 2:
        warn(f"차트가 {figs}개다. 한 편에 한두 개다")
    if "**분석:**" in body:
        warn('해석 표시는 "**해설:**"을 쓴다')

    sched = re.search(r"^## 앞으로 볼 일정\n(.*?)(?=^## |^---|\Z)", body, re.M | re.S)
    if sched:
        rows = [r for r in re.findall(r"^\|(.+)\|\s*$", sched.group(1), re.M)
                if not re.match(r"\s*-+\s*\|", r) and "날짜" not in r.split("|")[0]]
        if not rows:
            err("앞으로 볼 일정 표가 비었다")
        for r in rows:
            cells = [c.strip() for c in r.split("|")]
            when = cells[0]
            if not re.match(r"^\d{1,2}/\d{1,2}(~\d{1,2}(/\d{1,2})?)?\s*\([월화수목금토일]\)(\s+\d{2}:\d{2})?$", when):
                warn(f"일정 날짜는 한국 시간으로 '9/30 (수) 21:30'처럼 쓴다 → {when}")
            if "현지" in r:
                warn(f"일정 표는 한국 시간 하나로 쓴다('현지' 금지) → {when}")
            if "](" not in r:
                err(f"일정 줄에 근거 링크가 없다 → {when} {cells[1][:20] if len(cells) > 1 else ''}")
            if re.search(r"예상|컨센서스|전망치|확률|추정치", r):
                warn(f"일정 표에 예상치·확률이 있다. 지난번 값을 쓴다 → {when}")
    check_readability(body)


def check_term(fm, body):
    """용어 페이지(src/content/terms). 얇은 페이지를 막고 공식 출처를 요구한다."""
    for k in ("name", "title", "description", "category", "aliases", "pubDate"):
        if not fm.get(k):
            err(f"용어 frontmatter에 {k}가 없다")
    if fm.get("category") not in ("금리", "물가", "경기", "시장", "에너지", "테크"):
        err(f"category는 금리·물가·경기·시장·에너지·테크 중 하나다 → {fm.get('category')}")
    heads = re.findall(r"^## (.+)$", body, re.M)
    for need in ("한 줄로 말하면", "출처"):
        if need not in heads:
            err(f"용어 페이지에 '## {need}' 섹션이 없다")
    src = re.search(r"^## 출처\n(.*)", body, re.M | re.S)
    n_src = len(re.findall(r"\]\(https?://", src.group(1))) if src else 0
    if n_src < 1:
        err("출처 섹션에 공식 출처 링크가 없다")
    # 그림(<figure>…</figure>)은 SVG 코드라 읽는 글자가 아니다. 길이에서 뺀다
    prose = re.sub(r"<figure\b.*?</figure>", "", body, flags=re.S)
    n = visible_len(re.sub(r"^#+ .*$", "", prose, flags=re.M))
    if n < 600:
        warn(f"용어 본문이 짧다({n}자) — 뜻·왜 보나·읽는 법을 채운다. 얇은 페이지는 검색에서 불이익을 받는다")
    elif n > 2500:
        warn(f"용어 본문이 길다({n}자) — 한 쪽에 한 용어, 자세한 이야기는 기획 글로 링크한다")
    check_readability(body)


# 이용 조건이 확인된 사진만 싣는다. 설명 줄에 라이선스 이름이 있어야 한다
PHOTO_LICENSE = re.compile(r"KOGL Type [1-4]|CC BY|CC0|Public domain", re.I)
RECHECK_DAYS = 90   # 글 끝에 "90일마다 다시 확인한다"고 적는다


def check_travel(fm, body):
    """여행 코너 글(src/content/travel). 사진 이용 조건, 근거 링크, 확인 날짜를 본다."""
    for k in ("title", "description", "topic", "area", "pubDate", "checked"):
        if not fm.get(k):
            err(f"여행 글 frontmatter에 {k}가 없다")
    draft = str(fm.get("draft")).lower() == "true"
    for alt, path, caption in re.findall(r"^!\[([^\]]*)\]\(([^)]+)\)\n?(.*)$", body, re.M):
        if not alt:
            err(f"사진에 대체 글(alt)이 없다 → {path}")
        if not PHOTO_LICENSE.search(caption):
            # 저장소가 공개라 초안이라도 커밋하면 사진이 공개된다
            (warn if draft else err)(f"사진 이용 조건이 설명에 없다. 확인하기 전에는 커밋하지 않는다 → {path}")
        # 변경 금지 사진은 이름에 .original.이 있어야 빌드가 원본 그대로 내보낸다(src/lib/image-service.mjs)
        if re.search(r"KOGL Type [34]|CC BY(-NC)?-ND", caption, re.I) and ".original." not in path:
            err(f"변경 금지 사진이다. 파일 이름을 이름.original.jpg로 둔다 → {path}")
    if ".original." in str(fm.get("cover", "")):
        err("변경 금지 사진은 대표 사진(cover)으로 쓰지 않는다. 첫 화면 카드가 사진을 잘라 보여 준다")
    if fm.get("checked") and (date.today() - date.fromisoformat(str(fm["checked"])[:10])).days > RECHECK_DAYS:
        warn(f"마지막 확인이 {RECHECK_DAYS}일을 넘었다 → {fm['checked']}")
    for url in re.findall(r"\]\((https?://[^)]+)\)", body):
        # 식당 홈페이지나 예약 사이트 첫 화면은 독자가 찾아갈 곳이라 첫 화면 규칙을 쓰지 않는다
        if urlparse(url).path not in ("", "/"):
            check_url(url, "본문")


def check_links_only(body):
    """주간·기획처럼 섹션이 자유로운 글에 쓰는 검사. 링크 규칙만 본다."""
    for m in re.finditer(r"\[[^\]]+\]\((https?://[^)]+)\)", body):
        check_url(m.group(1), "본문")
    for m in re.finditer(r"\]\((/blog/[^)]+)\)", body):
        err(f"옛 주소를 쓰고 있다 → {m.group(1)}")


def check_body(body, pub):
    headings = re.findall(r"^## (.+)$", body, re.M)
    order = []
    for h in headings:
        prefix = next((p for p in SECTION_ORDER if h.startswith(p)), None)
        if prefix is None:
            warn(f"정해진 섹션이 아닌 제목: '## {h}'")
            if "출처와 방법" in h:
                err('"출처와 방법" 섹션은 두지 않는다')
        else:
            order.append(SECTION_ORDER.index(prefix))
        if "브리핑" in h:
            warn('화면 용어는 "브리핑" 대신 "일일"')
    if order != sorted(order):
        err(f"섹션 순서는 {SECTION_ORDER} → 지금: {headings}")
    if is_weekend_edition(pub):
        if headings[:1] != ["3줄 요약"]:
            err("본문은 '## 3줄 요약'으로 시작한다")
        if "오늘의 숫자" in headings:
            warn("일요일·월요일판은 새 마감이 없다 — 오늘의 숫자 표 대신 직전 거래일 안내 한 줄로 대신한다")
    elif headings[:2] != ["3줄 요약", "오늘의 숫자"]:
        err("본문은 '## 3줄 요약', '## 오늘의 숫자'로 시작한다")

    summary = re.search(r"^## 3줄 요약\n(.*?)(?=^## )", body, re.M | re.S)
    if summary and len(re.findall(r"^\d+\. ", summary.group(1), re.M)) != 3:
        warn("3줄 요약이 세 줄이 아니다")
    if summary:
        for n, line in enumerate(re.findall(r"^\d+\. (.+)$", summary.group(1), re.M), 1):
            check_dated(line, f"3줄 요약 {n}")

    if "**분석:**" in body:
        warn('해석 표시는 "**해설:**"을 쓴다')

    section_ids = {"summary", "numbers", "rates", "market", "energy", "geo", "tech", "etc"}
    for href in re.findall(r"\]\((/[^)\s]*)\)", body):
        if href.startswith("/blog/"):
            err(f"옛 /blog/ 주소다. 조간 글은 /jogan/daily/날짜/, /jogan/weekly/날짜/, /jogan/feature/이름/ → {href}")
            continue
        m = re.fullmatch(r"/jogan/(daily|weekly|today)/\d{4}-\d{2}-\d{2}/(#(.+))?|/jogan/feature/[\w%-]+/(#.+)?|#[^/]+", href)
        if not m:
            warn(f"내부 링크 형식이 낯설다 → {href} (예: /jogan/daily/2026-09-18/#rates)")
        elif m.group(1) == "daily" and m.group(3) and m.group(3) not in section_ids:
            err(f"일일 글 섹션 주소는 {sorted(section_ids)} 중 하나 → {href}")

    # 섹션 소제목은 그 섹션의 가장 큰 사건을 담는다. 장소·대상을 늘어놓은 것은 제목이 아니다(2026-11-25 사용자 지적).
    # 나열로 보는 것: 쉼표로 셋 이상 늘어놓은 것, 또는 꾸밈 없는 이름("걸프", "핀란드만과 폴란드")이 섞인 둘 이상.
    # 숫자 속 쉼표(5,000)는 나누지 않고, "엇갈린 서울과 뉴욕"처럼 꾸밈이 붙은 구절은 이름으로 보지 않는다
    for label, sub in re.findall(r"^## (.+?) — (.+)$", body, re.M):
        items = [x.strip() for x in re.split(r",\s+", sub) if x.strip()]
        bare = [x for x in items if re.fullmatch(r"[^\s,]{1,8}|[^\s,]+(?:와|과) [^\s,]+", x)]
        if len(items) >= 3 or (len(items) >= 2 and bare) or (len(items) == 1 and re.fullmatch(r"[^\s,]+(?:와|과) [^\s,]+", sub)):
            warn(f"'## {label} — {sub}' 소제목이 나열이다 — 그 섹션의 가장 큰 사건 하나를 무엇이 어떻게 됐는지로 쓴다"
                 "(예: '90달러 아래로 내려간 브렌트'). 나머지 사건은 본문 굵은 첫 문장이 받는다")

    # "~에 따르면"이 한 섹션에 몰리면 문장마다 같은 머리가 붙어 읽기가 무겁다(2026-11-24 사용자 지적)
    for sec in re.split(r"^(?=## )", body, flags=re.M):
        title = sec.split("\n", 1)[0].removeprefix("## ").strip()
        n = sec.count("에 따르면")
        if n > ATTRIB_MAX:
            warn(f"'## {title}'에 '~에 따르면'이 {n}번이다({ATTRIB_MAX}번 안) — 매체 이름을 주어나 꾸밈말로 녹인다. "
                 "예: '[이투데이]가 전한 외국인 순매도는', '[미 재무부] 고시 10년물은', '[한국은행] 집계로', 같은 기사를 이어 쓰면 '같은 기사에서'")

    links = re.findall(r"\]\((https?://[^)\s]+)\)", body)
    if not links:
        err("본문에 출처 링크가 없다")
    for url in set(links):
        check_url(url, "본문 링크")

    # 오늘의 숫자 표에는 값까지 확인된 행만
    numbers = re.search(r"^## 오늘의 숫자\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    if numbers:
        for row in re.findall(r"^\|(.+)\|\s*$", numbers.group(1), re.M):
            cells = [c.strip() for c in row.split("|")]
            if len(cells) >= 2 and cells[1] in ("—", "-", ""):
                warn(f"오늘의 숫자 표 '{cells[0]}' 행에 값이 없다 — 값까지 확인된 행만 표에 넣고, 등락만 확인되면 본문 문장으로")

    # 출처 없는 숫자 단락 (해설·표·각주·제목 제외). 목록은 항목마다 보되,
    # 목록을 여는 바로 앞 문단에 출처가 있으면 그 출처를 이어받은 것으로 본다.
    section, prev_has_link = "", False
    for block in re.split(r"\n\s*\n", body):
        first = block.strip().split("\n")[0]
        if first.startswith("## "):
            section, prev_has_link = first, False
            continue
        if section.startswith(("## 3줄 요약", "## 오늘의 숫자")):
            continue
        is_table = first.startswith("|")
        is_footnote = first.startswith("*") and not first.startswith("**")
        is_analysis = first.startswith("**해설")
        if is_table or is_footnote or is_analysis:
            prev_has_link = False
            continue
        is_list = block.lstrip().startswith("- ")
        items = re.split(r"\n(?=\s*- )", block) if is_list else [block]
        parent_has_link = False  # 들여쓴 하위 항목은 바로 위 상위 항목의 출처를 이어받는다
        for item in items:
            text = item.strip()
            nested = is_list and len(item) - len(item.lstrip(" ")) > 0
            has_link = "](" in text
            inherited = is_list and (prev_has_link or (nested and parent_has_link))
            if re.search(r"\d", text) and not has_link and not inherited:
                warn(f"출처 링크 없이 숫자가 있는 단락({section[3:] or '처음'}): {text[:40]}…")
            if not nested:
                parent_has_link = has_link
        prev_has_link = "](" in block

    check_readability(body)
    check_next(body)


def check_next(body):
    """다음에 볼 것은 확인 방법을 쓰는 자리다. 시장 확률과 예상치는 쓰지 않는다(CLAUDE.md)."""
    m = re.search(r"^## 다음에 볼 것\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    if not m:
        return
    text = re.sub(r"\]\([^)]*\)", "]", m.group(1))
    for hit in re.finditer(r"[^.\n]{0,25}(?:확률|가능성|컨센서스|예상치|시장 예상)[^.\n]{0,25}\d+(?:\.\d+)?(?:~\d+(?:\.\d+)?)?\s*%"
                           r"|\d+(?:\.\d+)?\s*%[^.\n]{0,12}(?:확률|가능성)", text):
        warn(f"다음에 볼 것에 시장 확률·예상치가 있다 — 확인 방법으로 쓴다: '…{hit.group(0).strip()[-45:]}…'")
    # 예상치를 판단 기준으로 삼는 문장(퍼센트가 없어도). 실제 값끼리, 또는 실제 반응으로 견준다
    for hit in re.finditer(r"[^.\n]{0,30}(?:컨센서스|예상치|전망치|시장 예상)(?:와|과|를|을|보다|에)[^.\n]{0,20}", text):
        warn(f"다음에 볼 것이 예상치를 기준으로 삼는다 — 지난 실제 값이나 시장 반응으로 바꾼다: '…{hit.group(0).strip()[-50:]}…'")


def visible_len(text):
    """화면에 읽히는 글자 수. 링크 주소 "(https://…)"와 굵게 표시 "**"는 세지 않는다."""
    return len(re.sub(r"\*\*", "", re.sub(r"\]\([^)\s]*\)", "]", text)))


def check_readability(body):
    """긴 단락과 검증 과정 문구. 모두 경고이고, 원칙대로 고칠지는 읽고 판단한다.
    길이는 링크 주소를 뺀, 화면에 읽히는 글자로 잰다."""
    # 회사 이름은 영어로 쓴다(2026-10-28 사용자 결정). 정정 기록의 "앤트로픽을 Anthropic으로"는 frontmatter라 여기 안 걸린다
    for name in re.findall(r"앤트로픽|앤스로픽", body):
        warn(f"회사 이름 '{name}'은 Anthropic으로 쓴다")
        break
    for hit in INTENT_PATTERNS.finditer(body):
        around = body[max(0, hit.start() - 25):hit.end() + 10].replace("\n", " ")
        warn(f"상대의 의도를 짐작하는 말이 있다 — 본인이 밝혔거나 보도가 전한 것만 쓴다: '…{around}…'")
    section = ""
    # 빈 줄 없이 단락 바로 아래 목록이 붙으면 둘을 따로 센다
    blocks = []
    for chunk in re.split(r"\n\s*\n", body):
        if chunk.lstrip().startswith("- ") or "\n- " not in chunk:
            blocks.append(chunk)
        else:
            head, rest = chunk.split("\n- ", 1)
            blocks += [head, "- " + rest]
    for block in blocks:
        text = block.strip()
        first = text.split("\n")[0]
        if first.startswith("## "):
            section = first[3:]
            continue
        if (section.startswith(("3줄 요약", "오늘의 숫자")) or not text
                or first.startswith(("|", ">", "<", "#")) or (first.startswith("*") and not first.startswith("**"))):
            continue
        where = section or "처음"
        if text.startswith("- "):
            for item in re.split(r"\n(?=- )", text):
                head = item.strip()[:30]
                if visible_len(item) > LIST_ITEM_MAX:
                    warn(f"목록 항목이 길다({where}, {visible_len(item)}자): {head}… — 세 갈래를 줄 나눠 쓰고 갈래마다 한두 문장으로")
                else:
                    for line in item.split("\n"):
                        if visible_len(line.strip()) > LIST_LINE_MAX:
                            warn(f"목록 항목의 한 줄이 길다({where}, {visible_len(line.strip())}자): {head}… — 줄을 나눈다")
                            break
        elif visible_len(text) > PARA_MAX:
            warn(f"단락이 길다({where}, {visible_len(text)}자): {text[:30]}… — 할 말이 둘이면 나누고, 첫 문장을 받치지 않는 사실은 뺀다")

    trailing = len(TRAILING_SOURCE.findall(body))
    if trailing > TRAILING_SOURCE_MAX:
        warn(f"문장 끝 괄호 출처가 {trailing}곳이다 — 문장의 매체·기관·회사 이름에 링크를 걸고(\"[뉴스핌](…)에 따르면\"), "
             f"이름이 없는 문장에만 괄호로 단다(docs/post-format.md 4절)")

    hits = [(m.start(), m.group(0)) for m in PROCESS_PATTERNS.finditer(body)]
    if hits:
        clean = lambda t: re.sub(r"\s+", " ", re.sub(r"\*\*|\[|\]\([^)]*\)?", "", t)).strip()
        samples = ", ".join(f"'…{clean(body[max(0, i - 15):i + len(w) + 10])}…'" for i, w in hits[:4])
        warn(f"본문에 검증 과정 문구가 {len(hits)}곳 있다 — 과정은 desk-report로, 본문에는 결과만(값이 갈리면 범위, 종가가 아니면 '장중'). "
             f"보도가 갈린 것 자체가 뉴스일 때만 둔다. 예: {samples}")


def check_tracking(path, pub):
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        err(f"tracking.json을 읽을 수 없다: {e}")
        return
    if data.get("asOf") != pub:
        warn(f"tracking.json asOf({data.get('asOf')})가 글 날짜({pub})와 다르다")
    topics = data.get("topics")
    if not isinstance(topics, list) or not topics:
        err("tracking.json topics가 비었다")
        return
    if len(topics) > 7:
        warn(f"추적 토픽이 {len(topics)}개다(다섯~여섯 개 권장)")
    for n, t in enumerate(topics, 1):
        if not all(is_str(t.get(f)) for f in ("name", "trend", "status", "note")):
            err(f"tracking topic {n}: name·trend·status·note가 모두 있어야 한다")
        elif t["trend"] not in TRENDS:
            err(f"tracking topic {n} trend는 {sorted(TRENDS)} 중 하나 → {t['trend']}")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    text = open(sys.argv[1], encoding="utf-8").read()
    fm, body = load_frontmatter(text)
    if re.search(r"<title[\s>]", body):
        err("본문 SVG에 <title>이 있다 — 네이버가 페이지 제목이 여럿인 것으로 본다. "
            "마우스를 올리면 뜨는 값은 data-tip으로 단다(scripts/chart.py)")
    if fm and "/content/terms/" in sys.argv[1].replace("\\", "/"):
        check_term(fm, body)
        check_links_only(body)
        fm = None  # 아래 글 검사는 건너뛴다
        pub = None
    if fm and "/content/travel/" in sys.argv[1].replace("\\", "/"):
        check_travel(fm, body)
        fm = None
    if fm:
        pub = check_frontmatter(fm)
        tags = fm.get("tags")
        kind = tags[0] if isinstance(tags, list) and tags else ""
        # 1면 데이터와 고정 섹션 순서는 일일 글의 규칙이다.
        # 주간 흐름과 기획은 제목을 자유롭게 달고 front도 두지 않는다.
        if kind == "일일":
            check_front(fm, body)
            check_body(body, pub)
        else:
            check_links_only(body)
            if kind == "주간":
                check_weekly(fm, body)
            if not fm.get("period"):
                err(f"{kind} 글은 period: {{ from, to }}로 다루는 기간을 적어야 한다")
        if len(sys.argv) > 2:
            check_tracking(sys.argv[2], pub)
    for m in errors:
        print(f"오류: {m}")
    for m in warnings:
        print(f"경고: {m}")
    print(f"\n오류 {len(errors)}건, 경고 {len(warnings)}건")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
