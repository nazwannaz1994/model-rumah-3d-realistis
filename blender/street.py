glassy();leaftrans()
import numpy as np
use('street')
rect(-60,72,-7.7,-6.1,-.16,'grass',.05);rect(-60,72,-8.05,-7.7,-.10,'concrete',.3);rect(-60,72,-15.2,-8.05,-.24,'asphalt',.05)
rect(-60,72,-15.5,-15.2,-.10,'concrete',.3);rect(-60,72,-60,-15.5,-.16,'grass',.05);rect(-60,72,Y+3.05,70,-.2,'grass',.05)
for u in range(-4,8):
    a=u*2*X
    for q in(0,2*X-3.72):rect(a+q+.0,a+q+3.72,-8.0,-6.1,-.13,'concrete',.04)
for i in range(-15,18):rect(i*4,i*4+2,-11.7,-11.6,-.236,'line',.002)
tree(-6.6,-7.0,-.16,5.4,11);tree(18.6,-6.9,-.16,5.3,17)
T0=[coll('street').objects]
use('proto')
for i in range(2):tree(0,0,0,9,40+i,.8) if i==0 else None
pro=list(coll('proto').objects)
S.collection.children.unlink(coll('proto'))
rr=random.Random(5)
def inst(c,loc,rz=0,s=1):
    e=bpy.data.objects.new('i',None);e.instance_type='COLLECTION';e.instance_collection=c;e.location=loc;e.rotation_euler[2]=rz;e.scale=(s,s,s);coll('street').objects.link(e);return e
for i in range(26):inst(coll('proto'),(rr.uniform(-55,65),rr.uniform(22,38),-.5),rr.uniform(0,6),rr.uniform(.7,1.15))
for i in range(22):inst(coll('proto'),(rr.uniform(-50,62),rr.uniform(-34,-21),-.3),rr.uniform(0,6),rr.uniform(.7,1.1))
nb=bpy.data.collections.new('nb')
for n in('shell','roof','ceil','ext'):nb.children.link(coll(n))
rect(-60,72,Y+3.05,Y+9,-.19,'asphalt',.02)
for k in(-2,-1,0,1,2,3):inst(nb,(k*2*X,2*Y+12.1,0),pi)
NB=[inst(nb,(k*2*X,0,0)) for k in(-2,-1,1,2)]
# grass blades near the camera
def blades(x0,x1,y0,y1,z,n,h=.07):
    g=np.random.default_rng(3);p=g.uniform((x0,y0),(x1,y1),(n,2));a=g.uniform(0,2*pi,n);hh=h*g.uniform(.5,1.3,n);w=.0035;l=g.normal(0,.35,(n,2))*hh[:,None]
    v=np.zeros((n,3,3));dx=np.stack([np.cos(a),np.sin(a)],1)*w;v[:,0,:2]=p-dx;v[:,1,:2]=p+dx;v[:,2,:2]=p+l;v[:,:2,2]=z;v[:,2,2]=z+hh
    me=bpy.data.meshes.new('bl');me.from_pydata(v.reshape(-1,3).tolist(),[],np.arange(n*3).reshape(-1,3).tolist());me.materials.append(mats['blade']);o=bpy.data.objects.new('bl',me);coll('street').objects.link(o)
mat('blade',hx('5d7f33'),.6)
for x0,x1 in((3.72,8.48),(-8.4,-3.8),(15.9,20.6)):blades(x0,x1,-7.7,-6.12,-.16,60000)
# world: physical sky + procedural clouds
def world(el,az,st=1,cloud=1):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new
    s=N('ShaderNodeTexSky');s.sky_type='MULTIPLE_SCATTERING';s.sun_elevation=R(el);s.sun_rotation=R(az);s.sun_size=R(.9);s.sun_intensity=.75;s.aerosol_density=1.1
    c=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');L(c.outputs['Generated'],sp.inputs[0]);mx=N('ShaderNodeMath');mx.operation='ADD';L(sp.outputs[2],mx.inputs[0]);mx.inputs[1].default_value=.13
    dv=N('ShaderNodeVectorMath');dv.operation='DIVIDE';cb=N('ShaderNodeCombineXYZ');[L(mx.outputs[0],cb.inputs[i]) for i in range(3)];L(c.outputs['Generated'],dv.inputs[0]);L(cb.outputs[0],dv.inputs[1])
    n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.15;n.inputs['Detail'].default_value=11;n.inputs['Roughness'].default_value=.56;n.inputs['Distortion'].default_value=.25;L(dv.outputs[0],n.inputs['Vector'])
    r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.50;r.color_ramp.elements[1].position=.72;r.color_ramp.elements[1].color=(.8*cloud,)*3+(1,);L(n.outputs[0],r.inputs[0])
    x=N('ShaderNodeMix');x.data_type='RGBA';L(r.outputs[0],x.inputs[0]);L(s.outputs[0],x.inputs[6]);v=N('ShaderNodeVectorMath');v.operation='SCALE'
    # clouds: near-white scaled to local sky luminance
    bw=N('ShaderNodeRGBToBW');L(s.outputs[0],bw.inputs[0]);mm=N('ShaderNodeMath');mm.operation='MULTIPLY_ADD';L(bw.outputs[0],mm.inputs[0]);mm.inputs[1].default_value=1.5;mm.inputs[2].default_value=.0;mn=N('ShaderNodeMath');mn.operation='MINIMUM';L(mm.outputs[0],mn.inputs[0]);mn.inputs[1].default_value=9
    cc=N('ShaderNodeCombineColor');[L(mn.outputs[0],cc.inputs[i]) for i in range(3)];L(cc.outputs[0],x.inputs[7])
    b=N('ShaderNodeBackground');b.inputs[1].default_value=st;L(x.outputs[2],b.inputs[0]);o=N('ShaderNodeOutputWorld');L(b.outputs[0],o.inputs[0]);return s
def lights(k):
    for u in(0,1):
        for x,y,sx,sy,p in((4.6,2.1,1.6,2.6,60),(4.6,5.5,1.6,2.4,55),(2.7,9.2,1.6,1.8,45),(5,9,1.2,2,30),(1.6,1.7,1.8,2,34),(1.6,6.4,1.8,2,30),(1.7,4.1,1.6,.7,20),(.75,9.4,.8,1.8,18),(3,-2.2,4,2.6,22)):
            l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=p*k;l.color=(1,.85,.68);o=bpy.data.objects.new('a',l);o.location=(x if u==0 else W-x,y,2.80 if y>0 else 2.66);o.visible_camera=False;o.visible_glossy=False;S.collection.objects.link(o)
def cam(p,tg,fov,shift=0):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=p;o.rotation_euler=(V(tg)-V(p)).to_track_quat('-Z','Y').to_euler();c.angle=R(fov);c.shift_y=shift;c.clip_start=.05;S.camera=o;return c
CAM={ # name:(pos,target,hfov,shift,exposure,lights,sun elev,az)
'depan':((2.2,-15.8,1.7),(6.6,0,1.7),64,.07,-3.2,3,38,215),
'hero':((-3.2,-14.6,5.6),(6.0,0,1.3),56,0,-3.35,3,38,215),
'malam':((2.2,-15.8,1.7),(6.6,0,1.7),64,.07,.55,.8,-3,250),
'living':((3.55,4.75,1.35),(4.95,.6,1.12),84,0,-.65,1.6,38,205),
'dining':((3.95,1.7,1.4),(4.85,6.9,1.15),76,0,-.65,1.6,38,205),
'dapur':((3.85,7.55,1.45),(2.2,10.1,1.2),84,0,-.45,1.6,38,205),
'master':((2.85,3.15,1.45),(.75,.75,.95),88,0,-.65,1.6,38,205),
'bilik1':((2.9,5.62,1.5),(.5,6.75,.85),92,0,-.45,1.6,38,205),
'bath1':((1.93,3.60,1.5),(1.25,4.85,1.15),104,0,-.35,1.7,38,205),
'atas':((6.1,-3.2,47),(6.1,3.55,0),27.5,0,-3.7,20,62,200),
}
def shot(n,px,spp,out,asp=16/9):
    if n=='atas':asp=1
    p,q,f,sh,ex,li,el,az=CAM[n];cam(p,q,f,sh);world(el,az,cloud=1);lights(li)
    S.render.engine='CYCLES';c=S.cycles;c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.015;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=9;c.diffuse_bounces=5;c.transparent_max_bounces=24;c.sample_clamp_indirect=6;c.caustics_reflective=False;c.caustics_refractive=False
    S.render.resolution_x=px;S.render.resolution_y=int(px/asp);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=ex
    if n=='atas':
        for k in('roof','ceil'):
            for o in coll(k).objects:o.hide_render=True
        for e in NB:e.hide_render=True
        rect(-60,0,-6.1,Y+3.05,-.17,'grass',.03);rect(W,72,-6.1,Y+3.05,-.17,'grass',.03)
        S.view_settings.exposure=ex
    S.render.image_settings.file_format='PNG';S.render.filepath=out;t=time.time();bpy.ops.render.render(write_still=True);print('DONE',n,round(time.time()-t),flush=True)
if __name__=='__main__' and len(sys.argv)>3:
    shot(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),D+'out/'+sys.argv[1]+'.png')
