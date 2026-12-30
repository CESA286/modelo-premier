/* ================= ANALIZADOR Y COMPARADOR (partido y tabla) =================
   Historial por partido desde 2022-23 (MATCHES + STATS0) y, solo de esta temporada, lo que da ESPN (EQ). El historial cuenta; la probabilidad es del modelo. */
(function(){
/* [clave, nombre, de dónde sale, familia del modelo, paso de la línea, unidad] ; z: posición en STATS0, y: índice en EQ */
var ST=[['g','Goles',null,'g',1],['c','Córners',{z:[4,5]},'c',1],['k','Tarjetas',{z:[17,18,19,20]},'k',1],['s','Tiros a puerta',{z:[2,3]},'s',1],['t','Tiros',{z:[0,1]},'t',1],['f','Faltas',{z:[21,22]},'',1],
 ['x','Goles esperados (xG)',{x:1},'',.5],['o','Fueras de juego',{y:5},'',1],['v','Atajadas',{y:16},'',1],['b','Tiros bloqueados',{y:3},'',1],['e','Entradas ganadas',{y:12},'',1],['i','Intercepciones',{y:14},'',1],['d','Despejes',{y:15},'',5],['q','Centros',{y:9},'',5],['p','Pases',{y:7},'',25]].filter(function(s){return EQ||!s[2]||s[2].z});
var RA=[['5','Últimos 5'],['10','Últimos 10'],['15','Últimos 15'],['20','Últimos 20'],['30','Últimos 30']],T0=+START.slice(0,4),ini=function(y){return y+START.slice(4)};
RA.push(['a','Temporada '+T0+'-'+(T0+1)%100],['b','Temporada '+(T0-1)+'-'+T0%100]);
var EK={};if(EQ)EQ.P.forEach(function(p){EK[p[1]+p[2]]=p});
var est=function(k){return ST.filter(function(s){return s[0]===k})[0]};
/* valor de un partido: [local, visitante] o null */
function val(m,k,tp){var s=est(k)[2],z;
 if(!s){if(tp==='t')return[m[3],m[4]];z=STATS0[skey(m)];if(!z||z[15]==null)return null;return tp==='1'?[z[15],z[16]]:[m[3]-z[15],m[4]-z[16]]}
 if(s.z){z=STATS0[skey(m)];if(!z||z[s.z[0]]==null)return null;return s.z.length>2?[z[s.z[0]]+(z[s.z[2]]||0),z[s.z[1]]+(z[s.z[3]]||0)]:[z[s.z[0]],z[s.z[1]]]}
 var p=m[0]>=START?EK[m[1]+m[2]]:null;if(!p)return null;if(s.x)return p[6];return p[7]&&p[8]?[p[7][s.y],p[8][s.y]]:null}
var MS=ALL.slice().sort(function(a,b){return a[0]<b[0]?1:a[0]>b[0]?-1:0}),PT={};MS.forEach(function(m){(PT[m[1]]=PT[m[1]]||[]).push(m);(PT[m[2]]=PT[m[2]]||[]).push(m)});
/* q: t total, f a favor, c en contra ; si: t todos, h casa, a fuera */
function lista(t,k,q,si,ra,tp){var o=[],L=PT[t]||[],n=+ra||999;for(var i=0;i<L.length&&o.length<n;i++){var m=L[i],h=m[1]===t;if(si==='h'&&!h||si==='a'&&h)continue;if(ra==='a'&&m[0]<START)break;if(ra==='b'){if(m[0]>=START)continue;if(m[0]<ini(T0-1))break}
  var v=val(m,k,tp);if(!v||v[0]==null)continue;o.push({m:m,h:h,o:h?m[2]:m[1],v:q==='t'?v[0]+v[1]:(q==='f')===h?v[0]:v[1]})}return o}
var pasa=function(v,l,s){return s==='o'?v>l:v<l},med=function(L){return L.length?L.reduce(function(s,x){return s+x.v},0)/L.length:NaN};
function tasa(L,l,s){return L.length?L.filter(function(x){return pasa(x.v,l,s)}).length/L.length:NaN}
/* lo normal en la liga: todos los partidos desde la temporada pasada */
var NC={};function normal(k,q,si,tp){var c=k+q+si+tp;if(NC[c])return NC[c];var o=[];MS.forEach(function(m){if(m[0]<ini(T0-1))return;var v=val(m,k,tp);if(!v||v[0]==null)return;if(q==='t'){o.push({v:v[0]+v[1]});return}var f=q==='f';if(si!=='a')o.push({v:f?v[0]:v[1]});if(si!=='h')o.push({v:f?v[1]:v[0]})});return NC[c]=o}
function linea0(k,q,si,tp){var p=est(k)[4],m=med(normal(k,q,si,tp));if(!isFinite(m))return .5;return p===.5?Math.max(.5,Math.round(m*2)/2):Math.max(.5,Math.round((m-.5)/p)*p+.5)}
var nl=function(l){return l%1?String(l):l.toFixed(1)},pl=function(p){return isFinite(p)?Math.round(100*p)+'%':'–'};
function sel(id,o,v,l){return '<label class="ansl"><span class="sr">'+l+'</span><select data-s="'+id+'" aria-label="'+l+'">'+o.map(function(x){return '<option value="'+x[0]+'"'+(x[0]===v?' selected':'')+'>'+x[1]+'</option>'}).join('')+'</select></label>'}
function sg3(id,o,v,l,c){return '<div class="seg'+(c?' '+c:'')+'" role="group" aria-label="'+l+'">'+o.map(function(x){return '<button data-v="'+id+':'+x[0]+'" aria-pressed="'+(x[0]===v)+'"'+(x[0]===v?' class="on"':'')+'>'+x[1]+'</button>'}).join('')+'</div>'}
function controles(S){var it=S.k==='g';return '<div class="anf"><div class="anl1">'+sel('k',ST.map(function(s){return[s[0],s[1]]}),S.k,'Estadística')+sg3('s',[['o','Más de'],['u','Menos de']],S.s,'Más o menos','anou')+'<div class="anst" role="group" aria-label="Línea"><button data-v="l:-" aria-label="Bajar la línea">−</button><output>'+nl(S.l)+'</output><button data-v="l:+" aria-label="Subir la línea">+</button></div></div><div class="anl2">'+(it?sel('tp',[['t','90 minutos'],['1','1.er tiempo'],['2','2.º tiempo']],S.tp,'Tiempo'):'')+sel('ra',RA.filter(function(r){return r[0]!=='b'||!est(S.k)[2]||est(S.k)[2].z}),S.ra,'Partidos a contar')+'</div></div>'}
function celdas(L,S){return L.length?'<ul class="ancs">'+L.map(function(x){var ok=pasa(x.v,S.l,S.s),f=x.m[0].split('-');return '<li class="'+(ok?'si':'no')+'"><b>'+(S.k==='x'?fmt(x.v,1):x.v)+'</b><span>'+(x.h?'vs':'en')+' '+crest(x.o,17)+'</span><small>'+ +f[2]+' '+ML[+f[1]-1].slice(0,3)+(x.m[0]<START?' '+f[0].slice(2):'')+'</small><span class="sr">'+(x.h?'En casa contra ':'De visita contra ')+NAMES[x.o]+(ok?': se cumplió':': no se cumplió')+'</span></li>'}).join('')+'</ul>':'<p class="muted">Sin partidos con ese dato.</p>'}
function barra(p,n){return '<div class="anb" aria-hidden="true"><b class="'+(p>=n?'':'ba')+'" style="width:'+100*(p||0)+'%"></b>'+(isFinite(n)?'<i style="left:'+100*n+'%"></i>':'')+'</div>'}
var SI=[['t','Todos'],['h','Casa'],['a','Fuera']],NQ={t:'en el partido',f:'a favor',c:'en contra'},NS={t:'',h:' en casa',a:' fuera'};
function cambia(S,d,q0){var a=d.split(':'),p;if(a[0]==='l'){p=est(S.k)[4];S.l=Math.max(.5,S.l+(a[1]==='+'?p:-p));return}S[a[0]]=a[1];
 if(a[0]==='k'){if(S.k!=='g')S.tp='t';if(S.ra==='b'&&est(S.k)[2]&&!est(S.k)[2].z)S.ra='a'}if(a[0]==='k'||a[0]==='q'||a[0]==='tp')q0()}
function oir(box,S,q0,pinta){box.addEventListener('click',function(e){var b=e.target.closest('[data-v]');if(!b)return;var v=b.dataset.v;cambia(S,v,q0);pinta();var n=box.querySelector('[data-v="'+v+'"]');if(n)n.focus({preventScroll:true})});
 box.addEventListener('change',function(e){var s=e.target.closest('[data-s]');if(!s)return;cambia(S,s.dataset.s+':'+s.value,q0);pinta();var n=box.querySelector('[data-s="'+s.dataset.s+'"]');if(n)n.focus({preventScroll:true})})}
/* ---- comparar dos equipos ---- */
var PC={};function pq(t,sc){var c=t+sc;return PC[c]||(PC[c]=pde(t,sc))}
function puesto(f,sg1,t,sc){var v=f(pq(t,sc)),r=1;if(!isFinite(v))return{v:NaN,r:0};CUR.forEach(function(c){var x=f(pq(c,sc));if(isFinite(x)&&(sg1<0?x<v-1e-9:x>v+1e-9))r++});return{v:v,r:r}}
function lado(q,d,sf,c){return '<span class="cpv'+(c?' me':'')+'"><b>'+(isFinite(q.v)?fmt(q.v,d)+sf:'–')+'</b><small>'+(q.r?q.r+'.º':'')+'</small></span>'}
function filaCp(n,a,b,d,sf,s){var x=a.v,y=b.v,g=s&&isFinite(x)&&isFinite(y)&&Math.abs(x-y)>1e-9?((s>0)===(x>y)?1:2):0;return '<div class="cpf">'+lado(a,d,sf,g===1)+'<span class="cpn">'+n+'</span>'+lado(b,d,sf,g===2)+'</div>'}
function rs(t,sc){var L=S26.filter(function(m){return sc==='h'?m[1]===t:sc==='a'?m[2]===t:m[1]===t||m[2]===t}).map(function(m){var h=m[1]===t;return{gf:h?m[3]:m[4],gc:h?m[4]:m[3]}});return sc==='5'?L.slice(-5):L}
function tablaPos(sc){var o={};CUR.forEach(function(t){var L=rs(t,sc),g=0,e=0,dg=0,gf=0;L.forEach(function(m){dg+=m.gf-m.gc;gf+=m.gf;m.gf>m.gc?g++:m.gf===m.gc&&e++});o[t]={n:L.length,g:g,e:e,p:L.length-g-e,pt:3*g+e,dg:dg,gf:gf}});CUR.slice().sort(function(a,b){a=o[a];b=o[b];return b.pt-a.pt||b.dg-a.dg||b.gf-a.gf}).forEach(function(t,i){o[t].r=i+1});return o}
var DU=[['Goles',function(m){return m.gf},function(m){return m.gc},2],['Goles esperados (xG)',function(m){return m.xf},function(m){return m.xc},2],['Tiros',Y('ti'),R('ti'),1],['Tiros a puerta',Y('tp'),R('tp'),1],['Córners',Y('co'),R('co'),1],['Centros buenos',Y('cb'),R('cb'),1],['Amarillas que saca al rival',R('am'),Y('am'),1]];
function comparar(a,b,S){PC={};var sa=S.cs==='l'?'h':S.cs,sb=S.cs==='l'?'a':S.cs,ta=tablaPos(sa),tb=sa===sb?ta:tablaPos(sb),A=ta[a],B=tb[b],
 cab='<div class="cpc"><span>'+crest(a,30)+'<b>'+corto(a)+'</b></span><span>'+crest(b,30)+'<b>'+corto(b)+'</b></span></div>',
 gfm=function(t,sc){return '<span class="cpg">'+rs(t,sc).slice(-5).map(function(m){var r=m.gf>m.gc?'G':m.gf<m.gc?'P':'E';return '<i class="'+r+'">'+r+'</i>'}).join('')+'</span>'},
 h='<div class="ctl">'+sg3('cs',[['t','Todos'],['l','Casa y fuera'],['5','Últimos 5']],S.cs,'Partidos')+sg3('cm',[['f','Frente a frente'],['d','Ataque contra defensa']],S.cm,'Comparación')+'</div>';
 if(!A.n||!B.n||!pq(a,sa).length||!pq(b,sb).length)return h+'<p class="muted">Faltan partidos para comparar.</p>';
 h+='<p class="tiny muted nota0">'+(S.cs==='l'?corto(a)+' en casa ('+pq(a,sa).length+' partidos) y '+corto(b)+' de visita ('+pq(b,sb).length+')':S.cs==='5'?'Los últimos 5 de cada uno':'Promedios de '+pq(a,sa).length+' partidos de '+corto(a)+' y '+pq(b,sb).length+' de '+corto(b))+', en '+LIGA.n+'. El número chico es su lugar en la liga'+(S.cs==='l'?', entre los '+CUR.length+' en casa y los '+CUR.length+' fuera':'')+'.</p>';
 if(S.cm==='d'){var blo=function(x,y,sx,sy){return '<section class="card"><h2>Cuando ataca '+corto(x)+'</h2><div class="cpc"><span>'+crest(x,26)+'<b>Lo que hace</b></span><span>'+crest(y,26)+'<b>Lo que permite</b></span></div>'+DU.map(function(d){return filaCp(d[0],puesto(M(d[1]),1,x,sx),puesto(M(d[2]),1,y,sy),d[3],'',0)}).join('')+'</section>'};
  return h+'<div class="dosc">'+blo(a,b,sa,sb)+blo(b,a,sb,sa)+'</div><p class="tiny muted nota0">Ser 1.º aquí es tener más: el 1.º en lo que hace es quien más ataca, y el 1.º en lo que permite es quien más deja. Dos lugares altos juntos apuntan a que se dé.</p>'}
 var n0=function(v){return{v:v,r:0}};
 return h+'<div class="dosc"><section class="card"><h2>En la tabla</h2>'+cab+filaCp('Lugar',{v:A.r,r:0},{v:B.r,r:0},0,'.º',-1)+filaCp('Puntos por partido',n0(A.pt/A.n),n0(B.pt/B.n),2,'',1)+(S.cs==='t'?filaCp('Puntos',n0(A.pt),n0(B.pt),0,'',1):'')+filaCp('Partidos ganados',n0(100*A.g/A.n),n0(100*B.g/B.n),0,'%',1)+filaCp('Diferencia de goles',{v:A.dg,r:0},{v:B.dg,r:0},0,'',1)+'<div class="cpf">'+gfm(a,sa)+'<span class="cpn">Últimos 5</span>'+gfm(b,sb)+'</div></section>'+
  GR.map(function(g){return '<section class="card"><h2>'+g[0]+'</h2>'+cab+g[1].map(function(s){return filaCp(s[0],puesto(s[1],s[4],a,sa),puesto(s[1],s[4],b,sb),s[2],s[3],s[4])}).join('')+'</section>'}).join('')+'</div>'}
/* ---- dentro del partido ---- */
var SP={v:'a',k:'g',s:'o',l:2.5,tp:'t',ra:'10',q:'t',sh:'h',sa:'a',cs:'l',cm:'f'},aP=el('div'),tC=carta('pcmpT1');anP.appendChild(aP);tC.classList.remove('mt');tC.classList.add('oculto');anP.appendChild(tC);
var QP={t:['t','t'],h:['f','c'],a:['c','f'],u:['f','f']};
function l0P(){SP.l=linea0(SP.k,SP.q==='t'?'t':'f',SP.q==='h'?'h':SP.q==='a'?'a':'t',SP.tp)}
function modelo(h,a){var f=est(SP.k)[3],ya=S26.some(function(m){return m[1]===h&&m[2]===a});if(ya)return '';if(!f||SP.tp!=='t')return '<p class="tiny muted anno">El modelo no calcula '+(f?'los tiempos por separado':'esta estadística')+': aquí solo hay historial.</p>';
 var W=SP.q==='t'?['T']:SP.q==='h'?['H']:SP.q==='a'?['A']:['H','A'],o=SP.s,r='<div class="card anm"><h2>Lo que calcula el modelo</h2>'+W.map(function(w){var ls=[w+o+SP.l].map(function(c){return{h:h,a:a,f:f,c:c}}),p=pLeg(ls[0]),n=tasa(normal(SP.k,w==='T'?'t':'f',w==='H'?'h':w==='A'?'a':'t','t'),SP.l,o);
  return '<div class="ops"><button data-l="'+esc(JSON.stringify(ls[0]))+'" aria-pressed="false"><span>'+nomL(ls[0])+'<small>Normal en la liga: '+pl(n)+(p>.02&&p<.98?'. Momio justo '+fmt(1/p,2):'')+'</small></span><b>'+pct(p,0)+'</b></button></div>'}).join('');
 var od=(typeof ODDS!=='undefined'&&ODDS[h+a])||null,ou=od&&SP.k==='g'&&SP.q==='t'?(SP.l===2.5?od.ou:SP.l===3.5?od.ou35:null):null,i=o==='o'?0:1;
 if(ou&&ou[i]>1)r+='<p class="anod">Las casas pagan '+fmt(ou[i],2)+' de media'+(ou[i+2]>1?' y '+fmt(ou[i+2],2)+' la mejor':'')+'.</p>';
 var nv=nivel(famL({f:f,c:W[0]+o+SP.l}));return r+'<p class="tiny muted">Tócalo para meterlo a tu boleto.'+(nv===1?' Ojo: en este mercado el modelo casi no distingue un partido de otro.':'')+'</p></div>'}
function tarj(t,q,si,id){var L=lista(t,SP.k,q,si,SP.ra,SP.tp),p=tasa(L,SP.l,SP.s),n=tasa(normal(SP.k,q,si,SP.tp),SP.l,SP.s),k=Math.round(p*L.length);
 return '<section class="card anc"><h2>'+crest(t,26)+'<span>'+NAMES[t]+'<small>'+est(SP.k)[1]+' '+(q==='t'?'en sus partidos':NQ[q])+NS[si]+'</small></span></h2>'+sg3(id,SI,si,'Partidos de '+NAMES[t],'anto')+'<div class="anr"><b>'+pl(p)+'</b><span>'+(L.length?k+' de '+L.length:'Sin partidos')+'<small>Promedio '+(L.length?fmt(med(L),est(SP.k)[4]>1?0:1):'–')+'</small></span></div>'+barra(p,n)+'<p class="tiny muted anno">La raya es lo normal en la liga: '+pl(n)+'.</p>'+celdas(L,SP)+'</section>'}
function pintaP(){if(!CURM)return;var h=CURM.h,a=CURM.a,s=sg3('v',[['a','Analizador'],['t','Comparar tablas'],['c','Comparar equipos']],SP.v,'Vista','anto anv');tC.classList.toggle('oculto',SP.v!=='t');
 if(SP.v==='t'){aP.innerHTML=s;bordes();return}
 if(SP.v==='c'){aP.innerHTML=s+(EQ?comparar(h,a,SP):'<p class="muted">Faltan los datos de equipos.</p>');bordes();return}
 var q=QP[SP.q];aP.innerHTML=s+'<div class="card anq">'+controles(SP)+sg3('q',[['t','Total'],['h',corto(h)],['a',corto(a)],['u','Cada uno']],SP.q,'De quién','anto anqq')+'</div>'+modelo(h,a)+'<div class="dosc">'+tarj(h,q[0],SP.sh,'sh')+tarj(a,q[1],SP.sa,'sa')+'</div><p class="note mt">El historial cuenta lo que pasó, no lo que va a pasar. En 1,139 partidos de Premier, cuando los últimos 10 daban 80% o más en más de 2.5 goles, pasó el 54%. El modelo acertó mejor en los 15 mercados que comparé.</p>';
 marcaB();bordes()}
oir(aP,SP,l0P,pintaP);aP.addEventListener('click',clicOp);
analizaP=function(nuevo){if(nuevo){SP.sh='h';SP.sa='a'}pintaP()};
/* ---- en la tabla: toda la liga ---- */
var SL={k:'g',s:'o',l:2.5,tp:'t',ra:'10',q:'t',si:'t'},ab={};function l0L(){SL.l=linea0(SL.k,SL.q,SL.si,SL.tp)}
function pintaL(){var n=tasa(normal(SL.k,SL.q,SL.si,SL.tp),SL.l,SL.s),F=CUR.map(function(t){var L=lista(t,SL.k,SL.q,SL.si,SL.ra,SL.tp);return{t:t,L:L,p:tasa(L,SL.l,SL.s),m:med(L)}}).filter(function(f){return f.L.length}).sort(function(x,y){return y.p-x.p||(SL.s==='o'?y.m-x.m:x.m-y.m)});
 anL.innerHTML='<div class="card anq">'+controles(SL)+'<div class="anl2">'+sg3('q',[['t','Total'],['f','A favor'],['c','En contra']],SL.q,'De quién','anto')+sg3('si',SI,SL.si,'Partidos','anto')+'</div></div><div class="card anlg"><h2>'+(SL.s==='o'?'Más':'Menos')+' de '+nl(SL.l)+' '+est(SL.k)[1].replace(/^[A-Z](?!G)/,function(x){return x.toLowerCase()})+' '+NQ[SL.q]+NS[SL.si]+'</h2><p class="tiny muted">Qué tan seguido se le da a cada equipo. La raya es lo normal en la liga: '+pl(n)+'. Toca un equipo para ver sus partidos.</p>'+
 F.map(function(f){return '<details data-t="'+f.t+'"'+(ab[f.t]?' open':'')+'><summary>'+crest(f.t,26)+'<span class="nm">'+corto(f.t)+'<small>'+Math.round(f.p*f.L.length)+' de '+f.L.length+', promedio '+fmt(f.m,est(SL.k)[4]>1?0:1)+'</small></span><b>'+pl(f.p)+'</b>'+barra(f.p,n)+'</summary>'+(ab[f.t]?celdas(f.L,SL):'')+'</details>'}).join('')+'</div><p class="note mt">Sirve para encontrar candidatos, no para apostar directo: entra al partido y mira lo que calcula el modelo contra ese rival.</p>'}
anL.addEventListener('toggle',function(e){var d=e.target;if(!d.dataset||!d.dataset.t)return;ab[d.dataset.t]=d.open;if(d.open&&!d.querySelector('.ancs')){var x=el('div','',celdas(lista(d.dataset.t,SL.k,SL.q,SL.si,SL.ra,SL.tp),SL));d.appendChild(x)}},true);
oir(anL,SL,l0L,pintaL);pintaL();
if(EQ){var SC={cs:'t',cm:'f',a:'',b:''},po=tablaPos('t'),or=CUR.slice().sort(function(a,b){return po[a].r-po[b].r}),cj=store.get('cmp',null);SC.a=cj&&CUR.indexOf(cj[0])>=0?cj[0]:or[0];SC.b=cj&&CUR.indexOf(cj[1])>=0&&cj[1]!==SC.a?cj[1]:or.filter(function(t){return t!==SC.a})[0];
 var OP=CUR.slice().sort(function(a,b){return corto(a)<corto(b)?-1:1}).map(function(t){return[t,corto(t)]}),pintaC=function(){if(SC.a===SC.b)SC.b=SC.ant||or.filter(function(t){return t!==SC.a})[0];store.set('cmp',[SC.a,SC.b]);cpL.innerHTML='<div class="cpp">'+sel('a',OP,SC.a,'Primer equipo')+'<span>contra</span>'+sel('b',OP,SC.b,'Segundo equipo')+'</div>'+comparar(SC.a,SC.b,SC);bordes()};
 cpL.addEventListener('change',function(e){var s=e.target.dataset.s,o=s==='a'?'b':'a';if(e.target.value===SC[o]){SC[o]=SC[s]}},true);oir(cpL,SC,function(){},pintaC);pintaC()}
})();
