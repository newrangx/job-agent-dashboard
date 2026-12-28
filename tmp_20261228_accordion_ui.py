# -*- coding: utf-8 -*-
"""index.html · gemini.html 아코디언 개편 UI 패치(마크업·CSS·캐시 버전)."""
import io

CSS = r"""
  /* ===== 2026-12-28 아코디언(접기/펼치기) 리스트형 개편 ===== */
  .acc-toolbar{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
  .acc-search{flex:1 1 240px;max-width:420px;min-height:44px;padding:0 14px;border-radius:8px;border:1px solid var(--border-color);background:var(--bg-surface);color:var(--text-primary);font-size:15px}
  .acc-search::placeholder{color:var(--text-muted)}
  .acc-expand-btn{flex:0 0 auto;min-height:44px;padding:0 14px;border-radius:8px;background:var(--bg-surface);color:var(--text-secondary);font-size:14px;font-weight:750;white-space:nowrap}
  .acc-expand-btn:hover{border-color:var(--accent);color:var(--accent-text)}
  .stable-filters.acc-filters{display:flex;flex-direction:column;align-items:stretch;gap:6px;padding:0 22px 12px}
  .acc-frow{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
  .acc-flabel{flex:0 0 auto;width:64px;font-size:12.5px;font-weight:800;color:var(--text-muted);letter-spacing:-.01em}
  .acc-frow .stable-chip{min-height:38px;padding:0 12px;font-size:13.5px}
  .acc-list{display:block;padding:0 22px}
  .acc-item{border-top:1px solid var(--border-color)}
  .acc-item:last-child{border-bottom:1px solid var(--border-color)}
  .acc-item.open{background:var(--bg-hover)}
  .acc-row{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:6px 14px;padding:8px 0}
  .acc-toggle{display:flex;align-items:center;gap:12px;width:100%;min-height:52px;padding:6px 8px;border:0;border-radius:8px;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer}
  .acc-toggle:hover{background:var(--bg-subtle);border-color:transparent}
  .acc-badges{flex:0 0 auto;display:flex;flex-wrap:wrap;gap:4px;max-width:160px;align-items:center}
  .acc-badges .jb{font-size:12px;padding:3px 7px}
  .jb-size.sz-big{color:#1D4ED8;background:#EFF4FF;border-color:#BFDBFE}
  .jb-size.sz-mid{color:#0F766E;background:#F0FDFA;border-color:#99F6E4}
  .jb-size.sz-small{color:#6D28D9;background:#F5F3FF;border-color:#DDD6FE}
  .jb-size.sz-other{color:var(--text-secondary);background:var(--bg-subtle);border-color:var(--border-color)}
  .jb-cat{color:var(--accent-text);background:var(--accent-bg);border-color:var(--accent)}
  [data-theme="dark"] .jb-size.sz-big{color:#93C5FD;background:#1E293B;border-color:#1D4ED8}
  [data-theme="dark"] .jb-size.sz-mid{color:#5EEAD4;background:#0F2E2B;border-color:#115E59}
  [data-theme="dark"] .jb-size.sz-small{color:#C4B5FD;background:#2A2140;border-color:#6D28D9}
  .acc-main{flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:1px}
  .acc-co{font-size:16px;font-weight:800;line-height:1.3;color:var(--text-primary);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .acc-title{font-size:14px;line-height:1.4;color:var(--text-secondary);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .acc-facts{flex:0 0 auto;display:flex;align-items:center;gap:10px;font-size:13.5px;white-space:nowrap;color:var(--text-muted)}
  .acc-dday{font-weight:800;color:var(--warn)}
  .acc-dday.is-over{color:var(--closed)}
  .acc-deadline{color:var(--text-muted);font-size:12.5px}
  .acc-min{font-weight:800;color:var(--accent-text);font-variant-numeric:tabular-nums}
  .acc-stage{font-size:12.5px;font-weight:700;color:var(--accent-text);background:var(--accent-bg);border-radius:6px;padding:2px 7px;overflow:hidden;text-overflow:ellipsis;max-width:220px}
  .acc-caret{flex:0 0 18px;text-align:center;font-size:13px;color:var(--text-muted);transition:transform .16s ease}
  .acc-item.open .acc-caret{transform:rotate(180deg)}
  .acc-row-acts{display:flex;align-items:center;gap:6px}
  .acc-act{min-height:40px;padding:0 10px;border-radius:8px;border:1px solid var(--border-color);background:var(--bg-surface);color:var(--text-secondary);font-size:13px;font-weight:750;white-space:nowrap;cursor:pointer}
  .acc-act:hover{background:var(--bg-subtle);border-color:var(--border-strong)}
  .acc-act-apply.on{background:var(--success-bg);border-color:var(--success);color:var(--success)}
  .acc-act-skip:hover{border-color:var(--warn);color:var(--warn)}
  .acc-act-close:hover{border-color:var(--closed);color:var(--text-primary)}
  .acc-body{border-top:1px solid var(--border-color);padding:14px 8px 18px;animation:foldIn 160ms cubic-bezier(.2,0,0,1)}
  .acc-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 28px}
  .acc-sec{padding:0 0 14px;min-width:0}
  .acc-sec-wide{grid-column:1 / -1}
  .acc-sec h4{font-size:12.5px;font-weight:800;letter-spacing:.01em;color:var(--accent-text);margin-bottom:5px}
  .acc-sec ul{padding-left:17px;margin:0}
  .acc-sec li{font-size:14px;line-height:1.55;margin:2px 0}
  .acc-sec p{font-size:14px;line-height:1.55}
  .acc-sub{margin-top:6px;font-size:12.5px;font-weight:800;color:var(--text-muted)}
  .acc-muted{color:var(--text-muted);font-size:13px !important}
  .acc-kv{margin:0}
  .acc-kv div{display:flex;justify-content:space-between;gap:14px;padding:5px 0;border-bottom:1px solid var(--border-color);font-size:13.5px}
  .acc-kv dt{flex:0 0 auto;color:var(--text-muted)}
  .acc-kv dd{margin:0;font-weight:650;text-align:right}
  .acc-figma b{display:inline-block;margin-right:4px;color:var(--text-secondary)}
  .acc-tools{display:flex;flex-wrap:wrap;gap:5px;margin-top:7px}
  .acc-tool{font-size:12px;font-weight:750;padding:2px 8px;border-radius:999px;background:var(--bg-subtle);color:var(--text-secondary)}
  .acc-region{font-weight:700}
  .acc-commute b{color:var(--accent-text);font-weight:800}
  .acc-addr{margin-top:3px;font-weight:600;word-break:keep-all}
  .acc-route{margin:6px 0 0;padding-left:18px}
  .acc-route li{font-size:13px;line-height:1.5;color:var(--text-secondary)}
  .acc-fit{font-weight:600}
  .acc-notes{margin-top:4px;color:var(--text-secondary)}
  .acc-body-foot{display:flex;flex-wrap:wrap;align-items:center;gap:8px;padding-top:12px;border-top:1px solid var(--border-color)}
  .acc-link{display:inline-flex;align-items:center;gap:4px;min-height:44px;padding:0 16px;border-radius:8px;background:var(--accent);color:#fff;font-size:14px;font-weight:800;text-decoration:none;white-space:nowrap}
  [data-theme="dark"] .acc-link{color:#0F172A}
  .acc-link:hover{opacity:.92}
  .acc-nolink{font-size:13px;color:var(--text-muted)}
  .acc-body-acts{display:flex;flex-wrap:wrap;gap:6px;margin-left:auto}
  .acc-body-acts button{min-height:44px;padding:0 12px;border-radius:8px;font-size:13px;font-weight:750;white-space:nowrap}
  .acc-body-acts [data-skip-now]:hover,.acc-body-acts [data-skip]:hover{border-color:var(--warn);color:var(--warn)}
  .acc-body-acts [data-closed]:hover{border-color:var(--closed);color:var(--text-primary)}
  @media (max-width:1100px){.acc-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:1024px){
    .acc-list{padding:0}
    .stable-filters.acc-filters{padding:0 0 12px}
  }
  @media (max-width:760px){
    .stable-filters.acc-filters{flex-wrap:wrap;overflow:visible;margin:0;padding:0 0 12px}
    .acc-row{grid-template-columns:minmax(0,1fr);padding:10px 0}
    .acc-toggle{flex-wrap:wrap;gap:4px 8px;padding:2px 0;min-height:0}
    .acc-badges{order:1;max-width:none}
    .acc-caret{order:2;margin-left:auto}
    .acc-main{order:3;flex-basis:100%}
    .acc-co{white-space:normal}
    .acc-title{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
    .acc-facts{order:4;flex-basis:100%;flex-wrap:wrap;white-space:normal;gap:4px 10px}
    .acc-stage{max-width:100%}
    .acc-row-acts{flex-wrap:wrap}
    .acc-act{flex:1 1 0}
    .acc-body{padding:12px 0 16px}
    .acc-grid{grid-template-columns:minmax(0,1fr)}
    .acc-body-acts{margin-left:0;width:100%}
    .acc-body-acts button{flex:1 1 auto}
    .acc-body-foot .acc-link{flex:1 1 100%;justify-content:center}
    .acc-flabel{width:100%}
    .acc-frow{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin:0 -16px;padding:0 16px}
    .acc-frow::-webkit-scrollbar{display:none}
    .acc-frow .stable-chip{flex:0 0 auto}
  }
"""

TOOLBAR = """  </header>

  <div class="acc-toolbar">
    <input type="search" id="accSearch" class="acc-search" placeholder="회사명·공고명·담당업무 검색" aria-label="공고 검색">
    <button type="button" id="btnExpandAll" class="acc-expand-btn" aria-pressed="false">모두 펼치기</button>
  </div>"""

STABLE_HINT_OLD = '<p class="panel-hint">대기업·중견기업·강소기업·대형 법무법인만 따로 모았습니다. 고용형태(정규직·계약직)와 상태(접수중·진행중·채용예정)를 배지로 구분합니다.</p>'
STABLE_HINT_NEW = '<p class="panel-hint">대기업·중견·강소기업만 모읍니다(2026-12-28 확정 · 이미 지원한 대형 법무법인 1건은 진행상황으로 유지). 각 줄을 누르면 메인 화면에서 상세가 펼쳐지고, 「원문 공고 열기 ↗」로 공고로 이동합니다.</p>'

EDU_HINT_OLD = '<p class="panel-hint">기업 사내교육·HRD, 교육 콘텐츠 제작+강의, AI·PPT 교육·특강을 앞세우고 학원·직업훈련 강의를 함께 넣었습니다. 원문에서 경력 상한·자격요건·근무형태·급여·마감일을 확인하고, 집에서 대중교통 편도 90분 이내인 공고만 담았습니다.</p>'
EDU_HINT_NEW = '<p class="panel-hint">기업 사내교육·HRD·교육 콘텐츠 강의 중 대기업·중견·강소기업만 모읍니다(2026-12-28 확정). 집에서 대중교통 편도 90분 이내 공고만 담았고, 줄을 누르면 상세가 펼쳐집니다.</p>'

for page in ('index.html', 'gemini.html'):
    s = io.open(page, encoding='utf-8').read()
    o = s

    # 1) title
    if page == 'index.html':
        s = s.replace('<title>취업 에이전트 | 공고 77건 · 2026-12-26 기준</title>',
                      '<title>취업 에이전트 | 공고 15건 · 2026-12-28(월) 21:46</title>')
    else:
        s = s.replace('<title>취업 에이전트 대시보드 | 2026-12-26</title>',
                      '<title>취업 에이전트 대시보드 | 2026-12-28</title>')

    # 2) headMeta static
    s = s.replace('<div class="meta" id="headMeta">기준일 2026-12-26 · 안정권 14 · 추천 41 · 교육 강사 10 · 번외·도전 12</div>',
                  '<div class="meta" id="headMeta">기준일 2026-12-28 · 안정권 12 · 추천 1 · 교육 강사 2</div>')
    s = s.replace('<div class="meta" id="headMeta">기준일 2026-12-26</div>',
                  '<div class="meta" id="headMeta">기준일 2026-12-28 · 안정권 12 · 추천 1 · 교육 강사 2</div>')

    # 3) toolbar
    assert s.count('  </header>\n') >= 1
    s = s.replace('  </header>\n', TOOLBAR + '\n', 1)

    # 4) stable hint + list
    assert STABLE_HINT_OLD in s, page + ' stable hint'
    s = s.replace(STABLE_HINT_OLD, STABLE_HINT_NEW)
    s = s.replace('<div class="stable-grid" id="stableList"></div>', '<div class="acc-list" id="stableList"></div>')
    s = s.replace('<div class="stable-filters" id="stableFilters" role="group" aria-label="안정권 기업 필터"></div>',
                  '<div class="stable-filters acc-filters" id="stableFilters" role="group" aria-label="안정권 기업 필터"></div>')

    # 5) rec panel — 필터 바 추가 + 아코디언 컨테이너
    s = s.replace('<div class="rec-grid" id="recGrid"></div>',
                  '<div class="stable-filters acc-filters" id="recFilters" role="group" aria-label="일반 추천 공고 필터"></div>\n    <div class="acc-list" id="recGrid"></div>')

    # 6) edu
    assert EDU_HINT_OLD in s, page + ' edu hint'
    s = s.replace(EDU_HINT_OLD, EDU_HINT_NEW)
    s = s.replace('<div class="stable-filters" id="eduFilters" role="group" aria-label="교육 강사 필터"></div>',
                  '<div class="stable-filters acc-filters" id="eduFilters" role="group" aria-label="교육 강사 필터"></div>')
    s = s.replace('<div class="rec-grid" id="eduGrid"></div>', '<div class="acc-list" id="eduGrid"></div>')

    # 7) challenge section hidden
    s = s.replace('<section class="panel chal-panel" aria-label="번외 도전 공고">',
                  '<section class="panel chal-panel" aria-label="번외 도전 공고" hidden>')

    # 8) 제외 목록 summary
    s = s.replace('<summary>제외 목록 — 90분 초과·전공/경력 요건 미달·프리랜서</summary>',
                  '<summary>제외 목록 — 기업 규모(대기업·중견·강소 외)·90분 초과·전공/경력 요건 미달·프리랜서</summary>')
    s = s.replace('<summary>제외 목록 — 경력 상한·전공·편도 90분 초과·프리랜서</summary>',
                  '<summary>제외 목록 — 기업 규모(대기업·중견·강소 외)·경력 상한·전공·편도 90분 초과·프리랜서</summary>')

    # 9) cache buster
    s = s.replace('data/rec-module.js?v=2026-12-25a', 'data/rec-module.js?v=2026-12-28a')
    s = s.replace('data/app.js?v=2026-12-25a', 'data/app.js?v=2026-12-28a')

    # 10) CSS append
    assert s.count('</style>') == 1
    s = s.replace('</style>', CSS + '</style>', 1)

    assert s != o
    io.open(page, 'w', encoding='utf-8').write(s)
    print(page, 'patched', len(s))
