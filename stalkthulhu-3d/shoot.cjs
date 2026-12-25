const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const [,,mode,a,b,out]=process.argv;const root=__dirname;
const s=http.createServer((q,r)=>{const f=path.join(root,q.url.split('?')[0]=='/'?'index.html':q.url.split('?')[0]);if(!f.startsWith(root)||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':'text/html'});r.end(fs.readFileSync(f))});
s.listen(0,async()=>{const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await br.newPage({viewport:{width:720,height:1280}});let bad=0;p.on('pageerror',e=>{console.log('ERR',e.message);bad=1});p.on('console',m=>{if(m.type()=='error')console.log(m.text().slice(0,600))});
await p.goto(`http://localhost:${s.address().port}/`);await p.waitForFunction('window.ready',{timeout:20000});fs.mkdirSync(out,{recursive:true});
const ts=mode=='times'?a.split(',').map((x,i)=>[+x,i]):[];if(mode=='frames')for(let i=+a;i<+b;i++)ts.push([i/60,i]);
const t0=Date.now();for(const[t,i]of ts){const f=`${out}/${String(i).padStart(4,'0')}.jpg`;if(mode=='frames'&&fs.existsSync(f))continue;const d=await p.evaluate(t=>window.shot(t),t);fs.writeFileSync(f+'.tmp',Buffer.from(d.split(',')[1],'base64'));fs.renameSync(f+'.tmp',f)}
console.log('ms/frame',(Date.now()-t0)/ts.length);await br.close();s.close()});
