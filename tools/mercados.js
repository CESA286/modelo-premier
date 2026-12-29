/* Historial por mercado: vuelve a ejecutar el modelo de la app antes de cada semana (solo con partidos anteriores) y guarda lo que habría dicho.
   Uso: node mercados.js app.html xg.json [registro]  → JSON en la salida. Con «registro» da los pronósticos de los partidos que vienen, con sus cuotas. Usa el mismo código de la app (rebuild y predict). */
const fs = require('fs'), h = fs.readFileSync(process.argv[2], 'utf8'), XGP = JSON.parse(fs.readFileSync(process.argv[3], 'utf8') || '[]');
const src = [...h.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]).filter(s => s.includes('var MATCHES='))[0];
let a = src.indexOf('(function(){\nvar $=function'), b = src.indexOf('\nfunction upcoming(');
if (a < 0 || b < 0) throw new Error('no encuentro el código del modelo');
const cuerpo = src.slice(0, a) + src.slice(a + '(function(){'.length, b);
const nada = new Proxy(function () { return nada }, { get: (t, k) => k === Symbol.toPrimitive ? () => '' : k === 'length' ? 0 : k === 'options' ? [] : nada, set: () => true, apply: () => nada });
const JUNTA = fs.readFileSync(require('path').join(__dirname, '../diseno/junta.js'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '');
const LIGA = JSON.parse(process.env.LIGA_JS || '{}'); if (!LIGA.pri25) throw new Error('falta LIGA_JS (lo pone tools/mercados.py)');
const pie = `
var LIGA=${JSON.stringify(LIGA)};;simulate=function(){return {}};
var TODO=MATCHES.slice().sort(function(x,y){return x[0]<y[0]?-1:x[0]>y[0]?1:0}),PRI26=PRI,OUT=[];
function correr(desde,hasta,pri,equipos){
 START=desde;PRI=pri;CUR=equipos;var W={};TODO.filter(function(m){return m[0]>=desde&&m[0]<hasta}).forEach(function(m){var k=Math.floor((Date.parse(m[0])-Date.parse('2020-01-03'))/6048e5);(W[k]=W[k]||[]).push(m)});
 Object.keys(W).sort(function(x,y){return x-y}).forEach(function(k){var wk=W[k],ref=wk[0][0];MATCHES=TODO.filter(function(m){return m[0]<ref});if(!MATCHES.some(function(m){return m[0]>=desde}))return;
  XG={};CUR.forEach(function(t){XG[t]=[0,0,0,0,0,0]});XGP.forEach(function(q){if(q[0]>=desde&&q[0]<ref&&q[5]!=null&&XG[q[1]]&&XG[q[2]]){[[q[1],q[3],q[4],q[5],q[6]],[q[2],q[4],q[3],q[6],q[5]]].forEach(function(z){var x=XG[z[0]];x[0]++;x[1]+=z[1];x[2]+=z[3];x[3]+=z[2];x[4]+=z[4]})}});
  try{rebuild()}catch(e){throw e}
  wk.forEach(function(m){if(P.att[m[1]]==null||P.att[m[2]]==null)return;var z=STATS0[skey(m)];if(!z)return;var mk=null;
   if(z[6]>1&&z[7]>1&&z[8]>1){var s=1/z[6]+1/z[7]+1/z[8];mk={q:[1/z[6]/s,1/z[7]/s,1/z[8]/s],ov:z[9]>1&&z[10]>1?(1/z[9])/(1/z[9]+1/z[10]):null}}
   var r=predict(m[1],m[2],{mkt:mk}),C=PLModel.cornerModel(r.ce[0],r.ce[1],CBASE).M,T=PLModel.countModel(r.sot[0],r.sot[1],SBASE.sot,PLModel.SK.sot).M,S=PLModel.countModel(r.sh[0],r.sh[1],SBASE.sh,PLModel.SK.sh).M,KK=PLModel.KK,kh=CDB.h+KK.gTeam*(r.cd[0]-CDB.h),ka=CDB.a+KK.gTeam*(r.cd[1]-CDB.a),mT=CDB.t+KK.gT*(r.cd[0]+r.cd[1]-CDB.t),kt=PLModel.nbPmf(mT,KK.k,30),K=PLModel.matrix(kh,ka,0,14);
   var p=function(M,f){var s=0;M.forEach(function(w,i){w.forEach(function(v,j){if(f(i,j))s+=v})});return s},ev=[],
    add=function(n,M,x,y,f){if(x==null||y==null)return;ev.push([n,+p(M,f).toFixed(4),f(x,y)?1:0])},ov=function(l){return function(i,j){return i+j>l}},hh=function(l){return function(i){return i>l}},aa=function(l){return function(i,j){return j>l}};
   var x=m[3],y=m[4];add('1',r.M,x,y,function(i,j){return i>j});add('X',r.M,x,y,function(i,j){return i===j});add('2',r.M,x,y,function(i,j){return i<j});
   [1.5,2.5,3.5].forEach(function(l){add('g'+l,r.M,x,y,ov(l))});add('b',r.M,x,y,function(i,j){return i>0&&j>0});[.5,1.5].forEach(function(l){add('gh'+l,r.M,x,y,hh(l));add('ga'+l,r.M,x,y,aa(l))});
   [8.5,9.5,10.5].forEach(function(l){add('c'+l,C,z[4],z[5],ov(l))});[3.5,4.5,5.5].forEach(function(l){add('ch'+l,C,z[4],z[5],hh(l));add('ca'+l,C,z[4],z[5],aa(l))});
   [7.5,8.5,9.5].forEach(function(l){add('s'+l,T,z[2],z[3],ov(l))});[3.5,4.5].forEach(function(l){add('sh'+l,T,z[2],z[3],hh(l));add('sa'+l,T,z[2],z[3],aa(l))});
   [22.5,24.5,26.5].forEach(function(l){add('t'+l,S,z[0],z[1],ov(l))});[10.5,12.5,14.5].forEach(function(l){add('th'+l,S,z[0],z[1],hh(l));add('ta'+l,S,z[0],z[1],aa(l))});
   if(z[17]!=null){var ct=z[17]+z[18]+z[19]+z[20];[2.5,3.5,4.5].forEach(function(l){ev.push(['k'+l,+kt.reduce(function(s,v,i){return s+(i>l?v:0)},0).toFixed(4),ct>l?1:0])});[1.5].forEach(function(l){add('kh'+l,K,z[17]+z[19],z[18]+z[20],hh(l));add('ka'+l,K,z[17]+z[19],z[18]+z[20],aa(l))})}
   var iz=[],ros=function(M,x,y){if(x==null||y==null||!M[x]){iz.push(null,null);return}var tot=0,lo=0,row=0,R=M.map(function(w){return w.reduce(function(s,v){return s+v},0)});R.forEach(function(v){tot+=v});for(var i=0;i<x;i++)lo+=R[i];iz.push([+(lo/tot).toFixed(5),+((lo+R[x])/tot).toFixed(5)]);var l2=0;for(var j=0;j<y;j++)l2+=M[x][j]||0;iz.push([+(l2/R[x]).toFixed(5),+((l2+(M[x][y]||0))/R[x]).toFixed(5)])};
   ros(r.M,x,y);ros(T,z[2],z[3]);ros(S,z[0],z[1]);ros(C,z[4],z[5]);if(z[17]!=null)ros(K,z[17]+z[19],z[18]+z[20]);else iz.push(null,null);
   var X={g:r.M,s:T,t:S,c:C,k:K,kt:kt};if(PRUEBA)PRUEBA(X,m,z);
   var ex=ev;ev=[];for(var q_=1.5;q_<20;q_++){if(q_>5){add('th'+q_,S,z[0],z[1],hh(q_));add('ta'+q_,S,z[0],z[1],aa(q_))}if(q_<7){add('sh'+q_,T,z[2],z[3],hh(q_));add('sa'+q_,T,z[2],z[3],aa(q_))}if(q_<8){add('ch'+q_,C,z[4],z[5],hh(q_));add('ca'+q_,C,z[4],z[5],aa(q_))}}[.5,1.5,2.5].forEach(function(l){add('gh'+l,r.M,x,y,hh(l));add('ga'+l,r.M,x,y,aa(l))});var fx=ev;ev=ex;
   OUT.push({f:fx,z:iz,o:z.slice(6,11),d:m[0],h:m[1],a:m[2],e:ev,sh:r.sh,so:r.sot,g:[r.lh,r.la],ov:mk?mk.ov:null})})})}
var eq=function(d,f){var o={};TODO.forEach(function(m){if(m[0]>=d&&m[0]<f)o[m[1]]=o[m[2]]=1});return Object.keys(o)};
if(REGISTRO){rebuild();${JUNTA}var MS={ene:0,feb:1,mar:2,abr:3,may:4,jun:5,jul:6,ago:7,sep:8,oct:9,nov:10,dic:11},ya={};S26.forEach(function(m){ya[m[1]+m[2]]=1});
 return FIX.filter(function(f){return !ya[f.h+f.a]&&ODDS[f.h+f.a]&&ODDS[f.h+f.a].avg}).map(function(f){var z=ODDS[f.h+f.a],q=/^\\S+ (\\d+) (\\w{3})(?: · (\\d+):(\\d+))?/.exec(f.d);if(!q||!q[3])return null;var mo=MS[q[2]],t=Date.UTC(+START.slice(0,4)+(mo<6?1:0),mo,+q[1],+q[3]+6,+q[4]),g=function(t,k){return INJ[t]?INJ[t][k]:0};
  var r=predict(f.h,f.a,{mkt:mktFor(f.h,f.a),hAtk:g(f.h,'atk'),hDef:g(f.h,'def'),aAtk:g(f.a,'atk'),aDef:g(f.a,'def')}),R=function(a,d){return a.map(function(v){return +v.toFixed(d)})},u=z.ou||[null,null,null,null];
  var cs=(CODS||{})[f.h+f.a],pc={};if(cs){var XM={g:r.M,c:PLModel.cornerModel(r.ce[0],r.ce[1],CBASE).M};cs.forEach(function(c){pc[c]=+junta(XM,[{f:c[0],c:c.slice(1)}]).toFixed(4)})}
  /* líneas de «Lo mejor» (mismas que diseno/mejor.js): [probabilidad, lo normal en la liga] */
  var XL={g:r.M,c:PLModel.cornerModel(r.ce[0],r.ce[1],CBASE).M,s:PLModel.countModel(r.sot[0],r.sot[1],SBASE.sot,PLModel.SK.sot).M,t:PLModel.countModel(r.sh[0],r.sh[1],SBASE.sh,PLModel.SK.sh).M},lm={},LG=MATCHES.filter(function(m){return m[0]>='2025-08-01'}),
   pon=function(k,c){var fu=jCod(c),n=0,s=0;LG.forEach(function(m){var z=STATS0[skey(m)],v=k==='g'?[m[3],m[4]]:!z?null:k==='t'?[z[0],z[1]]:k==='s'?[z[2],z[3]]:[z[4],z[5]];if(v&&v[0]!=null){n++;s+=fu(v[0],v[1])}});lm[k+c]=[+junta(XL,[{f:k,c:c}]).toFixed(4),+(s/n).toFixed(4)]};
  ['1','2','1X','X2'].forEach(function(c){pon('g',c)});[['t',5.5,19.5],['s',1.5,6.5],['c',1.5,7.5],['g',.5,2.5]].forEach(function(q){for(var v=q[1];v<=q[2];v++)['Ho','Hu','Ao','Au'].forEach(function(c){pon(q[0],c+v)})});
  return{l:lm,m:pc,h:f.h,a:f.a,j:f.j,t:new Date(t).toISOString().slice(0,16)+'Z',c:UPD.at,p:R([r.mk.H,r.mk.D,r.mk.A,r.mk.over(r.mk.tot,2.5),r.mk.btts],4),s:R([r.mlh,r.mla],3),e:R(r.sot.concat(r.sh,r.ce,r.cd),2),o:z.avg.concat(u.slice(0,2)),x:(z.max||[null,null,null]).concat(u.slice(2,4)),b:z.mb||null,n:z.nb||null}}).filter(Boolean)}
correr('2025-08-01','2026-07-01',LIGA.pri25,eq('2025-08-01','2026-07-01'));
correr('2026-08-01','2027-07-01',PRI26,eq('2026-08-01','2027-07-01'));
return OUT;`;
const doc = { getElementById: () => nada, querySelector: () => nada, querySelectorAll: () => [], createElement: () => nada, head: nada, body: nada, addEventListener() { } };
const out = new Function('document', 'window', 'localStorage', 'matchMedia', 'LOGOS', 'LOGO_ON', 'TCOL', 'LOGOS_D', 'XGP', 'PRUEBA', 'REGISTRO', 'CODS', cuerpo.replace('NSIM=4000', 'NSIM=1') + pie)(doc, {}, { getItem: () => null, setItem() { } }, () => ({ matches: false, addEventListener() { } }), {}, false, {}, {}, XGP, global.PRUEBA || null, process.argv[4] === 'registro', process.argv[5] ? JSON.parse(fs.readFileSync(process.argv[5], 'utf8')) : null);
process.stdout.write(JSON.stringify(out));
