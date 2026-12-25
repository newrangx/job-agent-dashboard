#!/usr/bin/env python3
# 2026-12-25 취업 공고 반영 — 뮤즈 12-25 드라이브 문서의 확정 건 + 사람인 12-24 '경력공채' 메일에서 발굴한 후보 1건.
# 경량 반영: 뮤즈 리포트에 이미 검증된 확정 건이므로 지도 API 재호출 없이 리포트 제시값 그대로 넣는다.
# 일반 5건(㈜에이투이커뮤니케이션 · 큐라인 · DAWON · ㈜맵니버스 · (주)맨테크윈), 교육 강사 1건(㈜코멘토).
# ㈔한국장애인상생복지회: 공고명·고용형태 모두 '전속 프리랜서'라 12-19 규칙(프리랜서 제외 · 재택 병행이어도 고용형태가 프리랜서면 제외)에 따라 excluded 기록.
# (주)맨테크윈: 사람인 12-24 경력공채 메일 후보 — 사람인 원문 자동 열람이 막혀 RoleWatch 미러 요약·사람인 기업 페이지로 확인, 통근은 12-25 Google Maps 실측 74분.
import json, io, re

P = 'data/recs.json'
d = json.load(open(P, encoding='utf-8'))

existing_ids = set()
for k in ('recs', 'stable', 'instructor', 'challenge'):
    for r in d.get(k, []):
        existing_ids.add(r.get('id'))

recs_new = [
    {
        "id": "etoicomm",
        "co": "㈜에이투이커뮤니케이션",
        "title": "광고홍보대행사 / 기획 및 디자인",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50560592",
        "deadline": "2027-01-17",
        "region": "서울 강남구 역삼동",
        "addr": "서울 강남구 언주로99길 20 일송빌딩 201호 (원문 확인)",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 70, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 70분 (경로 미표기)"],
        "emp": "정규직 (수습 3개월)",
        "empType": "정규직",
        "career": "신입·경력 (상한 없음)",
        "edu": "초대졸 이상",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "광고·홍보 디자인 및 콘텐츠 제작",
            "광고·홍보 기획 및 실행 (별도 포지션)"
        ],
        "req": [
            "신입·경력 (상한 없음)",
            "초대졸 이상",
            "Illustrator·Photoshop 가능자"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 — 잡코리아 이력서 (원문 확인)"],
        "process": ["서류전형 → 1차 면접 → 최종합격 (원문 확인)"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 신입·경력"},
            {"k": "Figma 필수", "v": "명시 없음 — 리포트에 Figma 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 약 70분 (여유 20분, 추정치)"}
        ],
        "fit": "광고홍보대행사의 광고·홍보 디자인 및 콘텐츠 제작 자리다. 정규직(수습 3개월)이고 신입·경력(상한 없음)·초대졸 이상, Illustrator·Photoshop 가능자를 본다. 모집은 광고/홍보 디자인 및 실행, 광고/홍보 기획 및 실행 2개 포지션이며 마감은 2027-01-17(채용 시 마감)이다. 역삼동까지 약 70분이다.",
        "notes": [
            "마감 2027-01-17(일) · 채용 시 마감 — 오늘 12-25 기준 23일 남음.",
            "정규직(수습 3개월), 신입·경력(상한 없음)·초대졸 이상, Illustrator·Photoshop 가능자.",
            "잡코리아 모집 2개 포지션: 광고/홍보 디자인 및 실행 · 광고/홍보 기획 및 실행.",
            "역삼동까지 약 70분 — 뮤즈 리포트 추정치(경로 미표기).",
            "급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-25 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 광고홍보대행사",
        "status": "접수중"
    },
    {
        "id": "quline",
        "co": "큐라인",
        "title": "사보 편집디자이너 채용",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50533501",
        "deadline": "2027-01-14",
        "region": "서울 중구 필동3가",
        "addr": "서울 중구 필동로 76-6 (필동3가) 3층 (원문 확인)",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 75, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 75분 (경로 미표기)"],
        "emp": "정규직(협의) · 계약직 2개월 후 정규직 전환 가능",
        "empType": "정규직",
        "career": "편집디자인 경력 2년 이상 (상한 없음)",
        "edu": "초대졸 이상",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "정기간행물·사보 등 출판 편집디자인",
            "뉴스레터·웹진 제작"
        ],
        "req": [
            "편집디자인 경력 2년 이상 (상한 없음)",
            "초대졸 이상",
            "포트폴리오 첨부"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 · 이메일 접수 — 포트폴리오 첨부 (원문 확인)"],
        "process": ["서류전형 → 1차 면접 → 최종합격 (원문 확인)"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 2년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — 리포트에 Figma 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 약 75분 (여유 15분, 추정치)"}
        ],
        "fit": "사보(회사·기관 소식지)와 정기간행물 편집디자인, 뉴스레터·웹진 제작을 맡는 자리다. 정규직(협의) 또는 계약직 2개월 후 정규직 전환이 가능하고 편집디자인 경력 2년 이상(상한 없음)·초대졸 이상을 본다. 필동3가까지 약 75분이고 마감은 2027-01-14이다.",
        "notes": [
            "마감 2027-01-14(목) — 오늘 12-25 기준 20일 남음.",
            "정규직(협의)·계약직 2개월 후 정규직 전환 가능, 편집디자인 경력 2년 이상(상한 없음)·초대졸 이상.",
            "필동3가까지 약 75분 — 뮤즈 리포트 추정치(경로 미표기).",
            "급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-25 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 사보·출판 편집디자인",
        "status": "접수중"
    },
    {
        "id": "dawon",
        "co": "DAWON",
        "title": "[DAWON] 편집디자이너 채용합니다. (서울)",
        "url": "https://www.saramin.co.kr/zf_user/jobs/relay/view?view_type=search&rec_idx=55743843",
        "deadline": "2027-01-02",
        "region": "서울 송파구 (동 미표기, 송이로 주소)",
        "addr": "서울 송파구 송이로 일대 (동 미표기 — 리포트 기준)",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 55, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 55분 (경로 미표기)"],
        "emp": "정규직 (수습 3개월)",
        "empType": "정규직",
        "career": "경력 3년 이상 (상한 없음)",
        "edu": "리포트에 학력 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "편집디자인 메인 업무",
            "웹디자인 서브 업무"
        ],
        "req": [
            "경력 3년 이상 (상한 없음)",
            "Photoshop·Illustrator·InDesign 가능자"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["사람인 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 3년 이상"},
            {"k": "Figma 필수", "v": "명시 없음 — 리포트에 Figma 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 약 55분 (여유 35분, 추정치)"}
        ],
        "fit": "편집디자인이 메인이고 웹디자인이 서브인 디자이너 자리다. 정규직(수습 3개월)이고 경력 3년 이상(상한 없음), Photoshop·Illustrator·InDesign 가능자를 본다. 송파구 송이로 일대까지 약 55분이고 마감은 2027-01-02이다.",
        "notes": [
            "마감 2027-01-02 — 오늘 12-25 기준 8일 남음.",
            "정규직(수습 3개월), 경력 3년 이상(상한 없음), Photoshop·Illustrator·InDesign 가능자.",
            "송파구 송이로 일대까지 약 55분 — 뮤즈 리포트 추정치(경로 미표기).",
            "학력·급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-25 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 편집·웹디자인",
        "status": "접수중"
    },
    {
        "id": "mapnibus",
        "co": "㈜맵니버스",
        "title": "[경력/디자이너] 센스있고 재능있는 컨텐츠 디자이너를 찾습니다.",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50574729",
        "deadline": "2027-01-21",
        "region": "서울 강동구 성내동 (원문 주소는 천호동)",
        "addr": "서울 강동구 천호대로151길 19 3층 (천호동 · 원문 표기, 리포트는 성내동)",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 65, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 65분 (경로 미표기)"],
        "emp": "정규직(수습 2개월) · 계약직 2개월 후 정규직 전환 가능",
        "empType": "정규직",
        "career": "콘텐츠 디자인 경력 3년 이상 (상한 없음)",
        "edu": "리포트에 학력 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "콘텐츠·SNS 디자인 제작"
        ],
        "req": [
            "콘텐츠 디자인 경력 3년 이상 (상한 없음)",
            "포트폴리오 제출"
        ],
        "prefer": ["Figma는 우대사항 (필수 아님)"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 (원문 확인)"],
        "process": ["서류전형 → 1차 면접 → 최종합격 (원문 확인)"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 3년 이상"},
            {"k": "Figma 필수", "v": "우대사항 — 필수 아님"},
            {"k": "편도 90분", "v": "통과 · 약 65분 (여유 25분, 추정치)"}
        ],
        "fit": "콘텐츠·SNS 디자인을 제작하는 콘텐츠 디자이너 자리다. 정규직(수습 2개월) 또는 계약직 2개월 후 정규직 전환이 가능하고 콘텐츠 디자인 경력 3년 이상(상한 없음)에 포트폴리오가 필요하다. Figma는 우대사항으로만 적혀 있어 필수 요건이 아니다. 강동구 천호대로151길(원문 기준 천호동)까지 약 65분이고 마감은 2027-01-21이다.",
        "notes": [
            "마감 2027-01-21(목) — 오늘 12-25 기준 27일 남음.",
            "정규직(수습 2개월)·계약직 2개월 후 정규직 전환 가능, 콘텐츠 디자인 경력 3년 이상(상한 없음), 포트폴리오 제출.",
            "Figma는 우대사항 — 필수 요건이 아니라 고정 제외 규칙에 해당하지 않는다.",
            "리포트는 성내동으로 적었으나 잡코리아 원문 주소는 서울 강동구 천호대로151길 19 3층(천호동).",
            "학력·급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-25 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 콘텐츠·SNS 디자인",
        "status": "접수중"
    },
    {
        "id": "maentecwin",
        "co": "(주)맨테크윈",
        "title": "[삼성전자/강남] 웹디자인 채용",
        "url": "https://www.saramin.co.kr/zf_user/jobs/relay/view?view_type=search&rec_idx=55845875",
        "deadline": "2026-12-30",
        "region": "서울 강남구 역삼동 (강남대로 362 대륭강남타워)",
        "addr": "서울 강남구 강남대로 362 대륭강남타워 (역삼동 · 강남역 200m 이내)",
        "access": "강남역(신분당선) 200m 이내",
        "min": 74, "km": 19.4, "dep": "08:07", "arr": "09:13", "walk": 4,
        "route": ["57번 버스 → 단대오거리역 · 452번 → 강남역 (12-28 08:07 출발 기준 74분, Google Maps 실측)"],
        "emp": "파견직 (1년 + 1년, 최대 2년)",
        "empType": "파견",
        "career": "동종계열 2년 이상 우대 (상한 없음)",
        "edu": "학력무관",
        "pay": "월 466만원 · 연봉 5,600만원 (성과급 포함 평균 연봉 6,200만원)",
        "hours": "주 5일(월~금) 09:00~18:00 · 자율출퇴근제",
        "duties": [
            "세일즈토크·썸네일 디자인 (PC·모니터·TV·프린터·공청기 등)",
            "템플릿·팝업 디자인",
            "PPT 디자인",
            "그 외 디자인 제반 업무"
        ],
        "req": [
            "동종계열 2년 이상 우대 (상한 없음)",
            "이미지 편집 가능자 (포토샵·일러스트)",
            "학력무관"
        ],
        "prefer": ["디자인 관련 전공 학자 우대"],
        "welfare": [
            "4대보험·퇴직연금·연차·연차수당·휴일수당·성과급",
            "구내식당(사원식당)·카페테리아·휴게실·회의실",
            "경조휴가·보건휴가·시간제 연차"
        ],
        "submit": ["사람인 입사지원 · 홈페이지 지원 — 자사양식 이력서·이력서(사진)·자기소개서·직무기술서·포트폴리오 (원문 확인)"],
        "process": ["서류전형 → 1차 면접 → 최종합격"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 동종계열 2년 이상 우대"},
            {"k": "Figma 필수", "v": "명시 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 74분 (여유 16분, 12-25 Google Maps 실측)"}
        ],
        "fit": "삼성전자 강남(대륭강남타워)에서 PC·모니터·TV·프린터 등 가전 세일즈토크와 썸네일, 템플릿·팝업·PPT 디자인을 맡는 웹디자인직(1명)이다. 포토샵·일러스트 이미지 편집이 가능해야 하고 동종계열 2년 이상을 우대한다(상한 없음). 파견직 1년+1년(최대 2년), 월 466만원·연봉 5,600만원(성과급 포함 평균 6,200만원), 강남역 200m, 편도 약 74분이며 마감은 2026-12-30 24시다.",
        "notes": [
            "마감 2026-12-30 24:00 — 오늘 12-25 기준 5일 남음.",
            "고용형태: 파견직(1년+1년, 최대 2년), 월 466만원·연봉 5,600만원(성과급 포함 평균 6,200만원).",
            "사람인 12-24 '경력공채' 메일에서 발굴한 후보 — 사람인 원문 페이지 자동 열람이 차단돼 RoleWatch 미러 요약과 사람인 기업 페이지로 확인했다.",
            "통근은 12-25 Google Maps 실측(12-28 08:07 출발 기준 74분, 57번→452번).",
            "제출서류: 자사양식 이력서·이력서(사진)·자기소개서·직무기술서·포트폴리오. 접수 2026-12-15 14시~2026-12-30 24시."
        ],
        "size": "미확인",
        "sizeNote": "모집 1명 · (주)맨테크윈 파견(삼성전자 강남)",
        "status": "접수중"
    },
]

instructor_new = [
    {
        "kind": "edu",
        "status": "접수중",
        "id": "edu-comento",
        "cat": "기업교육·HRD",
        "sec": "기업·HRD",
        "co": "㈜코멘토",
        "title": "여러기업의 AX전환을 교육으로 돕는 기업교육 매니저(신입/경력)",
        "url": "https://www.saramin.co.kr/zf_user/jobs/relay/view?view_type=search&rec_idx=55923999",
        "deadline": "2027-01-08",
        "region": "서울 중구 봉래동1가",
        "addr": "리포트에 상세주소 미표기 — 원문 확인",
        "access": "리포트에 역·정류장 미표기 — 원문 확인",
        "min": 80, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["리포트 제시 추정치 — 약 80분 (경로 미표기)"],
        "emp": "정규직 (수습 3개월)",
        "empType": "정규직",
        "career": "경력·학력 무관 (상한 없음)",
        "edu": "학력무관",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "고객사별 AX 전환 기업교육 설계·제안·운영"
        ],
        "req": [
            "경력·학력 무관 (상한 없음)",
            "고객 지향·자기주도 업무 역량"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["사람인 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력·학력 무관"},
            {"k": "Figma 필수", "v": "명시 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 약 80분 (여유 10분, 추정치)"}
        ],
        "fit": "고객사별 AX(인공지능 전환) 기업교육을 설계·제안·운영하는 기업교육 매니저 자리다. 정규직(수습 3개월)이고 경력·학력 무관에 상한이 없다. 중구 봉래동1가까지 약 80분이고 마감은 2027-01-08이다.",
        "notes": [
            "마감 2027-01-08 — 오늘 12-25 기준 14일 남음.",
            "정규직(수습 3개월), 경력·학력 무관(상한 없음), 고객 지향·자기주도 업무 역량.",
            "중구 봉래동1가까지 약 80분 — 뮤즈 리포트 추정치(경로 미표기), 여유 10분.",
            "급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-25 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 기업교육(AX 전환)"
    }
]

challenge_new = []

excluded_new = [
    {
        "co": "㈔한국장애인상생복지회",
        "title": "전속 프리랜서 디자이너 모집(인디자인/한글)",
        "region": "서울 금천구 가산동 (대륭테크노타운13차) · 재택근무 가능 표기",
        "deadline": "2027-01-14",
        "min": None,
        "empType": "프리랜서",
        "size": "미확인",
        "reason": "프리랜서 제외 규칙",
        "detail": "공고명에 '전속 프리랜서'가 명시되고 잡코리아 고용형태도 프리랜서(경력 5년↑)라 고정 제외 규칙(프리랜서 제외 · 재택 병행이어도 고용형태가 프리랜서면 제외)으로 제외. 잡코리아 원문 확인: 접수 2026.12.14~2027.01.14, 서울 금천구 가산디지털1로 24(가산동, 대륭테크노타운13차) B102-3호·905호, 포트폴리오 첨부, 서류전형→1차 면접→최종합격. 뮤즈 12-25 리포트는 '재택근무 가능 표기로 유지'라 적었으나 재택 여부와 무관하게 고용형태가 프리랜서라 제외한다."
    },
    {
        "co": "한피티",
        "title": "발표자료(프레젠테이션) 제작 디자이너",
        "region": "전남 광주 서구 (재택근무 가능)",
        "deadline": "2027-02-20",
        "min": 0,
        "empType": "프리랜서",
        "size": "미확인",
        "reason": "프리랜서 제외 규칙",
        "detail": "사람인 12-24 경력공채 메일 후보. 공고명은 발표자료(PPT) 디자인이지만 사람인 기업 페이지 기준 고용형태가 프리랜서(경력 3년↑, 건당 80만원, 광주 서구·재택근무 가능)라 프리랜서 제외 규칙으로 제외. 사람인 원문 자동 열람이 차단돼 사람인 기업 페이지·검색 요약으로 확인했다."
    },
    {
        "co": "동호에이치알(주)",
        "title": "[역세권/커리어UP] 대기업 KT 그룹 미디어 운영 디자이너 채용",
        "region": "서울 동작구 보라매로5길 23 (KT알파 본사, 신대방동)",
        "deadline": "상시채용",
        "min": None,
        "empType": "파견",
        "size": "미확인",
        "reason": "Figma 필수",
        "detail": "사람인 12-24 경력공채 메일 후보. KT알파 미디어디자인팀 파견직(1년+자체계약직 11개월), 월 225~250만원, 운영 배너·썸네일 제작 자리로 'Figma 활용 경험자(컴포넌트, 스타일 사용 포함) 활용 가능자 필수' 요건이 명시돼 Figma 필수 제외 규칙에 해당. 경력 1년 이상·학력무관. RoleWatch 미러 요약 기준."
    },
    {
        "co": "(주)뉴젠컴",
        "title": "2026 하반기 디자인팀 정규직 채용 (경력)",
        "region": "서울 강서구 (마곡동 일대 추정)",
        "deadline": "2026-12-31",
        "min": 91,
        "empType": "정규직",
        "size": "미확인",
        "reason": "편도 90분 기준",
        "detail": "사람인 12-25 추천 메일 후보. 경력 3년↑ 정규직, 광고·그래픽·배너·리플렛·브로슈어(전시·컨벤션·행사 대행업). 12-25 Google Maps 기준 금광로 71 → 강서구 마곡동 대중교통 편도 91분(12-28 08:09 출발)으로 90분 이상 제외 기준에 해당."
    },
    {
        "co": "(주)아트숨비",
        "title": "(주)아트숨비 시각/제품 디자이너 경력직 채용",
        "region": "서울 은평구 은평로8길 9 (응암동)",
        "deadline": "2026-12-31",
        "min": 113,
        "empType": "정규직",
        "size": "미확인",
        "reason": "편도 90분 기준",
        "detail": "사람인 12-25 추천 메일 후보. 경력 4년↑ 정규직(수습 3개월), 서울 은평구 응암동. 12-25 Google Maps 기준 금광로 71 → 은평구 응암동 대중교통 편도 약 113분(12-28 08:08 출발)으로 90분 이상 제외 기준에 해당."
    }
]

instructor_excluded_new = []

challenge_excluded_new = []

# ---- 중복 id 확인 ----
new_ids = [x['id'] for x in recs_new] + [x['id'] for x in instructor_new] + [x['id'] for x in challenge_new]
assert len(new_ids) == len(set(new_ids)), 'duplicate ids in new entries'
assert not (set(new_ids) & existing_ids), set(new_ids) & existing_ids

# ---- 만료 정리 (2026-12-25 기준, 2026-12-25 이전 마감 활성 항목) ----
before = {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')}
expired = {'recs': [], 'instructor': [], 'challenge': []}
for k in ('recs', 'instructor', 'challenge'):
    keep = []
    for r in d[k]:
        dl = r.get('deadline') or ''
        m = re.match(r'(\d{4}-\d{2}-\d{2})', dl)
        if m and m.group(1) < '2026-12-25':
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
        "detail": "2026-12-24 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })
for r in expired['instructor']:
    m = re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '')
    instructor_excluded_new.append({
        "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
        "deadline": (m.group(1) if m else r.get('deadline')),
        "min": r.get('min'), "reason": "공고 마감",
        "detail": "2026-12-24 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })
for r in expired['challenge']:
    m = re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '')
    challenge_excluded_new.append({
        "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
        "deadline": (m.group(1) if m else r.get('deadline')),
        "min": r.get('min'), "reason": "공고 마감",
        "detail": "2026-12-24 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })

# ---- 신규 반영 (신규를 맨 앞에) ----
d['recs'] = recs_new + d['recs']
d['excluded'] = excluded_new + d['excluded']
d['instructor'] = instructor_new + d['instructor']
d['instructor_excluded'] = instructor_excluded_new + d['instructor_excluded']
d['challenge'] = challenge_new + d['challenge']
d['challenge_excluded'] = challenge_excluded_new + d['challenge_excluded']

d['as_of'] = "2026-12-25(금) 09:35"
d['edu_as_of'] = "2026-12-25(금) 09:35 확인 · 뮤즈 드라이브 리포트 + 사람인 12-24 경력공채 메일 후보 1건(맨테크윈) 검증(제미나이 12-25 리포트 없음)"
d['route_basis'] = ("Google Maps 대중교통, 2026-12-21(월) 07:50~08:15 출발 기준 편도(12-18 이전 반영분 실측) · "
                    "12-19~12-25 뮤즈 리포트 반영분은 리포트 제시 추정치 · "
                    "(주)맨테크윈 1건은 12-28 08:07 출발 기준 실측 74분(12-25 조회). "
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
