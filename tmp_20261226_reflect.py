#!/usr/bin/env python3
# 2026-12-26 취업 공고 반영 — 뮤즈·제미나이 12-26 드라이브 문서의 확정 건 4건.
# 경량 반영: 두 리포트 모두 원문 검증을 마친 확정 건이라 지도 API 재호출 없이 리포트 제시값을 그대로 넣는다.
#  - 일반 추천(recs): 팔로우미코스메틱 [로지킴] BX 브랜드 디자이너 (제미나이, 중소기업 11명)
#  - 안정권(stable): 스노우 AI 콘텐츠 디자이너 (계약직) (뮤즈, 대기업·네이버그룹 계열사)
#  - 교육 강사(instructor): ㈜아이스크림에듀 영업교육팀 교육 담당자 (뮤즈, 중견기업·코스닥)
#  - 번외·도전(challenge): 스킨서울랩 디자인 리드 (제미나이, 중소기업 스타트업 17명)
# 만료 정리: ㈜제이디바이오(2026-12-25 마감) → excluded.
import json, io, re

P = 'data/recs.json'
d = json.load(open(P, encoding='utf-8'))

existing_ids = set()
for k in ('recs', 'stable', 'instructor', 'challenge'):
    for r in d.get(k, []):
        existing_ids.add(r.get('id'))

recs_new = [
    {
        "id": "followme",
        "co": "팔로우미코스메틱",
        "title": "[로지킴] BX 브랜드 디자이너",
        "url": "https://www.wanted.co.kr/wd/398996",
        "deadline": "상시채용",
        "region": "서울 강남구 논현동",
        "addr": "서울 강남구 논현동 36-10, 3층",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 62, "km": 21.3, "dep": None, "arr": None, "walk": None,
        "route": ["버스 57 → 수인분당선 → 버스 6411 (리포트 제시, 21.3km)"],
        "emp": "정규직",
        "empType": "정규직",
        "career": "경력 3년 이상 (상한 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "브랜드 콘셉트와 제품 특성을 반영한 패키지 디자인 기획·개발",
            "부자재 업체 핸들링, 샘플 및 표준품 관리",
            "오프라인 팝업·VMD 기획 및 제작업체 핸들링",
            "브랜드 무드보드 및 디자인 가이드 설계",
            "브랜드 룩북·제품컷 촬영 연출 및 디렉션"
        ],
        "req": [
            "관련 경력 3년 이상 (상한 없음)",
            "Figma·Adobe XD 필수 요건 없음 — 원티드 원문 자격요건은 '관련 경력 3년 이상' 한 줄"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["원티드 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 3년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — 원티드 원문에 Figma·Adobe XD 요구 없음"},
            {"k": "편도 90분", "v": "통과 · 약 62분 (여유 28분, 추정치)"}
        ],
        "fit": "뷰티 브랜드 로지킴(2025년 3월 런칭)의 BX 브랜드 디자이너 자리다. 패키지 기획·개발부터 부자재·샘플 관리, 팝업·VMD, 무드보드·디자인 가이드, 룩북 촬영 디렉션까지 브랜드 접점 전반을 맡는다. 정규직이고 관련 경력 3년 이상(상한 없음)이다. 논현동 36-10 3층까지 약 62분이며 상시채용이다.",
        "notes": [
            "상시채용 — 오늘 12-26 기준 마감일 없음.",
            "정규직, 관련 경력 3년 이상(상한 없음) — 원티드 원문 자격요건은 '관련 경력 3년 이상' 한 줄.",
            "로지킴: 2025년 3월 런칭 뷰티 브랜드 — 올리브영·시코르·무신사·카카오선물하기 입점, 일본·미국 확장 중.",
            "논현동까지 약 62분(21.3km) — 제미나이 12-26 리포트 추정치(버스 57 → 수인분당선 → 버스 6411).",
            "학력·급여·근무시간·복리후생·전형 절차는 리포트에 없어 원문에서 확인해야 한다.",
            "제미나이 12-26 리포트 확정 건 — 원티드 원문(12-26 조회)에서 공고·근무지·마감·자격요건 확인."
        ],
        "size": "중소기업",
        "sizeNote": "사원수 11명 · 뷰티(화장품 제조) · 리포트 표기",
        "status": "접수중"
    }
]

stable_new = [
    {
        "id": "snow",
        "co": "스노우",
        "size": "대기업",
        "sizeNote": "네이버그룹 계열사 · 잡코리아 기업구분 대기업 · 383명 · 매출 965.8억(2025) · 응용 SW 개발",
        "title": "AI 콘텐츠 디자이너 (계약직)",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50588003",
        "empType": "계약직",
        "emp": "계약직",
        "status": "접수중",
        "deadline": "2027-01-03(일) · 채용 시 마감",
        "region": "경기 성남시 분당구 삼평동 (판교)",
        "addr": "경기 성남시 분당구 대왕판교로644번길 49 (삼평동) 9층 — 잡코리아 원문 표기",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 40, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 40분 (경로 미표기)"],
        "career": "신입·경력 (연수 상한 미표기)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "AI 콘텐츠·그래픽 디자인과 비주얼 에셋 제작",
            "카메라 앱 콘텐츠 디자인"
        ],
        "req": [
            "신입·경력 (연수 상한 미표기)",
            "Photoshop·Illustrator와 AI 이미지 생성 툴 활용 가능자"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["홈페이지 지원 (잡코리아 원문 확인)"],
        "process": ["서류 검토 → 1차 인터뷰 & 기업문화 적합도 검사 → 2차 인터뷰 → 처우협의 → 최종합격 (잡코리아 원문 확인)"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 신입·경력 (연수 상한 미표기)"},
            {"k": "Figma 필수", "v": "명시 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 약 40분 (여유 50분, 추정치)"}
        ],
        "fit": "네이버그룹 계열사 스노우의 AI 콘텐츠 디자이너(계약직) 자리다. AI 콘텐츠·그래픽 디자인과 비주얼 에셋 제작, 카메라 앱 콘텐츠 디자인을 맡고 Photoshop·Illustrator와 AI 이미지 생성 툴 활용 가능자를 본다. 신입·경력(연수 상한 미표기), 판교 삼평동까지 약 40분, 마감은 2027-01-03(채용 시 마감)이다.",
        "notes": [
            "마감 2027-01-03(일) · 채용 시 마감 — 오늘 12-26 기준 8일 남음. 접수 2026-12-23~2027-01-03.",
            "계약직, 신입·경력(연수 상한 미표기), Photoshop·Illustrator와 AI 이미지 생성 툴 활용 가능자.",
            "근무지: 잡코리아 원문 주소는 경기 성남시 분당구 대왕판교로644번길 49(삼평동) 9층 — 뮤즈 리포트의 '정자동 네이버 그린팩토리' 표기는 원문과 다르다(판교 삼평동).",
            "판교 삼평동까지 약 40분 — 뮤즈 12-26 리포트 추정치(경로 미표기). 주소 차이만큼 출근 시간대 재확인 권장.",
            "학력·급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-26 리포트 확정 건 — 잡코리아 원문(12-26 조회)에서 접수기간·고용형태·주소·전형 절차 확인. 제미나이는 당일 뮤즈 리포트와 중복으로 보고 제외했으나 대시보드·이전 리포트 어디에도 없는 미반영 건이라 반영한다."
        ]
    }
]

instructor_new = [
    {
        "kind": "edu",
        "status": "접수중",
        "id": "edu-icecream",
        "cat": "기업교육·HRD",
        "sec": "기업·HRD",
        "co": "㈜아이스크림에듀",
        "title": "[아이스크림에듀] 사업지원실 영업교육팀 교육 담당자 채용",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50556358",
        "deadline": "2027-01-17(일) · 채용 시 마감",
        "region": "서울 서초구 양재동",
        "addr": "서울 서초구 매헌로 16 (양재동, 하이브랜드) 16·18층",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 60, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 60분 (경로 미표기)"],
        "emp": "계약직(근무기간 12개월)",
        "empType": "계약직",
        "career": "경력 4년 이상 (상한 없음)",
        "edu": "대졸 이상",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "신입 영업교사 대상 강의 기획·운영",
            "제품 콘텐츠 소개 자료 제작·배포",
            "월 단위 영업전략 제시"
        ],
        "req": [
            "대졸 이상",
            "유관 경력 4년 이상 (상한 없음)",
            "안내·발표 자료 직접 기획·제작과 다수 대상 발표 경험"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 — 잡코리아 이력서 (원문 확인)"],
        "process": ["서류전형 → 1차 면접 → 2차 면접 → 처우협의 → 최종합격 (잡코리아 원문 확인)"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력 4년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 약 60분 (여유 30분, 추정치)"}
        ],
        "fit": "초등 에듀테크 기업 아이스크림에듀의 사업지원실 영업교육팀 교육 담당자 자리다. 신입 영업교사 대상 강의 기획·운영과 제품 콘텐츠 소개 자료 제작·배포, 월 단위 영업전략 제시를 맡는다. 계약직(근무기간 12개월), 경력 4년 이상(상한 없음)·대졸 이상, 서초구 양재동까지 약 60분이며 마감은 2027-01-17(채용 시 마감)이다.",
        "notes": [
            "마감 2027-01-17(일) · 채용 시 마감 — 오늘 12-26 기준 22일 남음. 접수 2026-12-17~2027-01-17.",
            "계약직(근무기간 12개월), 경력 4년 이상(상한 없음)·대졸 이상, 안내·발표 자료 직접 기획·제작과 다수 대상 발표 경험.",
            "근무지: 서울 서초구 매헌로 16(양재동, 하이브랜드) 16·18층 — 잡코리아 원문 확인.",
            "양재동까지 약 60분 — 뮤즈 12-26 리포트 추정치(경로 미표기).",
            "학력 외 급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-26 리포트 확정 건 — 잡코리아 원문(12-26 조회)에서 접수기간·고용형태·주소·전형 절차 확인. 제미나이는 당일 뮤즈 리포트와 중복으로 보고 제외했으나 대시보드·이전 리포트 어디에도 없는 미반영 건이라 반영한다."
        ],
        "size": "중견기업",
        "sizeNote": "코스닥 상장(289010) · 시공테크 자회사 · 275명 · 매출 915.9억(2025) · 초등 에듀테크"
    }
]

challenge_new = [
    {
        "kind": "chal",
        "status": "접수중",
        "id": "ch-skinseoul",
        "cat": "아트디렉터",
        "sec": "아트디렉터",
        "co": "스킨서울랩(SkinseoulLab)",
        "title": "디자인 리드",
        "url": "https://www.wanted.co.kr/wd/402130",
        "deadline": "상시채용",
        "region": "서울 강남구 역삼동",
        "addr": "서울 강남구 역삼로 180, 4층 4D",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 60, "km": 18.7, "dep": None, "arr": None, "walk": None,
        "route": ["버스 57 → 수인분당선 → 버스 147 (리포트 제시, 18.7km)"],
        "emp": "정규직",
        "empType": "정규직",
        "career": "프로덕트·UX/UI 디자인 또는 관련 분야 경력 8년 이상 (상한 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "에이전틱 커머스 경험 정의 — AI 네이티브 쇼핑 경험 설계, 사용자-AI 에이전트 인터랙션 모델 정의",
            "이커머스 스토어(skin-seoul.com)·AI 에이전트 쇼핑·모바일 앱 경험의 UX 아키텍처 전반 총괄",
            "디자인 시스템 구축·운영과 디자인 조직 구축·리드",
            "CEO·엔지니어링 리더십과 제품 방향·UX 전략 수립"
        ],
        "req": [
            "프로덕트·UX/UI 디자인 또는 관련 분야 경력 8년 이상 (상한 없음)",
            "신규 제품 디자인 경험, 뛰어난 UX 사고력·인터랙션 디자인 역량",
            "영어 문서 작성 및 의사소통 능숙"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["원티드 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 8년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — 원티드 원문에 Figma 요구 없음"},
            {"k": "편도 90분", "v": "통과 · 약 60분 (여유 30분, 추정치)"}
        ],
        "fit": "AI 네이티브 K-뷰티 커머스 기업 스킨서울랩(SkinseoulLab)의 디자인 리드 자리다. 에이전틱 커머스 UX 정의, UX 아키텍처 총괄, 디자인 시스템과 디자인 조직 구축을 맡는다. 정규직이고 프로덕트·UX/UI 경력 8년 이상(상한 없음)에 영어 문서·소통 능숙자를 본다. 역삼동까지 약 60분이며 상시채용이다.",
        "notes": [
            "번외·도전 섹션 — 아트디렉터 트랙(디자인 리드).",
            "상시채용 — 오늘 12-26 기준 마감일 없음.",
            "정규직, 프로덕트·UX/UI 또는 관련 분야 경력 8년 이상(상한 없음)·영어 문서·소통 능숙.",
            "싱가포르 본사·한국 법인, 25개국 이상 20,000개 이상 K-뷰티 SKU 운영(AI 에이전트 커머스) — 원티드 원문.",
            "역삼동까지 약 60분(18.7km) — 제미나이 12-26 리포트 추정치(버스 57 → 수인분당선 → 버스 147).",
            "학력·급여·근무시간·복리후생·전형 절차는 리포트에 없어 원문에서 확인해야 한다.",
            "제미나이 12-26 리포트 확정 건 — 원티드 원문(12-26 조회)에서 공고·근무지·마감·자격요건 확인."
        ],
        "size": "중소기업",
        "sizeNote": "사원수 17명 · 스타트업 · 글로벌 K-뷰티 커머스(AI 네이티브) · 리포트 표기"
    }
]

excluded_new = []
instructor_excluded_new = []
challenge_excluded_new = []

# ---- 중복 id 확인 ----
new_ids = [x['id'] for x in recs_new] + [x['id'] for x in stable_new] + [x['id'] for x in instructor_new] + [x['id'] for x in challenge_new]
assert len(new_ids) == len(set(new_ids)), 'duplicate ids in new entries'
assert not (set(new_ids) & existing_ids), set(new_ids) & existing_ids

# ---- 만료 정리 (2026-12-26 기준, 2026-12-26 이전 마감 활성 항목) ----
before = {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')}
expired = {'recs': [], 'instructor': [], 'challenge': []}
for k in ('recs', 'instructor', 'challenge'):
    keep = []
    for r in d[k]:
        dl = r.get('deadline') or ''
        m = re.match(r'(\d{4}-\d{2}-\d{2})', dl)
        if m and m.group(1) < '2026-12-26':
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
        "detail": "2026-12-25 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })
for r in expired['instructor']:
    m = re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '')
    instructor_excluded_new.append({
        "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
        "deadline": (m.group(1) if m else r.get('deadline')),
        "min": r.get('min'), "reason": "공고 마감",
        "detail": "2026-12-25 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })
for r in expired['challenge']:
    m = re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '')
    challenge_excluded_new.append({
        "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
        "deadline": (m.group(1) if m else r.get('deadline')),
        "min": r.get('min'), "reason": "공고 마감",
        "detail": "2026-12-25 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })

# ---- 신규 반영 (신규를 맨 앞에) ----
d['recs'] = recs_new + d['recs']
d['stable'] = stable_new + d['stable']
d['excluded'] = excluded_new + d['excluded']
d['instructor'] = instructor_new + d['instructor']
d['instructor_excluded'] = instructor_excluded_new + d['instructor_excluded']
d['challenge'] = challenge_new + d['challenge']
d['challenge_excluded'] = challenge_excluded_new + d['challenge_excluded']

d['as_of'] = "2026-12-26(토) 09:25"
d['edu_as_of'] = "2026-12-26(토) 09:25 확인 · 뮤즈·제미나이 드라이브 리포트 2건 반영(사람인·잡코리아·네이버 추천 메일 신규 없음)"
d['route_basis'] = ("Google Maps 대중교통, 2026-12-21(월) 07:50~08:15 출발 기준 편도(12-18 이전 반영분 실측) · "
                    "12-19~12-26 리포트 반영분은 리포트 제시 추정치 · "
                    "(주)맨테크윈 1건은 12-28 08:07 출발 기준 실측 74분(12-25 조회) · "
                    "12-25 저녁 대기업·중견기업 보강 7건은 12-28 08:00~08:11 출발 기준 실측(12-25 조회). "
                    "실시간 값이라 같은 날에도 몇 분 변동됨.")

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
