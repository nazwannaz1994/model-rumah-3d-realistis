import os
import numpy as np
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('tex',exist_ok=True)
rng=np.random.default_rng(4)
def fbm(n,b=2.0,lo=1,sx=1,sy=1,hi=1e9):
    f=np.fft.fftfreq(n)*n;X,Y=np.meshgrid(f*sx,f*sy);r=np.hypot(X,Y);r[0,0]=1
    a=r**(-b/2-.5);a[(r<lo)|(r>hi)]=0;a[0,0]=0
    v=np.fft.ifft2(np.fft.fft2(rng.normal(size=(n,n)))*a).real;return v/v.std()
def sv(n,a,q=90):Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(f'tex/{n}.jpg',quality=q)
def nrm(n,h,s):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s
    v=np.stack([-dx,dy,np.ones_like(h)],-1);v/=np.linalg.norm(v,axis=-1,keepdims=True);sv(n,v*.5+.5,93)
def col(c):return np.array(c)/255.
N=1024
def tiles(name,base,vein,k,g=4,grout=(150,146,140),amp=.02,vs=.5,ns=1.5):
    n=N;c=np.ones((n,n,3))*col(base);h=np.ones((n,n));s=n//k
    for i in range(k):
        for j in range(k):
            w=fbm(s,2.4,1);q=fbm(s,2.0,2)
            v=np.exp(-np.abs(w+.25*q)*9)*np.clip(fbm(s,3)*.5+.5,0,1)
            t=col(base)*(1+rng.normal()*amp)+(col(vein)-col(base))*(v*vs+.06*np.clip(q,-1,1)+.08*w.clip(-1,1)*vs)[...,None]
            c[i*s:i*s+s,j*s:j*s+s]=t
    m=np.zeros((n,n),bool);e=np.arange(n)%s;l=(e<g/2)|(e>=s-g/2);m[l,:]=1;m[:,l]=1
    c[m]=col(grout);h[m]=0;sv(name,c)
    from scipy.ndimage import gaussian_filter
    nrm(name+'_n',gaussian_filter(h,1,mode='wrap'),ns)
tiles('marble',(228,223,215),(168,158,146),2,3,(178,172,164))
tiles('porch',(134,133,130),(104,103,101),2,6,(92,91,89),.05,.5)
tiles('bath',(196,192,186),(150,146,140),2,5,(160,156,150),.02,.6)
tiles('bathdk',(92,92,92),(60,60,60),2,5,(74,74,74),.04,.5)
# timber planks
def wood(name,a,b,rows,joint=True,vary=.10,gap=3):
    n=N;s=n//rows;c=np.zeros((n,n,3));h=np.ones((n,n))
    for i in range(rows):
        g=fbm(n,1.7,2,1.0,.045)[:s];f=fbm(n,.9,20,1.,.02)[:s]
        ring=np.sin((g*1.6+np.linspace(0,1,s)[:,None]*3)*3)*.5+.5
        t=np.clip(.35*ring+.28*(g*.25+.5)+.16*f*.5+.18,0,1)[...,None]
        r=(col(a)*(1-t)+col(b)*t)*(1+rng.normal()*vary)
        r=np.roll(r,rng.integers(n),1)
        c[i*s:i*s+s]=r;h[i*s:i*s+s]+=f*.03
        h[i*s:i*s+gap]=0;c[i*s:i*s+gap]*=.45
        if joint:
            x=rng.integers(n-4);c[i*s:i*s+s,x:x+2]*=.5
    sv(name,c);nrm(name+'_n',h,1.2)
wood('oak',(190,154,114),(132,98,66),6)
wood('teak',(150,98,60),(88,52,30),8,False,.08,7)
wood('walnut',(118,84,60),(64,42,30),1,False,0,0)
wood('ash',(206,180,146),(168,138,104),1,False,0,0)
h=fbm(512,1.0,14);nrm('plaster_n',h,.055)
# fabrics
n=512;y,x=np.mgrid[:n,:n];w=np.sin(x*2*np.pi/8)*np.sin(y*2*np.pi/8);nrm('fabric_n',w*.5+fbm(n,1,8)*.25,.5)
sv('fabric',np.repeat((.9+.05*w+.035*fbm(n,.6,10))[...,None],3,2))
q=fbm(N,1.6,3);r=fbm(N,.6,60);sv('rug',(col((186,176,160))*(1+.05*q+.07*r)[...,None]));nrm('rug_n',r,.5)
sv('concrete',col((158,156,150))*(1+.045*fbm(N,2.2,1)+.03*fbm(N,.8,40))[...,None])
s=fbm(N,2.4,2);k=np.exp(-abs(s)*7)*.8;sv('stone',col((44,44,46))+(k*np.clip(fbm(N,3)*.5+.3,0,1)*.5)[...,None]+.02*r[...,None])
# abstract artwork
a=fbm(N,3.2,1);b=fbm(N,3.0,1);p=np.array([(233,225,211),(196,150,112),(70,92,92),(236,230,220),(150,92,66),(40,54,60)])/255.
i=np.digitize(a+.35*b,[-1.1,-.4,.35,1.0,1.6]);sv('art',p[i]*(1+.02*r)[...,None])
im=Image.open('assets/grasslight-big.jpg').resize((1024,1024));g=np.asarray(im)/255.;g=g*np.array([.82,.72,.75])+.01;sv('grass',g*.85)
Image.open('assets/asphalt_02_diff_1k.jpg').save('tex/asphalt.jpg',quality=88)
# leaf atlas: two branch sprites side by side, background colour bled under the alpha
A=Image.open('assets/Broadleaf_Desktop_Atlas.png');W=Image.new('RGBA',(1024,1024),(60,85,30,0))
W.paste(A.crop((143,124,863,1024)).resize((512,512)),(0,512));W.paste(A.crop((61,1226,961,1911)).resize((512,512)),(512,512))
n=np.array(W).astype(float);m=n[...,3:]/255;n[...,:3]=n[...,:3]*m+np.array([62,88,32.])*(1-m);Image.fromarray(n.astype('uint8')).save('tex/leaf.png')
