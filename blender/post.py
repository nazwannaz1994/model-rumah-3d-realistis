import numpy as np,json,os,sys,ctypes
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/out')
from scipy.ndimage import distance_transform_edt as edt
import oidn
def dn(a):
    a=np.ascontiguousarray(a.astype('f4'));o=np.zeros_like(a);d=oidn.NewDevice();oidn.CommitDevice(d);f=oidn.NewFilter(d,'RTLightmap')
    oidn.SetSharedFilterImage(f,'color',a,oidn.FORMAT_FLOAT3,a.shape[1],a.shape[0]);oidn.SetSharedFilterImage(f,'output',o,oidn.FORMAT_FLOAT3,a.shape[1],a.shape[0])
    oidn.CommitFilter(f);oidn.ExecuteFilter(f);print('oidn',oidn.GetDeviceError(d));return o
mx={}
for k in('main','roof','ground'):
    a=np.load(f'lm_{k}.npy').astype('f4');e=a.max(-1)<=(.05 if k!='ground' else 0)
    d_,i=edt(e,return_indices=True);far=d_>7;a=a[i[0],i[1]];a[far]=(1.7,1.55,1.3)
    b=dn(a);M=float(np.percentile(b,99.95));mx[k]=M
    # Blender rows run bottom-up; glTF v runs top-down
    q=(np.clip(b/M,0,1)**(1/3)*255+.5).astype('uint8')[::-1];I=Image.fromarray(q);I.save(f'lm_{k}.webp',quality=90,method=5)
    if k=='main':I.resize((2048,2048),Image.LANCZOS).save('lm_main_s.webp',quality=90)
    print(k,M,os.path.getsize(f'lm_{k}.webp')//1000,'kB')
p=np.nan_to_num(np.load('pano.npy').astype('f4'),posinf=200).clip(0,200);L=p.max(-1,keepdims=True);p=p/(1+(L/7)**2)**.5;p=np.where(L>4,p*np.array([.80,.93,1.12]),p);s=float(np.percentile(p.max(-1),99.6))*1.0;c=np.clip(p/s,0,1);c=np.where(c<.0031308,c*12.92,1.055*c**(1/2.4)-.055);Image.fromarray((c*255+.5).astype('uint8')).save('pano.jpg',quality=90)
g=np.load('lm_ground.npy').astype('f4');sunE=float(np.percentile(g[...,1],90))
import math
el,az=math.radians(38),math.radians(215)
json.dump(dict(max=mx,panoScale=s,sunE=sunE*.8,grass=sunE*1.0,sun=[math.sin(az)*math.cos(el),math.sin(el),math.cos(az)*-1*math.cos(el)],exp=dict(luar=.11,buka=.12,masuk=.14),bytes=0),open('light.json','w'))
sz=sum(os.path.getsize(f) for f in('house.glb','lm_main.webp','lm_roof.webp','lm_ground.webp','pano.jpg'));j=json.load(open('light.json'));j['bytes']=sz;json.dump(j,open('light.json','w'));print(j)
