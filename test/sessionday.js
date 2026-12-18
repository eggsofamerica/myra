// On a PSC session day the collector looks again at 5 p.m. Run: node test/sessionday.js
const H = require('./harness.js');
const { MyRA, files, props, setNow, CFGIDS } = H;
let fails = 0;
function ok(c, m) { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; }
const db = () => JSON.parse(files[props.DB_ID].content);
const setDb = d => { files[props.DB_ID].content = JSON.stringify(d); };
const log = () => files[CFGIDS.LOG].content;
setNow('2026-12-16T12:00:00Z'); MyRA.setup();
let d = db(); d.next = { date: '2026-12-17', url: 'x', checked: '2026-12-16' }; setDb(d);
setNow('2026-12-17T11:05:00Z'); MyRA.tick();                         // 6:05 am morning check on session day
ok(/tick done: check/.test(log()), 'morning check ran');
ok(JSON.parse(props.SESSION_DAYS || '[]').indexOf('2026-12-17') >= 0, 'session day remembered');
const n0 = (log().match(/session-day pull/g) || []).length;
setNow('2026-12-17T21:55:00Z'); MyRA.tick();                         // 4:55 pm: not yet
ok((log().match(/session-day pull/g) || []).length === n0, 'nothing before 5 pm');
setNow('2026-12-17T22:00:00Z'); MyRA.tick();                         // 5:00 pm
ok(/tick done: .*session-day pull/.test(log()), 'session-day pull at 5 pm');
ok(db().lastPm === '2026-12-17', 'marked done for the day');
const n1 = (log().match(/session-day pull/g) || []).length;
setNow('2026-12-17T22:05:00Z'); MyRA.tick();
setNow('2026-12-18T22:00:00Z'); MyRA.tick();                         // next day 5 pm, not a session day
ok((log().match(/session-day pull/g) || []).length === n1, 'only once, and only on session days');
console.log(fails ? fails + ' FAILED' : 'ALL PASSED'); process.exit(fails ? 1 : 0);
