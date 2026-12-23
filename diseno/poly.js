/* ================= POLYMARKET: precios públicos como referencia (PM); no entran en el modelo ================= */
function pmX(h,a){return PM&&PM.m?PM.m[h+a]:null}
/* precio medio de una selección del boleto, en porcentaje */
function pmDe(l){var x=pmX(l.h,l.a),q=x&&x.q,c=l.c,n,v=null;if(!q||l.m||l.f==='p')return'';var M=function(k){return q[k]?(q[k][0]+q[k][1])/2:null};
 if(l.f==='g'&&(c==='1X'||c==='X2')){n=M(c==='1X'?'g2':'g1');v=n==null?null:1-n}
 else if(/^[THA]u/.test(c)){n=M(l.f+c.replace('u','o'));v=n==null?null:1-n}
 else if(c==='BN'){n=M('gBS');v=n==null?null:1-n}
 else v=M(l.f+c);
 return v==null?'':Math.round(100*v)+'%'}
var PMZ='America/Mexico_City';
function pmDia(t){return new Date(t*6e4).toLocaleDateString('es-MX',{day:'numeric',month:'short',timeZone:PMZ}).replace('.','')}
function pmHora(t){return pmDia(t)+', '+new Date(t*6e4).toLocaleTimeString('es-MX',{hour:'2-digit',minute:'2-digit',hour12:false,timeZone:PMZ})}
function pmGraf(box,x,h,a){
 var H=x.h,W=Math.max(280,box.clientWidth),ch=W<560,al=ch?214:264,p=par(h,a),R=ch?98:128,L=34,T=12,B=26,n=H.length;if(n<2||!box.clientWidth)return;
 var mn=1,mx=0;H.forEach(function(r){for(var i=1;i<4;i++){mn=Math.min(mn,r[i]);mx=Math.max(mx,r[i])}});
 mn=Math.max(0,Math.floor(mn*10-.2)/10);mx=Math.min(1,Math.ceil(mx*10+.2)/10);
 var X=function(t){return L+(W-L-R)*(t-H[0][0])/(H[n-1][0]-H[0][0])},Y=function(v){return T+(al-T-B)*(1-(v-mn)/(mx-mn))};
 var co=[p[0],'var(--ink3)',p[1]],nm=[corto(h),'Empate',corto(a)],s='',ps=mx-mn>.55?.2:.1,i;
 for(var v=mn;v<=mx+1e-9;v+=ps)s+='<line class="pg" x1="'+L+'" x2="'+(W-R)+'" y1="'+Y(v)+'" y2="'+Y(v)+'"/><text x="'+(L-7)+'" y="'+(Y(v)+4.5)+'" text-anchor="end">'+Math.round(100*v)+'</text>';
 var nt=ch?3:5;for(i=0;i<nt;i++){var t=H[0][0]+(H[n-1][0]-H[0][0])*i/(nt-1);s+='<text x="'+X(t)+'" y="'+(al-6)+'" text-anchor="'+(i===0?'start':i===nt-1?'end':'middle')+'">'+pmDia(t)+'</text>'}
 [1,0,2].forEach(function(k){s+='<path d="'+H.map(function(r,j){return(j?'L':'M')+X(r[0]).toFixed(1)+' '+Y(r[k+1]).toFixed(1)}).join('')+'" style="stroke:'+co[k]+'"'+(k===1?' stroke-dasharray="5 4"':'')+'/>'});
 /* nombres al final de cada línea, separados para que no se encimen */
 var e=[0,1,2].map(function(k){var y=Y(H[n-1][k+1]);return{k:k,y:y,o:y,v:H[n-1][k+1]}}).sort(function(q,w){return q.y-w.y});
 for(i=1;i<3;i++)if(e[i].y-e[i-1].y<37)e[i].y=e[i-1].y+37;
 var so=e[2].y-(al-B-10);if(so>0){e[2].y-=so;for(i=1;i>=0;i--)if(e[i+1].y-e[i].y<37)e[i].y=e[i+1].y-37}
 e.forEach(function(q){s+='<circle cx="'+(W-R)+'" cy="'+q.o+'" r="4.5" style="fill:'+co[q.k]+'"/><text class="pn" x="'+(W-R+12)+'" y="'+(q.y-3)+'">'+nm[q.k]+'</text><text class="pv" x="'+(W-R+12)+'" y="'+(q.y+16)+'">'+Math.round(100*q.v)+'%</text>'});
 var lab='Probabilidad según Polymarket del '+pmDia(H[0][0])+' al '+pmDia(H[n-1][0])+'. '+[0,1,2].map(function(k){return nm[k]+': de '+Math.round(100*H[0][k+1])+' a '+Math.round(100*H[n-1][k+1])+' por ciento'}).join('. ');
 box.innerHTML='<svg class="pmg" width="'+W+'" height="'+al+'" viewBox="0 0 '+W+' '+al+'" role="img" tabindex="0" aria-label="'+lab+'">'+s+'<g class="pc" visibility="hidden"><line y1="'+T+'" y2="'+(al-B)+'"/>'+co.map(function(c){return '<circle r="4.5" style="fill:'+c+'"/>'}).join('')+'</g></svg><div class="pmt" hidden></div>';
 var g=box.querySelector('svg'),c=g.querySelector('.pc'),tt=box.querySelector('.pmt'),cur=n-1;
 var ver=function(j){cur=j;var r=H[j],x0=X(r[0]),li=c.querySelector('line');c.setAttribute('visibility','visible');li.setAttribute('x1',x0);li.setAttribute('x2',x0);[].forEach.call(c.querySelectorAll('circle'),function(o,k){o.setAttribute('cx',x0);o.setAttribute('cy',Y(r[k+1]))});
  tt.hidden=false;tt.innerHTML='<small>'+pmHora(r[0])+'</small>'+[0,1,2].map(function(k){return '<span><i style="background:'+co[k]+'"></i>'+nm[k]+'<b>'+Math.round(100*r[k+1])+'%</b></span>'}).join('');
  tt.style.left=Math.max(0,Math.min(W-tt.offsetWidth,x0>W/2?x0-tt.offsetWidth-12:x0+12))+'px'};
 var fuera=function(){c.setAttribute('visibility','hidden');tt.hidden=true};
 g.onpointermove=g.onpointerdown=function(ev){var px=ev.clientX-g.getBoundingClientRect().left,b=0;H.forEach(function(r,j){if(Math.abs(X(r[0])-px)<Math.abs(X(H[b][0])-px))b=j});ver(b)};
 g.onpointerleave=fuera;g.onblur=fuera;
 g.onkeydown=function(ev){var d=ev.key==='ArrowLeft'?-1:ev.key==='ArrowRight'?1:0;if(d){ev.preventDefault();ver(Math.max(0,Math.min(n-1,cur+d)))}}}
var pmV={},pmBox=pmC.lastChild,pmBL=pmL.lastChild,pmA=0;
polyP=function(){
 var h=CURM.h,a=CURM.a,x=pmX(h,a);if(S26.some(function(m){return m[1]===h&&m[2]===a}))x=null;
 pmC.hidden=pmL.hidden=!x;if(!x){pmBox.innerHTML=pmBL.innerHTML='';return}
 var viv=pmV[h+a],H=(viv||x).h,n=H.length,r=pj({h:h,a:a}),z=ODDS[h+a],nm=[corto(h),'Empate',corto(a)];
 var med=function(k){return x.q[k]?(x.q[k][0]+x.q[k][1])/2:0},ult=n?H[n-1].slice(1):[med('g1'),med('gX'),med('g2')];
 var d=[0,1,2].map(function(k){return n>1?Math.round(100*H[n-1][k+1])-Math.round(100*H[0][k+1]):0}),k=[0,1,2].sort(function(p,q){return Math.abs(d[q])-Math.abs(d[p])})[0];
 var fila=function(t,q){var s=q[0]+q[1]+q[2];return '<tr><td class="l">'+t+'</td>'+q.map(function(v){return '<td><b>'+Math.round(100*v/s)+'%</b></td>'}).join('')+'</tr>'};
 pmBox.innerHTML='<p class="frase">'+(n<2?'Este mercado acaba de abrir y todavía no hay historial.':Math.abs(d[k])<2?'En Polymarket casi no se ha movido desde el '+pmDia(H[0][0])+'.':'En Polymarket, '+(k===1?'el empate':nm[k])+(d[k]>0?' subió ':' bajó ')+Math.abs(d[k])+' puntos desde el '+pmDia(H[0][0])+'.')+'</p>'+(n>1?'<div class="pmw"></div>':'')+
  '<table class="din"><tr><th class="l">Probabilidad</th>'+nm.map(function(t){return '<th>'+t+'</th>'}).join('')+'</tr>'+fila('Polymarket',ult)+(z&&z.avg?fila('Casas',z.avg.map(function(o){return 1/o})):'')+fila('Modelo',[r.mk.H,r.mk.D,r.mk.A])+'</table>'+
  '<p class="tiny muted hmn">'+(viv?'Consultado ahora, a las '+viv.hr+'.':'Leído el '+(+PM.at.slice(8,10))+' de '+ML[+PM.at.slice(5,7)-1]+' a las '+PM.at.slice(11)+'.')+' Se han movido '+(x.v>=1000?Math.round(x.v/1000)+' mil':x.v)+' dólares'+(x.v<1000?', muy poco todavía para tomarlo en serio':'')+'. Es referencia: no cambia el modelo.</p><button class="btn ghost" data-pmv>Ver precio de ahora</button>';
 var w=pmBox.querySelector('.pmw');if(w){pmA=w.clientWidth;pmGraf(w,{h:H},h,a)}
 /* líneas con compra y venta cercanas */
 var F=[['Goles','gT'],['Ambos anotan','gBS'],['Goles de '+nm[0],'gH'],['Goles de '+nm[2],'gA'],['Córners','cT'],['Córners de '+nm[0],'cH'],['Córners de '+nm[2],'cA']],t='',X=mats(h,a).X;
 F.forEach(function(f){Object.keys(x.q).filter(function(c){return c.indexOf(f[1])===0&&med(c)>.08&&med(c)<.92}).sort(function(p,q){return parseFloat(p.slice(3))-parseFloat(q.slice(3))}).forEach(function(c){
  t+='<tr><td class="l">'+(f[1]==='gBS'?f[0]:f[0]+', más de '+c.slice(3))+'</td><td>'+Math.round(100*junta(X,[{f:c[0],c:c.slice(1)}]))+'%</td><td>'+Math.round(100*med(c))+'%</td><td>'+fmt(1/med(c),2)+'</td></tr>'})});
 pmBL.innerHTML='<p class="frase">Lo que calcula el modelo y lo que se paga en Polymarket. Solo salen líneas con un precio claro.</p><table class="din"><tr><th class="l">Selección</th><th>Modelo</th><th>Polymarket</th><th>En momio</th></tr>'+t+'</table><p class="tiny muted hmn">En córners casi no se ha operado, así que el precio puede estar mal puesto. No encontré mercado de tiros.</p>'};
/* consulta directa desde el navegador, solo si se toca el botón */
pmBox.addEventListener('click',function(e){var b=e.target.closest('[data-pmv]');if(!b)return;var h=CURM.h,a=CURM.a,x=pmX(h,a);b.disabled=true;b.textContent='Consultando…';
 Promise.all(x.tk.map(function(t){return fetch('https://data-api.polymarket.com/v2/prices-history?token_id='+encodeURIComponent(t)+'&interval=max&bucket_seconds=10800').then(function(r){if(!r.ok)throw 0;return r.json()})})).then(function(D){
  var S={},u=[null,null,null],H=[];D.forEach(function(d,k){d.data.forEach(function(z){var t=Math.floor(z.timestamp/10800)*180;(S[t]=S[t]||[null,null,null])[k]=+z.price})});
  Object.keys(S).map(Number).sort(function(p,q){return p-q}).forEach(function(t){u=u.map(function(v,k){return S[t][k]==null?v:S[t][k]});var s=u[0]+u[1]+u[2];if(u.indexOf(null)<0&&s>.94&&s<1.06)H.push([t].concat(u))});if(!H.length)throw 0;
  pmV[h+a]={h:H,hr:new Date().toLocaleTimeString('es-MX',{hour:'2-digit',minute:'2-digit',hour12:false})};if(CURM.h===h&&CURM.a===a)polyP()
 }).catch(function(){b.disabled=false;b.textContent='Ver precio de ahora';toast('No se pudo consultar Polymarket. Puede que tu red no lo permita')})});
if(window.ResizeObserver)new ResizeObserver(function(){var w=pmBox.querySelector('.pmw');if(w&&w.clientWidth&&w.clientWidth!==pmA){pmA=w.clientWidth;pmGraf(w,pmV[CURM.h+CURM.a]||pmX(CURM.h,CURM.a),CURM.h,CURM.a)}}).observe(pmC);
/* registro: una jugada por partido y mercado (la de más diferencia), al precio de compra o venta que había */
function polyReg(RP){if(!RP.length)return'';
 var F=[['Quién gana',/^g[12X]$/],['Goles',/^g(T|BS)/],['Goles por equipo',/^g[HA]/],['Córners',/^cT/],['Córners por equipo',/^c[HA]/]],hay={},E=F.map(function(){return{n:0,ok:0,u:0,pe:0}});
 RP.slice().sort(function(a,b){return a.c<b.c?-1:1}).forEach(function(r){F.forEach(function(f,i){var k=r.h+r.a+i,b=null;if(hay[k])return;
  Object.keys(r.q).forEach(function(c){if(!f[1].test(c))return;var q=r.q[c];[[q[0]/q[2],q[2],true],[(1-q[0])/(1-q[1]),1-q[1],false]].forEach(function(o){if(o[1]>.08&&o[0]>1.05&&(!b||o[0]>b.e))b={e:o[0],p:o[1],s:o[2],c:c}})});
  if(!b)return;hay[k]=1;var z=hecho({h:r.h,a:r.a,f:b.c[0],c:b.c.slice(1)}),e=E[i];
  if(z===true||z===false){var g=z===b.s;e.n++;e.ok+=g?1:0;e.u+=g?1/b.p-1:-1}else e.pe++})});
 return '<h3>Contra Polymarket</h3><p class="tiny muted hmn">Lo mismo, al precio de Polymarket y con mercados que las cuotas no cubrían. Una jugada por partido y mercado, cuando la diferencia pasa de 5%. No descuenta comisiones.</p><table class="din"><tr><th class="l">Mercado</th><th>Jugadas</th><th>Acertó</th><th>Resultado</th></tr>'+F.map(function(f,i){var e=E[i];return '<tr><td class="l">'+f[0]+(e.pe?'<small>'+e.pe+' por jugarse</small>':'')+'</td><td>'+e.n+'</td><td>'+(e.n?e.ok:'–')+'</td><td>'+(e.n?'<b>'+sg(e.u,1)+' u</b><small>'+sg(100*e.u/e.n,0)+'%</small>':'–')+'</td></tr>'}).join('')+'</table>'}
