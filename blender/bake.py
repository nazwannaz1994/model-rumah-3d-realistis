import os,sys,time,numpy as np
D=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(D+'house.py').read());exec(open(D+'trees.py').read())
K=float(sys.argv[1]);SPP=int(sys.argv[2]);WHICH=sys.argv[3].split(',')
t0=time.time()
src=open(D+'street.py').read()
i=src.index('def world(');j=src.index('def cam(');exec(src[i:j])
use('ground')
def grid(x0,x1,y0,y1,z,m):rect(x0,x1,y0,y1,z,m,.02)
g=9
grid(-g,W+g,-7.7,-6.1,-.16,'grass');grid(-g,W+g,-8.05,-7.7,-.10,'concrete');grid(-g,W+g,-13,-8.05,-.24,'asphalt');grid(-g,-.0,-6.1,Y+3.05,-.17,'grass');grid(W,W+g,-6.1,Y+3.05,-.17,'grass');grid(-g,W+g,Y+3.05,Y+8,-.17,'grass')
for a in(0,2*X-3.72):grid(a,a+3.72,-8.0,-6.1,-.13,'concrete')
for q in range(-2,6):grid(q*4,q*4+2,-11.7,-11.6,-.236,'line')
def join(name,obs):
    b=bmesh.new();ms=[];ix={}
    for o in obs:
        me=o.data;mp=[]
        for k in me.materials:
            if k.name not in ix:ix[k.name]=len(ms);ms.append(k)
            mp.append(ix[k.name])
        n0=len(b.faces);tmp=me.copy();tmp.transform(o.matrix_world)
        idx=np.zeros(len(tmp.polygons),'i');tmp.polygons.foreach_get('material_index',idx);tmp.polygons.foreach_set('material_index',np.array(mp,'i')[idx])
        b.from_mesh(tmp);bpy.data.meshes.remove(tmp)
    me=bpy.data.meshes.new(name);
    for k in ms:me.materials.append(k)
    b.to_mesh(me);b.free();o=bpy.data.objects.new(name,me);S.collection.objects.link(o);return o
def leafy(o):return o.data.materials[0].name=='leaf' or o.name.startswith('plant')
G={'main':[o for n in('shell','furn','ext') for o in coll(n).objects if not leafy(o)],
 'roof':[o for n in('roof','ceil') for o in coll(n).objects if not o.name.startswith('tiles') and 'rooftile' not in o.data.materials],
 'ground':list(coll('ground').objects),
 'tiles':[o for o in coll('roof').objects if 'rooftile' in o.data.materials],
 'foliage':[o for n in('furn','ext') for o in coll(n).objects if leafy(o)]}
sheer=[]
J={k:join(k,v) for k,v in G.items()}
for n in list(cols):
    for o in list(coll(n).objects):bpy.data.objects.remove(o)
RES={'main':4096,'roof':2048,'ground':1024}
for k in RES:
    o=J[k];me=o.data;u=me.uv_layers.new(name='LightUV');me.uv_layers.active=u
    bpy.context.view_layer.objects.active=o;[q.select_set(q==o) for q in S.objects]
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=R(66),island_margin=0,margin_method='SCALED',area_weight=0)
    bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(margin=2.5/RES[k],margin_method='FRACTION',rotate=True,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT')
    uv=np.zeros(len(me.loops)*2,'f');me.uv_layers['LightUV'].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
    A=sum(abs(sum(uv[a][0]*uv[b][1]-uv[b][0]*uv[a][1] for a,b in zip(p.loop_indices,list(p.loop_indices)[1:]+[p.loop_indices[0]])))/2 for p in me.polygons)
    print(k,'polys',len(me.polygons),'area',round(sum(p.area for p in me.polygons)),'fill',round(A,2),round(time.time()-t0),flush=True)
print({k:len(o.data.polygons) for k,o in J.items()})
if 'export' in WHICH:
    for o in J.values():
        if 'UVMap' in o.data.uv_layers:o.data.uv_layers['UVMap'].active_render=True
        o.data.uv_layers.active=o.data.uv_layers['UVMap']
    for n in('frost','sheer','glass'):mats[n].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=dict(frost=.55,sheer=.6,glass=.16)[n]
    for im in bpy.data.images:
        if im.size[0]>768 and 'leaf' not in im.name:im.scale(768,768)
    for k in J['foliage'].data.materials:
        if k.name=='leaf':continue
        t=k.node_tree;l=t.nodes['Principled BSDF'].inputs['Base Color'];col0=tuple(l.default_value);im=None
        st=[q.from_node for q in l.links]
        while st:
            n=st.pop(0)
            if n.type=='TEX_IMAGE':im=n.image;break
            st+=[e.from_node for i_ in n.inputs for e in i_.links]
        print('PLANT',k.name,im and (im.name,im.channels,tuple(im.size)))
        t.nodes.clear();p=t.nodes.new('ShaderNodeBsdfPrincipled');o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(p.outputs[0],o.inputs[0]);p.inputs['Base Color'].default_value=col0;p.inputs['Roughness'].default_value=.6
        if im:n=t.nodes.new('ShaderNodeTexImage');n.image=im;t.links.new(n.outputs[0],p.inputs['Base Color'])
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.gltf(filepath=D+'out/raw.glb',use_selection=True,export_image_format='WEBP',export_image_quality=82,export_apply=False,export_yup=True,export_tangents=False)
    sys.exit()
glassy();leaftrans();world(38,215);lights(7)
S.render.engine='CYCLES';c=S.cycles;c.samples=SPP;c.use_adaptive_sampling=False;c.max_bounces=7;c.diffuse_bounces=5;c.transparent_max_bounces=16;c.sample_clamp_indirect=8;c.caustics_reflective=c.caustics_refractive=False
bk=S.render.bake;bk.use_pass_direct=True;bk.use_pass_indirect=True;bk.use_pass_color=False;bk.margin=4
for k in WHICH:
    r=int(RES[k]*K);im=bpy.data.images.new('LM_'+k,r,r,float_buffer=True,alpha=False);im.colorspace_settings.name='Linear Rec.709'
    o=J[k]
    for m in o.data.materials:
        t=m.node_tree;n=t.nodes.new('ShaderNodeTexImage');n.image=im;uvn=t.nodes.new('ShaderNodeUVMap');uvn.uv_map='LightUV';t.links.new(uvn.outputs[0],n.inputs[0]);t.nodes.active=n
        # base textures must keep reading the first UV set
        for q in t.nodes:
            if q.type=='TEX_IMAGE' and q!=n and not q.inputs[0].links:
                a=t.nodes.new('ShaderNodeUVMap');a.uv_map='UVMap';t.links.new(a.outputs[0],q.inputs[0])
            if q.type=='NORMAL_MAP':q.uv_map='UVMap'
    bpy.context.view_layer.objects.active=o;[q.select_set(q==o) for q in S.objects]
    t1=time.time();bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},use_clear=True,margin=4,uv_layer='LightUV')
    a=np.empty(r*r*4,'f');im.pixels.foreach_get(a);a=a.reshape(r,r,4)[...,:3];np.save(D+f'out/lm_{k}.npy',a.astype('f2'));print('BAKED',k,r,round(time.time()-t1),[round(float(np.percentile(a.max(-1),p)),3) for p in(5,25,50,75,95,99)],flush=True)
