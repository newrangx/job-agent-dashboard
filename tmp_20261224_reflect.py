#!/usr/bin/env python3
# 2026-12-24 취업 공고 반영 — 뮤즈 12-24 드라이브 문서의 확정 건.
# 경량 반영: 리포트에 이미 검증된 확정 건이므로 지도 API 재호출 없이 리포트 제시값 그대로 넣는다.
# 일반 2건(미라지퍼니쳐 · ㈜스타일디택트).
# 한국AI융합사회복지평생교육협회: 공고명·고용형태 모두 프리랜서라 12-19 규칙(프리랜서 제외)에 따라 instructor_excluded 기록.
import json, io, re

P = 'data/recs.json'
d = json.load(open(P, encoding='utf-8'))

existing_ids = set()
for k in ('recs', 'stable', 'instructor', 'challenge'):
    for r in d.get(k, []):
        existing_ids.add(r.get('id'))

recs_new = [
    {
        "id": "mirage",
        "co": "미라지퍼니쳐",
        "title": "수입가구 콘텐츠 디자이너 모집",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50566504",
        "deadline": "2027-01-18",
        "region": "재택근무 가능 (경기 성남시 분당구 수내동)",
        "addr": "재택근무 가능 (경기 성남시 분당구 수내동 · 상세 주소 리포트 미표기 — 원문 확인)",
        "access": "재택근무 가능",
        "min": 0, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "계약직 3개월 (정규직 전환 가능)",
        "empType": "계약직",
        "career": "신입·경력 1년 이상 (상한 없음)",
        "edu": "학력무관",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "수입가구 숏폼·영상 콘텐츠 디자인",
            "상세페이지·배너 등 콘텐츠 디자인",
            "생성형 AI 활용"
        ],
        "req": [
            "신입·경력 1년 이상 (상한 없음)",
            "학력무관",
            "Photoshop·Illustrator·Premiere Pro 등 활용",
            "생성형 AI 활용"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 1년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — 리포트에 Figma 요구 문구 없음"},
            {"k": "편도 90분", "v": "해당 없음 · 재택근무 (경기 성남시 분당구 수내동)"}
        ],
        "fit": "수입가구의 숏폼·영상 콘텐츠와 상세페이지·배너를 만드는 콘텐츠 디자이너 자리다. 생성형 AI 활용을 요구하고 Photoshop·Illustrator·Premiere Pro를 다룬다. 재택근무가 가능하고 계약직 3개월 뒤 정규직 전환 가능이며, 경력 1년 이상·학력무관이다. 마감은 2027-01-18이다.",
        "notes": [
            "마감 2027-01-18 — 오늘 12-24 기준 25일 남음.",
            "계약직 3개월(정규직 전환 가능), 신입·경력 1년 이상(상한 없음)·학력무관, Photoshop·Illustrator·Premiere Pro 등, 생성형 AI 활용.",
            "재택근무 가능(경기 성남시 분당구 수내동) — 프리랜서 표기가 없어 제외 규칙에 해당하지 않는다.",
            "급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-24 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 수입가구",
        "status": "접수중"
    },
    {
        "id": "styledetect",
        "co": "㈜스타일디택트",
        "title": "[스타일디택트] 라이프스타일 브랜드 상품기획, 콘텐츠 디자이너 채용",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50550594",
        "deadline": "2027-01-16",
        "region": "서울 성동구 성수동2가",
        "addr": "리포트에 상세주소 미표기 — 원문 확인",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 75, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 75분 (경로 미표기)"],
        "emp": "정규직 (수습 2개월)",
        "empType": "정규직",
        "career": "상품기획·브랜드·이커머스 경력 3년 이상 (상한 없음)",
        "edu": "학력무관",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "PB 상품기획",
            "패키지 목업 디자인",
            "상세페이지·썸네일·SNS 콘텐츠 디자인",
            "제조사 커뮤니케이션"
        ],
        "req": [
            "상품기획·브랜드·이커머스 경력 3년 이상 (상한 없음)",
            "학력무관",
            "포트폴리오 필수"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 입사지원 — 포트폴리오 첨부 (원문 확인)"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 3년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — 리포트에 Figma 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 약 75분 (여유 15분, 추정치)"}
        ],
        "fit": "라이프스타일 브랜드의 PB 상품기획과 패키지 목업, 상세페이지·썸네일·SNS 콘텐츠 디자인을 함께 맡는 자리다. 제조사 커뮤니케이션이 포함되고 상품기획·브랜드·이커머스 경력 3년 이상(상한 없음)·학력무관에 포트폴리오가 필수다. 정규직(수습 2개월)이고 성수동2가까지 약 75분 예상이다.",
        "notes": [
            "마감 2027-01-16 — 오늘 12-24 기준 23일 남음.",
            "정규직(수습 2개월), 상품기획·브랜드·이커머스 경력 3년 이상(상한 없음)·학력무관, 포트폴리오 필수.",
            "성수동2가까지 약 75분 — 뮤즈 리포트 추정치(경로 미표기), 출근 시간대 재확인 권장.",
            "급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-24 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 라이프스타일 브랜드",
        "status": "접수중"
    },
]

instructor_new = []
challenge_new = []

instructor_excluded_new = [
    {
        "co": "한국AI융합사회복지평생교육협회",
        "title": "한국AI융합사회복지평생교육협회 프리랜서 전문 강사 모집",
        "region": "재택근무 가능 (경기 고양시 덕양구 화정동)",
        "deadline": "상시채용",
        "min": 0,
        "empType": "프리랜서",
        "size": "미확인",
        "reason": "프리랜서 제외 규칙",
        "detail": "공고명에 '프리랜서'가 명시되고 고용형태도 프리랜서·아르바이트·계약직 협의라 고정 제외 규칙(프리랜서 제외 · 재택 병행이어도 고용형태가 프리랜서면 제외)으로 제외. 재택근무 가능(고양시 덕양구 화정동), 경력무관·학력무관, AI융합·생성형 AI 및 사회복지·평생교육 분야 강의·교육 콘텐츠 개발. 뮤즈 12-24 리포트 확정 건."
    }
]

challenge_excluded_new = []

# ---- 중복 id 확인 ----
new_ids = [x['id'] for x in recs_new] + [x['id'] for x in instructor_new] + [x['id'] for x in challenge_new]
assert len(new_ids) == len(set(new_ids)), 'duplicate ids in new entries'
assert not (set(new_ids) & existing_ids), set(new_ids) & existing_ids

# ---- 만료 정리 (2026-12-24 기준, 2026-12-24 이전 마감 활성 항목) ----
before = {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')}
excluded_new = []
expired = {'recs': [], 'instructor': [], 'challenge': []}
for k in ('recs', 'instructor', 'challenge'):
    keep = []
    for r in d[k]:
        dl = r.get('deadline') or ''
        m = re.match(r'(\d{4}-\d{2}-\d{2})', dl)
        if m and m.group(1) < '2026-12-24':
            expired[k].append(r)
        else:
            keep.append(r)
    d[k] = keep

print('expired:', {k: [(r['id'], r['co'], r.get('deadline')) for r in v] for k, v in expired.items()})

for r in expired['recs']:
    m = re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '')
    excluded_new.append({
        "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
        "deadline": (m.group(1) if m else r.get('deadline')),
        "min": r.get('min'), "empType": r.get('empType'), "size": r.get('size'),
        "reason": "공고 마감",
        "detail": "2026-12-24 이전 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })
for r in expired['challenge']:
    m = re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '')
    challenge_excluded_new.append({
        "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
        "deadline": (m.group(1) if m else r.get('deadline')),
        "min": r.get('min'), "reason": "공고 마감",
        "detail": "2026-12-24 이전 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })

# ---- 신규 반영 (신규를 맨 앞에) ----
d['recs'] = recs_new + d['recs']
d['excluded'] = excluded_new + d['excluded']
d['instructor'] = instructor_new + d['instructor']
d['instructor_excluded'] = instructor_excluded_new + d['instructor_excluded']
d['challenge'] = challenge_new + d['challenge']
d['challenge_excluded'] = challenge_excluded_new + d['challenge_excluded']

d['as_of'] = "2026-12-24(목) 09:15"
d['edu_as_of'] = "2026-12-24(목) 09:15 확인 · 뮤즈 드라이브 리포트 + 기존 원문 검증(제미나이 12-24 리포트 없음)"
d['route_basis'] = ("Google Maps 대중교통, 2026-12-21(월) 07:50~08:15 출발 기준 편도(12-18 이전 반영분 실측) · "
                    "12-19~12-24 신규 반영분은 리포트 제시 추정치. 실시간 값이라 같은 날에도 몇 분 변동됨.")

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
