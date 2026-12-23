/* Historia: radio durante la partida, frases de los recuerdos, diálogo del cartel final y las dos escenas (la llamada y la decisión).
   Las variantes salen de la partida de ORION, que vive en el mismo dominio (ORIONV2 en GitHub Pages). */
import VO from './a/voces.webp';import NI from './a/nilo.webp';import RE from './a/recus.webp';import H1 from './a/h01.webp';import H2 from './a/h02.webp';import H2C from './a/h02c.webp';import H2N from './a/h02n.webp';import H3 from './a/h03.webp';import H4 from './a/h04.webp';
const $=s=>document.querySelector(s),url=b=>URL.createObjectURL(new Blob([b],{type:'image/webp'}));
/* sin partida se cuenta la versión de Sincronía: Mara a bordo, Kael vivo, Vera libre */
export const decide=()=>{let r={};try{r=JSON.parse(localStorage.getItem('cosmicSquadronV72SaveV1')||'{}')?.rpg||{};}catch(e){}return{mara:r.historia?.mara!=='acusar',kael:r.mission07?.fate!=='finish',vera:r.mission04?.lastChoice!=='sabotage',mando:r.mission06?.lastChoice==='command'};};
/* líneas: [quién, texto, cara de Nilo o número de recuerdo, fondo de la escena]. Caras de Nilo: 0 tranquilo, 1 alerta, 2 preocupado, 3 confuso, 4 emocionado, 5 se apaga */
/* nombre y celda del retrato en voces.webp; sin celda, solo voz */
const VOZ={nilo:['Nilo',0],orion:['Orion',1],mara:['Mara',2],ilya:['Ilya',3],sora:['Sora',4],kant:['Kant',5],kael:['Kael',6],vela:['Vela',7],vera:['Vera Sanz',8],eco:['Tu eco',1],recuerdo:['Recuerdo'],llama:['Señal de auxilio'],verdugo:['Verdugo'],cent:['Centurión del Coro'],esfera:['Unidad de apoyo']};
/* ini: al empezar · mo: momento de la fase · je: jefe · mj: jefe a media vida · fin: cartel final */
const GUION=d=>({
muelle:{ini:[['ilya','Los pilotos del Coro despiertan y ninguno sabe su nombre. Si está en algún sitio, es ahí.']],
 mo:[['sora','Núcleos vacíos con sello de Helios. Es la ruta de la autopista. Terminaba aquí.']],
 je:[['verdugo','Dormían. Los has despertado.']],
 fin:[['nilo','Recogía a los pilotos cuando su sincronía llegaba a cien. Tú ibas camino.',2]]},
forja:{ini:[['ilya','Conozco esas prensas. Aprendí a montar motores en unas iguales. No pregunté para qué eran.']],
 mo:[['nilo','Pesa demasiado para ir vacío. No mires qué lleva.',2]],
 je:[['ilya','La cabina está soldada. Ese es el ORION sin piloto que querían.']],
 fin:[['orion','No había nadie dentro.'],['nilo','Nunca lo hubo. Era la idea.',2]]},
sueno:{ini:d.mara?[['mara','Mi litera era la cuarta. No toques nada.']]:[['mara','Orion. Esa litera es mía. Voy.'],['mara','No toques nada hasta que llegue.']],
 mo:[['nilo','Los que se mueven siguen soñando. Con luz se quedan quietos.',1]],
 je:[['mara','Volaban en mi ala. Partieron un recuerdo en dos y a cada una le dieron la mitad.']],
 fin:[['mara','Ya está. Ya podéis dormir.'],...(d.vera?[]:[['nilo','Hay una cápsula con pulso. Es Vera Sanz. Está viva.',1]]),['vera',d.vera?'Aquí Vera. El Archivo se abre con códigos de la Mesa Negra. Yo los transmitía.':'¿Orion? Llevo semanas contando gotas. Sé cómo se abre el Archivo.']]},
archivo:{fin:[['nilo','Tu ficha. Primer recuerdo: extraviado en el envío.',1],['nilo','La fecha es la de mi primer arranque. Qué casualidad.',3],['sora','La Cuna no abre mientras le llegue señal. Sale de una torre, en Neo Alba.']]},
brasa:{ini:[['mara','No queda nadie ahí abajo. Los sacaste tú.']],
 mo:[[d.kael?'kael':'vela','En la 03 cazasteis al mensajero. Esto es la antena.']],
 je:[['sora','Repite una orden firmada por Helena Bruma. Ella ya no está. La orden sigue.']],
 fin:[['nilo','Queda un repetidor en los tejados. Y la armadura no aguanta otro vuelo.']]},
azotea:{ini:[['nilo','Armadura fuera de servicio. Toca a pie y por los tejados.']],
 mo:[['mara','Esa nave viene a por el repetidor. No le dejes aterrizar.']],
 je:[['cent','Orden recibida. Orden cumplida.']],
 fin:[['sora','Silencio en todos los canales. Era la última firma.']]},
cuna:{ini:[['nilo','La puerta se ha abierto antes de que llegaras. Me esperaba a mí.',3]],
 mo:[['nilo','Aquí nada pesa hasta que alguien lo recuerda.']],
 je:[['eco','No te llamaba a ti.']],
 mj:[['eco','Tú te quedaste con el nombre. Yo, con todo lo demás.']],
 fin:[['eco','Me falta el primer día. Lo llevas al lado.']]},
sinfin:{ini:[['nilo','Aquí el reloj no avanza. Pelea lo que quieras: nadie te espera tarde.']]}});
/* posición de cada fase en la lámina de recuerdos */
export const R0={muelle:0,forja:3,sueno:6,cuna:9};
export const RECUS={muelle:['Una insignia nueva. Juré sin leer la letra pequeña.','La taquilla de al lado de Lince. Estaba vacía. Nadie dijo por qué.','Luces de cabina en la mira. Eran ventanas.'],
forja:['Ilya, con menos ojeras, dentro de un motor. Cantaba.','La primera vez que se cerró la cabina. Olía a otra persona.','Café malo, vistas excelentes. Dos tazas.'],
sueno:['Una voz cantando junto a la ventana. Llovía.','Mi litera de la academia. Un avión de juguete en la almohada.','Mara dormida en su silla, con los cascos puestos. Me había esperado.'],
cuna:['Un tejado. Cuento naves hasta que me llaman a cenar.','Una mano grande sobre la mía. «Suave. Ella sabe volar».','Pintura fresca en el morro. Cuatro letras.']};
const PRO=d=>[['nilo','Orion, una llamada de auxilio. No es del convoy.',1,'h1'],['orion','Verifica la firma.'],['nilo','Verificada. Dos veces. Es la tuya.',3],['llama','Nilo, aquí Orion. Vuelve a por mí.'],d.mara?['mara','Lince lleva el convoy. Te dije que la próxima vez volaría contigo.']:['kant','Lince lleva el convoy. No puedo ordenarle que vaya, Orion. Vuelva entero.']];
const DECI=(d,n)=>[['nilo','La Cuna se apaga. Cada recuerdo vuelve con su dueño.',0,'h4'],d.mando?['kant','Los pilotos del Coro están diciendo sus nombres por radio. Los oye toda la flota.']:['ilya','En la nave médica hay pilotos del Coro diciendo sus nombres en voz alta.'],
 ['nilo','Falta uno. Una avioneta. Una mano pequeña en el morro. Es tuyo, Orion.',3,'h2'],['orion','¿Dónde lo has encontrado?'],['nilo','No lo he encontrado. Soy yo. Se perdió en el envío y se quedó en tu nave.',2],['nilo','Así que esta cara era la tuya.',4,'h2c'],
 ...(n>11?[['nilo','Lo has traído todo. Ya solo falto yo.',0,'h4']]:[]),['nilo','Si vuelvo contigo, lo recordarás. Si me quedo, te lo cuento yo.',2,'h4']];
const FINA=[['nilo','Abre la mano, como entonces.',5,'h4'],['orion','Hacía frío. Me daba miedo. Y no quería bajarme.',0,'h2'],['esfera','Unidad de apoyo en línea. Sin nombre asignado.',0,'h3'],['orion','Nilo. Como mi primera nave.',0,'h2n']];
const FINB=d=>[['orion','Quédate.',0,'h4'],[d.mara?'mara':'kant',d.mara?'El convoy sigue ahí. ¿Os venís los dos?':'El convoy les espera. A los dos.'],['nilo','Control de memoria, Orion. ¿Cómo se llamaba tu primera nave?'],['orion','Me lo has dicho. Pero no me acuerdo.'],['nilo','Entonces te lo cuento otra vez. Se llamaba Nilo.',4,'h2n']];
let G=null,gId='',cola=[],vis=null,tv=0,esp=0,oido=new Set(),fondo={};
const celda=(k,i,c,f)=>'<i class="'+k+'" style="background-position:'+i%c*100/(c-1)+'% '+(i/c|0)*100/(f-1)+'%"></i>';
const cara=(k,x=0)=>k==='nilo'?celda(k,x,3,2):k==='recuerdo'?celda(k,x,3,4):VOZ[k][1]===undefined?'':celda(k,VOZ[k][1],5,2);
const linea=([k,t,x])=>cara(k,x)+'<div><b>'+VOZ[k][0]+'</b><p>'+t+'</p></div>';
export const cartelH=id=>(GUION(decide())[id]?.fin||[]).map(l=>'<div class="ra">'+linea(l)+'</div>').join('');
export function preparaH(){for(const [k,b]of[['voces',VO],['nilo',NI],['recus',RE]])document.documentElement.style.setProperty('--'+k,'url('+url(b)+')');fondo={h1:url(H1),h2:url(H2),h2c:url(H2C),h2n:url(H2N),h3:url(H3),h4:url(H4)};}
/* al volver al menú se olvida lo oído; un reintento no lo repite */
export function olvida(){gId='';}
export function calla(){cola=[];vis=null;$('#rad').classList.remove('on');}
export function fase(id,nueva){if(id!==gId){gId=id;G=GUION(decide())[id]||{};oido.clear();}if(nueva)radio('ini',2.6);}
export function radio(k,es=0){if(!G?.[k]||oido.has(k))return;oido.add(k);cola.push(...G[k]);if(!vis)esp=es;}
/* se cuela: la línea cortada vuelve a sonar después */
export function di(...l){if(vis)cola.unshift(vis);cola.unshift(l);vis=null;esp=0;}
/* oc: hay un rótulo grande en pantalla */
export function pasoH(dr,oc){if(vis){if((tv-=dr)>0)return;vis=null;esp=.25;$('#rad').classList.remove('on');}
 if(!cola.length||(esp-=dr)>0||oc)return;vis=cola.shift();tv=1.7+vis[1].length*.05;$('#rad').innerHTML=linea(vis);$('#rad').classList.add('on');}
/* escena a pantalla completa: una línea por pulsación; ops = botones de la última */
function escena(L,ops){let i=0;const e=$('#esc');e.hidden=false;const pinta=()=>{const bg=L.slice(0,i+1).reverse().find(l=>l[3])[3],u=i===L.length-1,B=u?ops:[['Siguiente',()=>{i++;pinta();}],['Saltar',()=>{i=L.length-1;pinta();}]];
 e.dataset.b=bg;e.style.backgroundImage='url('+fondo[bg]+')';e.innerHTML='<div class="ra" aria-live="polite">'+linea(L[i])+'</div><div class="ops">'+B.map(([t,,s],j)=>'<button class="'+(j&&!u?'men':'g')+'">'+t+(s?'<small>'+s+'</small>':'')+'</button>').join('')+'</div>';
 e.querySelectorAll('button').forEach((b,j)=>b.onclick=B[j][1]);e.querySelector('button').focus();};pinta();}
const cierra=f=>()=>{$('#esc').hidden=true;f();};
export const prologo=f=>escena(PRO(decide()),[['Entrar',cierra(f)]]);
export function decision(n,f){const d=decide(),fin=(c,L)=>()=>{try{localStorage.setItem('orion_ecos_fin',c);}catch(e){}escena(L,[['Fin',creditos(f)]]);};
 escena(DECI(d,n),[['Recordar',fin('recordar',FINA),'Nilo se apaga y recuperas ese día'],['Que se quede',fin('quedar',FINB(d)),'Nilo sigue contigo y te lo cuenta']]);}
const creditos=f=>()=>{const e=$('#esc');e.innerHTML='<h2>Ecos</h2><p>Un juego de Iván Mardones. KITTGAMES.</p><small>'+$('#cre').innerHTML+'</small><button class="g">Elegir fase</button>';e.querySelector('button').onclick=cierra(f);e.querySelector('button').focus();};
