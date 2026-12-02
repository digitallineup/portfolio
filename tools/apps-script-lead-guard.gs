/**
 * Digital Lineup lead guard (server side).
 *
 * HOW TO INSTALL (2 minutes):
 * 1. Open the "Digital Lineup Website Leads" sheet > Extensions > Apps Script.
 * 2. In the existing code, rename the line   function doPost(e) {   to   function doPostReal(e) {
 * 3. Paste this whole file BELOW the existing code. Save.
 * 4. Deploy > Manage deployments > pencil (edit) on the current web app > Version: "New version" > Deploy.
 *    The web app URL stays the same, so the website needs no change.
 *
 * WHAT IT DOES
 * - Every real form on digitallineup.com now sends a page token (_k) and timing (_ms).
 *   Bots that post straight to this URL (how the 23 Oct "JamesBic / Nokia" and
 *   25 Oct "realegkl / AliExpress" leads came in) do not have it.
 * - Spam goes to a "Spam" tab with the reason. No email alert, no row in Leads,
 *   so it never reaches the team or any ad pixel / offline conversion upload.
 * - Real leads pass straight through to your existing doPostReal(e), unchanged.
 */
var DL_TOKEN = 'dl7k2026';

function doPost(e) {
  var d = {};
  try { d = JSON.parse((e && e.postData && e.postData.contents) || '{}'); } catch (err) { d = {}; }
  if (d.form === 'invoice_optin') return dlToolOptin_(d);
  var why = dlSpamReason_(d);
  if (why) {
    dlLogSpam_(d, why);
    return ContentService.createTextOutput('ok');
  }
  return doPostReal(e);
}

function dlSpamReason_(d) {
  if (d._honey) return 'honeypot';
  if (d._k !== DL_TOKEN) return 'no page token (posted directly, not from the website)';
  if (Number(d._ms || 0) < 3000) return 'submitted too fast';
  if (d._spam === 'likely') return 'pattern: ' + (d._flags || '');
  var digits = String(d.phone || '').replace(/\D/g, '').length;
  if (d.phone && (digits < 10 || digits > 15)) return 'invalid phone';
  // Same email more than 3 times in an hour = flood
  var key = 'dl_' + String(d.email || '').toLowerCase();
  var c = CacheService.getScriptCache(), n = Number(c.get(key) || 0) + 1;
  c.put(key, String(n), 3600);
  if (n > 3) return 'flood';
  return '';
}

function dlLogSpam_(d, why) {
  var ss = SpreadsheetApp.getActive() || SpreadsheetApp.openById('1LVpvLL6hXSzlfrYPeBB-c3m-hWDoBUkDojoMo7UDAts');
  var sh = ss.getSheetByName('Spam') || ss.insertSheet('Spam');
  if (sh.getLastRow() === 0) sh.appendRow(['Received (PKT)', 'Reason', 'Name', 'Email', 'Phone', 'Business', 'Page', 'Raw']);
  sh.appendRow([Utilities.formatDate(new Date(), 'Asia/Karachi', 'yyyy-MM-dd HH:mm:ss'), why,
    d.name || '', d.email || '', d.phone || '', d.business || '', d.page || '', JSON.stringify(d).slice(0, 1500)]);
}


/* ------------------------------------------------------------------
 * FREE TOOLS OPT-IN (Dec 2026): /free-tools/invoice-generator/
 *
 * ONE-TIME SETUP (Ali, 3 minutes):
 * 1. Cloudflare dashboard > Application security > Turnstile > "Digital Lineup Free Tools"
 *    > copy the SECRET key (not the site key).
 * 2. In this Apps Script: Project Settings (gear icon) > Script properties > Add script property
 *      Property: TURNSTILE_SECRET     Value: <paste the secret key>
 *    Save. The key lives only here, never on the website or in GitHub.
 * 3. Deploy > Manage deployments > edit the current web app > Version: New version > Deploy.
 *
 * WHAT IT DOES
 * - Only visitors who ticked the consent box after downloading an invoice reach this.
 * - Every opt-in must carry a fresh Cloudflare Turnstile token, checked with Cloudflare
 *   server to server. Bots and scripts posting straight to this URL are dropped into "Spam".
 * - Honeypot, page token, timing and per-contact flood limits still apply.
 * - Clean opt-ins go to a "Tool Leads" tab (invoice contents are never sent, only the
 *   contact details the visitor chose to give) and an email alert goes to ali@.
 * ------------------------------------------------------------------ */
var DL_ALERT_TO = 'ali@digitallineup.com';

function dlToolOptin_(d) {
  var why = '';
  if (d._honey) why = 'honeypot';
  else if (d._k !== DL_TOKEN) why = 'no page token';
  else if (d.consent !== 'yes') why = 'no consent';
  else if (!d.name || !d.contact) why = 'missing name or contact';
  else if (!dlTurnstileOk_(d.cf_token)) why = 'failed Cloudflare human check';
  else {
    var key = 'dlt_' + String(d.contact).toLowerCase().replace(/\s/g, '');
    var c = CacheService.getScriptCache(), n = Number(c.get(key) || 0) + 1;
    c.put(key, String(n), 21600);
    if (n > 2) why = 'flood';
    var g = 'dlt_all', all = Number(c.get(g) || 0) + 1; c.put(g, String(all), 3600);
    if (all > 60) why = 'global rate limit';
  }
  if (why) { dlLogSpam_({ name: d.name, email: d.contact, business: d.business, page: d.page }, why); return ContentService.createTextOutput('ok'); }

  var ss = SpreadsheetApp.getActive() || SpreadsheetApp.openById('1LVpvLL6hXSzlfrYPeBB-c3m-hWDoBUkDojoMo7UDAts');
  var sh = ss.getSheetByName('Tool Leads') || ss.insertSheet('Tool Leads');
  if (sh.getLastRow() === 0) {
    sh.appendRow(['Received (PKT)', 'Tool', 'Name', 'Business', 'WhatsApp / email', 'City', 'Industry', 'Template used', 'Currency', 'Consent', 'Status']);
    sh.setFrozenRows(1);
  }
  var row = [Utilities.formatDate(new Date(), 'Asia/Karachi', 'yyyy-MM-dd HH:mm:ss'), 'Invoice generator',
    d.name, d.business, d.contact, d.city, d.industry, d.template, d.currency, 'Yes (ticked)', 'New'].map(dlCell_);
  sh.appendRow(row);
  try {
    MailApp.sendEmail(DL_ALERT_TO, 'New tool lead: ' + dlCell_(d.business || d.name),
      'Someone used the free invoice generator and asked for a brand review.\n\n' +
      'Name: ' + dlCell_(d.name) + '\nBusiness: ' + dlCell_(d.business) + '\nWhatsApp / email: ' + dlCell_(d.contact) +
      '\nCity: ' + dlCell_(d.city) + '\nIndustry: ' + dlCell_(d.industry) + '\n\nSheet: ' + ss.getUrl() + '#gid=' + sh.getSheetId());
  } catch (err) {}
  return ContentService.createTextOutput('ok');
}

function dlTurnstileOk_(token) {
  var secret = PropertiesService.getScriptProperties().getProperty('TURNSTILE_SECRET');
  if (!secret || !token) return false;
  try {
    var r = UrlFetchApp.fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
      method: 'post', muteHttpExceptions: true, payload: { secret: secret, response: String(token) }
    });
    var j = JSON.parse(r.getContentText() || '{}');
    return j.success === true && (!j.hostname || /(^|\.)digitallineup\.com$/.test(j.hostname));
  } catch (err) { return false; }
}

// Stops "formula injection": a value starting with = + - @ would run as a formula in Sheets.
function dlCell_(v) {
  v = String(v == null ? '' : v).slice(0, 200);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}
