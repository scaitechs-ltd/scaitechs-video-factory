const N='#121B36',N2='#0b1023',B='#1DA1E8',B2='#0F6CBD',Y='#F4C22F',R='#FF6152',G='#20B79F',DG='#1B9E5A',L='#F1F6FC',MU='#8fa3c8';
let IC={}, IMG={}, T=0, uid=0;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,p)=>a+(b-a)*p;
const out=p=>1-Math.pow(1-p,3), io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2, back=p=>1+2.2*Math.pow(p-1,3)+1.2*Math.pow(p-1,2), li=p=>p;
const P=(a,d=.4,e=out)=>e(cl((T-a)/d));
const bump=(a,d=.45)=>Math.sin(cl((T-a)/d)*Math.PI);
const shake=(a,k=12,d=.55)=>T<a?0:Math.max(0,1-(T-a)/d)*k*Math.sin((T-a)*60);
const ico=(n,s,c='currentColor',w=2.1)=>`<svg width=${s} height=${s} viewBox="0 0 24 24" fill=none stroke="${c}" stroke-width=${w} stroke-linecap=round stroke-linejoin=round style="flex:none">${IC[n]||''}</svg>`;
const at=(x,y,html,o={})=>`<div class="a ${o.c||''}" style="left:${x}px;top:${y}px;transform:translate(-50%,-50%) scale(${o.s??1}) rotate(${o.r||0}deg);opacity:${o.o??1};${o.st||''}">${html}</div>`;
const tl=(x,y,html,o={})=>`<div class="a ${o.c||''}" style="left:${x}px;top:${y}px;opacity:${o.o??1};transform:translate(${o.dx||0}px,${o.dy||0}px) scale(${o.s??1});transform-origin:0 50%;${o.st||''}">${html}</div>`;
const rise=(x,y,html,t0,st='',o={})=>{const p=P(t0,.4);return p<=0?'':tl(x,y,html,{c:'h',o:cl(p*1.6)*(o.o??1),dy:(1-p)*40,st})};
const riseC=(x,y,html,t0,st='',o={})=>{const p=P(t0,.4);return p<=0?'':at(x,y+(1-p)*40,html,{c:'h',o:cl(p*1.6)*(o.o??1),st})};
const pop=(x,y,html,t0,o={})=>{const p=cl((T-t0)/.4);return p<=0?'':at(x,y,html,{...o,s:back(p)*(o.s??1),o:cl(p*3)*(o.o??1)})};
const tile=(w,h,bg,html,fs=44,fg='#fff',st='')=>`<div class=tile style="width:${w}px;height:${h}px;background:${bg};color:${fg};font-size:${fs}px;${st}">${html}</div>`;
const pill=(bg,html,fs=34,fg='#fff',pad='12px 30px')=>`<div class=pill style="background:${bg};color:${fg};font-size:${fs}px;padding:${pad}">${html}</div>`;
const line=(x1,y1,x2,y2,c,w=9,o={})=>{const p=o.p??1;return p<=0?'':`<line x1=${x1} y1=${y1} x2=${lerp(x1,x2,p)} y2=${lerp(y1,y2,p)} stroke="${c}" stroke-width=${w} stroke-linecap=round ${o.d?`stroke-dasharray="${o.d}" stroke-dashoffset=${o.off||0}`:''} opacity=${o.o??1} />`};
const dots=(x1,y1,x2,y2,c,sp=1.1,n=3,a=0,b=1,r=11)=>{let s='';for(let i=0;i<n;i++){const p=(((T+9)*sp+i/n)%1);if(p<a||p>b)continue;s+=`<circle cx=${lerp(x1,x2,p)} cy=${lerp(y1,y2,p)} r=${r} fill="${c}"/>`}return s};
const svg=(h,st='')=>`<svg class=a style="left:0;top:0;${st}" width=1920 height=1080>${h}</svg>`;
const bg=c=>`<div class=a style="inset:0;background:${c}"></div>`;
const blocks=(c,o,sp=36)=>{let s='';for(let i=0;i<20;i++){const y=(i*173)%1000,x=(((i*457)%2300)+(T+5)*sp*(1+i%3*.5))%2300-200;s+=`<rect x=${x} y=${y} width=${90+i%3*46} height=${42+i%2*24} rx=13 fill="${c}" opacity="${o}" />`}return svg(s)};
const glow=()=>`<div class=a style="inset:0;background:radial-gradient(700px 520px at ${1500+80*Math.sin(T*.5)}px 200px,#bfe3ff,transparent),radial-gradient(620px 480px at ${330+70*Math.cos(T*.4)}px 900px,#c9f5e6,transparent),${L}"></div>`;
const cyl=(w,h,c,label,o={})=>{const e=w*.15;const i=++uid;return `<svg width=${w} height=${h+e} viewBox="0 0 ${w} ${h+e}"><defs><linearGradient id=c${i} x1=0 x2=1><stop offset=0 stop-color=#000 stop-opacity=0 /><stop offset=.3 stop-color=#fff stop-opacity=.16 /><stop offset=1 stop-color=#000 stop-opacity=.22 /></linearGradient></defs><path d="M0 ${e}V${h}A${w/2} ${e} 0 0 0 ${w} ${h}V${e}Z" fill="${c}"/><path d="M0 ${e}V${h}A${w/2} ${e} 0 0 0 ${w} ${h}V${e}Z" fill="url(#c${i})"/><ellipse cx=${w/2} cy=${e} rx=${w/2} ry=${e} fill="${c}"/><ellipse cx=${w/2} cy=${e} rx=${w/2} ry=${e} fill="#ffffff55"/><text x=${w/2} y=${(h+e)*.66} text-anchor=middle font-family=I font-weight=800 font-size=${o.fs||w*.27} fill="#fff">${label}</text></svg>`};
// a disk: flat slab with a lamp
const disk=(w,c,label,o={})=>`<div style="position:relative;width:${w}px;height:${w*.34}px;border-radius:${w*.07}px;background:linear-gradient(180deg,${c},${o.c2||'#0a4f90'});box-shadow:0 14px 34px #0004;display:flex;align-items:center;gap:${w*.05}px;padding:0 ${w*.07}px;font-size:${o.fs||w*.125}px;white-space:nowrap;letter-spacing:-.01em">${ico('hard-drive',w*.17,'#fff',2.2)}<span>${label}</span><i style="position:absolute;right:${w*.035}px;bottom:${w*.035}px;width:${w*.035}px;height:${w*.035}px;border-radius:99px;background:${o.lamp||'#8effc6'};opacity:${.55+.45*Math.sin(T*9)}"></i></div>`;
const x_=(s,c=R)=>`<svg width=${s} height=${s} viewBox="-50 -50 100 100"><circle r=48 fill="${c}"/><path d="M-19 -19L19 19M19 -19L-19 19" stroke="#fff" stroke-width=12 stroke-linecap=round /></svg>`;
const ok_=(s,c=G,p=1)=>`<svg width=${s} height=${s} viewBox="-50 -50 100 100"><circle r=48 fill="${c}"/><path d="M-22 2L-6 18L23 -16" fill=none stroke="#fff" stroke-width=12 stroke-linecap=round stroke-linejoin=round stroke-dasharray=70 stroke-dashoffset=${70*(1-p)} /></svg>`;
const pod=(w,label,c=B,o={})=>tile(w,w*.4,c,ico(o.i||'container',w*.17,'#fff',2.2)+label,o.fs||w*.135);
const illus=(dark=1)=>tl(1490,44,pill(dark?'#ffffff24':'#121B3617','Illustrative example',30,dark?'#fff':N,'10px 26px'));

