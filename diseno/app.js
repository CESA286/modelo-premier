/* ===== Diseño «La franja»: se ejecuta dentro del código de la app (tools/hacer_sitio.py) ===== */
(function(){
var D=document,oscuro=matchMedia('(prefers-color-scheme: dark)'),HOY=Date.now();
var FL='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg>',FLI='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 5-7 7 7 7"/></svg>',AB='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
function el(t,c,h){var e=D.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
/* ---- colores de camiseta: primero el principal; si no se distingue del fondo o del rival, el alterno ---- */
var KIT=LIGA.kit;
function rgb(c){var n=parseInt(c.slice(1),16);return[n>>16,n>>8&255,n&255]}
function lum(c){var q=rgb(c).map(function(v){v/=255;return v<=.04?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*q[0]+.7152*q[1]+.0722*q[2]}
function con(a,b){var x=lum(a),y=lum(b);return(Math.max(x,y)+.05)/(Math.min(x,y)+.05)}
function dis(a,b){var p=rgb(a),q=rgb(b);return Math.sqrt(Math.pow(p[0]-q[0],2)*.9+Math.pow(p[1]-q[1],2)*1.5+Math.pow(p[2]-q[2],2)*.7)}
function kits(t){var k=(KIT[t]||CREST[t]||['#777777','#dddddd']).slice(0,2),f=oscuro.matches?'#1f2124':'#ffffff';return k.filter(function(c){return con(c,f)>1.32}).concat(oscuro.matches?['#c9ccd2']:['#3c3f46'])}
function tinta(c){return con(c,'#16171a')>=con(c,'#ffffff')?'#16171a':'#ffffff'}
function par(h,a){var A=kits(h),B=kits(a),b=B.filter(function(c){return dis(c,A[0])>105})[0]||B[B.length-1];return[A[0],b]}
function franjita(mk,p){return '<span class="fr" aria-hidden="true"><i style="flex:'+mk.H+';background:'+p[0]+'"></i><i class="x" style="flex:'+mk.D+'"></i><i style="flex:'+mk.A+';background:'+p[1]+'"></i></span>'}
function franja(mk,p,cls){var m=Math.max(mk.H,mk.D,mk.A),s=function(v,k,c){return '<div class="'+k+(v===m?' gana':'')+(v<.24?' ch':'')+'" style="flex:'+v+' 1 0;'+(c?'background:'+c+';color:'+tinta(c):'')+'"><b>'+Math.round(v*100)+(v===m?'<small>%</small>':'')+'</b></div>'};
 return '<div class="franja '+(cls||'')+'" role="img" aria-label="Local '+Math.round(mk.H*100)+' por ciento, empate '+Math.round(mk.D*100)+', visitante '+Math.round(mk.A*100)+'">'+s(mk.H,'h',p[0])+s(mk.D,'x')+s(mk.A,'a',p[1])+'</div>'}
/* ---- fechas del calendario (hora de Ciudad de México) ---- */
var MS={ene:0,feb:1,mar:2,abr:3,may:4,jun:5,jul:6,ago:7,sep:8,oct:9,nov:10,dic:11},DS={Lun:'Lunes',Mar:'Martes','Mié':'Miércoles',Jue:'Jueves',Vie:'Viernes','Sáb':'Sábado',Dom:'Domingo'},ML=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
function cuando(f){var m=/^(\S+) (\d+) (\w{3})(?: · (\d+):(\d+))?/.exec(f.d)||[];if(!m[3])return{t:Infinity,dia:'Fecha por confirmar',h:''};var mo=MS[m[3]],y=+START.slice(0,4)+(mo<6?1:0);
 return{t:Date.UTC(y,mo,+m[2],+(m[4]||12)+6,+(m[5]||0)),dia:(DS[m[1]]||m[1])+' '+m[2]+' de '+ML[mo],h:m[4]?m[4]+':'+m[5]:'Hora por confirmar'}}
function pendientes(){return upcoming().filter(function(f){return cuando(f).t>HOY-7200000})}
function pj(f){var g=function(t,k){return $('autoInj').checked&&INJ[t]?INJ[t][k]:0};return predict(f.h,f.a,{mkt:SET.mk?mktFor(f.h,f.a):null,hAtk:g(f.h,'atk'),hDef:g(f.h,'def'),aAtk:g(f.a,'atk'),aDef:g(f.a,'def')})}
function corto(t){return LIGA.corto[t]||NAMES[t]}
/* ---- veredicto en palabras ---- */
function juicio(r,dr){var q=[r.mk.H,r.mk.D,r.mk.A],e=expRes(r),p=e.p,o=q.slice().sort(function(a,b){return b-a}),n=e.side==='h'?NAMES[r.h]:e.side==='a'?NAMES[r.a]:'',T=r.lh+r.la,g=T>=3.05?'Se esperan goles.':T<=2.4?'Se esperan pocos goles.':'Se espera un partido normal en goles.';
 if(e.side==='d'||o[0]-o[1]<.06)return{t:'Partido muy parejo',c:'Parejo',s:(n?n+' sale apenas por delante. ':'')+g+(dr?' Es candidato a empate.':'')};
 var t=p>=.6?'Gana '+n:p>=.5?'Favorito: '+n:n+', por poco';
 return{t:t,c:p>=.6?'Claro':p>=.5?'Favorito':'Por poco',s:(p>=.7?'Muy superior sobre el papel. ':p>=.6?'Es claro favorito. ':p>=.5?'Es favorito, pero no hay que confiarse. ':'Ventaja pequeña. ')+g+(dr?' Aun así, es candidato a empate.':'')}}
/* porcentajes en un solo tono: más intenso = más probable (rojo y verde quedan para ganar y perder) */
heat=function(v){return isFinite(v)?'background:color-mix(in srgb,var(--acc) '+Math.round(4+46*v)+'%,transparent);color:var(--ink)':''};
/* ================= JORNADA ================= */
/* veredicto de goles y de ambos anotan: solo desde 60%, que es donde en la prueba acierta 6 de cada 10 */
var vNor=null,vHay=LIGA.ver.o<1||LIGA.ver.b<1;
function vNorm(t){if(!vNor){var L=MATCHES.filter(function(m){return m[0]>='2025-08-01'});vNor={o:L.filter(function(m){return m[3]+m[4]>2}).length/L.length,b:L.filter(function(m){return m[3]>0&&m[4]>0}).length/L.length}}return vNor[t]}
function vGol(p,t){var s=p>=.5,q=s?p:1-p;return{s:s,q:q,ok:q>=LIGA.ver[t],t:t==='o'?(s?'Más de 2.5':'Menos de 2.5'):(s?'Sí':'No')}}
/* línea de goles más segura: más de 1.5 con 80% o menos de 3.5 con 70% */
function vSeg(o15,o35){var a=o15>=.795?{t:'Más de 1.5 goles',p:o15,k:'a'}:null,c=1-o35>=.695?{t:'Menos de 3.5 goles',p:1-o35,k:'c'}:null;return a&&c?(a.p-.8>c.p-.7?a:c):a||c}
function vCaja(p,t){var v=vGol(p,t),n=vNorm(t),d=Math.round(100*p)-Math.round(100*n),nom=t==='o'?'Más de 2.5':'Que anoten los dos';return '<div'+(v.ok?' class="vok"':'')+'><dt>'+(t==='o'?'Más o menos de 2.5':'Ambos anotan')+'</dt><dd>'+(v.ok?v.t:LIGA.ver[t]<1?'Sin favorito':'Sin veredicto')+'</dd><dd class="vq">'+(v.ok?'<b>'+Math.round(100*v.q)+'%</b>. '+(Math.abs(d)<2?'Es lo normal en la liga':Math.abs(d)+' puntos '+((d>0)===v.s?'más':'menos')+' que lo normal'):nom+': <b>'+Math.round(100*p)+'%</b>. Lo normal es '+Math.round(100*n)+'%')+'</dd></div>'}
function vCajaS(mk){var z=vSeg(mk.over(mk.tot,1.5),mk.over(mk.tot,3.5)),q=z&&HM&&HM.v&&HM.v[z.k];return z?'<div class="vsg"><dt>Línea de goles más segura</dt><dd>'+z.t+'</dd><dd class="vq"><b>'+Math.round(100*z.p)+'%</b>'+(q?'. En la prueba, así acertó el '+Math.round(100*q[1]/q[0])+'%':'')+'</dd></div>':''}
function vFila(mk){var o=vGol(mk.over(mk.tot,2.5),'o'),b=vGol(mk.btts,'b');return '<span class="gs"><span'+(o.ok?' class="vok"':'')+'>'+(o.ok?o.t:'Más de 2.5')+' <b>'+Math.round(100*(o.ok?o.q:mk.over(mk.tot,2.5)))+'%</b></span><span'+(b.ok?' class="vok"':'')+'>'+(b.ok&&!b.s?'No anotan los dos':'Ambos anotan')+' <b>'+Math.round(100*(b.ok?b.q:mk.btts))+'%</b></span></span>'}
/* aciertos de una jornada jugada, solo donde hubo veredicto: [goles, veces, ambos, veces, línea segura, veces] */
function vJor(t){var V=HM&&HM.v&&HM.v.p,r=[0,0,0,0,0,0];if(V)t.m.forEach(function(m){var q=V[m[0]+m[1]],g=m[2]+m[3];if(!q)return;var o=vGol(q[0],'o'),b=vGol(q[1],'b'),z=q.length>3?vSeg(q[2],q[3]):null;if(o.ok){r[1]++;r[0]+=o.s===(g>2)?1:0}if(b.ok){r[3]++;r[2]+=b.s===(m[2]>0&&m[3]>0)?1:0}if(z){r[5]++;r[4]+=(z.k==='a'?g>1:g<4)?1:0}});return r}
function vDe(a,b){return b?a+' de '+b:'sin veredicto'}
var vj=$('v-jornada'),viejo=[].slice.call(vj.children),nj=el('div'),ord='h',modoJ='p',mejorJ=null;vj.insertBefore(nj,vj.firstChild);
var det=el('details','mastbl','<summary>Ver la jornada en tabla completa</summary>'),det2=el('details','mastbl','<summary>Ver los resultados en tabla completa</summary>');
viejo[0]&&det.appendChild(viejo[0]);viejo[1]&&det2.appendChild(viejo[1]);
var nr=el('div');vj.appendChild(det);vj.appendChild(nr);vj.appendChild(det2);
function abrir(h,a,push){$('home').value=h;$('away').value=a;resetAdj();calc();go('partido',push===false);scrollTo(0,0)}
function jornada(){
 var sel=$('jSel'),js=[].map.call(sel.options,function(o){return +o.value}),j=+sel.value,ix=js.indexOf(j),fx=upcoming().filter(function(f){return f.j===j});
 if(!fx.length){nj.innerHTML='<div class="jh"><h1 class="tt1">Sin partidos cargados</h1></div><p class="avi">Cuando se actualice el modelo aparecerá aquí la siguiente jornada.</p>';return}
 var L=fx.map(function(f){var r=pj(f),w=cuando(f);return{f:f,r:r,w:w,e:expRes(r),p:par(f.h,f.a),ya:w.t<HOY-7200000}}).sort(function(a,b){return a.w.t-b.w.t}),DSx=drawSet(j).set;
 var ds=L.filter(function(x){return isFinite(x.w.t)}),dm=function(x){return x.w.dia.replace(/^\S+ /,'')},sub=ds.length?(dm(ds[0])===dm(ds[ds.length-1])?dm(ds[0]):(dm(ds[0]).split(' de ')[1]===dm(ds[ds.length-1]).split(' de ')[1]?dm(ds[0]).split(' de ')[0]:dm(ds[0]))+' al '+dm(ds[ds.length-1])):'';
 var ya=L.filter(function(x){return x.ya}),viv=L.filter(function(x){return !x.ya}),top=viv.slice().sort(function(a,b){return b.e.p-a.e.p})[0];
 var h='<div class="jh"><h1 class="tt1">Jornada '+j+'<small>'+sub+'</small></h1><button class="ic" data-j="-1" aria-label="Jornada anterior"'+(ix<1?' disabled':'')+'>'+FLI+'</button><button class="ic" data-j="1" aria-label="Jornada siguiente"'+(ix>=js.length-1?' disabled':'')+'>'+FL+'</button></div>';
 if(mejorJ&&viv.length)h+='<div class="seg mjmo" role="group" aria-label="Vista"><button data-md="p" aria-pressed="'+(modoJ==='p')+'"'+(modoJ==='p'?' class="on"':'')+'>Partidos</button><button data-md="m" aria-pressed="'+(modoJ==='m')+'"'+(modoJ==='m'?' class="on"':'')+'>Lo mejor</button></div>';
 [det,nr,det2].forEach(function(x){x.classList.toggle('mjoc',modoJ==='m'&&viv.length>0)});
 if(mejorJ&&modoJ==='m'&&viv.length){nj.innerHTML=h+'<div id="mejB"></div>';mejorJ($('mejB'),viv);resultados();return}
 if(ya.length)h+='<p class="avi">'+(ya.length===L.length?'Esta jornada ya se jugó':ya.length+(ya.length>1?' partidos ya se jugaron':' partido ya se jugó'))+'. El modelo todavía no tiene '+(ya.length>1?'los resultados':'el resultado')+': falta actualizarlo.</p>';
 if(top){var jt=juicio(top.r,DSx[top.f.h+top.f.a]),fv=top.e.side==='a'?top.f.h:top.f.a;
  h+='<button class="est" data-h="'+top.f.h+'" data-a="'+top.f.a+'"><div class="e1"><div class="mt0">El más claro de la jornada, '+top.w.dia.toLowerCase().replace(/ de .*/,'')+(/^\d/.test(top.w.h)?' a las '+top.w.h:'')+'</div><div><div class="ti">'+(top.e.side==='d'?jt.t:'Gana '+top.e.who)+'</div><div class="su">'+(top.e.side==='h'?'en casa contra ':'en la cancha de ')+NAMES[fv]+'</div></div><div>'+crest(top.e.side==='a'?top.f.a:top.f.h,58)+'</div></div>'+franja(top.r.mk,top.p)+'</button>'}
 h+=''+(vHay?'<p class="vley"><i></i>Marcado: el modelo da veredicto en goles o en ambos anotan (60% o más)</p>':'<p class="vley">Goles y ambos anotan, solo como dato: en la '+LIGA.n+' el modelo no acierta lo suficiente para dar veredicto.</p>')+'<div class="orden"><span class="dia" style="margin:0 2px">'+L.length+' partidos</span><div class="seg" role="group" aria-label="Orden"><button data-o="h"'+(ord==='h'?' class="on"':'')+'>Por hora</button><button data-o="p"'+(ord==='p'?' class="on"':'')+'>Más claros</button></div></div>';
 var fila=function(x){var s=x.e.side,c=juicio(x.r).c;return '<button class="mx" data-h="'+x.f.h+'" data-a="'+x.f.a+'"><span class="eq'+(s==='h'&&c!=='Parejo'?' g':'')+'">'+crest(x.f.h,22)+'<span class="n">'+corto(x.f.h)+'</span></span><span class="eq'+(s==='a'&&c!=='Parejo'?' g':'')+'">'+crest(x.f.a,22)+'<span class="n">'+corto(x.f.a)+'</span></span><span class="pr"><b>'+Math.round(x.e.p*100)+'%</b><small>'+(ord==='p'?x.w.dia.slice(0,3)+' '+x.w.h:x.w.h)+'</small></span>'+franjita(x.r.mk,x.p)+vFila(x.r.mk)+(c==='Parejo'||DSx[x.f.h+x.f.a]?'<span class="av">'+(DSx[x.f.h+x.f.a]?'Candidato a empate':'Muy parejo')+'</span>':'')+'</button>'};
 if(ord==='p')h+='<div class="lst dos" style="margin-top:12px">'+L.slice().sort(function(a,b){return b.e.p-a.e.p}).map(fila).join('')+'</div>';
 else{var dd=[];L.forEach(function(x){if(!dd.length||dd[dd.length-1].d!==x.w.dia)dd.push({d:x.w.dia,l:[]});dd[dd.length-1].l.push(x)});h+=dd.map(function(q){return '<h2 class="dia">'+q.d+'</h2><div class="lst dos">'+q.l.map(fila).join('')+'</div>'}).join('')}
 nj.innerHTML=h;resultados()}
function resultados(){var ls=$('lastSel'),t=TRACK.filter(function(x){return ls&&x.j==ls.value})[0]||TRACK[TRACK.length-1];if(!t){nr.innerHTML='';det2.hidden=true;return}
 var mx=function(p){return p.indexOf(Math.max.apply(null,p))},am=0,ac=0,nc=0,h='',gv=vJor(t);
 t.m.forEach(function(m){var k=m[2]>m[3]?0:m[2]===m[3]?1:2,i=mx(m[4]),ok=i===k;am+=ok;if(m[5]){nc++;ac+=mx(m[5])===k}
  h+='<div class="res"><span class="l h"><span class="n">'+corto(m[0])+'</span>'+crest(m[0],20)+'</span><span class="mr">'+m[2]+'-'+m[3]+'</span><span class="l">'+crest(m[1],20)+'<span class="n">'+corto(m[1])+'</span></span>'+(ok?'<svg class="ok" viewBox="0 0 24 24" role="img" aria-label="Acertó"><path d="m5 12.500 4.500 4.500L19 7.500"/></svg>':'<svg class="no" viewBox="0 0 24 24" role="img" aria-label="Falló"><path d="M7 7l10 10M17 7 7 17"/></svg>')+'</div>'});
 nr.innerHTML='<div class="resh"><div><h2>Cómo le fue</h2><p>Quién gana: '+am+' de '+t.m.length+(nc?' (las casas, '+ac+' de '+nc+')':'')+(HM&&HM.v?(vHay?'.<br>Más o menos de 2.5: '+vDe(gv[0],gv[1])+'.<br>Ambos anotan: '+vDe(gv[2],gv[3]):'.<br>Línea de goles segura: '+vDe(gv[4],gv[5])):'')+'.</p></div></div><div class="lst">'+h+'</div>';
 var s=el('select');s.setAttribute('aria-label','Jornada jugada');TRACK.slice().reverse().forEach(function(x){s.add(new Option('Jornada '+x.j,x.j))});s.value=t.j;s.onchange=function(){ls.value=s.value;renderJornada()};nr.querySelector('.resh').appendChild(s)}
nj.addEventListener('click',function(e){var md=e.target.closest('[data-md]');if(md){modoJ=md.dataset.md;jornada();return}var b=e.target.closest('[data-h]');if(b)return abrir(b.dataset.h,b.dataset.a);b=e.target.closest('[data-j]');if(b){$('jSel').selectedIndex+=+b.dataset.j;renderJornada();return}b=e.target.closest('[data-o]');if(b){ord=b.dataset.o;jornada()}});
var rj0=renderJornada;renderJornada=function(){rj0();jornada()};$('jSel').addEventListener('change',jornada);
/* ================= SECCIONES PLEGABLES Y PESTAÑAS ================= */
function plegar(c,abierta){var h=c.querySelector('h2');if(!h)return;var cont=el('div','fb'),b=el('button');[].slice.call(c.childNodes).forEach(function(n){cont.appendChild(n)});h.style.margin='';var s=el('span');while(h.firstChild)s.appendChild(h.firstChild);b.appendChild(s);b.insertAdjacentHTML('beforeend',AB);h.appendChild(b);c.appendChild(h);c.appendChild(cont);c.classList.add('dob');
 var pon=function(v){b.setAttribute('aria-expanded',v);cont.hidden=!v;if(v)bordes()};b.onclick=function(){pon(cont.hidden)};pon(!!abierta);c._abrir=function(){pon(true)}}
function carta(id){var e=$(id);return e?e.closest('.card'):null}
function pestanas(sec,gr,antes){var bar=el('div','pst'),ps=[];bar.setAttribute('role','tablist');sec.appendChild(bar);
 gr=gr.filter(function(g){return g[1].some(function(x){return typeof x==='string'?carta(x):x})});
 gr.forEach(function(g,i){var b=el('button','',g[0]),p=el('div','pan');b.setAttribute('role','tab');p.setAttribute('role','tabpanel');b.id=sec.id+'-t'+i;p.setAttribute('aria-labelledby',b.id);bar.appendChild(b);ps.push(p);
  var cs=g[1].map(function(x){return typeof x==='string'?carta(x):x}).filter(Boolean);cs.forEach(function(c,k){p.appendChild(c);c.classList.remove('mt');if(cs.length>1)plegar(c,k===0||(g[2]&&k<g[2]))});sec.appendChild(p);
  b.onclick=function(){ver(i);var t=bar.getBoundingClientRect().top;if(t<=1){scrollTo(0,ps[i].getBoundingClientRect().top+scrollY-60)}}});
 bar.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;var n=(cur+d+ps.length)%ps.length;ver(n);bar.children[n].focus()});
 var cur=0;function ver(i){cur=i;[].forEach.call(bar.children,function(b,k){b.setAttribute('aria-selected',k===i);b.tabIndex=k===i?0:-1});ps.forEach(function(p,k){p.hidden=k!==i});var b=bar.children[i];bar.scrollTo({left:b.offsetLeft-60});bordes()}
 ver(0);
 [].slice.call(sec.children).forEach(function(c){if(c!==bar&&ps.indexOf(c)<0&&(!antes||antes.indexOf(c)<0)&&!c.querySelector('.card')&&!c.classList.contains('card'))c.remove()});return ver}
/* ================= PARTIDO ================= */
var vp=$('v-partido'),mh=el('div');mh.id='mh';vp.insertBefore(mh,vp.firstChild);
var aj=carta('home');aj.querySelector('h2').textContent='Cambiar equipos y ajustes';
var anP=el('div','anx'),anL=el('div','anx'),cpL=el('div','anx'),analizaP=null,bolP=el('div','bolp'),pmC=el('div','card','<h2>Cómo se mueve el mercado</h2><div></div>'),pmL=el('div','card','<h2>Precios de Polymarket</h2><div></div>'),polyP=null,sofaP=null,sfC=el('div','card','<h2>Sofascore</h2>'),sfD=el('div');sfC.appendChild(sfD);
var verP=pestanas(vp,[['Resumen',['keys',pmC,'injH','home'],2],['Boleto',[bolP]],['Analizar',[anP]],['Alineaciones',['pitch',sfC],2],['Forma',['frmH','tcmp','th2h']],['Jugadores',['tgsH','tProps','chBox']],['Mercados',['tou','tah','hm','t1x2','thtR','tcT','tShots','tkT']],['Cuotas',['oddsCmp',pmL,'cbOut']]],[mh]);
/* verdadero si, en la prueba hacia atrás, seguir al modelo en ese mercado no dio una ganancia clara */
function sinGan(k){var m=HM&&HM.m&&HM.m[k];return !m||m.r-m.e<=0}
var ult='',sigueP=0,boletoP=null;
function vecinos(j){return upcoming().filter(function(f){return f.j===j}).sort(function(a,b){return cuando(a).t-cuando(b).t})}
function partido(){var r=CURM,h=r.h,a=r.a,mk=r.mk,p=par(h,a),R=D.documentElement.style,fj=upcoming().filter(function(f){return f.h===h&&f.a===a})[0],w=fj?cuando(fj):null,dr=!!(fj&&!$('neutral').checked&&drawSet(fj.j).set[h+a]),j=juicio(r,dr),e=expRes(r);
 R.setProperty('--kh',p[0]);R.setProperty('--ka',p[1]);R.setProperty('--kht',tinta(p[0]));R.setProperty('--kat',tinta(p[1]));
 var z=ODDS[h+a],v='';if(z&&z.max){var P3=[mk.H,mk.D,mk.A],g=P3.map(function(x,i){return x*z.max[i]-1}),b=g.indexOf(Math.max.apply(null,g)),nm=b===0?NAMES[h]:b===1?'el empate':NAMES[a];
  v=g[b]>.05?'<button class="val nada"><span><b>'+(b===1?'El empate':'Que gane '+nm)+' paga '+fmt(z.max[b],2)+'</b>'+(z.mb?' en '+esc(z.mb[b]):'')+'; el modelo calcula '+odd(P3[b])+'.'+(sinGan('res')?' Ojo: en las pruebas, apostar estas diferencias no dio ganancia.':'')+'</span>'+FL+'</button>':'<button class="val nada"><span>Las cuotas están en su precio: ninguna paga claramente de más.</span>'+FL+'</button>'}
 var vec=fj?vecinos(fj.j):null,vi=vec?vec.map(function(f){return f.h+f.a}).indexOf(h+a):-1;var nuevo=h+a!==ult;ult=h+a;var pos=function(t){return TAB[t]?TAB[t].pos+'.º con '+TAB[t].all.Pts+' puntos':''};
 mh.innerHTML='<div class="mtop"><button class="ic volver" aria-label="Volver a la jornada">'+FLI+'</button><span>'+(fj?'Jornada '+fj.j+', '+w.dia.toLowerCase()+(w.h?', '+w.h.replace('Hora','hora'):''):'Partido sin fecha cargada')+'</span>'+(vec?'<span class="vec"><button class="ic" data-ve="-1" aria-label="Partido anterior"'+(vi<1?' disabled':'')+'>'+FLI+'</button><small>'+(vi+1)+' de '+vec.length+'</small><button class="ic" data-ve="1" aria-label="Partido siguiente"'+(vi>=vec.length-1?' disabled':'')+'>'+FL+'</button></span>':'')+'</div><div class="duo"><div><button class="ir" data-eq="'+h+'">'+crest(h,54)+'<strong>'+NAMES[h]+'</strong><small>'+pos(h)+'</small></button></div><div><button class="ir" data-eq="'+a+'">'+crest(a,54)+'<strong>'+NAMES[a]+'</strong><small>'+pos(a)+'</small></button></div></div>'+franja(mk,p,nuevo?'abre':'')+
  '<div class="ver"><h1 class="tt1">'+j.t+'</h1><p>'+j.s+'</p></div><dl class="vds">'+vCaja(mk.over(mk.tot,2.5),'o')+vCaja(mk.btts,'b')+vCajaS(mk)+'</dl><dl class="dts"><div><dt>Marcador típico</dt><dd>'+e.sc+'</dd></div><div><dt>Goles esperados</dt><dd>'+fmt(r.lh,1)+' – '+fmt(r.la,1)+'</dd></div></dl>'+v;
 if(nuevo&&!sigueP)verP(0);sigueP=0;if(boletoP){boletoP(nuevo);if(analizaP)analizaP(nuevo)};if(polyP)polyP();if(sofaP)sofaP(nuevo);bordes()}
mh.addEventListener('click',function(e){var ve_=e.target.closest('[data-ve]');if(ve_){var F=upcoming().filter(function(f){return f.h===CURM.h&&f.a===CURM.a})[0],V=vecinos(F.j),n=V[V.indexOf(F)+ +ve_.dataset.ve];if(n){$('home').value=n.h;$('away').value=n.a;sigueP=1;resetAdj();calc();var b=mh.querySelector('[data-ve="'+ve_.dataset.ve+'"]');if(b&&!b.disabled)b.focus()}return}var q=e.target.closest('[data-eq]');if(q){$('tmSel').value=q.dataset.eq;renderTeam();go('equipos');scrollTo(0,0);return}if(e.target.closest('.volver')){if(history.state&&history.state.d)history.back();else go('jornada')}else if(e.target.closest('.val'))verP(7)});
luHz=function(){var b=$('v-partido').clientWidth;return(b?b-80:Math.min(innerWidth,1200)-60)>=520};
var rm0=renderMatch;renderMatch=function(){rm0();partido()};
/* las claves no repiten lo que ya dice la cabecera del partido */
var rk0=renderKeys;renderKeys=function(r){rk0(r);[].forEach.call($('keys').children,function(li){if(/^(Favorito del modelo|El modelo ve un|Goles esperados|Alineaciones |Sin valor claro|Valor en )/.test(li.textContent))li.remove();else li.innerHTML=li.innerHTML.replace(' — le restan',', que le restan')});var lh=lugar(r.h,'h'),la=lugar(r.a,'a'),sh=TAB[r.h].h,sa=TAB[r.a].a,li=el('li','','Contando solo partidos de local, '+NAMES[r.h]+' es <b>'+lh+'.º</b> ('+sh.Pts+' de '+3*sh.P+' puntos). Contando solo los de visitante, '+NAMES[r.a]+' es <b>'+la+'.º</b> ('+sa.Pts+' de '+3*sa.P+').');$('keys').insertBefore(li,$('keys').children[1]||null);$('keysNote').hidden=true};
/* ================= EQUIPOS ================= */
var ve=$('v-equipos'),tc=carta('tmKpi'),s20=el('div','sel20');s20.setAttribute('role','group');s20.style.setProperty('--n',CUR.length);s20.style.setProperty('--m',CUR.length/2);s20.setAttribute('aria-label','Elegir equipo');tc.classList.add('tcab');
CUR.slice().sort(function(a,b){return NAMES[a]<NAMES[b]?-1:1}).forEach(function(t){var b=el('button','',crest(t,30));b.dataset.t=t;b.title=NAMES[t];b.setAttribute('aria-label',NAMES[t]);s20.appendChild(b)});
s20.onclick=function(e){var b=e.target.closest('button');if(b){$('tmSel').value=b.dataset.t;renderTeam()}};$('tmSel').classList.add('oculto');
var tq=el('div','tcol');['.sel-head','#tmMeta','#tmTags'].forEach(function(q){tq.appendChild(tc.querySelector(q))});tc.insertBefore(tq,tc.firstChild);
ve.insertBefore(s20,tc);
var equipoX=function(){};
if(EQ){
/*EQUIPOS*/
}else{pestanas(ve,[['Resultados',['tmRes','tmFix'],2],['Números',['tmSplit']],['Plantel',['tmInj']],['Historia',['tmHist']]],[s20,tc]);
[tc,s20].forEach(function(x){ve.insertBefore(x,ve.querySelector('.pst'))});ve.insertBefore(s20,tc);tc.style.marginBottom='6px';}
function equipo(){var t=$('tmSel').value;ve.style.setProperty('--kt',kits(t)[0]);ve.style.setProperty('--ktt',tinta(kits(t)[0]));[].forEach.call(s20.children,function(b){b.setAttribute('aria-pressed',b.dataset.t===t)});equipoX();bordes()}
var rt0=renderTeam;renderTeam=function(){rt0();equipo()};$('tmSel').addEventListener('change',equipo);
/* ================= TABLA, HISTÓRICO, APUESTAS, MODELO ================= */
function titulo(v,t){var e=el('div','enc','<h1 class="tt1">'+t+'</h1>');$(v).insertBefore(e,$(v).firstChild);return e}
pestanas($('v-liga'),[['Clasificación',['tLiga']],['Analizador',[anL]],['Comparar tablas',['cmpT1']],['Comparar equipos',[EQ?cpL:0]],['Final de temporada',['tProj','scat'],2],['Goleadores',['tGol','tAsi'],2],['Goles y tiros',['tRG','tShL']],['Árbitros',['tRef']]],[titulo('v-liga','Liga')]);
var hmC=el('div','card'),rgC=el('div','card'),glC=el('div','card','<h2>Goles y ambos anotan</h2><div></div>');
pestanas($('v-historico'),[['Aciertos',['tTr',glC],2],['Por mercado',[hmC]],['Registro real',[rgC]],['La liga en números',['tHL','tHS','tHP','tHPos'],2]],[titulo('v-historico','Histórico')]);
titulo('v-apuestas','Apuestas');[].forEach.call($('v-apuestas').querySelectorAll('.note'),function(n){n.innerHTML=n.innerHTML.replace('en la pestaña Partido pulsa','abre un partido, entra en Cuotas y pulsa')});
pestanas($('v-modelo'),[['Cómo funciona',['tPar']],['Qué tan bien acierta',['calC',[].filter.call($('v-modelo').querySelectorAll('.card'),function(c){var h=c.querySelector('h2');return h&&/^Validación/.test(h.textContent)})[0]],2],['Datos',['nAdd','xgReset','impF',[].filter.call($('v-modelo').querySelectorAll('.card'),function(c){var h=c.querySelector('h2');return h&&/^Fuentes/.test(h.textContent)})[0]]]],[titulo('v-modelo','Modelo y datos')]);
/* columnas esenciales en celular */
['tLiga','tProj','tTr','tTrM'].forEach(function(id){var w=$(id).closest('.tblwrap'),b=el('button','colbtn soloc','Ver todas las columnas');w.classList.add('corta');w.after(b);b.onclick=function(){var c=w.classList.toggle('corta');b.textContent=c?'Ver todas las columnas':'Ver solo lo esencial';bordes()}});
/* aviso visual cuando una tabla sigue hacia la derecha */
function borde(w){w.classList.toggle('mas',w.scrollWidth-w.clientWidth-w.scrollLeft>6)}
var pend=0;function bordes(){if(pend)return;pend=1;requestAnimationFrame(function(){pend=0;[].forEach.call(D.querySelectorAll('.tblwrap'),function(w){if(!w._b){w._b=1;w.addEventListener('scroll',function(){borde(w)},{passive:true})}if(w.offsetParent)borde(w)})})}
addEventListener('resize',bordes);
/* clasificación general, de local y de visitante */
var LSC='all',cL=$('tLiga').closest('.card'),tW=$('tLiga').closest('.tblwrap'),lS=el('div','tl3');tW.classList.add('oculto');if(tW.nextElementSibling&&tW.nextElementSibling.classList.contains('colbtn'))tW.nextElementSibling.classList.add('oculto');cL.insertBefore(lS,tW);cL.querySelector('h2').textContent='Clasificación';
function tablaDe(sc){var k={all:'all',h:'h',a:'a'}[sc],L=CUR.map(function(t){return{t:t,s:TAB[t][k]}});if(sc==='all')return ORDER.map(function(t){return{t:t,s:TAB[t].all}});return L.sort(function(x,y){return y.s.Pts-x.s.Pts||(y.s.GF-y.s.GA)-(x.s.GF-x.s.GA)||y.s.GF-x.s.GF||(NAMES[x.t]<NAMES[y.t]?-1:1)})}
function lugar(t,sc){return tablaDe(sc).map(function(q){return q.t}).indexOf(t)+1}
function liga3(){var todo=lS.classList.contains('todo'),xs=!!EQ,xg=function(t){if(LSC==='all')return XG[t]&&XG[t][0]?[XG[t][2],XG[t][4],XG[t][5]*(TAB[t].all.P/XG[t][0])]:null;if(!xs)return null;var a=0,b=0;EQ.P.forEach(function(p){var h=LSC==='h';if(p[h?1:2]===t&&p[6]){a+=p[6][h?0:1]||0;b+=p[6][h?1:0]||0}});return[a,b]};
 lS.innerHTML='<div class="seg" role="group" aria-label="Partidos que cuentan">'+[['all','General'],['h','Local'],['a','Visitante']].map(function(o){return '<button data-l="'+o[0]+'" aria-pressed="'+(LSC===o[0])+'"'+(LSC===o[0]?' class="on"':'')+'>'+o[1]+'</button>'}).join('')+'</div><div class="tblwrap"><table><thead><tr><th>#</th><th class="l">Equipo</th><th>PJ</th><th>G</th><th>E</th><th>P</th><th>Goles</th><th>Pts</th><th class="ex">Dif.</th><th class="ex">xG</th><th class="ex">xG contra</th>'+(LSC==='all'?'<th class="ex">Pts esp.</th><th class="ex">Suerte</th>':'<th class="ex">Pts por partido</th>')+'<th class="ex l">Forma</th></tr></thead><tbody>'+
 tablaDe(LSC).map(function(q,i){var t=q.t,s=q.s,x=xg(t),lk=x&&x.length>2?s.Pts-x[2]:0,R=TAB[t].res.filter(function(r){return LSC==='all'||r.ha===LSC});return '<tr class="click" data-t="'+t+'"><td>'+(i+1)+'</td><td class="l"><span class="tq">'+crest(t,20)+'<b>'+corto(t)+'</b></span></td><td>'+s.P+'</td><td>'+s.W+'</td><td>'+s.D+'</td><td>'+s.L+'</td><td>'+s.GF+':'+s.GA+'</td><td><b>'+s.Pts+'</b></td><td class="ex">'+sg(s.GF-s.GA,0)+'</td><td class="ex">'+(x?fmt(x[0],1):'–')+'</td><td class="ex">'+(x?fmt(x[1],1):'–')+'</td>'+(LSC==='all'?'<td class="ex">'+(x?fmt(x[2],1):'–')+'</td><td class="ex '+(lk>0?'pos':'neg')+'">'+(x?sg(lk,1):'–')+'</td>':'<td class="ex">'+(s.P?fmt(s.Pts/s.P,2):'–')+'</td>')+'<td class="ex l">'+formHtml(R,5)+'</td></tr>'}).join('')+'</tbody></table></div><button class="colbtn soloc" data-x>'+(todo?'Ver solo lo esencial':'Ver todas las columnas')+'</button>';bordes()}
lS.addEventListener('click',function(e){var b=e.target.closest('[data-l]');if(b){LSC=b.dataset.l;liga3();lS.querySelector('[data-l="'+LSC+'"]').focus();return}if(e.target.closest('[data-x]')){lS.classList.toggle('todo');liga3();return}openTeam(e);if(e.target.closest('tr.click'))scrollTo(0,0)});
var rl0=renderLiga;renderLiga=function(){rl0();liga3()};
/*BOLETO*/
/* ================= MÁS ================= */
var vm=el('section','view');vm.id='v-mas';D.querySelector('main').appendChild(vm);
vm.innerHTML='<div class="enc"><h1 class="tt1">Más</h1></div><div class="menu">'+LIGA.ligas.filter(function(q){return !q[2]}).map(function(q){return '<button data-liga="'+q[1]+'"><span>Cambiar a '+q[0]+'<small>Estás viendo '+LIGA.n+'</small></span>'+FL+'</button>'}).join('')+'<button class="soloc" data-ir="historico"><span>Histórico<small>Jornada por jornada, cuánto ha acertado</small></span>'+FL+'</button><button class="soloc" data-ir="apuestas"><span>Apuestas<small>Tu registro y cómo te va</small></span>'+FL+'</button><button class="soloc" data-ir="modelo"><span>Modelo y datos<small>Cómo funciona y de dónde salen los datos</small></span>'+FL+'</button><button role="switch" id="swE" aria-checked="'+LOGO_ON+'"><span>Escudos oficiales<small>Se cargan desde ESPN; apagados, se ven los genéricos</small></span><i class="sw"></i></button><div class="li" style="cursor:default"><span>Última actualización<small id="masU"></small></span></div></div>';
vm.addEventListener('click',function(e){var b=e.target.closest('[data-liga]');if(b){location.href=b.dataset.liga;return}b=e.target.closest('[data-ir]');if(b){go(b.dataset.ir);scrollTo(0,0)}});
$('swE').onclick=function(){try{localStorage.setItem('escudos',LOGO_ON?'0':'1')}catch(e){}location.reload()};
var ua=UPD.at?+UPD.at.slice(8,10)+' de '+ML[+UPD.at.slice(5,7)-1]:'';$('masU').textContent=ua?ua+', '+UPD.at.slice(11)+'. '+ALL.length.toLocaleString('es-MX')+' partidos desde 2022-23.':'Sin fecha';$('supF').textContent=ua?'Al '+ua.replace(/ de (\w{3})\w*/,' $1'):'';
/* ================= NAVEGACIÓN ================= */
var act='',MN=D.querySelector('main'),desp={};
go=function(v,sinH){if(!$('v-'+v))v='jornada';if(v!==act){desp[act]=scrollY;
  if(!sinH&&act)try{history.pushState({d:1},'','#'+v)}catch(e){}else try{history.replaceState(history.state,'','#'+v)}catch(e){}}
 var antes=act;act=v;var nv=v==='partido'?'jornada':v;
 [].forEach.call(D.querySelectorAll('nav.rail button'),function(b){var on=b.dataset.v===nv||(b.dataset.v==='mas'&&/^(historico|apuestas|modelo)$/.test(v)&&innerWidth<700);b.classList.toggle('on',on);if(on)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current')});
 [].forEach.call(D.querySelectorAll('.view'),function(s){s.classList.toggle('on',s.id==='v-'+v)});
 if(antes&&antes!==v)scrollTo(0,v==='jornada'&&antes==='partido'?desp.jornada||0:0);
 if(v==='partido'&&CURM){var z=luHz();if(z!==go.z){go.z=z;renderLineup(CURM,NAMES[CURM.h],NAMES[CURM.a])}}bordes()};
[].forEach.call(D.querySelectorAll('nav.rail button'),function(b){b.onclick=function(){go(b.dataset.v);scrollTo(0,0)}});
addEventListener('popstate',function(){go(location.hash.slice(1)||'jornada',true)});
addEventListener('keydown',function(e){if(e.key==='Escape'&&act==='partido')go('jornada')});
oscuro.addEventListener('change',function(){renderJornada();calc();equipo()});
/* ================= ARRANQUE ================= */
var pp=pendientes().sort(function(a,b){return cuando(a).t-cuando(b).t});if(pp.length)$('jSel').value=pp[0].j;
/* la jornada que se abre en «Cómo le fue» es la última que se jugó, no la de número más alto (hay partidos adelantados) */
(function(){var ls=$('lastSel');if(!ls||!TRACK.length)return;var D0={};MATCHES.forEach(function(m){if(m[0]>=START)D0[m[1]+m[2]]=m[0]});var u=function(t){var L=t.m.map(function(m){return D0[m[0]+m[1]]||''}).sort();return L[L.length-1]||''},b=TRACK[TRACK.length-1];TRACK.forEach(function(t){if(u(t)>u(b))b=t});ls.value=b.j})();
renderJornada();
var est=nj.querySelector('.est');if(est&&!pp.some(function(f){return f.h===$('home').value&&f.a===$('away').value})){$('home').value=est.dataset.h;$('away').value=est.dataset.a;resetAdj();calc()}else calc();
liga3();renderRG();renderCmp();equipo();go(location.hash.slice(1)||'jornada',true);
D.documentElement.classList.remove('boot');
})();
