/* 추천 공고 렌더링 공용 모듈 — 세 안이 같은 데이터·같은 문구를 쓴다 */
(function () {
  var R = window.REC_DATA || { recs: [], excluded: [], pipeline: {} };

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
    return '<section class="rec-move">' +
      '<div class="move-top"><span class="move-min">' + esc(r.min) + '<i>분</i></span>' +
      '<span class="move-meta">집에서 편도 · ' + esc(r.km) + 'km · ' + esc(r.dep) + ' 출발 → ' + esc(r.arr) + ' 도착<br>' +
      '대중교통, 2026-12-12 기준 추정</span></div>' +
      '<ol class="move-legs">' + legs + '</ol>' +
      '<p class="move-addr">' + esc(r.addr) + '<br><span>' + esc(r.access) + '</span></p>' +
      '<p class="move-note">90분 기준 대비 ' + (90 - r.min) + '분 여유</p>' +
      '</section>';
  }
  function checks(r) {
    return '<section class="rec-checks">' + (r.checks || []).map(function (c) {
      var bad = /초과|미달|불가/.test(c.v);
      return '<div class="chk ' + (bad ? 'chk-bad' : 'chk-ok') + '"><span>' + esc(c.k) + '</span><b>' + esc(c.v) + '</b></div>';
    }).join('') + '</section>';
  }

  function detail(r) {
    var extras = (r.extra || []).map(function (e) {
      return '<div><dt>' + esc(e.k) + '</dt><dd>' + esc(e.v) + '</dd></div>';
    }).join('');
    return '<div class="rec-detail">' +
      '<p class="rec-crumb">' + esc(r.dday) + ' · ' + esc(r.deadline) + ' 마감 · ' + esc(r.region) + '</p>' +
      '<h3 class="rec-title">' + esc(r.title) + '</h3>' +
      '<p class="rec-co">' + esc(r.co) + '</p>' +
      move(r) +
      kv([['고용형태', r.emp], ['경력', r.career], ['학력', r.edu], ['급여', r.pay], ['근무시간', r.hours]]) +
      checks(r) +
      '<p class="rec-fit">' + esc(r.fit) + '</p>' +
      sec('주요 업무', r.duties) + sec('자격요건', r.req) + sec('우대사항', r.prefer) +
      sec('복리후생·근무환경', r.welfare) + sec('접수방법·제출서류', r.submit) + sec('전형절차', r.process) +
      (r.notes && r.notes.length ? '<section class="rec-sec rec-notes"><h4>지원 전 확인</h4>' + ul(r.notes) + '</section>' : '') +
      (extras ? '<dl class="rec-kv rec-extra">' + extras + '</dl>' : '') +
      '<a class="rec-link" href="' + esc(r.url) + '" target="_blank" rel="noopener">원문 공고 열기 →</a>' +
      '</div>';
  }

  function shortDate(d) {
    var m = String(d).match(/\d{4}-(\d{2})-(\d{2})/);
    return m ? m[1] + '-' + m[2] : String(d);
  }
  function card(r, extraCls) {
    return '<button type="button" class="rec-card ' + (extraCls || '') + '" data-rec="' + esc(r.id) + '">' +
      '<span class="rc-head"><b>' + esc(r.co) + '</b><em class="rc-dday">' + esc(r.dday) + '</em></span>' +
      '<span class="rc-title">' + esc(r.title) + '</span>' +
      '<span class="rc-foot"><span class="rc-min">' + esc(r.min) + '분</span>' +
      '<span class="rc-place">' + esc(r.region) + ' · ' + esc(shortDate(r.deadline)) + ' 마감</span></span>' +
      '</button>';
  }

  function exclList() {
    return (R.excluded || []).map(function (e) {
      return '<li><b>' + esc(e.co) + '</b> <span class="ex-title">' + esc(e.title) + '</span>' +
        '<span class="ex-meta">' + esc(e.region) + ' · ' + esc(e.deadline) + (e.min ? ' · ' + esc(e.min) + '분' : '') + '</span>' +
        '<span class="ex-reason">' + esc(e.reason) + '</span>' +
        '<span class="ex-detail">' + esc(e.detail) + '</span></li>';
    }).join('');
  }

  window.RecUI = { data: R, esc: esc, detail: detail, card: card, exclList: exclList, ul: ul, sec: sec, kv: kv };
})();
