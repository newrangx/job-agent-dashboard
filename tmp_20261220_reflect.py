#!/usr/bin/env python3
# 2026-12-20 취업 공고 반영 — 제미나이·뮤즈 12-20 드라이브 문서의 확정 건 5건(일반).
# 경량 반영: 리포트에 이미 검증된 확정 건이므로 지도 API 재호출 없이 리포트 제시값 그대로 넣는다.
# 프리랜서 병기 2건(포레스트소프트·휴먼AI교육센터)은 프리랜서 제외 규칙으로 instructor_excluded에 기록.
# 고메드갤러리아㈜는 기존 excluded 항목과 중복이라 추가하지 않음(브리프 지시).
import json, io

P = 'data/recs.json'
d = json.load(open(P, encoding='utf-8'))

existing_ids = set()
for k in ('recs', 'stable', 'instructor', 'challenge'):
    for r in d.get(k, []):
        existing_ids.add(r.get('id'))

recs_new = [
    {
        "id": "stmshop",
        "co": "에스티엠샵",
        "title": "에스티엠 스포츠용품 그래픽·편집디자이너 채용 공고",
        "url": "https://www.saramin.co.kr/zf_user/jobs/relay/view?view_type=list&rec_idx=55775669",
        "deadline": "2026-12-30(수)",
        "region": "서울 송파구 가락시장역",
        "addr": "서울 송파구 송파대로 지하 257 가락시장역 오피스텔",
        "access": "8호선 가락시장역 100m 이내",
        "min": 30, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "정규직 (수습 3개월)",
        "empType": "정규직",
        "career": "경력 3년 이상 (상한 제한 없음)",
        "edu": "학력무관",
        "pay": "연봉 3,600만원",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "브로슈어·카탈로그·잡지·팜플렛·명함·상세페이지·로고·배너·템플릿 등 그래픽·편집 디자인"
        ],
        "req": [
            "경력 3년 이상 (상한 제한 없음)",
            "학력무관",
            "포트폴리오 제출 필수"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["사람인 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 3년 이상, 상한 제한 없음"},
            {"k": "Figma 필수", "v": "명시 없음 — 원문상 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 30분 (여유 60분)"}
        ],
        "fit": "스포츠용품 업체의 그래픽·편집디자인 자리다. 브로슈어·카탈로그·상세페이지까지 다루는 업무가 편집·그래픽 실무와 맞고, 가락시장역 100m·집에서 약 30분으로 출퇴근이 가깝다. 연봉 3,600만원.",
        "notes": [
            "마감 2026-12-30. 정규직(수습 3개월), 연봉 3,600만원.",
            "경력 3년 이상·상한 제한 없음, 학력무관, 포트폴리오 제출 필수.",
            "원문상 Figma 필수 명시 없음. 근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "중소기업·운동 및 경기용품 소매업.",
            "제미나이 12-20 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "중소기업",
        "sizeNote": "인원 미확인 · 운동 및 경기용품 소매업",
        "status": "접수중"
    },
    {
        "id": "pagoe",
        "co": "(주)파괴연구소",
        "title": "카카오계열 | 파괴연구소 채용 (각 부문별 채용) 중 아트디렉터",
        "url": "https://www.saramin.co.kr/zf_user/jobs/view?rec_idx=55868727",
        "deadline": "2026-12-29(화)",
        "region": "서울 강남구 대치동",
        "addr": "서울 강남구 대치동 (상세 주소 리포트 미표기 — 원문 확인)",
        "access": "리포트에 상세 이동 경로 미표기 — 원문 확인",
        "min": 55, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "정규직·계약직·인턴 병기 (부문별 상이 가능)",
        "empType": "정규직",
        "career": "아트디렉터 경력 3년 이상 (상한 표기 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "브랜드·캠페인 비주얼 디렉팅",
            "제안서·PT 디자인"
        ],
        "req": [
            "아트디렉터 경력 3년 이상 (상한 표기 없음)"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["사람인 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 3년 이상"},
            {"k": "Figma 필수", "v": "언급 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 55분 (여유 35분)"}
        ],
        "fit": "카카오 계열 파괴연구소의 아트디렉터 자리다. 브랜드·캠페인 비주얼 디렉팅과 제안서·PT 디자인이 시각·제안서 실무와 맞고, 대치동까지 약 55분이다.",
        "notes": [
            "마감 2026-12-29. 정규직·계약직·인턴 병기(부문별 상이 가능) — 지원 시 아트디렉터 부문의 고용형태를 원문에서 확인해야 한다.",
            "아트디렉터 경력 3년 이상, Figma 필수 언급 없음.",
            "학력 조건·급여·근무시간·상세 주소는 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-20 리포트 확정 건. 대시보드·git 이력·12-15~12-19 리포트 어디에도 없는 신규 건으로 대조 확인(제미나이 12-20 리포트는 같은 날 먼저 올라온 뮤즈 문서를 기존 리포트로 보고 중복 처리했다).",
            "통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 카카오계열(리포트 표기)",
        "status": "접수중"
    },
    {
        "id": "cheflink",
        "co": "㈜셰프링크",
        "title": "[셰프링크] F&B 브랜드 콘텐츠 디자이너 채용 (브랜딩·패키지·SNS)",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50567168",
        "deadline": "상시채용",
        "region": "서울 성동구 성수동1가",
        "addr": "서울 성동구 성수동1가 (상세 주소 리포트 미표기 — 원문 확인)",
        "access": "리포트에 상세 이동 경로 미표기 — 원문 확인",
        "min": 70, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "정규직 (수습 3개월)",
        "empType": "정규직",
        "career": "관련 경력 2년 이상 (상한 표기 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "브랜드 아이덴티티·패키지 디자인",
            "인쇄물·SNS 콘텐츠 디자인",
            "제안서 디자인"
        ],
        "req": [
            "관련 경력 2년 이상 (상한 표기 없음)",
            "Illustrator·Photoshop 능숙"
        ],
        "prefer": ["Figma는 우대조건에만 언급 (필수 아님)"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 2년 이상"},
            {"k": "Figma 필수", "v": "아님 — 우대조건에만 언급"},
            {"k": "편도 90분", "v": "통과 · 70분 (여유 20분)"}
        ],
        "fit": "F&B 브랜드의 콘텐츠 디자이너 자리다. 브랜딩·패키지·인쇄물·SNS·제안서까지 한 사람이 다루는 업무라 편집·브랜드·제안서 실무가 모두 맞고, 성수동까지 약 70분이다. 경력 요건이 2년 이상이라 부담도 적다.",
        "notes": [
            "상시채용(채용 시 마감). 정규직(수습 3개월).",
            "관련 경력 2년 이상, Illustrator·Photoshop 능숙. Figma는 우대조건에만 언급.",
            "학력 조건·급여·근무시간·상세 주소는 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-20 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · F&B 브랜드",
        "status": "접수중"
    },
    {
        "id": "allclad",
        "co": "올클래드",
        "title": "[알텐바흐] 브랜드 디자이너 채용",
        "url": "https://www.wanted.co.kr/wd/317091",
        "deadline": "상시채용",
        "region": "서울 송파구 방이동",
        "addr": "서울 송파구 방이동 (상세 주소 리포트 미표기 — 원문 확인)",
        "access": "리포트에 상세 이동 경로 미표기 — 원문 확인",
        "min": 60, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "고용형태 원문 미표기 — 원문 확인",
        "empType": "미확인",
        "career": "경력 3년 이상 (상한 표기 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "브랜드 비주얼 디자인",
            "패키지 디자인",
            "상세페이지 등 브랜드 디자인 전반"
        ],
        "req": [
            "경력 3년 이상 (상한 표기 없음)"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["원티드 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 3년 이상"},
            {"k": "Figma 필수", "v": "언급 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 60분 (여유 30분)"}
        ],
        "fit": "알텐바흐 브랜드의 디자이너 자리다. 브랜드 비주얼·패키지·상세페이지를 두루 다뤄 브랜드·패키지 실무가 맞고, 방이동까지 약 60분이다.",
        "notes": [
            "상시채용(채용 시 마감). 고용형태는 원문 미표기 — 지원 전 원문에서 확인해야 한다.",
            "경력 3년 이상, Figma 언급 없음.",
            "학력 조건·급여·근무시간·상세 주소는 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-20 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 원문 참고",
        "status": "접수중"
    },
    {
        "id": "dmake",
        "co": "㈜디메이크",
        "title": "[디메이크] 마케팅 디자이너 채용",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50555463",
        "deadline": "2027-01-17(일)",
        "region": "서울 강남구 역삼동",
        "addr": "서울 강남구 역삼동 (상세 주소 리포트 미표기 — 원문 확인)",
        "access": "리포트에 상세 이동 경로 미표기 — 원문 확인",
        "min": 60, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "정규직 (수습 3개월)",
        "empType": "정규직",
        "career": "경력 1년 이상 (상한 표기 없음)",
        "edu": "대졸 이상",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "입찰·경쟁 PT 제안서 및 기획서 PPT 디자인",
            "오프라인 제작물·배너·SNS·캠페인 키비주얼 디자인"
        ],
        "req": [
            "경력 1년 이상 (상한 표기 없음)",
            "대졸 이상",
            "포토샵·일러스트레이터·파워포인트 능숙"
        ],
        "prefer": ["Figma는 우대조건에만 언급 (필수 아님)"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 1년 이상"},
            {"k": "Figma 필수", "v": "아님 — 우대조건에만 언급"},
            {"k": "편도 90분", "v": "통과 · 60분 (여유 30분)"}
        ],
        "fit": "입찰·경쟁 PT 제안서와 마케팅 비주얼을 함께 하는 자리다. 제안서·PPT와 오프라인 제작물 경험이 그대로 쓰이고, 역삼동까지 약 60분이다.",
        "notes": [
            "마감 2027-01-17. 정규직(수습 3개월).",
            "경력 1년 이상·대졸 이상, 포토샵·일러스트레이터·파워포인트 능숙. Figma는 우대조건에만 언급.",
            "급여·근무시간·상세 주소는 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-20 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 원문 참고",
        "status": "접수중"
    },
]

excluded_new = []

instructor_new = []

instructor_excluded_new = [
    {
        "co": "포레스트소프트(주)",
        "title": "AI·SW 교육 강사 채용 공고 (상시 채용)",
        "region": "서울 서초구 서초동",
        "deadline": "상시채용",
        "min": 65,
        "reason": "프리랜서 제외 규칙",
        "detail": "고용형태가 '정규직·프리랜서 협의 병기'로 프리랜서가 함께 적혀 있어 규칙상 제외. AI·SW 교육 강의와 교육 콘텐츠 운영, 경력 2년 이상, Figma 언급 없음. 뮤즈 12-20 리포트 확정 건(편도 65분)."
    },
    {
        "co": "휴먼AI교육센터 (휴먼교육센터)",
        "title": "[휴먼교육센터] 인공지능(AI) 빅데이터 강사 채용 [영등포 센터]",
        "region": "서울 영등포구 영등포동",
        "deadline": "2027-01-13(수)",
        "min": 85,
        "reason": "프리랜서 제외 규칙",
        "detail": "고용형태가 '계약직(전환 가능)·프리랜서 병기'로 프리랜서가 함께 적혀 있어 규칙상 제외. 인공지능·빅데이터 국비지원 과정 강의, 경력 상한 표기 없음, Figma 언급 없음. 뮤즈 12-20 리포트 확정 건(편도 85분)."
    },
]

challenge_new = []
challenge_excluded_new = []

# ---- 중복 id 확인 ----
new_ids = [x['id'] for x in recs_new] + [x['id'] for x in instructor_new] + [x['id'] for x in challenge_new]
assert len(new_ids) == len(set(new_ids)), 'duplicate ids in new entries'
assert not (set(new_ids) & existing_ids), set(new_ids) & existing_ids

# ---- 만료 정리 (2026-12-20 기준, 12-19 이전 마감 활성 항목) ----
before = {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')}
expired_moves = []
for k in ('recs', 'stable', 'instructor', 'challenge'):
    keep = []
    for r in d[k]:
        dl = r.get('deadline') or ''
        import re
        m = re.match(r'(\d{4}-\d{2}-\d{2})', dl)
        if m and m.group(1) < '2026-12-20':
            expired_moves.append((k, r.get('co'), r.get('title'), dl))
        else:
            keep.append(r)
    d[k] = keep
assert not expired_moves, expired_moves  # 이번 회차는 만료 항목 없음

# ---- 신규 반영 (신규를 맨 앞에) ----
d['recs'] = recs_new + d['recs']
d['excluded'] = excluded_new + d['excluded']
d['instructor'] = instructor_new + d['instructor']
d['instructor_excluded'] = instructor_excluded_new + d['instructor_excluded']
d['challenge'] = challenge_new + d['challenge']
d['challenge_excluded'] = challenge_excluded_new + d['challenge_excluded']

d['as_of'] = "2026-12-20(일) 09:10"
d['edu_as_of'] = "2026-12-20(일) 09:10 확인 · 제미나이·뮤즈 드라이브 리포트 + 사람인·잡코리아·원티드 원문 검증"
d['route_basis'] = ("Google Maps 대중교통, 2026-12-21(월) 07:50~08:15 출발 기준 편도(12-18 이전 반영분 실측) · "
                    "12-19·12-20 신규 반영분은 리포트 제시 추정치. 실시간 값이라 같은 날에도 몇 분 변동됨.")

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
