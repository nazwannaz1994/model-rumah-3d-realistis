import os,sys
exec(open(os.path.dirname(os.path.abspath(__file__))+'/'+'render.py').read().split("if __name__")[0])
exec(open(D+'street.py').read().split("if __name__")[0]) if 'cam' not in globals() else None
for n in('shell','ceil','furn','ext','roof'):
    for o in coll(n).objects:o.hide_render=True
for e in list(coll('street').objects):
    if e.instance_type=='COLLECTION' and e.instance_collection.name=='nb':e.hide_render=True
    elif e.type=='MESH' and e.name.split('.')[0] in('foliage','tube','bl'):e.hide_render=True
world(38,215);c=cam((6.1,0,2.2),(6.1,-10,2.2),60);c.type='PANO';c.panorama_type='EQUIRECTANGULAR'
S.camera.rotation_euler=(pi/2,0,0)
S.render.engine='CYCLES';S.cycles.samples=8;S.cycles.use_denoising=True;S.cycles.transparent_max_bounces=16;S.render.resolution_x=3072;S.render.resolution_y=1536
S.render.image_settings.file_format='OPEN_EXR';S.render.filepath=D+'out/pano.exr';bpy.ops.render.render(write_still=True)
im=bpy.data.images.load(D+'out/pano.exr');import numpy as np;a=np.empty(3072*1536*4,'f');im.pixels.foreach_get(a);a=a.reshape(1536,3072,4)[::-1,:,:3];np.save(D+'out/pano.npy',a.astype('f2'))
print('PANO',[round(float(x),2) for x in np.percentile(a.max(-1),(5,25,50,75,95,99,99.9))])
