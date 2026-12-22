#!/usr/bin/env python3
# 2026-12-22 취업 공고 반영 — 제미나이·뮤즈 12-22 드라이브 문서의 확정 건.
# 경량 반영: 리포트에 이미 검증된 확정 건이므로 지도 API 재호출 없이 리포트 제시값 그대로 넣는다.
# 일반 4건(예술의전당·그리플랜·위딘미디어그룹·더위드인), 번외·도전 1건((주)어댑트).
# 제외: (주)더블유컴퓨터아트학원천호점 — 공고명에 (프리랜서) 명시 → instructor_excluded 기록.
import json, io, re

P = 'data/recs.json'
d = json.load(open(P, encoding='utf-8'))

existing_ids = set()
for k in ('recs', 'stable', 'instructor', 'challenge'):
    for r in d.get(k, []):
        existing_ids.add(r.get('id'))

recs_new = [
    {
        "id": "seoularts",
        "co": "예술의전당",
        "title": "2026년 5차 [일반직 계약직] (디자이너) (계약직 1년)",
        "url": "https://www.saramin.co.kr/zf_user/jobs/relay/view?view_type=list&rec_idx=55855006",
        "deadline": "2026-12-29(화) 17:00",
        "region": "서울 서초구 서초동",
        "addr": "서울 서초구 남부순환로 2406",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 65, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["버스 60 → 9202 → 641 (리포트 제시)"],
        "emp": "계약직 1년",
        "empType": "계약직",
        "career": "경력무관 (신입 지원 가능)",
        "edu": "학력무관",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "공연·전시 홍보물·포스터·배너·디지털 콘텐츠 등 시각·콘텐츠 디자인",
            "채널 홍보 업무 수행"
        ],
        "req": [
            "경력무관",
            "학력무관",
            "'27.2.10 임용 예정",
            "컬러리스트산업기사·컴퓨터그래픽기능사·유관 경력 우대"
        ],
        "prefer": ["컬러리스트산업기사·컴퓨터그래픽기능사·유관 경력 우대"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["사람인 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력무관"},
            {"k": "Figma 필수", "v": "명시 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 65분 (여유 25분)"}
        ],
        "fit": "공공 공연시설의 홍보물·포스터·디지털 콘텐츠를 다루는 디자이너 자리다. 경력·학력 무관에 계약직 1년이고, 서초동까지 약 65분으로 여유가 있다. 마감이 12-29 17:00으로 일주일 남았다.",
        "notes": [
            "마감 2026-12-29(화) 17:00 — 오늘 12-22 기준 7일 남음.",
            "계약직 1년, 경력무관·학력무관, '27.2.10 임용 예정.",
            "원문상 Figma 필수 명시 없음. 급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "제미나이 12-22 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "342명 · 공연시설 운영업 (리포트 표기)",
        "status": "접수중"
    },
    {
        "id": "griplan",
        "co": "그리플랜",
        "title": "아마존 콘텐츠 디자이너 채용 (경력 1년 이상)",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50427100",
        "deadline": "2026-12-24(목)",
        "region": "서울 성동구 성수동1가",
        "addr": "리포트에 상세주소 미표기 — 원문 확인",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 70, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 70분 (경로 미표기)"],
        "emp": "정규직 (주 1회 재택)",
        "empType": "정규직",
        "career": "경력 1년 이상 (상한 없음)",
        "edu": "학력무관",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "주 1회 재택",
        "duties": [
            "아마존 리스팅 메인·서브 이미지 디자인",
            "A+ 콘텐츠·브랜드 스토어 디자인",
            "광고 이미지·짧은 영상 소재 편집"
        ],
        "req": [
            "경력 1년 이상",
            "학력무관",
            "이커머스·브랜드 디자인 실무 경험",
            "Photoshop·Illustrator 숙련",
            "상세페이지·배너 포트폴리오"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["주 1회 재택 (리포트 표기)"],
        "submit": ["잡코리아 즉시지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력 1년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — Photoshop·Illustrator 숙련"},
            {"k": "편도 90분", "v": "통과 · 약 70분 (여유 20분, 추정치)"}
        ],
        "fit": "아마존 리스팅 이미지·A+ 콘텐츠를 만드는 이커머스 콘텐츠 디자이너 자리다. 상세페이지·배너 실무와 맞고 경력 1년 이상·학력무관, 주 1회 재택이 있다. 다만 마감이 12-24로 이틀 남았다.",
        "notes": [
            "마감 2026-12-24(목) — 오늘 12-22 기준 이틀 남음.",
            "정규직(주 1회 재택), 경력 1년 이상·학력무관, Photoshop·Illustrator 숙련, 포트폴리오 필수.",
            "통근 약 70분은 뮤즈 리포트 추정치(경로·지도 실측 없음) — 원문에서 근무지 재확인 권장.",
            "급여·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-22 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 이커머스 콘텐츠",
        "status": "접수중"
    },
    {
        "id": "withindm",
        "co": "위딘미디어그룹",
        "title": "이미지 콘텐츠 디자이너 - 경력",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50465215",
        "deadline": "2026-12-31(목)",
        "region": "서울 구로구 구로동",
        "addr": "리포트에 상세주소 미표기 — 원문 확인",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 85, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 85분 (경로 미표기)"],
        "emp": "정규직",
        "empType": "정규직",
        "career": "경력 1년 이상 (상한 없음)",
        "edu": "전문대졸 이상",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "카드뉴스·랜딩페이지·배너 등 디지털마케팅 광고디자인",
            "SNS 채널 콘텐츠와 바이럴 영상 썸네일 제작"
        ],
        "req": [
            "경력 1년 이상",
            "전문대졸 이상",
            "Adobe 툴 능숙",
            "모션그래픽 가능",
            "디자인 관련 전공",
            "포트폴리오 필수"
        ],
        "prefer": ["모션그래픽 가능 우대"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 — 포트폴리오 첨부"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력 1년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — Adobe 툴 능숙"},
            {"k": "편도 90분", "v": "통과 · 약 85분 (여유 5분, 추정치)"}
        ],
        "fit": "카드뉴스·랜딩페이지·배너 등 디지털마케팅 광고물과 SNS 콘텐츠를 만드는 자리다. 정규직에 경력 1년 이상·전문대졸 이상으로 문턱이 낮은 편이고 마감도 12-31로 남아 있다. 다만 구로동까지 약 85분으로 여유가 5분뿐이다.",
        "notes": [
            "마감 2026-12-31(목) — 오늘 12-22 기준 9일 남음.",
            "정규직, 경력 1년 이상(상한 없음)·전문대졸 이상, Adobe 툴 능숙·모션그래픽 가능·디자인 관련 전공, 포트폴리오 필수.",
            "구로동까지 약 85분 — 뮤즈 리포트 추정치, 출근 시간대 재확인 권장.",
            "급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-22 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 디지털마케팅 미디어",
        "status": "접수중"
    },
    {
        "id": "thewithin",
        "co": "더위드인",
        "title": "편집디자인, 경력자 채용(2년 이상)",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50466498",
        "deadline": "2027-01-01(금)",
        "region": "서울 영등포구 양평동3가",
        "addr": "리포트에 상세주소 미표기 — 원문 확인",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 85, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 85분 (경로 미표기)"],
        "emp": "정규직",
        "empType": "정규직",
        "career": "경력 2년 이상 (상한 없음)",
        "edu": "학력무관",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "국내외 학술대회 책자(초록집·프로그램북) 편집",
            "학술행사 포스터·팸플릿·배너 디자인"
        ],
        "req": [
            "경력 2년 이상 (상한 없음)",
            "학력무관",
            "Illustrator·InDesign·Photoshop 활용",
            "포트폴리오 첨부"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 — 포트폴리오 첨부"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력 2년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — Illustrator·InDesign·Photoshop 활용"},
            {"k": "편도 90분", "v": "통과 · 약 85분 (여유 5분, 추정치)"}
        ],
        "fit": "학술대회 책자(초록집·프로그램북)와 학술행사 인쇄물을 만드는 편집디자이너 자리다. InDesign 기반 출판·편집 실무와 맞고 학력무관·경력 2년 이상(상한 없음)이다. 다만 영등포 양평동까지 약 85분으로 여유가 5분뿐이다.",
        "notes": [
            "마감 2027-01-01(금) — 오늘 12-22 기준 10일 남음.",
            "정규직, 경력 2년 이상(상한 없음)·학력무관, Illustrator·InDesign·Photoshop 활용, 포트폴리오 첨부.",
            "영등포 양평동3가까지 약 85분 — 뮤즈 리포트 추정치, 출근 시간대 재확인 권장.",
            "급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-22 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 학술행사·출판 편집",
        "status": "접수중"
    },
]

instructor_new = []

challenge_new = [
    {
        "kind": "chal",
        "status": "접수중",
        "id": "ch-adapt",
        "cat": "아트디렉터(브랜드)",
        "sec": "아트디렉터",
        "co": "(주)어댑트",
        "title": "디자인 Lead.",
        "url": "https://www.saramin.co.kr/zf_user/jobs/relay/view?view_type=list&rec_idx=55876382",
        "deadline": "2027-01-16(토)",
        "region": "서울 강남구 삼성동",
        "addr": "서울 강남구 삼성로 534 싹아트센터2 4층",
        "access": "삼성중앙역 500m",
        "min": 63, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["버스 60 → 3420 → 360 (리포트 제시)"],
        "emp": "정규직",
        "empType": "정규직",
        "career": "경력직 (상한 없음)",
        "edu": "고졸 이상",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "브랜드·BX/BI·패키지·광고·디지털 그래픽 디자인 리딩",
            "비주얼 컨셉 디렉팅"
        ],
        "req": [
            "경력직 (상한 없음)",
            "고졸 이상",
            "PhotoShop 등 활용"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["사람인 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력직, 상한 없음"},
            {"k": "Figma 필수", "v": "명시 없음 — PhotoShop 등 활용"},
            {"k": "편도 90분", "v": "통과 · 63분 (여유 27분)"}
        ],
        "fit": "건강기능식품·뷰티 브랜드의 디자인 리드를 맡는 자리다. BX/BI·패키지·광고를 아우르는 디렉팅 경험이 핵심이고, 삼성동까지 63분이다. 마감이 2027-01-16으로 넉넉하다.",
        "notes": [
            "번외·도전 섹션 — 디자인 리드(아트디렉터) 트랙.",
            "마감 2027-01-16(토) — 오늘 12-22 기준 25일 남음.",
            "정규직, 경력직(상한 없음)·고졸 이상, PhotoShop 등 활용. 건강기능식품·뷰티 브랜드.",
            "급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "제미나이 12-22 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 건강기능식품·뷰티 브랜드",
    },
]

instructor_excluded_new = [
    {
        "co": "(주)더블유컴퓨터아트학원천호점",
        "title": "2D 그래픽 포토샵 일러스트 AI크리에이터 강사 채용[천호점] (프리랜서)",
        "region": "서울 강동구 천호동",
        "deadline": "2027-01-14",
        "min": 46,
        "empType": "프리랜서",
        "size": "중소기업",
        "reason": "프리랜서 제외 규칙",
        "detail": "공고명에 (프리랜서)가 명시돼 고정 제외 규칙(프리랜서·재택근무는 허용)으로 제외. 천호역 300m·편도 약 46분, 포토샵·일러스트·2D 그래픽 강의. 제미나이 12-22 리포트 확정 건."
    },
]

challenge_excluded_new = []

# ---- 중복 id 확인 ----
new_ids = [x['id'] for x in recs_new] + [x['id'] for x in instructor_new] + [x['id'] for x in challenge_new]
assert len(new_ids) == len(set(new_ids)), 'duplicate ids in new entries'
assert not (set(new_ids) & existing_ids), set(new_ids) & existing_ids

# ---- 만료 정리 (2026-12-22 기준, 2026-12-21 이전 마감 활성 항목) ----
before = {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')}
excluded_new = []
expired = {'recs': [], 'instructor': [], 'challenge': []}
for k in ('recs', 'instructor', 'challenge'):
    keep = []
    for r in d[k]:
        dl = r.get('deadline') or ''
        m = re.match(r'(\d{4}-\d{2}-\d{2})', dl)
        if m and m.group(1) < '2026-12-22':
            expired[k].append(r)
        else:
            keep.append(r)
    d[k] = keep

print('expired:', {k: [(r['id'], r['co'], r.get('deadline')) for r in v] for k, v in expired.items()})

for r in expired['recs']:
    excluded_new.append({
        "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
        "deadline": (re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '').group(1) if re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '') else r.get('deadline')),
        "min": r.get('min'), "empType": r.get('empType'), "size": r.get('size'),
        "reason": "공고 마감",
        "detail": "2026-12-21 이전 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })
for r in expired['challenge']:
    challenge_excluded_new.append({
        "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
        "deadline": (re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '').group(1) if re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '') else r.get('deadline')),
        "min": r.get('min'), "reason": "공고 마감",
        "detail": "2026-12-21 이전 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })

# ---- 신규 반영 (신규를 맨 앞에) ----
d['recs'] = recs_new + d['recs']
d['excluded'] = excluded_new + d['excluded']
d['instructor'] = instructor_new + d['instructor']
d['instructor_excluded'] = instructor_excluded_new + d['instructor_excluded']
d['challenge'] = challenge_new + d['challenge']
d['challenge_excluded'] = challenge_excluded_new + d['challenge_excluded']

d['as_of'] = "2026-12-22(화) 09:10"
d['edu_as_of'] = "2026-12-22(화) 09:10 확인 · 제미나이·뮤즈 드라이브 리포트 + 사람인·잡코리아·원티드·직행 원문 검증"
d['route_basis'] = ("Google Maps 대중교통, 2026-12-21(월) 07:50~08:15 출발 기준 편도(12-18 이전 반영분 실측) · "
                    "12-19~12-22 신규 반영분은 리포트 제시 추정치. 실시간 값이라 같은 날에도 몇 분 변동됨.")

with io.open(P, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write('\n')

inline = 'window.REC_DATA=' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + ';'
for page in ('index.html', 'gemini.html'):
    s = io.open(page, encoding='utf-8').read()
    key = '<script id="rec-data">'
    a = s.index(key) + len(key)
    b = s.index('</script>', a)
    s = s[:a] + inline + s[b:]
    io.open(page, 'w', encoding='utf-8').write(s)
    print(page, 'inlined', len(inline))

total = len(d['recs']) + len(d['stable']) + len(d['instructor']) + len(d['challenge'])
print('before', before)
print('after  ', {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')})
print('total', total)
