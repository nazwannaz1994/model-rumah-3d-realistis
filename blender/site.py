random.seed(7)
# plant mesh from Khronos sample (CC BY 4.0)
def loadplant():
    bpy.ops.import_scene.gltf(filepath=D+'assets/DiffuseTransmissionPlant.glb')
    sel=list(bpy.context.selected_objects);b=bmesh.new();ms=[]
    for o in sel:
        if o.type=='MESH' and not o.name.startswith('fire'):
            me=o.data.copy();me.transform(o.matrix_world);base=len(ms)
            for k in me.materials:ms.append(k)
            for p in me.polygons:p.material_index+=base
            while len(me.uv_layers)>1:me.uv_layers.remove(me.uv_layers[-1])
            me.uv_layers[0].name='UVMap';b.from_mesh(me)
    me=bpy.data.meshes.new('plantmesh');b.to_mesh(me);b.free()
    for k in ms:me.materials.append(k)
    for o in sel:bpy.data.objects.remove(o)
    o=bpy.data.objects.new('p',me);S.collection.objects.link(o);d=o.modifiers.new('d','DECIMATE');d.ratio=.16
    bpy.context.view_layer.update();q=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    lo=min(v.co.z for v in q.vertices);cx=.0;q.transform(M.Translation((.02,-.02,-lo)));q.shade_smooth()
    for im in bpy.data.images:
        if im.size[0]>1024 and im.filepath=='' or im.packed_file and im.size[0]>512:im.scale(512,512)
    return q
PL=loadplant()
def porch():
    use('ext');yp=-4.10
    rect(0,X,yp-.1,-.0,-.10,'porchtile',.15);box(3.3,5.8,-.42,-.075,-.10,-.05,'porchtile')
    rect(.075,3.72,-6.1,yp-.1,-.12,'porchtile',.13)
    rect(3.72,X-.075,-6.02,yp-.1,-.11,'soil',.1)
    # garden planting
    box(3.70,3.78,-6.02,yp-.1,-.2,.0,'concrete')
    # porch column + side walls (left side; party side built once)
    for x in(0,):sidewall(x)
    # front boundary: letterbox pier, slatted fence
    box(3.70,4.02,-6.24,-5.98,-.2,1.75,'extgrey',.004);box(3.78,3.94,-6.255,-6.23,1.12,1.30,'steel',.004);box(3.68,4.04,-6.26,-5.96,1.75,1.80,'ext',.004)
    box(4.02,X,-6.18,-6.04,-.2,.55,'ext');box(4.02,X,-6.20,-6.02,.55,.60,'concrete',.004)
    for i in range(8):box(4.02,X,-6.13,-6.09,.68+i*.125,.77+i*.125,'teak',.003)
    for a in(5.05,6.0):box(a,a+.05,-6.10,-6.05,.6,1.68,'black')
    # gate: two leaves opened inward, as on the plan
    for h,s in((.17,1),(3.62,-1)):
        o=[]
        def g(a,b,z0,z1,m,d=.04):o.append(box(h+s*a,h+s*b,-6.11-d/2,-6.11+d/2,z0,z1,m,.002))
        g(0,1.70,0,.05,'black');g(0,1.70,1.55,1.6,'black');g(0,.05,0,1.6,'black');g(1.65,1.70,0,1.6,'black')
        for i in range(11):g(.05,1.65,.09+i*.132,.185+i*.132,'teak',.022)
        for q in o:turn(q,R(s*86),(h,-6.11,0))
    box(-.13,.13,-6.24,-5.98,-.2,1.75,'extgrey',.004)
    # shoe bench, plants in porch
    box(3.02,3.40,-.42,-.09,-.1,.36,'ashh',.004)if 0 else None
    sansev(5.80,-.32,-.1,1.3,5,'extgrey');sansev(2.72,-.30,-.1,1.05,8,'white');plant(.45,-.38,-.1,.95,1.2)
    box(3.05,3.32,-.16,-.08,1.45,1.75,'walnut',.004) # number plate
    # porch lights / fan
    for a in(1.5,4.5):
        for b in(-1.1,-3.1):use('ceil');cyl((a,b,2.665),.07,.012,'lamp',20);use('ext')
    box(3.12,3.24,-.17,-.08,1.95,2.2,'black',.006);box(3.13,3.23,-.165,-.09,1.93,1.95,'lamp')
    # rear yard: apron, U-drain, turf strip as on the plan
    rect(0,X,Y+.075,Y+.92,-.08,'concrete',.12);rect(0,X,Y+1.35,Y+3.05,-.12,'grass',.05)
    rect(0,X,Y+.92,Y+1.35,-.30,'concrete',.05);box(0,X,Y+.92,Y+1.0,-.3,-.07,'concrete');box(0,X-.0,Y+1.27,Y+1.35,-.3,-.07,'concrete')
    for z in(.4,.75,1.1,1.45,1.75):box(0,X,Y+3.0,Y+3.03,z-.012,z+.012,'black')
    for i in range(41):box(i*.1525-.006,i*.1525+.006,Y+3.0,Y+3.03,-.12,1.8,'black')
    wall('y',0,Y+T/2,Y+3.05,.12,'ext','ext',z0=-.2,z1=1.8,mo='ext')
    # condenser + tank tap
    box(5.0,5.8,Y+.2,Y+.5,.0,.6,'white',.015);lathe((0,0,0),[(.22,0),(.22,.01),(.05,.02)],'dark',32).data.transform(M.Translation((5.32,Y+.505,.3))@M.Rotation(R(-90),4,'X'))
def sidewall(x):
    use('ext');yp=-4.1
    box(x-.075,x+.075,-.93,-.075,-.2,2.68,'ext');box(x-.06,x+.06,yp,-.93,-.2,.95,'ext');box(x-.075,x+.075,yp,-.93,.95,1.0,'concrete',.003)
    for z in(1.12,1.27,1.42):box(x-.02,x+.02,yp,-.93,z,z+.05,'black')
    box(x-.16,x+.16,yp-.16,yp+.16,-.2,2.68,'extgrey')
    box(x-.06,x+.06,-6.0,yp,-.2,1.15,'ext');box(x-.075,x+.075,-6.0,yp,1.15,1.20,'concrete',.003)
def mirror(names):
    for n in names:
        for o in list(coll(n).objects):
            me=o.data.copy();me.transform(M.Translation((2*X,0,0))@M.Scale(-1,4,(1,0,0)));me.flip_normals();q=bpy.data.objects.new(o.name+'_C',me);coll(n).objects.link(q)
unit();porch()
mirror(['shell','ceil','furn','ext'])
# ----- shared
use('shell');wall('y',X,0,Y,T,'wall','wall')
use('ext');sidewall(X);wall('y',X,Y+T/2,Y+3.05,.12,'ext','ext',z0=-.2,z1=1.8,mo='ext')
# ----- roof
use('roof');W=2*X;ye0,ye1,yr=-.45,Y+.65,5.45;ze=3.28;sl=math.tan(R(24));zr=ze+(yr-ye0)*sl;ze1=zr-(ye1-yr)*sl
def slope(ya,za,yb,zb):
    n=int(abs(math.hypot(yb-ya,zb-za))/.34);per=.30;nx=int(W/per)*8;v=[];f=[]
    d=V((0,yb-ya,zb-za)).normalized();nn=V((0,-d.z,d.y)) if d.y>0 else V((0,d.z,-d.y))
    for i in range(n):
        for u,lift in((i/n,.045),((i+1.12)/n,.008)):
            p=V((0,ya+(yb-ya)*u,za+(zb-za)*u))
            for k in range(nx+1):
                ph=k/8%1;w=.028*max(0,cos((ph-.5)*2*pi))**1.0
                q=p+nn*(lift+w);v.append((W*k/nx,q.y,q.z))
        b=2*i*(nx+1)
        for k in range(nx):
            c=(b+k,b+k+1,b+nx+2+k,b+nx+1+k);f.append(c if d.y>0 else c[::-1])
        # butt edge
        bb=len(v);p=V((0,ya+(yb-ya)*i/n,za+(zb-za)*i/n))
        v+=[(W*k/nx,p.y,p.z-.005) for k in range(nx+1)]
        for k in range(nx):
            c=(bb+k,bb+k+1,b+k+1,b+k);f.append(c if d.y>0 else c[::-1])
        # keep row stride constant
        global _s;_s=0
    return v,f
def slope2(ya,za,yb,zb):
    n=int(math.hypot(yb-ya,zb-za)/.34);per=.30;nx=int(W/per)*8;d=V((0,yb-ya,zb-za)).normalized();nn=V((0,-d.z,d.y)) if d.y>0 else V((0,d.z,-d.y));v=[];f=[]
    for i in range(n):
        b=len(v)
        for u,l,wv in((i/n,-.005,0),(i/n,.045,1),(min(1.01,(i+1.12)/n),.008,1)):
            p=V((0,ya+(yb-ya)*u,za+(zb-za)*u))
            for k in range(nx+1):q=p+nn*(l+wv*.028*max(0,cos((k/8%1-.5)*2*pi)));v.append((W*k/nx,q.y,q.z))
        for r in(0,1):
            for k in range(nx):
                c=(b+r*(nx+1)+k,b+r*(nx+1)+k+1,b+(r+1)*(nx+1)+k+1,b+(r+1)*(nx+1)+k);f.append(c if d.y>0 else c[::-1])
    add('tiles',v,f,'rooftile',True,ang=35)
slope2(ye0,ze,yr,zr);slope2(ye1,ze1,yr,zr)
v=[];f=[];nr=int(W/.4)  # ridge caps
for i in range(nr):tube([(i*W/nr-.02,yr,zr+.0),((i+1)*W/nr,yr,zr+.012)],.10,'rooftile',14)
def prism(x,t,m,up=.16):
    pr=[(ye0-.0,2.9),(ye0,ze+up),(yr,zr+up+.03),(ye1,ze1+up),(ye1,2.9)];n=5
    add('fire',[(x-t/2,a,b) for a,b in pr]+[(x+t/2,a,b) for a,b in pr],[(0,1,2,3,4)[::-1],(5,6,7,8,9)]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
    b=coll('roof').objects[-1];bm=bmesh.new();bm.from_mesh(b.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(b.data);bm.free()
for x in(0,X,W):prism(x,.17,'ext')
rect(0,W,ye0+.05,ye1-.05,3.16,'ceil',.02);box(0,W,ye0-.02,ye0+.02,3.12,3.34,'ext');box(0,W,ye1-.02,ye1+.02,3.1,ze1+.05,'ext')
box(0,W,.0,.1,H,3.2,'ext');box(0,W,Y-.05,Y+.05,H,3.2,'ext')
def gutter(y,z,s):box(0,W,y-.07,y+.07,z-.11,z,'black',.01)
gutter(ye1+.09,ze1+.02,1)
for a in(.2,6.0,12.0):cyl((a,Y+.13,-.1),.04,3.2,'white',14)
# porch canopy: thin concrete slab, deep white fascia frame, timber soffit
yf=-4.55;box(-.0,W,yf,-.076,2.86,3.0,'ext');rect(.12,W-.12,yf+.12,-.08,2.70,'teak',.02)
box(-.02,W+.02,yf-.10,yf+.10,2.62,3.22,'ext',.006);box(-.02,W+.02,yf-.12,yf-.10,2.62,2.68,'black')
for x in(0,X,W):box(x-.09,x+.09,yf,-.08,2.62,3.22,'ext')
for x in(0,W):
    pass
# vertical louvre screen over the bay above the pedestrian side, gives the facade its rhythm
for u in(0,1):
    for i in range(12):
        x=4.10+i*.158;x=x if u==0 else W-x;box(x-.02,x+.02,yf-.02,yf+.10,.0-.1,2.64,'teakv',.003) if False else None
