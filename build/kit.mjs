import {MeshoptSimplifier as S} from 'meshoptimizer';import fs from 'fs';
/* Kit de cinco edificios de Iván: dos niveles de detalle. Salida: por malla [nVértices, nÍndices], posiciones Int16 (metro=30000) y papel (0 cuerpo, 1 luz, 2 cristal), índices Uint16 */
const d=fs.readFileSync(process.argv[2]),n=d.readUInt32LE(12),j=JSON.parse(d.slice(20,20+n)),bin=d.slice(28+n);await S.ready;
const get=a=>{const A=j.accessors[a],v=j.bufferViews[A.bufferView],o=(v.byteOffset||0)+(A.byteOffset||0),c={SCALAR:1,VEC2:2,VEC3:3}[A.type],K={5126:Float32Array,5125:Uint32Array,5123:Uint16Array}[A.componentType];return new K(bin.buffer.slice(bin.byteOffset+o,bin.byteOffset+o+A.count*c*K.BYTES_PER_ELEMENT));};
const PAPEL=[0,1,2,1,1],partes=[];
for(const[ob,er]of[[.34,.006],[.03,.2]])for(let e=0;e<5;e++){const V=[],I=[];let ms='';for(let m=0;m<5;m++){const p=j.meshes[e*5+m].primitives[0],pos=get(p.attributes.POSITION),ix=get(p.indices),map=new Map(),q=[],re=new Uint32Array(pos.length/3);
  if(ob<.1&&m>2)continue;/* antenas y pilotos: no se ven de lejos */
  for(let i=0;i<re.length;i++){const k=[0,1,2].map(c=>Math.round(pos[i*3+c]*3000)).join();if(!map.has(k)){map.set(k,q.length/3);q.push(pos[i*3],pos[i*3+1],pos[i*3+2]);}re[i]=map.get(k);}
  const w=new Float32Array(q),ii=Uint32Array.from(ix,i=>re[i]),r=S.simplify(ii,w,3,Math.max(60,Math.floor(ii.length*ob/3)*3),er,['Prune'])[0],mm=new Map();ms+=r.length/3+' ';for(const i of r){if(!mm.has(i)){mm.set(i,V.length/4);V.push(Math.round(w[i*3]*30000),Math.round(w[i*3+1]*30000),Math.round(w[i*3+2]*30000),PAPEL[m]);}I.push(mm.get(i));}}
 if(V.length/4>65535)throw 1;console.log(ob,e,ms,'tri',I.length/3);if(I.length%2)I.push(I.at(-1));partes.push(Buffer.from(Uint32Array.of(V.length/4,I.length).buffer),Buffer.from(Int16Array.from(V).buffer),Buffer.from(Uint16Array.from(I).buffer));}
fs.writeFileSync('../sala/a/kit.bin',Buffer.concat(partes));
