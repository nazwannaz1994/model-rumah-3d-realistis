// Interactive viewer: light is baked in Blender Cycles and stored in lightmaps,
// so nothing here casts real-time light. World: x right, y up, z = -(plan depth).
import * as T from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
const $=i=>document.getElementById(i),view=$('view'),canvas=$('c');
const META=await (await fetch('light.json')).json();
const W=12.2;

// ---- shader patches: cube-root encoded lightmaps, no double ambient, occluded reflections
const C=T.ShaderChunk;
C.lights_fragment_maps=C.lights_fragment_maps
 .replace('vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;','vec3 lmv = lightMapTexel.rgb*lightMapTexel.rgb*lightMapTexel.rgb; lmv=max(lmv,vec3(1.0,.93,.8)*LMFLOOR/lightMapIntensity*3.1416); vec3 lightMapIrradiance = lmv * lightMapIntensity; float lmOcc = clamp(max(lmv.r,lmv.b)*lightMapIntensity/14.0,0.0,1.0); lmOcc=max(lmOcc,step(0.65,metalness));')
 .replace('iblIrradiance += getIBLIrradiance( geometryNormal );','\n#ifndef USE_LIGHTMAP\niblIrradiance += getIBLIrradiance( geometryNormal );\n#endif\n')
 +'\n#if defined( USE_LIGHTMAP ) && defined( RE_IndirectSpecular )\nradiance *= lmOcc;\n#endif\n';
const SUN=new T.Vector3(...META.sun).normalize();
function sunlit(m){ // foliage and roof tiles: simple sun term instead of a lightmap
  m.onBeforeCompile=s=>{s.uniforms.uSun={value:SUN};
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vW;').replace('#include <project_vertex>','#include <project_vertex>\nvW=(modelMatrix*vec4(transformed,1.0)).xyz;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vW;uniform vec3 uSun;')
     .replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
      float indoor=step(0.0,-vW.z)*step(-vW.z,10.6)*step(vW.y,3.0);float porch=step(-4.5,-vW.z)*step(vW.y,2.7);
      vec3 wn=inverseTransformDirection(normal,viewMatrix);float d=${m.userData.leaf?'abs(dot(wn,uSun))*0.5+0.22':'max(dot(wn,uSun),0.0)'};
      totalEmissiveRadiance+=diffuseColor.rgb*(d*${META.sunE.toFixed(2)}*vec3(1.0,.93,.82)*(1.0-porch)+indoor*vec3(2.2,1.9,1.5));`)}}

const R=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});
R.toneMapping=T.AgXToneMapping;
const scene=new T.Scene(),cam=new T.PerspectiveCamera(50,1,.05,400),orbit=new OrbitControls(cam,canvas);
orbit.enableDamping=true;orbit.maxPolarAngle=1.52;orbit.minDistance=5;orbit.maxDistance=42;orbit.enablePan=true;
let dirty=2;orbit.addEventListener('change',()=>dirty=2);

// ---- loading, with real progress
delete window.createImageBitmap;window.createImageBitmap=undefined; // textures then load through <img>, which the page policy allows
const got={},say=()=>{const a=Object.values(got),l=a.reduce((s,q)=>s+q,0);$('bar').value=Math.min(99,l/META.bytes*100)};
async function grab(u){const r=await fetch(u);if(!r.ok)throw Error(u+' '+r.status);const rd=r.body.getReader(),p=[];got[u]=0;for(;;){const{done,value}=await rd.read();if(done)break;p.push(value);got[u]+=value.length;say()}return new Blob(p)}
const tex=async(u,data)=>{const b=await grab(u),url=URL.createObjectURL(new Blob([b],{type:'image/'+(u.endsWith('webp')?'webp':'jpeg')}));const t=await new T.TextureLoader().loadAsync(url);t.colorSpace=data?T.NoColorSpace:T.SRGBColorSpace;return t};
try{
const small=matchMedia('(max-width:800px)').matches||R.capabilities.maxTextureSize<4096;
const [glb,lmM,lmR,lmG,pano]=await Promise.all([grab('house.glb'),tex(small?'lm_main_s.webp':'lm_main.webp',1),tex('lm_roof.webp',1),tex('lm_ground.webp',1),tex('pano.jpg')]);
$('msg').textContent='Menyediakan rumah…';
const g=await new GLTFLoader().parseAsync(await glb.arrayBuffer(),'');
pano.mapping=T.EquirectangularReflectionMapping;scene.background=pano;scene.backgroundIntensity=META.panoScale;
const pm=new T.PMREMGenerator(R),sky=pm.fromEquirectangular(pano).texture;
const LM={main:lmM,roof:lmR,ground:lmG},roof=[];
const outside=new Set(['ext','extgrey','porchtile','teak','grass','concrete','asphalt','line','soil','glass','black','rooftile','leaf','leaves','base','accent']);
const cache=new Map(),indoor=[];
g.scene.traverse(o=>{if(!o.isMesh)return;
  let key=o.name;for(let p=o;p;p=p.parent){const m=/^(main|roof|ground|tiles|foliage)/.exec(p.name);if(m){key=m[1];break}}
  if(key==='roof'||key==='tiles')roof.push(o);
  const id=key+o.material.name;let m=cache.get(id);
  if(!m){m=o.material.clone();cache.set(id,m);const n=o.material.name;
    for(const k of['map','normalMap'])if(m[k]){m[k].anisotropy=8}
    if(LM[key]){const l=LM[key];l.flipY=false;l.channel=1;l.anisotropy=4;m.lightMap=l;m.defines={...m.defines,LMFLOOR:({walnut:'1.1',wall:'1.0',ext:'1.0',white:'0.7',ceil:'0.9',accent:'0.8',bathtile:'0.8'})[n]||'0.12'};m.lightMapIntensity=Math.PI*META.max[key]}
    else{m.userData.leaf=key==='foliage';sunlit(m)}
    const isOut=outside.has(n)||key!=='main';m.envMap=sky;m.envMapIntensity=META.panoScale;if(!isOut)indoor.push(m);
    if(n==='leaf'){m.transparent=false;m.alphaTest=.35;m.side=T.DoubleSide;m.depthWrite=true}
    if(n==='glass'){m.color.set(0xffffff);m.opacity=.10;m.lightMap=null;m.depthWrite=false;m.roughness=.02}
    if(n==='sheer'||n==='frost')m.depthWrite=false;
    if(n==='curtain'||n==='sheer'||n==='leaves')m.side=T.DoubleSide;
    if(n==='lamp'||n==='strip')m.emissiveIntensity=n==='lamp'?26:16;
    if(n==='walnut'){m.polygonOffset=true;m.polygonOffsetFactor=-1;m.polygonOffsetUnits=-4} // door frames win over the wall ends they touch
  }o.material=m;if(m.transparent)o.renderOrder=2});
scene.add(g.scene);
// grass out to the horizon, just below the lot
{const s=g.scene.getObjectByName('ground');let gm;s.traverse(o=>{if(o.material?.name==='grass')gm=o.material});
 const m=new T.MeshBasicMaterial({map:gm.map.clone()});m.map.repeat.set(90,90);m.map.wrapS=m.map.wrapT=T.RepeatWrapping;m.color.setScalar(META.grass);
 const d=new T.Mesh(new T.CircleGeometry(85,64),m);d.rotation.x=-Math.PI/2;d.position.set(6.1,-.32,-4);scene.add(d)}
// reflections inside come from the living room itself
{const rt=new T.WebGLCubeRenderTarget(128,{type:T.HalfFloatType}),cc=new T.CubeCamera(.1,60,rt);cc.position.set(4.6,1.5,-3.6);scene.add(cc);
 const tm=R.toneMapping;R.toneMapping=T.NoToneMapping;cc.update(R,scene);R.toneMapping=tm;const e=pm.fromCubemap(rt.texture).texture;for(const m of indoor){m.envMap=e;m.envMapIntensity=1}scene.remove(cc);scene.backgroundIntensity=1}

// ---- walls for walking (unit B; C is the mirror image). [x0,y0,x1,y1] in plan metres
const walls=[],add=(x0,y0,x1,y1)=>walls.push([x0,y0,x1,y1],[W-x1,y0,W-x0,y1]);
const xm=3.04,Y=10.675;
[[0,-6.1,0,13.7],[6.1,-6.1,6.1,13.7],[0,0,4.0,0],[5.4,0,6.1,0],[0,Y,.5,Y],[1.2,Y,3.12,Y],[3.9,Y,6.1,Y],[xm,0,xm,2.5],[xm,3.33,xm,4.98],[xm,5.82,xm,7.83],[0,3.49,1.47,3.49],[2.17,3.49,xm,3.49],[0,4.86,xm,4.86],[0,7.83,xm,7.83],[1.41,7.83,1.41,Y],[4.07,7.41,4.07,7.55],[4.07,8.38,4.07,Y],[4.07,7.41,6.1,7.41],[3.72,-4.2,6.1,-4.2],[3.72,-6.1,3.72,-4.2],[0,13.7,6.1,13.7],
 // big furniture
 [5.5,.6,5.6,2.7],[4.8,4.8,5.2,6.1],[.4,.7,1.9,2],[.4,6.3,1.8,7.2],[1.7,8.9,1.8,10.4]].forEach(a=>add(...a));
const free=(x,y,r=.17)=>x>.1&&x<W-.1&&y>-9&&y<13.5&&!walls.some(([a,b,c,d])=>{const px=Math.max(a,Math.min(c,x)),py=Math.max(b,Math.min(d,y));return Math.hypot(x-px,y-py)<r+.06});

// ---- modes
const rooms=[['Ruang tamu',3.75,4.5,5.0,.6],['Ruang makan',4.0,2.2,4.9,6.8],['Dapur',3.75,7.75,2.1,10.0],['Utiliti',4.4,7.85,5.4,10.4],['Bilik utama',2.75,2.9,.8,.9],['Bath 1',1.85,3.75,1.2,4.8],['Bilik 1',2.75,5.55,.6,6.7],['Bath 2',.95,10.3,.4,8.9],['Anjung',1.4,-3.4,4.2,.6],['Belakang',5.0,12.8,2.6,10.4]];
let mode='',unit='B',room=0,yaw=0,pitch=0,tween=null;const pos=new T.Vector3(),keys={};let stick=[0,0];
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const press=()=>{for(const b of $('modes').children)b.setAttribute('aria-pressed',b.dataset.m===mode);for(const b of $('rooms').children)b.setAttribute('aria-pressed',b.dataset.u?b.dataset.u===unit:+b.dataset.r===room);if(mode==="masuk"){const r=$("rooms"),b=r.children[room+2];r.scrollTo({left:b.offsetLeft-r.clientWidth/2+b.offsetWidth/2,behavior:"auto"})}};
$('modes').innerHTML=[['luar','Luar'],['buka','Buka bumbung'],['masuk','Masuk rumah']].map(([m,t])=>`<button data-m="${m}">${t}</button>`).join('');
$('rooms').innerHTML='<button data-u="B">Type B</button><button data-u="C">Type C</button>'+rooms.map((r,i)=>`<button data-r="${i}">${r[0]}</button>`).join('');
$('modes').onclick=e=>{const b=e.target.closest('button');if(b)go(b.dataset.m)};
$('rooms').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.u)unit=b.dataset.u;else room=+b.dataset.r;enter()};
function enter(){const [,x,y,tx,ty]=rooms[room],f=q=>unit==='C'?W-q:q;pos.set(f(x),1.55,-y);const dx=f(tx)-f(x),dz=-(ty-y);yaw=Math.atan2(-dx,-dz);pitch=-.13;press();dirty=2}
const views={luar:[[-3.2,3.6,13.2],[6.1,1.4,-1]],buka:[[6.1,24,8.5],[6.1,0,-2.6]]};
function fit(p,t){const v=new T.Vector3(...p),q=new T.Vector3(...t),k=Math.max(1,1.35/cam.aspect);return[v.sub(q).multiplyScalar(Math.min(k,2)).add(q),q]}
function go(m){const was=mode;mode=m;view.classList.toggle('in',m==='masuk');roof.forEach(o=>o.visible=m!=='buka');orbit.enabled=m!=='masuk';
  cam.fov=m==='masuk'?72:42;cam.updateProjectionMatrix();R.toneMappingExposure=META.exp[m];
  if(m==='masuk')enter();else{const[p,t]=fit(...views[m]);orbit.maxDistance=60;if(was&&was!=='masuk'&&!still)tween={p0:cam.position.clone(),t0:orbit.target.clone(),p,t,k:0};else{cam.position.copy(p);orbit.target.copy(t);tween=null}orbit.update()}
  $('hint').textContent=m==='masuk'?(matchMedia('(pointer:coarse)').matches?'Seret untuk pandang, guna bulatan untuk berjalan':'Seret untuk pandang, anak panah atau WASD untuk berjalan'):'Seret untuk pusing, cubit atau skrol untuk zum';press();dirty=2}
// ---- look + walk
let drag=null;canvas.addEventListener('pointerdown',e=>{tween=null;if(mode==='masuk'){drag=[e.pointerId,e.clientX,e.clientY];canvas.setPointerCapture(e.pointerId)}});
canvas.addEventListener('pointermove',e=>{if(!drag||drag[0]!==e.pointerId||mode!=='masuk')return;yaw+=(e.clientX-drag[1])*.0042;pitch=Math.max(-1.2,Math.min(1.1,pitch+(e.clientY-drag[2])*.0042));drag=[e.pointerId,e.clientX,e.clientY];dirty=2});
for(const n of['pointerup','pointercancel'])canvas.addEventListener(n,()=>drag=null);
canvas.addEventListener('wheel',e=>{if(mode==='masuk'){e.preventDefault();cam.fov=Math.max(35,Math.min(85,cam.fov+e.deltaY*.03));cam.updateProjectionMatrix();dirty=2}},{passive:false});
const map={ArrowUp:'f',KeyW:'f',ArrowDown:'b',KeyS:'b',ArrowLeft:'l',KeyA:'l',ArrowRight:'r',KeyD:'r'};
addEventListener('keydown',e=>{const k=map[e.code];if(k&&mode==='masuk'&&(document.activeElement===canvas||document.activeElement===document.body)&&!e.metaKey&&!e.ctrlKey){keys[k]=1;e.preventDefault();dirty=2}});
addEventListener('keyup',e=>{if(map[e.code])keys[map[e.code]]=0});addEventListener('blur',()=>{for(const k in keys)keys[k]=0});
const pad=$('pad'),nub=pad.firstElementChild,mv=e=>{const b=pad.getBoundingClientRect();let x=(e.clientX-b.left)/b.width*2-1,y=(e.clientY-b.top)/b.height*2-1;const l=Math.max(1,Math.hypot(x,y));stick=[x/l,y/l];nub.style.transform=`translate(${stick[0]*30}px,${stick[1]*30}px)`;dirty=2};
pad.addEventListener('pointerdown',e=>{pad.setPointerCapture(e.pointerId);mv(e)});pad.addEventListener('pointermove',e=>{if(e.buttons||e.pressure)mv(e)});
for(const n of['pointerup','pointercancel'])pad.addEventListener(n,()=>{stick=[0,0];nub.style.transform=''});
const ro=new ResizeObserver(()=>{const w=view.clientWidth,h=view.clientHeight;R.setPixelRatio(Math.min(devicePixelRatio,2));R.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();dirty=2});ro.observe(view);
cam.aspect=view.clientWidth/view.clientHeight;
let last=performance.now();
function frame(now){const dt=Math.min(.05,(now-last)/1000);last=now;
  if(mode==='masuk'){const f=(keys.f?1:0)-(keys.b?1:0)-stick[1],s=(keys.r?1:0)-(keys.l?1:0)+stick[0];
    if(f||s){const v=1.9*dt,sx=Math.sin(yaw),cx=Math.cos(yaw),dx=(-sx*f+cx*s)*v,dz=(-cx*f-sx*s)*v,stuck=!free(pos.x,-pos.z);
      if(stuck||free(pos.x+dx,-pos.z))pos.x+=dx;if(stuck||free(pos.x,-(pos.z+dz)))pos.z+=dz;dirty=2}
    cam.position.copy(pos);cam.rotation.set(pitch,yaw,0,'YXZ')}
  else{if(tween){tween.k=Math.min(1,tween.k+dt/1.1);const e=1-(1-tween.k)**3;cam.position.lerpVectors(tween.p0,tween.p,e);orbit.target.lerpVectors(tween.t0,tween.t,e);dirty=2;if(tween.k===1)tween=null}orbit.update()}
  if(dirty>0){dirty--;R.render(scene,cam)}requestAnimationFrame(frame)}
go('luar');requestAnimationFrame(frame);
$('load').style.opacity=0;setTimeout(()=>$('load').remove(),700);
window.__v={go,enter:(u,r)=>{unit=u;room=r;go('masuk')},cam,R};
}catch(e){console.error(e);$('msg').textContent='Model 3D tak dapat dimuatkan di pelayar ini. Render di bawah masih boleh dilihat.';$('bar').remove()}
