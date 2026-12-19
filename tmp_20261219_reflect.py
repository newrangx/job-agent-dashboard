#!/usr/bin/env python3
# 2026-12-19 취업 공고 반영 — 제미나이·뮤즈 12-19 드라이브 문서의 확정 건 3건.
# 경량 반영: 리포트에 이미 검증된 확정 건이므로 지도 API 재호출 없이 리포트 제시값 그대로 넣는다.
import json, io

P = 'data/recs.json'
d = json.load(open(P, encoding='utf-8'))

existing_ids = set()
for k in ('recs', 'stable', 'instructor', 'challenge'):
    for r in d.get(k, []):
        existing_ids.add(r.get('id'))

recs_new = [
    {
        "id": "dnc",
        "co": "디엔씨",
        "title": "디지털 카탈로그 편집디자이너(인디자인) 모집",
        "url": "https://www.saramin.co.kr/zf_user/jobs/relay/view?view_type=list&rec_idx=55744537",
        "deadline": "상시채용 · 채용 시 마감",
        "region": "서울 서초구 서초동",
        "addr": "서울 서초구 서초대로77길 39 MK빌딩 1111호",
        "access": "신분당선 신논현역 300m 이내",
        "min": 54, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "정규직 수습 3개월 · 계약직 전환형 2개월 · 프리랜서 병기",
        "empType": "정규직",
        "career": "경력 3년 이상 (상한 없음)",
        "edu": "학력무관",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": ["웹·모바일용 PDF 및 온라인 브로슈어 등 다페이지 디지털 카탈로그 편집 디자인"],
        "req": ["경력 3년 이상", "학력무관", "InDesign·Photoshop·Illustrator 실무 활용 우수자"],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["사람인 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [{"k": "경력 상한", "v": "없음 — 3년 이상"},
                   {"k": "Figma 필수", "v": "명시 없음 — 요구 문구 없음"},
                   {"k": "편도 90분", "v": "통과 · 54분 (여유 36분)"}],
        "fit": "다페이지 디지털 카탈로그 편집 디자인 자리다. 인디자인·포토샵·일러스트 실무가 그대로 맞고, 신논현역 300m·집에서 54분이다.",
        "notes": ["상시채용(원문: 채용시 마감).",
                  "고용형태는 정규직 수습 3개월·계약직 전환형 2개월·프리랜서가 함께 적혀 있다.",
                  "중소기업·업력 36년차. 급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
                  "제미나이 12-19 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."],
        "size": "중소기업", "sizeNote": "업력 36년차 · 인원 미확인", "status": "접수중"
    },
]

excluded_new = []

instructor_new = [
    {
        "kind": "edu", "status": "접수중", "id": "edu-cntot", "cat": "기업교육·HRD", "sec": "기업·HRD",
        "co": "씨앤토트",
        "title": "조직 변화관리 교육 강사 및 컨설턴트 모집 (경력)",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50505827",
        "deadline": "2027-01-15(금)",
        "region": "서울 서초구 방배동",
        "addr": "서울 서초구 방배동 (상세 주소 리포트 미표기 — 원문 확인)",
        "access": "리포트에 상세 이동 경로 미표기 — 원문 확인",
        "min": 70, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "정규직 (경력직)", "empType": "정규직",
        "career": "경력 (상한 표기 없음)", "edu": "초대졸 이상",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": ["조직 변화관리·기업교육 강사 및 컨설턴트"],
        "req": ["경력직 (경력 상한 표기 없음)", "초대졸 이상",
                "Microsoft 365·Copilot·Office 활용, AI·업무생산성·변화관리 컨설팅 스킬"],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [{"k": "경력 상한", "v": "없음 — 상한 표기 없음"},
                   {"k": "Figma 필수", "v": "언급 없음"},
                   {"k": "편도 90분", "v": "통과 · 70분 (여유 20분)"}],
        "fit": "조직 변화관리·기업교육 강사와 컨설턴트를 함께 뽑는 정규직 자리다. AI·업무생산성(365·Copilot) 교육과 변화관리 컨설팅 경험이 그대로 쓰이고, 방배동까지 70분이다.",
        "notes": ["마감 2027-01-15. 정규직 경력직, 초대졸 이상.",
                  "경력 상한 표기는 없다.",
                  "급여·근무시간·상세 주소는 리포트에 없어 원문에서 확인해야 한다.",
                  "뮤즈 12-19 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."],
        "size": "미확인", "sizeNote": "인원 미확인 · 조직변화관리 교육·컨설팅"
    },
]

instructor_excluded_new = [
    {"co": "한국종합교육원㈜", "title": "HRD 직업훈련 교육운영, 교수학습설계 행정 정규직 채용 (경력)",
     "region": "서울 강남구 논현동", "deadline": "2026-12-18", "min": 61, "reason": "공고 마감",
     "detail": "2026-12-18 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."},
]

challenge_new = [
    {
        "kind": "chal", "status": "접수중", "id": "ch-worldcup", "cat": "브랜드·패키지", "sec": "콘텐츠",
        "co": "월드컵컨벤션(주)",
        "title": "[재택 병행] 프리랜서 시각 디자이너 (정규직 전환 가능)",
        "url": "https://zighang.com/recruitment/e19a91e4-8f60-479b-84a7-f7140eb0b75d",
        "deadline": "2027-01-10(일)",
        "region": "서울 마포구 성산동 (주 1회 출근·재택 병행)",
        "addr": "서울 마포구 월드컵로 240 (성산동)",
        "access": "주 1회 출근 및 재택 병행 · 추후 격주 출근 가능",
        "min": 108, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "프리랜서 · 주 3~5회 근무 협의 (정규직 전환 가능)", "empType": "프리랜서",
        "career": "경력무관", "edu": "학사 이상",
        "pay": "재택 일급 14만원 · 출근 일급 18만원",
        "hours": "주 3~5회 근무 협의 · 주 1회 출근 및 재택 병행 (추후 격주 출근 가능)",
        "duties": ["사이니지·인쇄물 디자인·편집", "관련 부서·협력업체 미팅"],
        "req": ["경력무관", "학사 이상", "Illustrator 최상급·Photoshop 상급 이상 활용"],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["재택 일급 14만원 · 출근 일급 18만원", "정규직 전환 가능"],
        "submit": ["직행 공고 원문에서 지원"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [{"k": "경력 상한", "v": "없음 — 경력무관"},
                   {"k": "Figma 필수", "v": "요구 문구 없음"},
                   {"k": "편도 90분", "v": "초과 · 108분 (주 1회 출근·재택 병행)"}],
        "fit": "사이니지·인쇄물 디자인을 주 1회 출근·재택 병행으로 하는 프리랜서 자리다. 출근일은 편도 108분으로 90분 기준을 넘지만 재택이 병행되고, 일러스트 최상급·포토샵 상급 실력을 바로 쓴다.",
        "notes": ["번외·도전 섹션 — 재택 병행 프리랜서 트랙.",
                  "마감 2027-01-10. 재택 일급 14만원·출근 일급 18만원, 정규직 전환 가능.",
                  "12-18 반영한 상록아트홀㈜(강남 선릉, 57분) 공고와 제목·일급·마감·자격요건이 같은 양식이다 — 사업장만 마포 성산동으로 다르다.",
                  "중소기업·23명. 제미나이 12-19 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."],
        "size": "중소기업", "sizeNote": "23명 · 컨벤션"
    },
]

challenge_excluded_new = [
    {"co": "텔유어월드", "title": "[AI에 대체되지 않을 신사업부] 트렌디하고 힙한 브랜드 디자이너",
     "region": "서울 광진구 자양동", "deadline": "2026-12-18", "min": 69, "reason": "공고 마감",
     "detail": "2026-12-18 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."},
]

# ---- 중복 id 확인 ----
new_ids = [x['id'] for x in recs_new] + [x['id'] for x in instructor_new] + [x['id'] for x in challenge_new]
assert len(new_ids) == len(set(new_ids)), 'duplicate ids in new entries'
assert not (set(new_ids) & existing_ids), set(new_ids) & existing_ids

# ---- 만료 정리 (2026-12-18 마감) ----
before = {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')}
d['instructor'] = [r for r in d['instructor'] if r.get('id') != 'edu-kjonghap']
d['challenge'] = [r for r in d['challenge'] if r.get('id') != 'ch-tellyou']

# ---- 신규 반영 (신규를 맨 앞에) ----
d['recs'] = recs_new + d['recs']
d['excluded'] = excluded_new + d['excluded']
d['instructor'] = instructor_new + d['instructor']
d['instructor_excluded'] = instructor_excluded_new + d['instructor_excluded']
d['challenge'] = challenge_new + d['challenge']
d['challenge_excluded'] = challenge_excluded_new + d['challenge_excluded']

d['as_of'] = "2026-12-19(토) 09:10"
d['edu_as_of'] = "2026-12-19(토) 09:10 확인 · 제미나이·뮤즈 드라이브 리포트 + 사람인·잡코리아·직행 원문 검증"
d['route_basis'] = ("Google Maps 대중교통, 2026-12-21(월) 07:50~08:15 출발 기준 편도(12-18 이전 반영분 실측) · "
                    "12-19 신규 3건은 리포트 제시 추정치. 실시간 값이라 같은 날에도 몇 분 변동됨.")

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
