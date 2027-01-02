// reads a list of bunkers on stdin, [[x, z, a, b, turn, seed, kind, bend], ...], and writes their edges
import { shape } from '../js/sim/bunkers.js'; let t = ''; for await (const c of process.stdin) t += c; process.stdout.write(JSON.stringify(JSON.parse(t).map(b => shape(...b).map(p => p.map(v => Math.round(v * 100) / 100)))));
