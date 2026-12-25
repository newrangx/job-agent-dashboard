/* 안정권 기업·추천 공고 렌더링 공용 모듈 — 세 안이 같은 데이터·같은 배지·같은 공유 문구를 쓴다 */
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

  /* ---------- 상세 ---------- */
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
  /* 카드 하단 처리 버튼 — 관심 없음(원클릭 즉시 처리) · 사유 선택(시트) · 공고 마감 */
  function cardActions(r) {
    return '<div class="rc-btns">' +
      '<button type="button" class="rc-btn rc-btn-now" data-skip-now="' + esc(r.id) + '" aria-label="' + esc(r.co) + ' 공고 바로 관심 없음 처리 (사유 없이)">관심 없음</button>' +
      '<button type="button" class="rc-btn rc-btn-reason" data-skip="' + esc(r.id) + '" aria-label="' + esc(r.co) + ' 공고 관심 없음 — 사유 선택">사유 선택</button>' +
      '<button type="button" class="rc-btn" data-closed="' + esc(r.id) + '" aria-label="' + esc(r.co) + ' 공고 마감 처리">공고 마감</button>' +
      '</div>';
  }
  function card(r) {
    var dd = dday(r);
    return '<article class="rec-card" data-rec-card="' + esc(r.id) + '">' +
      '<button type="button" class="rc-open" data-rec="' + esc(r.id) + '">' +
      '<span class="rc-head"><b>' + esc(r.co) + '</b>' + (dd ? '<em class="rc-dday">' + esc(dd) + '</em>' : '') + '</span>' +
      '<span class="rc-title">' + esc(r.title) + '</span>' +
      badges(r) +
      '<span class="rc-foot"><span class="rc-min">' + (r.min === 0 ? '재택' : esc(r.min) + '분') + '</span>' +
      '<span class="rc-place">' + esc(r.region) + ' · ' + esc(shortDate(r.deadline)) + '</span></span>' +
      '</button>' +
      cardActions(r) +
      '</article>';
  }

  function exclList(arr) {
    return (arr || R.excluded || []).map(function (e) {
      return '<li><b>' + esc(e.co) + '</b> <span class="ex-title">' + esc(e.title) + '</span>' +
        (e.empType ? '<span class="ex-emp' + (isContract(e.empType) ? ' is-contract' : '') + '">' + esc(e.empType) + '</span>' : '') +
        '<span class="ex-meta">' + esc(e.region) + ' · ' + esc(e.deadline) + (e.min ? ' · ' + esc(e.min) + '분' : '') + '</span>' +
        '<span class="ex-reason">' + esc(e.reason) + '</span>' +
        '<span class="ex-detail">' + esc(e.detail) + '</span></li>';
    }).join('');
  }

  /* ---------- 안정권 기업 목록 ---------- */
  var SFILTERS = [
    { k: 'all', t: '전체' },
    { k: '접수중', t: '접수중' },
    { k: '진행중', t: '진행중' },
    { k: '채용예정', t: '채용예정' },
    { k: '계약직', t: '계약직' }
  ];
  var sfilter = 'all';
  function pass(r) {
    if (sfilter === 'all') return true;
    if (sfilter === '계약직') return isContract(r.empType);
    return r.status === sfilter;
  }
  /* 마감·관심 없음 처리된 공고는 목록에서 빼고 아래 처리 목록에서만 보여 준다 */
  var hiddenFn = function () { return false; };
  function setHidden(fn) { hiddenFn = typeof fn === 'function' ? fn : hiddenFn; renderStable(); renderSections(); }
  function visibleStable() {
    return (R.stable || []).filter(function (r) { return !hiddenFn(r.id); });
  }
  function stableCard(r) {
    var acts = r.status === '접수중'
      ? '<div class="sc-acts">' +
        '<button type="button" class="sc-act" data-skip-now="' + esc(r.id) + '" aria-label="' + esc(r.co) + ' 공고 바로 관심 없음 처리 (사유 없이)">관심 없음</button>' +
        '<button type="button" class="sc-act" data-skip="' + esc(r.id) + '" aria-label="' + esc(r.co) + ' 공고 관심 없음 — 사유 선택">사유 선택</button>' +
        '<button type="button" class="sc-act" data-closed="' + esc(r.id) + '" aria-label="' + esc(r.co) + ' 공고 마감 처리">공고 마감</button>' +
        '</div>'
      : '';
    return '<article class="stable-card" data-stable="' + esc(r.id) + '" tabindex="0" role="button" aria-label="' + esc(r.co) + ' 상세">' +
      '<div class="sc-top">' + badges(r) + '<span class="sc-dday">' + esc(dday(r) || '') + '</span></div>' +
      '<h3 class="sc-co">' + esc(r.co) + '</h3>' +
      '<p class="sc-title">' + esc(r.title) + '</p>' +
      '<p class="sc-meta"><b>' + esc(r.min) + '분</b> · ' + esc(r.region) + (r.deadline ? ' · ' + esc(dl(r)) : '') + '</p>' +
      '<div class="sc-foot"><span class="sc-stage">' + esc(r.stage || (r.emp || '')) + '</span>' +
      '<button type="button" class="sc-share" data-share="' + esc(r.id) + '">AI 요청</button></div>' +
      acts +
      '</article>';
  }
  function renderStable() {
    var wrap = document.getElementById('stableList');
    var fwrap = document.getElementById('stableFilters');
    if (!wrap || !fwrap) return;
    var items = visibleStable();
    fwrap.innerHTML = SFILTERS.map(function (f) {
      var n = f.k === 'all' ? items.length : items.filter(function (r) {
        return f.k === '계약직' ? isContract(r.empType) : r.status === f.k;
      }).length;
      return '<button type="button" class="stable-chip' + (sfilter === f.k ? ' on' : '') + '" data-sf="' + esc(f.k) + '">' +
        esc(f.t) + '<i>' + n + '</i></button>';
    }).join('');
    var shown = items.filter(pass);
    if (!shown.length) {
      wrap.innerHTML = '<p class="stable-empty">' +
        (sfilter === '채용예정'
          ? '지금 확인된 채용예정 공고는 없습니다. 대기업 정기공채·상시 인재풀이 열리면 여기에 표시합니다.'
          : '조건에 맞는 공고가 없습니다.') + '</p>';
    } else {
      wrap.innerHTML = shown.map(stableCard).join('');
    }
    Array.prototype.forEach.call(fwrap.querySelectorAll('[data-sf]'), function (b) {
      b.addEventListener('click', function () { sfilter = b.getAttribute('data-sf'); renderStable(); });
    });
    Array.prototype.forEach.call(wrap.querySelectorAll('[data-stable]'), function (el) {
      function open() { if (window.openJobDetail) window.openJobDetail(el.getAttribute('data-stable')); }
      el.addEventListener('click', open);
      el.addEventListener('keydown', function (e) {
        if (e.target !== el) return;
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); }
      });
    });
  }

  /* ---------- 교육 강사(A) · 번외 도전(B) 목록 ---------- */
  var SECTIONS = [
    {
      key: 'instructor', grid: 'eduGrid', filters: 'eduFilters', meta: 'eduMeta', excl: 'eduExcl',
      excludedKey: 'instructor_excluded',
      metaSuffix: '건 · 사람인·잡코리아 원문 검증 · 편도 90분 이내',
      empty: '조건에 맞는 교육 강사 공고가 없습니다.',
      chips: [{ k: 'all', t: '전체' }, { k: '기업·HRD', t: '기업·HRD' }, { k: '학원·직업훈련', t: '학원·직업훈련' }, { k: 'AI·PPT', t: 'AI·PPT' }, { k: 'freelance', t: '프리랜서·위촉' }]
    },
    {
      key: 'challenge', grid: 'chalGrid', filters: 'chalFilters', meta: 'chalMeta', excl: 'chalExcl',
      excludedKey: 'challenge_excluded',
      metaSuffix: '건 · 도전 트랙 · 편도 90분 이내 (재택 병행 예외 포함)',
      empty: '조건에 맞는 도전 공고가 없습니다.',
      chips: [{ k: 'all', t: '전체' }, { k: '아트디렉터', t: '아트디렉터' }, { k: '교육·기획', t: '교육·기획' }, { k: 'freelance', t: '프리랜서·위촉' }]
    }
  ];
  var sfilterState = {};
  function spass(r, f) {
    if (!f || f === 'all') return true;
    if (f === 'freelance') return /프리랜서|위촉/.test(r.empType || '');
    return r.sec === f;
  }
  function renderSection(cfg) {
    var wrap = document.getElementById(cfg.grid);
    if (!wrap) return;
    var items = (R[cfg.key] || []).filter(function (r) { return !hiddenFn(r.id); });
    var cur = sfilterState[cfg.key] || 'all';
    var fwrap = document.getElementById(cfg.filters);
    if (fwrap) {
      fwrap.innerHTML = cfg.chips.map(function (f) {
        var n = items.filter(function (r) { return spass(r, f.k); }).length;
        return '<button type="button" class="stable-chip' + (cur === f.k ? ' on' : '') + '" data-sf="' + esc(f.k) + '" data-sec="' + esc(cfg.key) + '">' +
          esc(f.t) + '<i>' + n + '</i></button>';
      }).join('');
      Array.prototype.forEach.call(fwrap.querySelectorAll('[data-sf]'), function (b) {
        b.addEventListener('click', function () { sfilterState[cfg.key] = b.getAttribute('data-sf'); renderSection(cfg); });
      });
    }
    var shown = items.filter(function (r) { return spass(r, cur); });
    wrap.innerHTML = shown.length ? shown.map(card).join('') : '<p class="stable-empty">' + esc(cfg.empty) + '</p>';
    Array.prototype.forEach.call(wrap.querySelectorAll('.rc-open'), function (b) {
      b.addEventListener('click', function () {
        if (window.openJobDetail) window.openJobDetail(b.getAttribute('data-rec'));
      });
    });
    var meta = document.getElementById(cfg.meta);
    if (meta) meta.textContent = items.length + cfg.metaSuffix;
    var ex = document.getElementById(cfg.excl);
    if (ex) ex.innerHTML = exclList(R[cfg.excludedKey] || []);
  }
  function renderSections() { SECTIONS.forEach(renderSection); }

  /* 공유 클릭은 문서 단위로 한 번만 처리 */
  document.addEventListener('click', function (e) {
    var el = e.target.closest ? e.target.closest('[data-share]') : null;
    if (!el) return;
    e.preventDefault(); e.stopPropagation();
    share(find(el.getAttribute('data-share')));
  }, true);

  window.RecUI = {
    data: R, esc: esc, detail: detail, card: card, cardActions: cardActions, exclList: exclList, ul: ul, sec: sec, kv: kv,
    cleanCo: cleanCo, repLinks: repLinks,
    badges: badges, dday: dday, find: find, share: share, shareText: shareText, toast: toast,
    renderStable: renderStable, setHidden: setHidden, visibleStable: visibleStable,
    renderEdu: renderSections, renderSections: renderSections
  };

  function boot() {
    renderStable(); renderSections();
    var rx = document.getElementById('recExcl');
    if (rx) rx.innerHTML = exclList(R.excluded || []);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
