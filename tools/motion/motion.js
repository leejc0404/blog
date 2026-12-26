// 움직임 도구 MO (7번 쇼츠 · 15번 몽이 클립). 뜻과 고르는 법은 blog/Motion-Guide.md. 모두 시각 t 만으로 값이 정해진다(난수·시계 없음).
window.MO=(()=>{const c=x=>Math.max(0,Math.min(1,x)),PI=Math.PI;
const E={lin:x=>c(x),in:x=>c(x)**3,out:x=>1-(1-c(x))**3,io:x=>{x=c(x);return x<.5?4*x**3:1-(-2*x+2)**3/2},
 back:x=>{x=c(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2},
 bounce:x=>{x=c(x);const n=7.5625,d=2.75;if(x<1/d)return n*x*x;if(x<2/d)return n*(x-=1.5/d)*x+.75;if(x<2.5/d)return n*(x-=2.25/d)*x+.9375;return n*(x-=2.625/d)*x+.984375},
 spring:x=>{x=c(x);return x===1?1:1-Math.exp(-6*x)*Math.cos(x*PI*3)}};
const ez=e=>typeof e==='function'?e:E[e||'out'],go=(t,at,d,e)=>ez(e)((t-at)/d),mix=(a,b,p)=>a+(b-a)*p;
return{...E,go,mix,
 // 키프레임: kf(t,[[시각,값],[시각,값,'이징'],…]) — 이징은 그 칸으로 들어올 때 쓴다
 kf:(t,K)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0]){const[a,v]=K[i-1],[b,w,e]=K[i];return mix(v,w,ez(e||'io')((t-a)/(b-a)))}return K[K.length-1][1]},
 // 스태거: i번째 항목의 진행값
 stag:(t,at,i,gap=.07,d=.28,e='out')=>go(t,at+i*gap,d,e),
 // 켄 번스: 장면 진행 p(0~1) → 확대·이동. 등속
 ken:(p,o={})=>({s:mix(o.from??1,o.to??1.08,c(p)),x:mix(0,o.dx??0,c(p)),y:mix(0,o.dy??0,c(p))}),
 // 슬로 드리프트: 멈춘 화면을 살아 있게 하는 느린 흔들림(px)
 drift:(t,a=8,w=.9)=>({x:Math.sin(t*w)*a,y:Math.cos(t*w*.73)*a*.6}),
 // 패럴랙스: 카메라가 cam px 움직일 때 깊이 z(0=먼 배경, 1=피사체, 1.5=앞)의 이동
 par:(cam,z)=>-cam*z,
 // 스피드 램프: 시각을 구부린다. at 앞뒤 w초 동안 느리게(slow배) 간 뒤 따라잡는다. 돌려준 시각을 그림 함수에 넣는다
 ramp:(t,at,w=.5,slow=.25)=>{const a=at-w/2,b=at+w/2,r=w*(1-slow),z=b+w;if(t<=a)return t;if(t<=b)return a+(t-a)*slow;if(t<z)return b-r+(t-b)+r*E.io((t-b)/w);return t},
 // 스톱모션: 시각을 초당 fps 칸으로 끊는다(8~12)
 step:(t,fps=10)=>Math.floor(t*fps+1e-6)/fps,
 // 부딪힘 흔들림(px): 점점 잦아든다
 shake:(t,at,d=.35,a=14)=>{const u=t-at;return u<0||u>d?0:Math.sin(u*70)*a*(1-u/d)},
 // 눌림·늘어남: 닿는 순간 v 만큼 납작해졌다 돌아온다 → {x,y} 배율(부피 유지)
 squash:(t,at,d=.32,v=.16)=>{const u=(t-at)/d;if(u<0||u>1)return{x:1,y:1};const k=v*Math.cos(u*PI*2)*(1-u);return{x:1+k,y:1/(1+k)}},
 // 타입라이터: at 부터 초당 cps 글자
 type:(s,t,at,cps=14)=>[...s].slice(0,Math.max(0,Math.floor((t-at)*cps+1e-6))).join(''),
 // 돌리 줌: 배경은 커지고 피사체는 그대로 → {bg, fg} 배율
 dolly:(p,k=.35)=>({bg:1+k*E.io(p),fg:1}),
 // 모션 블러(캔버스): 빠르게 움직이는 동안만. draw(시각) 을 지난 시각의 옅은 잔상과 함께 그린다
 blur:(g,t,draw,n=4,dt=.008)=>{for(let i=n-1;i>=0;i--){g.save();if(i)g.globalAlpha*=.45*(1-i/n);draw(t-i*dt);g.restore()}},
 // 비네팅(캔버스): a=.35 안팎
 vig:(g,W,H,a=.35)=>{const r=g.createRadialGradient(W/2,H*.47,H*.28,W/2,H*.47,H*.68);r.addColorStop(0,'rgba(0,0,0,0)');r.addColorStop(1,`rgba(0,0,0,${a})`);g.save();g.fillStyle=r;g.fillRect(0,0,W,H);g.restore()}}})();
