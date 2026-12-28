/* 취업 에이전트 렌더링 공용 모듈 — 2026-12-28 아코디언(접기/펼치기) 리스트형 개편
   - index.html · gemini.html이 같은 데이터(window.REC_DATA)와 같은 배지·같은 공유 문구를 쓴다
   - 활성: 안정권(대기업·중견·강소) · 일반 추천(대기업·중견·강소) · 교육 강사(대기업·중견·강소) — 번외·도전 섹션은 숨김 */
(function () {
  var R = window.REC_DATA || { recs: [], stable: [], excluded: [], instructor: [], instructor_excluded: [], pipeline: {} };

  function esc(v) {
    return String(v == null ? '' : v)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function ul(arr) {
    if (!arr || !arr.length) return '';
    return '<ul>' + arr.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>';
  }
  function sec(title, arr) {
    if (!arr || !arr.length) return '';
    return '<section class="rec-sec"><h4>' + esc(title) + '</h4>' + ul(arr) + '</section>';
  }
  function kv(rows) {
    return '<dl class="rec-kv">' + rows.filter(function (r) { return r[1]; }).map(function (r) {
      return '<div><dt>' + esc(r[0]) + '</dt><dd>' + esc(r[1]) + '</dd></div>';
    }).join('') + '</dl>';
  }
  function move(r) {
    var legs = (r.route || []).map(function (l) { return '<li>' + esc(l) + '</li>'; }).join('');
    var meta = '집에서 편도';
    if (r.km) meta += ' · ' + esc(r.km) + 'km';
    if (r.dep && r.arr) meta += ' · ' + esc(r.dep) + ' 출발 → ' + esc(r.arr) + ' 도착';
    return '<section class="rec-move">' +
      '<div class="move-top"><span class="move-min">' + (r.min === 0 ? '재택' : esc(r.min) + '<i>분</i>') + '</span>' +
      '<span class="move-meta">' + meta + '<br>대중교통 실측, 2026-12-16~12-21 07~08시 출발 기준</span></div>' +
      '<ol class="move-legs">' + legs + '</ol>' +
      '<p class="move-addr">' + esc(r.addr) + '<br><span>' + esc(r.access) + '</span></p>' +
      '<p class="move-note">' + (r.min === 0 ? '출근 없음 — 90분 기준 적용 대상 아님' : '90분 기준 대비 ' + (90 - r.min) + '분 여유') + '</p>' +
      '</section>';
  }
  function checks(r) {
    return '<section class="rec-checks">' + (r.checks || []).map(function (c) {
      var bad = /초과|미달|불가/.test(c.v);
      return '<div class="chk ' + (bad ? 'chk-bad' : 'chk-ok') + '"><span>' + esc(c.k) + '</span><b>' + esc(c.v) + '</b></div>';
    }).join('') + '</section>';
  }

  /* ---------- 배지 ---------- */
  function statusClass(s) {
    return s === '채용예정' ? 'is-upcoming' : s === '진행중' ? 'is-live' : s === '마감' ? 'is-closed' : 'is-open';
  }
  function isContract(t) { return /계약|파견|기간제|위촉/.test(t || ''); }
  function sizeClass(s) {
    var v = String(s || '');
    if (/^대기업/.test(v)) return 'sz-big';
    if (/중견/.test(v)) return 'sz-mid';
    if (/강소/.test(v)) return 'sz-small';
    return 'sz-other';
  }
  function sizeGroup(r) {
    var v = String((r && r.size) || '');
    if (/^대기업/.test(v)) return '대기업';
    if (/중견/.test(v)) return '중견기업';
    if (/강소/.test(v)) return '강소기업';
    return '기타';
  }
  function badges(r) {
    var out = [];
    /* 교육 강사 카드는 분야(cat)를 첫 배지로 쓴다 — 규모보다 강의 분야가 판단 기준이라서 */
    out.push('<span class="jb jb-size">' + esc(r.cat || sizeLabel(r)) + '</span>');
    if (r.empType) out.push('<span class="jb jb-emp' + (isContract(r.empType) ? ' is-contract' : '') + '">' + esc(r.empType) + '</span>');
    if (r.status) out.push('<span class="jb jb-state ' + statusClass(r.status) + '">' + esc(r.status) + '</span>');
    return '<span class="jbadges">' + out.join('') + '</span>';
  }

  /* 기업 규모 옆에 인원수를 붙인다. 데이터에 없으면 '인원 확인 필요'. */
  function people(r) {
    var src = (r.sizeNote || '') + ' ' + (r.extra || []).map(function (e) { return e.v; }).join(' ');
    if (/50명\s*이하/.test(src)) return '50명 이하';
    var m = src.match(/(\d[\d,]*)\s*명/);
    return m ? m[1] + '명' : '';
  }
  function sizeLabel(r) {
    if (!r.size) return '규모 확인 필요';
    var p = people(r);
    return r.size + ' · ' + (p || '인원 확인 필요');
  }

  /* ---------- D-day ---------- */
  function daysLeft(d) {
    var m = String(d || '').match(/(\d{4})-(\d{2})-(\d{2})/);
    if (!m) return null;
    var t = new Date(+m[1], +m[2] - 1, +m[3]);
    var n = new Date(); n.setHours(0, 0, 0, 0);
    return Math.round((t - n) / 86400000);
  }
  function dday(r) {
    if (r.dday) return r.dday;
    var d = daysLeft(r.deadline);
    if (d === null) return '';
    return d > 0 ? 'D-' + d : d === 0 ? 'D-Day' : '마감';
  }

  /* ---------- AI 요청 공유 ---------- */
  var REQUEST = '이 공고 기준으로 내 경력(15년 5개월, PPT/제안서/브랜딩/웹빌더)에 맞춘 지원서·이력서 상단 블록 초안을 작성해 줘.';
  function joinList(a, n) { return (a || []).slice(0, n).join(' / '); }
  function shareText(r) {
    var L = [];
    L.push('[공고 요약]');
    L.push('· 기업: ' + r.co + (r.size ? ' (' + r.size + (r.sizeNote ? ' · ' + r.sizeNote : '') + ')' : ''));
    L.push('· 공고: ' + r.title);
    L.push('· 고용형태: ' + (r.emp || r.empType || '확인 필요'));
    L.push('· 상태: ' + (r.status || '접수중') + (r.deadline ? ' · ' + r.deadline + ' 마감' : ''));
    if (r.stage) L.push('· 진행: ' + r.stage);
    if (r.min === 0) L.push('· 이동: 재택(출근 없음)' + (r.access ? ' · ' + r.access : ''));
    else if (r.min) L.push('· 이동: 집(성남 중원구)에서 대중교통 편도 ' + r.min + '분' + (r.access ? ' · ' + r.access : ''));
    if (r.url) L.push('· 원문: ' + r.url);
    if (r.duties && r.duties.length) L.push('· 담당업무: ' + joinList(r.duties, 5));
    if (r.req && r.req.length) L.push('· 자격요건: ' + joinList(r.req, 5));
    if (r.prefer && r.prefer.length) L.push('· 우대사항: ' + joinList(r.prefer, 3));
    L.push('');
    L.push(REQUEST);
    return L.join('\n');
  }
  function toast(msg) {
    var t = document.getElementById('recToast');
    if (!t) {
      t = document.createElement('div');
      t.id = 'recToast';
      t.style.cssText = 'position:fixed;left:50%;bottom:28px;transform:translateX(-50%);z-index:9999;padding:14px 20px;border-radius:10px;background:#111;color:#fff;font:600 15px/1.45 system-ui,-apple-system,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.35);opacity:0;transition:opacity .18s;max-width:88vw;text-align:center;pointer-events:none';
      document.body.appendChild(t);
    }
    t.textContent = msg; t.style.opacity = '1';
    clearTimeout(t._tm); t._tm = setTimeout(function () { t.style.opacity = '0'; }, 2400);
  }
  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (res, rej) {
      try {
        var ta = document.createElement('textarea');
        ta.value = text; ta.style.position = 'fixed'; ta.style.top = '0'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.focus(); ta.select();
        document.execCommand('copy'); document.body.removeChild(ta); res();
      } catch (e) { rej(e); }
    });
  }
  function share(r) {
    if (!r) return;
    var text = shareText(r);
    var mobile = /Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent);
    if (mobile && navigator.share) {
      navigator.share({ title: r.co + ' · ' + r.title, text: text }).catch(function () {
        copyText(text).then(function () { toast('복사되었습니다. AI에게 붙여넣으세요.'); });
      });
      return;
    }
    copyText(text).then(function () {
      toast('복사되었습니다. AI에게 붙여넣으세요.');
    }).catch(function () {
      toast('복사하지 못했습니다. 다시 눌러 주세요.');
    });
  }

  function find(id) {
    var all = (R.stable || []).concat(R.recs || []).concat(R.instructor || []).concat(R.challenge || []);
    for (var i = 0; i < all.length; i++) if (all[i].id === id) return all[i];
    return null;
  }

  /* ---------- 기업 평판 바로가기 ---------- */
  /* 법인 표기((주)·㈜·주식회사 등)와 괄호 부가설명 ((방산)·(PSI컨설팅)·(AL라이브) 등)을 떼고 순수 회사명으로 검색한다 */
  function cleanCo(co) {
    var raw = String(co == null ? '' : co);
    var s = raw.replace(/\(주\)|㈜|주식회사|\(유\)|유한회사|\(재\)|재단법인|사단법인/g, ' ');
    s = s.replace(/\([^)]*\)/g, ' ').replace(/\s+/g, ' ').trim();
    return s || raw.trim();
  }
  /* 검색 URL 패턴 — 2026-12-16 브라우저로 실제 열림 확인:
     잡플래닛 /search?query= · 블라인드 /kr/search/{검색어} · 사람인 기업정보 /zf_user/search/company?searchword=
     크레딧잡(kreditjob.com)은 2026-12-16 확인 시 도메인이 주차(parked) 상태로 서비스 종료 → 사람인 기업정보로 대체 */
  var REP_SITES = [
    { k: 'jobplanet', t: '잡플래닛', sub: '리뷰·평점', url: function (q) { return 'https://www.jobplanet.co.kr/search?query=' + q; } },
    { k: 'blind', t: '블라인드', sub: '현직자 글', url: function (q) { return 'https://www.teamblind.com/kr/search/' + q; } },
    { k: 'saramin', t: '사람인', sub: '연봉·매출', url: function (q) { return 'https://www.saramin.co.kr/zf_user/search/company?searchword=' + q; } }
  ];
  function repLinks(r) {
    /* 데이터에 reviewName이 있으면 그 이름으로 검색한다(법인명과 브랜드명이 다른 학원 등) */
    var name = (r && r.reviewName) ? String(r.reviewName).trim() : cleanCo(r && r.co);
    if (!name) return '';
    var q = encodeURIComponent(name);
    var btns = REP_SITES.map(function (s) {
      return '<a class="rep-link rep-' + s.k + '" href="' + esc(s.url(q)) + '" target="_blank" rel="noopener"' +
        ' aria-label="' + esc(name) + ' ' + esc(s.t) + ' 새 창에서 열기"><b>' + esc(s.t) + '</b><span>' + esc(s.sub) + '</span></a>';
    }).join('');
    return '<section class="rec-rep">' +
      '<h4>기업 평판 바로가기</h4>' +
      '<div class="rep-links">' + btns + '</div>' +
      '<p class="rep-note">검색어 ‘' + esc(name) + '’ · 새 창으로 열립니다 · 크레딧잡은 서비스 종료(사람인 기업정보로 대체)</p>' +
      '</section>';
  }

  /* ---------- 상세(드로어) ---------- */
  function detail(r) {
    var extras = (r.extra || []).map(function (e) {
      return '<div><dt>' + esc(e.k) + '</dt><dd>' + esc(e.v) + '</dd></div>';
    }).join('');
    return '<div class="rec-detail">' +
      '<p class="rec-crumb">' + esc(dday(r)) + (r.deadline ? ' · ' + esc(dl(r)) : '') + ' · ' + esc(r.region) + '</p>' +
      '<h3 class="rec-title">' + esc(r.title) + '</h3>' +
      '<p class="rec-co">' + esc(r.co) + '</p>' +
      badges(r) +
      '<p class="rec-fit rec-fit-top">' + esc(r.fit) + '</p>' +
      '<div class="rec-share-row"><button type="button" class="rec-share" data-share="' + esc(r.id) + '">AI 요청 공유 · 복사</button></div>' +
      repLinks(r) +
      sec('주요 업무', r.duties) + sec('자격요건', r.req) + sec('우대사항', r.prefer) +
      checks(r) +
      kv([['기업규모', (r.size || '확인 필요') + (r.sizeNote ? ' · ' + r.sizeNote : '')], ['고용형태', r.emp], ['상태', r.status], ['진행', r.stage], ['경력', r.career], ['학력', r.edu], ['급여', r.pay], ['근무시간', r.hours]]) +
      (r.notes && r.notes.length ? '<section class="rec-sec rec-notes"><h4>지원 전 확인</h4>' + ul(r.notes) + '</section>' : '') +
      sec('복리후생·근무환경', r.welfare) + sec('접수방법·제출서류', r.submit) + sec('전형절차', r.process) +
      (extras ? '<dl class="rec-kv rec-extra">' + extras + '</dl>' : '') +
      (r.url ? '<a class="rec-link" href="' + esc(r.url) + '" target="_blank" rel="noopener">원문 공고 열기 →</a>' : '<p class="rec-nolink">원문 링크 없음 — 지원 사이트(한화인 등)에서 확인</p>') +
      '<h4 class="rec-sec rec-sec-title">이동 경로</h4>' + move(r) +
      '</div>';
  }

  function shortDate(d) {
    var m = String(d).match(/\d{4}-(\d{2})-(\d{2})/);
    return m ? m[1] + '-' + m[2] : String(d);
  }
  function dl(r) {
    var t = String(r.deadline || '');
    return /\d{4}-\d{2}-\d{2}/.test(t) ? shortDate(t) + ' 마감' : t;
  }

  function exclList(arr) {
    return (arr || R.excluded || []).map(function (e) {
      return '<li><b>' + esc(e.co) + '</b> <span class="ex-title">' + esc(e.title) + '</span>' +
        (e.empType ? '<span class="ex-emp' + (isContract(e.empType) ? ' is-contract' : '') + '">' + esc(e.empType) + '</span>' : '') +
        '<span class="ex-meta">' + esc(e.region) + ' · ' + esc(e.deadline) + (e.min ? ' · ' + esc(e.min) + '분' : '') + (e.size ? ' · ' + esc(e.size) : '') + '</span>' +
        '<span class="ex-reason">' + esc(e.reason) + '</span>' +
        '<span class="ex-detail">' + esc(e.detail) + '</span></li>';
    }).join('');
  }

  /* =====================================================================
     2026-12-28 아코디언(접기/펼치기) 리스트형
     ===================================================================== */
  var ACC_OPEN = {};   /* id → true (펼침 상태 유지) */
  var QUERY = '';      /* 상단 검색어 */
  var hiddenFn = function () { return false; };
  var FILTERS = {
    stable: { size: 'all', track: 'all' },
    recs: { size: 'all', track: 'all' },
    instructor: { size: 'all', cat: 'all' }
  };
  var SIZE_OPTS = [{ k: 'all', t: '전체' }, { k: '대기업', t: '대기업' }, { k: '중견기업', t: '중견기업' }, { k: '강소기업', t: '강소기업' }];
  var TRACK_OPTS = [{ k: 'all', t: '전체' }, { k: '접수중', t: '접수중' }, { k: '진행중', t: '진행중' }, { k: '채용예정', t: '채용예정' }, { k: '정규직', t: '정규직' }, { k: '계약직', t: '계약직' }, { k: '파견', t: '파견' }];
  var EDU_CAT_OPTS = [{ k: 'all', t: '전체' }, { k: '기업·HRD', t: '기업·HRD' }, { k: '학원·직업훈련', t: '학원·직업훈련' }, { k: 'AI·PPT', t: 'AI·PPT' }, { k: 'freelance', t: '프리랜서·위촉' }];

  var LISTS = [
    {
      key: 'stable', kind: 'std', container: 'stableList', filters: 'stableFilters', meta: 'stableMeta',
      metaSuffix: '건 · 대기업·중견·강소기업', empty: '조건에 맞는 공고가 없습니다.'
    },
    {
      key: 'recs', kind: 'std', container: 'recGrid', filters: 'recFilters', meta: null,
      empty: '조건에 맞는 공고가 없습니다.'
    },
    {
      key: 'instructor', kind: 'edu', container: 'eduGrid', filters: 'eduFilters', meta: 'eduMeta', excl: 'eduExcl',
      excludedKey: 'instructor_excluded', metaSuffix: '건 · 대기업·중견·강소기업 · 편도 90분 이내',
      empty: '조건에 맞는 교육 강사 공고가 없습니다.'
    }
  ];
  var LIST_MAP = {};
  LISTS.forEach(function (c) { LIST_MAP[c.key] = c; });

  function isApplied(id) {
    try {
      var s = JSON.parse(localStorage.getItem('job_agent_rec_state') || '{}');
      return s[id] === 'applied';
    } catch (e) { return false; }
  }

  /* 툴 언급 추출 — 담당업무·자격요건·우대사항에서 */
  function toolNames(r) {
    var hay = (r.duties || []).concat(r.req || []).concat(r.prefer || []).join(' ');
    var map = [
      ['Photoshop', /Photoshop|포토샵/i], ['Illustrator', /Illustrator|일러스트레이터/i], ['InDesign', /InDesign|인디자인/i],
      ['Figma', /Figma/i], ['Adobe XD', /Adobe\s*XD/i], ['Premiere Pro', /Premiere/i],
      ['After Effects', /After\s*Effects|애프터이펙트/i], ['PowerPoint', /PowerPoint|PPT|파워포인트/i],
      ['Lightroom', /Lightroom/i], ['Blender', /Blender/i], ['Cinema 4D', /Cinema\s*4D/i]
    ];
    var out = [];
    map.forEach(function (m) { if (m[1].test(hay)) out.push(m[0]); });
    return out;
  }
  function figmaLine(r) {
    var c = (r.checks || []).filter(function (x) { return /Figma/i.test(x.k || ''); })[0];
    if (c) return c.v;
    var hay = (r.req || []).concat(r.prefer || [], r.duties || []).join(' ');
    if (/Figma/i.test(hay)) return '자격요건에 Figma 언급 있음 — 원문 확인';
    return '공고에 Figma 언급 없음';
  }

  function asec(title, arr) {
    if (!arr || !arr.length) return '';
    return '<section class="acc-sec"><h4>' + esc(title) + '</h4>' + ul(arr) + '</section>';
  }

  function commuteBlock(r) {
    var head;
    if (r.min === 0) head = '재택근무 — 출근 없음';
    else if (r.min != null) head = '편도 ' + r.min + '분' + (r.km ? ' · ' + r.km + 'km' : '');
    else head = '통근 시간 미표기';
    var sub = [];
    if (r.min > 0 && r.min <= 90) sub.push('90분 기준 대비 ' + (90 - r.min) + '분 여유');
    if (r.dep && r.arr) sub.push(r.dep + ' 출발 → ' + r.arr + ' 도착');
    var route = (r.route && r.route.length)
      ? '<ol class="acc-route">' + r.route.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ol>' : '';
    return '<p class="acc-commute"><b>' + esc(head) + '</b>' + (sub.length ? ' · ' + esc(sub.join(' · ')) : '') + '</p>' +
      (r.addr ? '<p class="acc-addr">' + esc(r.addr) + '</p>' : '') +
      (r.access ? '<p class="acc-muted">' + esc(r.access) + '</p>' : '') + route;
  }

  function accBody(r) {
    var fig = figmaLine(r);
    var tools = toolNames(r);
    /* Figma가 필수·요구가 아니면('명시 없음' 등) 툴 칩에서 뺀다 — 자격요건 문장에 'Figma 필수 표기 없음'이 있어도 툴로 세지 않게 */
    if (/없음|아님|우대|명시 없음/.test(fig)) tools = tools.filter(function (t) { return t !== 'Figma'; });
    var payRows = [
      ['고용형태', r.emp || r.empType], ['상태', r.status], ['진행', r.stage],
      ['경력', r.career], ['학력', r.edu], ['급여·처우', r.pay], ['근무시간', r.hours]
    ];
    var kvHtml = '<dl class="acc-kv">' + payRows.filter(function (x) { return x[1]; }).map(function (x) {
      return '<div><dt>' + esc(x[0]) + '</dt><dd>' + esc(x[1]) + '</dd></div>';
    }).join('') + '</dl>';
    if (!r.pay) kvHtml += '<p class="acc-muted">급여 미표기 — 원문 공고에서 확인</p>';

    var parts = [];
    parts.push(asec('핵심 담당업무', r.duties) || '<section class="acc-sec"><h4>핵심 담당업무</h4><p class="acc-muted">공고 요약에 담당업무 미표기 — 원문 확인</p></section>');

    parts.push('<section class="acc-sec"><h4>자격요건 · 우대</h4>' +
      (r.req && r.req.length ? ul(r.req) : '<p class="acc-muted">자격요건 미표기 — 원문 확인</p>') +
      (r.prefer && r.prefer.length ? '<p class="acc-sub">우대사항</p>' + ul(r.prefer) : '') +
      '</section>');

    parts.push('<section class="acc-sec"><h4>툴 · Figma 여부</h4>' +
      '<p class="acc-figma"><b>Figma</b> ' + esc(fig) + '</p>' +
      (tools.length
        ? '<div class="acc-tools">' + tools.map(function (t) { return '<span class="acc-tool">' + esc(t) + '</span>'; }).join('') + '</div>'
        : '<p class="acc-muted">공고에 툴 언급 없음</p>') +
      '</section>');

    parts.push('<section class="acc-sec"><h4>연봉 · 처우</h4>' + kvHtml + '</section>');

    parts.push('<section class="acc-sec"><h4>근무지 · 통근</h4>' +
      (r.region ? '<p class="acc-region">' + esc(r.region) + '</p>' : '') +
      commuteBlock(r) + '</section>');

    parts.push('<section class="acc-sec acc-sec-wide"><h4>추천 이유 · 유의사항</h4>' +
      (r.fit ? '<p class="acc-fit">' + esc(r.fit) + '</p>' : '') +
      (r.notes && r.notes.length ? '<ul class="acc-notes">' + r.notes.map(function (n) { return '<li>' + esc(n) + '</li>'; }).join('') + '</ul>' : '') +
      '</section>');

    return '<div class="acc-grid">' + parts.join('') + '</div>' + accFoot(r);
  }

  function accFoot(r) {
    var canAct = !r.status || r.status === '접수중';
    var link = r.url
      ? '<a class="acc-link" href="' + esc(r.url) + '" target="_blank" rel="noopener">원문 공고 열기 ↗</a>'
      : '<span class="acc-nolink">원문 링크 없음 — 지원 사이트(한화인 등)에서 확인</span>';
    var acts = '<div class="acc-body-acts">' +
      '<button type="button" data-rec-open="' + esc(r.id) + '">상세 보기</button>' +
      (canAct
        ? '<button type="button" data-skip-now="' + esc(r.id) + '">관심 없음</button>' +
          '<button type="button" data-skip="' + esc(r.id) + '">사유 선택</button>' +
          '<button type="button" data-closed="' + esc(r.id) + '">공고 마감</button>'
        : '') +
      '<button type="button" data-share="' + esc(r.id) + '">AI 요청 공유</button>' +
      '</div>';
    return '<div class="acc-body-foot">' + link + acts + '</div>';
  }

  function accBadges(r) {
    var out = '<span class="jb jb-size ' + sizeClass(r.size) + '" title="' + esc(r.sizeNote || '') + '">' + esc(r.size || '규모 미확인') + '</span>';
    if (r.kind === 'edu' && r.cat) out += '<span class="jb jb-cat">' + esc(r.cat) + '</span>';
    if (r.empType) out += '<span class="jb jb-emp' + (isContract(r.empType) ? ' is-contract' : '') + '">' + esc(r.empType) + '</span>';
    if (r.status) out += '<span class="jb jb-state ' + statusClass(r.status) + '">' + esc(r.status) + '</span>';
    return out;
  }

  function rowActs(r) {
    if (r.status && r.status !== '접수중') return '';
    var applied = isApplied(r.id);
    return '<div class="acc-row-acts">' +
      '<button type="button" class="acc-act acc-act-apply' + (applied ? ' on' : '') + '" data-quick-state="applied" data-qid="' + esc(r.id) + '" aria-pressed="' + (applied ? 'true' : 'false') + '">' + (applied ? '✓ 지원완료' : '지원완료') + '</button>' +
      '<button type="button" class="acc-act acc-act-skip" data-skip-now="' + esc(r.id) + '">관심 없음</button>' +
      '<button type="button" class="acc-act acc-act-close" data-closed="' + esc(r.id) + '">마감</button>' +
      '</div>';
  }

  function accItem(r) {
    var id = esc(r.id);
    var open = !!ACC_OPEN[r.id];
    var dd = dday(r);
    var m = String(r.deadline || '').match(/\d{4}-(\d{2})-(\d{2})/);
    var dlTxt = m ? m[1] + '-' + m[2] + ' 마감' : '';
    var facts = '<span class="acc-dday' + (dd === '마감' ? ' is-over' : '') + '">' + esc(dd || (r.deadline || '마감일 미표기')) + '</span>' +
      (dlTxt && dd && /^D-/.test(dd) ? '<span class="acc-deadline">' + esc(dlTxt) + '</span>' : '') +
      '<span class="acc-min">' + (r.min === 0 ? '재택' : (r.min != null ? esc(r.min) + '분' : '통근 미표기')) + '</span>' +
      (r.status && r.status !== '접수중' && r.stage ? '<span class="acc-stage">' + esc(r.stage) + '</span>' : '');
    return '<article class="acc-item' + (open ? ' open' : '') + '" data-acc-item="' + id + '">' +
      '<div class="acc-row">' +
        '<button type="button" class="acc-toggle" data-acc-toggle="' + id + '" aria-expanded="' + (open ? 'true' : 'false') + '" aria-controls="acc-body-' + id + '">' +
          '<span class="acc-badges">' + accBadges(r) + '</span>' +
          '<span class="acc-main"><b class="acc-co">' + esc(r.co) + '</b><span class="acc-title">' + esc(r.title) + '</span></span>' +
          '<span class="acc-facts">' + facts + '</span>' +
          '<span class="acc-caret" aria-hidden="true">▾</span>' +
        '</button>' +
        rowActs(r) +
      '</div>' +
      '<div class="acc-body" id="acc-body-' + id + '"' + (open ? '' : ' hidden') + '>' + accBody(r) + '</div>' +
      '</article>';
  }

  /* ---------- 필터·검색 ---------- */
  function matchTrack(r, k) {
    if (k === '접수중' || k === '진행중' || k === '채용예정') return r.status === k;
    if (k === '정규직') return /정규/.test(r.empType || '');
    if (k === '파견') return /파견/.test(r.empType || '');
    if (k === '계약직') return isContract(r.empType || '');
    return true;
  }
  function matchCat(r, k) {
    if (k === 'freelance') return /프리랜서|위촉/.test(r.empType || '');
    return r.sec === k;
  }
  function matchQuery(r) {
    if (!QUERY) return true;
    var hay = [r.co, r.title, r.region, r.size, (r.duties || []).join(' '), (r.req || []).join(' '), (r.prefer || []).join(' ')].join(' ').toLowerCase();
    return hay.indexOf(QUERY.toLowerCase()) >= 0;
  }
  function passFilter(cfg, r, ignoreDim) {
    var st = FILTERS[cfg.key] || {};
    if (ignoreDim !== 'size' && st.size && st.size !== 'all' && sizeGroup(r) !== st.size) return false;
    if (cfg.kind === 'edu') {
      if (ignoreDim !== 'cat' && st.cat && st.cat !== 'all' && !matchCat(r, st.cat)) return false;
    } else if (ignoreDim !== 'track' && st.track && st.track !== 'all' && !matchTrack(r, st.track)) return false;
    return matchQuery(r);
  }
  function chip(cfg, dim, opt, active, n) {
    return '<button type="button" class="stable-chip' + (active ? ' on' : '') + '" data-acc-f="' + esc(dim) + '" data-acc-key="' + esc(cfg.key) + '" data-acc-val="' + esc(opt.k) + '">' +
      esc(opt.t) + '<i>' + n + '</i></button>';
  }
  function filterBar(cfg, items) {
    var st = FILTERS[cfg.key] || {};
    var html = '<div class="acc-frow" role="group" aria-label="기업 규모 필터"><span class="acc-flabel">규모</span>' +
      SIZE_OPTS.map(function (o) {
        var n = items.filter(function (r) { return passFilter(cfg, r, 'size') && (o.k === 'all' || sizeGroup(r) === o.k); }).length;
        return chip(cfg, 'size', o, (st.size || 'all') === o.k, n);
      }).join('') + '</div>';
    if (cfg.kind === 'edu') {
      html += '<div class="acc-frow" role="group" aria-label="교육 강사 분야 필터"><span class="acc-flabel">분야</span>' +
        EDU_CAT_OPTS.map(function (o) {
          var n = items.filter(function (r) { return passFilter(cfg, r, 'cat') && (o.k === 'all' || matchCat(r, o.k)); }).length;
          return chip(cfg, 'cat', o, (st.cat || 'all') === o.k, n);
        }).join('') + '</div>';
    } else {
      html += '<div class="acc-frow" role="group" aria-label="상태·트랙 필터"><span class="acc-flabel">상태·트랙</span>' +
        TRACK_OPTS.map(function (o) {
          var n = items.filter(function (r) { return passFilter(cfg, r, 'track') && (o.k === 'all' || matchTrack(r, o.k)); }).length;
          return chip(cfg, 'track', o, (st.track || 'all') === o.k, n);
        }).join('') + '</div>';
    }
    return html;
  }

  function renderList(key) {
    var cfg = LIST_MAP[key];
    if (!cfg) return;
    var wrap = document.getElementById(cfg.container);
    if (!wrap) return;
    var items = (R[cfg.key] || []).filter(function (r) { return !hiddenFn(r.id); });
    var fwrap = document.getElementById(cfg.filters);
    if (fwrap) fwrap.innerHTML = filterBar(cfg, items);
    var shown = items.filter(function (r) { return passFilter(cfg, r); });
    wrap.innerHTML = shown.length ? shown.map(accItem).join('') : '<p class="stable-empty">' + esc(cfg.empty) + '</p>';
    if (cfg.meta) {
      var meta = document.getElementById(cfg.meta);
      if (meta) meta.textContent = items.length + cfg.metaSuffix;
    }
    if (cfg.excl) {
      var ex = document.getElementById(cfg.excl);
      if (ex) ex.innerHTML = exclList(R[cfg.excludedKey] || []);
    }
    syncExpandAll();
  }
  function renderStable() { renderList('stable'); }
  function renderRecs() { renderList('recs'); }
  function renderSections() { renderList('instructor'); hideChallenge(); }

  function hideChallenge() {
    /* 번외·도전 섹션은 활성 화면에서 절대 노출하지 않는다(2026-12-28 확정) */
    var secs = document.querySelectorAll('.chal-panel');
    Array.prototype.forEach.call(secs, function (s) { s.hidden = true; });
  }

  /* ---------- 펼치기/접기 ---------- */
  function allAccItems() { return Array.prototype.slice.call(document.querySelectorAll('.acc-item')); }
  function applyOpen(el) {
    var id = el.getAttribute('data-acc-item');
    var open = !!ACC_OPEN[id];
    el.classList.toggle('open', open);
    var b = el.querySelector('.acc-body'); if (b) b.hidden = !open;
    var t = el.querySelector('.acc-toggle'); if (t) t.setAttribute('aria-expanded', open ? 'true' : 'false');
  }
  function syncExpandAll() {
    var btn = document.getElementById('btnExpandAll');
    if (!btn) return;
    var items = allAccItems();
    if (!items.length) { btn.hidden = true; return; }
    btn.hidden = false;
    var allOpen = items.every(function (el) { return !!ACC_OPEN[el.getAttribute('data-acc-item')]; });
    btn.textContent = allOpen ? '모두 접기' : '모두 펼치기';
    btn.setAttribute('aria-pressed', allOpen ? 'true' : 'false');
  }
  function toggleAcc(id) {
    if (ACC_OPEN[id]) delete ACC_OPEN[id]; else ACC_OPEN[id] = true;
    var el = null;
    var items = allAccItems();
    for (var i = 0; i < items.length; i++) if (items[i].getAttribute('data-acc-item') === id) { el = items[i]; break; }
    if (el) applyOpen(el);
    syncExpandAll();
  }
  function toggleAllAcc() {
    var items = allAccItems();
    if (!items.length) return;
    var allOpen = items.every(function (el) { return !!ACC_OPEN[el.getAttribute('data-acc-item')]; });
    items.forEach(function (el) {
      var id = el.getAttribute('data-acc-item');
      if (allOpen) delete ACC_OPEN[id]; else ACC_OPEN[id] = true;
      applyOpen(el);
    });
    syncExpandAll();
  }

  function setHidden(fn) {
    hiddenFn = typeof fn === 'function' ? fn : hiddenFn;
    renderList('stable'); renderList('recs'); renderList('instructor');
  }

  /* 문서 단위 클릭 위임 — 펼치기·필터·상세 보기·모두 펼치기 */
  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    var fb = t.closest('[data-acc-f]');
    if (fb) {
      e.preventDefault();
      var k = fb.getAttribute('data-acc-key');
      var dim = fb.getAttribute('data-acc-f');
      if (FILTERS[k]) { FILTERS[k][dim] = fb.getAttribute('data-acc-val'); renderList(k); }
      return;
    }
    var tg = t.closest('[data-acc-toggle]');
    if (tg) { e.preventDefault(); toggleAcc(tg.getAttribute('data-acc-toggle')); return; }
    var ro = t.closest('[data-rec-open]');
    if (ro) { e.preventDefault(); e.stopPropagation(); if (window.openJobDetail) window.openJobDetail(ro.getAttribute('data-rec-open')); return; }
    if (t.closest('#btnExpandAll')) { e.preventDefault(); toggleAllAcc(); return; }
  });

  /* 공유 클릭은 문서 단위로 한 번만 처리 */
  document.addEventListener('click', function (e) {
    var el = e.target.closest ? e.target.closest('[data-share]') : null;
    if (!el) return;
    e.preventDefault(); e.stopPropagation();
    share(find(el.getAttribute('data-share')));
  }, true);

  window.RecUI = {
    data: R, esc: esc, detail: detail, exclList: exclList, ul: ul, sec: sec, kv: kv,
    cleanCo: cleanCo, repLinks: repLinks,
    badges: badges, dday: dday, find: find, share: share, shareText: shareText, toast: toast,
    renderStable: renderStable, renderRecs: renderRecs, setHidden: setHidden, visibleStable: visibleStable,
    renderEdu: renderSections, renderSections: renderSections
  };
  function visibleStable() { return (R.stable || []).filter(function (r) { return !hiddenFn(r.id); }); }

  function boot() {
    renderStable(); renderRecs(); renderSections();
    var rx = document.getElementById('recExcl');
    if (rx) rx.innerHTML = exclList(R.excluded || []);
    var inp = document.getElementById('accSearch');
    if (inp) inp.addEventListener('input', function () {
      QUERY = inp.value.trim();
      renderList('stable'); renderList('recs'); renderList('instructor');
    });
    hideChallenge();
    syncExpandAll();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
