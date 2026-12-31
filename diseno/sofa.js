/* ================= ALINEACIÓN DE SOFASCORE =================
   Su widget oficial (gratis, para insertar). Solo se mira: no entra al modelo ni se copia ningún dato.
   El enlace de cada partido lo pega el usuario y se guarda en su aparato. */
(function(){
var K='sofa'+location.pathname.replace(/index\.html$/,''),abre=0;
function lee(){try{return JSON.parse(localStorage.getItem(K))||{}}catch(e){return{}}}
var M=lee(),ya=0;
/* minutos que faltan para que salga el once (una hora antes del partido); 0 si ya salió o no hay hora */
function falta(h,a){var f=upcoming().filter(function(x){return x.h===h&&x.a===a})[0],w=f&&cuando(f);if(!w||!isFinite(w.t))return null;/* sin hora cargada solo espera al día del partido */var m=(w.t-Date.now())/6e4-(/^\d/.test(w.h)?65:720);return m>0?w:null}
function liga_(t){var m=String(t||'').match(/https:\/\/www\.sofascore\.com\/[^\s"'<>]+/i);return m?m[0]:''}
function guarda(){try{localStorage.setItem(K,JSON.stringify(M))}catch(e){}}
/* acepta el código para insertar, la dirección del widget o el enlace del partido */
function saca(t){t=String(t||'').replace(/&amp;/g,'&').trim();
 var m=t.match(/https:\/\/widgets\.sofascore\.com\/[^\s"'<>]+/i);
 if(m){var i0=m[0].match(/[?&]id=(\d{5,12})/);return /lineups/i.test(m[0])&&i0?i0[1]:''}
 if(/^\d{5,12}$/.test(t))return t;
 if(!/sofascore\.com/i.test(t))return '';
 m=t.match(/[#&?\/]id[:=](\d{5,12})/i)||t.match(/\/event\/(\d{5,12})/i);return m?m[1]:''}
sofaP=function(nuevo){if(!CURM)return;if(nuevo)abre=ya=0;var h=CURM.h,a=CURM.a,g=M[h+a],id=g&&(g.i||g),u=g&&g.u,w=id&&!ya?falta(h,a):null,q='https://www.google.com/search?q='+encodeURIComponent('sofascore '+NAMES[h]+' vs '+NAMES[a]+' lineups'),firma=h+a+(id||'')+abre+oscuro.matches+ya+!!w;
 if(sfC._f===firma)return;sfC._f=firma;
 var forma='<form class="sff"><label for="sfi">Enlace del partido en Sofascore</label><input id="sfi" type="text" inputmode="url" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="https://www.sofascore.com/…"><p class="sfe" role="alert" hidden></p><div class="bac"><button class="btn" type="submit">Mostrar alineación</button><a class="btn ghost" href="'+q+'" target="_blank" rel="noopener">Buscar el partido</a></div></form>';
 var bot='<div class="bac">'+(u?'<a class="btn" href="'+esc(u)+'" target="_blank" rel="noopener">Abrir en Sofascore</a>':'')+(w?'<button class="btn ghost" data-sf="y">Cargar el recuadro ya</button>':'<button class="btn ghost" data-sf="r">Volver a cargar</button>')+'<button class="btn ghost" data-sf="c">Cambiar enlace</button><button class="btn ghost" data-sf="q">Quitar</button></div>'+(abre?forma:'');
 sfD.innerHTML=w?'<p class="sfp"><b>Enlace guardado.</b> El once oficial sale más o menos una hora antes del partido ('+w.dia.toLowerCase()+', '+w.h.replace('Hora','hora')+'). Abre el partido a partir de entonces y el recuadro cargará aquí.</p>'+bot:id?'<iframe class="sfw" title="Alineación de Sofascore: '+esc(NAMES[h]+' contra '+NAMES[a])+'" src="https://widgets.sofascore.com/embed/lineups?id='+id+'&widgetTheme='+(oscuro.matches?'dark':'light')+'" loading="lazy"></iframe><p class="tiny muted">Alineación de Sofascore. Es solo para consultar: el modelo no la usa.</p>'+bot:'<p class="tiny muted">Pega el enlace del partido y aquí verás el parado y los jugadores de Sofascore. Se queda guardado en este aparato. El modelo no lo usa.</p>'+forma;bordes()};
sfC.addEventListener('submit',function(e){e.preventDefault();var t=sfC.querySelector('#sfi').value,id=saca(t),er=sfC.querySelector('.sfe');
 if(!id){er.textContent='Ese enlace no trae el número del partido. Copia la dirección completa desde el navegador, no desde la app: debe terminar en «id:» y un número.';er.hidden=false;return}
 M[CURM.h+CURM.a]={i:id,u:liga_(t)};guarda();abre=ya=0;sfC._f='';sofaP()});
sfC.addEventListener('click',function(e){var b=e.target.closest('[data-sf]');if(!b)return;if(b.dataset.sf==='q'){delete M[CURM.h+CURM.a];guarda();abre=ya=0}else if(b.dataset.sf==='y')ya=1;else if(b.dataset.sf==='r')sfC._f='';else abre=abre?0:1;sofaP()});
})();
