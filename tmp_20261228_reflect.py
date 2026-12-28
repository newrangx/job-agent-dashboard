#!/usr/bin/env python3
# 2026-12-28 취업 공고 반영 — 제미나이·뮤즈 12-28 드라이브 문서의 확정 건 3건.
# 경량 반영: 두 리포트 모두 원문·마감·90분·제외 규칙 검증을 마친 확정 건이라 지도 API 재호출 없이 리포트 제시값을 그대로 넣는다.
#  - 일반 추천(recs): (주)모우컴 그래픽·브랜드·패키지 디자이너 (제미나이)
#  - 일반 추천(recs): ㈜디자인공감 시각 편집디자이너 (뮤즈)
#  - 일반 추천(recs): ㈜에스컴퍼니 블랑로더 화장품 브랜드 패키지 디자이너 (뮤즈)
# 만료 정리(2026-12-27 마감 4건) → excluded 맨 앞으로 이동
#  - recs: manpowerkr / stable: twosome, tossbank, hgreenfood
import json, io, re
from datetime import datetime

P = 'data/recs.json'
d = json.load(open(P, encoding='utf-8'))

existing_ids = set()
for k in ('recs', 'stable', 'instructor', 'challenge'):
    for r in d.get(k, []):
        existing_ids.add(r.get('id'))
existing_names = set()
for k in ('recs', 'stable', 'instructor', 'challenge'):
    for r in d.get(k, []):
        existing_names.add(r.get('co'))

recs_new = [
    {
        "id": "mowcom",
        "co": "(주)모우컴",
        "title": "[2027년 채용] 모우컴 그래픽·브랜드·패키지 디자이너 모집",
        "url": "https://www.saramin.co.kr/zf_user/jobs/view?rec_idx=55773114",
        "deadline": "상시채용",
        "region": "서울 성동구 성수동2가",
        "addr": "서울 성동구 성수이로 66 서울숲 드림타워 607호",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 61, "km": 16.9, "dep": None, "arr": None, "walk": None,
        "route": ["버스 57 → 지하철 8호선 → 버스 2412 (리포트 제시, 16.9km)"],
        "emp": "정규직(수습기간 3개월)",
        "empType": "정규직",
        "career": "경력 2년 이상 (상한 없음)",
        "edu": "대졸(2,3년) 이상",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "그래픽·광고·브랜드·편집디자인",
            "로고·패키지·포스터·상세페이지·브로슈어·POP 제작",
            "오프라인 마케팅 홍보물 디자인"
        ],
        "req": [
            "경력 2년 이상 (상한 없음)",
            "대졸(2,3년) 이상",
            "Figma/Adobe XD 필수·하드코딩 요건 없음"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["사람인 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력 2년 이상 (상한 없음)"},
            {"k": "Figma 필수", "v": "명시 없음 — Figma/Adobe XD 필수·하드코딩 요건 없음 (리포트)"},
            {"k": "편도 90분", "v": "통과 · 약 61분 (여유 29분, 추정치)"}
        ],
        "fit": "모우컴의 그래픽·브랜드·패키지 디자이너 자리다. 그래픽·광고·브랜드·편집디자인, 로고·패키지·포스터·상세페이지·브로슈어·POP 제작과 오프라인 마케팅 홍보물 디자인을 맡는다. 정규직(수습기간 3개월), 경력 2년 이상(상한 없음), 대졸(2,3년) 이상이고 Figma/Adobe XD 필수 요건은 없다. 성동구 성수동2가까지 약 61분(16.9km)이며 상시채용이다.",
        "notes": [
            "상시채용 — 오늘 12-28 기준 마감일 없음.",
            "정규직(수습기간 3개월), 경력 2년 이상(상한 없음), 대졸(2,3년) 이상.",
            "규모: 중소기업 · 설립 2013년 · 업력 14년차 (리포트 표기).",
            "근무지: 서울 성동구 성수이로 66 서울숲 드림타워 607호.",
            "성수동2가까지 약 61분(16.9km) — 제미나이 12-28 리포트 추정치(버스 57 → 지하철 8호선 → 버스 2412).",
            "Figma/Adobe XD 필수·하드코딩 요건 없음 — 리포트 확인.",
            "급여·근무시간·우대사항·복리후생·전형 절차는 리포트에 없어 원문에서 확인해야 한다.",
            "제미나이 12-28 리포트 확정 건 — 사람인 원문에서 공고·근무지·마감·자격요건 확인. 뮤즈 리포트에는 동일 건 없음."
        ],
        "size": "중소기업",
        "sizeNote": "설립 2013년 · 업력 14년차 (리포트 표기)",
        "status": "접수중"
    },
    {
        "id": "designgonggam",
        "co": "㈜디자인공감",
        "title": "(충원)시각 편집디자이너 대리급 이상 모집",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50474824",
        "deadline": "2027-01-02(토)",
        "region": "서울 중구 무교동",
        "addr": "서울 중구 무교로 32 (무교동, 효령빌딩) 9층",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 75, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 75분 (경로 미표기)"],
        "emp": "정규직",
        "empType": "정규직",
        "career": "경력 1년 이상",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "편집·광고 디자인",
            "카탈로그·리플렛·포스터·PPT",
            "CI/BI·패키지·정기간행물 디자인"
        ],
        "req": [
            "경력 1년 이상",
            "Illustrator·InDesign·Photoshop 활용",
            "Figma 필수 표기 없음 확인"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력 1년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — Figma 필수 표기 없음 확인 (직행 원문 본문 대조)"},
            {"k": "편도 90분", "v": "통과 · 약 75분 (여유 15분, 추정치)"}
        ],
        "fit": "디자인공감의 시각 편집디자이너(대리급 이상) 자리다. 편집·광고 디자인, 카탈로그·리플렛·포스터·PPT, CI/BI·패키지·정기간행물 디자인을 맡는다. 정규직, 경력 1년 이상, Illustrator·InDesign·Photoshop 활용이 요건이고 Figma 필수 표기는 없다. 중구 무교동까지 약 75분이며 마감은 2027-01-02(토)다.",
        "notes": [
            "마감 2027-01-02(토) — 오늘 12-28 기준 5일 남음.",
            "정규직, 경력 1년 이상, Illustrator·InDesign·Photoshop 활용, Figma 필수 표기 없음 확인.",
            "규모: 중소기업(비상장, 잡코리아 기업정보 표기).",
            "근무지: 서울 중구 무교로 32 (무교동, 효령빌딩) 9층.",
            "무교동까지 약 75분 — 뮤즈 12-28 리포트 추정치(경로 미표기). 여유 15분으로 출근 시간대 재확인 권장.",
            "학력·급여·근무시간·우대사항·복리후생·전형 절차는 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-28 리포트 확정 건 — 직행 원문 본문 대조 완료. 제미나이 리포트는 '기존 리포트 중복'으로 제외 처리."
        ],
        "size": "중소기업",
        "sizeNote": "중소기업(비상장, 잡코리아 표기)",
        "status": "접수중"
    },
    {
        "id": "scompany",
        "co": "㈜에스컴퍼니",
        "title": "블랑로더 화장품 브랜드 패키지 디자이너 모집",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50503471",
        "deadline": "2027-01-08(금)",
        "region": "서울 서초구 반포동",
        "addr": "서울 서초구 사평대로55길 145 (반포동) 3층",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 65, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 65분 (경로 미표기)"],
        "emp": "정규직",
        "empType": "정규직",
        "career": "경력 2년 이상",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "화장품 패키지 디자인",
            "기타 브랜드 디자인 업무"
        ],
        "req": [
            "경력 2년 이상",
            "Figma 필수 표기 없음 확인"
        ],
        "prefer": ["화장품 패키지 디자인 경험 우대"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력 2년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — Figma 필수 표기 없음 확인 (직행 원문 본문 대조)"},
            {"k": "편도 90분", "v": "통과 · 약 65분 (여유 25분, 추정치)"}
        ],
        "fit": "에스컴퍼니의 블랑로더 화장품 브랜드 패키지 디자이너 자리다. 화장품 패키지 디자인과 기타 브랜드 디자인 업무를 맡는다. 정규직, 경력 2년 이상, 화장품 패키지 디자인 경험 우대이고 Figma 필수 표기는 없다. 서초구 반포동까지 약 65분이며 마감은 2027-01-08(금)이다.",
        "notes": [
            "마감 2027-01-08(금) — 오늘 12-28 기준 11일 남음.",
            "정규직, 경력 2년 이상, 화장품 패키지 디자인 경험 우대, Figma 필수 표기 없음 확인.",
            "규모: 중소기업(비상장, 잡코리아 기업정보 표기).",
            "근무지: 서울 서초구 사평대로55길 145 (반포동) 3층.",
            "반포동까지 약 65분 — 뮤즈 12-28 리포트 추정치(경로 미표기).",
            "학력·급여·근무시간·복리후생·전형 절차는 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-28 리포트 확정 건 — 직행 원문 본문 대조 완료. 제미나이 리포트는 '기존 리포트 중복'으로 제외 처리."
        ],
        "size": "중소기업",
        "sizeNote": "중소기업(비상장, 잡코리아 표기)",
        "status": "접수중"
    }
]

EXPIRED_IDS = {
    'recs': ['manpowerkr'],
    'stable': ['twosome', 'tossbank', 'hgreenfood'],
}

# ---- 중복 id·회사명 확인 ----
new_ids = [x['id'] for x in recs_new]
assert len(new_ids) == len(set(new_ids)), 'duplicate ids in new entries'
assert not (set(new_ids) & existing_ids), set(new_ids) & existing_ids
assert not ({x['co'] for x in recs_new} & existing_names), {x['co'] for x in recs_new} & existing_names
print('dup check ok (id, co)')

before = {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')}

# ---- 만료 점검 (2026-12-28 기준, 2026-12-28 이전 마감 활성 항목) ----
expired = {'recs': [], 'stable': [], 'instructor': [], 'challenge': []}
for k in ('recs', 'stable', 'instructor', 'challenge'):
    keep = []
    for r in d[k]:
        dl = r.get('deadline') or ''
        m = re.match(r'(\d{4}-\d{2}-\d{2})', dl)
        if m and m.group(1) < '2026-12-28':
            expired[k].append(r)
        else:
            keep.append(r)
    d[k] = keep
print('expired:', {k: [(r['id'], r['co'], r.get('deadline')) for r in v] for k, v in expired.items()})
assert {k: [r['id'] for r in v] for k, v in expired.items() if v} == EXPIRED_IDS, 'expired set mismatch'
assert not expired['instructor'] and not expired['challenge'], 'unexpected expired entries'

excluded_new = []
for k in ('recs', 'stable'):
    for r in expired[k]:
        m = re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '')
        excluded_new.append({
            "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
            "deadline": (m.group(1) if m else r.get('deadline')),
            "min": r.get('min'), "empType": r.get('empType'), "size": r.get('size'),
            "reason": "공고 마감",
            "detail": "2026-12-27 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
        })
# brief 순서: manpowerkr → twosome → tossbank → hgreenfood
order = {'맨파워그룹코리아': 0, '투썸플레이스(주)': 1, '토스뱅크(주)': 2, '(주)현대그린푸드': 3}
excluded_new.sort(key=lambda e: order[e['co']])
assert [e['co'] for e in excluded_new] == ['맨파워그룹코리아', '투썸플레이스(주)', '토스뱅크(주)', '(주)현대그린푸드']

# ---- 신규 반영 (신규를 맨 앞에) ----
d['recs'] = recs_new + d['recs']
d['excluded'] = excluded_new + d['excluded']

now = datetime.now()
wd = ['월', '화', '수', '목', '금', '토', '일'][now.weekday()]
stamp = f"{now.strftime('%Y-%m-%d')}({wd}) {now.strftime('%H:%M')}"
d['as_of'] = stamp
d['edu_as_of'] = f"{stamp} 확인 · 제미나이·뮤즈 드라이브 리포트 2건 반영(메일 신규 없음) · 전일 마감 4건 제외 정리"
d['route_basis'] = d['route_basis'].replace('12-19~12-27', '12-19~12-28')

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
