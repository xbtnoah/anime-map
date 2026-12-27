import {JP,JB} from './jp.js';
// Land and sea painted from real height and depth data
const cl=(v,a=0,b=1)=>v<a?a:v>b?b:v,mix=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t];
const st=(x,s)=>{if(x<=s[0][0])return s[0][1];for(let i=1;i<s.length;i++)if(x<s[i][0])return mix(s[i-1][1],s[i][1],(x-s[i-1][0])/(s[i][0]-s[i-1][0]));return s[s.length-1][1]};
const SEA=[[-7000,[24,34,104]],[-3500,[31,49,132]],[-1200,[38,74,166]],[-250,[50,112,196]],[-60,[74,158,210]],[-8,[132,206,214]],[0,[178,226,216]]];
const LAND=[[0,[142,170,120]],[40,[122,162,112]],[200,[78,134,100]],[700,[52,110,96]],[1400,[62,98,98]],[2000,[124,108,112]],[2600,[176,150,146]]];
const h2=(x,y)=>{let n=Math.imul(x|0,374761393)+Math.imul(y|0,668265263);n=Math.imul(n^(n>>>13),1274126177);return((n^(n>>>16))>>>0)/4294967295};
const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return (h2(i,j)*(1-u)+h2(i+1,j)*u)*(1-v)+(h2(i,j+1)*(1-u)+h2(i+1,j+1)*u)*v};
const cache=new Map();
async function dem(z,x,y){const n=1<<z;if(y<0||y>=n)return null;x=((x%n)+n)%n;const k=z+'/'+x+'/'+y;if(!cache.has(k)){if(cache.size>260)cache.delete(cache.keys().next().value);cache.set(k,(async()=>{const r=await fetch(`https://s3.amazonaws.com/elevation-tiles-prod/terrarium/${k}.png`);if(!r.ok)return null;const b=await createImageBitmap(await r.blob(),{colorSpaceConversion:'none',premultiplyAlpha:'none'});const c=new OffscreenCanvas(256,256),g=c.getContext('2d',{willReadFrequently:true});g.drawImage(b,0,0);const d=g.getImageData(0,0,256,256).data,o=new Float32Array(65536);for(let i=0;i<65536;i++)o[i]=d[i*4]*256+d[i*4+1]+d[i*4+2]/256-32768;return o})().catch(()=>null))}return cache.get(k)}
self.onmessage=async e=>{const{id,z,x,y,f}=e.data;try{const b=await paint(z,x,y,f);self.postMessage({id,b},[b])}catch(er){self.postMessage({id,err:String(er.message||er)})}};
async function paint(z,x,y,FL){const T=await Promise.all([dem(z,x,y),dem(z,x-1,y),dem(z,x+1,y),dem(z,x,y-1),dem(z,x,y+1)]);const M=T[0];if(!M)throw new Error('no height tile');
 const at=(i,j)=>{if(i<0)return T[1]?T[1][j*256+256+i]:M[j*256];if(i>255)return T[2]?T[2][j*256+i-256]:M[j*256+255];if(j<0)return T[3]?T[3][(256+j)*256+i]:M[i];if(j>255)return T[4]?T[4][(j-256)*256+i]:M[255*256+i];return M[j*256+i]};
 let mx=-1e9;for(let i=0;i<65536;i+=7)if(M[i]>mx)mx=M[i];const S=mx<0?256:512,Z=256/S,c=new OffscreenCanvas(S,S),g=c.getContext('2d'),im=g.createImageData(S,S),d=im.data;const lat=Math.atan(Math.sinh(Math.PI*(1-2*(y+.5)/(1<<z)))),mp=40075016*Math.cos(lat)/256/(1<<z);const ez=z<7?3.4:z<10?2.3:1.35;
 const bl=(u,v)=>{const i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j;const J=q=>q;return (at(cl(i,-1,256),cl(j,0,255))*(1-a)+at(cl(i+1,-1,256),cl(j,0,255))*a)*(1-b)+(at(cl(i,0,255),cl(j+1,-1,256))*(1-a)+at(cl(i+1,0,255),cl(j+1,-1,256))*a)*b};
 const flag=FL;let mk=null;if(flag){const n=1<<z,X0=x/n,Y0=y/n;const mc=new OffscreenCanvas(S,S),q=mc.getContext('2d',{willReadFrequently:true});q.fillStyle=q.strokeStyle='#fff';q.lineJoin='round';q.lineWidth=Math.max(5,S*n/9000);q.beginPath();let any=0;const px=a=>((a+180)/360-X0)*n*S,py=b=>{const r=b*Math.PI/180;return((1-Math.asinh(Math.tan(r))/Math.PI)/2-Y0)*n*S};JP.forEach((r,i)=>{const b=JB[i];if(px(b[2])<-9||px(b[0])>S+9||py(b[1])<-9||py(b[3])>S+9)return;any=1;r.forEach((p,j)=>j?q.lineTo(px(p[0]),py(p[1])):q.moveTo(px(p[0]),py(p[1])));q.closePath()});if(any){q.fill();q.stroke();mk=q.getImageData(0,0,S,S).data}}
 const CX=(138.05+180)/360*256*256,CY=(1-Math.asinh(Math.tan(36.25*Math.PI/180))/Math.PI)/2*256*256,CR=1.5/360*256*256;
 const wx=x*256,wy=y*256,f=Math.pow(2,8-Math.min(z,14));
 for(let j=0;j<S;j++)for(let i=0;i<S;i++){const u=(i+.5)*Z-.5,v=(j+.5)*Z-.5;const h=bl(u,v);const e=1.0;const hx=(bl(u+e,v)-bl(u-e,v))/(2*e*mp)*ez,hy=(bl(u,v+e)-bl(u,v-e))/(2*e*mp)*ez;const l=Math.hypot(hx,hy,1),nx=-hx/l,ny=-hy/l,nz=1/l;const X=(wx+u)*f,Y=(wy+v)*f;let k;
  if(h<=.2){const n=vn(X*.09,Y*.09)*.6+vn(X*.31,Y*.31)*.4;k=st(h+(n-.5)*Math.min(160,-h*.4),SEA);const w=vn(X*.9+n*4,Y*2.6)-.5;k=[k[0]+w*7,k[1]+w*9,k[2]+w*9]}
  else{const n=vn(X*.5,Y*.5)*.55+vn(X*1.7,Y*1.7)*.45;k=st(h*(.8+.4*n),LAND);const steep=cl((1-nz)*2.4);k=mix(k,[70,92,110],steep*.45);const dp=(n-.5)*26;k=[k[0]+dp*.8,k[1]+dp,k[2]+dp*.7];
   const sn=cl((h-(2050+n*520-(lat>.68?900:lat>.63?350:0)))/420)*cl((nz-.35)*2.6);k=mix(k,[250,244,250],sn);
   const sun=cl(nx*-.80+ny*.06+nz*.60),sh=cl(sun*1.45);const lit=[k[0]*1.30+16,k[1]*1.04+2,k[2]*.80],dk=[k[0]*.40+22,k[1]*.44+22,k[2]*.66+58];k=mix(dk,lit,sh);k=mix(k,[255,196,140],cl(-nx*1.1-.38)*.5)}
  if(flag&&h>.2){const inn=mk?mk[(j*S+i)*4+3]/255:0;const sun=cl(nx*-.74+ny*-.10+nz*.64),sh=cl((sun-.18)*1.55);const gx=(wx+u)*Math.pow(2,8-z),gy=(wy+v)*Math.pow(2,8-z);const r=Math.hypot(gx-CX,gy-CY)/CR,ed=cl((1-r)*CR/(Math.pow(2,8-z)*1.2)+.5);const wh=mix([158,152,204],[255,251,246],sh),rd=mix([112,4,52],[226,24,46],sh);const fl=mix(wh,rd,ed);const g2=.55+.45*sh;const fo=[46*g2+14,74*g2+16,140*g2+20];k=mix(fo,fl,inn)}
  const o=(j*S+i)*4;d[o]=k[0];d[o+1]=k[1];d[o+2]=k[2];d[o+3]=255}
 g.putImageData(im,0,0);const b=await c.convertToBlob({type:'image/webp',quality:.92});return b.arrayBuffer()}
export{paint,dem,vn};
