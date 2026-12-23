/* Simulated SonicCell for tests: replaces navigator.usb and answers Roland SysEx from a memory map.
   window.mem = synth memory, window.notes = notes received, window.NM = sound names by "msb/lsb/program". */
(()=>{const mem={};window.mem=mem;window.notes=[];let q=[],w=null,rx=[];
const ck=a=>(128-a.reduce((x,y)=>x+y,0)%128)%128,K=a=>((a[0]*128+a[1])*128+a[2])*128+a[3];
const H=s=>s.split(' ').map(x=>parseInt(x,16)),st=(a,d)=>d.forEach((v,i)=>mem[K(a)+i]=v);
st([16,0,0,0],H('53 65 71 3a 54 65 6d 70 6c 61 74 65 00 10 01 01').concat(Array(40).fill(0)));
for(let i=0;i<16;i++)st([16,0,32+i,0],H('00 01 00 00 57 40 00 64 40 40 40 02 02 19 02 08 00 40 40 40 40 40 40 00 7f 00 00 00 7f 00 00 01 00 40 40 40 40 40 40 40 40 40 40 40 40 40 40 40 40').map((v,j)=>j==0?i:v));
mem[K([16,0,41,4])]=86;
const exists=(m,l,n)=>m==87?(l<2||l>=64&&l<71):m==86?(l==0||l==64&&n<32):m==121?l==0:m==120?l==0:m==93?(l==11&&n<20):false;
window.NM={};const nm=(m,l,n)=>NM[m+'/'+l+'/'+n]||(m==87&&l<2&&n>3?'INIT PATCH':(m+'.'+l+' Snd'+n));
const loadp=p=>{const b=K([16,0,32+p,4]),t=[mem[b],mem[b+1],mem[b+2]];if(!exists(...t))return;const r=[86,92,120].includes(t[0]),v=p*32,a=[17+(v>>7),(v&127)+(r?16:0),0,0];
 const s=nm(...t).padEnd(12).slice(0,12);setTimeout(()=>st(a,[...s].map(c=>c.charCodeAt()).concat(t[2]%39)),30)};
for(let i=0;i<16;i++)loadp(i);
const push=b=>{const c=[];for(let i=0;i<b.length;i+=3){const s=b.slice(i,i+3),l=i+3>=b.length;c.push(l?4+s.length:4,s[0],s[1]||0,s[2]||0)}for(let i=0;i<c.length;i+=512)q.push(c.slice(i,i+512));pump()};
const pump=()=>{if(w&&q.length){const r=w;w=null;r({status:'ok',data:new DataView(new Uint8Array(q.shift()).buffer)})}};
const ep=(d,n)=>({direction:d,endpointNumber:n,type:'bulk',packetSize:512});
const cfg={configurationValue:1,interfaces:[{interfaceNumber:2,alternates:[{alternateSetting:0,endpoints:[ep('out',3),ep('in',2)]}]}]};
const d={vendorId:0x582,productId:0xc2,productName:'SonicCell',configurations:[cfg],configuration:cfg,open:async()=>{},close:async()=>{},claimInterface:async()=>{},transferIn:()=>new Promise(r=>{w=r;pump()}),
transferOut:async(n,p)=>{if(p[0]!=4&&(p[0]<5||p[0]>7)){(()=>{for(let i=0;i<p.length;i+=4)notes.push([p[i+1],p[i+2],p[i+3],performance.now()])})();return{status:'ok'}}
 const L=[0,0,2,3,3,1,2,3];for(let i=0;i<p.length;i+=4)for(let k=1;k<=L[p[i]&15];k++)rx.push(p[i+k]);
 if(rx.at(-1)==0xf7){const m=rx;rx=[];const pl=m.slice(7,-2);if(ck(pl)!=m.at(-2))throw Error('ck');const a=pl.slice(0,4);
 if(m[6]==0x12){st(a,pl.slice(4));if(a[0]==16&&a[2]>=32&&a[2]<48&&a[3]<=4&&a[3]+pl.length-4>4)loadp(a[2]-32)}
 else{const z=pl[6]*128+pl[7],b=[...a];for(let i=0;i<z;i++)b.push(mem[K(a)+i]||0);setTimeout(()=>push([240,65,16,0,0,37,18,...b,ck(b),247]),1)}}return{status:'ok'}}};
Object.defineProperty(navigator,'usb',{value:{requestDevice:async()=>d,getDevices:async()=>[],addEventListener(){}}})})()
