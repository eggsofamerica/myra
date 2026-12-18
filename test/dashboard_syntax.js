// Every <script> in the dashboard must parse. Run: node test/dashboard_syntax.js
const h = require('fs').readFileSync(__dirname + '/../dashboard/index.html', 'utf8');
let n = 0;
for (const m of h.matchAll(/<script>([\s\S]*?)<\/script>/g)) { new Function(m[1]); n++; }
console.log('ALL PASSED (' + n + ' script block(s) parse)');
