#!/usr/bin/env python3
# 2026-12-21 취업 공고 반영 — 제미나이·뮤즈 12-21 드라이브 문서의 확정 건.
# 경량 반영: 리포트에 이미 검증된 확정 건이므로 지도 API 재호출 없이 리포트 제시값 그대로 넣는다.
# 제외: 고려IT직업전문학교(편도 약 90분 — 90분 이상 기준으로 instructor_excluded 기록).
#       (주)두드림교육(프리랜서, 12-19 이미 instructor_excluded에 있음)은 중복이라 추가하지 않음.
import json, io, re

P = 'data/recs.json'
d = json.load(open(P, encoding='utf-8'))

existing_ids = set()
for k in ('recs', 'stable', 'instructor', 'challenge'):
    for r in d.get(k, []):
        existing_ids.add(r.get('id'))

recs_new = [
    {
        "id": "designnow",
        "co": "(주)디자인나우",
        "title": "시각디자이너 경력사원 및 신입사원 채용 (정규직, 주 4.5일제)",
        "url": "https://www.saramin.co.kr/zf_user/jobs/relay/view?view_type=list&rec_idx=55836375",
        "deadline": "2026-12-24(목)",
        "region": "서울 강남구 논현동",
        "addr": "서울 강남구 논현동 거평타운 1810호",
        "access": "신논현역 300m",
        "min": 68, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["버스 57 → 452 (리포트 제시)"],
        "emp": "정규직 (주 4.5일제)",
        "empType": "정규직",
        "career": "경력 2년 이상 · 신입 지원 가능 (상한 없음)",
        "edu": "대졸(4년) 이상",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "주 4.5일제",
        "duties": [
            "북디자인·표지·잡지·카탈로그·포스터·BI/CI 등 시각 및 편집 디자인 전반"
        ],
        "req": [
            "경력 2년 이상 (상한 없음) / 신입 지원 가능",
            "대졸(4년) 이상",
            "포트폴리오 지참",
            "코렐드로우·Photoshop 활용"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["사람인 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 2년 이상, 상한 없음"},
            {"k": "Figma 필수", "v": "명시 없음 — 코렐드로우·Photoshop 활용"},
            {"k": "편도 90분", "v": "통과 · 68분 (여유 22분)"}
        ],
        "fit": "출판·편집 디자인 전반을 다루는 시각디자이너 자리다. 북디자인·표지·잡지·카탈로그·포스터 업무가 편집 실무와 맞고, 신논현역 300m·집에서 약 68분이다. 다만 마감이 12-24로 사흘 남았다.",
        "notes": [
            "마감 2026-12-24(D-3) — 오늘 12-21 기준 사흘 남음.",
            "정규직·주 4.5일제, 대졸(4년) 이상, 경력 2년 이상(신입 지원 가능·상한 없음).",
            "원문상 Figma 필수 명시 없음(코렐드로우·Photoshop 활용). 급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "제미나이 12-21 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 리포트 표기 없음",
        "status": "접수중"
    },
    {
        "id": "ynscommerce",
        "co": "(주)와이엔에스커머스",
        "title": "브랜드·굿즈 그래픽 디자이너",
        "url": "https://www.wanted.co.kr/wd/399867",
        "deadline": "2027-01-31(일)",
        "region": "경기 하남시 덕풍동",
        "addr": "경기 하남시 미사대로 520 C동 603호",
        "access": "8호선 → 5호선 하남풍산역",
        "min": 76, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["8호선 → 5호선 하남풍산역 (리포트 제시)"],
        "emp": "고용형태 리포트 미표기 — 원문 확인",
        "empType": "미확인",
        "career": "경력 3년 이상 (상한 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "브랜드 아이덴티티·그래픽 시스템 개발",
            "상품 제안서·프레젠테이션·패키지·굿즈·홈페이지·SNS 비주얼 제작",
            "인쇄 검수"
        ],
        "req": [
            "경력 3년 이상 (상한 없음)",
            "Adobe Photoshop·Illustrator 능숙",
            "인쇄·제작 프로세스 이해",
            "포트폴리오 필수"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["원티드 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 3년 이상"},
            {"k": "Figma 필수", "v": "언급 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 76분 (여유 14분)"}
        ],
        "fit": "브랜드 아이덴티티와 굿즈·패키지·제안서·SNS 비주얼을 함께 만드는 자리다. 브랜딩·인쇄 제작·제안서 시각화 경험이 그대로 쓰이고, 하남풍산역 인근·집에서 약 76분이다.",
        "notes": [
            "마감 2027-01-31. 중소기업·10명.",
            "경력 3년 이상(상한 없음), Photoshop·Illustrator 능숙, 인쇄·제작 프로세스 이해, 포트폴리오 필수.",
            "고용형태·학력·급여·근무시간은 리포트에 없어 원문에서 확인해야 한다.",
            "제미나이 12-21 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "중소기업",
        "sizeNote": "10명 · 리포트 표기",
        "status": "접수중"
    },
    {
        "id": "loondesign",
        "co": "(주)룬디자인",
        "title": "편집디자이너 모집(신입 및 경력) (정규직)",
        "url": "https://www.saramin.co.kr/zf_user/jobs/relay/view?view_type=list&rec_idx=55857618",
        "deadline": "2027-02-14(일)",
        "region": "서울 서초구 반포동",
        "addr": "서울 서초구 서래로5길 15 신동빌딩 2층",
        "access": "신반포역 800m",
        "min": 79, "km": None, "dep": None, "arr": None, "walk": None,
        "route": ["버스 57 → 452 (리포트 제시)"],
        "emp": "정규직",
        "empType": "정규직",
        "career": "경력무관 (신입·경력, 상한 없음)",
        "edu": "학력무관",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "카탈로그·인쇄물 등 편집디자인",
            "그래픽·시각·디지털 디자인"
        ],
        "req": [
            "경력무관 (신입·경력, 상한 없음)",
            "학력무관",
            "Illustrator·Photoshop 활용",
            "포트폴리오 제출"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["사람인 입사지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력무관"},
            {"k": "Figma 필수", "v": "명시 없음 — Illustrator·Photoshop"},
            {"k": "편도 90분", "v": "통과 · 79분 (여유 11분)"}
        ],
        "fit": "반포동 편집디자인 전문 회사 자리다. 카탈로그·인쇄물 편집과 그래픽·디지털 디자인을 두루 다뤄 편집 실무가 그대로 맞고, 경력무관이라 15년 경력도 부담이 없다. 다만 신반포역 800m·약 79분으로 여유가 11분뿐이다.",
        "notes": [
            "마감 2027-02-14. 정규직, 중소기업·10명.",
            "경력무관·학력무관, Illustrator·Photoshop 활용, 포트폴리오 제출.",
            "신반포역 800m로 역에서 멀고 약 79분 — 출근 시간대 재확인 권장.",
            "급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "제미나이 12-21 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "중소기업",
        "sizeNote": "10명 · 리포트 표기",
        "status": "접수중"
    },
    {
        "id": "hanaroadcom",
        "co": "하나로애드컴",
        "title": "입찰 제안서 작성, 프레젠테이션, 콘텐츠 기획자",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50541989",
        "deadline": "2027-01-15(금)",
        "region": "서울 강남구 신사동",
        "addr": "서울 강남구 신사동 (상세 주소 리포트 미표기 — 원문 확인)",
        "access": "리포트에 상세 이동 경로 미표기 — 원문 확인",
        "min": 60, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "정규직 (협의)",
        "empType": "정규직",
        "career": "콘텐츠 기획·제안서 작성 경력 3년 이상 (헤더 표기 경력 5년 이상, 상한 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "광고·마케팅 콘텐츠 기획",
            "입찰 제안서 작성",
            "제안 PT 자료 기획·발표"
        ],
        "req": [
            "콘텐츠 기획·제안서 작성 경력 3년 이상 (상한 없음)",
            "PPT 제안서 능력",
            "포트폴리오 필수"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 3년 이상 (헤더는 5년 이상 표기)"},
            {"k": "Figma 필수", "v": "언급 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 60분 (여유 30분)"}
        ],
        "fit": "입찰 제안서 작성과 제안 PT 발표를 맡는 콘텐츠 기획자 자리다. 공공·B2B 입찰 제안서 기획·시각화 경력이 그대로 맞고, 신사동까지 약 60분이다.",
        "notes": [
            "마감 2027-01-15. 정규직(협의).",
            "경력 3년 이상(헤더는 경력 5년 이상 표기, 상한 없음), PPT 제안서 능력·포트폴리오 필수.",
            "학력·급여·근무시간·상세 주소는 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-21 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 광고·마케팅",
        "status": "접수중"
    },
    {
        "id": "salefocus",
        "co": "세일포커스",
        "title": "편집디자이너 : 단행본, 정기간행물, mice 등 담당",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50474731",
        "deadline": "2027-01-02(토)",
        "region": "서울 중구 저동2가",
        "addr": "서울 중구 저동2가 (을지로3가역 인근)",
        "access": "을지로3가역 인근",
        "min": 75, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "정규직",
        "empType": "정규직",
        "career": "경력 3년 이상 (본문 2~3년 이상 경력자 위주 표기, 상한 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "단행본·정기간행물·리플렛·MICE 온·오프라인 편집디자인",
            "인쇄 과정 확인과 후가공"
        ],
        "req": [
            "경력 3년 이상 (상한 없음)",
            "Illustrator·InDesign·Photoshop 사용"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 3년 이상"},
            {"k": "Figma 필수", "v": "언급 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 75분 (여유 15분)"}
        ],
        "fit": "단행본·정기간행물·리플렛·MICE 인쇄물을 다루는 편집디자이너 자리다. 출판·인쇄 편집과 후가공·인쇄 감리 경험이 그대로 맞고, 을지로3가역 인근·약 75분이다.",
        "notes": [
            "마감 2027-01-02. 정규직.",
            "경력 3년 이상(본문은 2~3년 이상 경력자 위주 표기), Illustrator·InDesign·Photoshop 사용.",
            "학력·급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-21 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 출판·인쇄",
        "status": "접수중"
    },
    {
        "id": "epmnetwork",
        "co": "이피엠네트워크",
        "title": "[주5일/성남] 노스페이스 광고그래픽 디자이너 경력직 모집",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50511697",
        "deadline": "2027-01-08(금)",
        "region": "경기 성남시 중원구 상대원동",
        "addr": "경기 성남시 중원구 상대원동 (노스페이스 본사)",
        "access": "리포트에 상세 이동 경로 미표기 — 원문 확인",
        "min": 20, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "파견직 1년 (평가 후 연장 가능)",
        "empType": "파견",
        "career": "경력 1년 이상 (상한 없음)",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "주 5일",
        "duties": [
            "매장 제작물(POP·현수막·X배너) 디자인",
            "글로벌 이미지·옥외광고 그래픽 작업"
        ],
        "req": [
            "경력 1년 이상 (상한 없음)",
            "Illustrator·Photoshop 사용",
            "포트폴리오 첨부"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 1년 이상"},
            {"k": "Figma 필수", "v": "언급 없음 — 요구 문구 없음"},
            {"k": "고용형태", "v": "파견직 1년 (평가 후 연장 가능)"},
            {"k": "편도 90분", "v": "통과 · 20분 (여유 70분)"}
        ],
        "fit": "노스페이스 본사 매장 제작물과 글로벌 이미지·옥외광고 그래픽을 다루는 자리다. 상대원동이라 집에서 약 20분으로 가장 가깝다. 다만 파견직 1년이어서 정규직이 아니다.",
        "notes": [
            "마감 2027-01-08. 파견직 1년(평가 후 연장 가능) — 정규직 아님.",
            "경력 1년 이상(상한 없음), Illustrator·Photoshop 사용, 포트폴리오 첨부.",
            "학력·급여·복리후생·상세 주소는 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-21 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 노스페이스 본사(파견)",
        "status": "접수중"
    },
    {
        "id": "unveilworks",
        "co": "언베일웍스",
        "title": "[언베일웍스] 콘텐츠 디자이너 모집",
        "url": "https://zighang.com/recruitment/584c8f70-c433-4dfe-9890-1a283d7f0a46",
        "deadline": "2027-01-02(토)",
        "region": "재택근무 가능",
        "addr": "재택근무 가능 (상세 주소 리포트 미표기 — 원문 확인)",
        "access": "재택근무 가능",
        "min": 0, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "정규직",
        "empType": "정규직",
        "career": "경력무관",
        "edu": "리포트에 학력 조건 미표기 — 원문 참고",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "SNS 콘텐츠·광고 이미지",
            "메뉴판·포스터·배너 등 온·오프라인 디자인",
            "브랜드별 콘텐츠 기획"
        ],
        "req": [
            "경력무관",
            "Photoshop·Illustrator 활용",
            "Premiere Pro·CapCut 간단한 영상 편집 가능"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["직행 공고 원문에서 지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력무관"},
            {"k": "Figma 필수", "v": "언급 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "해당 없음 · 재택근무 (출근 없음)"}
        ],
        "fit": "SNS 콘텐츠·광고 이미지와 메뉴판·포스터·배너 등 온·오프라인 디자인을 다루는 콘텐츠 디자이너 자리다. 재택근무가 가능하고 경력무관이라 부담이 적다. 영상 편집은 간단한 수준(Premiere Pro·CapCut)이면 된다.",
        "notes": [
            "마감 2027-01-02. 정규직, 경력무관.",
            "재택근무 가능 — 재택만 있고 프리랜서 표기가 없어 제외 규칙에 해당하지 않는다.",
            "Photoshop·Illustrator 활용, Premiere Pro·CapCut 간단한 영상 편집 가능.",
            "학력·급여·근무시간·상세 주소는 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-21 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 콘텐츠 디자인",
        "status": "접수중"
    },
    {
        "id": "manpowerkr",
        "co": "맨파워그룹코리아",
        "title": "[선릉역] 글로벌 헬스케어 기업 그래픽 디자이너 채용",
        "url": "https://zighang.com/recruitment/e87d174c-9188-46ed-b185-c748bab3ce3e",
        "deadline": "2026-12-27(일)",
        "region": "서울 강남구 대치동",
        "addr": "서울 강남구 대치동 (선릉역 인근, 재택근무 병행)",
        "access": "선릉역 인근",
        "min": 50, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "계약직",
        "empType": "계약직",
        "career": "경력무관",
        "edu": "학사",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 재택근무 병행",
        "duties": [
            "네이버·쿠팡·올리브영 채널 디자인",
            "상세페이지·프로모션·배너·CRM 비주얼 제작"
        ],
        "req": [
            "경력무관",
            "학사",
            "이커머스·디지털·디자인 실무 경험",
            "Photoshop·Illustrator 활용",
            "영문 이력서 제출"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["직행 공고 원문에서 지원 — 영문 이력서 제출"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력무관"},
            {"k": "Figma 필수", "v": "언급 없음 — 요구 문구 없음"},
            {"k": "고용형태", "v": "계약직 (헤드헌팅 경유)"},
            {"k": "편도 90분", "v": "통과 · 50분 (재택근무 병행)"}
        ],
        "fit": "글로벌 헬스케어 기업의 이커머스·디지털 그래픽 디자이너 자리다. 네이버·쿠팡·올리브영 채널의 상세페이지·프로모션·배너·CRM 비주얼을 다뤄 이커머스 시각화 경험이 맞고, 선릉역 인근·약 50분에 재택 병행이다. 다만 마감이 12-27이고 계약직·영문 이력서 요구다.",
        "notes": [
            "마감 2026-12-27. 계약직, 경력무관·학사.",
            "선릉역 인근·재택근무 병행, 약 50분.",
            "영문 이력서 제출 — 원티드·잡코리아 지원이 아닌 직행 링크다.",
            "급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-21 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 헤드헌팅(맨파워그룹코리아)",
        "status": "접수중"
    },
]

excluded_new = []

instructor_new = [
    {
        "kind": "edu", "status": "접수중", "id": "edu-learningbank", "cat": "기업교육·HRD", "sec": "기업·HRD",
        "co": "(주)러닝뱅크",
        "title": "[(주)러닝뱅크] AX 컨설턴트 (AI 기업교육 기획, 강의) 채용",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50470867",
        "deadline": "2027-01-30(토)",
        "region": "서울 송파구 문정동",
        "addr": "서울 송파구 문정동 (상세 주소 리포트 미표기 — 원문 확인)",
        "access": "리포트에 상세 이동 경로 미표기 — 원문 확인",
        "min": 55, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "정규직 (수습 3개월)",
        "empType": "정규직",
        "career": "경력 1년 이상 (상한 없음)",
        "edu": "학력무관",
        "pay": "연봉 4,000만~8,000만원",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "AI 기업교육 기획·강의",
            "AX 컨설팅"
        ],
        "req": [
            "경력 1년 이상 (상한 없음)",
            "학력무관",
            "기업교육 기획·강의 또는 AI 활용 관련 경력"
        ],
        "prefer": ["리포트에 우대사항 미표기 — 원문 참고"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 1년 이상"},
            {"k": "Figma 필수", "v": "언급 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 55분 (여유 35분)"}
        ],
        "fit": "AI 기업교육 기획과 강의, AX 컨설팅을 함께 하는 자리다. 입찰·제안 기획과 발표 경력을 기업교육으로 옮길 수 있고 정규직(수습 3개월)에 연봉 4,000만~8,000만원을 제시했다. 문정동까지 약 55분이다.",
        "notes": [
            "마감 2027-01-30. 정규직(수습 3개월), 연봉 4,000만~8,000만원 표기.",
            "경력 1년 이상(상한 없음)·학력무관, 기업교육 기획·강의 또는 AI 활용 관련 경력.",
            "학력무관·급여 외 상세 주소·근무시간은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-21 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 기업교육"
    },
    {
        "kind": "edu", "status": "접수중", "id": "edu-hunetlearn", "cat": "기업교육·HRD", "sec": "기업·HRD",
        "co": "휴넷이지런",
        "title": "[휴넷계열사/휴넷이지런] HRD 과정개발 기획 및 교수설계 PM 담당자 영입",
        "url": "https://www.jobkorea.co.kr/Recruit/GI_Read/50549974",
        "deadline": "상시채용",
        "region": "서울 구로구 구로동",
        "addr": "서울 구로구 구로동 (상세 주소 리포트 미표기 — 원문 확인)",
        "access": "리포트에 상세 이동 경로 미표기 — 원문 확인",
        "min": 85, "km": None, "dep": None, "arr": None, "walk": None,
        "route": [],
        "emp": "정규직 (수습 3개월)",
        "empType": "정규직",
        "career": "이러닝 과정개발 기획·PM·교수설계 중 1개 이상 경력 5년 이상 (상한 없음)",
        "edu": "대졸 이상",
        "pay": "리포트에 급여 미표기 — 원문 참고",
        "hours": "리포트에 근무시간 미표기 — 원문 참고",
        "duties": [
            "HRD 과정개발 기획·교수설계",
            "교안·원고 개발",
            "개발사 협업과 프로젝트 PM"
        ],
        "req": [
            "이러닝 과정개발 기획·PM·교수설계 중 1개 이상 경력 5년 이상 (상한 없음)",
            "대졸 이상",
            "제안서 작성 우대"
        ],
        "prefer": ["제안서 작성 우대"],
        "welfare": ["리포트에 복리후생 미표기 — 원문 참고"],
        "submit": ["잡코리아 즉시지원 — 원문 확인"],
        "process": ["리포트에 전형 절차 미표기 — 원문 참고"],
        "checks": [
            {"k": "경력 상한", "v": "없음 — 경력 5년 이상"},
            {"k": "Figma 필수", "v": "언급 없음 — 요구 문구 없음"},
            {"k": "편도 90분", "v": "통과 · 85분 (여유 5분)"}
        ],
        "fit": "휴넷 계열사에서 HRD 과정개발 기획·교수설계와 프로젝트 PM을 맡는 자리다. 제안서 작성 경력이 우대사항에 있고, 과정 기획·교안 개발이 교육 강사 트랙과 맞는다. 다만 구로동까지 약 85분으로 여유가 5분뿐이다.",
        "notes": [
            "상시채용. 정규직(수습 3개월), 대졸 이상.",
            "경력 5년 이상(상한 없음) — 이러닝 과정개발 기획·PM·교수설계 중 1개 이상, 제안서 작성 우대.",
            "구로동까지 약 85분 — 출근 시간대 재확인 권장.",
            "급여·근무시간·복리후생은 리포트에 없어 원문에서 확인해야 한다.",
            "뮤즈 12-21 리포트 확정 건 — 통근시간은 리포트 제시값(지도 재호출 생략)."
        ],
        "size": "미확인",
        "sizeNote": "인원 미확인 · 휴넷 계열사(HRD·이러닝)"
    },
]

instructor_excluded_new = [
    {
        "co": "고려IT직업전문학교",
        "title": "웹디자인·컴퓨터그래픽·영상CG 및 AI 콘텐츠 디자인 강사 채용 (계약직 · 정규직 전환 가능)",
        "region": "경기 수원시 팔달구",
        "deadline": "채용 시 마감 (2026-12-18 등록)",
        "min": 90,
        "empType": "계약직",
        "size": "중소기업",
        "reason": "편도 90분 기준",
        "detail": "수원 팔달구까지 편도 약 90분으로 제외 기준(편도 90분 이상)에 해당해 제외. 계약직·정규직 전환 가능, 경력무관·학력무관, 직업능력개발훈련교사 자격 우대, Figma 필수 아님. 제미나이 12-21 리포트 확정 건(편도 약 90분)."
    },
]

challenge_new = []
challenge_excluded_new = []

# ---- 중복 id 확인 ----
new_ids = [x['id'] for x in recs_new] + [x['id'] for x in instructor_new] + [x['id'] for x in challenge_new]
assert len(new_ids) == len(set(new_ids)), 'duplicate ids in new entries'
assert not (set(new_ids) & existing_ids), set(new_ids) & existing_ids

# ---- 만료 정리 (2026-12-21 기준, 2026-12-20 마감 활성 항목) ----
before = {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')}
expired = {'recs': [], 'instructor': [], 'challenge': []}
for k in ('recs', 'instructor', 'challenge'):
    keep = []
    for r in d[k]:
        dl = r.get('deadline') or ''
        m = re.match(r'(\d{4}-\d{2}-\d{2})', dl)
        if m and m.group(1) < '2026-12-21':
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
        "detail": "2026-12-20 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })
for r in expired['challenge']:
    challenge_excluded_new.append({
        "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
        "deadline": (re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '').group(1) if re.match(r'(\d{4}-\d{2}-\d{2})', r.get('deadline') or '') else r.get('deadline')),
        "min": r.get('min'), "reason": "공고 마감",
        "detail": "2026-12-20 마감. 지원 여부가 확인되지 않은 채 마감돼 추천 목록에서 내리고 마감으로 기록한다."
    })

# ---- 신규 반영 (신규를 맨 앞에) ----
d['recs'] = recs_new + d['recs']
d['excluded'] = excluded_new + d['excluded']
d['instructor'] = instructor_new + d['instructor']
d['instructor_excluded'] = instructor_excluded_new + d['instructor_excluded']
d['challenge'] = challenge_new + d['challenge']
d['challenge_excluded'] = challenge_excluded_new + d['challenge_excluded']

d['as_of'] = "2026-12-21(월) 09:10"
d['edu_as_of'] = "2026-12-21(월) 09:10 확인 · 제미나이·뮤즈 드라이브 리포트 + 사람인·잡코리아·원티드·직행 원문 검증"
d['route_basis'] = ("Google Maps 대중교통, 2026-12-21(월) 07:50~08:15 출발 기준 편도(12-18 이전 반영분 실측) · "
                    "12-19~12-21 신규 반영분은 리포트 제시 추정치. 실시간 값이라 같은 날에도 몇 분 변동됨.")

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
