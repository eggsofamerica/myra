// A DMM outage must not block the DPS-website (agenda) checks, and must retry hourly, not every 5 minutes.
// Run: node test/outage.js
const H = require('./harness.js');
const { MyRA, files, props, setNow, calls, CFGIDS } = H;
let fails = 0;
function ok(c, m) { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; }
const db = () => JSON.parse(files[props.DB_ID].content);
const events = () => JSON.parse(files[CFGIDS.EVENTS].content).events;

setNow('2026-12-09T12:00:00Z');           // Wednesday setup
MyRA.setup();
const d0 = db(); d0.pubSeen = {}; d0.sessions = {}; files[props.DB_ID].content = JSON.stringify(d0);  // forget seeded pubs

const realFetch = global.UrlFetchApp.fetch;
let dmmDown = true;
global.UrlFetchApp.fetch = u => (dmmDown && /documents\.dps\.ny\.gov/.test(u)) ? { getResponseCode: () => 503, getContentText: () => '', getHeaders: () => ({}) } : realFetch(u);

setNow('2026-12-14T11:05:00Z');           // Monday 6:05 ET, DMM down
MyRA.tick();
let d = db();
ok(Object.keys(d.pubSeen).length > 0, 'DPS publications still checked while DMM is down (' + Object.keys(d.pubSeen).length + ' seen)');
ok(events().some(e => e.type === 'agenda'), 'agenda events emitted despite the outage (' + events().filter(e => e.type === 'agenda').map(e => e.date).slice(-2).join(', ') + ')');
ok(d.retry && d.retry.sweep && d.retryAt, 'sweep retry scheduled for ' + d.retryAt);
ok(events().filter(e => e.type === 'error').length === 1, 'one error event');

const n1 = calls.length;
setNow('2026-12-14T11:10:00Z'); MyRA.tick();
setNow('2026-12-14T11:30:00Z'); MyRA.tick();
ok(calls.length === n1, 'no refetching in the following 5-minute ticks');

dmmDown = false;
setNow('2026-12-14T12:06:00Z'); MyRA.tick();
d = db();
ok(!d.retryAt && Object.keys(d.retry || {}).length === 0, 'hourly retry succeeded and cleared');
ok(/retry ok: sweep/.test(files[CFGIDS.LOG].content), 'log shows the retry');
const lines = files[CFGIDS.LOG].content.split('\n').filter(l => /failed/.test(l)).length;
ok(lines <= 3, 'log stays short (' + lines + ' failure lines)');
console.log(fails ? fails + ' FAILED' : 'ALL PASSED');
process.exit(fails ? 1 : 0);
