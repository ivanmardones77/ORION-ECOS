import * as T from 'three';import {FBXLoader} from 'three/examples/jsm/loaders/FBXLoader.js';import {GLTFExporter} from 'three/examples/jsm/exporters/GLTFExporter.js';
const K1=['Idle_Loop','Sprint_Loop','Jog_Fwd_Loop','Jump_Start','Jump_Loop','Jump_Land','Roll','Pistol_Aim_Neutral','Pistol_Aim_Up','Pistol_Aim_Down','Pistol_Shoot','Hit_Chest','Hit_Head','Death01','Sword_Idle'];
const K2=['Sword_Regular_A','Sword_Regular_A_Rec','Sword_Regular_B','Sword_Regular_B_Rec','Sword_Regular_C','Sword_Heavy_Combo','Sword_Dash','Zombie_Idle_Loop','Zombie_Walk_Fwd_Loop','Zombie_Scratch','Hit_Knockback','NinjaJump_Start','NinjaJump_Idle_Loop','Slide_Start'];
window.go=async()=>{const L=new FBXLoader(),a=await L.loadAsync('UAL1_Standard.fbx'),b=await L.loadAsync('UAL2_Standard.fbx'),info={},clips=[];
 for(const [m,K] of[[a,K1],[b,K2]])for(const n of K){const c=m.animations.find(x=>x.name.replace(/^.*\|/,'')===n);if(!c)throw n;c.name=n;
  /* hueso raíz: el desplazamiento lo decide el juego */
  c.tracks=c.tracks.filter(t=>!t.name.endsWith('.scale')&&!t.name.startsWith('Armature')&&!/leaf/.test(t.name)&&(t.name.endsWith('.quaternion')||/^(root|pelvis)\.position/.test(t.name)));
  const o={};for(const t of c.tracks)if(t.name.endsWith('.position')){const v=t.values,k=v.length;o[t.name]=[0,1,2].map(i=>{let mn=1e9,mx=-1e9;for(let j=i;j<k;j+=3){mn=Math.min(mn,v[j]);mx=Math.max(mx,v[j])}return [mn,mx,v[k-3+i]-v[i]].map(x=>+x.toFixed(2)).join('/')})}
  info[n]=o;c.optimize();clips.push(c);}
 a.animations=[];const root=new T.Group();root.add(...a.children.slice());
 let h='';root.traverse(n=>{if(!n.isBone||n.name==='root'||n.name==='pelvis')h+=n.type+':'+n.name+' p'+n.position.toArray().map(x=>x.toFixed(2))+' s'+n.scale.x.toFixed(3)+' r'+n.rotation.toArray().slice(0,3).map(x=>x.toFixed(2))+' | '});
 root.traverse(n=>{if(n.isMesh){n.geometry.deleteAttribute('uv');n.geometry.deleteAttribute('uv1');n.geometry.deleteAttribute('uv2');n.geometry.deleteAttribute('color');n.material=[].concat(n.material).map(m=>new T.MeshStandardMaterial({name:m.name}));}});
 const {mergeVertices}=await import('three/examples/jsm/utils/BufferGeometryUtils.js');root.traverse(n=>{if(n.isMesh){const g=n.geometry.groups.map(x=>({...x})),i=n.geometry.index,q=mergeVertices(n.geometry,1e-4);if(!q.groups.length)g.forEach(x=>q.addGroup(x.start,x.count,x.materialIndex));{const I=q.index.array,B=[[],[]];for(const r of q.groups)for(let i=r.start;i<r.start+r.count;i++)B[r.materialIndex].push(I[i]);q.clearGroups();q.setIndex([...B[0],...B[1]]);q.addGroup(0,B[0].length,0);q.addGroup(B[0].length,B[1].length,1);}n.geometry=q;h+=' verts '+q.attributes.position.count+' '+Object.keys(q.attributes)}});
 const buf=await new Promise((r,j)=>new GLTFExporter().parse(root,r,j,{binary:true,animations:clips}));
 let s='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return{info,h,b:btoa(s)}}
