/* Naves de ORION para Brasa: cazas Cuña, Tenaza y Ancla (V178, de Iván). Cada una entera y partida de verdad por el plano del sable */
import * as T from 'three';import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';import {mergeBufferGeometries as une} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import CU from './a/cuna.glb';import TE from './a/tenaza.glb';import AN from './a/ancla.glb';import CO from './a/coro.webp';
export const NAV={};
/* corta una geometría sin índice por y=0 y devuelve el lado s; conserva los grupos de material */
export function parte(g,s){const N=Object.keys(g.attributes),A=N.map(n=>g.attributes[n]),O=N.map(()=>[]),out=new T.BufferGeometry(),P=g.attributes.position;let n=0;
 for(const gr of g.groups){const n0=n;for(let i=gr.start;i<gr.start+gr.count;i+=3){let pol=[0,1,2].map(k=>({y:P.getY(i+k)*s,v:A.map(a=>Array.from(a.array.subarray((i+k)*a.itemSize,(i+k+1)*a.itemSize)))}));const r=[];
   for(let k=0;k<3;k++){const a=pol[k],b=pol[(k+1)%3];if(a.y>=0)r.push(a);if(a.y>=0!==b.y>=0){const t=a.y/(a.y-b.y);r.push({v:a.v.map((q,j)=>q.map((x,m)=>x+(b.v[j][m]-x)*t))});}}
   for(let k=1;k<r.length-1;k++)for(const p of[r[0],r[k],r[k+1]]){p.v.forEach((q,j)=>O[j].push(...q));n++;}}out.addGroup(n0,n-n0,gr.materialIndex);}
 N.forEach((k,j)=>out.setAttribute(k,new T.BufferAttribute(new Float32Array(O[j]),A[j].itemSize)));return out;}
const limpia=(g,c)=>{g=g.index?g.toNonIndexed():g;const o=new T.BufferGeometry(),n=g.attributes.position.count;for(const k of['position','normal','uv'])o.setAttribute(k,g.attributes[k]);const a=new Float32Array(n*3);for(let i=0;i<n;i++)a.set(c,i*3);o.setAttribute('color',new T.BufferAttribute(a,3));return o;};
const LUC=new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}),MAG=[5.5,1.6,.35],AMB=[4.4,1.7,.35];
const junta=(cas,luz,m,entera)=>{const c=une(cas),l=une(luz),g=une([c,l]);g.clearGroups();g.addGroup(0,c.attributes.position.count,0);g.addGroup(c.attributes.position.count,l.attributes.position.count,1);return{g,m:[m,LUC],mit:entera?0:[parte(g,1),parte(g,-1)]};};
async function caza(b,esc,al){const o=(await new GLTFLoader().parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),'')).scene,cas=[],luz=[];let mat;o.traverse(q=>{if(!q.isMesh)return;const m=q.material;if(m.map){mat=m;cas.push(limpia(q.geometry,[1,1,1]));}else if(m.emissive.b>.5)/* el cian es del jugador: en el Coro, magenta */luz.push(limpia(q.geometry,MAG));else if(m.emissive.r>.5)luz.push(limpia(q.geometry,AMB));else luz.push(limpia(q.geometry,[.05,.02,.06]));});
 mat.vertexColors=true;mat.side=T.DoubleSide;mat.color.setRGB(.5,.075,.06);mat.envMapIntensity=1.1;const M=new T.Matrix4().makeRotationX(al).multiply(new T.Matrix4().makeRotationY(-Math.PI/2)).scale(new T.Vector3(esc,esc,esc));for(const g of[...cas,...luz])g.applyMatrix4(M);return junta(cas,luz,mat);}
/* fragata del Coro: las mismas piezas de la 06B, a tamaño real, para verla desde arriba */
function fragata(mat){const cas=[],luz=[],SX=.42,SY=.42,SZ=.42,H=1.55,/* H: medio cuadro de la textura en metros; sus juntas caen en u=.25+n/2 y v=n/2, y v=0 es arriba */
  pon=(g,x,y,z,c,l,H=1.55)=>{g=g.index?g.toNonIndexed():g;g.translate(x,y,z);g.computeVertexNormals();const p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,.25+(24-p.getZ(i))*SZ/H/2,.5*(H>2?.5:1)-p.getY(i)*SY/H/2);(l?luz:cas).push(limpia(g,c));},
  B=(w,h,d,x,y,z,c,l,H=1.55)=>{const g=new T.BoxGeometry(w,h,d).toNonIndexed(),u=g.attributes.uv,W=w*SX,A=h*SY,L=d*SZ,cara=[[L,A],[L,A],[W,L],[W,L],[W,A],[W,A]],n=v=>v/H<.7?0:Math.round(v/H)/2;g.translate(x,y,z);
   for(let i=0;i<36;i++){const[a,b]=cara[i/6|0],nu=n(a),nv=n(b);/* pieza grande: módulos enteros; pequeña: un trozo de plancha a su escala */u.setXY(i,nu?.25+u.getX(i)*nu:.315+u.getX(i)*a/H/2,nv?(1-u.getY(i))*nv:.555+(1-u.getY(i))*b/H/2);}(l?luz:cas).push(limpia(g,c));};
 const Q=[.62,.56,.8],D=[.95,.88,1.15],F=[.5,.45,.66],A=[.8,.7,.98],V=[3,2.2,1.3];
 B(12.4,6.2,52,0,0,0,Q,0,3.1);B(8.4,3.2,32,0,4.2,4,D);B(4.6,5.4,7.2,0,8.2,-4,D);B(4.7,.7,5,0,9.4,-3.4,V,1);B(4.7,.5,5,0,7.2,-3.4,V,1);B(32,1.2,15,0,0,-6,A);B(16.6,8.2,8.8,0,0,-27.5,A,0,3.9);
 {const n=new T.ConeGeometry(7.6,20,4);n.rotateY(Math.PI/4);n.rotateX(Math.PI/2);n.scale(1.02,.64,1);pon(n,0,0,34,Q,0,3.1);}B(1.4,1.5,16,0,-.3,37,D,0,.75);
 for(const s of[-1,1]){B(.35,.45,42,s*6.35,1.5,2,MAG,1);B(.45,.34,13,s*14.6,.65,-6,MAG,1);B(2.4,7.4,11,s*15.6,2.8,-10,F,0,3.7);B(1.2,3.4,12,s*6.15,-.5,-8,D);pon(new T.CylinderGeometry(.12,.2,5.5,6),s*1.4,13.4,-4.5,D);pon(new T.SphereGeometry(.38,8,6),s*1.4,16.2,-4.5,[6,.5,.6],1);for(let i=0;i<14;i++)B(.2,.22,i%3?.95:1.9,s*6.3,i%3?-1.4:-1.9,-21+i*3.1,V,1);
  for(const[x,y,z]of[[8.2,1,-10],[3.8,-3.5,-18],[3.2,6,12]]){B(3.6,1.5,3.6,s*x,y,z,A,0,.75);B(2.5,1.5,2.7,s*x,y+Math.sign(y)*1.4,z,D,0,1.1);const c=new T.CylinderGeometry(.24,.28,3.6,8);c.rotateX(Math.PI/2);pon(c,s*x,y+Math.sign(y)*1.5,z+2.6,F);}}
 for(const x of[-5.2,0,5.2]){const c=new T.CylinderGeometry(2.3,2.8,4.6,16);c.rotateX(Math.PI/2);pon(c,x,0,-31.8,F);const l=new T.CylinderGeometry(2.1,2.1,.3,16);l.rotateX(Math.PI/2);pon(l,x,0,-34.2,MAG,1);}
 const M=new T.Matrix4().makeRotationY(-Math.PI/2).multiply(new T.Matrix4().makeScale(SX,SY,SZ));for(const g of[...cas,...luz])g.applyMatrix4(M);return junta(cas,luz,mat,1);}
export async function cargaNaves(){const t=new T.Texture(await createImageBitmap(new Blob([CO])));t.encoding=T.sRGBEncoding;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;t.needsUpdate=true;NAV.fragata=fragata(new T.MeshStandardMaterial({map:t,vertexColors:true,metalness:.5,roughness:.5,side:T.DoubleSide,envMapIntensity:1.4}));
 NAV.dron=await caza(CU,.6,.62);NAV.lanza=await caza(TE,.8,.5);NAV.canonera=await caza(AN,1.08,.62);}
