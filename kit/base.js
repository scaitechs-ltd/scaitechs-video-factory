const N='#121B36';let B='#1DA1E8',B2='#0F6CBD',B3='#0a4f92';const Y='#F4C22F',R='#FF6152',G='#20B79F',DG='#1B9E5A',L='#F3F7FC';
let IC={};let CX=null;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,p)=>a+(b-a)*p;
const out=p=>1-Math.pow(1-p,3), io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2, back=p=>1+2.2*Math.pow(p-1,3)+1.2*Math.pow(p-1,2);
let T=0; const P=(a,d=.4,e=out)=>e(cl((T-a)/d));
const ico=(n,s,c='currentColor',w=2.2)=>`<svg width=${s} height=${s} viewBox="0 0 24 24" fill=none stroke="${c}" stroke-width=${w} stroke-linecap=round stroke-linejoin=round style="flex:none">${IC[n]}</svg>`;
let uid=0;
const cyl=(w,h,c,label,o={})=>{const e=w*.15,k=o.dead?'#5b6684':c;return `<svg width=${w} height=${h+e} viewBox="0 0 ${w} ${h+e}"><defs><linearGradient id=c${++uid} x1=0 x2=1><stop offset=0 stop-color=#000 stop-opacity=.0 /><stop offset=.3 stop-color=#fff stop-opacity=.14 /><stop offset=1 stop-color=#000 stop-opacity=.22 /></linearGradient></defs>
<path d="M0 ${e}V${h}A${w/2} ${e} 0 0 0 ${w} ${h}V${e}Z" fill="${k}"/><path d="M0 ${e}V${h}A${w/2} ${e} 0 0 0 ${w} ${h}V${e}Z" fill="url(#c${uid})"/><ellipse cx=${w/2} cy=${e} rx=${w/2} ry=${e} fill="${k}"/><ellipse cx=${w/2} cy=${e} rx=${w/2} ry=${e} fill="#ffffff55"/>
${(L=>{const f=Math.min(w*.27,w*.88/(Math.max(...L.map(q=>q.length),1)*.62));return L.map((q,i)=>`<text x=${w/2} y=${h*.6+f*.35+(i-(L.length-1)/2)*f*1.08} text-anchor=middle font-family=I font-weight=800 font-size=${f} fill="#fff">${q}</text>`).join("")})(String(label||"").length>7?String(label).replace(","," ").split(/\s+/):[String(label||"")])}</svg>`};
// box: absolutely positioned html, x,y = centre
const at=(x,y,html,o={})=>`<div class="a ${o.c||''}" style="left:${x}px;top:${y}px;transform:translate(-50%,-50%) scale(${o.s??1}) rotate(${o.r||0}deg);opacity:${o.o??1};${o.st||''}">${html}</div>`;
const tl=(x,y,html,o={})=>`<div class="a ${o.c||''}" style="left:${x}px;top:${y}px;opacity:${o.o??1};transform:translate(${o.dx||0}px,${o.dy||0}px) scale(${o.s??1});transform-origin:0 50%;${o.st||''}">${html}</div>`;
const rise=(x,y,html,t0,st,o={})=>{const p=P(t0,.38);return p<=0?'':tl(x,y,html,{c:'h',o:cl(p*1.6),dy:(1-p)*34,st,...o})};
const pop=(x,y,html,t0,o={})=>{const p=cl((T-t0)/.38);return p<=0?'':at(x,y,html,{...o,s:back(p)*(o.s??1),o:cl(p*3)*(o.o??1)})};
const tile=(w,h,bg,html,fs=52,fg='#fff')=>`<div class=tile style="width:${w}px;height:${h}px;background:${bg};color:${fg};font-size:${fs}px">${html}</div>`;
const pill=(bg,html,fs=38,fg='#fff',pad='14px 34px')=>`<div class=pill style="background:${bg};color:${fg};font-size:${fs}px;padding:${pad}">${html}</div>`;
const line=(x1,y1,x2,y2,c,w=10,o={})=>{const p=o.p??1;if(p<=0)return '';return `<line x1=${x1} y1=${y1} x2=${lerp(x1,x2,p)} y2=${lerp(y1,y2,p)} stroke="${c}" stroke-width=${w} stroke-linecap=round ${o.d?`stroke-dasharray="${o.d}" stroke-dashoffset=${o.off||0}`:''} opacity=${o.o??1} />`};
const dots=(x1,y1,x2,y2,c,sp=1.1,n=3,a=0,b=1,r=13)=>{let s='';for(let i=0;i<n;i++){const p=((T*sp+i/n)%1);if(p<a||p>b)continue;s+=`<circle cx=${lerp(x1,x2,p)} cy=${lerp(y1,y2,p)} r=${r} fill="${c}"/>`}return s};
const svg=(h)=>`<svg class=a style="left:0;top:0" width=1080 height=1920>${h}</svg>`;
const blocks=(c,o,sp=40)=>{let s='';for(let i=0;i<16;i++){const x=(i*317)%1080,y=(((i*571)%2100)+T*sp*(1+i%3*.5))%2100-120;s+=`<rect x=${x} y=${y} width=${90+i%3*50} height=${46+i%2*26} rx=14 fill="${c}" opacity="${o}" />`}return svg(s)};
const mmss=s=>`${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,'0')}`;
const illus=(c='#ffffffb0')=>at(540,1512,'Illustrative example',{st:`font-size:30px;font-weight:600;color:${c}`});
const tnum='font-variant-numeric:tabular-nums;';
