// Friendly docket names and the Sheet search tab. Run: node test/nick.js
const H = require('./harness.js');
const { MyRA, files, sheets, props, setNow, mkFile, CFGIDS } = H;
let fails = 0;
function ok(c, m) { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; }
const data = () => JSON.parse(files[CFGIDS.DATA].content);
setNow('2026-12-16T12:00:00Z'); MyRA.setup();
mkFile('dash__nick_26-G-0384__1.json', JSON.stringify({ ops: [{ op: 'nick', c: '26-G-0384', name: '  NFG   gas  rate case ' }] }), CFGIDS.INBOX);
setNow('2026-12-16T12:05:00Z'); MyRA.tick();
let k = data().dockets.find(x => x.c === '26-G-0384');
ok(k.nick === 'NFG gas rate case', 'name saved and tidied: "' + k.nick + '"');
ok(data().dockets.find(x => x.c === '22-M-0149').nick === '', 'other docket has no name');
const D = sheets['Dockets'];
ok(D[0][1] === 'Name' && D.slice(1).some(r => r[0] === '26-G-0384' && r[1] === 'NFG gas rate case'), 'Sheet Dockets tab has the Name column');
const S = sheets['Search dockets'];
ok(S && /FILTER\(Dockets!A2:I/.test(S[2][0]), 'Sheet search tab created with the FILTER formula');
S[0][1] = 'gas';  // the user types a keyword
mkFile('dash__nick_26-G-0384__2.json', JSON.stringify({ ops: [{ op: 'nick', c: '26-G-0384', name: '' }] }), CFGIDS.INBOX);
setNow('2026-12-16T12:10:00Z'); MyRA.tick();
ok(data().dockets.find(x => x.c === '26-G-0384').nick === '', 'empty name clears it');
ok(sheets['Search dockets'][0][1] === 'gas', 'keyword in the search tab survives later runs');
ok(data().activity.some(a => /named "NFG gas rate case"/.test(a.text)), 'activity logged');
console.log(fails ? fails + ' FAILED' : 'ALL PASSED'); process.exit(fails ? 1 : 0);
