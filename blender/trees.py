# foliage from leaf-branch atlas (Babylon.js Assets, CC BY 4.0)
k=bpy.data.materials.new('leaf');k.use_nodes=True;nt=k.node_tree;bs=nt.nodes['Principled BSDF'];im=nt.nodes.new('ShaderNodeTexImage')
im.image=bpy.data.images.load(D+'tex/leaf.png');mats['leaf']=k;SZ['leaf']=(1,0)
nt.links.new(im.outputs[1],bs.inputs['Alpha']);bs.inputs['Roughness'].default_value=.5
nt.links.new(im.outputs[0],bs.inputs['Base Color'])
def leaftrans():
    N=nt.nodes.new;L=nt.links.new;o=[q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'][0]
    nt.links.remove(bs.inputs['Alpha'].links[0]);T_=N('ShaderNodeBsdfTranslucent');g=N('ShaderNodeHueSaturation');g.inputs['Value'].default_value=1.5;L(im.outputs[0],g.inputs['Color']);L(g.outputs[0],T_.inputs[0])
    x=N('ShaderNodeMixShader');x.inputs[0].default_value=.4;L(bs.outputs[0],x.inputs[1]);L(T_.outputs[0],x.inputs[2]);a=N('ShaderNodeBsdfTransparent');y=N('ShaderNodeMixShader');L(im.outputs[1],y.inputs[0]);L(a.outputs[0],y.inputs[1]);L(x.outputs[0],y.inputs[2]);L(y.outputs[0],o.inputs[0])
CELL=[(0,0,.5,.5),(.5,0,1,.5)]
def cards(vs,fs,uvs,p,d,s,r):
    a=d.orthogonal().normalized();a.rotate(M.Rotation(r.uniform(0,6.28),4,d));b=d.cross(a);c=r.choice(CELL)
    for u,w in((a,b),(b,a)):
        i=len(vs);bend=w*r.uniform(-.25,.25)*s
        for h in(0,.5,1):
            for q in(-.5,.5):vs.append(p+d*s*h*1.05+u*s*q+bend*h*h);uvs.append((c[0]+(q+.5)*(c[2]-c[0]),c[1]+h*(c[3]-c[1])))
        fs+=[(i,i+1,i+3,i+2),(i+2,i+3,i+5,i+4)]
def leafmesh(n,vs,fs,uvs):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(q) for q in vs],[],fs);me.materials.append(mats['leaf']);l=me.uv_layers.new(name='UVMap').data
    for lp in me.loops:l[lp.index].uv=uvs[lp.vertex_index]
    me.shade_smooth();o=bpy.data.objects.new(n,me);coll(cur).objects.link(o);return o
def tree(x,y,z,h,seed,dens=1):
    r=random.Random(seed);vs=[];fs=[];uv=[];objs=[]
    def grow(p,d,l,rad,lev):
        pts=[p.copy()];n=5
        for i in range(n):d=(d+V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.3,.7)))*.13).normalized();p=p+d*l/n;pts.append(p.copy())
        tube(pts,rad,'bark',8 if lev<2 else 5,rad*.6)
        if lev>=1:
            for i in range(int((3 if lev==1 else 7)*dens)):
                q=pts[r.randint(2,5)];e=(d+V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.6,.8)))*1.0).normalized();cards(vs,fs,uv,q,e,h*r.uniform(.13,.2),r)
        if lev<3:
            k=r.randint(3,4) if lev==0 else 3
            for i in range(k):
                a=2*pi*(i+r.random()*.6)/k;e=(d*r.uniform(.6,1)+V((cos(a),sin(a),r.uniform(0,.4)))*r.uniform(.6,.9)).normalized();grow(p if i or lev else pts[-1],e,l*r.uniform(.6,.8),rad*.55,lev+1)
    grow(V((x,y,z)),V((0,0,1)),h*.33,h*.022,0);return leafmesh('foliage',vs,fs,uv)
def bush(x0,x1,y0,y1,z,h,n,seed,s=.3):
    r=random.Random(seed);vs=[];fs=[];uv=[]
    for i in range(n):
        p=V((r.uniform(x0,x1),r.uniform(y0,y1),z+r.random()**.7*h*.75));e=V((r.uniform(-.7,.7),r.uniform(-.7,.7),1)).normalized();cards(vs,fs,uv,p,e,s*r.uniform(.7,1.2),r)
    leafmesh('bush',vs,fs,uv)
use('ext')
for u in(0,1):
    a,b=(3.95,5.95) if u==0 else(W-5.95,W-3.95);bush(a,b,-5.85,-4.45,-.1,.45,95,20+u,.33)
