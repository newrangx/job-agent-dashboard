# -*- coding: utf-8 -*-
"""2026-12-28 확정 지시 반영:
  1) 대기업·중견기업·강소기업(대기업 계열 포함)만 활성 유지, 나머지는 excluded / instructor_excluded로 이동
  2) 번외·도전(challenge) 전체를 challenge_excluded로 이동하고 challenge = []
  3) as_of 갱신 + data/recs.json ↔ index.html · gemini.html 인라인 REC_DATA 동기화
"""
import io, json, re
from datetime import datetime

P = 'data/recs.json'
KEEP = {'대기업', '대기업 계열', '중견기업', '강소기업'}
REASON = '대기업·중견·강소기업 외 제외(2026-12-28 확정)'
REASON_CHAL = '번외·도전 섹션 제외(2026-12-28 확정)'

with io.open(P, encoding='utf-8') as f:
    d = json.load(f)

before = {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')}


def to_excluded(r, reason, detail):
    return {
        "co": r.get('co'), "title": r.get('title'), "region": r.get('region'),
        "deadline": r.get('deadline'), "min": r.get('min'), "empType": r.get('empType'),
        "size": r.get('size'), "reason": reason, "detail": detail,
    }


def move_out(key, out_key, reason, detail_fn, keep_pred):
    kept, moved = [], []
    for r in d[key]:
        if keep_pred(r):
            kept.append(r)
        else:
            moved.append(to_excluded(r, reason, detail_fn(r)))
    d[key] = kept
    d[out_key] = moved + d[out_key]
    return moved


# 1) recs — 기업 규모가 대기업/중견기업/강소기업(대기업 계열)으로 명확히 표기된 건만 유지
def rec_detail(r):
    sz = r.get('size') or '미확인'
    note = r.get('sizeNote') or ''
    if sz in ('중소기업',):
        return f"중소기업({note or '규모 표기'}) — 대기업·중견·강소기업만 추천(2026-12-28 확정)에 따라 제외."
    return f"기업 규모 {sz}{(' · ' + note) if note else ''} — 대기업·중견·강소기업만 추천(2026-12-28 확정)에 따라 제외."


recs_moved = move_out('recs', 'excluded', REASON, rec_detail, lambda r: r.get('size') in KEEP)

# 2) instructor — 대기업·중견·강소기업만 유지
def edu_detail(r):
    sz = r.get('size') or '미확인'
    note = r.get('sizeNote') or ''
    return f"기업 규모 {sz}{(' · ' + note) if note else ''} — 대기업·중견·강소기업만 유지(2026-12-28 확정)에 따라 제외."


edu_moved = move_out('instructor', 'instructor_excluded', REASON, edu_detail, lambda r: r.get('size') in KEEP)

# 3) challenge — 섹션 자체 제거, 전체 보관 이동
def chal_detail(r):
    sz = r.get('size') or '미확인'
    return f"번외·도전해 볼 만한 공고 섹션 제거(2026-12-28 확정) — 활성 목록에서 내리고 보관(규모 {sz})."


chal_moved = move_out('challenge', 'challenge_excluded', REASON_CHAL, chal_detail, lambda r: False)
assert d['challenge'] == []

now = datetime.now()
wd = ['월', '화', '수', '목', '금', '토', '일'][now.weekday()]
stamp = f"{now.strftime('%Y-%m-%d')}({wd}) {now.strftime('%H:%M')}"
d['as_of'] = stamp
d['edu_as_of'] = f"{stamp} 확인 · 대기업·중견·강소기업만 유지(2026-12-28 확정) · 번외·도전 섹션 제외"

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

print('stamp:', stamp)
print('before:', before)
print('after :', {k: len(d[k]) for k in ('recs', 'stable', 'instructor', 'challenge', 'excluded', 'instructor_excluded', 'challenge_excluded')})
print('\n[recs 유지]', [(r['id'], r['co'], r.get('size')) for r in d['recs']])
print('[recs → excluded]', len(recs_moved), [(r['co'], r.get('size')) for r in recs_moved])
print('\n[stable 유지]', len(d['stable']), [(r['id'], r['co'], r.get('size'), r.get('status')) for r in d['stable']])
print('\n[instructor 유지]', [(r['id'], r['co'], r.get('size')) for r in d['instructor']])
print('[instructor → instructor_excluded]', len(edu_moved), [(r['co'], r.get('size')) for r in edu_moved])
print('\n[challenge → challenge_excluded]', len(chal_moved), [r['co'] for r in chal_moved])
