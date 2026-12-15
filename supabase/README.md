# job_feedback — 마감·스킵 기록 (대시보드 ↔ 공고 수집 연동)

대시보드에서 `공고 마감` 또는 `스킵(사유 선택)`을 누르면 이 테이블에 한 행이 남고, 공고 수집·검증 작업은 이 테이블을 먼저 읽어 **이미 처리한 공고는 다시 추천하지 않는다.**

## 1. 최초 1회 설정

1. Supabase(프로젝트 `ecwrolumnuajrkqmzeds`) → SQL Editor
2. [`job_feedback.sql`](job_feedback.sql) 전체 내용을 붙여 넣고 RUN
3. 대시보드 새로고침 → '마감·스킵 처리' 목록 오른쪽이 `Supabase 동기화됨`이면 연결 완료
   (`서버 미연결 — 이 기기에만 저장`이면 테이블이 아직 없거나 RLS 정책이 없는 상태)

## 2. 접속 정보 (대시보드에 이미 들어 있음)

- URL: `https://ecwrolumnuajrkqmzeds.supabase.co`
- anon(publishable) key: `sb_publishable_GWhczqZ14Jir3UytthydNg_9BBUNhCD`
- 테이블: `public.job_feedback`

## 3. 조회 방법 (공고 수집·검증 작업에서 사용)

제외 대상 id만 필요할 때:

```bash
curl -s "https://ecwrolumnuajrkqmzeds.supabase.co/rest/v1/job_feedback?select=job_id,co,title,action,reason,created_at&order=created_at.desc&limit=500" \
  -H "apikey: sb_publishable_GWhczqZ14Jir3UytthydNg_9BBUNhCD"
```

- 응답은 JSON 배열. `action`은 `closed`(공고 마감) 또는 `skip`(사유 있는 스킵).
- 수집 결과에서 `job_id`가 같은 공고는 추천 목록에 넣지 않는다.
- `co`+`title`로도 대조할 수 있다(사람인·잡코리아 재게시로 id가 바뀐 경우).

SQL로 볼 때:

```sql
-- 처리한 공고 전체
select job_id, co, title, action, reason, note, created_at
from public.job_feedback order by created_at desc;

-- 스킵 사유 누적 (제외 기준 판단용)
select reason, count(*) as n
from public.job_feedback where action = 'skip'
group by reason order by n desc;

-- 최근 30일 마감 처리
select co, title, created_at from public.job_feedback
where action = 'closed' and created_at > now() - interval '30 days'
order by created_at desc;
```

## 4. 쓰기 규격 (대시보드가 보내는 형태)

```json
{ "job_id": "dot", "co": "도트그래픽(주)", "title": "기업 제안서 디자이너 (경력직, 정규직)",
  "action": "skip", "reason": "출퇴근/위치", "note": null, "created_at": "2026-12-15T13:20:00.000Z" }
```

- upsert: `POST /rest/v1/job_feedback?on_conflict=job_id` + `Prefer: resolution=merge-duplicates`
- 되돌리기: `DELETE /rest/v1/job_feedback?job_id=eq.<job_id>`

## 5. 수집 작업에서 쓸 제외 규칙

1. `job_feedback` 전체를 읽어 `job_id`·`co` 목록을 만든다.
2. 새로 찾은 공고 중 그 목록에 있는 것은 추천하지 않는다.
3. `reason` 분포에서 같은 사유가 3건 이상이면 그 기준을 `memory/topics/career-and-job-search/TOPIC.md` 제외 규칙으로 올릴지 검토해 보고한다
   (예: `계약직/프리랜서` 3건 → 계약직 공고는 추천 목록에서 빼고 참고 목록으로만).
4. 스킵 사유는 사용자가 직접 고른 판단이므로, 같은 조건의 공고를 다시 추천하지 않는다.
