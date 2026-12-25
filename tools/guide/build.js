// node build.js <issue.html> <out.html>: splices shared pieces of the issue into the guide template
const fs = require('fs'), path = require('path');
const [issueP, outP] = process.argv.slice(2);
const I = fs.readFileSync(issueP, 'utf8'), T = fs.readFileSync(path.join(__dirname, 'guide.tpl.html'), 'utf8');
function between(s, a, b, incA, incB) { const i = s.indexOf(a); if (i < 0) throw new Error('missing ' + a); const j = s.indexOf(b, i + a.length); if (j < 0) throw new Error('missing ' + b); return s.slice(incA ? i : i + a.length, incB ? j + b.length : j); }
const cssBase = between(I, '/* ===== tokens', '.cal-add.is-done{color:var(--c-ink-2);text-decoration:none}', true, true);
const cssTail = between(I, '/* ===== colophon ===== */', '/* ===== credits sheet', true, false).trim() + '\n' + between(I, '/* ===== instagram link', '</style>', true, false).trim();
const scripts = [...I.matchAll(/<script>\n?([\s\S]*?)<\/script>/g)].map(m => m[1]);
const dir = scripts.find(s => s.includes('window.CMV_DIR ='));
const ics = scripts[scripts.length - 1];
const engine = between(I, '  /* ---------- input: pointer, scroll and (phones) tilt ---------- */', '  var thumbR, thumbCanvas;', true, false);
const data = JSON.stringify(JSON.parse(fs.readFileSync(path.join(__dirname, 'data.json'), 'utf8')), null, 1);
let out = T;
[['/*@@CSS_BASE@@*/', cssBase], ['/*@@CSS_TAIL@@*/', cssTail], ['/*@@DIR@@*/', dir.trim()], ['/*@@ENGINE@@*/', engine.replace(/\s+$/, '')], ['/*@@ICS@@*/', ics.trim()], ['/*@@DATA@@*/', data]].forEach(([k, v]) => {
  if (out.split(k).length !== 2) throw new Error('marker ' + k); out = out.split(k).join(v);
});
fs.writeFileSync(outP, out);
console.log('wrote', outP, out.length);
