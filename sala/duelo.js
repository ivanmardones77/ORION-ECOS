/* Duelo a sable, uno contra uno. Tajo horizontal: se para o se desvía. Vertical: rompe la guardia, se esquiva con un paso.
   Los dos luchadores usan las mismas reglas; a Orion lo mueve el mando y a Ada la mueve piensa(). g = lo que presta el juego */
const M={h1:{n:'Sword_Regular_A',a:0,p:.25,f:.43,w:.2,sn:.17,t:'h',d:13,l:3.2,te:15,al:2.15,ang:.5,inc:.55},
 h2:{n:'Sword_Regular_B',a:.02,p:.26,f:.5,w:.22,sn:.17,t:'h',d:15,l:3.2,te:17,al:2.15,ang:-.35,inc:.42},
 h3:{n:'Sword_Regular_C',a:.22,p:.62,f:1.05,w:.38,sn:.34,t:'h',d:22,l:4.4,te:26,al:2.4,fu:1,ang:-.9,inc:.8},
 v:{n:'Sword_Attack',a:.04,q:.36,p:.47,f:1.05,w:.46,sn:.1,t:'v',d:25,l:3,te:52,al:2.3,fu:1,ang:-1.35,inc:1},
 em:{n:'Sword_Dash',a:.1,p:.31,f:.95,w:.75,sn:.17,t:'h',d:16,l:15,te:30,al:2.2,fu:1,ang:.1,inc:.35},
 co:{n:'Sword_Dash',a:.14,p:.31,f:.95,w:.15,sn:.15,t:'c',d:58,l:20,te:0,al:3.4,fu:1,ang:.1,inc:.4,cruza:1}};
const RITMO=[{h:.58,s:.4,v:1,es:[1.5,2.4],gu:.3,pa:.15,de:0,L:[['h1'],['v'],['h1']]},{h:.48,s:.34,v:.88,es:[1.2,2],gu:.45,pa:.3,de:.14,L:[['h1','h2'],['v'],['h1','v'],['h1']]},{h:.42,s:.3,v:.8,es:[.9,1.6],gu:.55,pa:.42,de:.22,L:[['h1','h2','h3'],['h1','h2','v'],['v'],['em'],['h1','v']]}];
const DICE=['Levanta la guardia, Orion','Eso te lo enseñé yo','Ahora, sin pensar'],GR=1.08;/* 2,05 m frente a 1,90: lámina A04, mismo alcance */
export class Duelo{constructor(g,e,P,I,as=0){this.g=g;this.I=I;this.as=as;this.pau=as?2.4:4.6;this.an=0;this.alma=0;this.orb=0;this.tre=5;this.oscu=0;this.ens={};
  const f=(o,mio)=>({o,mio,c:o.c,st:'libre',t:0,g:null,vx:0,z:0,lado:1,tem:100,tc:0,con:0,rec:0,inv:0,ug:9,esc:1});this.p=f(P,1);this.e=f(e,0);this.p.riv=this.e;this.e.riv=this.p;this.e.esp=1.2;this.e.dI=3.4;e.st='duelo';e.c.hoja.visible=true;P.st='duelo';P.c.apunta=null;P.c.pist.visible=false;P.c.hoja.visible=true;P.en=100;this.di(as);g.modo(true);if(as){/* se retoma el asalto donde se dejó, ya con el mecha puesto */e.hp=[900,600,300][as];this.arma(this.p,'orion');g.musica(as);}}
 arma(f,q){const c=f.c;c.mecha=c.mecha||this.g.mecha(c,q);c.mecha.monta(2);c.ocultaCuerpo();c.raiz.scale.setScalar(GR);}
 /* ---- transformación: sable en alto, las piezas llegan volando y encajan de una en una ---- */
 llama(f,q){f.quien=q;f.c.mecha=this.g.mecha(f.c,q);this.pasa(f,'llama');f.vx=0;f.z=0;f.o.dir=f.riv.o.x>=f.o.x?1:-1;f.c.pon('Sword_Attack',{f:.25,una:1,at:.02,v:.55,de:1});this.pau=4.4;this.g.banda('ORION, conmigo','Orion');this.g.son('mechaLlama',1,1);}
 transforma(f,dt){const g=this.g,o=f.o,c=f.c,col=g.C(.5,2.3,3.4),t=f.t,u=c.cur.U;f.vx=0;f.inv=1;if(u&&u.time>.36&&t<2.7)c.vel(0);
  const k=Math.max(0,Math.min(1,(t-.5)/1.9)),e=1+(GR-1)*Math.min(1,k*1.1);c.raiz.scale.setScalar(e);c.mecha.gasQ=t<2.6?.5:0;
  if(t<2.5){this.zoom=Math.max(this.zoom||0,.75);this.foco=f;/* columna de luz y aire que sube */for(let i=0;i<3;i++)if(Math.random()<dt*70)g.ch.add(2,o.x+g.rnd(-1.1,1.1),g.rnd(0,.6),g.rnd(-.8,.8),{vy:g.rnd(5,13),l:g.rnd(.3,.7),s:.03,st:g.rnd(1,3),c:[col.r,col.g,col.b]});if(!(f.ond>t)){f.ond=t+.6;g.onda(o.x,.1,g.C(col.r*.3,col.g*.3,col.b*.3),.2,5,.35);}}
  for(const p of c.mecha.monta(k)){const m=p.m.position,x=o.x+m.x*o.dir*e,y=m.y*e;g.chispazo(x,y,o.dir,4,col,6);g.luz(x,y,col,3,.1);g.son('pieza',.4,g.rnd(.85,1.25));g.temblor(.16);}
  if(k>=1&&!f.hecha){f.hecha=1;c.ocultaCuerpo();g.fogonazo(.75);g.onda(o.x,1.3,col,.5,22,.5);g.luz(o.x,1.5,col,40,.7);g.son('explodeBig',.8,1.3);g.son('boost',1,.7);g.peso(1.2,70);g.temblor(.8);g.lenta(.5);g.polvo(o.x,0,16,0,6);g.chispazo(o.x,1.4,1,20,col,15);g.chispazo(o.x,1.4,-1,20,col,15);c.pon('Sword_Idle',{f:.5});}
  if(t>3.4){f.quien=f.hecha=0;this.foco=null;this.pasa(f,'libre');}}
 di(i){this.g.banda(DICE[i],'Ada Ferrer'+(i?' · Asalto '+(i+1):''));}
 /* cada aviso enseña una regla, y solo las primeras veces */
 pista(k,txt){const n=this.ens[k]=(this.ens[k]||0)+1;if(n<=3)this.g.pista(txt);}
 pasa(f,st){f.st=st;f.t=0;}
 anda(f,vx){const c=f.c,v=Math.abs(vx);f.vx+=(vx-f.vx)*(1-Math.exp(-this.dt*11));if(v>.3)c.pon(v>3.6?'Jog_Fwd_Loop':'Walk_Loop',{f:.18,v:(v>3.6?v/3.6:v/1.5)*(vx*f.o.dir<0?-1:1),capa:'L'});else c.pon('Sword_Idle',{f:.22,capa:'L'});c.pon('Sword_Idle',{f:.2,capa:'U'});}
 ataca(f,k,w){const b=M[k];f.g={...b,w:w||b.w};f.k=k;f.hecho=0;f.av=0;f.sw=0;this.pasa(f,'ataque');f.c.pon(b.n,{f:.09,una:1,at:b.a,v:0,de:1});}
 paso1(f,x){if(f.tem<12)return;f.tem-=9;f.tc=.5;f.px=x;f.lado=f.mio?-f.lado:(Math.random()<.5?1:-1);if(!x)this.orb=Math.max(-.3,Math.min(.3,this.orb+f.lado*.3));/* la cámara gira con quien rodea */this.pasa(f,'paso');f.c.pon(x?(x*f.o.dir>0?'Jog_Fwd_Loop':'Walk_Loop'):'Jog_Fwd_Loop',{f:.05,v:x*f.o.dir<0?-3:1.9,de:1});this.g.son('dash',.5,f.mio?1.1:.85,this.g.pan(f.o.x));this.g.polvo(f.o.x,0,5,0,1.6);}
 guarda(f){this.pasa(f,'guardia');f.blo=0;f.vent=f.mio?(f.ug>.42?.21:.07):(f.desv?9:0);f.ug=0;f.c.pon('Sword_Block',{f:.05,una:1,at:.08,v:2.2,de:1});}
 medio(){const a=this.p,b=this.e;return[(a.o.x+b.o.x)/2,1.25*Math.max(a.esc,b.esc)];}
 /* ---- qué pasa cuando el filo llega ---- */
 resuelve(a,d){const g=this.g,m=a.g,dx=Math.abs(d.o.x-a.o.x),dir=a.o.dir,[x,y]=this.medio(),oro=g.C(3.2,2.4,.9),cian=g.C(.5,2.2,3);
  if(dx>m.al*a.esc+(d.esc-1)*.5||d.inv>0)return;
  if(d.st==='paso'&&(m.t==='v'||d.t<.12)&&m.t!=='c'){if(m.t==='v'){d.con=1;g.lenta(.3);g.onda(d.o.x,1,d.mio?cian:oro,.3,6,.35);if(d.mio){g.numero(d.o.x,2.1,'Esquiva','p');this.sube(34);this.avisoCon();}}return;}
  if(d.st==='ataque'&&!d.hecho&&m.t!=='c'&&d.g.t!=='c'&&d.g.w-d.t<.11){/* los dos a la vez */d.hecho=1;if(this.tre<=0){this.traba(x,y);return;}for(const f of[a,d]){this.pasa(f,'choque');f.vx=-f.o.dir*6;f.tem=Math.max(8,f.tem-14);f.tc=1;f.c.pon('Shield_OneShot',{f:.04,una:1,at:.2,v:.9,de:1});}this.chispa(x,y,1.2,g.C(3,2.8,2.4));g.numero(x,2.2,'Choque','f');return;}
  if(d.st==='guardia'){
   if(d.t<d.vent&&m.t!=='c'){/* desvío */this.pasa(a,'desviado');a.sec=null;a.vx=-dir*3.4;a.tem-=24;a.tc=1.2;a.c.pon('Idle_Shield_Break',{f:.04,una:1,at:.1,v:.72,de:1});d.con=1.05;d.blo=.12;if(d.mio)this.sube(34);d.c.pon('Shield_OneShot',{f:.03,una:1,at:.1,v:1.3,de:1});this.chispa(x,y,1.7,d.mio?cian:oro);g.lenta(.42);g.numero(x,2.25,'Desvío','p');this.zoom=.7;if(d.mio)this.avisoCon();else a.vx=-dir*2.4;return;}
   d.tem-=m.te*(d.mio||m.t==='v'?1:.55);d.tc=1.1;d.vx=dir*(m.fu?5:3);d.blo=.24;d.blq=(d.blq||0)+1;this.chispa(x,y,m.fu?.8:.5,g.C(2,2.2,2.4));
   if(d.tem<=0){d.tem=0;return this.rompe(d,a);}
   if(m.t==='v'){this.dano(a,d,m.d*.4,1);if(d.mio)this.pista('vert','El tajo vertical rompe la guardia. Esquívalo con '+g.tecla('salto'));}return;}
  this.dano(a,d,m.d*(a.mio?1:.82)*(d.st==='roto'?1.35:1));}
 chispa(x,y,k,c){const g=this.g;g.chispazo(x,y,1,10*k|0,c,9*k+3);g.chispazo(x,y,-1,10*k|0,c,9*k+3);g.onda(x,y,c,.12,7*k,.22);g.luz(x,y,c,15*k,.25);g.golpe(.065*k,.22*k);if(k>=1.2)for(let i=0;i<14;i++)/* fichas cortadas al chocar (Y60) */g.ch.add(3,x+g.rnd(-.5,.5),y+g.rnd(-.3,.7),g.rnd(-.8,.8),{vx:g.rnd(-4,4),vy:g.rnd(1,5),g:5,w:g.rnd(4,12),l:g.rnd(.8,1.6),s:g.rnd(.06,.11),c:[.95,.82,.58]});g.son('parry',Math.min(1,.55*k+.2),k>1?.85:1.1);g.peso(.45*k,170);}
 rompe(d,a){const g=this.g;this.pasa(d,'roto');d.sec=null;d.vx=a.o.dir*4;a.con=1.7;d.c.pon('Idle_Shield_Break',{f:.04,una:1,at:.08,v:.42,de:1});g.numero(d.o.x,2.2,'Guardia rota',d.mio?'g':'f');g.golpe(.12,.6);g.lenta(.5);g.son('guardiaRota',1,1);g.chispazo(d.o.x,1.3,a.o.dir,22,g.C(3,2.4,1.2),12);if(!d.mio)this.avisoCon();}
 dano(a,d,v,leve){const g=this.g,m=a.g,dir=a.o.dir,o=d.o;const contra=d.st==='ataque'&&!d.hecho&&m.t!=='c';/* golpear al que está atacando: +25 % y pausa más larga */v=Math.round(v*(.94+Math.random()*.12)*(contra?1.25:1));if(contra){g.numero(o.x,2.35,'A la contra',d.mio?'g':'p');g.son('parry',.7,1.7,g.pan(o.x));}this.sube(d.mio?8:12);if(d.st!=='roto'||m.t==='c')d.rec++;d.tc=1;d.sec=null;
  g.chispazo(o.x-dir*.15,1.25,dir,m.fu?16:9,d.mio?g.C(3,.5,.3):g.C(3.2,2.4,.9),m.fu?12:8);if(!d.mio)g.taj(o.x,1.25,dir,m.t==='c'?2.6:1.5,m.ang+.4,.12,g.C(3,2.6,1.6));
  if(d.mio){o.inv=0;g.hiere(v,dir);o.inv=0;if(o.hp<=0)return;o.st='duelo';}
  else{o.hp-=v;o.fc=[1.1,.75,.3];o.fl=1;g.numero(o.x,o.y+1.9,v,m.fu?'f':'');/* pausas de impacto: 5, 10 y 12 fotogramas; 3 más a la contra */g.golpe((m.t==='c'?.2:m.fu?.165:.085)+(contra?.05:0),m.t==='c'?.8:m.fu?.45:.25);g.son('hit',1,m.fu?.8:1,g.pan(o.x));g.peso(m.fu?1:.6,95);if(m.t==='c'){g.lenta(.65);this.zoom=1;}
   const tope=[600,300,0][this.as];if(o.hp<=tope){o.hp=tope;return this.finAsalto(dir);}}
  if(leve){d.blo=.3;return;}const lejos=d.rec>=3||m.t==='c'||m.k==='h3';this.pasa(d,'tocado');d.dur=lejos?.75:m.fu?.55:.38;d.vx=dir*(m.t==='c'?-3:lejos?8:3);if(lejos)d.inv=1;d.c.pon(m.fu?'Hit_Head':'Hit_Chest',{f:.04,una:1,v:m.fu?.7:.9,de:1});}
 finAsalto(dir){const g=this.g,e=this.e;if(this.as===2){g.anuncia('Victoria');this.as=3;g.lenta(1.8);this.zoom=1.3;g.banda('Ya no me necesitas','Ada Ferrer');g.modo(false);this.fin=1;e.o.ia=null;this.p.o.st='libre';this.p.o.t=9;g.muere(e.o,dir);return;}
  this.as++;this.pau=3;for(const f of[this.p,e]){f.tem=100;f.con=0;f.rec=0;}this.pasa(e,'tocado');e.dur=.7;e.vx=dir*7;e.inv=3;e.esp=.8;e.c.pon('Hit_Knockback',{f:.05,una:1,v:.8,de:1});this.hab=0;const P=this.p.o;g.anuncia(P.hp>=100?'Perfecto':'Asalto para Orion');P.hp=100;/* cada asalto empieza con la barra llena */g.lenta(.8);for(let i=0;i<20;i++)g.ch.add(0,P.x+g.rnd(-.9,.9),g.rnd(0,1.6),.3,{vy:g.rnd(.8,2.4),l:g.rnd(.5,1),s:.06,c:[.5,3,1.6]});g.musica(this.as);this.pend=1;this.pau=5;}
 /* ---- Orion: lo que pide el jugador ---- */
 manda(f){const I=this.I,g=this.g,ti=I.tiro&&!this.ti;this.ti=I.tiro;const gu=g.guardia(),ng=gu&&!this.gu;this.gu=gu;f.ug+=this.dt;const lib=f.st==='libre',tras=f.st==='ataque'&&f.hecho&&f.t>f.g.w+.1;
  if(ng&&(lib||tras||f.st==='paso'&&f.t>.3||f.st==='tocado'&&f.t>f.dur-.08)){this.guarda(f);return;}
  if(f.st==='guardia'&&f.blo<=0&&!gu&&f.t>.14)this.pasa(f,'libre');
  if(I.salto>0&&(lib||tras||f.st==='guardia'&&f.blo<=0)){I.salto=0;this.paso1(f,Math.abs(I.x)>.3?Math.sign(I.x):0);return;}
  if(this.pau>0){I.sable=0;}
  else{const pue=f.st==='libre'||f.st==='guardia'&&f.blo<=0||f.st==='paso'&&f.t>.26;if((I.sable>0||ti)&&f.con>0&&(pue||f.st==='guardia')){I.sable=0;f.con=0;f.reps=0;if(ti&&this.alma>=100){this.filo(f);return;}this.ataca(f,'co');g.son('boost',.6,1.3);return;}
   if(ti&&(pue||tras)){f.reps=0;this.ataca(f,'v');return;}
   if(I.sable>0&&(pue||tras)){I.sable=0;const n=tras?({h1:'h2',h2:'h3'})[f.k]:'h1';if(n){f.reps=(f.reps||0)+1;this.ataca(f,n);}}}
  if(f.st==='libre'){const d=Math.abs(this.e.o.x-f.o.x);this.anda(f,I.x*(I.x*f.o.dir>0?(d>4.5?4.6:2.9):2.5));}}
 /* ---- Ada ---- */
 piensa(f){const P=this.p,d=Math.abs(P.o.x-f.o.x),R=RITMO[this.as],dir=f.o.dir,az=Math.random,A=this.g.A;f.esp-=this.dt;
  if(P.st==='ataque'&&P.g!==f.vio&&d<3.1&&(f.st==='libre'||f.st==='guardia')&&P.g.t!=='c'){f.vio=P.g;if(P.g.t==='h'&&f.st==='libre'&&this.tre<=0&&this.pau<=0&&P.k!=='h3'&&az()<.3){/* cruza el acero */this.ataca(f,'h1',P.g.w-P.t+.05);}else if(P.g.t==='h'){const lee=P.reps>2;/* te repites y te lee */if(f.st==='guardia'&&lee&&az()<.5){f.desv=1;f.vent=9;}if(f.st==='libre'&&az()<(lee?.97:R.gu+(P.k==='h1'?0:.15))){f.desv=az()<(lee?.85:R.de);this.guarda(f);f.dg=f.desv?.4:.55+az()*.4;}}else if(az()<R.pa){this.paso1(f,az()<.5?0:-dir);}}
  if(f.st==='guardia'){f.dg-=this.dt;if(f.con>0&&f.blo<=0){f.desv=0;this.pasa(f,'libre');return;}if(f.blo<=0&&f.dg<0){f.desv=0;this.pasa(f,'libre');/* tras parar, a veces responde */if(d<2.6&&this.pau<=0&&az()<.45){f.sec=['h1'];}}return;}
  if(f.st==='ataque'&&f.hecho&&f.sec&&f.sec.length&&f.t>f.g.w+.14){const k=f.sec.shift();this.ataca(f,k,k==='v'?R.v*.85:k==='h3'?.52:R.s);return;}
  if(f.st!=='libre')return;let vx=0;const pared=dir>0?f.o.x-A.a<2.2:A.b-f.o.x<2.2;
  if(this.pau>0){vx=d<4.6&&!pared?-dir*1.6:0;f.sec=null;}
  else if(P.st==='roto'||f.con>0&&d<3){if(f.con>0&&d<3.2){f.con=0;this.ataca(f,'h3',.42);return;}}
  else if(f.sec&&f.sec.length){const k=f.sec[0],al=k==='em'?4.6:1.95*f.esc;if(d<al){f.sec.shift();this.ataca(f,k,k==='v'?R.v:k==='em'?.8:R.h);return;}vx=dir*(d>3.5?3:2.5);f.pac=(f.pac||0)+this.dt;if(f.pac>2.5){f.sec=null;f.esp=.4;f.pac=0;}}
  else if(f.esp<0){f.pac=0;let L=R.L;if(P.st==='guardia'&&P.t>.6)L=[['v'],...L];f.sec=[...L[az()*L.length|0]];f.esp=R.es[0]+az()*(R.es[1]-R.es[0]);f.dI=2.8+az()*1.1;}
  else{if(d>f.dI+.35)vx=dir*1.9;else if(d<f.dI-.45&&!pared)vx=-dir*1.7;if(d<1.5&&az()<this.dt*1.2)this.paso1(f,pared?dir:-dir);if(f.st!=='libre')return;}
  this.anda(f,vx);}
 /* ---- los dos ---- */
 mueve(f){const g=this.g,o=f.o,c=f.c,r=f.riv,dt=this.dt;f.t+=dt;f.con=Math.max(0,f.con-dt);if(f.st!=='ataque')f.reps=Math.max(0,(f.reps||0)-dt*.3);f.inv=Math.max(0,f.inv-dt);f.tc-=dt;if(f.tc<0&&f.st!=='guardia')f.tem=Math.min(100,f.tem+dt*24);
  if(f.st==='libre'||f.st==='guardia'){o.dir=r.o.x>=o.x?1:-1;if(f.st==='libre')f.rec=0;}
  if(f.st==='llama'){this.transforma(f,dt);return;}if(f.st==='super'){this.corta(f);return;}if(f.st==='preso'||f.st==='traba'){f.vx=0;return;}if(r.st==='llama'){/* quien no se transforma, espera */f.sec=null;if(f.st==='libre'){this.anda(f,0);o.x+=f.vx*dt;return;}}else if(f.mio)this.manda(f);else this.piensa(f);
  const d=Math.abs(r.o.x-o.x);
  if(f.st==='ataque'){const m=f.g,q=m.w-m.sn;/* cargado y quieto; el golpe sale en las últimas centésimas */
   if(f.t<q){c.vel(m.q?(f.t<q*.6?(m.q-m.a)/(q*.6):.04):f.k==='h3'?.2:.05);f.vx*=Math.exp(-dt*9);
    if(!f.mio&&!f.av&&f.t>q*.25){f.av=1;this.avisa(f,m);}}
   else if(!f.hecho){const p=m.q||(m.a+(f.k==='h3'?q*.2:q*.05));c.vel((m.p-p)/m.sn);if(!f.sw&&f.t>m.w-.09){f.sw=1;g.son('saber',m.fu?.9:.7,m.fu?.8:1.1,g.pan(o.x));g.taj(o.x+o.dir*.45,1.12*f.esc,o.dir,(m.fu?2.2:1.85)*f.esc,m.ang,m.inc,f.mio?g.C(.2,1.25,1.8):m.t==='v'?g.C(2,.5,.25):g.C(1.7,1.3,.6));}
    f.vx=m.cruza?o.dir*m.l:d>1.25*(f.esc+r.esc)/2?o.dir*m.l:0;if(f.t>=m.w){f.hecho=1;c.vel(1);this.resuelve(f,r);if(this.fin)return;if(m.t==='v'&&f.st==='ataque'&&d<4){g.polvo(o.x+o.dir*1.3,0,5,o.dir,2);}}}
   else{f.vx*=Math.exp(-dt*(m.cruza&&f.t<m.w+.12?2:10));if(f.t>m.w+(m.f-m.p)){this.pasa(f,'libre');if(m.cruza)o.dir=r.o.x>=o.x?1:-1;}}}
  else if(f.st==='paso'){const k=Math.min(1,f.t/.42);if(f.px)f.vx=f.px*(f.t<.2?8.5:2.5);else{f.vx*=.8;f.z=Math.sin(k*Math.PI)*.95*f.lado;c.gz=-Math.cos(k*Math.PI)*.9*f.lado*o.dir;}if(Math.random()<dt*60)g.ch.add(0,o.x,g.rnd(.2,1.5),f.z,{l:.2,s:.22,c:f.mio?[.1,.6,.9]:[.8,.6,.25]});if(k>=1){f.z=0;c.gz=0;this.pasa(f,'libre');}}
  else if(f.st==='guardia'){f.blo-=dt;f.vx*=Math.exp(-dt*9);const u=c.cur.U;if(u&&u.n==='Sword_Block'&&u.time>.38)c.vel(0);if(u&&u.n==='Shield_OneShot'&&f.blo<=0)c.pon('Sword_Block',{f:.12,una:1,at:.3,v:0,de:1});}
  else if(f.st==='tocado'){f.vx*=Math.exp(-dt*5);if(f.t>f.dur)this.pasa(f,'libre');}
  else if(f.st==='desviado'){f.vx*=Math.exp(-dt*5);if(f.t>(f.mio?.72:1.1))this.pasa(f,'libre');}
  else if(f.st==='choque'){f.vx*=Math.exp(-dt*6);if(f.t>.42)this.pasa(f,'libre');}
  else if(f.st==='roto'){f.vx*=Math.exp(-dt*5);if(f.t>1.7){f.tem=60;this.pasa(f,'libre');}}
  if(f.st!=='paso'){f.z*=Math.exp(-dt*12);c.gz=0;}
  o.x+=f.vx*dt;const A=g.A;o.x=g.cl(o.x,A.a+.6,A.b-.6);}
 avisa(f,m){const g=this.g,o=f.o;f.c.raiz.updateMatrixWorld(true);const B=f.c.B,v=m.t==='v',c=v?[5,.7,.35]:[4,3.2,1.5];/* destello alto o ancho: se entiende sin mirar el color */for(let i=0;i<9;i++){const s=i%2?1:-1,k=g.rnd(1,5);g.ch.add(2,B.x,B.y,.3,{vx:v?0:s*k,vy:v?s*k:0,l:.28,s:.045,st:3,c});}g.ch.add(0,B.x,B.y,.3,{l:.25,s:.7,gs:-1,c});g.son('spot',.6,v?.55:1.2,g.pan(o.x));if(v)this.pista('v','Tajo vertical: esquiva con '+g.tecla('salto'));else this.pista('h','Tajo horizontal: '+g.tecla('rueda')+' justo al recibirlo');}
 paso(dt){this.dt=dt;const p=this.p,e=this.e,g=this.g;if(this.hab>0&&(this.hab-=dt)<=0)this.di(this.as);const pa=this.pau;this.pau-=dt;this.tre-=dt;if(pa>1.5&&this.pau<=1.5)g.anuncia('Asalto '+(this.as+1));if(pa>.2&&this.pau<=.2){g.anuncia('¡En guardia!');g.son('charged',.7,1.4);}if(pa>0&&!this.as&&this.pau>1.5)this.foco=this.pau>3.1?e:p;else if(p.st!=='llama'&&p.st!=='super')this.foco=null;if(e.st==='traba')this.pulso(dt);if(this.pend&&this.pau<4&&e.st!=='tocado'){this.pend=0;if(this.as===1)this.llama(p,'orion');else{this.di(2);this.pau=2.6;}}for(const f of[p,e])if(f.c.mecha?.pisa){f.c.mecha.pisa=0;g.son('mechaPaso',.55,1,g.pan(f.o.x));}for(const f of[p,e])if(f.c.mecha&&f.st!=='llama')f.c.mecha.gasQ=f.st==='paso'||f.st==='ataque'&&(f.g.cruza||f.k==='em')&&f.t<f.g.w+.2?1:0;this.mueve(p);if(this.fin||p.o.hp<=0)return;this.mueve(e);if(this.fin||p.o.hp<=0)return;
  /* no se atraviesan, salvo en el contraataque */const cr=[p,e].some(f=>f.st==='ataque'&&f.g.cruza),d=e.o.x-p.o.x,mn=.95*(p.esc+e.esc)/2;if(!cr&&Math.abs(d)<mn&&Math.abs(p.z-e.z)<.5){const s=(d>=0?1:-1)*(mn-Math.abs(d))/2;p.o.x-=s;e.o.x+=s;}
  if(e.c.gesto)e.c.gesto(this.cara(e));
  p.o.en=p.tem;p.o.vx=p.vx;e.o.vx=e.vx;for(const f of[p,e]){const o=f.o,c=f.c;o.fl=Math.max(0,o.fl-dt*(f.mio?5:9));if(f.mio)c.destello([5,.3,.25],o.fl>.5?1:0);else if(o.fc)c.destello(o.fc,o.fl>.25?.35:o.fl*1.4);c.dir=o.dir;c.raiz.position.set(o.x,0,f.z);c.paso(dt);o.est.paso(dt,c.A,c.B,f.st==='ataque'&&f.t>f.g.w-f.g.sn&&f.t<f.g.w+.12);}
  if(p.con>0&&Math.random()<dt*40)g.ch.add(0,p.c.B.x,p.c.B.y,p.c.B.z,{l:.25,s:.16,c:[.6,2.6,3.4]});}
 /* encuadre de lucha: bajo y cerca, los dos dentro */
 vista(dr){this.zoom=Math.max(0,(this.zoom||0)-dr*1.1);this.orb*=Math.exp(-dr*.35);const a=this.p.o.x,b=this.e.o.x,d=Math.abs(a-b),q=Math.min(1,this.zoom*1.6),F=this.foco;if(F)return{x:F.o.x+F.o.dir*.35,y:1.35*F.esc,z:F.st==='llama'?7.2:5,an:-.22*F.o.dir+Math.sin(this.g.t*.6)*.05};
  const tr=this.p.st==='traba',z=tr?5:Math.max(6.7,Math.min(14,5.1+d*1.2))*(1-q*.22);return{x:(a+b)/2,y:Math.max(1.35,z*.17),z,an:tr?.24*Math.sin(this.g.t*.9):this.orb+Math.sin(this.g.t*.23)*.06+q*.16*(a<b?1:-1)};}
 /* expresión de Ada según lo que le pasa */
 cara(e){const p=this.p,s=e.st;if(p.o.hp<=0)return 9;if(s==='tocado'||s==='preso')return 5;if(s==='desviado')return 4;if(s==='roto')return 8;if(s==='traba'||s==='choque')return 7;if(s==='ataque')return e.g.fu||e.k==='v'?3:7;if(this.pau>0)return this.as?6:this.pau>3?1:11;if(s==='guardia')return 6;if(p.st==='desviado'||p.st==='roto'||p.st==='tocado')return 2;return this.as===2?10:this.as?6:0;}
 sube(n){this.alma=Math.min(100,this.alma+n);}
 avisoCon(){const g=this.g;if(this.alma>=100)g.pista('Ahora: '+g.tecla('tiro')+', el Filo de Orion');else this.pista('tras','Ahora: contraataca con '+g.tecla('sable'));}
 /* ---- sables trabados: gana quien empuja más ---- */
 traba(x,y){const g=this.g;this.fue=0;this.tT=0;this.ult=1;this.tre=11;this.I.sable=0;for(const f of[this.p,this.e]){f.sec=null;this.pasa(f,'traba');f.z=0;f.c.gz=0;f.o.dir=f.riv.o.x>=f.o.x?1:-1;f.c.pon('Sword_Block',{f:.06,una:1,at:.3,v:0,de:1});}this.chispa(x,y,1.4,g.C(3,2.6,1.8));g.anuncia('Sables trabados');g.pista('Pulsa '+g.tecla('sable')+' rápido para empujar');}
 pulso(dt){const g=this.g,p=this.p,e=this.e,dir=p.o.dir;this.tT+=dt;this.ult+=dt;if(this.I.sable>0){this.I.sable=0;if(this.ult>.085){this.ult=0;this.fue+=.13;p.empuje=1;}}this.fue-=dt*(.34+.1*this.as);p.empuje=(p.empuje||0)*Math.exp(-dt*12);
  const x=(p.o.x+e.o.x)/2+dir*this.fue*dt*1.3,s=.62+Math.sin(this.tT*38)*.012-p.empuje*.05;p.o.x=g.cl(x-dir*s,g.A.a+.6,g.A.b-.6);e.o.x=p.o.x+dir*s*2;const [mx,my]=this.medio();if(Math.random()<dt*45)g.chispazo(mx,my+.1,Math.random()<.5?1:-1,2,g.C(3.2,2.2,.8),7);if(!(this.cru>0)){this.cru=.16;g.son('parry',.3,g.rnd(.7,1.2));g.luz(mx,my,g.C(2,1.8,1.4),6,.12);}this.cru-=dt;
  if(Math.abs(this.fue)<1&&this.tT<2.6)return;const gana=this.fue>0?p:e,cae=gana.riv;this.fue=0;this.pasa(gana,'libre');this.pasa(cae,'desviado');cae.vx=gana.o.dir*7;cae.tem=Math.max(10,cae.tem-20);cae.c.pon('Idle_Shield_Break',{f:.04,una:1,at:.1,v:.72,de:1});gana.con=1.05;this.chispa(mx,my,1.7,gana.mio?g.C(.5,2.2,3):g.C(3.2,2.4,.9));g.lenta(.35);this.zoom=.6;if(gana.mio){this.sube(25);this.avisoCon();}}
 /* ---- Filo de Orion: con la barra llena, el contraataque se convierte en cuatro cortes ---- */
 filo(f){const g=this.g,r=f.riv;this.alma=0;this.nC=0;this.pasa(f,'super');this.pasa(r,'preso');r.sec=null;r.c.pon('Idle_Shield_Break',{f:.08,una:1,at:.3,v:.12,de:1});f.o.dir=r.o.x>=f.o.x?1:-1;f.c.pon('Sword_Regular_C',{f:.12,una:1,at:.1,v:.16,de:1});this.foco=f;g.banda('Filo de Orion','Orion');g.son('filo',1,1);g.onda(f.o.x,1.2,g.C(.4,2,3),.2,7,.5);}
 corta(f){const g=this.g,r=f.riv,o=f.o,c=f.c,cian=g.C(.4,1.9,2.9),T=[.85,1.05,1.25,1.7];f.inv=1;f.vx=0;this.oscu=f.t<1.7?Math.min(.5,f.t*1.2):Math.max(0,this.oscu-this.dt*2);
  if(f.t<.85&&Math.random()<this.dt*70)g.ch.add(2,o.x+g.rnd(-.9,.9),g.rnd(0,.6),g.rnd(-.6,.6),{vy:g.rnd(4,10),l:g.rnd(.25,.6),s:.025,st:g.rnd(1,3),c:[.4,2,3]});
  if(this.nC<4&&f.t>=T[this.nC]){const n=this.nC++,x0=o.x,d=o.x<=r.o.x?1:-1;this.foco=null;this.zoom=.7;o.dir=d;o.x=g.cl(r.o.x+d*(n===3?2.3:1.7),g.A.a+.6,g.A.b-.6);c.yaw=d>0?Math.PI/2:-Math.PI/2;c.pon('Sword_Dash',{f:.02,una:1,at:.24,v:n===3?.55:1.2,de:1});g.taj(r.o.x,1.2,d,n===3?2.9:2,[.5,-.6,1.2,.05][n],.15,g.C(.6,2.4,3.4));g.son('saber',1,1+n*.12);g.son('dash',.5,1.3);for(let i=0;i<10;i++)g.ch.add(0,x0+(o.x-x0)*i/10,1.1,f.z,{l:.25,s:.26,c:[.1,.8,1.3]});
   if(n<3){const tope=[600,300,0][this.as];r.o.hp=Math.max(tope+1,r.o.hp-14);r.o.fc=[1.1,.75,.3];r.o.fl=.4;g.numero(r.o.x,1.8+n*.2,14,'');g.chispazo(r.o.x,1.25,d,12,cian,10);g.golpe(.06,.3);g.son('hit',.9,1.1+n*.1);}
   else{g.onda(r.o.x,1.2,cian,.2,14,.45);f.g={d:78,t:'c',fu:1,ang:.05};this.pasa(r,'roto');this.dano(f,r,78);if(this.fin){this.oscu=0;return;}}}
  if(f.t>2.35){this.oscu=0;f.o.dir=r.o.x>=o.x?1:-1;this.pasa(f,'libre');}}}
