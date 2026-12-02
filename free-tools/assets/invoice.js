/* Digital Lineup Free Invoice Generator
 * Everything runs in the visitor's browser. Invoice data is never sent anywhere:
 * it lives in this browser's localStorage only, so no visitor can ever see another's data.
 * One layout engine produces drawing ops; the same ops draw the live SVG preview and the PDF,
 * so the preview is exactly what downloads.
 */
(function () {
  'use strict';
  var A = '/free-tools/assets/';
  var KEY = 'dl-invoice-v1';
  var LEADS = document.getElementById('inv').dataset.leads;
  var SITEKEY = document.getElementById('inv').dataset.sitekey;
  var PT = 0.352778; // 1pt in mm

  /* ---------------- data ---------------- */
  var CUR = [['PKR', 'PKR'], ['USD', '$'], ['EUR', '€'], ['GBP', '£'], ['AED', 'AED'], ['SAR', 'SAR'], ['QAR', 'QAR'], ['OMR', 'OMR'], ['KWD', 'KWD'], ['AUD', 'A$'], ['CAD', 'C$'], ['NZD', 'NZ$'], ['INR', 'INR'], ['BDT', 'BDT'], ['MYR', 'MYR'], ['SGD', 'S$'], ['CNY', 'CNY'], ['JPY', '¥'], ['TRY', 'TRY'], ['ZAR', 'ZAR']];
  var FONTS = {
    inter: { name: 'Inter', r: 'Inter_400Regular.ttf', b: 'Inter_700Bold.ttf' },
    poppins: { name: 'Poppins', r: 'Poppins_400Regular.ttf', b: 'Poppins_600SemiBold.ttf' },
    grotesk: { name: 'Space Grotesk', r: 'SpaceGrotesk_400Regular.ttf', b: 'SpaceGrotesk_700Bold.ttf' },
    playfair: { name: 'Playfair Display', r: 'PlayfairDisplay_400Regular.ttf', b: 'PlayfairDisplay_700Bold.ttf' },
    helvetica: { name: 'Helvetica', builtin: true }
  };
  var TPL_DEFAULT_FONT = { lineup: 'inter', minimal: 'grotesk', bold: 'poppins', classic: 'playfair' };
  var PAPER = { a4: [210, 297], letter: [215.9, 279.4] };
  var QUOTE = { Quotation: 1, Estimate: 1 };

  function today(off) { var d = new Date(); d.setDate(d.getDate() + (off || 0)); return d.toISOString().slice(0, 10); }
  function sample() {
    return {
      v: 1, sample: true,
      doc: { type: 'Invoice', number: 'INV-0001', date: today(), terms: '15', due: today(15), po: '' },
      from: { name: 'Your Business Name', addr: 'Office 12, Main Boulevard\nMultan, Pakistan', email: 'hello@yourbusiness.com', phone: '+92 300 0000000', tax: 'NTN 1234567-8', web: '' },
      to: { name: 'Client Company Ltd', addr: '45 Business Avenue\nLahore, Pakistan', email: 'accounts@client.com', phone: '', tax: '' },
      items: [
        { d: 'Brand identity design', det: 'Logo, colour palette and brand guidelines', q: 1, p: 85000 },
        { d: 'Social media posts', det: '12 designed posts for Instagram and Facebook', q: 12, p: 3500 },
        { d: 'Product photography', det: 'Half-day shoot, 20 edited images', q: 1, p: 45000 }
      ],
      tax: { label: 'Sales tax', rate: 0 }, disc: { type: '%', v: 0 }, ship: 0, paid: 0,
      cur: 'PKR',
      pay: { bank: 'Meezan Bank', title: 'Your Business Name', acct: '0123 0101234567', iban: 'PK00 MEZN 0001 2301 0123 4567', other: 'JazzCash / Easypaisa: 0300 0000000' },
      notes: 'Thank you for your business.', terms: 'Payment due within 15 days. Please quote the invoice number with your payment.',
      design: { tpl: 'lineup', color: '#03180e', font: 'inter', size: 'a4' },
      logo: null, sig: null, stamp: ''
    };
  }
  function blank() {
    var s = sample();
    s.sample = false;
    s.from = { name: '', addr: '', email: '', phone: '', tax: '', web: '' };
    s.to = { name: '', addr: '', email: '', phone: '', tax: '' };
    s.items = [{ d: '', det: '', q: 1, p: 0 }];
    s.pay = { bank: '', title: '', acct: '', iban: '', other: '' };
    s.notes = ''; s.terms = ''; s.doc.terms = '0'; s.doc.due = today();
    return s;
  }
  var S;
  function load() {
    try { var x = JSON.parse(localStorage.getItem(KEY) || 'null'); if (x && x.v === 1) return x; } catch (e) {}
    return sample();
  }
  var saveT;
  function save() { clearTimeout(saveT); saveT = setTimeout(function () { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }, 300); }

  /* ---------------- money ---------------- */
  function num(v) { v = parseFloat(String(v).replace(/,/g, '')); return isFinite(v) ? v : 0; }
  function dec() { return S.cur === 'JPY' ? 0 : 2; }
  function money(n) {
    var c = CUR.filter(function (x) { return x[0] === S.cur; })[0] || [S.cur, S.cur];
    var neg = n < 0, s = Math.abs(n).toLocaleString('en-US', { minimumFractionDigits: dec(), maximumFractionDigits: dec() });
    var sym = c[1], pre = sym.length <= 3 && /[^A-Z]/.test(sym) ? sym : sym + ' ';
    return (neg ? '-' : '') + pre + s;
  }
  function totals() {
    var sub = 0;
    S.items.forEach(function (it) { sub += num(it.q) * num(it.p); });
    var disc = S.disc.type === '%' ? sub * num(S.disc.v) / 100 : num(S.disc.v);
    disc = Math.min(Math.max(disc, 0), sub);
    var taxable = sub - disc, tax = taxable * num(S.tax.rate) / 100, ship = num(S.ship);
    var total = taxable + tax + ship, paid = num(S.paid);
    return { sub: sub, disc: disc, tax: tax, ship: ship, total: total, paid: paid, due: total - paid };
  }
  function fdate(iso) {
    if (!iso) return '';
    var d = new Date(iso + 'T00:00:00'); if (isNaN(d)) return iso;
    return d.toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' });
  }

  /* ---------------- colour ---------------- */
  function hex2rgb(h) { h = String(h || '#03180e').replace('#', ''); if (h.length === 3) h = h.replace(/./g, '$&$&'); var n = parseInt(h, 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
  function rgb2hex(r) { return '#' + r.map(function (v) { return ('0' + Math.round(v).toString(16)).slice(-2); }).join(''); }
  function mix(h, w, t) { var a = hex2rgb(h), b = hex2rgb(w); return rgb2hex(a.map(function (v, i) { return v + (b[i] - v) * t; })); }
  function lum(h) { var c = hex2rgb(h).map(function (v) { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; }
  function on(h) { return lum(h) > .45 ? '#03180e' : '#ffffff'; }
  // A colour safe for text on white: darken very light brand colours
  function ink(h) { return lum(h) > .5 ? mix(h, '#000000', .55) : h; }

  /* ---------------- fonts ---------------- */
  var fontB64 = {};
  function b64(buf) { var b = new Uint8Array(buf), s = '', i, CH = 0x8000; for (i = 0; i < b.length; i += CH) s += String.fromCharCode.apply(null, b.subarray(i, i + CH)); return btoa(s); }
  function ensureFont(k) {
    var f = FONTS[k];
    if (f.builtin) return Promise.resolve();
    return Promise.all([f.r, f.b].map(function (file) {
      if (fontB64[file]) return fontB64[file];
      return fetch(A + 'fonts/' + file).then(function (r) { return r.arrayBuffer(); }).then(function (buf) { fontB64[file] = b64(buf); });
    }));
  }
  function addFonts(doc, k) {
    var f = FONTS[k];
    if (f.builtin) return 'helvetica';
    var fam = 'dl-' + k;
    if (!doc.__dl) doc.__dl = {};
    if (!doc.__dl[fam]) {
      doc.addFileToVFS(f.r, fontB64[f.r]); doc.addFont(f.r, fam, 'normal');
      doc.addFileToVFS(f.b, fontB64[f.b]); doc.addFont(f.b, fam, 'bold');
      doc.__dl[fam] = 1;
    }
    return fam;
  }
  var fontCSS = '';
  (function () {
    Object.keys(FONTS).forEach(function (k) {
      var f = FONTS[k]; if (f.builtin) return;
      fontCSS += '@font-face{font-family:"dl-' + k + '";src:url(' + A + 'fonts/' + f.r + ') format("truetype");font-weight:400;font-display:swap}' +
        '@font-face{font-family:"dl-' + k + '";src:url(' + A + 'fonts/' + f.b + ') format("truetype");font-weight:700;font-display:swap}';
    });
    var st = document.createElement('style'); st.textContent = fontCSS; document.head.appendChild(st);
  })();

  /* ---------------- measurer ---------------- */
  var MD = null, MDfont = '';
  function measurer() {
    var k = S.design.font;
    if (!MD) MD = new window.jspdf.jsPDF({ unit: 'mm', format: 'a4' });
    var fam = addFonts(MD, k); MDfont = fam;
    return {
      w: function (t, size, bold) { MD.setFont(fam, bold ? 'bold' : 'normal'); MD.setFontSize(size); return MD.getTextWidth(String(t)); },
      split: function (t, size, bold, w) { MD.setFont(fam, bold ? 'bold' : 'normal'); MD.setFontSize(size); return MD.splitTextToSize(String(t || ''), w); }
    };
  }

  /* ---------------- layout engine ---------------- */
  function layout(M) {
    var P = PAPER[S.design.size] || PAPER.a4, pw = P[0], ph = P[1];
    var tpl = S.design.tpl, C = S.design.color || '#03180e', CI = ink(C), ON = on(C);
    var TINT = mix(C, '#ffffff', .9), TINT2 = mix(C, '#ffffff', .95);
    var DARK = '#1b1f1d', MUTE = '#6b726e', LINE = '#e3e6e4';
    var mx = 16, W = pw - mx * 2, bottom = ph - 20;
    var pages = [], ops;
    var T = totals(), isQuote = !!QUOTE[S.doc.type];
    function page() { ops = []; pages.push(ops); }
    function text(x, y, s, size, o) { o = o || {}; if (s === '' || s == null) return; ops.push({ t: 'text', x: x, y: y, s: String(s), size: size, b: !!o.b, c: o.c || DARK, a: o.a || 'left', ang: o.ang || 0, ls: o.ls || 0, link: o.link }); }
    function rect(x, y, w, h, fill, o) { o = o || {}; ops.push({ t: 'rect', x: x, y: y, w: w, h: h, fill: fill, stroke: o.stroke, lw: o.lw || .3, r: o.r || 0 }); }
    function line(x1, y1, x2, y2, c, lw) { ops.push({ t: 'line', x1: x1, y1: y1, x2: x2, y2: y2, c: c || LINE, lw: lw || .3 }); }
    function img(src, x, y, w, h) { ops.push({ t: 'img', src: src, x: x, y: y, w: w, h: h }); }
    function lines(arr, x, y, size, o, lh) { lh = lh || size * PT * 1.45; arr.forEach(function (l, i) { text(x, y + i * lh, l, size, o); }); return arr.length * lh; }
    function fitLogo(maxW, maxH) {
      if (!S.logo) return null;
      var r = (S.logoW || 1) / (S.logoH || 1), w = maxW, h = w / r;
      if (h > maxH) { h = maxH; w = h * r; }
      return { w: w, h: h };
    }
    function partyLines(p, maxW, size) {
      var out = [];
      if (p.addr) out = out.concat(M.split(p.addr, size, false, maxW));
      [p.email, p.phone, p.web, p.tax].forEach(function (v) { if (v) out = out.concat(M.split(v, size, false, maxW)); });
      return out;
    }
    var title = (S.doc.type || 'Invoice').toUpperCase();
    var meta = [['No.', S.doc.number], ['Date', fdate(S.doc.date)]];
    if (S.doc.due && S.doc.terms !== '0') meta.push([isQuote ? 'Valid until' : 'Due', fdate(S.doc.due)]);
    else if (!isQuote && S.doc.terms === '0') meta.push(['Due', 'On receipt']);
    if (S.doc.po) meta.push(['Ref / PO', S.doc.po]);

    page();
    var y = 0;

    /* ---- header per template ---- */
    if (tpl === 'lineup') {
      var bandH = 54;
      rect(0, 0, pw, bandH, C);
      var lg = fitLogo(46, 22);
      var nameY = 20;
      if (lg) { rect(mx - 3, 13, lg.w + 6, lg.h + 6, '#ffffff', { r: 2 }); img(S.logo, mx, 16, lg.w, lg.h); nameY = 16 + lg.h + 10; }
      else { text(mx, 24, S.from.name || '', 17, { b: 1, c: ON }); nameY = 0; }
      if (lg && S.from.name) text(mx, Math.min(nameY, bandH - 8), S.from.name, 10, { b: 1, c: ON });
      text(pw - mx, 24, title, 22, { b: 1, c: ON, a: 'right', ls: .6 });
      var my = 33;
      meta.forEach(function (m) { text(pw - mx - 34, my, m[0], 8.5, { c: mix(ON, C, .35) }); text(pw - mx, my, m[1], 8.5, { b: 1, c: ON, a: 'right' }); my += 5; });
      y = bandH + 12;
    } else if (tpl === 'minimal') {
      var lg2 = fitLogo(40, 20), ty = 22;
      if (lg2) { img(S.logo, mx, 14, lg2.w, lg2.h); }
      else text(mx, 22, S.from.name || '', 15, { b: 1 });
      text(pw - mx, ty, title.charAt(0) + title.slice(1).toLowerCase(), 26, { c: CI, a: 'right' });
      var my2 = ty + 8;
      meta.forEach(function (m) { text(pw - mx - 34, my2, m[0], 8.5, { c: MUTE }); text(pw - mx, my2, m[1], 8.5, { a: 'right' }); my2 += 5; });
      y = Math.max(my2, 14 + (lg2 ? lg2.h : 10)) + 6;
      line(mx, y, pw - mx, y, DARK, .25);
      y += 10;
    } else if (tpl === 'bold') {
      rect(0, 0, 9, ph, C);
      var lg3 = fitLogo(40, 18);
      if (lg3) img(S.logo, pw - mx - lg3.w, 14, lg3.w, lg3.h);
      text(mx + 2, 30, title, 34, { b: 1, c: CI, ls: .3 });
      var my3 = 40;
      var mxStart = mx + 2;
      meta.forEach(function (m, i) {
        var cx = mxStart + i * 40;
        text(cx, my3, m[0].toUpperCase(), 7, { c: MUTE, ls: .4 }); text(cx, my3 + 5, m[1], 9.5, { b: 1 });
      });
      y = my3 + 16;
    } else { // classic
      var lg4 = fitLogo(36, 18), cy = 16;
      if (lg4) { img(S.logo, (pw - lg4.w) / 2, cy, lg4.w, lg4.h); cy += lg4.h + 7; } else cy += 6;
      if (S.from.name) { text(pw / 2, cy, S.from.name, 17, { b: 1, a: 'center' }); cy += 6; }
      var fl = [];
      if (S.from.addr) fl.push(S.from.addr.replace(/\s*\n\s*/g, ', '));
      var ct = [S.from.phone, S.from.email, S.from.web].filter(Boolean).join('  ·  ');
      if (ct) fl.push(ct);
      if (S.from.tax) fl.push(S.from.tax);
      fl.forEach(function (l) { M.split(l, 8.5, false, W).forEach(function (ll) { text(pw / 2, cy, ll, 8.5, { a: 'center', c: MUTE }); cy += 4.2; }); });
      cy += 2;
      line(mx, cy, pw - mx, cy, CI, .6); line(mx, cy + 1.2, pw - mx, cy + 1.2, CI, .2);
      cy += 11;
      text(pw / 2, cy, title, 15, { b: 1, a: 'center', c: CI, ls: 1.5 });
      cy += 6;
      var cw = W / meta.length;
      rect(mx, cy, W, 12, null, { stroke: LINE });
      meta.forEach(function (m, i) {
        var cx = mx + cw * i + cw / 2;
        if (i) line(mx + cw * i, cy, mx + cw * i, cy + 12, LINE);
        text(cx, cy + 4.6, m[0].toUpperCase(), 6.5, { a: 'center', c: MUTE, ls: .4 }); text(cx, cy + 9.4, m[1], 9, { a: 'center', b: 1 });
      });
      y = cy + 21;
    }

    /* ---- parties ---- */
    var colW = (W - 10) / 2;
    function party(x, y0, label, p, showName, boxed) {
      var yy = y0;
      if (boxed) yy += 6;
      text(x + (boxed ? 5 : 0), yy, label.toUpperCase(), 7, { c: tpl === 'bold' ? CI : MUTE, b: tpl === 'bold', ls: .5 });
      yy += 6;
      if (showName && p.name) { var nl = M.split(p.name, 11, true, colW - (boxed ? 10 : 0)); yy += lines(nl, x + (boxed ? 5 : 0), yy, 11, { b: 1 }, 4.8); yy += .6; }
      var pl = partyLines(p, colW - (boxed ? 10 : 0), 9);
      yy += lines(pl, x + (boxed ? 5 : 0), yy, 9, { c: '#3d4440' }, 4.3);
      return yy - y0 + (boxed ? 3 : 0);
    }
    var fromShowName = tpl !== 'classic';
    var hasFrom = tpl !== 'classic' && (S.from.name || S.from.addr || S.from.email || S.from.phone);
    // measure for boxes
    var boxed = tpl === 'bold';
    var h1 = 0, h2 = 0;
    if (boxed) {
      var tmp = ops; ops = [];
      h1 = hasFrom ? party(mx, 0, 'From', S.from, true, true) : 0;
      h2 = party(mx, 0, 'Bill to', S.to, true, true);
      ops = tmp;
      var bh = Math.max(h1, h2) + 2;
      if (hasFrom) rect(mx, y - 2, colW, bh, TINT2, { r: 2 });
      rect(hasFrom ? mx + colW + 10 : mx, y - 2, colW, bh, TINT2, { r: 2 });
    }
    if (tpl === 'classic') {
      h2 = party(mx, y, 'Bill to', S.to, true, false);
      if (S.shipTo) h1 = party(mx + colW + 10, y, 'Ship to', { name: S.shipTo.name, addr: S.shipTo.addr }, true, false);
    } else {
      if (hasFrom) h1 = party(mx, y, 'From', S.from, fromShowName, boxed);
      h2 = party(hasFrom ? mx + colW + 10 : mx, y, 'Bill to', S.to, true, boxed);
    }
    y += Math.max(h1, h2) + 8;

    /* ---- items table ---- */
    var cQ = 16, cR = 30, cA = 32, cD = W - cQ - cR - cA;
    var xQ = mx + cD + cQ, xR = xQ + cR, xA = mx + W;
    function tableHead(yy) {
      var h = 9;
      if (tpl === 'lineup') rect(mx, yy, W, h, TINT, { r: 1.5 });
      if (tpl === 'bold') rect(mx, yy, W, h, C, { r: 1.5 });
      if (tpl === 'classic') rect(mx, yy, W, h, TINT2, { stroke: LINE });
      var hc = tpl === 'bold' ? ON : (tpl === 'minimal' ? MUTE : DARK);
      var o = { b: tpl !== 'minimal', c: hc, ls: .4 };
      var by = yy + 5.9, pad = tpl === 'minimal' ? 0 : 3;
      text(mx + pad, by, 'DESCRIPTION', 7.2, o);
      text(xQ - 2, by, 'QTY', 7.2, Object.assign({}, o, { a: 'right' }));
      text(xR - 2, by, 'RATE', 7.2, Object.assign({}, o, { a: 'right' }));
      text(xA - pad, by, 'AMOUNT', 7.2, Object.assign({}, o, { a: 'right' }));
      if (tpl === 'minimal') line(mx, yy + h, xA, yy + h, CI, .5);
      return yy + h + (tpl === 'minimal' ? 2 : 1);
    }
    function newPage() { page(); if (tpl === 'bold') rect(0, 0, 9, ph, C); return 18; }
    y = tableHead(y);
    var pad = tpl === 'minimal' ? 0 : 3;
    var rows = S.items.filter(function (it) { return it.d || it.det || num(it.p); });
    rows.forEach(function (it, i) {
      var dl = M.split(it.d || '', 9.5, true, cD - pad - 4);
      var detl = it.det ? M.split(it.det, 8, false, cD - pad - 4) : [];
      var rh = 4 + dl.length * 4.6 + detl.length * 3.9 + 3;
      if (y + rh > bottom) { y = newPage(); y = tableHead(y); }
      if (tpl === 'bold' && i % 2 === 1) rect(mx, y, W, rh, TINT2);
      var ty = y + 6;
      lines(dl, mx + pad, ty, 9.5, { b: 1 }, 4.6);
      if (detl.length) lines(detl, mx + pad, ty + dl.length * 4.6, 8, { c: MUTE }, 3.9);
      var q = num(it.q);
      text(xQ - 2, ty, (Math.round(q * 100) / 100).toString(), 9.5, { a: 'right' });
      text(xR - 2, ty, money(num(it.p)), 9.5, { a: 'right' });
      text(xA - pad, ty, money(q * num(it.p)), 9.5, { a: 'right', b: 1 });
      y += rh;
      if (tpl === 'classic') { rect(mx, y - rh, W, rh, null, { stroke: LINE }); }
      else if (tpl !== 'bold') line(mx, y, xA, y, LINE, .25);
    });
    if (!rows.length) { text(mx + pad, y + 7, 'Add your first line item on the left.', 9, { c: MUTE }); y += 12; }
    y += 6;

    /* ---- totals ---- */
    var tr = [];
    tr.push(['Subtotal', money(T.sub)]);
    if (T.disc > 0) tr.push(['Discount' + (S.disc.type === '%' ? ' (' + num(S.disc.v) + '%)' : ''), '-' + money(T.disc)]);
    if (num(S.tax.rate)) tr.push([(S.tax.label || 'Tax') + ' (' + num(S.tax.rate) + '%)', money(T.tax)]);
    if (T.ship) tr.push(['Shipping', money(T.ship)]);
    var showPaid = !isQuote && T.paid > 0;
    if (showPaid) { tr.push(['Total', money(T.total)]); tr.push(['Amount paid', '-' + money(T.paid)]); }
    var bigLabel = isQuote ? 'Total' : (S.doc.type === 'Receipt' ? 'Total paid' : 'Balance due');
    var bigVal = money(isQuote || S.doc.type === 'Receipt' ? T.total : T.due);
    var tw = 84, tx = xA - tw, th = tr.length * 6.2 + 16;
    if (y + th > bottom) y = newPage();
    var yy = y;
    // stamp
    if (S.stamp) {
      var sc = S.stamp === 'PAID' ? '#0f9d58' : '#d93025';
      var sw = M.w(S.stamp, 26, true) + 10;
      text(mx + 10 + sw / 2, yy + 20, S.stamp, 26, { b: 1, c: sc, a: 'center', ang: 12, ls: 1.5 });
    }
    tr.forEach(function (r) {
      text(tx + 3, yy + 4, r[0], 9, { c: MUTE }); text(xA - 3, yy + 4, r[1], 9, { a: 'right' }); yy += 6.2;
    });
    yy += 1;
    if (tpl === 'minimal') {
      line(tx, yy, xA, yy, DARK, .3);
      text(tx + 3, yy + 8.5, bigLabel, 10, { b: 1 }); text(xA - 3, yy + 8.5, bigVal, 15, { b: 1, a: 'right', c: CI });
    } else if (tpl === 'classic') {
      rect(tx, yy, tw, 12, TINT2, { stroke: CI, lw: .4 });
      text(tx + 4, yy + 7.8, bigLabel.toUpperCase(), 8.5, { b: 1, c: CI, ls: .5 }); text(xA - 4, yy + 8, bigVal, 12, { b: 1, a: 'right' });
    } else {
      rect(tx, yy, tw, 12, C, { r: 2 });
      text(tx + 4, yy + 7.8, bigLabel, 9.5, { b: 1, c: ON }); text(xA - 4, yy + 8, bigVal, 12.5, { b: 1, a: 'right', c: ON });
    }
    y = yy + 22;

    /* ---- payment, notes, terms, signature ---- */
    function block(label, body, maxW, x0) {
      if (!body) return;
      var bl = M.split(body, 8.8, false, maxW);
      var need = 7 + bl.length * 4.2 + 4;
      if (y + need > bottom) y = newPage();
      text(x0, y, label.toUpperCase(), 7, { b: 1, c: tpl === 'minimal' ? MUTE : CI, ls: .5 });
      lines(bl, x0, y + 5.5, 8.8, { c: '#3d4440' }, 4.2);
      y += need;
    }
    var payLines = [];
    if (S.pay.bank) payLines.push('Bank: ' + S.pay.bank);
    if (S.pay.title) payLines.push('Account title: ' + S.pay.title);
    if (S.pay.acct) payLines.push('Account no: ' + S.pay.acct);
    if (S.pay.iban) payLines.push('IBAN: ' + S.pay.iban);
    if (S.pay.other) payLines.push(S.pay.other);
    var sigW = S.sig ? 52 : 0, leftW = W - (sigW ? sigW + 12 : 0);
    var ySig = y;
    block('Payment details', payLines.join('\n'), leftW, mx);
    block('Notes', S.notes, leftW, mx);
    block('Terms', S.terms, leftW, mx);
    if (S.sig) {
      var sr = (S.sigW || 3) / (S.sigH || 1), sh = Math.min(20, 50 / sr), swd = sh * sr;
      var sy = Math.max(ySig, 0);
      if (sy + sh + 12 > bottom) { sy = newPage(); }
      var sx = xA - sigW;
      img(S.sig, sx + (sigW - swd) / 2, sy, swd, sh);
      line(sx, sy + sh + 2, xA, sy + sh + 2, DARK, .25);
      text(sx + sigW / 2, sy + sh + 6.5, 'Authorised signature', 7.5, { a: 'center', c: MUTE });
      y = Math.max(y, sy + sh + 10);
    }

    /* ---- footer on every page ---- */
    pages.forEach(function (pg, i) {
      ops = pg;
      if (tpl === 'lineup') rect(0, ph - 3, pw, 3, C);
      text(pw / 2, ph - 8, 'Made with the free invoice generator at digitallineup.com', 6.5, { a: 'center', c: '#9aa19d', link: 'https://digitallineup.com/free-tools/invoice-generator/' });
      if (pages.length > 1) text(pw - mx, ph - 8, 'Page ' + (i + 1) + ' of ' + pages.length, 6.5, { a: 'right', c: '#9aa19d' });
    });
    return { pw: pw, ph: ph, pages: pages };
  }

  /* ---------------- SVG backend (preview) ---------------- */
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function toSVG(L) {
    var fam = FONTS[S.design.font].builtin ? 'Helvetica, Arial, sans-serif' : '"dl-' + S.design.font + '", sans-serif';
    return L.pages.map(function (pg) {
      var s = '<svg class="inv-page" viewBox="0 0 ' + L.pw + ' ' + L.ph + '" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Invoice preview" font-family=\'' + fam + '\'><rect width="100%" height="100%" fill="#fff"/>';
      pg.forEach(function (o) {
        if (o.t === 'rect') s += '<rect x="' + o.x + '" y="' + o.y + '" width="' + o.w + '" height="' + o.h + '" rx="' + o.r + '" fill="' + (o.fill || 'none') + '"' + (o.stroke ? ' stroke="' + o.stroke + '" stroke-width="' + o.lw + '"' : '') + '/>';
        else if (o.t === 'line') s += '<line x1="' + o.x1 + '" y1="' + o.y1 + '" x2="' + o.x2 + '" y2="' + o.y2 + '" stroke="' + o.c + '" stroke-width="' + o.lw + '"/>';
        else if (o.t === 'img') s += '<image href="' + o.src + '" x="' + o.x + '" y="' + o.y + '" width="' + o.w + '" height="' + o.h + '" preserveAspectRatio="xMidYMid meet"/>';
        else if (o.t === 'text') {
          var an = o.a === 'right' ? 'end' : o.a === 'center' ? 'middle' : 'start';
          s += '<text x="' + o.x + '" y="' + o.y + '" font-size="' + (o.size * PT).toFixed(3) + '" font-weight="' + (o.b ? 700 : 400) + '" fill="' + o.c + '" text-anchor="' + an + '"' +
            (o.ls ? ' letter-spacing="' + (o.ls * PT).toFixed(3) + '"' : '') + (o.ang ? ' transform="rotate(' + (-o.ang) + ' ' + o.x + ' ' + o.y + ')"' : '') + ' xml:space="preserve">' + esc(o.s) + '</text>';
        }
      });
      return s + '</svg>';
    }).join('');
  }

  /* ---------------- PDF backend ---------------- */
  function rgb(h) { return hex2rgb(h); }
  function imgFmt(src) { return /^data:image\/jpe?g/i.test(src) ? 'JPEG' : 'PNG'; }
  function toPDF(L) {
    var J = window.jspdf.jsPDF;
    var doc = new J({ unit: 'mm', format: [L.pw, L.ph], compress: true });
    var fam = addFonts(doc, S.design.font);
    doc.setProperties({ title: (S.doc.type || 'Invoice') + ' ' + (S.doc.number || ''), subject: (S.doc.type || 'Invoice') + ' for ' + (S.to.name || ''), author: S.from.name || '', creator: 'Digital Lineup Free Invoice Generator (digitallineup.com)' });
    L.pages.forEach(function (pg, i) {
      if (i) doc.addPage([L.pw, L.ph]);
      pg.forEach(function (o) {
        if (o.t === 'rect') {
          var st = o.fill && o.stroke ? 'FD' : o.fill ? 'F' : 'S';
          if (o.fill) doc.setFillColor.apply(doc, rgb(o.fill));
          if (o.stroke) { doc.setDrawColor.apply(doc, rgb(o.stroke)); doc.setLineWidth(o.lw); }
          if (o.r) doc.roundedRect(o.x, o.y, o.w, o.h, o.r, o.r, st); else doc.rect(o.x, o.y, o.w, o.h, st);
        } else if (o.t === 'line') {
          doc.setDrawColor.apply(doc, rgb(o.c)); doc.setLineWidth(o.lw); doc.line(o.x1, o.y1, o.x2, o.y2);
        } else if (o.t === 'img') {
          try { doc.addImage(o.src, imgFmt(o.src), o.x, o.y, o.w, o.h, undefined, 'FAST'); } catch (e) {}
        } else if (o.t === 'text') {
          doc.setFont(fam, o.b ? 'bold' : 'normal'); doc.setFontSize(o.size); doc.setTextColor.apply(doc, rgb(o.c));
          var opt = { align: o.a };
          if (o.ls) opt.charSpace = o.ls * PT;
          if (o.ang) opt.angle = o.ang;
          if (o.ang && o.a === 'center') { // jsPDF ignores align with angle; centre manually
            var w = doc.getTextWidth(o.s) + (o.ls ? o.ls * PT * o.s.length : 0), r = o.ang * Math.PI / 180;
            doc.text(o.s, o.x - Math.cos(r) * w / 2, o.y + Math.sin(r) * w / 2, { angle: o.ang, charSpace: opt.charSpace });
          } else doc.text(o.s, o.x, o.y, opt);
          if (o.link) { var lw = doc.getTextWidth(o.s); doc.link(o.x - (o.a === 'center' ? lw / 2 : o.a === 'right' ? lw : 0), o.y - o.size * PT, lw, o.size * PT * 1.2, { url: o.link }); }
        }
      });
    });
    return doc;
  }

  /* ---------------- DOCX ---------------- */
  function loadScript(src) { return new Promise(function (res, rej) { var s = document.createElement('script'); s.src = src; s.onload = res; s.onerror = rej; document.head.appendChild(s); }); }
  function dataToBuf(d) { var b = atob(d.split(',')[1]), u = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u; }
  function toDOCX() {
    var D = window.docx, T = totals(), C = (S.design.color || '#03180e').replace('#', ''), ON = on('#' + C).replace('#', '');
    var font = FONTS[S.design.font].name, isQuote = !!QUOTE[S.doc.type];
    var none = { style: D.BorderStyle.NONE, size: 0, color: 'FFFFFF' }, NB = { top: none, bottom: none, left: none, right: none, insideHorizontal: none, insideVertical: none };
    function P(t, o) { o = o || {}; return new D.Paragraph({ alignment: o.a === 'right' ? D.AlignmentType.RIGHT : o.a === 'center' ? D.AlignmentType.CENTER : D.AlignmentType.LEFT, spacing: { after: o.after == null ? 40 : o.after }, children: String(t || '').split('\n').map(function (l, i) { return new D.TextRun({ text: l, bold: !!o.b, size: (o.size || 9.5) * 2, color: (o.c || '1B1F1D').replace('#', ''), font: font, break: i ? 1 : 0, characterSpacing: o.ls || 0 }); }) }); }
    function cell(children, o) { o = o || {}; return new D.TableCell({ children: children, width: o.w ? { size: o.w, type: D.WidthType.PERCENTAGE } : undefined, shading: o.fill ? { fill: o.fill, type: D.ShadingType.CLEAR, color: 'auto' } : undefined, margins: { top: 90, bottom: 90, left: 110, right: 110 }, verticalAlign: D.VerticalAlign.CENTER, borders: o.borders }); }
    var kids = [];
    // header
    var left = [];
    if (S.logo) {
      var r = (S.logoW || 1) / (S.logoH || 1), h = 60, w = Math.min(180, h * r); h = w / r;
      left.push(new D.Paragraph({ children: [new D.ImageRun({ data: dataToBuf(S.logo), transformation: { width: w, height: h } })] }));
    }
    left.push(P(S.from.name, { b: 1, size: 13 }));
    left.push(P([S.from.addr, S.from.email, S.from.phone, S.from.web, S.from.tax].filter(Boolean).join('\n'), { size: 9, c: '4A524D' }));
    var meta = [['No.', S.doc.number], ['Date', fdate(S.doc.date)]];
    if (S.doc.due && S.doc.terms !== '0') meta.push([isQuote ? 'Valid until' : 'Due', fdate(S.doc.due)]);
    if (S.doc.po) meta.push(['Ref / PO', S.doc.po]);
    var right = [P((S.doc.type || 'Invoice').toUpperCase(), { b: 1, size: 24, c: C, a: 'right', after: 120 })].concat(meta.map(function (m) { return P(m[0] + ':  ' + m[1], { a: 'right', size: 9.5 }); }));
    kids.push(new D.Table({ width: { size: 100, type: D.WidthType.PERCENTAGE }, borders: NB, rows: [new D.TableRow({ children: [cell(left, { w: 55, borders: NB }), cell(right, { w: 45, borders: NB })] })] }));
    kids.push(P('', { after: 160 }));
    kids.push(P('BILL TO', { b: 1, size: 7.5, c: C, ls: 10 }));
    kids.push(P(S.to.name, { b: 1, size: 11 }));
    kids.push(P([S.to.addr, S.to.email, S.to.phone, S.to.tax].filter(Boolean).join('\n'), { size: 9, c: '4A524D', after: 240 }));
    // items
    var thin = { style: D.BorderStyle.SINGLE, size: 4, color: 'E3E6E4' };
    var rb = { top: none, left: none, right: none, bottom: thin };
    var head = new D.TableRow({ tableHeader: true, children: ['Description', 'Qty', 'Rate', 'Amount'].map(function (h, i) { return cell([P(h.toUpperCase(), { b: 1, size: 7.5, c: ON, a: i ? 'right' : 'left' })], { fill: C, w: [52, 10, 19, 19][i], borders: rb }); }) });
    var body = S.items.filter(function (it) { return it.d || it.det || num(it.p); }).map(function (it) {
      var q = num(it.q), p = num(it.p);
      return new D.TableRow({ children: [cell([P(it.d, { b: 1 })].concat(it.det ? [P(it.det, { size: 8.5, c: '6B726E' })] : []), { borders: rb }), cell([P(String(q), { a: 'right' })], { borders: rb }), cell([P(money(p), { a: 'right' })], { borders: rb }), cell([P(money(q * p), { a: 'right', b: 1 })], { borders: rb })] });
    });
    kids.push(new D.Table({ width: { size: 100, type: D.WidthType.PERCENTAGE }, columnWidths: [5000, 1000, 1900, 2000], borders: NB, rows: [head].concat(body) }));
    // totals
    var tr = [['Subtotal', money(T.sub)]];
    if (T.disc > 0) tr.push(['Discount', '-' + money(T.disc)]);
    if (num(S.tax.rate)) tr.push([(S.tax.label || 'Tax') + ' (' + num(S.tax.rate) + '%)', money(T.tax)]);
    if (T.ship) tr.push(['Shipping', money(T.ship)]);
    if (!isQuote && T.paid > 0) { tr.push(['Total', money(T.total)]); tr.push(['Amount paid', '-' + money(T.paid)]); }
    var big = [isQuote ? 'Total' : S.doc.type === 'Receipt' ? 'Total paid' : 'Balance due', money(isQuote || S.doc.type === 'Receipt' ? T.total : T.due)];
    var trows = tr.map(function (r) { return new D.TableRow({ children: [cell([P(r[0], { c: '6B726E' })], { borders: NB }), cell([P(r[1], { a: 'right' })], { borders: NB })] }); });
    trows.push(new D.TableRow({ children: [cell([P(big[0], { b: 1, c: ON })], { fill: C, borders: NB }), cell([P(big[1], { b: 1, size: 12, c: ON, a: 'right' })], { fill: C, borders: NB })] }));
    kids.push(P('', { after: 120 }));
    kids.push(new D.Table({ width: { size: 100, type: D.WidthType.PERCENTAGE }, borders: NB, rows: [new D.TableRow({ children: [cell([P(S.stamp || '', { b: 1, size: 20, c: S.stamp === 'PAID' ? '0F9D58' : 'D93025' })], { w: 55, borders: NB }), cell([new D.Table({ width: { size: 100, type: D.WidthType.PERCENTAGE }, borders: NB, rows: trows })], { w: 45, borders: NB })] })] }));
    kids.push(P('', { after: 200 }));
    var pay = [S.pay.bank && 'Bank: ' + S.pay.bank, S.pay.title && 'Account title: ' + S.pay.title, S.pay.acct && 'Account no: ' + S.pay.acct, S.pay.iban && 'IBAN: ' + S.pay.iban, S.pay.other].filter(Boolean).join('\n');
    [['Payment details', pay], ['Notes', S.notes], ['Terms', S.terms]].forEach(function (b) { if (b[1]) { kids.push(P(b[0].toUpperCase(), { b: 1, size: 7.5, c: C, ls: 10 })); kids.push(P(b[1], { size: 9, c: '3D4440', after: 200 })); } });
    if (S.sig) {
      var sr = (S.sigW || 3) / (S.sigH || 1), sh = 50, sw = sh * sr; if (sw > 190) { sw = 190; sh = sw / sr; }
      kids.push(new D.Paragraph({ alignment: D.AlignmentType.RIGHT, children: [new D.ImageRun({ data: dataToBuf(S.sig), transformation: { width: sw, height: sh } })] }));
      kids.push(P('Authorised signature', { a: 'right', size: 8, c: '6B726E' }));
    }
    var P0 = PAPER[S.design.size] || PAPER.a4;
    var doc = new D.Document({
      creator: 'Digital Lineup Free Invoice Generator', title: (S.doc.type || 'Invoice') + ' ' + (S.doc.number || ''),
      sections: [{
        properties: { page: { size: { width: D.convertMillimetersToTwip(P0[0]), height: D.convertMillimetersToTwip(P0[1]) }, margin: { top: 1000, bottom: 1000, left: 1000, right: 1000 } } },
        footers: { default: new D.Footer({ children: [P('Made with the free invoice generator at digitallineup.com', { a: 'center', size: 7, c: '9AA19D' })] }) },
        children: kids
      }]
    });
    return D.Packer.toBlob(doc);
  }

  /* ---------------- UI binding ---------------- */
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  function getp(o, p) { return p.split('.').reduce(function (a, k) { return a == null ? a : a[k]; }, o); }
  function setp(o, p, v) { var ks = p.split('.'), last = ks.pop(); ks.reduce(function (a, k) { if (a[k] == null) a[k] = {}; return a[k]; }, o)[last] = v; }
  function fill() {
    $$('[data-k]').forEach(function (el) {
      var v = getp(S, el.dataset.k);
      if (el.type === 'checkbox') el.checked = !!v; else el.value = v == null ? '' : v;
    });
    $$('.inv-tpl button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.tpl === S.design.tpl); });
    $$('.inv-sw button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.c.toLowerCase() === String(S.design.color).toLowerCase()); });
    $('#inv-color').value = S.design.color;
    $('#inv-logo-prev').innerHTML = S.logo ? '<img src="' + S.logo + '" alt="Your logo">' : '';
    $('#inv-logo-box').classList.toggle('has', !!S.logo);
    $('#inv-sig-prev').innerHTML = S.sig ? '<img src="' + S.sig + '" alt="Your signature">' : '';
    $('#inv-sig-box').classList.toggle('has', !!S.sig);
    $('#inv-sample').hidden = !S.sample;
    dueSync(false);
    items();
  }
  function items() {
    var box = $('#inv-items');
    box.innerHTML = S.items.map(function (it, i) {
      return '<div class="it" data-i="' + i + '"><div class="it-d"><label><span class="sr">Item ' + (i + 1) + ' description</span><input data-f="d" value="' + esc(it.d || '') + '" placeholder="Item or service" maxlength="160"></label>' +
        '<label><span class="sr">Item ' + (i + 1) + ' details</span><input data-f="det" class="det" value="' + esc(it.det || '') + '" placeholder="Details (optional)" maxlength="300"></label></div>' +
        '<label class="q"><span>Qty</span><input data-f="q" inputmode="decimal" value="' + esc(it.q) + '"></label>' +
        '<label class="p"><span>Rate</span><input data-f="p" inputmode="decimal" value="' + esc(it.p || '') + '" placeholder="0.00"></label>' +
        '<output>' + money(num(it.q) * num(it.p)) + '</output>' +
        '<button type="button" class="x" data-del="' + i + '" aria-label="Remove item ' + (i + 1) + '"' + (S.items.length < 2 ? ' disabled' : '') + '>&times;</button></div>';
    }).join('');
  }
  function dueSync(force) {
    var t = S.doc.terms, el = $('[data-k="doc.due"]');
    if (t !== 'custom' && t !== '0') {
      var d = new Date((S.doc.date || today()) + 'T00:00:00'); d.setDate(d.getDate() + parseInt(t, 10));
      if (!isNaN(d)) { S.doc.due = d.toISOString().slice(0, 10); if (el) el.value = S.doc.due; }
    }
    if (el) el.closest('label').hidden = t === '0';
    var lbl = $('#inv-due-lbl'); if (lbl) lbl.textContent = QUOTE[S.doc.type] ? 'Valid until' : 'Due date';
  }
  function touch() { if (S.sample) { S.sample = false; $('#inv-sample').hidden = true; } }

  var rT, ready = false;
  function render() {
    clearTimeout(rT);
    rT = setTimeout(function () {
      if (!ready) return;
      ensureFont(S.design.font).then(function () {
        var L = layout(measurer());
        $('#inv-pages').innerHTML = toSVG(L);
        var T = totals();
        $('#inv-sum').textContent = money(QUOTE[S.doc.type] || S.doc.type === 'Receipt' ? T.total : T.due);
        $$('#inv-items .it').forEach(function (row, i) { var it = S.items[i]; if (it) $('output', row).textContent = money(num(it.q) * num(it.p)); });
      });
    }, 60);
  }

  function bind() {
    var form = $('#inv');
    form.addEventListener('input', function (e) {
      var el = e.target;
      if (el.dataset.k) {
        var v = el.type === 'checkbox' ? el.checked : el.value;
        setp(S, el.dataset.k, v); touch();
        if (el.dataset.k === 'doc.terms' || el.dataset.k === 'doc.date' || el.dataset.k === 'doc.type') dueSync();
        if (el.dataset.k === 'doc.due') { S.doc.terms = 'custom'; $('[data-k="doc.terms"]').value = 'custom'; }
      } else if (el.dataset.f) {
        var i = +el.closest('.it').dataset.i; S.items[i][el.dataset.f] = el.value; touch();
      }
      save(); render();
    });
    form.addEventListener('change', function (e) { if (e.target.dataset.k === 'design.font' || e.target.dataset.k === 'design.size') render(); });
    form.addEventListener('click', function (e) {
      var d = e.target.closest('[data-del]');
      if (d) { S.items.splice(+d.dataset.del, 1); if (!S.items.length) S.items.push({ d: '', det: '', q: 1, p: 0 }); touch(); items(); save(); render(); }
    });
    $('#inv-add').addEventListener('click', function () { S.items.push({ d: '', det: '', q: 1, p: 0 }); touch(); items(); save(); render(); var ins = $$('#inv-items [data-f="d"]'); ins[ins.length - 1].focus(); });
    $$('.inv-tpl button').forEach(function (b) {
      b.addEventListener('click', function () { S.design.tpl = b.dataset.tpl; if (!S.fontPicked) S.design.font = TPL_DEFAULT_FONT[b.dataset.tpl]; fill(); save(); render(); });
    });
    $('[data-k="design.font"]').addEventListener('change', function () { S.fontPicked = true; save(); });
    $$('.inv-sw button').forEach(function (b) { b.addEventListener('click', function () { S.design.color = b.dataset.c; fill(); save(); render(); }); });
    $('#inv-color').addEventListener('input', function (e) { S.design.color = e.target.value; $$('.inv-sw button').forEach(function (b) { b.setAttribute('aria-pressed', 'false'); }); save(); render(); });
    // images
    function readImg(file, maxPx, cb) {
      if (!file) return;
      if (!/^image\/(png|jpe?g|webp)$/.test(file.type)) { alertMsg('Please use a PNG, JPG or WebP image.'); return; }
      if (file.size > 4 * 1024 * 1024) { alertMsg('That image is over 4 MB. Please use a smaller file.'); return; }
      var r = new FileReader();
      r.onload = function () {
        var im = new Image();
        im.onload = function () {
          var k = Math.min(1, maxPx / Math.max(im.width, im.height)), cv = document.createElement('canvas');
          cv.width = Math.round(im.width * k); cv.height = Math.round(im.height * k);
          cv.getContext('2d').drawImage(im, 0, 0, cv.width, cv.height);
          var jpg = file.type === 'image/jpeg';
          cb(cv.toDataURL(jpg ? 'image/jpeg' : 'image/png', .92), cv.width, cv.height);
        };
        im.src = r.result;
      };
      r.readAsDataURL(file);
    }
    $('#inv-logo').addEventListener('change', function (e) { readImg(e.target.files[0], 700, function (d, w, h) { S.logo = d; S.logoW = w; S.logoH = h; touch(); fill(); save(); render(); }); e.target.value = ''; });
    $('#inv-logo-rm').addEventListener('click', function () { S.logo = null; fill(); save(); render(); });
    $('#inv-sig').addEventListener('change', function (e) { readImg(e.target.files[0], 600, function (d, w, h) { S.sig = d; S.sigW = w; S.sigH = h; fill(); save(); render(); }); e.target.value = ''; });
    $('#inv-sig-rm').addEventListener('click', function () { S.sig = null; fill(); save(); render(); });
    sigPad();
    $('#inv-clear').addEventListener('click', function () { if (confirmBox()) { S = blank(); fill(); save(); render(); } });
    $('#inv-start').addEventListener('click', function () { S = blank(); fill(); save(); render(); $('[data-k="from.name"]').focus(); });
    $('#inv-dl-pdf').addEventListener('click', function () { download('pdf'); });
    $('#inv-dl-docx').addEventListener('click', function () { download('docx'); });
    $$('.inv-mtab button').forEach(function (b) {
      b.addEventListener('click', function () { document.body.dataset.invView = b.dataset.view; $$('.inv-mtab button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); window.scrollTo({ top: $('#inv').offsetTop - 70, behavior: 'smooth' }); });
    });
  }
  var clearArmed = 0;
  function confirmBox() {
    var b = $('#inv-clear');
    if (clearArmed) { clearArmed = 0; b.textContent = 'Clear all'; return true; }
    clearArmed = 1; b.textContent = 'Tap again to clear everything'; setTimeout(function () { clearArmed = 0; b.textContent = 'Clear all'; }, 3500); return false;
  }
  function alertMsg(m) { var el = $('#inv-msg'); el.textContent = m; el.hidden = false; clearTimeout(el._t); el._t = setTimeout(function () { el.hidden = true; }, 5000); }

  function sigPad() {
    var cv = $('#inv-pad'), ctx = cv.getContext('2d'), drawing = false, dirty = false, last;
    function size() { var r = cv.getBoundingClientRect(), dpr = window.devicePixelRatio || 1; cv.width = r.width * dpr; cv.height = r.height * dpr; ctx.scale(dpr, dpr); ctx.lineWidth = 2.2; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.strokeStyle = '#111'; }
    function pos(e) { var r = cv.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; }
    cv.addEventListener('pointerdown', function (e) { if (!cv.width) size(); drawing = true; dirty = true; last = pos(e); cv.setPointerCapture(e.pointerId); });
    cv.addEventListener('pointermove', function (e) { if (!drawing) return; var p = pos(e); ctx.beginPath(); ctx.moveTo(last.x, last.y); ctx.lineTo(p.x, p.y); ctx.stroke(); last = p; });
    cv.addEventListener('pointerup', function () { drawing = false; });
    $('#inv-pad-clear').addEventListener('click', function () { ctx.clearRect(0, 0, cv.width, cv.height); dirty = false; });
    $('#inv-pad-use').addEventListener('click', function () {
      if (!dirty) { alertMsg('Draw your signature in the box first.'); return; }
      // trim to the drawn area
      var w = cv.width, h = cv.height, d = ctx.getImageData(0, 0, w, h).data, x0 = w, y0 = h, x1 = 0, y1 = 0;
      for (var y = 0; y < h; y++) for (var x = 0; x < w; x++) if (d[(y * w + x) * 4 + 3] > 10) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
      var t = document.createElement('canvas'), pad = 6; t.width = x1 - x0 + pad * 2; t.height = y1 - y0 + pad * 2;
      t.getContext('2d').drawImage(cv, x0 - pad, y0 - pad, t.width, t.height, 0, 0, t.width, t.height);
      S.sig = t.toDataURL('image/png'); S.sigW = t.width; S.sigH = t.height;
      ctx.clearRect(0, 0, cv.width, cv.height); dirty = false;
      fill(); save(); render();
    });
    new ResizeObserver(function () { if (!dirty) size(); }).observe(cv);
  }

  /* ---------------- human check (Cloudflare Turnstile) ---------------- */
  var tsToken = '', tsAt = 0, tsWidget = null, tsWaiters = [], tsFailed = false;
  window.dlTsLoaded = function () {
    try {
      tsWidget = window.turnstile.render('#inv-ts', {
        sitekey: SITEKEY, appearance: 'interaction-only', action: 'invoice',
        callback: function (t) { tsToken = t; tsAt = Date.now(); tsWaiters.splice(0).forEach(function (f) { f(true); }); },
        'expired-callback': function () { tsToken = ''; },
        'error-callback': function () { tsFailed = true; tsWaiters.splice(0).forEach(function (f) { f(false); }); }
      });
    } catch (e) { tsFailed = true; }
  };
  function human(fresh) {
    return new Promise(function (res) {
      if (fresh && tsToken && Date.now() - tsAt > 240000) { tsToken = ''; try { window.turnstile.reset(tsWidget); } catch (e) {} }
      if (tsToken) return res(true);
      if (tsFailed || !window.turnstile) return res(!fresh); // never block a download because a script was blocked
      tsWaiters.push(res);
      setTimeout(function () { var i = tsWaiters.indexOf(res); if (i > -1) { tsWaiters.splice(i, 1); res(!fresh); } }, 12000);
    });
  }

  /* ---------------- download ---------------- */
  var busy = false, lastDl = 0;
  function fname(ext) { return ((S.doc.type || 'Invoice') + '-' + (S.doc.number || 'draft')).replace(/[^\w.-]+/g, '-').replace(/-+/g, '-') + '.' + ext; }
  function saveBlob(blob, name) {
    var a = document.createElement('a'), u = URL.createObjectURL(blob);
    a.href = u; a.download = name; document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(u); a.remove(); }, 4000);
  }
  function bump(n) { var m = String(n || '').match(/^(.*?)(\d+)(\D*)$/); if (!m) return n; var next = String(+m[2] + 1); while (next.length < m[2].length) next = '0' + next; return m[1] + next + m[3]; }
  function download(kind) {
    if (busy || Date.now() - lastDl < 1500) return;
    var hasItems = S.items.some(function (it) { return it.d && num(it.p); });
    if (!hasItems) { alertMsg('Add at least one item with a price before downloading.'); return; }
    busy = true;
    var btn = kind === 'pdf' ? $('#inv-dl-pdf') : $('#inv-dl-docx'), label = btn.innerHTML;
    btn.disabled = true; btn.textContent = 'Preparing...';
    var used = { number: S.doc.number, name: fname(kind) };
    human(false).then(function (ok) {
      if (!ok) throw new Error('human');
      return ensureFont(S.design.font);
    }).then(function () {
      if (kind === 'pdf') { var doc = toPDF(layout(measurer())); return doc.output('blob'); }
      return (window.docx ? Promise.resolve() : loadScript(A + 'docx-8.5.0.min.js')).then(toDOCX);
    }).then(function (blob) {
      saveBlob(blob, used.name);
      lastDl = Date.now();
      try { window.gtag && window.gtag('event', 'invoice_download', { format: kind, template: S.design.tpl }); } catch (e) {}
      S.doc.number = bump(S.doc.number); save(); fill(); render();
      done(used);
    }).catch(function (e) {
      alertMsg(e && e.message === 'human' ? 'We could not confirm you are human. Please refresh the page and try again.' : 'Something went wrong while creating the file. Please try again.');
    }).then(function () { busy = false; btn.disabled = false; btn.innerHTML = label; });
  }

  /* ---------------- after download: thank-you + opt-in ---------------- */
  function done(used) {
    var dlg = $('#inv-done');
    $('#inv-done-file').textContent = used.name;
    $('#inv-done-next').textContent = S.doc.number;
    $('#inv-optin').hidden = false; $('#inv-optin-ok').hidden = true;
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
    // move the human check into the form so the visitor sees it if a challenge is needed
    var slot = $('#inv-ts-slot'); if (slot && $('#inv-ts')) slot.appendChild($('#inv-ts'));
  }
  function optin() {
    var f = $('#inv-optin'), t0 = Date.now();
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = {}; new FormData(f).forEach(function (v, k) { d[k] = String(v).trim().slice(0, 200); });
      var err = $('#inv-optin-err'); err.textContent = '';
      if (!d.name || !d.contact) { err.textContent = 'Please add your name and a WhatsApp number or email.'; return; }
      if (!/@/.test(d.contact) && String(d.contact).replace(/\D/g, '').length < 10) { err.textContent = 'Please enter a valid WhatsApp number (with code) or email.'; return; }
      if (!f.consent.checked) { err.textContent = 'Please tick the box so we are allowed to contact you.'; return; }
      var b = $('button[type=submit]', f); b.disabled = true; b.textContent = 'Sending...';
      human(true).then(function (ok) {
        if (!ok) throw new Error('human');
        d.form = 'invoice_optin'; d.cf_token = tsToken; d.page = location.pathname; d.consent = 'yes'; d.tool_ms = Date.now() - t0;
        d.template = S.design.tpl; d.currency = S.cur;
        tsToken = ''; try { window.turnstile.reset(tsWidget); } catch (x) {}
        return fetch(LEADS, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(d) });
      }).then(function () {
        f.hidden = true; $('#inv-optin-ok').hidden = false; f.reset();
      }).catch(function (x) {
        err.textContent = x && x.message === 'human' ? 'Please complete the quick human check above, then send again.' : 'Could not send right now. Please message us on WhatsApp instead.';
      }).then(function () { b.disabled = false; b.textContent = 'Send'; });
    });
    $('#inv-done-close').addEventListener('click', function () { var dlg = $('#inv-done'); if (dlg.close) dlg.close(); else dlg.removeAttribute('open'); });
  }

  /* ---------------- boot ---------------- */
  S = load();
  if (!S.design.font || !FONTS[S.design.font]) S.design.font = 'inter';
  fill(); bind(); optin();
  loadScript(A + 'jspdf-2.5.2.min.js').then(function () { ready = true; render(); });
  // Turnstile loads after first interaction or 2.5s, so it never slows the first paint
  var tsLoaded = false;
  function loadTs() { if (tsLoaded) return; tsLoaded = true; var s = document.createElement('script'); s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?onload=dlTsLoaded&render=explicit'; s.async = true; s.onerror = function () { tsFailed = true; }; document.head.appendChild(s); }
  ['pointerdown', 'keydown', 'touchstart', 'scroll'].forEach(function (t) { addEventListener(t, loadTs, { once: true, passive: true }); });
  setTimeout(loadTs, 2500);
})();
