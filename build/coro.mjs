import {MeshoptSimplifier as S} from 'meshoptimizer';import fs from 'fs';
/* armadura 3D de las gemelas aligerada para verla de lejos: sin manos (van aparte). Salida: json [hueso,papel,nVert,nInd,oPos,oInd] + bin */
await S.ready;const J=JSON.parse(fs.readFileSync('../sala/a/gemela.json')),b=fs.readFileSync('../sala/a/gemela.bin'),ab=b.buffer.slice(b.byteOffset,b.byteOffset+b.length),out=[],L=[];let o=0,t=0;
for(const[h,m,n,k,p,no,ix]of J){if(/hand/.test(h))continue;const q=new Int16Array(ab,p,n*3),I=new Uint16Array(ab,ix,k),map=new Map(),v=[],re=[];for(let i=0;i<n;i++){const key=[0,1,2].map(c=>Math.round(q[i*3+c]/24)).join();if(!map.has(key)){map.set(key,v.length/3);v.push(q[i*3]/16000,q[i*3+1]/16000,q[i*3+2]/16000);}re.push(map.get(key));}
 const w=new Float32Array(v),r=S.simplify(Uint32Array.from(I,i=>re[i]),w,3,Math.min(k,Math.max(24,Math.floor(k*.26/3)*3)),.05,['Prune'])[0],mm=new Map(),V=[],X=[];for(const i of r){if(!mm.has(i)){mm.set(i,V.length/3);V.push(...[0,1,2].map(c=>Math.round(w[i*3+c]*16000)));}X.push(mm.get(i));}t+=X.length/3;
 const a=Buffer.from(Int16Array.from(V).buffer),c=Buffer.from(Uint16Array.from(X).buffer),op=o;L.push(a);o+=a.length;const oi=o;L.push(c);o+=c.length;out.push([h,m,V.length/3,X.length,op,oi]);}
fs.writeFileSync('../sala/a/coro.bin',Buffer.concat(L));fs.writeFileSync('../sala/a/coro.json',JSON.stringify(out));console.log('tri',t,'bytes',o);
