/* Probabilidad conjunta de varias selecciones del MISMO partido.
   Dentro de una familia (goles, tiros a puerta, tiros, córners, tarjetas) es exacta con la matriz del modelo; entre familias usa la relación
   medida en 2025-27 con tools/correlaciones.py (orden: goles, tiros a puerta, tiros, córners, tarjetas; local y visitante). */
var JR=LIGA.jr||[[1,0,0.51,0.07,0,0.09,-0.13,0,0,0.07],[0,1,0,0.56,0,0.2,0.11,0,0.1,0],[0.51,0,1,0,0.54,0,0.2,-0.08,0,0],[0.07,0.56,0,1,0,0.55,0,0.15,0,0],[0,0,0.54,0,1,0,0.46,-0.18,0,0],[0.09,0.2,0,0.55,0,1,-0.13,0.35,0,-0.08],[-0.13,0.11,0.2,0,0.46,-0.13,1,0,0,0],[0,0,-0.08,0.15,-0.18,0.35,0,1,0,-0.09],[0,0.1,0,0,0,0,0,0,1,0.2],[0.07,0,0,0,0,-0.08,0,-0.09,0.2,1]];
var JO={g:0,s:1,t:2,c:3,k:4},JZ=null;
function jCod(c){var m=/^([THA])([ou])([\d.]+)$/.exec(c),l;if(m){l=+m[3];var v=m[1]==='T'?function(i,j){return i+j}:m[1]==='H'?function(i){return i}:function(i,j){return j};return m[2]==='o'?function(i,j){return v(i,j)>l?1:0}:function(i,j){return v(i,j)<l?1:0}}
 m=/^D([ha])([+-][\d.]+)$/.exec(c);if(m){l=+m[2];var s=m[1]==='h'?1:-1;return function(i,j){return s*(i-j)+l>0?1:0}}
 return{'1':function(i,j){return i>j?1:0},X:function(i,j){return i===j?1:0},'2':function(i,j){return i<j?1:0},'1X':function(i,j){return i>=j?1:0},X2:function(i,j){return i<=j?1:0},'12':function(i,j){return i!==j?1:0},BS:function(i,j){return i&&j?1:0},BN:function(i,j){return i&&j?0:1}}[c]}
function jBin(s,n,k){var q=1-s,f=Math.pow(q,n),c=0;for(var i=0;i<k&&i<=n;i++){c+=f;f=q>0?f*(n-i)/(i+1)*s/q:0}return Math.max(0,1-c)}
/* L: [{f:familia,c:código}] o de jugador [{f:'g'|'s'|'t',sd:'h'|'a',s:parte del equipo,k:mínimo,p:probabilidad}] ; X: {g,s,t,c,k: matrices, kt: total de tarjetas} */
function jSuma(M,w){var s=0,t=0;for(var i=0;i<M.length;i++)for(var j=0;j<M[i].length;j++){t+=M[i][j];s+=M[i][j]*w(i,j)}return s/t}
function junta(X,L){
 var G=[],por={};L.forEach(function(l){if(l.sd&&l.f!=='g'){G.push({f:l.f,p:l.p,w:function(i,j){return jBin(l.s,l.sd==='h'?i:j,l.k)}});return}var g=por[l.f];if(!g){g=por[l.f]={f:l.f,L:[]};G.push(g)}g.L.push(l)});
 G.forEach(function(g){if(!g.L)return;var fs=g.L.filter(function(l){return !l.sd}).map(function(l){return jCod(l.c)}),sh={h:[],a:[]};g.L.forEach(function(l){if(l.sd)sh[l.sd].push(l.s)});
  var ie=function(S,n){var r=0;for(var b=0;b<1<<S.length;b++){var q=1,sg=1;for(var k=0;k<S.length;k++)if(b>>k&1){q-=S[k];sg=-sg}r+=sg*Math.pow(Math.max(0,q),n)}return Math.max(0,r)};
  g.w=function(i,j){for(var k=0;k<fs.length;k++)if(!fs[k](i,j))return 0;return(sh.h.length?ie(sh.h,i):1)*(sh.a.length?ie(sh.a,j):1)};
  if(g.f==='k'&&g.L.length===1&&g.L[0].c[0]==='T'&&X.kt){var f=jCod(g.L[0].c);g.p=X.kt.reduce(function(s,v,n){return s+v*f(n,0)},0)/X.kt.reduce(function(s,v){return s+v},0)}
  else g.p=jSuma(X[g.f],g.w)});
 if(!G.length)return 1;var ex=G.reduce(function(s,g){return s*g.p},1);if(G.length===1||!ex)return ex;
 var n=20000,i,j,k,q;
 if(!JZ){var s=20261222,rn=function(){s=s+0x6D2B79F5|0;var t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296},C=[];
  for(i=0;i<10;i++){C[i]=[];for(j=0;j<=i;j++){q=JR[i][j];for(k=0;k<j;k++)q-=C[i][k]*C[j][k];C[i][j]=i===j?Math.sqrt(Math.max(1e-6,q)):q/C[j][j]}}
  var Fi=function(x){var t=1/(1+.2316419*Math.abs(x)),d=.3989423*Math.exp(-x*x/2)*t*(.3193815+t*(-.3565638+t*(1.781478+t*(-1.821256+t*1.330274))));return x>0?1-d:d};
  JZ=new Float32Array(n*10);var e=[];for(i=0;i<n;i++){if(i%2)for(k=0;k<10;k++)e[k]=-e[k];else for(k=0;k<10;k++)e[k]=Math.sqrt(-2*Math.log(1-rn()))*Math.cos(6.2831853*rn());for(k=0;k<10;k++){q=0;for(j=0;j<=k;j++)q+=C[k][j]*e[j];JZ[i*10+k]=Fi(q)}}}
 var F={};G.forEach(function(g){if(F[g.f])return;var M=X[g.f],t=0,R=M.map(function(w){var c=0,r=w.map(function(v){return c+=v});t+=c;return{c:r,s:c}}),a=0;R.forEach(function(r){a+=r.s;r.a=a/t});F[g.f]={R:R,o:JO[g.f]*2}});var fk=Object.keys(F),pr=G.map(function(){return 0}),jo=0;
 for(i=0;i<n;i++){var v={};for(k=0;k<fk.length;k++){var z=F[fk[k]],u=JZ[i*10+z.o],x=0,y=0;while(x<z.R.length-1&&z.R[x].a<u)x++;var r=z.R[x];u=JZ[i*10+z.o+1]*r.s;while(y<r.c.length-1&&r.c[y]<u)y++;v[fk[k]]=[x,y]}
  q=1;for(k=0;k<G.length;k++){var d=v[G[k].f],w=G[k].w(d[0],d[1]);pr[k]+=w;q*=w}jo+=q}
 var ps=G.map(function(g){return g.p}),lo=Math.max(0,ps.reduce(function(s,p){return s+p},0)-ps.length+1);
 return Math.max(lo,Math.min(Math.min.apply(null,ps),ex*(jo/n)/pr.reduce(function(s,p){return s*p/n},1)))}
