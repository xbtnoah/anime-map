// places.csv -> places.json, for a map about your own thing.   node tools/csv.mjs places.csv
// columns: group,color,name,lat,lon,note      (group = the film, club, singer... color = #rrggbb)
import fs from 'fs';
const rows=[];let f='',r=[],q=false;const t=fs.readFileSync(process.argv[2]||'places.csv','utf8').replace(/^\uFEFF/,'');
for(let i=0;i<t.length;i++){const c=t[i];if(q){if(c==='"'){if(t[i+1]==='"'){f+='"';i++}else q=false}else f+=c}else if(c==='"')q=true;else if(c===','){r.push(f);f=''}else if(c==='\n'){r.push(f.replace(/\r$/,''));rows.push(r);r=[];f=''}else f+=c}if(f||r.length){r.push(f);rows.push(r)}
const G=new Map();let bad=0;rows.slice(1).forEach((x,i)=>{const[g,color,name,la,lo,note]=x.map(s=>s.trim());if(!g)return;const lat=+la,lon=+lo;if(!name||!la||!lo||!(Math.abs(lat)<=85)||!(Math.abs(lon)<=180)){console.log('line '+(i+2)+' skipped: it needs a name, lat and lon');bad++;return}
 if(!G.has(g))G.set(g,{id:G.size+1,jp:'',en:g,color:/^#[0-9a-f]{6}$/i.test(color)?color:'#3f7fd8',total:0,pop:0,pts:[]});const s=G.get(g);s.pts.push([String(i+1),note||'',lat,lon,0,0,'',name,3]);s.total=s.pts.length});
fs.writeFileSync('places.json',JSON.stringify([...G.values()]));console.log(`${[...G.values()].reduce((a,s)=>a+s.pts.length,0)} places in ${G.size} groups${bad?', '+bad+' lines skipped':''}`);
