// "Run the check now" sends a refresh request: the collector re-sweeps DMM before the check reads the queue.
// Run: node test/refresh.js
const H = require('./harness.js');
const { MyRA, files, props, setNow, mkFile, CFGIDS } = H;
let fails = 0;
function ok(c, m) { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; }
const db = () => JSON.parse(files[props.DB_ID].content);
const setDb = d => { files[props.DB_ID].content = JSON.stringify(d); };
const events = () => JSON.parse(files[CFGIDS.EVENTS].content).events;
setNow('2026-12-14T12:00:00Z'); MyRA.setup();
mkFile('dash__track_20-E-0197__1.json', JSON.stringify({ ops: [{ op: 'add_docket', c: '20-E-0197' }] }), CFGIDS.INBOX);
setNow('2026-12-14T12:05:00Z'); MyRA.tick();
// Pretend the Dec 17 filings weren't there when the docket was added, and the morning sweep already ran.
let d = db(); const gone = [];
Object.keys(d.filings).forEach(fs => { const f = d.filings[fs]; if (f.c === '20-E-0197' && f.d === '2026-12-17') { gone.push(fs); delete d.filings[fs]; } });
(d.seenDocs ? Object.keys(d.seenDocs) : []).forEach(k => {});
d.lastSweep = '2026-12-17'; d.lastSlot = '2026-12-17'; setDb(d); props.LAST_SLOT = '2026-12-17';
ok(gone.length > 0, 'removed ' + gone.length + ' Dec 17 filing(s) to simulate an afternoon posting');
const before = events().length;
setNow('2026-12-18T00:30:00Z');  // Dec 17, 7:30 pm ET
const rf = mkFile('dash__refresh__2.json', JSON.stringify({ ops: [{ op: 'refresh' }] }), CFGIDS.INBOX);
let trashedDuring = null;
const origSweep = null;
MyRA.tick();
const ev = events().slice(before);
const fe = ev.find(e => e.type === 'filings' && e.c === '20-E-0197');
ok(!!fe, 'refresh emitted a filings event for 20-E-0197 (' + (fe ? fe.filings.length : 0) + ' filings)');
ok(fe && fe.filings.some(f => f.cls === 'commission' && f.st === 'queued'), 'the Commission issuance is queued for a summary');
ok(Object.values(files).filter(f => f.parent === CFGIDS.INBOX && !f.trashed).length === 0, 'refresh request leaves the inbox once the run is done');
ok(/tick done: .*(refresh|session-day pull)/.test(files[CFGIDS.LOG].content), 'log shows the refresh (or the session-day pull, which does the same)');
console.log(fails ? fails + ' FAILED' : 'ALL PASSED'); process.exit(fails ? 1 : 0);
