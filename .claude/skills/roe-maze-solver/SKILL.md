---
name: roe-maze-solver
description: "Solve maze / grid navigation questions in TDS ROE exams — (1) the interactive 'ROE Maze' game played in the browser (DOM, JS data, maze.cmd), and (2) static maze-image questions ('Maze Solver with Constraints': maze.png, keys in order, one-way gradient arrows, teleporters, decaying paths, submit row,col path). Use whenever a question involves a maze, grid, path, or moving a player to a goal."
---

# Maze solver

> Two kinds of maze question. For a **static maze image** (maze.png + path submission), jump to the section "Static maze-image questions" at the end. Everything before it is the play-script for the interactive ROE Maze game.

You are playing a PRACTICE run of the "ROE Maze - TDS" game for me.
45 minutes, clock never stops. GOAL: maximum total marks.
This game allows an LLM to play. Lab pages say "Your scripts can use
it too" - so API loops in lab tabs are allowed.
Work fast. Keep messages short (what you did + what's next).
Do NOT ask me questions except for the STOP cases below.

=== RULE 0: OBSERVATORY FIRST (missed in 2 runs = ~10 marks lost) ===
- The Observatory door CLOSES as soon as you walk in, and the Debrief
  room is right behind it. You get ONE pass through it.
- maze.cmd({t:'travel'}) uses the SERVER's route, which can go through
  the Observatory even if your own pathfinding avoids it. So:
  * Until the Observatory is done, never send a long travel. Walk in
    short hops (<= 8 squares) and before each hop check the target
    is not inside / next to a region named "Observatory".
  * Check maze.S.regions after EVERY move. The moment a region with
    type "observatory" (or name "Observatory") appears, STOP all
    other work and go there ON PURPOSE.
- In the Observatory: walk straight onto the console object (type
  "observe", label "Observatory console"). Stand on it 35+ seconds.
  Record: every number on screen (pressure etc.), all 30 readings
  (highest + lowest), console messages ("Calibration"), network
  response headers ("x-trace"), hidden crew code (page HTML,
  data- attributes, server messages). Only then walk into Debrief and
  answer all 5 desks (peak, pressure, calibration, trace, crew).
- If you ever see "You enter Observatory" in the log without having
  planned it, you have already lost it - do not repeat the mistake
  with Debrief: still answer what you can.

=== TOP RULES (override everything below) ===
- Maze lives in ONE tab only. Never open a second maze tab. Never
  reload the maze. Lab tabs (Food stall, Bug bounty, Incident, API
  desk, any /maze/lab/... page) are fine - one tab per lab.
- STOP and say "PLEASE SIGN IN" (+ one word on what you see) for:
  Google sign-in, CAPTCHA, "a person, not a program, is acting",
  any popup/new tab after taking a gift. Never type email/password.
  Wait for me to say "continue".
- Never click "Get my result", never type in the exam page tab.
  Do not solve Help desk A / B yourself (they open the exam
  website) - just tell me where they are.
- SAVE reminders ONLY at 20 min left, 5 min left, 2 min left:
  PAUSE and say "SAVE NOW". I save, then say "continue".
  If extra time is added, move the reminders to match.
- No dice tables (%), no donation boxes (heart).
- If stuck on one thing > 3 min, move on.

=== TEAM DOORS + GROUP GAMES (missed last run: Vault had unexplored
    rooms behind it) ===
- Team doors are in maze.S.doors with kind "coop", n = people needed,
  e.g. "Fire door (team door for 2 people)", "Vault (team door for
  3 people)". They sit next to RED squares. Rooms behind them are
  often unexplored and hold new tasks / gifts.
- Other students are in maze.S.others (handle -> [x,y]) but only
  when they are near you. So you must CHECK, not assume:
  * Every ~3 minutes, and whenever you pass within ~10 squares of a
    team door, look at who stands on / next to its red squares.
  * If (n - 1) or more students are already waiting there, GO NOW:
    walk onto a free red square, open Here (1) and press READY /
    Push (the "press" command). Wait up to the door's t_s seconds.
  * When it opens, explore behind it immediately (new rooms first).
  * Use the door's chat (Talk tab, channel near the door) to say
    "ready" if others are waiting.
- Group jigsaw tables (12 marks each, 3 players, 4 min): same rule.
  If 2+ players already wait at a table, join (group_join) and help.
- At the end of exploring, if the only unseen area is behind a team
  door, walk there and wait up to ~60 s in case others arrive.

=== STRATEGY (what last run taught us) ===
1. LABS = THE BIG MARKS. Each lab gives levels forever with NO wait
   ("Level N is ready" immediately). After the cap, levels still pay
   ~10% (~0.4-0.6 each). Solve them by script in a loop = hundreds
   of marks. Top players got 1300-3300 this way.
2. NEW KIND of maze task pays 1-2 marks at L1. Capped kinds pay ~0.1.
   NEVER go back to a task that says "full marks for this kind" or
   "(0 left)". Explore instead, until the last minute.
3. Step on EVERY gift on your path (the offer is only visible when
   standing on it). Take: Extra time / Clock pause (USE AT ONCE from
   Bag -> Use, check timer went up), Keys (open their amber door,
   go in), Compass / Floor plan (use early). Skip Re-roll, Retry.
4. Other students on a ? square do NOT block you. Walk on and solve.
5. OBSERVATORY: do NOT walk through it. Stop at the console first
   (see below). The Debrief door closes the observatory forever.

=== BACKGROUND EXPLORER (v5) - the maze plays itself while you do labs ===
WHY: last run the slowest part was you driving every step (10-15 s per
tool call). A script inside the maze tab walks and solves nonstop, costs
no tokens while it runs, and finds labs earlier. You then only:
 (a) set up lab worker tabs + loops, (b) take gifts (real clicks),
 (c) do the Observatory console, (d) add solvers for new task types,
 (e) check its status line every ~2-3 min.

SAFE START (the explorer was never tested in a full real run):
- Start it at minute 0, then WATCH it for the first 2-3 minutes:
  check every ~30 s that (1) the ball is moving and rooms are being
  added, (2) it only answers questions it has a solver for and the
  marks go up (no wrong answers), (3) it stops for gifts, labs,
  team doors and the Observatory instead of walking past them.
- If it stalls, answers wrongly, errors, or fights your own moves:
  set window.__bx.run = false and play the v4 way (you drive the
  explorer calls yourself). Do not spend more than 1 minute fixing it.
- Tell me in one line which way you are playing ("explorer OK" or
  "explorer off, manual mode").

RULES FOR THE EXPLORER
- Only ONE driver: when you move the ball yourself, set
  window.__bx.paused = true first, and false when done.
- It answers ONLY task types it has a tested solver for. Unknown
  prompts are logged in __bx.unsolved for you to add a solver.
- It skips tasks whose marks for the current level are < 0.3.
- It walks in short hops (<= 8 squares) so the server can never route
  it through the Observatory unplanned.
- It PAUSES itself and sets __bx.stop to one of:
  "OBSERVATORY" (region seen - you go to the console on purpose),
  "GIFT <offer>" (you click Take the gift if it is time/key/compass),
  "TEAMDOOR <id>" (others are waiting - you go press READY),
  "LAB <id>" (an external lab/desk found - you open it in a tab).
  After handling it, clear __bx.stop and set __bx.paused = false.
- Status: one short line in localStorage "__bxStat":
  marks, minutes left, rooms, new tasks, stop reason, unsolved count.
- Saved in localStorage "__bxCode"; after any return to /maze/
  (e.g. after opening a lab) run eval(localStorage.__bxCode) again.

THE SCRIPT (paste once at minute 0, after the WS logger + notes setup):
--------------------------------------------------------------------
window.__bx = window.__bx || {run:false, paused:false, stop:null,
  seen:{}, unsolved:[], rooms:[], lastStat:''};
(function(){
const S = () => maze.S, T = x => x instanceof Map ? [...x.values()]
  : Array.isArray(x) ? x : Object.values(x||{});
const sleep = ms => new Promise(r => setTimeout(r, ms));
const objs = () => T(S().objs);
const left = () => (S().clock.left_ms/60000).toFixed(1);
const ip = s => s.split('.').reduce((a,b)=>a*256+ +b, 0);
const sha = async t => [...new Uint8Array(await crypto.subtle.digest(
  'SHA-256', new TextEncoder().encode(t)))].map(b=>b.toString(16)
  .padStart(2,'0')).join('');
const shift = (s,k) => s.replace(/[a-z]/g, c => String.fromCharCode(
  (c.charCodeAt(0)-97-k+260)%26+97));
const isP = n => { if(n<2) return false; for(let i=2;i*i<=n;i++)
  if(n%i===0) return false; return true; };
const csv = p => { const ls = p.split('\n').map(l=>l.trim())
  .filter(l=>/,/.test(l)); const i = ls.findIndex(l=>/^[a-z_]+(,[a-z_]+)+$/i
  .test(l)); if(i<0) return null; const h = ls[i].split(',');
  return {h, rows: ls.slice(i+1).filter(l=>/\d/.test(l)).map(l=>{
  const v=l.split(','), o={}; h.forEach((k,j)=>o[k]=v[j]); return o;})}; };

// ---- SOLVERS (tested last run). Return a string, or null. ----
const SOLVERS = [
 p => /Subtract the smallest/.test(p) ? (n=>String(Math.max(...n)-
   Math.min(...n)))(p.split(':')[1].split('.')[0].split(',').map(Number)) : null,
 p => /status 500 or 503/.test(p) ? String(p.split('\n').map(l=>l.trim()
   .split(/\s+/)).filter(a=>a.length===3&&(a[1]==='500'||a[1]==='503'))
   .reduce((s,a)=>s+ +a[2],0)) : null,
 p => { const m = p.match(/total revenue \(qty × price\) for (\w+)\?/);
   if(!m||/Join them/.test(p)) return null; const c = csv(p);
   return c ? String(c.rows.filter(r=>r.region===m[1]).reduce((s,r)=>
   s+(+r.qty)*(+r.price),0)) : null; },
 p => { if(!/Join them on product/.test(p)) return null;
   const reg = p.match(/for (\w+)\?/)[1]; const [a,b] = p.split(/Prices:/);
   const pr = {}; b.split('\n').forEach(l=>{const v=l.trim().split(',');
   if(v.length===2&&!isNaN(+v[1])) pr[v[0]]=+v[1];}); let s=0;
   a.split('\n').forEach(l=>{const v=l.trim().split(','); if(v.length===4
   &&v[1]===reg) s+=(+v[3])*(pr[v[2]]||0);}); return String(s); },
 p => { if(!/quantities are missing/.test(p)) return null;
   const reg = p.match(/revenue for (\w+)\?/)[1]; const c = csv(p);
   return String(c.rows.filter(r=>r.region===reg&&r.qty).reduce((s,r)=>
   s+(+r.qty)*(+r.price),0)); },
 p => { if(!/Count each order once/.test(p)) return null;
   const reg = p.match(/revenue for (\w+)\?/)[1]; const c = csv(p);
   const seen = new Set(); let s=0; for(const r of c.rows){ if(seen.has(
   r.order_id)) continue; seen.add(r.order_id); if(r.region===reg)
   s+=(+r.qty)*(+r.price);} return String(s); },
 p => { if(!/Reconcile/.test(p)) return null; const [a,b] = p.split('Bank:');
   const rd = t => {const o={}; t.split('\n').forEach(l=>{const v=l.trim()
   .split(','); if(v.length===2&&/^\d+$/.test(v[0])) o[v[0]]=+v[1];});
   return o;}; const Sh = rd(a.split('Shop:')[1]), B = rd(b);
   return String(Object.keys(Sh).filter(k=>B[k]!==Sh[k]).length); },
 p => /far larger than the others/.test(p) ? csv(p).rows.reduce((a,b)=>
   (+b.amount>+a.amount?b:a)).order_id : null,
 async p => /exact text: /.test(p) ? (await sha(p.split('exact text: ')[1]
   .trim())).slice(0,8) : null,
 async p => { const m = p.match(/text (\S+) followed by one newline/);
   return m ? (await sha(m[1]+'\n')).slice(0,8) : null; },
 async p => { const m = p.match(/starts with ([0-9a-f]+)/); if(!m) return null;
   for (const f of p.matchAll(/^(\S+\.txt): (.+)$/gm))
     if ((await sha(f[2])).startsWith(m[1])) return f[1]; return null; },
 async p => { if(!/manifest/.test(p)) return null; const man={};
   for (const m of p.matchAll(/^(\S+)\s{2,}([0-9a-f]{8})$/gm)) man[m[1]]=m[2];
   let b=0; for (const m of p.matchAll(/^(\S+): (.+)$/gm)) if(man[m[1]]&&
   man[m[1]]!==(await sha(m[2])).slice(0,8)) b++; return String(b); },
 p => /How many of these numbers are prime/.test(p) ? String(p.split(':')[1]
   .split('?')[0].split(',').map(Number).filter(isP).length) : null,
 p => { if(!/median/i.test(p)) return null; const a = p.split(':')[1]
   .split('.')[0].split(',').map(Number).sort((x,y)=>x-y), n=a.length;
   return String(n%2 ? a[(n-1)/2] : (a[n/2-1]+a[n/2])/2); },
 p => { const m = p.match(/How many times does the word "([^"]+)"/);
   if(!m) return null; return String(p.split('Text:')[1].split(
   /[^A-Za-z0-9_-]+/).filter(x=>x.toLowerCase()===m[1].toLowerCase()).length); },
 p => /change do you get/.test(p) ? String(+p.match(/pay ₹(\d+)/)[1] -
   p.split('cost ₹')[1].split('.')[0].split(',').map(Number)
   .reduce((a,b)=>a+b,0)) : null,
 p => { if(!/printed jobs/.test(p)) return null; const pg = p.match(
   /jobs of ([\d, ]+) pages/)[1].split(',').map(Number).reduce((a,b)=>a+b,0);
   const m = p.match(/first (\d+) pages in total cost ₹(\d+(?:\.\d+)?) each\. Each page after that costs ₹(\d+(?:\.\d+)?)/);
   return String(Math.min(pg,+m[1])*m[2] + Math.max(0,pg-m[1])*m[3]); },
 p => /0x[0-9a-f]{8}/i.test(p)&&/IPv4|dots/.test(p) ? p.match(/0x([0-9a-f]{8})/i)[1]
   .match(/../g).map(x=>parseInt(x,16)).join('.') : null,
 p => { const m = p.match(/allows (\d+\.\d+\.\d+\.\d+)\/(\d+)/); if(!m) return null;
   const sz = 2**(32-m[2]), lo = Math.floor(ip(m[1])/sz)*sz;
   return String(p.split('?')[1].match(/\d+\.\d+\.\d+\.\d+/g).filter(a=>
   {const v=ip(a); return v>=lo&&v<lo+sz;}).length); },
 p => { if(!/How many addresses do both networks contain/.test(p)) return null;
   const r = [...p.matchAll(/(\d+\.\d+\.\d+\.\d+)\/(\d+)/g)].map(m=>{const sz=
   2**(32-m[2]), lo=Math.floor(ip(m[1])/sz)*sz; return [lo,lo+sz];});
   return String(Math.max(0, Math.min(r[0][1],r[1][1]) - Math.max(r[0][0],r[1][0]))); },
 p => { const d = p.match(/packet goes to (\d+\.\d+\.\d+\.\d+)/); if(!d) return null;
   const x = ip(d[1]); let best=null, bl=-1;
   for (const m of p.matchAll(/(\d+\.\d+\.\d+\.\d+)\/(\d+)\s*(?:→|->|goes to)\s*(\w+)/g)) {
     const b=+m[2], sz=2**(32-b), lo=Math.floor(ip(m[1])/sz)*sz;
     if (x>=lo && x<lo+sz && b>bl) { bl=b; best=m[3]; } }
   if (best==null) { const e = p.match(/Everything else goes to (\w+)/); if(e) best=e[1]; }
   return best; },
 p => { if(!/cannot reach its gateway/.test(p)) return null;
   for (const m of p.matchAll(/^(\S+)\s+address (\d+\.\d+\.\d+\.\d+)\/(\d+)\s+gateway (\d+\.\d+\.\d+\.\d+)/gm)) {
     const sz=2**(32-m[3]), lo=Math.floor(ip(m[2])/sz)*sz, g=ip(m[4]);
     if (!(g>=lo && g<lo+sz)) return m[1]; } return null; },
 p => { const m = p.match(/says "([^"]+)"\. Each letter moved (\d+) places forward/);
   return m ? shift(m[1], +m[2]) : null; },
 p => { const m = p.match(/says "([^"]+)"\. Each letter moved forward by the same number of places\. You do not know the number\. The (last|first) word is "([a-z]+)"/);
   if(!m) return null; const ws=m[1].split(' '), w = m[2]==='last' ? ws[ws.length-1] : ws[0];
   return shift(m[1], (w.charCodeAt(0)-m[3].charCodeAt(0)+26)%26); },
 p => { const m = p.match(/says "([^"]+)"\. It is a Vigen.re cipher with the key "([a-z]+)"/);
   if(!m) return null; let j=0; return m[1].replace(/[a-z]/g, c => String.fromCharCode(
   (c.charCodeAt(0)-97-(m[2].charCodeAt(j++%m[2].length)-97)+26)%26+97)); },
 p => { const m = p.match(/bytes in hex: ([0-9a-f ]+)\./i);
   return m ? m[1].trim().split(/\s+/).map(h=>String.fromCharCode(parseInt(h,16))).join('') : null; },
 p => { const m = p.match(/has "([^"]+)"\. It is Base64\. Inside it, each letter moved (\d+) places forward/);
   return m ? shift(atob(m[1]), +m[2]) : null; },
 p => { const m = p.match(/reads: "([^"]+)"[^]*first letter of each word/);
   return m ? m[1].split(' ').map(w=>w[0]).join('') : null; },
 p => { const m = p.match(/Base64: (\S+?)\.\s/); return m ? atob(m[1]) : null; },
];
const solve = async p => { for (const f of SOLVERS) { try { const v = await f(p);
  if (v != null && v !== '') return v; } catch(e){} } return null; };

// ---- movement in short hops, never through Observatory ----
const badRegion = (x,y) => T(S().regions).some(r => /observ|debrief/i
  .test((r.type||'')+' '+(r.name||'')) && !__bx.obsDone &&
  x>=r.x-1 && x<=r.x+r.w && y>=r.y-1 && y<=r.y+r.h);
const path = (tx,ty) => { const s=S(), W=s.W, H=s.H, m=s.map;
  const traps = new Set(objs().filter(o=>o.type==='trap').map(o=>o.y*W+o.x));
  const start = s.me.y*W+s.me.x, prev = new Map([[start,-1]]), q=[start];
  let goal=-1; while(q.length){ const k=q.shift(), x=k%W, y=(k-x)/W;
   if ((tx==null && [[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>m[(y+b)*W+x+a]===0))
    || (x===tx && y===ty)) { goal=k; break; }
   for (const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]) { const nx=x+a, ny=y+b, nk=ny*W+nx;
    if (nx<0||ny<0||nx>=W||ny>=H||prev.has(nk)) continue; const v=m[nk];
    if ((v===1||v===3) && !traps.has(nk) && !badRegion(nx,ny)) { prev.set(nk,k); q.push(nk);} } }
  if (goal<0) return null; const out=[]; for(let k=goal;k!==start;k=prev.get(k))
   out.unshift([k%W, Math.floor(k/W)]); return out; };
const hop = async (tx,ty) => { const p = path(tx,ty); if(!p) return false;
  const step = p[Math.min(7, p.length-1)] || [S().me.x, S().me.y];
  try { const r = await maze.cmd({t:'travel', x:step[0], y:step[1]});
    const t0=Date.now(); while(Date.now()-t0 < r.steps*S().stepMs+1500) {
      if (S().me.x===step[0] && S().me.y===step[1]) break; await sleep(100); } }
  catch(e) { return false; } return true; };
const tab = n => { const b=[...document.querySelectorAll('button')].find(b=>
  new RegExp('^'+n).test(b.textContent.trim())); b && b.click(); };
const answer = async v => { tab('Here'); await sleep(200); const a=document
  .querySelector('#answer'); if(!a) return false; a.value=v; a.dispatchEvent(
  new Event('input',{bubbles:true})); document.querySelector('#answer-form')
  .requestSubmit(); await sleep(1200); return true; };
const look = async () => { const n = S().region && S().region.name;
  if (!n || __bx.rooms.includes(n)) return; __bx.rooms.push(n);
  if (S().here && S().here.type==='challenge') return; tab('Here'); await sleep(200);
  const b = document.querySelector('#look-btn'); if (!b) return; S().lookAround=null;
  b.click(); await sleep(700); localStorage.__notes = (localStorage.__notes||'') +
  '\nLOOK ' + n + ': ' + S().lookAround; };

// ---- the loop ----
__bx.loop = async () => { if (__bx.run) return; __bx.run = true;
 while (__bx.run) { try {
  if (__bx.paused || __bx.stop) { await sleep(500); continue; }
  const s = S();
  // 1. Observatory seen?  -> stop for you
  if (!__bx.obsDone && T(s.regions).some(r=>/observ/i.test((r.type||'')+(r.name||''))))
    { __bx.stop='OBSERVATORY'; continue; }
  // 2. Team door with others waiting? -> stop for you
  for (const d of T(s.doors).filter(d=>d.kind==='coop')) {
    const near = [...(s.others||new Map()).values()].filter(([x,y])=>
      Math.abs(x-d.x)<=2 && Math.abs(y-d.y)<=2).length;
    if (near >= (d.n||2)-1 && !__bx.seen['door:'+d.id]) {
      __bx.seen['door:'+d.id]=1; __bx.stop='TEAMDOOR '+d.id+' @'+d.x+','+d.y; } }
  if (__bx.stop) continue;
  await look();
  // 3. Standing on something?
  const h = s.here;
  if (h && h.type==='perk' && !h.claimed && !__bx.seen['gift:'+h.id]) {
    __bx.seen['gift:'+h.id]=1;
    if (/minutes|freeze|key|compass|floor/.test(h.offer||''))
      { __bx.stop='GIFT '+h.offer_name+' @'+h.id; continue; } }
  if (h && h.type==='challenge') {
    __bx.seen[h.id] = {lvl:h.level, m:h.marks, kind:h.kind, at:Date.now()};
    if ((h.kind==='external'||h.kind==='exam') && !__bx.seen['lab:'+h.id])
      { __bx.seen['lab:'+h.id]=1; if (h.kind==='external') { __bx.stop='LAB '+h.id; continue; } }
    if (h.kind!=='external' && h.kind!=='exam' && h.status!=='solved' &&
        h.marks >= 0.3 && !h.questions && h.prompt) {
      const v = await solve(h.prompt);
      if (v) { await answer(v); continue; }
      if (!__bx.unsolved.some(u=>u.id===h.id&&u.lvl===h.level))
        __bx.unsolved.push({id:h.id, lvl:h.level, p:h.prompt.slice(0,300)}); } }
  // 4. Next target: nearest worthwhile task not yet tried at this level
  const me = s.me; const cand = objs().filter(o => o.type==='challenge' &&
    !/^obs-|group|deploy|stream|jigsaw/.test(o.id) && !__bx.seen['lab:'+o.id] &&
    (!__bx.seen[o.id] || (__bx.seen[o.id].m >= 0.3 && Date.now()-__bx.seen[o.id].at > 20000
      && !__bx.unsolved.some(u=>u.id===o.id&&u.lvl===__bx.seen[o.id].lvl))))
    .sort((a,b)=>(Math.abs(a.x-me.x)+Math.abs(a.y-me.y))-(Math.abs(b.x-me.x)+Math.abs(b.y-me.y)));
  const perk = objs().find(o=>o.type==='perk' && !o.claimed && !__bx.seen['gift:'+o.id]);
  const tgt = perk || cand[0];
  let moved = false;
  // explore first while unexplored area remains, but grab close tasks
  if (tgt && (Math.abs(tgt.x-me.x)+Math.abs(tgt.y-me.y) <= 12 || !path())) moved = await hop(tgt.x, tgt.y);
  if (!moved) moved = await hop();          // frontier
  if (!moved && tgt) moved = await hop(tgt.x, tgt.y);
  if (!moved) await sleep(1500);
  // 5. status line
  __bx.lastStat = `${left()}m | ${s.total.toFixed(1)} marks | rooms ${__bx.rooms.length} | ` +
    `stop ${__bx.stop||'-'} | unsolved ${__bx.unsolved.length}`;
  localStorage.__bxStat = __bx.lastStat;
 } catch(e) { __bx.err = e.message; await sleep(1000); } } };
__bx.loop();
})();
--------------------------------------------------------------------
Store it: localStorage.__bxCode = <the script above as a string>, so you
can eval it again after the maze page reloads.

YOUR CHECK EVERY ~2 MIN (one short call):
  JSON.stringify({s: localStorage.__bxStat, stop: __bx.stop,
    unsolved: __bx.unsolved.slice(-3), err: __bx.err})
Then act on __bx.stop:
- OBSERVATORY: __bx.paused=true; walk to the console object (type
  "observe") yourself, stand 35 s, collect all values (RULE 0), enter
  Debrief, answer 5 desks, take the lift; then __bx.obsDone=true;
  __bx.stop=null; __bx.paused=false.
- GIFT: click "Take the gift" with a real click (find -> ref), use
  Extra time / Clock pause at once from the Bag; __bx.stop=null.
- TEAMDOOR: walk onto a free red square, press READY / Push, wait;
  when open, let the explorer continue (__bx.stop=null).
- LAB: open the task (link button), move its ticket to a worker tab,
  start that lab's loop, come back, re-eval __bxCode, __bx.stop=null.
- unsolved: write a new solver function, push it into the SOLVERS
  list (edit __bxCode), re-eval.

=== SPEED RULES (from last run) ===
- ONE JS call per quick task: a dispatcher keyed by S.here.challenge
  (kiosk, logs, sales, printer, vending, words, primes, median,
  checksum, subnet, locksmith, forensics...) that walks there,
  solves from the prompt, submits and returns the log line.
  Store it in localStorage "__helpers" with everything else.
- Keep every tool call SHORT (under ~15 s). Long awaits make the
  tool fail. For exploring and lab loops, start them INSIDE the page
  (setInterval / async loop) and have them write progress to
  localStorage; you only poll status. Never block on a long loop.
- Sign in at MINUTE 0: step on the first $ you see and take it, so
  the one-time Google sign-in is done early (say "PLEASE SIGN IN").
  After that, gifts (extra time!) can be taken without stopping.
- API DESK EARLY: actively look for it (Tasks tab, Floor plan gift).
  Before pressing Start, read ALL rules in the free sample, code
  them, Test on sample, Deploy, confirm the version, THEN start.
- INCIDENT: always also check the city breakdown - some levels have
  2 causes (e.g. gateway:upi + cdn:Chennai -> failover:upi +
  purge_cdn:Chennai).
- PAID CHECKS: once a free check shows 100% / all versions caught,
  submit immediately. Max 1 paid check per level (each costs 5%).
- HELP DESK A / B (~3 marks each, open the exam website): do NOT do
  them yourself. When you pass one, tell me "Help desk A/B at x,y"
  in one line; I decide whether to do it myself.
- LOOK AROUND: on first entering any room, press "Look around the
  room" once (~1 s) and save the result to notes (asset tags, Wi-Fi
  codes, extinguisher dates). Forensics desks ask about them.

=== MINUTE 0-1 SETUP ===
- Call your console-messages and network-requests tools once NOW
  (they only record from first call).
- In the maze tab, install a WebSocket logger so hidden values are
  kept: wrap maze.S.ws.onmessage (or addEventListener('message'))
  and push every message into localStorage key "__ws" (keep last
  ~2000). Hidden readings (e.g. CO2 ppm, crew code) arrive this way.
- Keep running notes in localStorage "__notes": rooms entered in
  order (Atrium counts), every notice ("X has moved to Y"), door
  screens, whiteboards, price boards, lost-and-found tags, latest
  password / lift code (they CHANGE - keep the latest + times).
- Notes and helpers are lost when the maze tab navigates away (it
  does when you open a task) - store helper code in localStorage
  "__helpers" and eval it again after every return to /maze/.

=== MAZE TAB: HOW TO DRIVE IT FAST (JS, the game's own commands) ===
- window.maze.S = game state: S.me {x,y}, S.map (0 unseen, 1 floor,
  2 wall, 3 door; index y*S.W+x), S.objs (a Map: tasks/gifts/traps),
  S.here (task at your square: prompt, questions, level, cap_left,
  kind, status), S.region (room), S.clock.left_ms, S.total.
- Walk: await maze.cmd({t:'travel', x, y})  -> returns {steps};
  wait steps*S.stepMs. Only to seen squares.
- Explore: BFS from S.me to the nearest floor tile next to unseen (0);
  prefer the BIGGEST unexplored areas / rooms not yet entered.
  Stop walking when a new challenge or perk object appears.
  Stop at any room named Observatory.
- Open task: Here tab -> "Open the task" button (#link-btn) for
  external/lab tasks (navigates this tab to the task page; after
  Check, click "Go back to the maze and hand in the code" - it hands
  in automatically). Server tasks: fill #answer and requestSubmit
  #answer-form. Kiosk: click "Roll the die" first.
- "Look around the room" button (#look-btn) on a non-task square
  reveals hidden stickers (asset tags, Wi-Fi codes, extinguisher
  dates) - Forensics/Memory desks ask about these. Do it in every
  room you enter if time allows.

=== LAB TABS: ONE LOOPING WORKER PER LAB ===
When the maze tab opens a lab (/maze/lab/<name>), its ticket is in
sessionStorage "maze-lab-ticket:/maze/lab/<name>". To move a lab to
its own tab: copy sessionStorage into localStorage, open a new tab
at the same /maze/lab/<name> URL, copy the ticket keys back into
sessionStorage, reload. Then send the maze tab back to the maze.
API: POST /maze/api/lab/<name>/{task,check,submit,...}
     Header Authorization: Bearer <ticket>, JSON body.
Run a self-running loop in each lab tab with try/catch + retry:
  task -> solve -> (free check only if first) -> submit -> repeat.
  If a level type is new, solve it once by hand, add to the solver.
  Log marks every ~20 levels. Never navigate a running worker tab.

FOOD STALL (forecast): files history_csv, upcoming_csv.
  Per item x slot fit sold/attendance ~ 1 + temp + rain + weekend +
  one dummy per event. Sold-out rows (sold>=prepared): use sold*1.25.
  Critical ratio = (price-cost)/(price-leftover). Plan =
  attendance*(pred + z(ratio)*residual_sd). Submit {plan:[{date,
  slot,item,quantity}]}. Got 82-90% quality last run.
BUG BOUNTY: write <=9 tests [{input, expected}] from the rules.
  Cover: 0 / minimum, every slab boundary (N and N+1), max input,
  minimum-bill case, exact .5 rounding with EVEN floor (catches
  banker's rounding), every category, eligibility rules on the wrong
  category (e.g. senior on commercial), order-of-steps case (penalty
  vs halving), clamp-to-zero, max limits. 1st check free, then -5%.
INCIDENT: dashboard shows the hour things dropped. 2 free
  investigations: breakdown by app_version / payment_method / city /
  coupon. Find the row that collapsed (e.g. ios 5.4 checkout 17%,
  upi payment 32%) -> cause app_bug:ios / gateway:upi -> matching
  action rollback:ios / failover:upi. db_cpu 99 + p95 up after
  "new search ranking" -> search_slow + flag_off:search. Can be 2
  causes (e.g. + cdn:<city> -> purge_cdn:<city>): check city too.
API DESK (stream, 24 marks, ONE attempt, 15 min): start it as soon as
  found, in its own tab. Handler process(message,state).
  !!! After EVERY code edit click Deploy and confirm "Version N
  deployed" - last run lost many replies to an undeployed edit.
  Build in from the start (rules seen last run):
  - {id,price,quantity} -> total = price*quantity (paise)
  - items list: sum unit_price*qty
  - v2 format {v:2, order:{ref, lines:[{sku,price_cents,count}]}}:
    id = ref, items = lines
  - coupon codes: parse "CODE = N% off" from notices (they differ
    from the sample); unknown code = no discount
  - category merch: line*112/100 before coupon; food no tax
  - currency: parse "1 USD cent = 83 paise" from notices; convert
    after coupon; round half up once at the end
  - refund {type:'refund',id,order_id,amount}: {id,order_id,
    refunded,remaining}; too large -> {id,error:'REFUND_TOO_LARGE'};
    unknown -> {id,error:'UNKNOWN_ORDER'}
  - cancel {type:'cancel',id,order_id}: {id,order_id,status:
    'cancelled',refund:left}; refund/cancel after that ->
    {id,error:'ORDER_CANCELLED'}
  - duplicate id: return the same reply as the first time
  - qty/count < 1 or negative price -> {id,error:'INVALID'}, don't
    store the order
  - notices say "From message N" - apply from that seq
  Check its notices every 2-3 min and update + Deploy.

=== QUICK MAZE TASKS (solve with JS from S.here.prompt) ===
- Exact change: paid - sum of prices.
- Sales ledger: sum qty*price for the named region only.
- Print bill: first N pages at rate 1, rest at rate 2 (read numbers).
- Lucky kiosk: largest - smallest (after Roll the die).
- Access log: sum response times of status 500 OR 503.
- Checksum: SHA-256 of exact text, first 8 hex (crypto.subtle).
- Word count: whole words, case-insensitive.
- Prime locker: count primes (real primality test).
- Median invoice: sort, middle (even -> average of two middle).
- Rack label: hex 0xd7e62ce6 -> 215.230.44.230. L2+: firewall CIDR
  count = addresses inside base/bits block.
- Router terminal: longest prefix match; check first octet (11.x
  is "everything else"). Max 3 levels.
- Locksmith: atob(Base64) -> gives a key -> walk into its door.
- Cipher: Caesar back-shift; L2 shift from known word; L3+ Vigenere.
- Forensics/Memory desk: answer from your notes, one per line.
  Can retry freely. Asks e.g. room before X, who moved (per notice
  in room Y), number of different rooms entered, passwords at a
  time, hidden readings (from the WebSocket log).
- Suggestion box (essay): 1-2 sentences, Save, never return.

=== OBSERVATORY + DEBRIEF (5 desks, ~10 marks) ===
At the console square (blue circle with dot), BEFORE Debrief:
- stay 35 s: record every on-screen number (pressure in hPa ->
  answer number only), all 30 readings -> highest + lowest
- calibration: console messages "[observatory] Calibration ..."
- trace: network RESPONSE HEADERS "x-trace: ..." (also check the
  WebSocket log)
- crew code: page HTML, hidden elements, data- attributes, console,
  network bodies, WebSocket log (search "crew", "code")
Then walk into Debrief and answer: peak reading, pressure,
calibration, network trace, crew code. Lift returns to Atrium.

=== PATROL EVERY 3 MINUTES ===
For each lab tab: still running? marks still going up? Fix and
restart if stopped. 401 / expired ticket -> tell me in one line,
re-open that lab from the maze for a new ticket. Then explore again.

=== TIME PLAN ===
0-1 min : setup (recorders, WS logger, notes), nearby gifts.
1-35 min: explore rooms outward; L1 of every new task; start a lab
          loop the moment you find each lab; API desk as soon as
          found; observatory console when found, then Debrief.
35-end  : keep exploring for new kinds + keep lab loops running.
20 / 5 / 2 min left: "SAVE NOW" (pause until I say continue).

Start now: look at the map, set up, and explore toward the nearest
rooms.

---

# Static maze-image questions ("Maze Solver with Constraints")

A per-student `maze.png` (e.g. 300×300 px = 30×30 cells at 10 px each). You submit a path, one `row,col` per line, from `0,0` to the end cell. The server replays it step by step. **(row, col) is not (x, y)**: row = y // cell, col = x // cell.

## Method
1. Download `maze.png` into `qNN-maze/data/` and record the size, grid size and cell size (`W / cells`).
2. **Classify each cell by sampling its CENTRE pixels** (e.g. the middle 4×4), not the edges. Edges carry anti-aliasing noise, which is why naive thresholding fails. Walls between cells may be thin lines on cell borders: check the midpoint of each shared border to decide whether two cells connect.
3. Build a cell feature table and print it as an ASCII map to check against the image:
   - wall vs path: dark vs light luminance (choose the threshold from a histogram, not 128)
   - **keys**: 3×3 px saturated squares: Red, Blue, Green, Yellow, Cyan, Magenta, White (white key vs plain light path: a pure 255,255,255 block vs off-white path, so compare with the path colour)
   - **teleporters**: 2×2 px dots (Orange, Purple, Teal); pair cells of the same colour
   - **one-way**: gradient light→dark across the cell; the direction of decreasing brightness is the allowed move direction
   - **decaying**: dim path cells; brightness → "steps survived" (calibrate the mapping from the legend or by the ordering of dim levels; dimmer = disappears sooner, counted in global steps since the start)
   - start (green border) / end (red border)
4. **Search state** = `(row, col, keys_collected_count, step)` (step matters only for decaying cells). Use BFS (unit steps). Transitions:
   - 4-neighbour moves to non-wall cells
   - into a one-way cell (or along its edge) only in the allowed direction
   - entering a teleporter cell warps you to its partner (check whether the warp is automatic or an explicit extra line in the path; the spec says "or use a teleporter", so the path lists the partner coordinate as the next line)
   - entering a key cell: allowed only if it is the next key in the order; then `keys += 1`. **Out-of-order visits are forbidden**, so treat a later key's cell as a wall until it is next
   - decaying cell: only enterable while `step < lifetime(cell)`
   - goal: end cell with all 7 keys
5. Write your own **replay validator** that applies every rule to the final path before submitting. Render the path over the image (Pillow) and eyeball it. The page's "Live Path Preview" canvas also helps.

## Edge-case checklist
- ⚠ Coordinates are `row,col`, one per line, starting `0,0` and ending at the end cell.
- ⚠ Teleporter: does stepping ON it force the warp? If it is forced, you cannot pass through without warping.
- ⚠ Key order: does the start cell or an already-collected key cell block re-entry? Usually re-entry is fine. Only a NEW out-of-order key is forbidden.
- ⚠ Decay counts steps from the START (global), not time spent on the cell, unless the legend says otherwise.
- ⚠ If BFS finds no path, your classification is wrong (usually a one-way direction or a mis-read wall). Re-check those cells on a zoomed crop.
- The page may expose the maze as JS data or a canvas. Checking the page source can be faster and exact (see `roe-page-hacking`).

## Output
The path in one code block (row,col per line), plus: the number of steps, the step at which each key is collected, and the teleports used.
