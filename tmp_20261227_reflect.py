#!/usr/bin/env python3
# 2026-12-27 취업 공고 반영 — 제미나이·뮤즈 12-27 드라이브 문서의 확정 건 3건.
# 경량 반영: 두 리포트 모두 원문 검증을 마친 확정 건이라 지도 API 재호출 없이 리포트 제시값을 그대로 넣는다.
#  - 안정권(stable): 아모레퍼시픽 그루밍브랜드팀(비레디,오딧세이) 디자이너 계약직 (뮤즈)
#  - 일반 추천(recs): 아더앤컴퍼니 주얼리&패션 브랜드 비주얼 컨텐츠 디자이너 (뮤즈)
#  - 교육 강사(instructor): 주식회사 컬리 HRD/OD 담당자 (AX Culture & Learning) (제미나이)
# 규칙 정리(2026-12-26 확정): 학원·직업훈련 강사 및 단순 교육 운영·매니저 3건 → instructor_excluded 이동
#  - edu-mbc, edu-greenbun, edu-smsol
import json, io, re
from datetime import datetime

P = 'data/recs.json'
d = json.load(open(P, encoding='utf-8'))

existing_ids = set()
for k in ('recs', 'stable', 'instructor', 'challenge'):
    for r in d.get(k, []):
        existing_ids.add(r.get('id'))

recs_new = [
    {
        "id": "otherand",
        "co": "아더앤컴퍼니",
        "title": "주얼리&패션 브랜드 비주얼 컨텐츠 디자이너",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50595415",
        "deadline": "2027-01-24(일)",
        "region": "서울 중구 충무로5가",
        "addr": "서울 중구 충무로5가 충무로 63",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 75, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 75분 (경로 미표기)"],
        "emp": "정규직(수습기간 3개월)",
        "empType": "정규직",
        "career": "경력무관",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "온라인몰·SNS·프로모션 비주얼 콘텐츠",
            "시즌 캠페인·룩북·상세페이지",
            "오프라인 매장 VMD·POP 디자인"
        ],
        "req": [
            "경력무관",
            "포토샵·일러스트레이터 필수",
            "Figma 필수 표기 없음 확인"
        ],
        "prefer": ["아임웹 활용 우대"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력무관"},
            {"k": "Figma 필수", "v": "명시 없음 — Figma 필수 표기 없음 확인 (리포트)"},
            {"k": "편도 90분", "v": "통과 · 약 75분 (여유 15분, 추정치)"}
        ],
        "fit": "주얼리·패션 브랜드의 비주얼 콘텐츠 디자이너 자리다. 온라인몰·SNS·프로모션 비주얼 콘텐츠와 시즌 캠페인·룩북·상세페이지, 오프라인 매장 VMD·POP 디자인을 맡는다. 정규직(수습기간 3개월), 경력무관, 포토샵·일러스트레이터 필수에 아임웹 활용 우대다. 중구 충무로5가까지 약 75분이며 마감은 2027-01-24(일)이다.",
        "notes": [
            "마감 2027-01-24(일) — 오늘 12-27 기준 28일 남음.",
            "정규직(수습기간 3개월), 경력무관, 포토샵·일러스트레이터 필수, 아임웹 활용 우대.",
            "근무지: 서울 중구 충무로5가 충무로 63.",
            "충무로5가까지 약 75분 — 뮤즈 12-27 리포트 추정치(경로 미표기).",
            "학력·급여·근무시간·복리후생·전형 절차는 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-27 리포트 확정 건(제미나이는 당일 뮤즈 중복으로 제외) — 원문에서 Figma 필수 표기 없음 확인."
        ],
        "size": "강소기업",
        "sizeNote": "고용노동부 선정 강소기업 · 잡코리아 중소기업 표기",
        "status": "접수중"
    }
]

stable_new = [
    {
        "id": "amorepacific",
        "co": "아모레퍼시픽",
        "size": "중견기업",
        "sizeNote": "코스피 상장사 · 아모레퍼시픽그룹 계열사 (잡코리아 표기)",
        "title": "AMOREPACIFIC 그루밍브랜드팀(비레디,오딧세이) 디자이너 계약직 모집공고",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50580733",
        "empType": "계약직",
        "emp": "계약직(근무기간 6개월, 2027.01~2027.06)",
        "status": "접수중",
        "deadline": "2026-12-29(화)",
        "region": "서울 용산구 한강로2가",
        "addr": "서울 용산구 한강로2가 한강대로 100",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 80, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 80분 (경로 미표기)"],
        "career": "경력무관",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "화장품 상세페이지 신규·수정",
            "광고·지면·SNS 소재 등 웹디자인 전반",
            "단상자 제작·감리"
        ],
        "req": [
            "경력무관",
            "일러스트레이터·포토샵·애프터이펙트 등 Adobe 툴 활용 가능자",
            "Figma 필수 표기 없음 확인"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력무관"},
            {"k": "Figma 필수", "v": "명시 없음 — Figma 필수 표기 없음 확인 (리포트)"},
            {"k": "편도 90분", "v": "통과 · 약 80분 (여유 10분, 추정치)"}
        ],
        "fit": "아모레퍼시픽 그루밍브랜드팀(비레디·오딧세이)의 디자이너 계약직 자리다. 화장품 상세페이지 신규·수정, 광고·지면·SNS 소재 등 웹디자인 전반과 단상자 제작·감리를 맡는다. 계약직(근무기간 6개월, 2027.01~2027.06), 경력무관, 일러스트레이터·포토샵·애프터이펙트 등 Adobe 툴 활용 가능자를 본다. 용산구 한강로2가까지 약 80분이며 마감은 2026-12-29(화)다.",
        "notes": [
            "마감 2026-12-29(화) — 오늘 12-27 기준 2일 남음. 본문 접수기간 표기는 12-29, 플랫폼 마감 표기는 12-30 — 이른 날짜(12-29) 기준으로 적는다.",
            "계약직(근무기간 6개월, 2027.01~2027.06), 경력무관, 일러스트레이터·포토샵·애프터이펙트 등 Adobe 툴 활용 가능자.",
            "규모: 중견기업 · 코스피 상장사 · 아모레퍼시픽그룹 계열사 (잡코리아 표기).",
            "근무지: 서울 용산구 한강로2가 한강대로 100.",
            "용산 한강로2가까지 약 80분 — 뮤즈 12-27 리포트 추정치(경로 미표기). 여유 10분으로 출근 시간대 재확인 권장.",
            "학력·급여·근무시간·복리후생·전형 절차는 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-27 리포트 확정 건(제미나이는 당일 뮤즈 중복으로 제외) — 원문에서 Figma 필수 표기 없음 확인."
        ]
    }
]

instructor_new = [
    {
        "kind": "edu",
        "status": "접수중",
        "id": "edu-kurly",
        "cat": "기업교육·HRD",
        "sec": "기업·HRD",
        "co": "주식회사 컬리",
        "title": "HRD/OD 담당자 (AX Culture & Learning)",
        "url": "https://www.wanted.co.kr/wd/402215",
        "deadline": "상시채용",
        "region": "서울 강남구 테헤란로 133",
        "addr": "서울 강남구 테헤란로 133",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 56, "km": 20.0, "dep": None, "arr": None, "walk": None,
        "route": ["버스 57 → 수인분당선 → 버스 146 (리포트 제시, 20.0km)"],
        "emp": "정규직",
        "empType": "정규직",
        "career": "경력 4년 이상 (상한 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "AX 환경에 맞는 일하는 방식·리더십 변화관리 설계",
            "사내 커뮤니케이션 기획·운영",
            "리더십·온보딩·직무역량 학습 체계(L&D) 설계 및 워크숍 운영"
        ],
        "req": [
            "조직개발(OD)·조직문화 또는 학습경험(L&D) 기획·운영 경력 4년 이상 (상한 없음)",
            "워크숍 설계·퍼실리테이션",
            "기획·문서화 및 일상적 AI 툴 활용 역량",
            "Figma 필수 없음 — 리포트 확인"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["원티드 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력 4년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — 리포트 'Figma 필수 없음'"},
            {"k": "편도 90분", "v": "통과 · 약 56분 (여유 34분, 추정치)"}
        ],
        "fit": "컬리의 HRD/OD 담당자(AX Culture & Learning) 자리다. AX 환경에 맞는 일하는 방식·리더십 변화관리 설계, 사내 커뮤니케이션 기획·운영, 리더십·온보딩·직무역량 학습 체계(L&D) 설계 및 워크숍 운영을 맡는다. 정규직, 조직개발(OD)·조직문화 또는 학습경험(L&D) 기획·운영 경력 4년 이상(상한 없음), 강남구 테헤란로 133까지 약 56분이며 상시채용이다.",
        "notes": [
            "상시채용 — 오늘 12-27 기준 마감일 없음.",
            "정규직, 경력 4년 이상(상한 없음), 워크숍 설계·퍼실리테이션, 기획·문서화 및 일상적 AI 툴 활용 역량.",
            "교육 강사 섹션(기업 사내교육·HRD) — 2026-12-26 확정 제외 규칙(학원·직업훈련 강사·단순 교육 운영 제외)에 해당하지 않는 기업 HRD 직무.",
            "규모: 중견기업 (리포트 표기).",
            "근무지: 서울 강남구 테헤란로 133 · 약 56분(20.0km) — 제미나이 12-27 리포트 추정치(버스 57 → 수인분당선 → 버스 146).",
            "학력·급여·근무시간·복리후생·전형 절차는 리포트에 없어 원문에서 확인해야 한다.",
            "제미나이 12-27 리포트 확정 건 — 원티드 원문에서 공고·근무지·마감·자격요건 확인."
        ],
        "size": "중견기업",
        "sizeNote": "리포트 표기"
    }
]

# ---- 학원·직업훈련 강사 및 단순 교육 운영 제외 정리 (2026-12-26 확정 규칙) ----
EXCLUDE_REASON = "학원·직업훈련 강사 및 단순 교육 운영 제외(2026-12-26 확정)"
EXCLUDE_DETAILS = {
    "edu-mbc": "국비지원 직업훈련(IT·건축·게임·영상) 학원 강사 — 2026-12-26 확정 제외 규칙(학원·직업훈련 강사 및 단순 교육 운영·매니저 제외, 교육 강사 섹션은 기업 사내교육·HRD만 유지)으로 제외. 마감 2026-12-31(목) 23:59, 편도 48분, 계약직, 경력 2년 이상. job_feedback 12-23에도 skip(경력 상한).",
    "edu-greenbun": "영상편집(국기·과정평가형·AI·멀티미디어) 학원 강사 — 2026-12-26 확정 제외 규칙(학원·직업훈련 강사 및 단순 교육 운영·매니저 제외)으로 제외. 마감 2026-12-27(일), 편도 43분, 계약직, 성남 분당구 구미동. job_feedback 12-23에도 skip(직무 불일치).",
    "edu-smsol": "교육운영매니저(단순 교육 운영) — 2026-12-26 확정 제외 규칙(학원·직업훈련 강사 및 단순 교육 운영·매니저 제외)으로 제외. 마감 2026-12-30(수) · 채용 시 마감, 편도 68분, 정규직(수습 3개월), 강남구 역삼동. job_feedback 12-23에도 skip(연봉/처우 부족)."
}
EXCLUDE_IDS = ["edu-mbc", "edu-greenbun", "edu-smsol"]

# ---- 중복 id 확인 ----
new_ids = [x['id'] for x in recs_new] + [x['id'] for x in stable_new] + [x['id'] for x in instructor_new]
assert len(new_ids) == len(set(new_ids)), 'duplicate ids in new entries'
assert not (set(new_ids) & existing_ids), set(new_ids) & existing_ids

before = {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')}

# ---- 만료 점검 (2026-12-27 기준, 2026-12-27 이전 마감 활성 항목) ----
expired = {'recs': [], 'instructor': [], 'challenge': []}
for k in ('recs', 'instructor', 'challenge'):
    keep = []
    for r in d[k]:
        dl = r.get('deadline') or ''
        m = re.match(r'(\d{4}-\d{2}-\d{2})', dl)
        if m and m.group(1) < '2026-12-27':
            expired[k].append(r)
        else:
            keep.append(r)
    d[k] = keep
print('expired:', {k: [(r['id'], r['co'], r.get('deadline')) for r in v] for k, v in expired.items()})
assert not any(expired.values()), 'unexpected expired entries — handle before continuing'

# ---- 규칙 제외: instructor → instructor_excluded ----
moved = []
kept_instructor = []
for r in d['instructor']:
    if r.get('id') in EXCLUDE_IDS:
        moved.append(r)
    else:
        kept_instructor.append(r)
assert len(moved) == len(EXCLUDE_IDS), [r.get('id') for r in moved]
d['instructor'] = kept_instructor

instructor_excluded_new = []
for r in moved:
    instructor_excluded_new.append({
        "co": r.get('co'),
        "title": r.get('title'),
        "region": r.get('region'),
        "deadline": r.get('deadline'),
        "min": r.get('min'),
        "empType": r.get('empType'),
        "size": r.get('size'),
        "reason": EXCLUDE_REASON,
        "detail": EXCLUDE_DETAILS[r['id']]
    })

# ---- 신규 반영 (신규를 맨 앞에) ----
d['recs'] = recs_new + d['recs']
d['stable'] = stable_new + d['stable']
d['instructor'] = instructor_new + d['instructor']
d['instructor_excluded'] = instructor_excluded_new + d['instructor_excluded']

now = datetime.now()
wd = ['월', '화', '수', '목', '금', '토', '일'][now.weekday()]
stamp = f"{now.strftime('%Y-%m-%d')}({wd}) {now.strftime('%H:%M')}"
d['as_of'] = stamp
d['edu_as_of'] = f"{stamp} 확인 · 제미나이·뮤즈 드라이브 리포트 2건 반영(메일 신규 없음) · 학원/직업훈련/단순운영 3건 제외 정리"
d['route_basis'] = d['route_basis'].replace('12-19~12-26', '12-19~12-27')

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
print('as_of:', d['as_of'])
print('edu_as_of:', d['edu_as_of'])
print('route_basis:', d['route_basis'])
print('before', before)
print('after  ', {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')})
print('total', total)
