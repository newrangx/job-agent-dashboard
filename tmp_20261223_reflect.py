#!/usr/bin/env python3
# 2026-12-23 취업 공고 반영 — 제미나이·뮤즈 12-23 드라이브 문서의 확정 건.
# 경량 반영: 리포트에 이미 검증된 확정 건이므로 지도 API 재호출 없이 리포트 제시값 그대로 넣는다.
# 일반 2건(밸류플러스 · ㈜제이디바이오), 번외·도전 1건(백패커 (아이디어스)).
# ㈜제이디바이오: 제미나이 리포트에는 '기존 리포트 중복'으로 적혀 있으나 대시보드 recs.json·job_feedback에는 없는 신규 건이라 뮤즈 확정 건을 반영.
import json, io, re

P = 'data/recs.json'
d = json.load(open(P, encoding='utf-8'))

existing_ids = set()
for k in ('recs', 'stable', 'instructor', 'challenge'):
    for r in d.get(k, []):
        existing_ids.add(r.get('id'))

recs_new = [
    {
        "id": "valueplus",
        "co": "밸류플러스",
        "title": "CX Team 시각디자이너",
        "url": "https://www.wanted.co.kr/wd/397428",
        "deadline": "상시채용",
        "region": "서울 강남구 논현동",
        "addr": "서울 강남구 논현로18길 11, 3층",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 56, "km": 15.2, "dep": None, "arr": None, "walk": None,
        "route": ["버스 60 → 9202 → 서초09 (리포트 제시)"],
        "emp": "고용형태 리포트 미표기 — 원문 확인",
        "empType": "미확인",
        "career": "경력 1년 이상 (상한 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "포스터·배너·테이블 홍보물 등 POSM 디자인",
            "광고 키비주얼 및 SNS·사이니지 광고 소재 디자인",
            "모바일 이벤트·프로모션 시각디자인 및 AI 도구 활용 시안 개발"
        ],
        "req": [
            "경력 1년 이상 (상한 없음)",
            "Illustrator·Photoshop 시각디자인 제작 역량",
            "생성형 AI 등 AI 도구 적극 활용 가능자",
            "Figma 필수 아님 — 리포트 명시"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["원티드 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 1년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — 리포트 'Figma 필수 없음'"},
            {"k": "편도 90분", "v": "통과 · 56분 (여유 34분)"}
        ],
        "fit": "POSM·광고 키비주얼·SNS·사이니지 소재와 모바일 이벤트 시각디자인을 다루는 자리다. Illustrator·Photoshop 제작 역량에 생성형 AI 등 AI 도구 활용을 요구하고, 경력 1년 이상(상한 없음)이다. 논현동까지 약 56분이고 상시채용이다.",
        "notes": [
            "상시채용 — 오늘 12-23 기준 마감일 없음.",
            "경력 1년 이상(상한 없음), Illustrator·Photoshop 시각디자인 제작 역량, 생성형 AI 등 AI 도구 적극 활용 가능자 (Figma 필수 없음).",
            "고용형태·학력·급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "제미나이 12-23 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 리포트 표기 없음",
        "status": "접수중"
    },
    {
        "id": "jdbio",
        "co": "㈜제이디바이오",
        "title": "제이디바이오 패키지/그래픽 디자이너 (미용의료기기, 화장품)",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50431536?Oem_Code=C1&sc=225",
        "deadline": "2026-12-25(금)",
        "region": "경기 성남시 분당구 삼평동",
        "addr": "경기 성남시 분당구 판교역로 231",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 50, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 50분 (경로 미표기)"],
        "emp": "정규직(수습 3개월)·계약직 병기",
        "empType": "정규직",
        "career": "경력 4년 이상",
        "edu": "대졸 이상",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "미용의료기기·화장품 패키지 디자인",
            "미용의료기기·화장품 그래픽 디자인"
        ],
        "req": [
            "경력 4년 이상",
            "대졸 이상"
        ],
        "prefer": [
            "시각디자인·산업디자인 계열 우대"
        ],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 4년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — 리포트에 Figma 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 약 50분 (여유 40분, 추정치)"}
        ],
        "fit": "미용의료기기·화장품의 패키지와 그래픽 디자인을 맡는 자리다. 정규직(수습 3개월)·계약직 병기, 경력 4년 이상·대졸 이상에 시각디자인·산업디자인 계열을 우대한다. 판교 삼평동까지 약 50분 예상이고 마감이 12-25로 이틀 남았다.",
        "notes": [
            "마감 2026-12-25(금) — 오늘 12-23 기준 이틀 남음.",
            "정규직(수습 3개월)·계약직 병기, 경력 4년 이상·대졸 이상, 시각디자인·산업디자인 계열 우대.",
            "판교역로 231(삼평동)까지 약 50분 예상 — 뮤즈 리포트 추정치(경로 미표기).",
            "제미나이 12-23 리포트에는 '기존 리포트 중복'으로 적혔으나 대시보드 recs.json·job_feedback에는 없는 건이라 뮤즈 확정 건을 반영.",
            "뮤즈 12-23 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 미용의료기기·화장품",
        "status": "접수중"
    },
]

instructor_new = []

challenge_new = [
    {
        "kind": "chal",
        "status": "접수중",
        "id": "ch-backpacker",
        "cat": "브랜드·커머스",
        "sec": "콘텐츠",
        "co": "백패커 (아이디어스)",
        "title": "[아이디어스] 브랜드 콘텐츠 디자이너",
        "url": "https://www.wanted.co.kr/wd/397375",
        "deadline": "상시채용",
        "region": "서울 서초구 서초동",
        "addr": "서울 서초구 서초대로 398, 20F (2027년 1월 말경 서초역 인근으로 사옥 이전 예정)",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 63, "km": 17.3, "dep": None, "arr": None, "walk": 6,
        "route": ["버스 60 → 9202 강남역 하차 도보 6분 (리포트 제시)"],
        "emp": "고용형태 리포트 미표기 — 원문 확인",
        "empType": "미확인",
        "career": "경력 3년 이상 (상한 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "이커머스 시즌 캠페인 키비주얼 컨셉 기획·디자인",
            "서비스 내 배너·인스타그램 등 외부 채널 콘텐츠 제작 관리",
            "AI를 활용한 콘텐츠 제작 자동화 워크플로 설계"
        ],
        "req": [
            "그래픽 디자인 실무 경력 3년 이상 (상한 없음)",
            "타이포그래피·레이아웃·컬러 기본기",
            "AI 툴 실무 활용·반복 업무 개선 시도 경험",
            "Figma 필수 아님 — 리포트 명시"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["원티드 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 3년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — 리포트 'Figma 필수 없음'"},
            {"k": "편도 90분", "v": "통과 · 63분 (여유 27분)"}
        ],
        "fit": "이커머스 시즌 캠페인 키비주얼과 서비스 내·외부 채널 콘텐츠를 만들고 AI 활용 제작 자동화 워크플로를 설계하는 자리다. 실무 경력 3년 이상(상한 없음)에 타이포그래피·레이아웃 기본기와 AI 툴 활용 경험을 본다. 서초동까지 약 63분이고 상시채용이다.",
        "notes": [
            "번외·도전 섹션 — 브랜드·커머스 콘텐츠 트랙.",
            "상시채용 — 오늘 12-23 기준 마감일 없음. 2027년 1월 말경 서초역 인근으로 사옥 이전 예정.",
            "경력 3년 이상(상한 없음), 타이포그래피·레이아웃·컬러 기본기, AI 툴 실무 활용·반복 업무 개선 시도 경험자 (Figma 필수 없음).",
            "고용형태·학력·급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "제미나이 12-23 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 이커머스(아이디어스)",
    },
]

instructor_excluded_new = []

challenge_excluded_new = []

# ---- 중복 id 확인 ----
new_ids = [x['id'] for x in recs_new] + [x['id'] for x in instructor_new] + [x['id'] for x in challenge_new]
assert len(new_ids) == len(set(new_ids)), 'duplicate ids in new entries'
assert not (set(new_ids) & existing_ids), set(new_ids) & existing_ids

# ---- 만료 정리 (2026-12-23 기준, 2026-12-23 이전 마감 활성 항목) ----
before = {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')}
excluded_new = []
expired = {'recs': [], 'instructor': [], 'challenge': []}
for k in ('recs', 'instructor', 'challenge'):
    keep = []
    for r in d[k]:
        dl = r.get('deadline') or ''
        m = re.match(r'(\d{4}-\d{2}-\d{2})', dl)
        if m and m.group(1) < '2026-12-23':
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
        "detail": "2026-12-23 이전 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })
for r in expired['challenge']:
    m = re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '')
    challenge_excluded_new.append({
        "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
        "deadline": (m.group(1) if m else r.get('deadline')),
        "min": r.get('min'), "reason": "공고 마감",
        "detail": "2026-12-23 이전 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })

# ---- 신규 반영 (신규를 맨 앞에) ----
d['recs'] = recs_new + d['recs']
d['excluded'] = excluded_new + d['excluded']
d['instructor'] = instructor_new + d['instructor']
d['instructor_excluded'] = instructor_excluded_new + d['instructor_excluded']
d['challenge'] = challenge_new + d['challenge']
d['challenge_excluded'] = challenge_excluded_new + d['challenge_excluded']

d['as_of'] = "2026-12-23(수) 09:10"
d['edu_as_of'] = "2026-12-23(수) 09:10 확인 · 제미나이·뮤즈 드라이브 리포트 + 사람인·잡코리아·원티드·직행 원문 검증"
d['route_basis'] = ("Google Maps 대중교통, 2026-12-21(월) 07:50~08:15 출발 기준 편도(12-18 이전 반영분 실측) · "
                    "12-19~12-23 신규 반영분은 리포트 제시 추정치. 실시간 값이라 같은 날에도 몇 분 변동됨.")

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
