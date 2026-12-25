"""Moving shots with real volume. blender -b --factory-startup -P film.py -- <outdir> <scene> <width> <samples> <first,step,last>"""
import sys, os
L=__file__.replace("film.py","lab.py"); src=open(L,encoding="utf-8").read(); src=src[:src.index("t0=time.time()")]; me=__file__; __file__=L
FR=sys.argv[-1]; sys.argv=sys.argv[:-1]; exec(src); __file__=me
FPS,LAST=24,int(os.environ.get("LAST",120))  # how many frames the whole movement takes
def key(o,path,vals,idx=-1):
    for f,v in vals:
        if idx<0: setattr(o,path,v)
        else: getattr(o,path)[idx]=v
        o.keyframe_insert(path,index=idx,frame=f)
def curves(o):
    try: return [f for l in o.animation_data.action.layers for s in l.strips for b in s.channelbags for f in b.fcurves]
    except Exception: return list(o.animation_data.action.fcurves)
def straight(o):
    for f in curves(o):
        for k in f.keyframe_points: k.interpolation="LINEAR"
def empty(kids,loc=(0,0,0)):
    e=bpy.data.objects.new("e",None); link(e); e.location=loc
    for k in kids: k.parent=e
    return e
def made(f):
    a=set(bpy.data.objects); f(); return [o for o in bpy.data.objects if o not in a and o.parent is None]
def dust(size,loc,dens,lo,hi,scale,g,drift,evolve,col=(1,1,1),glowing=.50):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=size
    m=bpy.data.materials.new("dust"); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; K=t.links.new
    out=N("ShaderNodeOutputMaterial"); v=N("ShaderNodeVolumePrincipled"); v.inputs["Color"].default_value=(*col,1); v.inputs["Anisotropy"].default_value=g
    ge=N("ShaderNodeNewGeometry"); mp=N("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1,1,1.9)
    z=N("ShaderNodeTexNoise"); z.noise_dimensions="4D"; z.inputs["Scale"].default_value=scale; z.inputs["Detail"].default_value=5; z.inputs["Roughness"].default_value=.60; z.inputs["Distortion"].default_value=.55
    r=N("ShaderNodeMapRange"); r.interpolation_type="SMOOTHSTEP"; r.inputs[1].default_value=lo; r.inputs[2].default_value=hi; r.inputs[3].default_value=0; r.inputs[4].default_value=1
    mu=N("ShaderNodeMath"); mu.operation="MULTIPLY_ADD"
    K(ge.outputs["Position"],mp.inputs["Vector"]); K(mp.outputs[0],z.inputs["Vector"]); K(z.outputs[0],r.inputs[0]); K(r.outputs[0],mu.inputs[0]); K(mu.outputs[0],v.inputs["Density"])
    xyz=N("ShaderNodeSeparateXYZ"); K(ge.outputs["Position"],xyz.inputs[0]); q=N("ShaderNodeVectorMath"); q.operation="DOT_PRODUCT"; q.inputs[1].default_value=(.040,.0,.085); K(ge.outputs["Position"],q.inputs[0]); w=N("ShaderNodeMapRange"); w.interpolation_type="SMOOTHSTEP"; w.inputs[1].default_value=-.55; w.inputs[2].default_value=.95; w.inputs[3].default_value=.012; w.inputs[4].default_value=1; K(q.outputs["Value"],w.inputs[0])
    y=N("ShaderNodeMath"); y.operation="MULTIPLY"; K(w.outputs[0],y.inputs[0]); K(mu.outputs[0],y.inputs[1]); y2=N("ShaderNodeMath"); y2.operation="MULTIPLY"; y2.inputs[1].default_value=glowing; K(y.outputs[0],y2.inputs[0]); 
    of=N("ShaderNodeVectorMath"); of.operation="ADD"; of.inputs[1].default_value=(.85,.9,1.9); K(mp.outputs[0],of.inputs[0]); z2=N("ShaderNodeTexNoise"); z2.noise_dimensions="4D"
    for q in ("Scale","Detail","Roughness","Distortion"): z2.inputs[q].default_value=z.inputs[q].default_value
    K(of.outputs[0],z2.inputs["Vector"]); df=N("ShaderNodeMath"); df.operation="SUBTRACT"; K(z.outputs[0],df.inputs[0]); K(z2.outputs[0],df.inputs[1]); li=N("ShaderNodeMapRange"); li.interpolation_type="SMOOTHSTEP"; li.inputs[1].default_value=-.13; li.inputs[2].default_value=.15; li.inputs[3].default_value=.10; li.inputs[4].default_value=1.75; K(df.outputs[0],li.inputs[0]); y3=N("ShaderNodeMath"); y3.operation="MULTIPLY"; K(y2.outputs[0],y3.inputs[0]); K(li.outputs[0],y3.inputs[1]); K(y3.outputs[0],v.inputs["Emission Strength"]); v.inputs["Emission Color"].default_value=(1,.255,.034,1); K(v.outputs[0],out.inputs["Volume"]); o.data.materials.append(m)
    for f,d in dens:
        mu.inputs[1].default_value=d; mu.inputs[2].default_value=d*.10
        mu.inputs[1].keyframe_insert("default_value",frame=f); mu.inputs[2].keyframe_insert("default_value",frame=f)
    for f,k in ((0,0),(LAST,1)):
        mp.inputs["Location"].default_value=tuple(c*k for c in drift); mp.inputs["Location"].keyframe_insert("default_value",frame=f)
        z.inputs["W"].default_value=3+evolve*k; z.inputs["W"].keyframe_insert("default_value",frame=f); z2.inputs["W"].default_value=3+evolve*k; z2.inputs["W"].keyframe_insert("default_value",frame=f)
    straight(t); return o
def film_dust():
    world((.0010,.0006,.0004)); k=solid("k",(.020,.019,.018),.34,.25,.35); kk=solid("kk",(.012,.012,.012),.42,.1,.25)
    # the molecule: a long screw with one bead for every phosphate
    turns,Lx,R=7,30,1.25; n=turns*11; pt=lambda u,ph:Vector((Lx*(u-.5),R*math.cos(2*math.pi*turns*u+ph),R*math.sin(2*math.pi*turns*u+ph)))
    def build():
        for ph in (0,2.45): tube([pt(i/560,ph) for i in range(561)],.17,k,res=6); swarm([pt((i+.5)/n,ph) for i in range(n)],.255,k,3)
        many([[pt((i+.5)/n,0),pt((i+.5)/n,2.45)] for i in range(n)],.095,k,3); swarm([(pt((i+.5)/n,0)*(1-f)+pt((i+.5)/n,2.45)*f) for i in range(n) for f in (.3,.5,.7)],.15,k,2)
    mol=empty(made(build)); key(mol,"rotation_euler",((0,0),(LAST,.95)),0); straight(mol)
    # the reader: a protein that slides along it
    def reader():
        P=[]; lob=((0,.2,1.75,1.55),(.5,-.3,-1.7,1.45),(-.9,1.35,.2,1.35),(.7,1.5,.4,1.15),(-.6,-.9,1.9,1.0))
        while len(P)<7600:
            p=Vector((random.uniform(-2.6,2.6),random.uniform(-2.2,3),random.uniform(-3.4,3.5))); d=min((p-Vector(l[:3])).length-l[3]*(1+.24*noise.noise(p*1.1)) for l in lob)
            if abs(d)<.07 and math.hypot(p.y,p.z)>1.62: P.append(p)
        swarm(P[:4400],.150,kk,2); swarm(P[4400:6200],.205,kk,3)
    rd=empty(made(reader))
    key(rd,"location",((0,1.2),(LAST,4.0)),0); straight(rd)
    rig=empty([mol,rd]); rig.rotation_euler=(0,math.radians(13),math.radians(-37)); key(rig,"location",((0,(-1.4,6.2,.2)),(LAST,(.3,1.9,-.15))))
    # low sun behind the cloud, upper right
    area((9,27,21),(1,2,0),30000,8,6,(1,.28,.048)); area((13,6,7),(2,1,0),2300,.5,5,(1,.50,.18)); area((-15,18,2),(0,6,0),500,6,6,(1,.26,.05))
    dust((46,34,24),(0,9,0),((0,1.9),(20,1.35),(46,.40),(78,.15),(LAST,.095)),.41,.61,.205,.50,(-2.6,.9,.6),.85,(1,.93,.86))
    gr=glow("gr",(1,.42,.11),1.1)
    for q,(n_,r,y0,y1) in enumerate(((2600,.0042,-10,-5),(2600,.0075,-8,1),(1500,.012,-3,8))):
        w=empty(made(lambda:swarm([Vector((random.uniform(-9,9),random.uniform(y0,y1),random.uniform(-6,6))) for _ in range(n_)],r,gr,2))); key(w,"location",((0,(1.2+.5*q,0,-.5)),(LAST,(-1.6-.9*q,.2,.7+.2*q)))); straight(w); key(w,"rotation_euler",((0,0),(LAST,.10+.05*q)),1); straight(w)
    camera((-1.0,-12.5,-.5),(.5,0,.1),30,1.6,(1.6,-2.4,0)); key(sc.camera,"location",((0,(-1.3,-12.9,-.7)),(LAST,(-.5,-11.7,-.35))))
def fog(size,loc,dens,drift,evolve,sun,reach,scale=.085,lo=.36,hi=.72,floor=.25,g=.35,ember=(1,.44,.15),power=1.0):
    """Weather, not particles: slow banks of haze, lit from one place and black away from it."""
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=size
    m=bpy.data.materials.new("fog"); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; K=t.links.new
    def math_(op,a,b): n=N("ShaderNodeMath"); n.operation=op; [K(v,n.inputs[i]) if hasattr(v,"links") else setattr(n.inputs[i],"default_value",v) for i,v in enumerate((a,b))]; return n
    def span(v,a,b,c,d):
        n=N("ShaderNodeMapRange"); n.interpolation_type="SMOOTHSTEP"; K(v,n.inputs[0]); [setattr(n.inputs[i+1],"default_value",q) for i,q in enumerate((a,b,c,d))]; return n.outputs[0]
    ge=N("ShaderNodeNewGeometry"); mp=N("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1,1,1.55); K(ge.outputs["Position"],mp.inputs["Vector"])
    warp=N("ShaderNodeTexNoise"); warp.noise_dimensions="4D"; warp.inputs["Scale"].default_value=scale*.8; warp.inputs["Detail"].default_value=2; K(mp.outputs[0],warp.inputs["Vector"])
    sc_=N("ShaderNodeVectorMath"); sc_.operation="SCALE"; sc_.inputs["Scale"].default_value=6.5; K(warp.outputs["Color"],sc_.inputs[0]); ad=N("ShaderNodeVectorMath"); ad.operation="ADD"; K(mp.outputs[0],ad.inputs[0]); K(sc_.outputs[0],ad.inputs[1])
    def bank(shift):
        q=N("ShaderNodeVectorMath"); q.operation="ADD"; q.inputs[1].default_value=shift; K(ad.outputs[0],q.inputs[0]); z=N("ShaderNodeTexNoise"); z.noise_dimensions="4D"; z.inputs["Scale"].default_value=scale; z.inputs["Detail"].default_value=7; z.inputs["Roughness"].default_value=.47; K(q.outputs[0],z.inputs["Vector"]); return z
    z=bank((0,0,0)); z2=bank((1.5,.6,2.6)); d=span(z.outputs[0],lo,hi,floor,1); amt=math_("MULTIPLY",d,1.0)
    v=N("ShaderNodeVolumePrincipled"); v.inputs["Color"].default_value=(1,.86,.72,1); v.inputs["Anisotropy"].default_value=g; K(amt.outputs[0],v.inputs["Density"])
    far=N("ShaderNodeVectorMath"); far.operation="DISTANCE"; far.inputs[1].default_value=sun; K(ge.outputs["Position"],far.inputs[0]); near=span(far.outputs["Value"],0,reach,1,0); near=math_("POWER",near,2.1).outputs[0]
    lit=span(math_("SUBTRACT",z.outputs[0],z2.outputs[0]).outputs[0],-.16,.17,.16,1.5)
    e=math_("MULTIPLY",math_("MULTIPLY",near,lit).outputs[0],math_("MULTIPLY",amt.outputs[0],power).outputs[0]); K(e.outputs[0],v.inputs["Emission Strength"])
    ra=N("ShaderNodeValToRGB"); ra.color_ramp.elements[0].color=(.62,.17,.045,1); ra.color_ramp.elements[1].color=(*ember,1); K(near,ra.inputs[0]); K(ra.outputs[0],v.inputs["Emission Color"])
    out=N("ShaderNodeOutputMaterial"); K(v.outputs[0],out.inputs["Volume"]); o.data.materials.append(m)
    for f,q in dens: amt.inputs[1].default_value=q; amt.inputs[1].keyframe_insert("default_value",frame=f)
    for f,k in ((0,0),(LAST,1)):
        mp.inputs["Location"].default_value=tuple(c*k for c in drift); mp.inputs["Location"].keyframe_insert("default_value",frame=f)
        for n in (z,z2,warp): n.inputs["W"].default_value=7.3+evolve*k; n.inputs["W"].keyframe_insert("default_value",frame=f)
    straight(t); return o
def ribbon(f,n,w,th,m,seg=20):
    """A strand with a flat, rounded section. f(u) gives the centre, the outward and the sideways direction."""
    V=[];F=[]
    for i in range(n+1):
        c,o_,b_=f(i/n)
        for j in range(seg): a=2*math.pi*j/seg; ca,sa=math.cos(a),math.sin(a); V.append(c+b_*(w*math.copysign(abs(ca)**.75,ca))+o_*(th*math.copysign(abs(sa)**.75,sa)))
    for i in range(n):
        for j in range(seg): F.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j))
    q=bpy.data.meshes.new("r"); q.from_pydata([tuple(v) for v in V],[],F); q.materials.append(m); q.shade_smooth(); ob=bpy.data.objects.new("r",q); link(ob); return ob
def film_haze():
    world((.0004,.0003,.0002),1)
    def skin(t):
        b=t.nodes.new("ShaderNodeBsdfPrincipled"); b.inputs["Base Color"].default_value=(.014,.013,.012,1); b.inputs["Roughness"].default_value=.36; b.inputs["Metallic"].default_value=.25; z=t.nodes.new("ShaderNodeTexNoise"); z.inputs["Scale"].default_value=2.6; z.inputs["Detail"].default_value=9; z.inputs["Roughness"].default_value=.62; g=t.nodes.new("ShaderNodeTexCoord"); u=t.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value=.22; u.inputs["Distance"].default_value=.10; r=t.nodes.new("ShaderNodeMapRange"); r.inputs[3].default_value=.24; r.inputs[4].default_value=.62; t.links.new(g.outputs["Object"],z.inputs["Vector"]); t.links.new(z.outputs[0],u.inputs["Height"]); t.links.new(z.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs["Roughness"]); t.links.new(u.outputs[0],b.inputs["Normal"]); return b.outputs[0]
    m=material("skin",skin); R,turns,Lx=1.95,8,58; k=2*math.pi*turns
    def strand(ph):
        def f(u): a=k*u+ph; o_=Vector((0,math.cos(a),math.sin(a))); t_=Vector((Lx,-R*k*math.sin(a),R*k*math.cos(a))).normalized(); return Vector((Lx*(u-.5),0,0))+o_*R,o_,t_.cross(o_)
        return f
    def build():
        for ph in (0,2.35): ribbon(strand(ph),1400,.40,.17,m)
        n=int(turns*10.5)
        for i in range(n):
            u=(i+.5)/n; a,b=strand(0)(u)[0],strand(2.35)(u)[0]; mid=(a+b)/2
            for q,e in ((a,mid-(mid-a)*.05),(b,mid-(mid-b)*.05)): x=(e-q).normalized(); sd=x.cross(Vector((1,0,0))).normalized(); ribbon(lambda w,q=q,e=e,sd=sd:(q.lerp(e,w),sd,Vector((1,0,0))),10,.20,.075,m,14)
    mol=empty(made(build)); key(mol,"rotation_euler",((0,.35),(LAST,1.05)),0); straight(mol); rig=empty([mol]); rig.rotation_euler=(0,math.radians(19),math.radians(-26)); key(rig,"location",((0,(-1.2,7.0,-1.5)),(LAST,(-.1,3.6,-1.1))))
    sun=(7.5,17,9.5)
    area((6.5,13,10),(0,3,-1),5200,1.4,1.4,(1,.60,.30)); area((-13,15,6),(0,3,-1),500,3,3,(1,.45,.18))
    fog((64,34,36),(0,17,0),((0,.42),(55,.34),(LAST,.30)),(-3.0,1.0,.5),.50,sun,25,scale=.15,lo=.40,hi=.64,floor=.05,power=1.25)
    fog((40,11,24),(0,-4.0,0),((0,1.05),(30,.80),(62,.26),(LAST,.10)),(-5.4,.8,.9),.7,(5.5,3,5.5),19,scale=.20,lo=.41,hi=.63,floor=.02,power=1.7)
    camera((-.8,-16.5,-.6),(.5,2,.15),46,.13,(1.0,1.8,.6)); key(sc.camera,"location",((0,(-1.3,-17.2,-.9)),(LAST,(-.2,-15.4,-.35))))
CUBE=[(x,y,z) for x in (-.5,.5) for y in (-.5,.5) for z in (-.5,.5)]; SIDES=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def box(loc,size,m,bevel=.02):
    """The same block as in lab.py, made without operators: hundreds of them appear at once."""
    q=bpy.data.meshes.new("b"); q.from_pydata([(x*size[0],y*size[1],z*size[2]) for x,y,z in CUBE],[],SIDES); q.materials.append(m); o=bpy.data.objects.new("b",q); o.location=loc; link(o)
    if bevel: b=o.modifiers.new("b","BEVEL"); b.width=bevel; b.segments=2
    return o
def post(loc,r,h,m): return tube([Vector(loc)-Vector((0,0,h/2)),Vector(loc)+Vector((0,0,h/2))],r,m,res=3)
def film_campus():
    # headquarters as a drawing: a closed ring by the water at dusk, one lit arc
    world((.04,.05,.07),1); wt=sc.world.node_tree; bg=[n for n in wt.nodes if n.type=="BACKGROUND"][0]  # sky: ember at the horizon, slate above
    tc=wt.nodes.new("ShaderNodeTexCoord"); sx=wt.nodes.new("ShaderNodeSeparateXYZ"); cr=wt.nodes.new("ShaderNodeValToRGB"); wt.links.new(tc.outputs["Generated"],sx.inputs[0]); wt.links.new(sx.outputs["Z"],cr.inputs[0]); wt.links.new(cr.outputs[0],bg.inputs["Color"])
    cr.color_ramp.elements[0].position=.0; cr.color_ramp.elements[0].color=(.24,.115,.06,1); cr.color_ramp.elements[1].position=1; cr.color_ramp.elements[1].color=(.020,.034,.060,1); k_=cr.color_ramp.elements.new(.16); k_.color=(.10,.085,.085,1); k_=cr.color_ramp.elements.new(.40); k_.color=(.038,.060,.092,1)
    conc=solid("conc",(.13,.13,.13),.70); roof=solid("roof",(.026,.027,.030),.50,.45); fin=solid("fin",(.12,.125,.13),.30,.8); dk=solid("dk",(.010,.011,.012),.5); ground_=solid("gr",(.013,.016,.013),.95); road=solid("rd",(.040,.041,.043),.55); win=glow("win",(1,.80,.55),1.5); gold=glow("gold",(1,.46,.09),8); lampm=glow("lm",(1,.80,.52),60); num=glow("num",(.92,.95,1),1.35)
    tr=[solid("t%d"%i,c,.95) for i,c in enumerate(((.010,.034,.024),(.018,.046,.026),(.040,.050,.020)))]
    def sea(t):
        b=t.nodes.new("ShaderNodeBsdfPrincipled"); b.inputs["Base Color"].default_value=(.003,.014,.024,1); b.inputs["Roughness"].default_value=.10; z=t.nodes.new("ShaderNodeTexNoise"); z.inputs["Scale"].default_value=1.5; z.inputs["Detail"].default_value=6; g=t.nodes.new("ShaderNodeNewGeometry"); mp=t.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1,2.6,1); u=t.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value=.20; u.inputs["Distance"].default_value=.10; t.links.new(g.outputs["Position"],mp.inputs["Vector"]); t.links.new(mp.outputs[0],z.inputs["Vector"]); t.links.new(z.outputs[0],u.inputs["Height"]); t.links.new(u.outputs[0],b.inputs["Normal"]); return b.outputs[0]
    bpy.ops.mesh.primitive_plane_add(size=300,location=(0,60,-.32)); bpy.context.object.data.materials.append(material("sea",sea))
    shore=lambda a:12.75+(.5+2.2*max(0,math.sin(a)+.55))*(noise.noise(Vector((math.cos(a)*1.6,math.sin(a)*1.6,2)))+.35)+17*max(0,math.sin(a-.12)+.12)**1.3+.35*noise.noise(Vector((math.cos(a)*7,math.sin(a)*7,5)))
    n=220; me=bpy.data.meshes.new("land"); V=[(0,0,0)]+[(shore(2*math.pi*i/n)*math.cos(2*math.pi*i/n),shore(2*math.pi*i/n)*math.sin(2*math.pi*i/n),0) for i in range(n)]+[(1.03*shore(2*math.pi*i/n)*math.cos(2*math.pi*i/n),1.03*shore(2*math.pi*i/n)*math.sin(2*math.pi*i/n),-.5) for i in range(n)]
    me.from_pydata(V,[],[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n) for i in range(n)]); o=bpy.data.objects.new("land",me); link(o); me.materials.append(ground_)
    def arc(r0,r1,z0,z1,a0,a1,mt,k=6):
        P=[];Fc=[]
        for i in range(k+1):
            a=a0+(a1-a0)*i/k; c,q=math.cos(a),math.sin(a); P+=[(r0*c,r0*q,z0),(r1*c,r1*q,z0),(r1*c,r1*q,z1),(r0*c,r0*q,z1)]
        for i in range(k): b=4*i; Fc+=[(b+j,b+(j+1)%4,b+4+(j+1)%4,b+4+j) for j in range(4)]
        Fc+=[(3,2,1,0),(4*k,4*k+1,4*k+2,4*k+3)]; q=bpy.data.meshes.new("a"); q.from_pydata(P,[],Fc); q.materials.append(mt); ob=bpy.data.objects.new("a",q); link(ob); return ob
    TAU=2*math.pi; NB=20
    arc(7.0,10.2,0,.26,0,TAU,conc,160); arc(7.25,9.95,.26,1.16,0,TAU,dk,160); arc(6.9,10.35,1.16,1.34,0,TAU,roof,160); arc(11.0,12.0,.004,.03,0,TAU,road,160)
    for r0,r1 in ((7.24,7.26),(9.94,9.97)):
        for z0,z1 in ((.36,.62),(.76,1.04)): arc(r0,r1,z0,z1,0,TAU,win,160)
    for i in range(360):  # mullions
        a=TAU*i/360; c,q=math.cos(a),math.sin(a)
        for r in (7.2,10.0): b=box((r*c,r*q,.70),(.08,.022,.92),conc,0); b.rotation_euler.z=a
    for i in range(200): a=TAU*(i+.5)/200; b=box((8.62*math.cos(a),8.62*math.sin(a),1.36),(3.3,.022,.05),fin,0); b.rotation_euler.z=a
    g0,g1=-1.02,-.62; arc(8.3,8.95,1.36,1.47,g0,g1,gold,30); arc(9.96,9.99,.36,1.04,g0,g1,gold,30)
    for i in range(NB):  # blade walls with numbers, facing the water
        a=-math.pi/2+TAU*(i-4)/NB; c,q=math.cos(a),math.sin(a); b=box((10.75*c,10.75*q,.56),(1.25,.16,1.12),conc,.02); b.rotation_euler.z=a
        bpy.ops.object.text_add(location=(10.42*math.cos(a+.155),10.42*math.sin(a+.155),.70),rotation=(math.pi/2,0,a+.155+math.pi/2)); x=bpy.context.object; x.data.body="%02d"%(i+1); x.data.size=.62; x.data.extrude=.012; x.data.align_x="CENTER"; x.data.align_y="CENTER"; x.data.materials.append(num); b=box((10.36*math.cos(a+.155),10.36*math.sin(a+.155),.70),(.06,1.55,.90),dk,0); b.rotation_euler.z=a+.155
    for i in range(110):
        a=random.uniform(0,TAU); r=random.choice((7.7,8.6,9.4))+random.uniform(-.15,.15)
        if g0-.08<(a if a<math.pi else a-TAU)<g1+.08: continue
        b=box((r*math.cos(a),r*math.sin(a),1.40),(random.uniform(.10,.30),random.uniform(.07,.20),random.uniform(.05,.12)),random.choice((fin,dk,conc)),.01); b.rotation_euler.z=a
    for i in range(150): a=-math.pi/2+random.uniform(-1.5,1.5); r=random.uniform(11.15,11.85); b=box((r*math.cos(a),r*math.sin(a),.052),(.052,.115,.042),random.choice((dk,fin,roof)),.008); b.rotation_euler.z=a+random.choice((0,math.pi/2))
    # inner court, piers, lamps
    arc(0,5.4,.004,.02,0,TAU,road,90); arc(0,3.2,.02,.03,0,TAU,material("pool",sea),90)
    for a,l in ((-1.98,6),(-1.52,9),(-1.04,6.5)):
        b=box(((12.3+l/2)*math.cos(a),(12.3+l/2)*math.sin(a),-.14),(l,.46,.14),conc,.01); b.rotation_euler.z=a
        for k in range(int(l)): q=12.9+k; [post((q*math.cos(a)-w*math.sin(a),q*math.sin(a)+w*math.cos(a),-.25),.026,.6,dk) for w in (-.25,.25)]
        q=12.3+l; b=box((q*math.cos(a),q*math.sin(a),-.13),(1.0,2.2,.20),conc,.02); b.rotation_euler.z=a
    LP=[Vector((11.5*math.cos(TAU*i/40),11.5*math.sin(TAU*i/40),.38)) for i in range(40)]+[Vector(((13+k*1.5)*math.cos(a)-w*math.sin(a),(13+k*1.5)*math.sin(a)+w*math.cos(a),.16)) for a,l in ((-1.98,6),(-1.52,9),(-1.04,6.5)) for k in range(int(l/1.5)) for w in (-.19,.19)]+[Vector((5.0*math.cos(TAU*i/16),5.0*math.sin(TAU*i/16),.2)) for i in range(16)]
    swarm(LP,.011,lampm,2)
    for i in range(18):
        a=TAU*i/18; l=bpy.data.lights.new("p","POINT"); l.energy=42; l.color=(1,.76,.48); l.shadow_soft_size=.1; o=bpy.data.objects.new("p",l); o.location=(11.4*math.cos(a),11.4*math.sin(a),.9); link(o)
    # forest, thinning at the building
    T_=[[],[],[]]
    while sum(map(len,T_))<46000:
        a=random.uniform(0,TAU); r=36*math.sqrt(random.random()); s_=shore(a)
        if r>s_-.30 or (r>10 and r<13.4 and math.sin(a)<-.15) or r<12.7 and r>5.9: continue
        if r<5.9 and (r<3.5 or random.random()<.93): continue
        p=Vector((r*math.cos(a),r*math.sin(a),0))
        if noise.noise(p*.20)<-.30: continue
        T_[random.choice((0,0,1,1,2))].append(p)
    for i,pp in enumerate(T_):
        for w in range(3):
            sel=pp[w::3]; h=(.085,.115,.150)[w]; swarm([p+Vector((0,0,h*1.7)) for p in sel],h,tr[i],3); b=[o for o in bpy.data.objects if o.type=="MESH" and o.parent][-1]
            for v in b.data.vertices: q_=(v.co.z/h+1)/2; v.co=v.co*(1+.62*noise.noise(v.co*4.2/h+Vector((i,w,0)))); v.co.x*=1.25-.95*q_; v.co.y*=1.25-.95*q_; v.co.z*=2.0
    swarm([Vector((random.uniform(-110,110),random.uniform(96,150),random.uniform(-.9,.6))) for _ in range(6000)],1.1,tr[0],2)
    area((-34,150,20),(0,0,0),1500000,16,6,(1,.52,.25)); area((0,-10,46),(0,0,0),26000,50,50,(.50,.66,.95)); area((-30,-24,13),(0,0,0),9000,5,14,(.55,.72,1))
    for hx,hy,ha,hl in ((-3.4,-20.2,-1.75,2.6),(3.2,-22.2,-1.2,3.2),(9.2,-14.8,-.8,2.0)):  # work boats at the piers
        q=bpy.data.meshes.new("boat"); w=hl*.15; L_=hl/2; q.from_pydata([(-L_,-w,.0),(L_*.45,-w,.0),(L_,0,.05),(L_*.45,w,.0),(-L_,w,.0),(-L_*.94,-w*.7,-.34),(L_*.4,-w*.7,-.34),(L_*.8,0,-.34),(L_*.4,w*.7,-.34),(-L_*.94,w*.7,-.34)],[],[(4,3,2,1,0)[::-1]]+[(i,(i+1)%5,5+(i+1)%5,5+i) for i in range(5)]); q.materials.append(fin); ob=bpy.data.objects.new("boat",q); ob.location=(hx,hy,0); ob.rotation_euler.z=ha; link(ob)
        R=Matrix.Rotation(ha,3,"Z")
        for off,sz,mt in (((-L_*.35,0,.13),(hl*.26,w*1.3,.24),conc),((-L_*.35,0,.20),(hl*.265,w*1.33,.06),win),((-L_*.42,0,.36),(.03,.03,.34),dk)):
            b=box(R@Vector(off)+Vector((hx,hy,0)),sz,mt,0); b.rotation_euler.z=ha
        swarm([R@Vector((-L_*.42,0,.55))+Vector((hx,hy,0))],.028,lampm,2)
    dust((230,120,9),(0,76,3.6),((0,.19),(LAST,.19)),.43,.66,.045,.55,(-.35,.1,0),.12,(1,.95,.90),glowing=.010)
    v=dust((90,40,1.9),(0,-8,.75),((0,.15),(LAST,.15)),.47,.68,.085,.45,(-.30,.05,0),.12,(.90,.96,1),glowing=0)
    camera((13.5,-31,12.6),(.5,-.4,-.9),35); key(sc.camera,"location",((0,(14.4,-31.6,13.0)),(LAST,(11.4,-30.2,11.9))))
exec(open(__file__.replace("film.py","acts.py"),encoding="utf-8").read())
for part in ("views.py","stills.py","desk.py","machines.py"):
    if "film_"+SCENE not in globals(): exec(open(__file__.replace("film.py",part),encoding="utf-8").read())
t0=time.time(); globals()["film_"+SCENE](); print("TIME build",round(time.time()-t0,1),flush=True)
sc.render.engine="BLENDER_EEVEE"; e=sc.eevee; e.taa_render_samples=SM; e.use_shadows=True; e.use_raytracing=SCENE not in ("dust","haze","fork","orbit","recombine","crossing","uptake","tree","guide","insert","primers","ligate","plasmid","enzymes","strands","platform")
for q,v in (("volumetric_tile_size","4"),("volumetric_samples",96),("volumetric_sample_distribution",.75),("use_volumetric_shadows",True),("volumetric_shadow_samples",24),("use_volume_custom_range",True),("volumetric_start",2.0),("volumetric_end",130.0 if SCENE=="campus" else 78.0 if SCENE=="orbit" else 42.0),("volumetric_light_clamp",0),("shadow_pool_size","1024")):
    try: setattr(e,q,v)
    except Exception as x: print("skip",q,x)
if globals().get("TRACE"):  # hardware: real light paths, because thin edges and glass give a shortcut away
    sc.render.engine="CYCLES"; c=sc.cycles; c.samples=SM; c.use_adaptive_sampling=True; c.adaptive_threshold=.012; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.max_bounces=8; c.sample_clamp_indirect=4; c.caustics_reflective=c.caustics_refractive=False
sc.render.fps=FPS; sc.view_settings.view_transform,sc.view_settings.look,sc.view_settings.exposure=globals().get("LOOK",("AgX","AgX - Medium High Contrast",-.25)); sc.render.image_settings.file_format="PNG"; sc.render.resolution_x=W; sc.render.resolution_y=round(W*9/16/2)*2
a,s_,b=map(int,FR.split(","))
for f in range(a,b+1,s_):
    p=f"{OUT}/{f:04}.png"
    if os.path.exists(p): continue
    t=time.time(); sc.frame_set(f,subframe=0); [q(f) for q in EACH]; sc.render.filepath=p; bpy.ops.render.render(write_still=True); print("TIME",f,round(time.time()-t,1),flush=True)
