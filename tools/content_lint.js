/* SCAITECHS content lint v1.0 (12 Dec 2026) - deterministic style, AI-trace and SEO/metadata checker.
 * No AI, no key, no account, no cost. One file for two hosts:
 *   - Node (GitHub Actions):  node tools/content_lint.js <file> [--kind article|video_script|youtube_description|linkedin] [--json out.json]
 *   - Google Apps Script:     paste as Lint.gs; call scaitechsLint(text, kind) -> {verdict, issues, stats}
 * Optional private deny list: a plain text file (one name per line) passed with --deny <file> in Node,
 * or as the third argument in Apps Script. No client names are kept in this file.
 * Verdict: GREEN when there is no HIGH and no MEDIUM issue.
 * Provided as internal tooling without warranty. SCAITECHS LTD. */

var LINT_VERSION = 'content_lint v1.0';

var LINT_RULES = {
  americanToBritish: {
    'organization': 'organisation', 'organizations': 'organisations', 'organize': 'organise', 'organized': 'organised',
    'optimize': 'optimise', 'optimized': 'optimised', 'optimizing': 'optimising', 'optimization': 'optimisation',
    'analyze': 'analyse', 'analyzed': 'analysed', 'analyzing': 'analysing', 'color': 'colour', 'colors': 'colours',
    'behavior': 'behaviour', 'behaviors': 'behaviours', 'center': 'centre', 'centers': 'centres', 'favor': 'favour',
    'customize': 'customise', 'customized': 'customised', 'customization': 'customisation', 'prioritize': 'prioritise',
    'standardize': 'standardise', 'standardized': 'standardised', 'normalize': 'normalise', 'normalized': 'normalised',
    'synchronize': 'synchronise', 'synchronized': 'synchronised', 'minimize': 'minimise', 'maximize': 'maximise',
    'utilize': 'use', 'utilization': 'use', 'recognize': 'recognise', 'licensing': null, 
    'modeling': 'modelling', 'labeled': 'labelled', 'canceled': 'cancelled', 'traveling': 'travelling',
    'defense': 'defence', 'license': null, 'judgment': null, 'enrollment': 'enrolment', 'fulfill': 'fulfil'
  },
  aiTracePhrases: [
    'delve', 'delves', 'delving', "in today's fast-paced", 'fast-paced world', 'it is important to note',
    "it's important to note", 'in conclusion', 'tapestry', 'game-changer', 'game changer', 'unlock the power',
    'unlock the full potential', 'embark on', 'navigate the complexities', 'ever-evolving', 'ever evolving',
    'in the realm of', 'a testament to', 'seamlessly', 'look no further', 'whether you are a', "whether you're a",
    'let us dive', "let's dive", 'dive deep', 'deep dive into', 'at the end of the day', 'elevate your',
    'harness the power', 'revolutionize', 'revolutionise', 'cutting-edge', 'synergy', 'paradigm shift',
    'as an ai', 'i hope this helps', 'certainly!', 'great question'
  ],
  // product names that must never stand alone (criterion: product names in full)
  bareProduct: [
    { re: /(^|[^A-Za-z0-9_\-\/])MAS(?![A-Za-z0-9_])/g, fix: 'write "Maximo Application Suite"' },
    { re: /(^|[^A-Za-z0-9.])(?:v)?(7\.5|7\.6|7\.6\.1|8\.\d+|9\.0|9\.1|9\.2)(?![0-9.])/g, needs: /(Maximo|Suite|Manage|Evolution|version|BIRT|Db2|DB2|SQL Server|Oracle|Python|OpenShift|Java)[^.\n]{0,25}$/, fix: 'put the product before the version, e.g. "Maximo 7.6" or "Maximo Application Suite 9.2"' }
  ],
  claims: [
    { re: /\b\d{1,2}\+?\s+years?\s+(of\s+)?(experience|expertise|in the industry)/i, why: 'experience claim' },
    { re: /\b(decades|many years) of (experience|expertise)/i, why: 'experience claim' },
    { re: /\b(guarantee[sd]?|guaranteed results|100% success)\b/i, why: 'guarantee or promise of outcome' },
    { re: /[£$€]\s?\d/, why: 'price or rate' },
    { re: /\b(day rate|per day|discount)\b/i, why: 'price or rate wording' },
    { re: /\b(certified|accredited) (by|in)\b/i, why: 'certification claim' }
  ],
  disclaimer: /(general information|not (constitute )?professional advice|accepts no (responsibility|liability)|no responsibility)/i,
  minorWords: ['a', 'an', 'the', 'and', 'or', 'but', 'nor', 'of', 'to', 'in', 'for', 'on', 'with', 'at', 'by', 'from',
    'as', 'vs', 'via', 'per', 'into', 'over', 'up', 'is', 'it']
};

function scaitechsLint(text, kind, denyList) {
  kind = kind || 'article';
  var issues = [];
  var src = String(text || '').replace(/\r\n/g, '\n');
  var fm = {};
  var body = src;
  var m = src.match(/^---\n([\s\S]*?)\n---\n?/);
  if (m) {
    body = src.slice(m[0].length);
    m[1].split('\n').forEach(function (l) {
      var p = l.match(/^([A-Za-z_]+):\s*(.*)$/);
      if (p) fm[p[1].toLowerCase()] = p[2].replace(/^["']|["']$/g, '');
    });
  }
  var lines = body.split('\n');
  function add(sev, rule, loc, detail, fix) {
    issues.push({ severity: sev, rule: rule, location: String(loc).slice(0, 80), detail: detail, fix: fix || '' });
  }
  function lineOf(idx) { return body.slice(0, idx).split('\n').length; }
  var lower = body.toLowerCase();

  // 1. private deny list (confidentiality) - names come only from a private file, never stored here
  (denyList || []).forEach(function (name) {
    name = String(name).trim();
    if (!name || name.charAt(0) === '#') return;
    var esc = name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    var re = new RegExp('(^|[^A-Za-z0-9])' + esc + '(?![A-Za-z0-9])', name.length <= 4 ? 'g' : 'gi');
    var hit = re.exec(body);
    if (hit) add('HIGH', 'confidentiality', 'line ' + lineOf(hit.index), 'name on the private deny list', 'remove it or use a generic sector term');
  });

  // 2. bare product names and versions
  LINT_RULES.bareProduct.forEach(function (r) {
    var re = new RegExp(r.re.source, 'g'), h;
    while ((h = re.exec(body)) !== null) {
      var before = body.slice(Math.max(0, h.index - 40), h.index + 1);
      if (r.needs && r.needs.test(before)) continue;
      if (r.needs && /\d(\.\d+)*\s*(,|and|or)\s*v?$/.test(body.slice(Math.max(0, h.index - 15), h.index + 1).replace(/[^\w.,\s]/g, ''))) continue; // list: "Maximo 7.5, 7.6 and 9.2" 
      var ln = lineOf(h.index);
      if (/^\s*(```|    )/.test(lines[ln - 1] || '')) continue; // code
      add('MEDIUM', 'product_name', 'line ' + ln + ': ' + (lines[ln - 1] || '').trim(), 'bare "' + h[0].trim() + '"', r.fix);
    }
  });

  // 3. British spelling
  var us = LINT_RULES.americanToBritish;
  Object.keys(us).forEach(function (w) {
    if (!us[w]) return;
    var re = new RegExp('\\b' + w + '\\b', 'gi'), h, n = 0, first = -1;
    while ((h = re.exec(body)) !== null) { n++; if (first < 0) first = h.index; }
    if (n) add(n > 1 ? 'MEDIUM' : 'LOW', 'british_spelling', 'line ' + lineOf(first), '"' + w + '" used ' + n + ' time(s)', 'write "' + us[w] + '"');
  });

  // 4. AI traces
  var traces = [];
  LINT_RULES.aiTracePhrases.forEach(function (p) {
    var i = lower.indexOf(p);
    if (i >= 0) traces.push(p + ' (line ' + lineOf(i) + ')');
  });
  if (traces.length) add(traces.length >= 2 ? 'MEDIUM' : 'LOW', 'ai_trace', traces[0], traces.length + ' stock phrase(s): ' + traces.join('; '), 'rewrite in plain words');
  var words = (body.match(/[A-Za-z][A-Za-z'\-]*/g) || []).length;
  var dashes = (body.match(/—/g) || []).length;
  if (dashes && dashes * 1000 / Math.max(words, 1) > 3) add('MEDIUM', 'ai_trace', 'whole text', dashes + ' long dashes in ' + words + ' words', 'use commas, colons or full stops');
  else if (dashes) add('LOW', 'ai_trace', 'whole text', dashes + ' long dash(es)', 'house style avoids long dashes');
  var triads = (body.match(/\b\w+, \w+,? and \w+\b/g) || []).length;
  if (words > 300 && triads * 1000 / words > 6) add('LOW', 'ai_trace', 'whole text', triads + ' three-item lists', 'vary sentence rhythm');
  var sents = body.replace(/```[\s\S]*?```/g, '').split(/[.!?]\s+/).filter(function (s) { return s.split(/\s+/).length > 3; });
  var longS = sents.filter(function (s) { return s.split(/\s+/).length > 35; });
  if (longS.length) add('LOW', 'plain_english', '"' + longS[0].trim().split(/\s+/).slice(0, 8).join(' ') + '..."', longS.length + ' sentence(s) over 35 words', 'split them');
  var passive = (body.match(/\b(is|are|was|were|be|been|being)\s+\w+ed\b/gi) || []).length;
  if (sents.length > 10 && passive / sents.length > 0.4) add('LOW', 'plain_english', 'whole text', 'passive voice in about ' + Math.round(100 * passive / sents.length) + '% of sentences', 'prefer active voice');

  // 5. claims, prices, guarantees
  LINT_RULES.claims.forEach(function (c) {
    var re = new RegExp(c.re.source, c.re.flags.replace('g', '') + 'g'), h;
    while ((h = re.exec(body)) !== null) {
      if (/\b(not|no|never|without)\s+(a\s+|any\s+)?$/i.test(body.slice(Math.max(0, h.index - 14), h.index))) continue; // negated
      break;
    }
    if (h) add('HIGH', 'claims', 'line ' + lineOf(h.index) + ': "' + h[0] + '"', c.why, 'remove it');
  });

  // 6. headings in Title Case
  var minor = LINT_RULES.minorWords;
  var heads = lines.filter(function (l) { return /^#{1,3}\s+\S/.test(l); });
  if (fm.title) heads.unshift('# ' + fm.title);
  heads.forEach(function (h) {
    var t = h.replace(/^#+\s+/, '').replace(/[`*_]/g, '');
    var bad = t.split(/\s+/).filter(function (w, i) {
      var c = w.replace(/^[("'‘“]+|[)"'.,:;?!’”]+$/g, '');
      if (!c || !/^[a-z]/.test(c)) return false;
      return i === 0 || minor.indexOf(c.toLowerCase()) < 0;
    });
    if (bad.length) add('LOW', 'title_case', h.slice(0, 70), 'lower-case word(s): ' + bad.slice(0, 4).join(', '), 'use Title Case');
  });

  // 7. kind-specific: disclaimer, SEO and metadata
  if (kind === 'article') {
    if (!LINT_RULES.disclaimer.test(body)) add('HIGH', 'disclaimer', 'end of text', 'no disclaimer found', 'add the standard SCAITECHS disclaimer');
    var title = fm.title || ((lines.filter(function (l) { return /^#\s/.test(l); })[0] || '').replace(/^#\s+/, ''));
    var h1 = lines.filter(function (l) { return /^#\s/.test(l); }).length;
    if (!title) add('MEDIUM', 'seo', 'front matter', 'no title', 'add a title');
    else if (title.length > 65) add('LOW', 'seo', 'title', 'title is ' + title.length + ' characters; search results show about 60', 'shorten it or set a separate seo_title');
    if (h1 > 1) add('LOW', 'seo', 'headings', h1 + ' level-1 headings', 'keep one H1');
    var desc = fm.description || fm.meta_description || '';
    if (!desc) add('MEDIUM', 'seo', 'front matter', 'no meta description', 'add description: (120 to 160 characters)');
    else if (desc.length < 70 || desc.length > 165) add('LOW', 'seo', 'description', 'meta description is ' + desc.length + ' characters', 'aim for 120 to 160');
    if (fm.slug && !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(fm.slug)) add('LOW', 'seo', 'slug', 'slug "' + fm.slug + '" is not lower-case-hyphenated', 'fix the slug');
    if (words < 300) add('LOW', 'seo', 'whole text', 'only ' + words + ' words', 'articles under 300 words rank poorly');
    if (!/\]\((\/|https:\/\/(www\.)?scaitechs\.com)/.test(body)) add('LOW', 'seo', 'whole text', 'no internal link to another scaitechs.com page', 'link one related article or service');
  }
  if (kind === 'youtube_description') {
    var first = (lines.filter(function (l) { return l.trim(); })[0] || '');
    if (first.length > 150) add('LOW', 'seo', 'first line', 'first line is ' + first.length + ' characters; YouTube shows about 150 before "more"', 'front-load the key sentence');
    if (!/\b\d{1,2}:\d{2}\b/.test(body)) add('LOW', 'seo', 'whole text', 'no chapter timestamps', 'add 0:00 chapters');
    if (!/scaitechs\.com/i.test(body)) add('MEDIUM', 'seo', 'whole text', 'no link to scaitechs.com', 'add the website link');
    if (!LINT_RULES.disclaimer.test(body)) add('HIGH', 'disclaimer', 'end of text', 'no disclaimer found', 'add the standard SCAITECHS disclaimer');
    if (fm.title && fm.title.length > 100) add('MEDIUM', 'seo', 'title', 'YouTube title over 100 characters', 'shorten it');
  }
  if (kind === 'linkedin') {
    if (body.length > 3000) add('HIGH', 'seo', 'whole text', 'LinkedIn post over 3,000 characters', 'shorten it');
    var tags = (body.match(/#[A-Za-z]\w+/g) || []).length;
    if (tags > 5) add('LOW', 'seo', 'hashtags', tags + ' hashtags', 'use three to five');
  }
  if (kind === 'video_script') {
    var capLong = 0;
    lines.forEach(function (l) {
      var cells = l.split('|');
      if (cells.length > 6 && /^\|\s*\d+/.test(l)) {
        cells[6].split(/(?<=[.?!])\s+/).forEach(function (s) { if (s.trim().length > 200) capLong++; });
      }
    });
    if (capLong) add('LOW', 'captions', 'script table', capLong + ' narration sentence(s) over 200 characters', 'shorter sentences caption better');
  }

  var high = issues.filter(function (i) { return i.severity === 'HIGH'; }).length;
  var med = issues.filter(function (i) { return i.severity === 'MEDIUM'; }).length;
  return { engine: LINT_VERSION, kind: kind, verdict: high || med ? 'NOT_GREEN' : 'GREEN',
    stats: { words: words, high: high, medium: med, low: issues.length - high - med }, issues: issues };
}

if (typeof module !== 'undefined' && typeof require !== 'undefined' && require.main === module) {
  var fs = require('fs');
  var args = process.argv.slice(2), file = null, kind = null, out = null, deny = null;
  for (var i = 0; i < args.length; i++) {
    if (args[i] === '--kind') kind = args[++i];
    else if (args[i] === '--json') out = args[++i];
    else if (args[i] === '--deny') deny = args[++i];
    else file = args[i];
  }
  if (!file) { console.error('usage: node tools/content_lint.js <file> [--kind ...] [--json out] [--deny list.txt]'); process.exit(2); }
  if (!kind) kind = /script\.md$/.test(file) ? 'video_script' : /Description/i.test(file) ? 'youtube_description' : 'article';
  var denyList = deny && fs.existsSync(deny) ? fs.readFileSync(deny, 'utf8').split('\n') : [];
  var res = scaitechsLint(fs.readFileSync(file, 'utf8'), kind, denyList);
  res.file = require('path').basename(file);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
  // the log shows counts and rule names only, never the draft text
  console.log(res.file + ': ' + res.verdict + ' (' + JSON.stringify(res.stats) + ') rules: ' +
    issues_rules(res.issues));
  process.exit(0);
}
function issues_rules(iss) { var s = {}; iss.forEach(function (i) { s[i.severity + ':' + i.rule] = (s[i.severity + ':' + i.rule] || 0) + 1; }); return JSON.stringify(s); }
if (typeof module !== 'undefined') module.exports = { scaitechsLint: scaitechsLint };
