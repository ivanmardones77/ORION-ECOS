/* Fases. Las posiciones de los enemigos van de 0 a 1 dentro de su arena. Lo que hay entre arenas es recorrido. */
export const NIVELES=[
/* contenedores que se escalan y cargas colgadas de grúa */
{id:'muelle',nom:'El muelle',jefe:'Verdugo',largo:194,rec:[[17,4.7],[62.5,3.9],[88,5.1]],
 avisos:[[1,'{agacha}: agacharse. Pasas bajo el haz y bajo los disparos'],[8.6,'{salto}: saltar. Dos veces, más alto'],[17.4,'El láser se apaga a ratos. Rodando con {rueda} también se cruza'],[29,'{sable}: tres golpes. El tercero derriba'],[43,'Golpea justo cuando te ataquen y lo desvías'],[62,'En el aire, {agacha} y golpea: ataque en picado'],[71.5,'Salta y golpea a la vez: corte ascendente. Sigue golpeando en el aire']],
 huecos:[[54.5,61],[64,70.5],[109,112.6],[122.4,126.6],[140,144.2]],bloq:[[11.5,1.5,5],[17,3,4.6],[24.2,1.6,4.4],[117.4,1.3,1.8],[131.4,1.5,1.8],[149.6,1.4,2.4]],plat:[[36,2.5,4],[45,2.6,3.6],[80,2.5,4],[88,2.6,3.6],[174,2.6,3.6],[186,2.6,3.6]],movil:[{pen:1,x:57.7,y:1.4,w:2.8,dx:1.5,per:4},{pen:1,x:67.2,y:1.9,w:2.8,dx:1.5,per:3.6}],
 pel:[{t:'rasante',x:6.3,w:3},{t:'laser',x:20.7,per:2.6,fa:0},{t:'laser',x:161.8,per:2.4,fa:.4,dx:2.6,pm:4.4}],latas:[[34,0],[36,2.5],[48,0],[78,0],[88,2.6],[105,0],[135.5,0],[172,0],[188,0]],
 arenas:[{a:30,b:51,ol:[[['larva',.55],['larva',.8]],[['larva',.1],['larva',.9],['guardia',.8]]]},{a:74,b:95,ol:[[['guardia',.8],['tirador',.95]],[['escudo',.75]],[['eco',.9],['eco',.1],['larva',.7]]]},{a:97,b:158,mo:'carguero',ol:[]},{a:168,b:193,jefe:'bruto',ol:[[['bruto',.75]]]}]},
/* se empieza peleando; cintas que empujan bajo las prensas */
{id:'forja',nom:'Los talleres',jefe:'ORION-03',largo:140,rec:[[21,5.1],[61,3],[110.5,4.2]],
 huecos:[[49,55.5],[65.5,70],[97.5,102.4],[108.6,112.5]],plat:[[12,2.4,3.4],[21,2.6,4],[78,2.6,3.6],[88,2.4,4],[119,2.5,3.2],[132,2.5,3.2]],movil:[{x:52.2,y:1,w:2.2,dx:1.4,per:4},{x:99.9,y:1.1,w:2.4,dy:.9,per:3.4},{x:110.5,y:1.1,w:2.2,dy:-.9,per:3}],
 pel:[{t:'cinta',a:29,b:48,v:-2.8},{t:'prensa',x:33.5,w:2,per:2.8,fa:0},{t:'prensa',x:38.5,w:2,per:2.8,fa:.33},{t:'prensa',x:43.5,w:2,per:2.8,fa:.66},{t:'cinta',a:56.5,b:65.5,v:3},{t:'prensa',x:61,w:2,per:2.6,fa:.2},{t:'prensa',x:106.1,w:2,per:2.8,fa:.5}],latas:[[9.5,0],[24,0],[76,0],[88,2.4],[117,0],[134,0]],
 arenas:[{a:6,b:27,ol:[[['guardia',.6],['dron',.85]],[['tirador',.92],['guardia',.15],['dron',.7]]]},{a:72,b:95,mo:'montacargas',ol:[]},{a:114,b:138,jefe:'coloso',ol:[[['coloso',.5]]]}]},
/* suelos que se apagan y literas sobre el agua */
{id:'sueno',nom:'Los dormitorios',jefe:'Las gemelas',largo:142,rec:[[17.5,4.1],[63.2,4.5],[107.4,4.4]],
 huecos:[[8,27],[103.5,111]],bloq:[[58,1.1,2.4],[63.2,1.9,2.4],[68,1.1,2.4],[72.6,1.9,2.2]],plat:[[17.5,1.6,2.6],[36,2.5,4],[46,2.4,3.6],[85,2.6,4.4],[95,2.4,3.4],[121,2.5,4],[132,2.5,4]],movil:[],
 fan:[[10.6,1,2.2,3.6,0],[14,1.9,2.2,3.6,.4],[21,2.3,2.2,3.6,.1],[24.4,1.3,2.2,3.6,.5],[106,1.2,2,3.2,0],[108.9,1.9,2,3.2,.45]],
 pel:[{t:'agua',a:55,b:75.5,per:3.2,fa:0}],latas:[[42,0],[91,0]],osc:.75,
 arenas:[{a:30,b:52,ol:[[['eco',.7],['larva',.9]],[['eco',.1],['eco',.9],['larva',.6]]]},{a:78,b:101,mo:'apagon',ol:[]},{a:114,b:139,jefe:'gemelas',ol:[[['luz',.72],['sombra',.88]]]}]},
{id:'archivo',nom:'El archivo',jefe:'Ada Ferrer',largo:50,duelo:1,huecos:[],plat:[],movil:[],pel:[],latas:[],arenas:[{a:15,b:37,jefe:'duelo',ol:[]}]},
/* vuelo arcade con la armadura: brasa.js */
{id:'brasa',nom:'Neo Alba',jefe:'La torre del Coro',vuelo:1,largo:60,huecos:[],plat:[],movil:[],pel:[],latas:[],arenas:[]},
/* asalto visto desde arriba: azotea.js */
{id:'azotea',nom:'Azoteas',jefe:'Centurión del Coro',vuelo:1,cen:1,largo:60,huecos:[],plat:[],movil:[],pel:[],latas:[],arenas:[]},
/* ascenso: plataformas que orbitan y chorros de luz que levantan */
{id:'cuna',nom:'La Cuna',jefe:'Tu eco',largo:145,rec:[[22.6,7.7],[67.4,6.2],[110.6,5.4]],
 huecos:[[8,27],[55,74],[103.5,113]],plat:[[22.6,5.2,3.4],[35,2.5,3.6],[46,2.7,3.6],[62,2.8,3.4],[72,2.4,2.2],[84,2.6,4],[95,2.6,4],[123,2.6,3.4],[135,2.6,3.4]],
 movil:[{x:12.8,y:2.2,w:2,r:1.9,per:7,fa:0},{x:12.8,y:2.2,w:2,r:1.9,per:7,fa:.333},{x:12.8,y:2.2,w:2,r:1.9,per:7,fa:.667},{x:57.6,y:1.2,w:2.2,dy:1,per:3.4},{x:67.4,y:3.2,w:2,r:1.7,per:6,fa:0},{x:67.4,y:3.2,w:2,r:1.7,per:6,fa:.5}],
 pel:[{t:'chorro',a:16.9,b:19.3,h:5.8},{t:'laser',x:75.8,per:2.4,fa:0},{t:'chorro',a:105,b:107,h:4.4},{t:'laser',x:108.3,per:2.6,fa:.3},{t:'chorro',a:109.6,b:111.6,h:4.4}],latas:[[33,0],[49,0],[82,0],[98,0]],
 arenas:[{a:30,b:52,ol:[[['guardia',.8],['eco',.1],['dron',.6]],[['tirador',.93],['eco',.8],['eco',.15],['dron',.4]]]},{a:78,b:101,mo:'gravedad',ol:[]},{a:116,b:142,jefe:'reflejo',ol:[[['reflejo',.75]]]}]},
/* rondas sin fin: Sinfin en momentos.js */
{id:'sinfin',nom:'El horizonte',jefe:'',sf:1,largo:36,huecos:[],plat:[[11.5,2.5,3.6],[22.5,2.6,3.6]],movil:[],pel:[],latas:[[7,0],[27,0]],arenas:[{a:4,b:30,mo:'sinfin',ol:[]}]}];
/* un salto llega a 2 m y el doble a unos 3,4 y 8 de largo: ni un hueco sin apoyo a tiro */
export function valida(){const e=[];for(const n of NIVELES){const ap=[...n.plat.map(p=>[p[0]-p[2]/2,p[0]+p[2]/2]),...(n.fan||[]).map(p=>[p[0]-p[2]/2,p[0]+p[2]/2]),...n.movil.map(m=>[m.x-m.w/2,m.x+m.w/2]),...n.pel.filter(p=>p.t==='chorro').map(p=>[p.a,p.b])];for(const a of n.arenas)if(a.mo!=='carguero')for(const [x,y]of n.huecos)if(x<a.b&&y>a.a)e.push(n.id+' hueco dentro de arena '+a.a);
 for(const [x,y]of n.huecos){let q=x;for(const [a,b]of ap.filter(([a,b])=>b>x&&a<y).sort((a,b)=>a[0]-b[0])){if(a-q>6)e.push(n.id+' sin apoyo en '+q);q=Math.max(q,b);}if(y-q>6.5)e.push(n.id+' sin apoyo en '+q);}
 for(const [x,h,w]of n.bloq||[])if(h>1.95&&!n.bloq.some(b=>b[1]<h&&h-b[1]<3&&Math.abs(b[0]-x)<w/2+b[2]/2+3))e.push(n.id+' bloque alto '+x);
 for(const [x,y]of n.latas)if(y&&!n.plat.some(p=>p[1]===y&&Math.abs(p[0]-x)<p[2]/2+.6))e.push(n.id+' bidón en el aire '+x);}return e;}
