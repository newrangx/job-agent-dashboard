/* 취업 대시보드 페이지 로직 — 테마 · 마감/관심 없음 피드백(사유 선택) · 상세 드로어
   index.html과 gemini.html이 이 파일 하나를 함께 쓴다. 데이터 렌더링은 data/rec-module.js. */
(function () {
  'use strict';

  /* ================= 테마 ================= */
  var THEME_KEY = 'job_agent_theme';
  function applyTheme(t) {
    document.documentElement.setAttribute('data-theme', t);
    var b = document.getElementById('btnTheme');
    if (b) {
      b.textContent = t === 'dark' ? '라이트 모드' : '다크 모드';
      b.setAttribute('aria-label', t === 'dark' ? '라이트 모드로 전환' : '다크 모드로 전환');
    }
    try { localStorage.setItem(THEME_KEY, t); } catch (e) {}
  }
  var theme = 'light';
  try { theme = localStorage.getItem(THEME_KEY) || 'light'; } catch (e) {}
  applyTheme(theme);
  var themeBtn = document.getElementById('btnTheme');
  if (themeBtn) themeBtn.addEventListener('click', function () {
    applyTheme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
  });

  function esc(v) { return window.RecUI ? window.RecUI.esc(v) : String(v == null ? '' : v); }
  function toast(msg) { if (window.RecUI) window.RecUI.toast(msg); }

  /* ================= 지원 상태(지원 검토/지원함) ================= */
  var REC_KEY = 'job_agent_rec_state';
  function recState() { try { return JSON.parse(localStorage.getItem(REC_KEY) || '{}'); } catch (e) { return {}; } }
  function setRecState(id, v) {
    var s = recState();
    if (s[id] === v) delete s[id]; else s[id] = v;
    try { localStorage.setItem(REC_KEY, JSON.stringify(s)); } catch (e) {}
  }

  /* ================= 마감·관심 없음 피드백 저장소 ================= */
  var FB_KEY = 'job_agent_feedback_v1';       // 이 기기 저장(localStorage)
  var OLD_SKIP_KEY = 'job_agent_skipped_v1';  // 예전 처리 목록(문자열 배열) — 1회 이관
  var SB_URL = 'https://ecwrolumnuajrkqmzeds.supabase.co';
  var SB_KEY = 'sb_publishable_GWhczqZ14Jir3UytthydNg_9BBUNhCD';
  var SB_TABLE = 'job_feedback';
  /* 사유 선택지 — 구직 제외 기준(경력 상한·자격요건·거리)과 맞춘다 */
  var REASONS = ['직무 불일치', '경력 상한', '연봉/처우 부족', '계약직/프리랜서', '회사 규모/업종', '출퇴근/위치', '자격요건(Figma·전공)', '기타'];

  var fb = [];              // [{ job_id, co, title, action:'skip'|'closed', reason, note, created_at }]
  var fbSync = 'idle';      // idle | synced | local

  function fbRead() {
    var arr = [];
    try { arr = JSON.parse(localStorage.getItem(FB_KEY) || '[]'); } catch (e) { arr = []; }
    if (!Array.isArray(arr)) arr = [];
    arr = arr.filter(function (x) { return x && x.job_id; });
    var old = [];
    try { old = JSON.parse(localStorage.getItem(OLD_SKIP_KEY) || '[]'); } catch (e) { old = []; }
    if (Array.isArray(old) && old.length) {
      old.forEach(function (id) {
        if (fbIndexOfIn(arr, id) < 0) {
          var r = window.RecUI ? window.RecUI.find(id) : null;
          arr.push({
            job_id: id, co: r ? r.co : '', title: r ? r.title : '', action: 'skip',
            reason: '기타', note: '이전 처리 — 사유 미기록', created_at: new Date().toISOString()
          });
        }
      });
      try { localStorage.removeItem(OLD_SKIP_KEY); } catch (e) {}
    }
    return arr;
  }
  function fbIndexOfIn(arr, id) { for (var i = 0; i < arr.length; i++) if (arr[i].job_id === id) return i; return -1; }
  function fbWrite() { try { localStorage.setItem(FB_KEY, JSON.stringify(fb)); } catch (e) {} }
  function fbIndexOf(id) { return fbIndexOfIn(fb, id); }
  function fbHas(id) { return fbIndexOf(id) >= 0; }
  function fbGet(id) { var i = fbIndexOf(id); return i >= 0 ? fb[i] : null; }

  function fbUpsert(entry) {
    var i = fbIndexOf(entry.job_id);
    if (i >= 0) fb[i] = entry; else fb.unshift(entry);
    fbWrite(); renderAll();
    sbPush(entry);
  }
  function fbRemove(id) {
    var i = fbIndexOf(id);
    if (i < 0) return;
    fb.splice(i, 1); fbWrite(); renderAll();
    sbDelete(id);
  }

  /* ------- Supabase 동기화: 실패해도 화면은 localStorage로 그대로 동작 ------- */
  function sbHeaders(extra) {
    var h = { 'apikey': SB_KEY, 'Content-Type': 'application/json' };
    if (extra) for (var k in extra) h[k] = extra[k];
    return h;
  }
  function setSync(v) {
    fbSync = v;
    var s = document.getElementById('fbSync');
    if (!s) return;
    s.textContent = v === 'synced' ? 'Supabase 동기화됨' : v === 'local' ? '서버 미연결 — 이 기기에만 저장' : '동기화 확인 중…';
    s.className = 'fb-sync' + (v === 'local' ? ' is-local' : '');
  }
  function sbPush(entry) {
    var row = {
      job_id: entry.job_id, co: entry.co || '', title: entry.title || '', action: entry.action,
      reason: entry.reason || null, note: entry.note || null, created_at: entry.created_at
    };
    try {
      fetch(SB_URL + '/rest/v1/' + SB_TABLE + '?on_conflict=job_id', {
        method: 'POST',
        headers: sbHeaders({ 'Prefer': 'resolution=merge-duplicates,return=minimal' }),
        body: JSON.stringify(row)
      }).then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        setSync('synced');
      }).catch(function () { setSync('local'); });
    } catch (e) { setSync('local'); }
  }
  function sbDelete(id) {
    try {
      fetch(SB_URL + '/rest/v1/' + SB_TABLE + '?job_id=eq.' + encodeURIComponent(id), {
        method: 'DELETE', headers: sbHeaders({ 'Prefer': 'return=minimal' })
      }).then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        setSync('synced');
      }).catch(function () { setSync('local'); });
    } catch (e) { setSync('local'); }
  }
  function sbPull() {
    setSync('idle');
    try {
      fetch(SB_URL + '/rest/v1/' + SB_TABLE + '?select=job_id,co,title,action,reason,note,created_at&order=created_at.desc&limit=200', {
        headers: { 'apikey': SB_KEY, 'Accept': 'application/json' }, cache: 'no-store'
      }).then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        return r.json();
      }).then(function (rows) {
        if (!Array.isArray(rows)) throw new Error('bad payload');
        var added = 0, serverIds = {};
        rows.forEach(function (row) {
          if (!row || !row.job_id) return;
          serverIds[String(row.job_id)] = 1;
          if (fbIndexOf(String(row.job_id)) < 0) {
            fb.push({
              job_id: String(row.job_id), co: row.co || '', title: row.title || '',
              action: row.action === 'closed' ? 'closed' : 'skip',
              reason: row.reason || '', note: row.note || '',
              created_at: row.created_at || new Date().toISOString()
            });
            added++;
          }
        });
        if (added) { fbWrite(); renderAll(); }
        fb.forEach(function (e) { if (!serverIds[e.job_id]) sbPush(e); });   // 기기에만 있던 기록 올리기
        setSync('synced');
      }).catch(function () { setSync('local'); });
    } catch (e) { setSync('local'); }
  }

  /* ================= 렌더링 ================= */
  function renderAll() {
    renderRecs();
    if (window.RecUI) window.RecUI.renderStable();
    if (window.RecUI && window.RecUI.renderEdu) window.RecUI.renderEdu();
    renderFb();
  }

  function renderRecs() {
    if (!window.RecUI) return;
    var R = window.RecUI.data;
    if (window.RecUI.renderRecs) window.RecUI.renderRecs();
    var list = (R.recs || []).filter(function (r) { return !fbHas(r.id); });
    var meta = document.getElementById('recMeta');
    if (meta) meta.textContent = (R.as_of ? R.as_of + ' 기준 · ' : '') + list.length + '건' + (fb.length ? ' · 마감·관심 없음 ' + fb.length + '건' : '');
    /* 번외·도전 섹션은 2026-12-28 확정으로 메인 화면에서 숨긴다(데이터는 challenge_excluded에 보관) */
    Array.prototype.forEach.call(document.querySelectorAll('.chal-panel'), function (s) { s.hidden = true; });
    var visEdu = (R.instructor || []).filter(function (x) { return !fbHas(x.id); }).length;
    var valStable = window.RecUI.visibleStable().length;
    var total = list.length + valStable + visEdu;
    document.title = '취업 에이전트 | 공고 ' + total + '건 · ' + (R.as_of || '');
    /* 상단 고정 문구 — 데이터의 기준일·건수로 매번 채운다(오래된 날짜가 남지 않게) */
    var hm = document.getElementById('headMeta');
    if (hm) {
      var dm = String(R.as_of || '').match(/\d{4}-\d{2}-\d{2}/);
      hm.textContent = (dm ? '기준일 ' + dm[0] + ' · ' : '') + '안정권 ' + valStable + ' · 추천 ' + list.length +
        ' · 교육 강사 ' + visEdu;
    }
  }

  function fmtDate(iso) {
    var d = new Date(iso);
    if (isNaN(d.getTime())) return '';
    return (d.getMonth() + 1) + '-' + ('0' + d.getDate()).slice(-2);
  }

  var fbOpen = false;   // 처리 목록은 기본 접힘 — 펼치기를 눌렀을 때만 펼친다

  function setFbOpen(open) {
    fbOpen = !!open;
    var list = document.getElementById('fbList');
    var tg = document.getElementById('fbToggle');
    var hint = document.getElementById('fbToggleHint');
    if (list) list.hidden = !fbOpen;
    if (tg) tg.setAttribute('aria-expanded', fbOpen ? 'true' : 'false');
    if (hint) hint.textContent = fbOpen ? '접기 ▴' : '펼치기 ▾';
  }

  function renderFb() {
    var box = document.getElementById('fbBox');
    if (!box) return;
    box.hidden = fb.length === 0;
    if (!fb.length) fbOpen = false;
    var c = box.querySelector('#fbCount');
    if (c) c.textContent = fb.length;
    var bd = box.querySelector('#fbBreakdown');
    if (bd) {
      var nClosed = 0, nSkip = 0;
      fb.forEach(function (e) { if (e.action === 'closed') nClosed++; else nSkip++; });
      bd.textContent = '공고 마감 ' + nClosed + ' · 관심 없음 ' + nSkip;
    }
    var list = box.querySelector('#fbList');
    if (list) {
      list.innerHTML = fb.map(function (e) {
        var badge = e.action === 'closed'
          ? '<span class="fb-badge is-closed">공고 마감</span>'
          : '<span class="fb-badge is-skip">관심 없음: ' + esc(e.reason || '사유 미기록') + '</span>';
        return '<li><div class="fb-item">' + badge +
          '<span class="fb-co">' + esc(e.co || e.job_id) + '</span>' +
          '<span class="fb-title">' + esc(e.title || '') + '</span>' +
          '<span class="fb-meta">' + fmtDate(e.created_at) + ' 처리' +
          (e.note ? ' · ' + esc(e.note.replace('이전 스킵', '이전 처리')) : '') + '</span>' +
          '</div><button type="button" class="fb-undo" data-unmark="' + esc(e.job_id) + '">되돌리기</button></li>';
      }).join('');
    }
    setFbOpen(fbOpen && fb.length > 0);
    setSync(fbSync);
  }

  var fbToggleBtn = document.getElementById('fbToggle');
  if (fbToggleBtn) fbToggleBtn.addEventListener('click', function () { setFbOpen(!fbOpen); });

  /* ================= 처리 동작 ================= */
  function animateOut(el, cb) {
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (el && !reduce) {
      el.classList.add('is-removing');
      setTimeout(cb, 180);
    } else cb();
  }
  function cardEl(id) {
    return document.querySelector('.acc-item[data-acc-item="' + id + '"]') ||
      document.querySelector('.rec-card[data-rec-card="' + id + '"]') ||
      document.querySelector('.stable-card[data-stable="' + id + '"]');
  }

  function markClosed(id) {
    var r = window.RecUI.find(id);
    if (!r) return;
    var entry = { job_id: id, co: r.co, title: r.title, action: 'closed', reason: '', note: '', created_at: new Date().toISOString() };
    var el = cardEl(id);
    animateOut(el, function () {
      fbUpsert(entry);
      if (currentDetailId === id) openJobDetail(id);
      toast('공고 마감으로 옮겼습니다 — 아래 처리 목록에서 되돌릴 수 있습니다');
    });
  }
  /* 원클릭 관심 없음 — 사유를 고르지 않아도 바로 처리한다 */
  function markSkipped(id) {
    var r = window.RecUI.find(id);
    if (!r) return;
    var entry = { job_id: id, co: r.co, title: r.title, action: 'skip', reason: '', note: '', created_at: new Date().toISOString() };
    var el = cardEl(id);
    animateOut(el, function () {
      fbUpsert(entry);
      if (currentDetailId === id) openJobDetail(id);
      toast('관심 없음으로 처리했습니다 — 아래 처리 목록에서 되돌릴 수 있습니다');
    });
  }
  function undo(id) {
    fbRemove(id);
    if (currentDetailId === id) openJobDetail(id);
    toast('되돌렸습니다 — 목록에 다시 올렸습니다');
  }
  /* 행의 원클릭 지원완료 표시(로컬 저장 job_agent_rec_state) — 상세 드로어의 '지원 검토/지원함'과 같은 값 */
  function quickState(id, v) {
    setRecState(id, v);
    renderAll();
    toast(recState()[id] === 'applied' ? '지원완료로 표시했습니다' : '지원완료 표시를 해제했습니다');
  }

  /* ================= 사유 선택 시트 ================= */
  var sheetId = null, sheetReason = '';
  function sheetEl() { return document.getElementById('fbSheet'); }
  function setSaveEnabled(on) {
    var b = document.getElementById('fbSheetSave');
    if (b) b.disabled = !on;
  }
  function showSheet(open) {
    var s = sheetEl(), b = document.getElementById('fbSheetBackdrop');
    if (!s) return;
    s.classList.toggle('open', !!open);
    if (b) b.classList.toggle('open', !!open);
    s.setAttribute('aria-hidden', open ? 'false' : 'true');
    document.body.style.overflow = open ? 'hidden' : '';
    if (!open) s.style.transform = '';
  }
  function openReasonSheet(id) {
    var r = window.RecUI.find(id);
    if (!r) return;
    sheetId = id; sheetReason = '';
    var sub = document.getElementById('fbSheetSub');
    if (sub) sub.textContent = r.co + ' · ' + r.title;
    var opts = document.getElementById('fbOpts');
    if (opts) {
      opts.innerHTML = REASONS.map(function (x) {
        return '<button type="button" class="fb-opt" role="radio" aria-checked="false" data-reason="' + esc(x) + '">' + esc(x) + '</button>';
      }).join('');
    }
    var wrap = document.getElementById('fbNoteWrap');
    if (wrap) wrap.hidden = true;
    var note = document.getElementById('fbNoteInput');
    if (note) note.value = '';
    setSaveEnabled(true);   // 사유를 고르지 않아도 바로 처리할 수 있다(사유는 선택)
    showSheet(true);
    var first = opts ? opts.querySelector('.fb-opt') : null;
    if (first) setTimeout(function () { try { first.focus(); } catch (e) {} }, 140);
  }
  function saveSheet() {
    if (!sheetId) return;
    var r = window.RecUI.find(sheetId);
    var noteEl = document.getElementById('fbNoteInput');
    var reason = sheetReason || '';
    var note = reason === '기타' && noteEl ? noteEl.value.trim() : '';
    var entry = {
      job_id: sheetId, co: r ? r.co : '', title: r ? r.title : '', action: 'skip',
      reason: reason, note: note, created_at: new Date().toISOString()
    };
    var id = sheetId, el = cardEl(id);
    showSheet(false);
    setTimeout(function () {
      animateOut(el, function () {
        fbUpsert(entry);
        if (currentDetailId === id) openJobDetail(id);
        toast(reason ? ('관심 없음으로 처리했습니다 — 사유: ' + reason + ' · 아래 처리 목록에서 되돌릴 수 있습니다')
          : '관심 없음으로 처리했습니다 — 아래 처리 목록에서 되돌릴 수 있습니다');
      });
    }, 180);
  }

  /* 시트 안 클릭 처리 */
  var optsEl = document.getElementById('fbOpts');
  if (optsEl) optsEl.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('[data-reason]') : null;
    if (!b) return;
    sheetReason = b.getAttribute('data-reason');
    Array.prototype.forEach.call(optsEl.querySelectorAll('.fb-opt'), function (x) {
      var on = x === b;
      x.classList.toggle('on', on);
      x.setAttribute('aria-checked', on ? 'true' : 'false');
    });
    var wrap = document.getElementById('fbNoteWrap');
    if (wrap) wrap.hidden = sheetReason !== '기타';
    var note = document.getElementById('fbNoteInput');
    if (sheetReason === '기타' && note) setTimeout(function () { try { note.focus(); } catch (e) {} }, 60);
    setSaveEnabled(true);   // '기타'도 입력 없이 처리 가능 — 사유 입력은 선택
  });
  var noteInput = document.getElementById('fbNoteInput');
  if (noteInput) noteInput.addEventListener('input', function () {
    setSaveEnabled(true);
  });
  var saveBtn = document.getElementById('fbSheetSave');
  if (saveBtn) saveBtn.addEventListener('click', saveSheet);
  var cancelBtn = document.getElementById('fbSheetCancel');
  if (cancelBtn) cancelBtn.addEventListener('click', function () { showSheet(false); });
  var sheetBg = document.getElementById('fbSheetBackdrop');
  if (sheetBg) sheetBg.addEventListener('click', function () { showSheet(false); });

  /* 시트 스와이프(아래로 밀어 닫기) */
  (function sheetSwipe() {
    var s = sheetEl();
    if (!s) return;
    var head = s.querySelector('.fb-sheet-head');
    if (!head) return;
    var sy = 0, on = false;
    head.addEventListener('touchstart', function (e) {
      if (window.innerWidth > 640) return;
      var t = e.touches[0]; sy = t.clientY; on = true; s.style.transition = 'none';
    }, { passive: true });
    head.addEventListener('touchmove', function (e) {
      if (!on) return;
      var dy = Math.max(0, e.touches[0].clientY - sy);
      s.style.transform = 'translateY(' + dy + 'px)';
    }, { passive: true });
    head.addEventListener('touchend', function (e) {
      if (!on) return;
      on = false; s.style.transition = '';
      var dy = Math.max(0, e.changedTouches[0].clientY - sy);
      if (dy > 70) { s.style.transform = ''; showSheet(false); } else s.style.transform = '';
    });
  })();

  /* ================= 문서 단위 클릭 위임 ================= */
  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    var qs = t.closest('[data-quick-state]');
    if (qs) { e.preventDefault(); e.stopPropagation(); quickState(qs.getAttribute('data-qid'), qs.getAttribute('data-quick-state')); return; }
    var sn = t.closest('[data-skip-now]');
    if (sn) { e.preventDefault(); e.stopPropagation(); markSkipped(sn.getAttribute('data-skip-now')); return; }
    var s = t.closest('[data-skip]');
    if (s) { e.preventDefault(); e.stopPropagation(); openReasonSheet(s.getAttribute('data-skip')); return; }
    var c = t.closest('[data-closed]');
    if (c) { e.preventDefault(); e.stopPropagation(); markClosed(c.getAttribute('data-closed')); return; }
    var u = t.closest('[data-unmark]');
    if (u) { e.preventDefault(); e.stopPropagation(); undo(u.getAttribute('data-unmark')); return; }
  }, true);

  /* ================= 상세 드로어 ================= */
  var drawer = document.getElementById('detailDrawer');
  var backdrop = document.getElementById('backdrop');
  var currentDetailId = null;

  window.openJobDetail = function (id) {
    if (!window.RecUI || !drawer) return;
    var r = window.RecUI.find(id);
    if (!r) return;
    currentDetailId = id;
    var st = recState()[id];
    var act = fbGet(id);
    var isSkipped = act && act.action === 'skip';
    var isClosedAct = act && act.action === 'closed';
    var skipLabel = isSkipped ? '관심 없음 취소' : '관심 없음';
    var skipAttr = isSkipped ? 'data-unmark="' + esc(id) + '"' : 'data-skip-now="' + esc(id) + '"';
    var closedLabel = isClosedAct ? '마감 취소' : '공고 마감';
    var closedAttr = isClosedAct ? 'data-unmark="' + esc(id) + '"' : 'data-closed="' + esc(id) + '"';
    var closedBtn = (r.status === '접수중' || isClosedAct)
      ? '<button type="button" ' + closedAttr + '>' + closedLabel + '</button>' : '';
    var reasonBtn = (!act) ? '<button type="button" data-skip="' + esc(id) + '">사유 남기기</button>' : '';
    document.getElementById('drawerBody').innerHTML = window.RecUI.detail(r);
    var foot = document.getElementById('drawerFoot');
    if (foot) {
      foot.innerHTML = '<div class="rec-actions">' +
        '<button type="button" data-rec-state="todo" class="' + (st === 'todo' ? 'on' : '') + '">지원 검토</button>' +
        '<button type="button" data-rec-state="applied" class="' + (st === 'applied' ? 'on' : '') + '">지원함</button>' +
        '<button type="button" ' + skipAttr + '>' + skipLabel + '</button>' +
        reasonBtn +
        closedBtn +
        '</div>';
    }
    Array.prototype.forEach.call(document.querySelectorAll('#drawerFoot [data-rec-state]'), function (b) {
      b.addEventListener('click', function () {
        setRecState(id, b.getAttribute('data-rec-state'));
        openJobDetail(id); renderRecs();
      });
    });
    drawer.style.transform = '';
    if (backdrop) backdrop.classList.add('open');
    drawer.classList.add('open');
    drawer.setAttribute('aria-hidden', 'false');
  };

  function closeAll() {
    if (!drawer) return;
    currentDetailId = null;
    drawer.classList.remove('open');
    drawer.style.transform = '';
    drawer.setAttribute('aria-hidden', 'true');
    if (backdrop) backdrop.classList.remove('open');
  }
  var closeBtn = document.getElementById('btnCloseDrawer');
  if (closeBtn) closeBtn.addEventListener('click', closeAll);
  if (backdrop) backdrop.addEventListener('click', closeAll);
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var s = sheetEl();
    if (s && s.classList.contains('open')) { e.stopPropagation(); showSheet(false); return; }
    closeAll();
  }, true);

  (function drawerSwipe() {
    if (!drawer) return;
    var h = document.getElementById('drawerHandle');
    if (!h) return;
    var sx = 0, sy = 0, d = false;
    h.addEventListener('mousedown', function (e) {
      if (e.target.closest('button')) return;
      sx = e.clientX; sy = e.clientY; d = true; drawer.style.transition = 'none';
    });
    window.addEventListener('mousemove', function (e) {
      if (!d) return;
      var dx = Math.max(0, e.clientX - sx), dy = Math.max(0, e.clientY - sy);
      drawer.style.transform = dx >= dy ? 'translateX(' + dx + 'px)' : 'translateY(' + dy + 'px)';
    });
    window.addEventListener('mouseup', function (e) {
      if (!d) return; d = false; drawer.style.transition = '';
      var dx = Math.max(0, e.clientX - sx), dy = Math.max(0, e.clientY - sy);
      if (dx > 95 || dy > 95) closeAll(); else drawer.style.transform = '';
    });
    drawer.addEventListener('touchstart', function (e) {
      var t = e.touches[0]; sx = t.clientX; sy = t.clientY; d = true; drawer.style.transition = 'none';
    }, { passive: true });
    drawer.addEventListener('touchmove', function (e) {
      if (!d) return;
      var t = e.touches[0];
      var dx = Math.max(0, t.clientX - sx), dy = Math.max(0, t.clientY - sy);
      drawer.style.transform = window.innerWidth <= 640 ? 'translateY(' + dy + 'px)' : (dx >= dy ? 'translateX(' + dx + 'px)' : 'translateY(' + dy + 'px)');
    }, { passive: true });
    drawer.addEventListener('touchend', function (e) {
      if (!d) return; d = false; drawer.style.transition = '';
      var t = e.changedTouches[0];
      var dx = Math.max(0, t.clientX - sx), dy = Math.max(0, t.clientY - sy);
      if (dx > 95 || dy > 95) closeAll(); else drawer.style.transform = '';
    });
  })();

  /* ================= 새 공고 요청 문구 복사 ================= */
  var REFRESH_TEXT = '[공고 새로 찾기] 취업 에이전트 대시보드(job-agent-dashboard) 공고를 오늘 날짜 기준으로 다시 찾아 데이터를 갱신해 줘.\n' +
    '기준: 성남시 중원구 자택에서 대중교통 편도 90분 이내 · Figma 필수 제외 · 하드코딩 퍼블리셔 제외 · 경력 상한 있는 공고 제외 · 대기업·중견·강소기업만 추천(2026-12-28 확정) · 번외·도전 섹션 없음.\n' +
    '이미 마감·관심 없음 처리한 공고는 Supabase job_feedback 테이블 기준으로 빼고, 반복되는 관심 없음 사유는 제외 기준에 반영해 줘.\n' +
    '각 공고에 주요 업무·자격요건·근무조건·기업 규모(인원수 포함)·마감일을 담고, 사람인·잡코리아 원문 링크를 남겨 줘.';
  var refreshBtn = document.getElementById('btnRefresh');
  if (refreshBtn) refreshBtn.addEventListener('click', function () {
    var done = function () { toast('요청 문구를 복사했습니다. 피클 채팅에 붙여넣으세요.'); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(REFRESH_TEXT).then(done).catch(function () { toast('복사하지 못했습니다. 다시 눌러 주세요.'); });
    } else toast('이 브라우저에서는 자동 복사가 안 됩니다.');
  });

  /* ================= 시작 ================= */
  fb = fbRead();
  if (window.RecUI) window.RecUI.setHidden(fbHas);
  renderAll();
  sbPull();
})();
