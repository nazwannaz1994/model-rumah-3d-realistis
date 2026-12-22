import bpy,bmesh,math,random,os
from mathutils import Vector as V,Matrix as M
from math import pi,sin,cos,radians as R
D=os.path.dirname(os.path.abspath(__file__))+'/';os.makedirs(D+'out',exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
cols={}
def coll(n):
    if n not in cols:
        c=bpy.data.collections.new(n);S.collection.children.link(c);cols[n]=c
    return cols[n]
cur='shell'
def use(n):
    global cur;cur=n
# ---------- materials
mats={};SZ={}
def img(f,data=False):
    i=bpy.data.images.load(D+'tex/'+f+'.jpg',check_existing=True)
    if data:i.colorspace_settings.name='Non-Color'
    return i
def mat(n,c=(.8,.8,.8),r=.5,m=0,tex=None,nm=None,ns=1,size=1,tint=None,emit=0,coat=0,sheen=0,rot=0):
    k=bpy.data.materials.new(n);k.use_nodes=True;t=k.node_tree;b=t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if coat:b.inputs['Coat Weight'].default_value=coat
    if sheen:b.inputs['Sheen Weight'].default_value=sheen
    if emit:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=emit
    if tex:
        i=t.nodes.new('ShaderNodeTexImage');i.image=img(tex);o=i.outputs[0]
        if tint:
            x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1
            t.links.new(o,x.inputs[6]);x.inputs[7].default_value=(*tint,1);o=x.outputs[2]
        t.links.new(o,b.inputs['Base Color'])
    if nm:
        i=t.nodes.new('ShaderNodeTexImage');i.image=img(nm,True);q=t.nodes.new('ShaderNodeNormalMap');q.inputs[0].default_value=ns
        t.links.new(i.outputs[0],q.inputs[1]);t.links.new(q.outputs[0],b.inputs['Normal'])
    mats[n]=k;SZ[n]=(size,rot);return n
def hx(h):
    return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/3295 for i in(0,2,4))
P=dict(nm='plaster_n',size=1.1)
mat('wall',hx('ece8e0'),.75,**P);mat('ext',hx('e9e7e2'),.8,**P);mat('extgrey',hx('5b5d5e'),.8,**P)
mat('accent',hx('b9aa95'),.75,**P);mat('ceil',hx('f3f1ec'),.85)
mat('marble',r=.13,tex='marble',nm='marble_n',ns=.6,size=1.2);mat('porchtile',r=.42,tex='porch',nm='porch_n',ns=.8,size=1.2)
mat('bathtile',r=.2,tex='bath',nm='bath_n',size=1.2);mat('bathdark',r=.38,tex='bathdk',nm='bath_n',size=.6)
mat('oak',r=.38,tex='oak',nm='oak_n',ns=.5,size=1.1);mat('teak',r=.5,tex='teak',nm='teak_n',size=.9)
mat('teakv',r=.5,tex='teak',nm='teak_n',size=.9,rot=1)
mat('walnut',r=.42,tex='walnut',size=1.3,rot=1);mat('walnuth',r=.42,tex='walnut',size=1.3);mat('ash',r=.45,tex='ash',size=1.3,rot=1);mat('ashh',r=.4,tex='ash',size=1.3)
mat('concrete',r=.85,tex='concrete',size=2.2);mat('asphalt',r=.9,tex='asphalt',size=3);mat('grass',r=.95,tex='grass',size=1.8)
mat('stone',r=.12,tex='stone',size=1.4,coat=.3);mat('rug',r=1,tex='rug',nm='rug_n',size=1.6)
F=dict(tex='fabric',nm='fabric_n',size=.16,sheen=.25,r=.95)
mat('sofa',tint=hx('b3aa9c'),**F);mat('fab_teal',tint=hx('41625f'),**F);mat('fab_rust',tint=hx('a8603c'),**F);mat('fab_white',tint=hx('f1ede6'),**F);mat('fab_grey',tint=hx('7d7f80'),**F);mat('fab_sand',tint=hx('cdb796'),**F)
mat('black',hx('1d1e20'),.35,.6);mat('blackm',hx('202123'),.55);mat('chrome',(.75,.75,.76),.14,1);mat('steel',(.55,.56,.57),.3,1);mat('brass',(.72,.5,.24),.25,1)
mat('white',hx('f2f1ee'),.35);mat('ceramic',hx('f7f6f3'),.07,coat=.5);mat('cab',hx('e6e2d9'),.35);mat('cabg',hx('56635d'),.42);mat('rooftile',hx('3b3d40'),.62,**P)
mat('screen',hx('08090b'),.08);mat('dark',hx('101112'),.6);mat('art',r=.6,tex='art',size=1);mat('soil',hx('3a2b20'),1);mat('curtain',hx('d8d0c3'),.95);mat('towel',hx('c98d6a'),1)
mat('lamp',(1,.82,.6),1,emit=9);mat('strip',(1,.8,.56),1,emit=5);mat('bark',hx('6d6256'),.95);mat('line',hx('d9d9d4'),.8);mat('leafy',hx('3f6a2a'),.6)
mat('mirror',(.9,.9,.9),.02,1);mat('door',r=.45,tex='walnut',size=1.6,rot=1);mat('glass',(.9,.95,.94),.03);mat('sheer',hx('f3efe8'),1);mat('frost',hx('e8f0ee'),.4)
def glassy():
    t=mats['glass'].node_tree;t.nodes.clear();N=t.nodes.new;o=N('ShaderNodeOutputMaterial');x=N('ShaderNodeMixShader');f=N('ShaderNodeFresnel');f.inputs[0].default_value=1.5
    a=N('ShaderNodeBsdfTransparent');a.inputs[0].default_value=(.93,.96,.95,1);g=N('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=0
    L=t.links.new;L(f.outputs[0],x.inputs[0]);L(a.outputs[0],x.inputs[1]);L(g.outputs[0],x.inputs[2]);L(x.outputs[0],o.inputs[0])
    for n,w,al in(('sheer',.75,.42),('curtain',.3,0)):
        t=mats[n].node_tree;N=t.nodes.new;b=t.nodes['Principled BSDF'];o=[q for q in t.nodes if q.type=='OUTPUT_MATERIAL'][0]
        T=N('ShaderNodeBsdfTranslucent');T.inputs[0].default_value=b.inputs[0].default_value;x=N('ShaderNodeMixShader');x.inputs[0].default_value=w
        y=N('ShaderNodeMixShader');y.inputs[0].default_value=al;a=N('ShaderNodeBsdfTransparent');L=t.links.new
        L(b.outputs[0],x.inputs[1]);L(T.outputs[0],x.inputs[2]);L(x.outputs[0],y.inputs[1]);L(a.outputs[0],y.inputs[2]);L(y.outputs[0],o.inputs[0])
# ---------- geometry
def uvbox(me):
    u=me.uv_layers.new(name='UVMap').data
    for p in me.polygons:
        s,r=SZ[me.materials[p.material_index].name];n=p.normal;a=max(range(3),key=lambda i:abs(n[i]))
        for l in p.loop_indices:
            c=me.vertices[me.loops[l].vertex_index].co
            q=(c.y,c.z) if a==0 else (c.x,c.z) if a==1 else (c.x,c.y)
            if r:q=(q[1],q[0])
            u[l].uv=(q[0]/s,q[1]/s)
def add(n,vs,fs,m,smooth=False,bevel=0,mi=None,seg=2,uv=True,ang=40):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in vs],[],fs)
    for k in([m] if isinstance(m,str) else m):me.materials.append(mats[k])
    if mi:
        for p,i in zip(me.polygons,mi):p.material_index=i
    if bevel:
        b=bmesh.new();b.from_mesh(me);bmesh.ops.bevel(b,geom=b.edges[:],offset=bevel,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True);b.to_mesh(me);b.free();smooth=True
    me.update()
    if uv:uvbox(me)
    if smooth:me.shade_smooth();me.set_sharp_from_angle(angle=R(ang))
    o=bpy.data.objects.new(n,me);coll(cur).objects.link(o);return o
BF=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)] # -z +z -y +y +x -x
def box(x0,x1,y0,y1,z0,z1,m,b=0,mi=None,n='box',seg=2):
    x0,x1=sorted((x0,x1));y0,y1=sorted((y0,y1))
    v=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
    return add(n,v,BF,m,bevel=b,mi=mi,seg=seg)
def cbox(c,s,m,b=0,**k):return box(c[0]-s[0]/2,c[0]+s[0]/2,c[1]-s[1]/2,c[1]+s[1]/2,c[2]-s[2]/2,c[2]+s[2]/2,m,b,**k)
def lathe(c,prof,m,n=28,sx=1,sy=1):
    v=[];f=[]
    for r,z in prof:v+=[(c[0]+r*sx*cos(2*pi*i/n),c[1]+r*sy*sin(2*pi*i/n),c[2]+z) for i in range(n)]
    for j in range(len(prof)-1):
        for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    if prof[0][0]>.001:f.append(tuple(range(n))[::-1])
    if prof[-1][0]>.001:f.append(tuple(range((len(prof)-1)*n,len(prof)*n)))
    return add('lathe',v,f,m,True)
def cyl(c,r,h,m,n=24,r2=None):return lathe(c,[(r,0),(r if r2 is None else r2,h)],m,n)
def tube(pts,r,m,n=10,r1=None):
    pts=[V(p) for p in pts];v=[];f=[]
    for i,p in enumerate(pts):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized();a=d.orthogonal().normalized() if i==0 else (a-d*a.dot(d)).normalized()
        b=d.cross(a);q=r+(r1-r)*i/(len(pts)-1) if r1 is not None else r
        v+=[p+q*(a*cos(2*pi*k/n)+b*sin(2*pi*k/n)) for k in range(n)]
    for i in range(len(pts)-1):
        for k in range(n):f.append((i*n+k,i*n+(k+1)%n,i*n+n+(k+1)%n,i*n+n+k))
    f+=[tuple(range(n))[::-1],tuple(range(len(v)-n,len(v)))]
    return add('tube',v,f,m,True)
def pillow(c,s,m,rz=0,rx=0,ry=0,p=.38,n=14,sag=0):
    # soft cushion: rounded-square plan with domed thickness
    v=[];f=[];N=n*2
    for j in range(n+1):
        t=-pi/2+pi*j/n
        for i in range(N):
            a=2*pi*i/N;g=lambda w,e:math.copysign(abs(w)**e,w)
            ct=g(cos(t),.55);x=g(cos(a),p)*ct;y=g(sin(a),p)*ct;z=g(sin(t),.8)
            z*=1-.28*max(abs(x),abs(y))**4
            v.append(V((x*s[0]/2,y*s[1]/2,z*s[2]/2)))
    for j in range(n):
        for i in range(N):f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    T=M.Translation(V(c))@M.Rotation(rz,4,'Z')@M.Rotation(ry,4,'Y')@M.Rotation(rx,4,'X')
    return add('pillow',[T@q for q in v],f,m,True,ang=80)
def turn(o,a,piv,ax='Z'):
    T=M.Translation(V(piv))@M.Rotation(a,4,ax)@M.Translation(-V(piv));o.data.transform(T);o.data.update();return o
def drape(x0,x1,y,z0,z1,m,axis='x',folds=9,amp=.035):
    n=folds*8;v=[]
    for z,k in((z0,1.15),((z0+z1)/2,1),(z1,.75)):
        for i in range(n+1):
            a=x0+(x1-x0)*i/n;d=y+amp*k*sin(2*pi*folds*i/n)+.3*amp*sin(i*.9+z);v.append((a,d,z) if axis=='x' else(d,a,z))
    f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(2) for i in range(n)]
    return add('drape',v,f,m,True,ang=80)
H=3.0
def wall(ax,pos,a,b,t,mn,mp,ops=(),z0=0,z1=H,mo='wall'):
    """ax='x': wall runs along x at y=pos. mn/mp = material on negative/positive side"""
    ms=[mn,mp,mo];mi=[2,2,0,1,2,2] if ax=='x' else [2,2,2,2,1,0]
    def seg(p,q,l,h):
        if q-p<.001 or h-l<.001:return
        (box(p,q,pos-t/2,pos+t/2,l,h,ms,mi=mi,n='wall') if ax=='x' else box(pos-t/2,pos+t/2,p,q,l,h,ms,mi=mi,n='wall'))
    c=a
    for p,q,l,h in sorted(ops):
        seg(c,p,z0,z1);seg(p,q,z0,l);seg(p,q,h,z1);c=q
    seg(c,b,z0,z1)
def bar(ax,pos,p,q,l,h,d,m,b=0):
    return box(p,q,pos-d/2,pos+d/2,l,h,m,b) if ax=='x' else box(pos-d/2,pos+d/2,p,q,l,h,m,b)
def window(ax,pos,a,b,l,h,panes=3,gm='glass',sill=None,fr=.045,d=.09):
    for p,q,x,y in((a,b,l,l+fr),(a,b,h-fr,h),(a,a+fr,l,h),(b-fr,b,l,h)):bar(ax,pos,p,q,x,y,d,'black')
    w=(b-a)/panes
    for i in range(1,panes):bar(ax,pos,a+i*w-.02,a+i*w+.02,l,h,d*.8,'black')
    bar(ax,pos,a+fr,b-fr,l+fr,h-fr,.008,gm)
    if sill:bar(ax,pos+sill*.14,a-.05,b+.05,l-.05,l,.16,'ext',.006)
def door(ax,pos,a,b,hinge,ang,h=2.1,m='door',frame='walnut',z=0,t=.12):
    for p,q,x,y in((a-.05,a,z,h+.05),(b,b+.05,z,h+.05),(a-.05,b+.05,h,h+.05)):bar(ax,pos,p,q,x,y,t+.03,frame,.004)
    o=[bar(ax,pos,a+.004,b-.004,z+.01,h-.005,.04,m,.003)]
    e=b-.07 if hinge=='a' else a+.07;s=-1 if hinge=='a' else 1
    for k in(-1,1):
        o.append(bar(ax,pos+k*.026,e-.025,e+.025,z+.93,z+1.13,.012,'steel',.002));o.append(bar(ax,pos+k*.06,e if s>0 else e-.12,e+.12 if s>0 else e,z+1.03,z+1.05,.018,'steel',.005))
        o.append(bar(ax,pos+k*.04,e-.01,e+.01,z+1.03,z+1.05,.04,'steel'))
    pv=a if hinge=='a' else b;piv=(pv,pos,0) if ax=='x' else(pos,pv,0)
    for q in o:turn(q,R(ang),piv)
def plate(pts,z,m,h=.02):
    n=len(pts);v=[(x,y,z-h) for x,y in pts]+[(x,y,z) for x,y in pts]
    return add('plate',v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
def rect(x0,x1,y0,y1,z,m,h=.02):return plate([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],z,m,h)
T=.15;t=.115;Y=10.675;X=6.1
exec(open(D+'unit.py').read())
exec(open(D+'site.py').read())
