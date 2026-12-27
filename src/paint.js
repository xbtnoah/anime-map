import src from 'worker:paint';
// Tiles are painted in web workers. The newest request goes first, and tiles nobody needs any more are skipped
export function register(ml){const u=URL.createObjectURL(new Blob([src],{type:'text/javascript'}));const n=Math.max(2,Math.min(6,(navigator.hardwareConcurrency||4)-1));const Q=[],free=[],P=new Map();let id=0;
const next=()=>{while(free.length&&Q.length){const j=Q.pop();if(j.dead)continue;const w=free.pop();P.set(j.m.id,j);w.postMessage(j.m)}};
for(let i=0;i<n;i++){const w=new Worker(u);w.onmessage=e=>{const p=P.get(e.data.id);P.delete(e.data.id);free.push(w);if(p&&!p.dead)e.data.err?p.b(new Error(e.data.err)):p.a({data:e.data.b});next()};free.push(w)}
ml.addProtocol('paint',(p,ctl)=>{const[m,...r]=p.url.replace('paint://','').split('/');const[z,x,y]=r.map(Number);return new Promise((a,b)=>{const j={a,b,m:{id:++id,z,x,y,f:m==='flag'}};if(ctl&&ctl.signal)ctl.signal.addEventListener('abort',()=>{if(!j.dead){j.dead=1;b(new DOMException('aborted','AbortError'))}});Q.push(j);next()})})}
