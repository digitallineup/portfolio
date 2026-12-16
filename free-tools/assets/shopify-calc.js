/* Shopify Profit Calculator, Digital Lineup. Runs fully in the browser. */
(function () {
  'use strict';
  var root = document.getElementById('sc');
  if (!root) return;

  /* Plan data: [monthly billing, yearly billing (per month), card %, card fixed fee]. Checked 16 Dec 2026 on Shopify's own pricing pages. */
  function plans(b, g, a) {
    return {
      basic: { name: 'Basic', m: b[0], y: b[1], card: b[2] || 0, fix: b[3] || 0, tp: 2 },
      grow: { name: 'Grow', m: g[0], y: g[1], card: g[2] || 0, fix: g[3] || 0, tp: 1 },
      advanced: { name: 'Advanced', m: a[0], y: a[1], card: a[2] || 0, fix: a[3] || 0, tp: 0.6 }
    };
  }
  var EU = function () { return plans([32, 24, 2, 0.25], [92, 69, 1.7, 0.25], [384, 289, 1.5, 0.25]); };
  var C = {
    PK: { name: 'Pakistan', flag: '🇵🇰', cur: 'PKR', sym: 'Rs ', dec: 0, sp: false, planCur: 'USD', fx: 277,
      plans: plans([25, 19], [65, 49], [399, 299]), gw: [2.5, 0], cod: 90, codFee: 1, tax: 'none', vat: 18, taxName: 'Sales tax', wht: true,
      d: { orders: 10, aov: 3999, cost: 800, ship: 400, pack: 100, ret: 30, retship: 150, ads: 3000, fixed: 140000 },
      note: 'Shopify Payments is not available in Pakistan, so Shopify adds its own 2% / 1% / 0.6% fee on top of your gateway or COD. Plans are billed in US dollars. Couriers and payment gateways withhold tax on every delivered order.' },
    US: { name: 'United States', flag: '🇺🇸', cur: 'USD', sym: '$', dec: 2, sp: true,
      plans: plans([39, 29, 2.9, 0.3], [105, 79, 2.7, 0.3], [399, 299, 2.5, 0.3]), gw: [2.9, 0.3], cod: 0, codFee: 0, tax: 'added', vat: 0, taxName: 'Sales tax',
      d: { orders: 10, aov: 60, cost: 18, ship: 7, pack: 1, ret: 8, retship: 7, ads: 120, fixed: 600 },
      note: 'Sales tax is set by each state and added on top at checkout, so it does not come out of your price. Premium and Amex cards cost more than the standard card rate used here.' },
    GB: { name: 'United Kingdom', flag: '🇬🇧', cur: 'GBP', sym: '£', dec: 2, sp: true,
      plans: plans([25, 19, 2, 0.25], [65, 49, 1.7, 0.25], [344, 259, 1.5, 0.25]), gw: [2.9, 0.3], cod: 0, codFee: 0, tax: 'none', vat: 20, taxName: 'VAT', thr: 90000,
      d: { orders: 10, aov: 45, cost: 13, ship: 4, pack: 0.8, ret: 8, retship: 4, ads: 90, fixed: 500 },
      note: 'UK prices shown to shoppers include VAT. Once you are VAT registered, 20% VAT comes out of every sale, so switch the tax setting to "included in my price".' },
    CA: { name: 'Canada', flag: '🇨🇦', cur: 'CAD', sym: 'C$', dec: 2, sp: true,
      plans: plans([49, 37, 2.8, 0.3], [132, 99, 2.6, 0.3], [517, 389, 2.4, 0.3]), gw: [2.9, 0.3], cod: 0, codFee: 0, tax: 'added', vat: 5, taxName: 'GST/HST', thr: 30000,
      d: { orders: 10, aov: 70, cost: 21, ship: 12, pack: 1.2, ret: 8, retship: 12, ads: 150, fixed: 700 },
      note: 'GST/HST is normally added on top at checkout and the rate depends on the province, so it does not come out of your price.' },
    AU: { name: 'Australia', flag: '🇦🇺', cur: 'AUD', sym: 'A$', dec: 2, sp: true,
      plans: plans([56, 42, 1.7, 0.3], [149, 114, 1.55, 0.3], [575, 431, 1.35, 0.3]), gw: [2.9, 0.3], cod: 0, codFee: 0, tax: 'none', vat: 10, taxName: 'GST', thr: 75000,
      d: { orders: 10, aov: 80, cost: 24, ship: 10, pack: 1.5, ret: 8, retship: 10, ads: 170, fixed: 800 },
      note: 'Australian prices include GST. Once you are GST registered, 10% GST comes out of every sale, so switch the tax setting to "included in my price".' },
    AE: { name: 'UAE', flag: '🇦🇪', cur: 'AED', sym: 'AED ', dec: 0, sp: true, planCur: 'USD', fx: 3.6725,
      plans: plans([32, 24, 2.9, 1], [92, 69, 2.8, 1], [399, 299, 2.7, 1]), gw: [2.9, 1], cod: 30, codFee: 0, tax: 'none', vat: 5, taxName: 'VAT', thr: 375000,
      d: { orders: 10, aov: 220, cost: 65, ship: 18, pack: 3, ret: 12, retship: 10, ads: 450, fixed: 3000 },
      note: 'Shopify Payments in the UAE is still rolling out. If your store does not have it yet, switch to "another gateway" and enter that gateway\'s rate. Plans are billed in US dollars.' },
    IN: { name: 'India', flag: '🇮🇳', cur: 'INR', sym: '₹', dec: 0, sp: false,
      plans: plans([1994, 1499], [7447, 5599], [30164, 22680]), gw: [2.36, 0], cod: 50, codFee: 0, tax: 'incl', vat: 18, taxName: 'GST',
      d: { orders: 10, aov: 1499, cost: 400, ship: 80, pack: 20, ret: 25, retship: 60, ads: 2500, fixed: 40000 },
      note: 'Shopify Payments is not available in India, so Shopify adds its own 2% / 1% / 0.6% fee on top of your gateway. The gateway rate here is a 2% fee plus 18% GST on that fee. Indian prices normally include GST; change the rate to match your product.' },
    DE: { name: 'Germany', flag: '🇩🇪', cur: 'EUR', sym: '€', dec: 2, sp: true, plans: EU(), gw: [2.9, 0.3], cod: 0, codFee: 0, tax: 'incl', vat: 19, taxName: 'VAT (MwSt)', eu: 1 },
    FR: { name: 'France', flag: '🇫🇷', cur: 'EUR', sym: '€', dec: 2, sp: true, plans: EU(), gw: [2.9, 0.3], cod: 0, codFee: 0, tax: 'incl', vat: 20, taxName: 'VAT (TVA)', eu: 1 },
    NL: { name: 'Netherlands', flag: '🇳🇱', cur: 'EUR', sym: '€', dec: 2, sp: true, plans: EU(), gw: [2.9, 0.3], cod: 0, codFee: 0, tax: 'incl', vat: 21, taxName: 'VAT (BTW)', eu: 1 },
    IE: { name: 'Ireland', flag: '🇮🇪', cur: 'EUR', sym: '€', dec: 2, sp: true, plans: EU(), gw: [2.9, 0.3], cod: 0, codFee: 0, tax: 'incl', vat: 23, taxName: 'VAT', eu: 1 },
    IT: { name: 'Italy', flag: '🇮🇹', cur: 'EUR', sym: '€', dec: 2, sp: true, plans: EU(), gw: [2.9, 0.3], cod: 0, codFee: 0, tax: 'incl', vat: 22, taxName: 'VAT (IVA)', eu: 1 },
    ES: { name: 'Spain', flag: '🇪🇸', cur: 'EUR', sym: '€', dec: 2, sp: true, plans: EU(), gw: [2.9, 0.3], cod: 0, codFee: 0, tax: 'incl', vat: 21, taxName: 'VAT (IVA)', eu: 1 },
    XX: { name: 'Other country', flag: '🌍', cur: 'USD', sym: '$', dec: 2, sp: false,
      plans: plans([39, 29, 2.9, 0.3], [105, 79, 2.7, 0.3], [399, 299, 2.5, 0.3]), gw: [2.9, 0.3], cod: 0, codFee: 0, tax: 'none', vat: 0, taxName: 'Sales tax / VAT',
      d: { orders: 10, aov: 60, cost: 18, ship: 7, pack: 1, ret: 10, retship: 7, ads: 120, fixed: 600 },
      note: 'Your country is not in the list yet, so nothing is prefilled from a local rate card. Work in US dollars or your own currency, pick how you take payments and enter your own plan price, gateway rate and tax. The maths is the same everywhere.' }
  };
  var EU_D = { orders: 10, aov: 55, cost: 16, ship: 6, pack: 1, ret: 10, retship: 6, ads: 110, fixed: 600 };
  var EU_NOTE = 'Prices shown to EU shoppers include VAT, so VAT comes out of every sale. If you reclaim VAT on your costs, enter your costs without VAT. Card rates differ slightly between EU countries, so check the rate in your Shopify admin. Selling to other EU countries above EUR 10,000 a year means charging the buyer\'s VAT rate.';
  Object.keys(C).forEach(function (k) { if (C[k].eu) { C[k].d = EU_D; C[k].note = EU_NOTE; } });
  var ORDER = ['PK', 'US', 'GB', 'CA', 'AU', 'AE', 'IN', 'DE', 'FR', 'NL', 'IE', 'IT', 'ES', 'XX'];

  /* ---------- the maths (pure) ---------- */
  function calc(s) {
    var c = C[s.country], p = c.plans[s.plan] || c.plans.basic;
    var N = s.orders * s.days, r = Math.min(Math.max(s.ret, 0), 100) / 100, D = N * (1 - r), R = N * r;
    var codS = Math.min(Math.max(s.cod, 0), 100) / 100;
    var price = s.aov + s.shipCharged;
    var gross = D * price;
    var vat = s.taxMode === 'incl' ? gross - gross / (1 + s.vat / 100) : 0;
    var net = gross - vat;
    var product = D * s.cost + R * s.cost * s.lost / 100;
    var delivery = N * s.ship, returns = R * s.retship, packaging = N * s.pack;
    var useSP = s.pay === 'sp' && c.sp;
    var cardPct = useSP ? p.card : s.gwPct, cardFix = useSP ? p.fix : s.gwFix;
    var cardOrders = N * (1 - codS);
    var cardFees = cardOrders * (price * cardPct / 100 + cardFix);
    var codFees = D * codS * (price * s.codFee / 100 + s.codFix);
    var tp = useSP ? 0 : p.tp;
    var shopFee = tp / 100 * (cardOrders * price + (s.tpOnCod ? D * codS * price : 0));
    var wInc = 0, wSales = 0;
    if (c.wht) {
      var rc = s.filer === 'n' ? 4 : 2, rd = s.filer === 'n' ? 2 : 1;
      wInc = gross * (codS * rc + (1 - codS) * rd) / 100;
      wSales = gross * s.stw / 100;
    }
    var planCost = (s.bill === 'm' ? p.m : p.y) * (c.planCur ? s.fx : 1);
    var ads = s.ads * s.days * (1 + s.adTax / 100);
    var fixed = s.fixed + s.apps;
    var costs = product + delivery + returns + packaging + cardFees + codFees + shopFee + wInc + wSales + planCost + ads + fixed;
    var profit = net - costs;
    var pre = profit + ads;
    var returnLeak = R * (s.ship + s.retship + s.pack) + R * s.cost * s.lost / 100 + (N ? ads * r : 0) + R * (1 - codS) * (price * cardPct / 100 + cardFix);
    return {
      N: N, D: D, R: R, price: price, gross: gross, vat: vat, net: net, product: product, delivery: delivery, returns: returns, packaging: packaging,
      cardFees: cardFees, codFees: codFees, shopFee: shopFee, wInc: wInc, wSales: wSales, planCost: planCost, ads: ads, fixed: fixed, costs: costs, profit: profit,
      margin: net ? profit / net : 0, perOrder: D ? profit / D : 0, cpa: N ? ads / N : 0, cpd: D ? ads / D : 0,
      roas: ads ? gross / ads : 0, roasMgr: ads ? N * price / ads : 0, beCpa: N ? pre / N : 0,
      beRoas: pre > 0 ? gross / pre : Infinity, beRoasMgr: pre > 0 ? N * price / pre : Infinity,
      returnLeak: returnLeak, useSP: useSP, tp: tp, cardPct: cardPct, cardFix: cardFix, days: s.days,
      shopifyTotal: planCost + shopFee + (useSP ? cardFees : 0)
    };
  }
  function solve(s, key, lo, hi) {
    var a = Object.assign({}, s), b = Object.assign({}, s);
    a[key] = lo; b[key] = hi;
    var fa = calc(a).profit, fb = calc(b).profit;
    if ((fa > 0) === (fb > 0)) return null;
    for (var i = 0; i < 60; i++) {
      var mid = (lo + hi) / 2, m = Object.assign({}, s); m[key] = mid;
      var fm = calc(m).profit;
      if ((fm > 0) === (fa > 0)) { lo = mid; fa = fm; } else { hi = mid; }
    }
    return (lo + hi) / 2;
  }
  root.__calc = calc; root.__C = C;

  /* ---------- state ---------- */
  var KEY = 'dl-shopify-calc-v1';
  var NUM = ['orders', 'days', 'aov', 'shipCharged', 'cost', 'ship', 'pack', 'ret', 'retship', 'lost', 'cod', 'codFee', 'codFix', 'gwPct', 'gwFix', 'fx', 'apps', 'fixed', 'ads', 'adTax', 'vat', 'stw'];
  var STR = ['country', 'pay', 'plan', 'bill', 'taxMode', 'filer'];
  var s = null;

  function defaults(code) {
    var c = C[code], d = c.d;
    return {
      country: code, orders: d.orders, days: 30, aov: d.aov, shipCharged: 0, cost: d.cost, ship: d.ship, pack: d.pack, ret: d.ret, retship: d.retship, lost: 0,
      cod: c.cod, codFee: c.codFee, codFix: 0, pay: c.sp ? 'sp' : 'gw', gwPct: c.gw[0], gwFix: c.gw[1], tpOnCod: !c.sp, plan: 'basic', bill: 'y', fx: c.fx || 1,
      apps: 0, fixed: d.fixed, ads: d.ads, adTax: 0, taxMode: c.tax, vat: c.vat, filer: 'y', stw: c.wht ? 2 : 0
    };
  }
  function clean(o) {
    if (!o || !C[o.country]) return null;
    var base = defaults(o.country);
    NUM.forEach(function (k) { var v = parseFloat(o[k]); if (isFinite(v) && v >= 0 && v < 1e12) base[k] = v; });
    STR.forEach(function (k) { if (typeof o[k] === 'string' && o[k].length < 12) base[k] = o[k]; });
    if (typeof o.tpOnCod === 'boolean') base.tpOnCod = o.tpOnCod; else if (o.tpOnCod === '1' || o.tpOnCod === '0') base.tpOnCod = o.tpOnCod === '1';
    if (!C[base.country].plans[base.plan]) base.plan = 'basic';
    if (['none', 'incl', 'added'].indexOf(base.taxMode) < 0) base.taxMode = 'none';
    if (base.days < 1) base.days = 30;
    return base;
  }
  function load() {
    var h = location.hash.replace(/^#/, '');
    if (h.indexOf('c=') === 0 || h.indexOf('&') > 0) {
      var o = {};
      h.split('&').forEach(function (kv) { var i = kv.indexOf('='); if (i > 0) o[kv.slice(0, i)] = decodeURIComponent(kv.slice(i + 1)); });
      o.country = (o.c || '').toUpperCase();
      var cl = clean(o); if (cl) return cl;
    }
    var m = h.match(/^([a-z]{2})$/i);
    if (m && C[m[1].toUpperCase()]) return defaults(m[1].toUpperCase());
    try { var st = clean(JSON.parse(localStorage.getItem(KEY) || 'null')); if (st) { st.__saved = true; return st; } } catch (e) {}
    return null;
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }

  /* ---------- helpers ---------- */
  function $(q, el) { return (el || root).querySelector(q); }
  function $$(q, el) { return Array.prototype.slice.call((el || root).querySelectorAll(q)); }
  function money(v, forceDec) {
    var c = C[s.country], neg = v < 0, a = Math.abs(v);
    var dec = forceDec != null ? forceDec : (c.dec && a < 1000 ? 2 : 0);
    var t = a.toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec });
    return (neg ? '-' : '') + c.sym + t;
  }
  function pct(v, d) { return (v * 100).toFixed(d == null ? 1 : d) + '%'; }
  function x(v) { return isFinite(v) ? v.toFixed(2) + 'x' : 'n/a'; }
  function set(id, txt) { var el = document.getElementById(id); if (el) el.textContent = txt; }
  function esc(t) { return String(t).replace(/[&<>"]/g, function (ch) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]; }); }

  /* ---------- country picker ---------- */
  var pick = $('#sc-countries');
  ORDER.forEach(function (k) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'sc-c'; b.setAttribute('data-c', k); b.setAttribute('aria-pressed', 'false');
    b.innerHTML = '<span class="fl" aria-hidden="true">' + C[k].flag + '</span><span>' + esc(C[k].name) + '</span>';
    pick.appendChild(b);
  });
  pick.addEventListener('click', function (e) {
    var b = e.target.closest('button[data-c]'); if (!b) return;
    var first = !s;
    s = defaults(b.getAttribute('data-c'));
    paint(); render(); save();
    if (first || window.innerWidth < 900) { var t = $('#sc-work'); if (t) t.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });

  /* ---------- paint inputs from state ---------- */
  function paint() {
    var c = C[s.country];
    root.setAttribute('data-on', '1');
    $$('.sc-c').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-c') === s.country ? 'true' : 'false'); });
    $$('[data-k]').forEach(function (el) {
      var k = el.getAttribute('data-k');
      if (el.type === 'checkbox') el.checked = !!s[k];
      else if (document.activeElement !== el) el.value = s[k];
    });
    $$('[data-cur]').forEach(function (el) { el.textContent = c.sym.trim(); });
    $$('[data-seg]').forEach(function (g) {
      var k = g.getAttribute('data-seg');
      $$('button', g).forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-v')) === String(s[k]) ? 'true' : 'false'); });
    });
    set('sc-cname', c.name); set('sc-cnote', c.note);
    $$('[data-tax]').forEach(function (el) { el.textContent = c.taxName; });
    $$('[data-show]').forEach(function (el) {
      var cond = el.getAttribute('data-show'), ok = true;
      if (cond === 'sp') ok = c.sp; else if (cond === 'wht') ok = !!c.wht; else if (cond === 'fx') ok = !!c.planCur;
      el.hidden = !ok;
    });
  }
  function dyn(r) {
    var c = C[s.country];
    var gw = !(s.pay === 'sp' && c.sp);
    $$('[data-if]').forEach(function (el) {
      var cond = el.getAttribute('data-if'), ok = true;
      if (cond === 'gw') ok = gw; else if (cond === 'cod') ok = s.cod > 0; else if (cond === 'card') ok = s.cod < 100;
      else if (cond === 'vat') ok = s.taxMode === 'incl'; else if (cond === 'codgw') ok = gw && s.cod > 0;
      var sh = el.getAttribute('data-show');
      if (sh === 'sp' && !c.sp) ok = false;
      el.hidden = !ok;
    });
    var p = c.plans[s.plan], pc = c.planCur || c.cur;
    var sym = c.planCur ? '$' : c.sym;
    var hint = p.name + ' is ' + sym + (s.bill === 'm' ? p.m : p.y).toLocaleString('en-US') + ' a month' + (s.bill === 'm' ? ' billed monthly' : ' billed yearly') + (c.planCur ? ' (' + pc + '), about ' + money(r.planCost, 0) : '') + '. ';
    hint += r.useSP ? 'Card rate ' + p.card + '% + ' + c.sym + p.fix.toFixed(2) + ' with Shopify Payments.' : 'Shopify adds ' + p.tp + '% on orders not paid through Shopify Payments.';
    set('sc-planhint', hint);
  }

  /* ---------- render results ---------- */
  function row(label, v, cls) { return '<li' + (cls ? ' class="' + cls + '"' : '') + '><span>' + esc(label) + '</span><b>' + (v < 0 ? '' : '-') + money(Math.abs(v)) + '</b></li>'; }
  function render() {
    if (!s) return;
    var c = C[s.country], r = calc(s);
    dyn(r);
    var good = r.profit >= 0;
    root.setAttribute('data-state', good ? 'good' : 'bad');
    set('sc-profit', money(r.profit, 0));
    set('sc-profit-day', money(r.profit / r.days, 0) + ' a day');
    set('sc-verdict', r.N === 0 ? 'Add your daily orders to start.' : good
      ? 'You keep ' + c.sym + (r.margin * 100).toFixed(1) + ' of every ' + c.sym + '100 you sell.'
      : 'You lose ' + c.sym + Math.abs(r.margin * 100).toFixed(1) + ' on every ' + c.sym + '100 you sell.');
    set('sc-margin', pct(r.margin)); set('sc-per', money(r.perOrder));
    set('sc-roas', x(r.roas)); set('sc-beroas', x(r.beRoas));
    set('sc-cpa', money(r.cpa)); set('sc-becpa', money(Math.max(r.beCpa, 0)));
    set('sc-mbar-v', money(r.profit, 0));
    set('sc-flow-placed', Math.round(r.N).toLocaleString('en-US'));
    set('sc-flow-deliv', Math.round(r.D).toLocaleString('en-US'));
    set('sc-flow-ret', Math.round(r.R).toLocaleString('en-US'));
    set('sc-flow-rev', money(r.gross, 0));

    /* ROAS truth */
    var rt = $('#sc-roastruth');
    if (r.ads > 0 && r.R > 0) {
      rt.hidden = false;
      rt.innerHTML = 'Ads Manager counts every order placed, so it will show about <b>' + x(r.roasMgr) + '</b>. After returns your real ROAS is <b>' + x(r.roas) + '</b>. You need Ads Manager to show at least <b>' + x(r.beRoasMgr) + '</b> to break even.';
    } else rt.hidden = true;

    /* waterfall list */
    var L = '<li class="sale"><span>Sales from delivered orders</span><b>' + money(r.gross) + '</b></li>';
    if (r.vat) L += row(c.taxName + ' inside your prices', r.vat);
    L += row('Product cost', r.product) + row('Delivery (every order shipped)', r.delivery);
    if (r.returns) L += row('Return shipping', r.returns);
    if (r.packaging) L += row('Packaging', r.packaging);
    if (r.cardFees) L += row(r.useSP ? 'Card fees (Shopify Payments)' : 'Card fees (gateway)', r.cardFees);
    if (r.codFees) L += row('COD fees', r.codFees);
    if (r.shopFee) L += row('Shopify ' + r.tp + '% transaction fee', r.shopFee);
    if (r.wSales) L += row('Sales tax withheld', r.wSales);
    if (r.wInc) L += row('Income tax withheld', r.wInc);
    L += row('Shopify plan', r.planCost) + row('Ad spend', r.ads);
    if (r.fixed) L += row('Apps and fixed costs', r.fixed);
    L += '<li class="tot"><span>Net profit</span><b>' + money(r.profit) + '</b></li>';
    $('#sc-list').innerHTML = L;

    /* bar */
    var segs = [
      ['Product', r.product, '#0b5d33'], ['Shipping & returns', r.delivery + r.returns + r.packaging, '#12804a'], ['Ads', r.ads, '#00d24c'],
      ['Fees', r.cardFees + r.codFees + r.shopFee + r.planCost, '#7be6a2'], ['Tax', r.vat + r.wInc + r.wSales, '#c9cfc6'], ['Fixed', r.fixed, '#8a968f']
    ];
    if (r.profit > 0) segs.push(['Profit', r.profit, '#ffffff']);
    var tot = segs.reduce(function (a, b) { return a + Math.max(b[1], 0); }, 0) || 1, bar = '', leg = '';
    segs.forEach(function (g) {
      if (g[1] <= 0) return;
      var w = g[1] / tot * 100;
      bar += '<i data-w="' + w.toFixed(2) + '" data-c="' + g[2] + '" title="' + esc(g[0]) + '"></i>';
      leg += '<span><i data-c="' + g[2] + '"></i>' + esc(g[0]) + ' ' + w.toFixed(0) + '%</span>';
    });
    $('#sc-bar').innerHTML = bar; $('#sc-leg').innerHTML = leg;
    $$('#sc-bar i,#sc-leg i').forEach(function (i) { if (i.getAttribute('data-w')) i.style.width = i.getAttribute('data-w') + '%'; i.style.background = i.getAttribute('data-c'); });

    /* break-evens */
    var beR = solve(s, 'ret', 0, 100), beA = solve(s, 'aov', 0, Math.max(s.aov * 20, 100));
    set('sc-beret', beR == null ? (good ? 'Never at this spend' : 'Losing at any rate') : beR.toFixed(1) + '%');
    set('sc-beaov', beA == null ? 'n/a' : money(beA));
    set('sc-leak', money(r.returnLeak, 0));

    /* sensitivity */
    var steps = [-10, -5, 0, 5, 10, 20], T = '';
    steps.forEach(function (d) {
      var rr = s.ret + d; if (rr < 0 || rr > 95) return;
      var t = Object.assign({}, s); t.ret = rr; var pr = calc(t).profit;
      T += '<tr' + (d === 0 ? ' class="now"' : '') + '><td>' + rr.toFixed(0) + '%' + (d === 0 ? ' <em>you</em>' : '') + '</td><td class="' + (pr < 0 ? 'neg' : '') + '">' + money(pr, 0) + '</td></tr>';
    });
    $('#sc-sens').innerHTML = T;

    /* plan compare */
    var best = null, rows = [];
    ['basic', 'grow', 'advanced'].forEach(function (k) {
      var t = Object.assign({}, s); t.plan = k; var q = calc(t);
      rows.push([k, c.plans[k].name, q]); if (!best || q.profit > best[2].profit) best = rows[rows.length - 1];
    });
    var P = '';
    rows.forEach(function (w) {
      P += '<button type="button" data-plan="' + w[0] + '" class="' + (w === best ? 'best ' : '') + (w[0] === s.plan ? 'on' : '') + '"><span>' + w[1] + (w === best ? ' <em>cheapest for you</em>' : '') + '</span><b>' + money(w[2].shopifyTotal, 0) + '</b><small>Shopify takes per month</small></button>';
    });
    $('#sc-plans').innerHTML = P;

    /* tax threshold notice */
    var th = $('#sc-thr');
    if (c.thr && s.taxMode !== 'incl' && r.gross * 365 / r.days > c.thr) {
      th.hidden = false;
      th.textContent = 'At this pace you sell about ' + money(r.gross * 365 / r.days, 0) + ' a year, above the ' + c.taxName + ' registration threshold of ' + money(c.thr, 0) + '. Once registered, ' + c.taxName + ' comes out of your price. Switch the tax setting to see the difference.';
    } else th.hidden = true;

    /* insight + CTA */
    var buckets = [
      ['ads', r.ads], ['ret', r.returnLeak], ['product', r.product], ['fixed', r.fixed + r.planCost]
    ].sort(function (a, b) { return b[1] - a[1]; });
    var top = buckets[0][0], ins = '', cta = ['/website-design-agency/', 'See how we build stores'];
    if (!good && r.beCpa <= 0) { ins = 'Even with free traffic this product loses money. The price is too low for its costs. Raise the order value with bundles or a higher price before spending on ads.'; }
    else if (top === 'ret' || (s.ret >= 20 && r.returnLeak > r.ads * 0.6)) { ins = 'Returns are costing you about ' + money(r.returnLeak, 0) + ' a month in wasted shipping, packaging and ad spend. Honest product photos, clear sizing and an order confirmation step usually cut this fastest.'; cta = ['/product-photography/', 'See our product photography']; }
    else if (top === 'ads') { ins = 'Ads are your biggest cost at ' + money(r.cpa) + ' per order. You can afford up to ' + money(Math.max(r.beCpa, 0)) + '. Better creative and a faster store lower this more than a bigger budget does.'; cta = ['/meta-ads-agency/', 'See our Meta ads results']; }
    else if (top === 'product') { ins = 'Product cost takes the biggest share. Bundles, upsells and a higher average order value raise profit without raising ad spend.'; }
    else { ins = 'Fixed costs are the biggest share at this volume. More orders at the same ad cost per order is what moves this.'; cta = ['/meta-ads-agency/', 'See our Meta ads results']; }
    set('sc-insight', ins);
    var a = $('#sc-cta'); a.href = cta[0]; a.firstChild.nodeValue = cta[1] + ' ';
    var sum = summary(r);
    $('#sc-wa').href = 'https://wa.me/923009590042?text=' + encodeURIComponent('Hi Digital Lineup, I ran your Shopify profit calculator and want help with my store.\n\n' + sum);
    root.__sum = sum;
  }
  function summary(r) {
    var c = C[s.country];
    return 'Shopify profit check (' + c.name + ')\n' + Math.round(r.N) + ' orders a month, ' + Math.round(r.D) + ' delivered, ' + s.ret + '% returns\nSales: ' + money(r.gross, 0) + '\nNet profit: ' + money(r.profit, 0) + ' (' + pct(r.margin) + ')\nROAS: ' + x(r.roas) + ', break-even ROAS: ' + x(r.beRoas) + '\nCost per order: ' + money(r.cpa) + ', break-even: ' + money(Math.max(r.beCpa, 0));
  }

  /* ---------- events ---------- */
  root.addEventListener('input', function (e) {
    var el = e.target, k = el.getAttribute && el.getAttribute('data-k'); if (!k || !s) return;
    if (el.type === 'checkbox') s[k] = el.checked;
    else if (NUM.indexOf(k) >= 0) { var v = parseFloat(el.value); s[k] = isFinite(v) && v >= 0 ? v : 0; }
    else s[k] = el.value;
    $$('[data-k="' + k + '"]').forEach(function (o) { if (o !== el && o.type !== 'checkbox') o.value = s[k]; });
    render(); save();
  });
  root.addEventListener('click', function (e) {
    if (!s) return;
    var b = e.target.closest('[data-seg] button');
    if (b) { s[b.parentNode.getAttribute('data-seg')] = b.getAttribute('data-v'); paint(); render(); save(); return; }
    var p = e.target.closest('[data-plan]');
    if (p) { s.plan = p.getAttribute('data-plan'); paint(); render(); save(); return; }
    var act = e.target.closest('[data-act]'); if (!act) return;
    var a = act.getAttribute('data-act');
    if (a === 'reset') { s = defaults(s.country); paint(); render(); save(); }
    if (a === 'copy' || a === 'link') {
      var txt = root.__sum + '\n\nMade with the free Shopify profit calculator: https://digitallineup.com/free-tools/shopify-profit-calculator/';
      if (a === 'link') {
        var q = ['c=' + s.country.toLowerCase()];
        var base = defaults(s.country);
        NUM.concat(STR).forEach(function (k) { if (k !== 'country' && String(s[k]) !== String(base[k])) q.push(k + '=' + encodeURIComponent(s[k])); });
        if (s.tpOnCod !== base.tpOnCod) q.push('tpOnCod=' + (s.tpOnCod ? 1 : 0));
        txt = location.origin + location.pathname + '#' + q.join('&');
      }
      var done = function () { var o = act.textContent; act.textContent = 'Copied'; setTimeout(function () { act.textContent = o; }, 1600); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, function () {});
      else { var ta = document.createElement('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); done(); } catch (er) {} document.body.removeChild(ta); }
    }
  });

  /* mobile bar hides while results are on screen */
  var mbar = document.getElementById('sc-mbar'), res = document.getElementById('sc-res');
  if (mbar && res && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (en) { mbar.setAttribute('data-hide', en[0].isIntersecting ? '1' : '0'); }, { threshold: 0.08 }).observe(res);
  }

  /* ---------- start ---------- */
  s = load();
  if (s) { delete s.__saved; paint(); render(); }
})();
