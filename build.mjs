import {build} from 'esbuild';import fs from 'fs';
const w=await build({entryPoints:['src/paint.worker.js'],bundle:true,minify:true,write:false,format:'iife'});
await build({entryPoints:['src/main.js'],bundle:true,minify:true,format:'iife',outfile:'app.js',plugins:[{name:'worker',setup(b){b.onResolve({filter:/^worker:/},a=>({path:a.path,namespace:'w'}));b.onLoad({filter:/.*/,namespace:'w'},()=>({contents:w.outputFiles[0].text,loader:'text'}))}}]});
fs.copyFileSync('src/index.html','index.html');console.log('built app.js');
