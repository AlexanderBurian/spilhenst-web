"""Shared kit for the SPILHENST scenes. Usage: blender -b --factory-startup -P lab.py -- <out.png> <scene> <width> <samples> [t]"""
import bpy, math, sys, time, random
from mathutils import Vector, noise, Matrix
A=sys.argv[sys.argv.index("--")+1:]; OUT,SCENE,W,SM=A[0],A[1],int(A[2]),int(A[3]); T=float(A[4]) if len(A)>4 else 0.0
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; random.seed(7); link=sc.collection.objects.link
FOG=None
def material(n,build):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new("ShaderNodeOutputMaterial"); s=build(t)
    if FOG:
        c,a,b=FOG; cam=t.nodes.new("ShaderNodeCameraData"); r=t.nodes.new("ShaderNodeMapRange"); r.inputs[1].default_value=a; r.inputs[2].default_value=b; r.interpolation_type="SMOOTHSTEP"
        e=t.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=(*c,1); x=t.nodes.new("ShaderNodeMixShader"); t.links.new(cam.outputs["View Distance"],r.inputs[0]); t.links.new(r.outputs[0],x.inputs[0]); t.links.new(s,x.inputs[1]); t.links.new(e.outputs[0],x.inputs[2]); s=x.outputs[0]
    t.links.new(s,o.inputs[0]); return m
def solid(n,c,rough=.3,metal=0,coat=0,emit=0):
    def f(t):
        b=t.nodes.new("ShaderNodeBsdfPrincipled"); b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal; b.inputs["Coat Weight"].default_value=coat
        if emit: b.inputs["Emission Color"].default_value=(*c,1); b.inputs["Emission Strength"].default_value=emit
        return b.outputs[0]
    return material(n,f)
def glow(n,c,s): 
    def f(t): e=t.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=s; return e.outputs[0]
    return material(n,f)
def scan(n,dark,light,p=1.6,ao=.5,grain=0,clear=0,lo=.45,hi=1.4):
    """Electron microscope look: edges bright, faces dark. clear>0 lets the middle show what is inside."""
    def f(t):
        N=t.nodes.new; L=t.links.new; w=N("ShaderNodeLayerWeight"); w.inputs[0].default_value=.5; q=N("ShaderNodeMath"); q.operation="POWER"; q.inputs[1].default_value=p; L(w.outputs["Facing"],q.inputs[0]); k=q.outputs[0]
        m=N("ShaderNodeMix"); m.data_type="RGBA"; m.inputs[6].default_value=(*dark,1); m.inputs[7].default_value=(*light,1); L(k,m.inputs[0]); c=m.outputs[2]
        if grain:
            z=N("ShaderNodeTexNoise"); z.inputs["Scale"].default_value=grain; z.inputs["Detail"].default_value=6; ge=N("ShaderNodeNewGeometry"); L(ge.outputs["Position"],z.inputs["Vector"]); r=N("ShaderNodeMapRange"); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=lo; r.inputs[4].default_value=hi; L(z.outputs[0],r.inputs[0]); g=N("ShaderNodeVectorMath"); g.operation="SCALE"; L(c,g.inputs[0]); L(r.outputs[0],g.inputs["Scale"]); c=g.outputs[0]
        e=N("ShaderNodeEmission"); L(c,e.inputs[0])
        if ao: a=N("ShaderNodeAmbientOcclusion"); a.inputs["Distance"].default_value=ao; a.samples=6; h=N("ShaderNodeMath"); h.operation="POWER"; h.inputs[1].default_value=1.7; L(a.outputs["AO"],h.inputs[0]); L(h.outputs[0],e.inputs[1])
        if not clear: return e.outputs[0]
        tr=N("ShaderNodeBsdfTransparent"); x=N("ShaderNodeMixShader"); r=N("ShaderNodeMapRange"); r.inputs[3].default_value=1-clear; L(k,r.inputs[0]); L(r.outputs[0],x.inputs[0]); L(tr.outputs[0],x.inputs[1]); L(e.outputs[0],x.inputs[2]); return x.outputs[0]
    return material(n,f)
def tube(pts,rad,m,cyc=False,res=5,radii=None):
    c=bpy.data.curves.new("c","CURVE"); c.dimensions="3D"; c.bevel_depth=rad; c.bevel_resolution=res; c.use_fill_caps=True; s=c.splines.new("POLY"); s.points.add(len(pts)-1)
    for i,(p,q) in enumerate(zip(s.points,pts)):
        p.co=(*q,1)
        if radii: p.radius=radii[i]
    s.use_cyclic_u=cyc; s.use_smooth=True; o=bpy.data.objects.new("c",c); c.materials.append(m); link(o); return o
def smooth(P,R,n=60):
    """Points and radii on a soft curve through a few hand-set stations."""
    o,q=[],[]
    for i in range(n+1):
        u=i/n*(len(P)-1); k=min(int(u),len(P)-2); f=u-k; f=f*f*(3-2*f); o.append(Vector(P[k]).lerp(Vector(P[k+1]),u-k)); q.append(R[k]+(R[k+1]-R[k])*f)
    return o,q
def many(lines,rad,m,res=2,taper=None):
    c=bpy.data.curves.new("c","CURVE"); c.dimensions="3D"; c.bevel_depth=rad; c.bevel_resolution=res; c.use_fill_caps=True; c.materials.append(m)
    for pts in lines:
        s=c.splines.new("POLY"); s.points.add(len(pts)-1); s.use_smooth=True
        for i,(p,q) in enumerate(zip(s.points,pts)): p.co=(*q,1); p.radius=taper(i/(len(pts)-1)) if taper else 1
    link(bpy.data.objects.new("c",c))
def ball(m,r=1,sub=4,loc=(0,0,0),shape=None):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=loc); o=bpy.context.object
    if shape:
        for v in o.data.vertices: v.co=shape(v.co)
    o.data.materials.append(m); o.data.shade_smooth(); return o
def swarm(pts,r,m,sub=3):
    me=bpy.data.meshes.new("p"); me.from_pydata([tuple(p) for p in pts],[],[]); o=bpy.data.objects.new("p",me); link(o); b=ball(m,r,sub); b.parent=o; o.instance_type="VERTS"; o.show_instancer_for_render=False
def area(loc,to,e,sx,sy,col=(1,1,1)):
    l=bpy.data.lights.new("l","AREA"); l.energy=e; l.shape="RECTANGLE"; l.size=sx; l.size_y=sy; l.color=col; o=bpy.data.objects.new("l",l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); link(o); return o
def camera(loc,to,lens,f=None,focus=None,roll=0):
    c=bpy.data.cameras.new("cam"); c.lens=lens; o=bpy.data.objects.new("cam",c); o.location=loc; q=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y"); o.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,"Z")).to_euler(); link(o); sc.camera=o
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=(Vector(focus or to)-Vector(loc)).length
def world(c,s=1):
    w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes["Background"]; b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=s
def box(loc,size,m,bevel=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=size; bpy.ops.object.transform_apply(location=False,rotation=False); o.data.materials.append(m)
    if bevel: b=o.modifiers.new("b","BEVEL"); b.width=bevel; b.segments=2
    return o
def cyl(loc,r,h,m,seg=64,ends=True):
    bpy.ops.mesh.primitive_cylinder_add(vertices=seg,radius=r,depth=h,location=loc,end_fill_type="NGON" if ends else "NOTHING"); o=bpy.context.object; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    if ends: b=o.modifiers.new("b","BEVEL"); b.width=min(.03,h*.2); b.segments=2; b.limit_method="ANGLE"
    return o
def helix(axis,rad,turns,n,strand,rung,ms,mr,phase=0,per=10,hot=None,mh=None):
    """A double helix along any axis function axis(u)->point, u from 0 to 1."""
    def frame(u):
        p=axis(u); d=(axis(min(1,u+1e-3))-axis(max(0,u-1e-3))).normalized(); a=d.cross(Vector((.13,.2,.97))).normalized(); return p,a,d.cross(a)
    def at(u,ph): p,a,b=frame(u); k=2*math.pi*turns*u+ph+phase; return p+rad*(math.cos(k)*a+math.sin(k)*b)
    for ph in (0,2.45): tube([at(i/n,ph) for i in range(n+1)],strand,ms)
    N=int(turns*per); A_,B_=[],[]
    for i in range(N+1): u=i/N; (B_ if hot and hot[0]<u<hot[1] else A_).append([at(u,0),at(u,2.45)])
    many(A_,rung,mr,3)
    if B_: many(B_,rung*1.25,mh,3)
def fbm(p,s,o=4):
    v=0;a=1
    for _ in range(o): v+=a*noise.noise(p*s); s*=2.1; a*=.5
    return v
exec(open(__file__.replace("lab.py","scenes.py"),encoding="utf-8").read())
t0=time.time(); globals()["scene_"+SCENE]()
sc.render.engine="CYCLES"; c=sc.cycles; c.device="CPU"; c.samples=SM; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.max_bounces=6; c.transparent_max_bounces=16; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4
sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"
sc.render.image_settings.file_format="PNG"; sc.render.resolution_x=W; sc.render.resolution_y=round(W*9/16/2)*2; sc.render.filepath=OUT; b=time.time()-t0; t1=time.time(); bpy.ops.render.render(write_still=True); print("TIME",SCENE,"build",round(b,1),"render",round(time.time()-t1,1),flush=True)
