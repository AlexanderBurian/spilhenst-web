"""More moving shots for film.py. Each has its own weather and its own process."""
EACH=[]  # called with the frame number before a frame is rendered
class Net:
    """Short names for shader nodes."""
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.keys=[]
    def put(s,n,i,v):
        if v is None: return
        if hasattr(v,"links"): s.t.links.new(v,n.inputs[i])
        else: n.inputs[i].default_value=v
    def n(s,kind,op=None,**k):
        q=s.t.nodes.new("ShaderNode"+kind)
        if op: q.operation=op
        for a,v in k.items(): setattr(q,a,v)
        return q
    def f(s,op,a,b=None,c=None): q=s.n("Math",op); [s.put(q,i,v) for i,v in enumerate((a,b,c))]; return q.outputs[0]
    def v(s,op,a,b=None,scale=None):
        q=s.n("VectorMath",op); s.put(q,0,a); s.put(q,1,b)
        if scale is not None: s.put(q,"Scale",scale)
        return q.outputs["Value"] if op in ("DISTANCE","DOT_PRODUCT","LENGTH") else q.outputs[0]
    def span(s,x,a,b,c,d,soft=True): q=s.n("MapRange",interpolation_type="SMOOTHSTEP" if soft else "LINEAR"); [s.put(q,i,v) for i,v in enumerate((x,a,b,c,d))]; return q.outputs[0]
    def noise(s,vec,scale,detail=4,rough=.55,speed=0,seed=0,distort=0):
        q=s.n("TexNoise",noise_dimensions="4D"); [s.put(q,i,v) for i,v in (("Vector",vec),("Scale",scale),("Detail",detail),("Roughness",rough),("Distortion",distort))]; s.time(q.inputs["W"],[(0,seed),(LAST,seed+speed)]); return q.outputs[0]
    def pos(s): return s.n("NewGeometry").outputs["Position"]
    def axis(s,p,i): q=s.n("SeparateXYZ"); s.put(q,0,p); return q.outputs[i]
    def ramp(s,x,*stops):
        q=s.n("ValToRGB"); s.put(q,0,x); e=q.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for a,(w,c) in zip(e,stops): a.position=w; a.color=(*c,1)
        return q.outputs[0]
    def time(s,sock,vals):
        for f,v in vals: sock.default_value=v; sock.keyframe_insert("default_value",frame=f)
    def level(s,vals): q=s.n("Value"); s.time(q.outputs[0],vals); return q.outputs[0]
    def done(s,out,kind="Surface",line=True):
        o=s.n("OutputMaterial"); s.t.links.new(out,o.inputs[kind])
        if line and s.t.animation_data: straight(s.t)
        return s.m
def volume(name,size,loc,build):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=size; w=Net(name); d,e,c,g=build(w); v=w.n("VolumePrincipled"); w.put(v,"Density",d); w.put(v,"Emission Strength",e); w.put(v,"Emission Color",c); w.put(v,"Anisotropy",g); v.inputs["Color"].default_value=(.75,.95,1,1); o.data.materials.append(w.done(v.outputs[0],"Volume")); return o
def hide(name,c,rough=.34,metal=.25,coat=.35,bump=.25,scale=3.2,spread=(.24,.60)):
    """A wet, uneven skin, so that no surface looks like plastic."""
    w=Net(name); p=w.n("TexCoord").outputs["Object"]; z=w.noise(p,scale,9,.62); b=w.n("BsdfPrincipled"); u=w.n("Bump"); w.put(u,"Strength",bump); w.put(u,"Distance",.08); w.put(u,"Height",z); w.put(b,"Normal",u.outputs[0]); w.put(b,"Base Color",(*c,1)); w.put(b,"Metallic",metal); w.put(b,"Coat Weight",coat); w.put(b,"Roughness",w.span(z,.3,.7,*spread)); return w.done(b.outputs[0])
class Live:
    """A tube or a crowd of beads whose points are worked out again for every frame."""
    def __init__(s,m,rad,beads=0): s.m,s.r,s.b,s.o=m,rad,beads,None
    def tubes(s,lines,radii=None):
        if not s.o: s.c=bpy.data.curves.new("l","CURVE"); s.c.dimensions="3D"; s.c.bevel_depth=s.r; s.c.bevel_resolution=4; s.c.use_fill_caps=True; s.c.materials.append(s.m); s.o=bpy.data.objects.new("l",s.c); link(s.o)
        s.c.splines.clear()
        for k,P in enumerate(lines):
            if len(P)<2: continue
            q=s.c.splines.new("POLY"); q.points.add(len(P)-1); q.points.foreach_set("co",[x for p in P for x in (*p,1)]); q.use_smooth=True
            if radii: q.points.foreach_set("radius",radii[k])
    def beads(s,P):
        if not s.o: s.me=bpy.data.meshes.new("b"); s.o=bpy.data.objects.new("b",s.me); link(s.o); b=ball(s.m,s.r,s.b or 3); b.parent=s.o; s.o.instance_type="VERTS"; s.o.show_instancer_for_render=False
        s.me.clear_geometry(); s.me.from_pydata([tuple(p) for p in P],[],[]); s.me.update()
def clump(lobes,n,r,m,keep=lambda p:True,skin=.07,sub=2,box=4):
    """A protein: beads scattered over the surface of a few merged lumps."""
    P=[]
    while len(P)<n:
        p=Vector((random.uniform(-box,box),random.uniform(-box,box),random.uniform(-box,box))); d=min((p-Vector(l[:3])).length-l[3]*(1+.24*noise.noise(p*1.1)) for l in lobes)
        if abs(d)<skin and keep(p): P.append(p)
    swarm(P,r,m,sub)
def drifting(n,box,rad,m,frm,to,turn=.08):
    """Specks carried by the water."""
    w=empty(made(lambda:swarm([Vector([random.uniform(*b) for b in box]) for _ in range(n)],rad,m,2))); key(w,"location",((0,frm),(LAST,to))); key(w,"rotation_euler",((0,0),(LAST,turn)),1); straight(w)
def soft(a,b,x): t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
def frame_of(d): a=d.cross(Vector((0,1,0))).normalized(); return a,d.cross(a)
def film_fork():
    """Deep water. A double helix comes down from the light, a ring of protein opens it and both halves are copied."""
    world((.0003,.0012,.0016)); k=hide("k",(.012,.021,.024)); kk=hide("kk",(.010,.016,.018),coat=.25,bump=.35); far=hide("far",(.006,.012,.014),.5,0,0,.1)
    R,PITCH,RISE=.86,3.3,.33; W=2*math.pi/PITCH; F0=Vector((.15,0,2.15)); PH=(-.35,2.10); START=5.4
    def paths(f):
        t=f/FPS; sway=Vector((.10*math.sin(t*.8),.06*math.sin(t*.6+1),.05*math.sin(t*.9))); T=[]
        for sd in (0,1):
            g=(1,-1)[sd]; p=F0+sway; P=[p.copy()]
            for i in range(1,190):
                s=i*.1; a=.62+.58*soft(0,8,s)-.30*soft(8,16,s)+.19*soft(1,6,s)*math.sin(s*.55-t*1.25+sd*1.7); dy=(-.20,.34)[sd]+.10*math.sin(s*.4+t*.7); p=p+Vector((g*math.sin(a),dy,-math.cos(a))).normalized()*.1; P.append(p.copy())
            T.append(P)
        def up(s): q=-s; return F0+sway*max(0,1-q/9)+Vector((-.16*q-.012*q*q+.10*math.sin(q*.5+t*.7),.10*q,.98*q))
        return T,up
    def place(T,up,sd,s,other=False):
        """Where a base sits: s<0 above the fork, s>0 on one of the two copies."""
        def top(s): c=up(s); d=(up(s+.05)-up(s-.05)).normalized(); a,b=frame_of(d); q=W*s+PH[sd]; return c+R*(math.cos(q)*a+math.sin(q)*b)
        if s<=0: return top(s)
        P=T[sd]; u=min(s*10,len(P)-2.001); i=int(u); c=P[i].lerp(P[i+1],u-i); d=(P[min(i+2,len(P)-1)]-P[max(i-1,0)]).normalized(); a,b=frame_of(d); q=W*s+PH[sd]+(2.45 if other else 0); x=c+R*(math.cos(q)*a+math.sin(q)*b)
        w=soft(0,1.9,s); return top(s).lerp(x,w) if w<1 else x
    st,bd,rg,cr=Live(k,.125),Live(k,.190),Live(k,.066),Live(k,.105,2)
    # the ring that opens the helix, and the two proteins that build the copies
    ring=[(1.36*math.cos(i*math.pi/3),1.36*math.sin(i*math.pi/3),.16*(-1)**i,.54) for i in range(6)]
    hel=empty(made(lambda:(clump(ring,3300,.088,kk,lambda p:math.hypot(p.x,p.y)>1.0,box=2.2,skin=.05),clump(ring,650,.122,kk,lambda p:math.hypot(p.x,p.y)>1.04,box=2.2,sub=3))))
    hand=((.72,.05,.55,.62),(-.50,.62,.12,.60),(-.40,-.66,-.32,.56),(.52,.50,-.62,.54),(.1,-.7,.6,.44))
    pol=[empty(made(lambda:(clump(hand,2300,.086,kk,lambda p:math.hypot(p.x,p.y)>.90,box=2,skin=.05),clump(hand,480,.118,kk,lambda p:math.hypot(p.x,p.y)>.95,box=2,sub=3)))) for _ in (0,1)]
    def each(f):
        T,up=paths(f); t=f/FPS; go=(.62*t)%RISE; S=[go+RISE*i for i in range(-38,55)]; step=[i*.085-11.5 for i in range(int(29.5/.085))]
        A=[[place(T,up,sd,s) for s in step] for sd in (0,1)]; B=[[place(T,up,sd,s,True) for s in step if s>START] for sd in (0,1)]; st.tubes(A+B)
        beads=[];rungs=[];pairs=[]
        for s in S:
            a,b=place(T,up,0,s),place(T,up,1,s)
            if s<-.35: beads+=[a,b]; rungs.append([a,b]); pairs+=[a.lerp(b,q) for q in (.3,.5,.7)]
            else:
                for sd,x in ((0,a),(1,b)):
                    beads.append(x)
                    if s>START: y=place(T,up,sd,s,True); beads.append(y); rungs.append([x,y]); pairs+=[x.lerp(y,q) for q in (.3,.5,.7)]
                    elif s>.5: u=min(s*10,180); c=T[sd][int(u)]; m=x.lerp(c,.62); rungs.append([x,m]); pairs+=[x.lerp(c,.35),m]
        bd.beads(beads); rg.tubes(rungs); cr.beads(pairs)
        c=up(-.15); d=(up(0)-up(-.3)).normalized(); hel.location=c; hel.rotation_mode="QUATERNION"; hel.rotation_quaternion=d.to_track_quat("Z","Y")@Matrix.Rotation(-t*.42,3,"Z").to_quaternion()
        for sd in (0,1): P=T[sd]; j=int(START*10)+1; pol[sd].location=P[j]; pol[sd].rotation_mode="QUATERNION"; pol[sd].rotation_quaternion=(P[j+2]-P[j-2]).normalized().to_track_quat("Z","Y")@Matrix.Rotation(1.4+sd*2.1+.10*math.sin(t),3,"Z").to_quaternion()
    EACH.append(each)
    # others, far away in the haze
    for x,y,b,ph in ((-10.5,14,1.2,.4),(8.5,19,-1.6,2.0),(-2.5,26,2.0,1.1),(15,27,1.0,.2)):
        h=empty(made(lambda:helix(lambda u:Vector((x+b*math.sin(u*4+ph),y,-13+28*u)),.86,8.5,420,.14,.07,far,far,ph))); key(h,"location",((0,(0,0,0)),(LAST,(.35*b,0,-.5)))); straight(h)
    area((3.5,11,17),(0,0,1),15000,7,5,(.27,.80,1)); area((-15,3,4),(0,0,0),1100,2,6,(.16,.66,.88)); area((9,-6,3),(1,0,0),170,3,5,(.25,.70,.85))
    sun=(3.0,15,17)
    def sea(w):
        p=w.pos(); d=w.v("NORMALIZE",w.v("SUBTRACT",p,sun)); z=w.axis(p,2)
        shaft=w.span(w.noise(d,8.5,3,.5,.55,2.0),.46,.70,0,1); wide=w.span(w.noise(d,3.0,2,.5,.35,5.0),.36,.66,.12,1); bank=w.span(w.noise(p,.13,5,.56,.45,9.0,.4),.34,.70,.35,1.25)
        near=w.span(w.v("DISTANCE",p,sun),3,34,1,0); deep=w.span(z,-7,8,.05,1); dens=w.f("MULTIPLY",bank,w.level(((0,.165),(34,.120),(74,.068),(LAST,.056))))
        lit=w.f("MULTIPLY",w.f("POWER",near,1.7),w.f("MULTIPLY",wide,w.f("MULTIPLY_ADD",shaft,1.9,.34))); e=w.f("MULTIPLY",w.f("MULTIPLY",w.f("ADD",w.f("MULTIPLY",lit,2.0),.030),deep),dens)
        return dens,e,w.ramp(lit,(0,(.010,.115,.150)),(.35,(.035,.42,.52)),(1,(.34,.88,1))),.45
    volume("sea",(58,40,30),(0,13,0),sea)
    sn=glow("sn",(.45,.92,1),.75); drifting(2300,((-9,9),(-10,-4),(-6,6)),.0046,sn,(.3,0,.7),(-.4,0,-.7)); drifting(2200,((-10,10),(-6,2),(-7,7)),.0085,sn,(.2,0,.5),(-.3,0,-.5)); drifting(1100,((-13,13),(1,10),(-8,8)),.017,sn,(.1,0,.3),(-.1,0,-.3))
    camera((-.5,-12.8,-1.5),(.1,0,.10),29,1.7,(0,-.9,0)); key(sc.camera,"location",((0,(-1.0,-13.8,-2.1)),(LAST,(.1,-12.0,-1.0)))); key(sc.camera,"rotation_euler",((0,sc.camera.rotation_euler.x+.045),(LAST,sc.camera.rotation_euler.x-.012)),0)

def film_orbit():
    """Dawn over a cell nucleus. Its skin is full of gates, and messages leave through them."""
    world((0,0,0)); RR=62.0; C=Vector((0,0,-RR)); r_=random.Random(5)
    w=Net("skin"); p=w.pos(); z=w.noise(p,1.1,8,.62); vo=w.n("TexVoronoi",feature="SMOOTH_F1"); w.put(vo,"Vector",p); w.put(vo,"Scale",5.2); w.put(vo,"Smoothness",.35); h=w.f("ADD",w.f("MULTIPLY",vo.outputs["Distance"],-.9),w.f("MULTIPLY",z,.8)); b=w.n("BsdfPrincipled"); u=w.n("Bump"); w.put(u,"Strength",.85); w.put(u,"Distance",.16); w.put(u,"Height",h); w.put(b,"Normal",u.outputs[0]); w.put(b,"Base Color",w.ramp(z,(.32,(.045,.046,.048)),(.70,(.20,.20,.198)))); w.put(b,"Roughness",w.span(z,.3,.7,.34,.66)); w.put(b,"Coat Weight",.10); skin=w.done(b.outputs[0])
    gate=hide("gate",(.20,.20,.198),.4,.10,.15,.55,5.0,(.30,.58)); dk=solid("dk",(.002,.002,.002),.9); th=hide("th",(.42,.41,.39),.4,.05,.2,.3,6)
    def sph(la,lo,alt=0): d=Vector((math.sin(lo)*math.cos(la),math.sin(la),math.cos(lo)*math.cos(la))); return C+d*(RR+alt),d
    # gates, evenly spread and slightly disturbed
    G=[]
    for i in range(-9,10):
        for j in range(-4,19): x=(i+.5*(j%2))*5.5+r_.uniform(-.8,.8); y=j*4.6+r_.uniform(-.8,.8); G.append((y/RR,x/RR,r_.uniform(.88,1.12),r_.uniform(0,6.28)))
    G=[g for g in G if math.hypot(g[1]*RR-.4,g[0]*RR+1.2)>3.6]+[(-1.2/RR,.4/RR,1.25,.3)]
    N=520; V=[];F=[]; near=[[] for _ in range(1)]
    X0,X1,Y0,Y1=-44,44,-17,66; nx,ny=520,480
    import numpy as np
    gx,gy=np.meshgrid(np.linspace(X0,X1,nx),np.linspace(Y0,Y1,ny)); dip=np.zeros_like(gx)
    for la,lo,q,_ in G: d=np.hypot(gx-lo*RR,(gy-la*RR)); dip+=-1.15*np.exp(-(d/(.95*q))**4)+.16*np.exp(-((d-1.75*q)/.55)**2)
    for i in range(ny):
        for k_ in range(nx): x,y=gx[i,k_],gy[i,k_]; V.append(sph(y/RR,x/RR,dip[i,k_]+.42*noise.noise(Vector((x*.16,y*.16,3)))+.13*noise.noise(Vector((x*.55,y*.55,8))))[0])
    F=[(i*nx+k_,i*nx+k_+1,(i+1)*nx+k_+1,(i+1)*nx+k_) for i in range(ny-1) for k_ in range(nx-1)]
    me=bpy.data.meshes.new("sk"); me.from_pydata(V,[],F); me.materials.append(skin); me.shade_smooth(); link(bpy.data.objects.new("sk",me))
    # one gate: three rings of eight
    def gate_mesh():
        def lump(a,r,z,s,st): ball(gate,s,4,(r*math.cos(a),r*math.sin(a),z),lambda v:Vector((v.x,v.y,v.z*st))*(1+.16*noise.noise(v*2.6/s+Vector((a*3,r,z)))))
        for k_ in range(8):
            a=k_*math.pi/4; lump(a,1.34,.06,.37,.62); lump(a+.39,1.02,.13,.24,.75); lump(a+.10,.76,-.02,.19,.9); lump(a+.39,1.70,-.05,.25,.45)
    obs=made(gate_mesh); bpy.ops.object.select_all(action="DESELECT")
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.join(); proto=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    for n_,(la,lo,q,ro) in enumerate(G):
        o=proto if n_==0 else bpy.data.objects.new("g",proto.data)
        if n_: link(o)
        P,d=sph(la,lo,.05); o.location=P; o.scale=(q,q,q); o.rotation_mode="QUATERNION"; o.rotation_quaternion=d.to_track_quat("Z","Y")@Matrix.Rotation(ro,3,"Z").to_quaternion()
    # messages: threads that climb out of some of the gates
    main=len(G)-1; out=[(main,1.0,0.0,7.2)]+[(i,r_.uniform(.6,.95),r_.uniform(0,9),r_.uniform(3,6.5)) for i in range(len(G)-1) if -2<G[i][0]*RR<42 and abs(G[i][1]*RR)<20 and r_.random()<.26]
    line,dot,cap=Live(th,.052),Live(th,.098),Live(th,.21,3)
    def each(f):
        t=f/FPS; L=[];D=[];K=[]
        for i,q,ph,ln in out:
            la,lo,sc_,_=G[i]; P,d=sph(la,lo); a,b_=frame_of(d); n_=int((ln+.42*t*2.2)/.12); pts=[]
            for e in range(n_):
                s=e*.12; top=s-.5; g_=soft(.6,5,s); bend=Vector((1.0,.25,0))*(.055*s*s)*(1 if (i%2 or i==main) else -1); wob=g_*(.62*math.sin(s*1.15-t*1.1+ph)*a+.62*math.cos(s*.93-t*.9+ph*1.7)*b_)+.12*g_*(math.sin(s*3.7+ph)*a+math.cos(s*3.1-t)*b_); pts.append(P+d*(top*.86)+bend*q+wob)
            if len(pts)>2: L.append(pts); D+=pts[int((t*2.2*.42/.12)%2)::2]; K.append(pts[-1])
        line.tubes(L); dot.beads(D); cap.beads(K)
    EACH.append(each)
    # the sun comes up behind the edge
    l=bpy.data.lights.new("sun","SUN"); l.angle=.012; l.color=(1,.965,.91); so=bpy.data.objects.new("sun",l); link(so); disc=ball(glow("disc",(1,.95,.86),60),1.35,4)
    def dawn(f):
        k_=soft(8,112,f); az=math.radians(11-2.5*k_); cam=sc.camera.location; far_=(cam-C).length; el=math.radians(-1.0+3.3*k_)-(math.acos(RR/far_)-math.asin(-cam.y/far_)); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); disc.location=cam+d*112; tilt=math.radians(1.0+12.5*k_); q=Vector((math.sin(az)*math.cos(tilt),math.cos(az)*math.cos(tilt),math.sin(tilt))); so.rotation_euler=(-q).to_track_quat("-Z","Y").to_euler(); l.energy=.35+9.5*soft(6,86,f)
    EACH.append(dawn)
    area((-15,-13,11),(0,2,0),260,9,9,(.62,.80,1))
    def air(w):
        p=w.pos(); alt=w.f("SUBTRACT",w.v("DISTANCE",p,tuple(C)),RR); thin=w.f("EXPONENT",w.f("MULTIPLY",w.f("MAXIMUM",alt,0),-1.05)); bank=w.span(w.noise(p,.16,5,.58,.35,4,.5),.36,.70,.12,1.2); dens=w.f("MULTIPLY",w.f("MULTIPLY",thin,bank),.030)
        far=w.span(w.v("DISTANCE",p,(9.0,40,-9)),2,42,1,0); e=w.f("MULTIPLY",w.f("MULTIPLY",w.f("POWER",far,1.6),dens),w.level(((0,.03),(20,.22),(70,1.5),(LAST,2.2)))); return dens,e,w.ramp(far,(0,(.30,.42,.55)),(.6,(.72,.80,.88)),(1,(1,.93,.82))),.72
    volume("air",(90,80,18),(0,27,-3),air)
    sn=glow("sn",(.85,.92,1),.85); drifting(700,((-9,9),(-11,-3),(-1,8)),.0045,sn,(.3,0,0),(-.3,0,.15),.03); drifting(900,((-45,45),(20,48),(-6,30)),.030,sn,(0,0,0),(-.4,0,0),.004)
    camera((-1.2,-13.0,6.6),(.55,2.4,-.4),30,2.2,(.4,-1.2,.6)); key(sc.camera,"location",((0,(-2.2,-13.8,7.4)),(LAST,(-.2,-12.0,5.9))))
def haze(name,size,loc,sun,reach,dens,power,stops,scale=.15,floor=.03,tilt=(0,0,1),span=(-7,8),g=.4,rays=0):
    """Air lit from one point behind the subject and dark away from it."""
    def f(w):
        p=w.pos(); near=w.f("POWER",w.span(w.v("DISTANCE",p,sun),0,reach,1,0),1.8); bank=w.span(w.noise(p,scale,6,.55,.4,5,.5),.36,.68,.18,1.25); d=w.f("MULTIPLY",bank,dens); lit=w.f("MULTIPLY",near,w.span(w.noise(w.v("ADD",p,(1.2,.8,1.7)),scale,6,.55,.4,5,.5),.34,.70,1.5,.35))
        if rays: lit=w.f("MULTIPLY",lit,w.f("MULTIPLY_ADD",w.span(w.noise(w.v("NORMALIZE",w.v("SUBTRACT",p,sun)),8,3,.5,.4,2),.46,.70,0,1),rays,.45))
        return d,w.f("MULTIPLY",w.f("MULTIPLY",w.f("MULTIPLY_ADD",lit,power,floor),w.span(w.v("DOT_PRODUCT",p,tilt),*span,.06,1)),d),w.ramp(lit,*stops),g
    return volume(name,size,loc,f)
def twin(line,radius,ms,mr,per=.34,thick=.30,twist=2.05,rung=.13,bead=.42,skip=(0,0,0,0)):
    """Two strands, their beads and their pairs along a list of points. radius(u) may grow; skip shortens each strand at each end."""
    n=len(line); acc=[0]
    for i in range(1,n): acc.append(acc[-1]+(line[i]-line[i-1]).length)
    ref=Vector((0,1,0)); F=[]; prev=None
    for i in range(n):
        d=(line[min(i+1,n-1)]-line[max(i-1,0)]).normalized(); a=(prev-d*prev.dot(d)).normalized() if prev else d.cross(ref).normalized(); prev=a; F.append((a,d.cross(a)))
    ph=0; A,B,RA=[],[],[]
    for i in range(n):
        u=acc[i]/acc[-1]; r=radius(u); ph+=0 if i==0 else (acc[i]-acc[i-1])/(r*twist)*1.0; a,b=F[i]; A.append(line[i]+r*(math.cos(ph)*a+math.sin(ph)*b)); B.append(line[i]+r*(math.cos(ph+2.45)*a+math.sin(ph+2.45)*b)); RA.append(r)
    cut=lambda P,x,y:P[int(x):n-int(y)]; ga,gb,ha,hb=skip
    tube(cut(A,ga,ha),1,ms,res=5,radii=[thick*q*.5 for q in cut(RA,ga,ha)]); tube(cut(B,gb,hb),1,ms,res=5,radii=[thick*q*.5 for q in cut(RA,gb,hb)])
    R=[];D=[];last=-9;k=[]
    for i in range(n):
        if acc[i]-last<per*RA[i]: continue
        last=acc[i]; ina,inb=ga<=i<n-ha,gb<=i<n-hb
        if ina: D.append((A[i],RA[i]))
        if inb: D.append((B[i],RA[i]))
        if ina and inb: R.append(([A[i],B[i]],RA[i]))
        elif ina or inb: p,q=(A[i],B[i]) if ina else (B[i],A[i]); R.append(([p,p.lerp(q,.42)],RA[i]))
    for P,r in R: k.append((P,r))
    c=bpy.data.curves.new("r","CURVE"); c.dimensions="3D"; c.bevel_depth=1; c.bevel_resolution=3; c.use_fill_caps=True; c.materials.append(mr)
    for P,r in k:
        s=c.splines.new("POLY"); s.points.add(1)
        for p,q in zip(s.points,P): p.co=(*q,1); p.radius=rung*r*.5
    link(bpy.data.objects.new("r",c)); by={}
    for p,r in D: by.setdefault(round(r*bead*25)/50,[]).append(p)
    for r,P in by.items(): swarm(P,max(r,.004),ms,3)
def film_splice():
    """An opened ring of DNA and the piece that is about to close it, with a protein waiting at the joint."""
    world((.0010,.0010,.0011)); st=hide("st",(.055,.058,.062),.3,.55,.35,.22,4.5,(.22,.50)); rg=hide("rg",(.040,.042,.045),.35,.5,.2,.2); gd=hide("gd",(1.0,.52,.12),.3,.80,.35,.16,4.5,(.22,.42)); gr=hide("gr",(.85,.42,.09),.35,.75,.2,.2); pk=hide("pk",(.030,.032,.035),.35,.3,.35,.35)
    RR=8.8; tip=math.radians(9.5); e1=Vector((1,0,0)); e2=Vector((0,math.cos(tip),math.sin(tip))); C=Vector((-.1,0,-.42))+RR*e2; at=lambda a,off=Vector((0,0,0)):C+RR*(math.cos(a)*e1+math.sin(a)*e2)+off
    A0,A1=math.radians(-90-17.5),math.radians(-90+17.5); N=4200; line=[at(A1+(2*math.pi-(A1-A0))*i/N)+Vector((0,0,.20*math.sin(i/N*math.pi*6))) for i in range(N+1)]
    twin(line,lambda u:.60,st,rg,per=.50,twist=1.10,thick=.34,rung=.15,skip=(0,64,64,0))
    M=460; ins=[at(A0+.035+(A1-A0-.07)*i/M,Vector((.05,-1.0,.62+.42*(i/M-.5)))) for i in range(M+1)]
    twin(ins,lambda u:.60,gd,gr,per=.50,twist=1.10,thick=.34,rung=.15,skip=(0,50,50,0))
    lob=((.95,.1,.3,.70),(-.25,1.0,.1,.72),(-.95,-.05,-.2,.64),(.1,-.85,.45,.48),(.55,.75,-.6,.56))
    pr=empty(made(lambda:(clump(lob,5200,.072,pk,lambda p:math.hypot(p.x,p.y)>.80,box=2.2,skin=.045),clump(lob,900,.104,pk,lambda p:math.hypot(p.x,p.y)>.86,box=2.2,sub=3)))); q=A1+.215; d=(at(q+.02)-at(q-.02)).normalized(); pr.location=at(q); pr.rotation_mode="QUATERNION"; pr.rotation_quaternion=d.to_track_quat("Z","Y")@Matrix.Rotation(.6,3,"Z").to_quaternion()
    for o in (area((-7,8,9),(0,0,0),8200,3,4,(1,.93,.82)),area((9,7,7),(1,0,0),4600,1.2,5,(1,.86,.66)),area((1,-9,7),(0,0,.4),420,5,1.6,(1,.90,.78)),area((-9,-6,-2),(-2,0,0),360,2,4,(.72,.86,1))): o.data.volume_factor=0
    haze("air",(56,40,28),(0,13,0),(1.2,17,6.2),25,.040,2.3,((0,(.045,.050,.056)),(.30,(.32,.21,.105)),(1,(1,.66,.32))),floor=.010,rays=.22,span=(-8,4))
    sn=glow("sn",(1,.90,.74),.7); drifting(1500,((-9,9),(-9,-2),(-5,5)),.0050,sn,(0,0,0),(0,0,0),0); drifting(900,((-12,12),(-1,10),(-7,7)),.012,sn,(0,0,0),(0,0,0),0)
    camera((.1,-12.4,1.25),(.1,0,.12),34,1.8,(.1,-1.0,.5))
def film_unwind():
    """From a whole chromosome down to the double helix, drawn as one unbroken thread."""
    world((.0016,.0004,.0004)); ch=hide("ch",(.050,.030,.028),.36,.15,.35,.30,5); fb=hide("fb",(.030,.018,.017),.45,.1,.2,.3); dn=hide("dn",(.085,.070,.066),.3,.35,.4,.2,5); rn=hide("rn",(.060,.045,.042),.35,.3,.2,.2); hs=hide("hs",(.075,.030,.026),.36,.1,.35,.35,5)
    O=Vector((4.9,4.6,.34)); Z=.53; r_=random.Random(3); beads=[];fibres=[]
    for sd in (-1,1):
        P=[]; T_=78; n=5200
        for i in range(n+1):
            u=i/n; v=2*u-1; w_=abs(v+.12); ax=Vector((sd*(.50+1.18*w_**1.15),-.35*sd*v+.18*math.sin(v*3+sd),3.7*v)); lean=.16*v; ax.x+=lean; rr=(.86-.34*math.exp(-(w_/.20)**2))*min(1,math.sqrt(max(0,1-abs(v)**7))+.02); q=2*math.pi*T_*u; wob=1+.20*noise.noise(Vector((u*60,sd*4,0)))+.13*math.sin(q*6.5); P.append(O+Z*(ax+Vector((rr*wob*math.cos(q),rr*wob*math.sin(q),.05*math.sin(q*3.3)))))
        fibres.append(P)
        for i in range(0,n,1):
            if r_.random()<.92: p=P[i]; beads.append(p+Z*Vector((r_.gauss(0,.045),r_.gauss(0,.045),r_.gauss(0,.045))))
    many(fibres,.085*Z,fb,2); swarm(beads[::2],.112*Z,ch,2); swarm(beads[1::4],.135*Z,ch,3); swarm(beads[3::4],.088*Z,ch,2)
    # the thread leaves the lower arm, carries its spools and comes to the viewer as plain DNA
    foot=fibres[0][0]; way=[foot+Vector((.25,.4,.4)),foot,foot+Vector((-.75,-.6,.05)),Vector((2.0,3.2,.55)),Vector((.4,2.0,.55)),Vector((-1.3,.5,-.25)),Vector((-2.9,-1.5,-.30)),Vector((-4.0,-3.2,-.02)),Vector((-5.3,-4.8,.45)),Vector((-7.0,-6.4,.30))]
    def cr(P,t): k=min(int(t),len(P)-2); f=t-k; a,b,c,d=P[max(k-1,0)],P[k],P[k+1],P[min(k+2,len(P)-1)]; return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
    path=[cr(way,i/2400*(len(way)-1)) for i in range(2401)]; acc=[0]
    for i in range(1,len(path)): acc.append(acc[-1]+(path[i]-path[i-1]).length)
    L=acc[-1]; pos=lambda s:path[min(range(len(path)),key=lambda i:abs(acc[i]-s))]; line=[]; s=0; spots=[.75,1.95,3.2,4.5,5.85]; big=[.40,.46,.52,.57,.60]; j=0; spool=[]
    while s<L-.05:
        if j<len(spots) and s>=spots[j]:
            c=pos(s+.35); d=(pos(s+.6)-pos(s+.1)).normalized(); a,b=frame_of(d); tl=Matrix.Rotation(r_.uniform(-.7,.7),3,d); ax=(tl@a).normalized(); e=ax.cross(d).normalized(); R=big[j]; c=c+e*R*.75
            for i in range(150): q=-math.pi*.5+i/149*2*math.pi*1.72; line.append(c+R*(math.cos(q)*-e*-1*-1+math.sin(q)*d)+ax*(i/149-.5)*R*.78)
            spool.append((c,ax,R)); s+=.72; j+=1
        else: line.append(pos(s)); s+=.018
    for _ in range(9): line=[line[0]]+[(line[i-1]+line[i]*2+line[i+1])/4 for i in range(1,len(line)-1)]+[line[-1]]
    twin(line,lambda u:.055+.47*soft(.58,.88,u),dn,rn,per=.52,twist=1.12,thick=.34,rung=.15)
    for c,ax,R in spool:
        def core(R=R):
            P=[]
            while len(P)<520: p=Vector((r_.uniform(-1,1),r_.uniform(-1,1),r_.uniform(-1,1))); q=max(math.hypot(p.x,p.y)-.80,abs(p.z)-.44)+.10*noise.noise(p*3); (abs(q)<.05) and P.append(p*R)
            swarm(P,R*.145,hs,3)
        o=empty(made(core)); o.location=c; o.rotation_mode="QUATERNION"; o.rotation_quaternion=ax.to_track_quat("Z","Y")
    [setattr(o.data,"volume_factor",0) for o in (area((7,14,8),(4,4,0),8000,5,4,(1,.22,.14)),area((-9,6,6),(-3,-1,0),3000,2,5,(1,.30,.20)),area((-5,-13,6),(-2,-3,0),520,4,3,(1,.72,.62)),area((9,-6,3),(4,3,0),420,2,5,(1,.42,.32)))]
    haze("air",(52,42,30),(0,14,0),(4.4,18,6.4),27,.045,2.0,((0,(.14,.004,.005)),(.45,(.58,.024,.018)),(1,(1,.17,.09))),floor=.012,rays=.22,span=(-8,4))
    sn=glow("sn",(1,.42,.32),.8); drifting(1500,((-9,9),(-10,-3),(-6,6)),.0050,sn,(0,0,0),(0,0,0),0); drifting(1000,((-13,13),(-1,11),(-8,8)),.013,sn,(0,0,0),(0,0,0),0)
    camera((.2,-13.4,.6),(.2,0,.18),32,2.0,(-1.6,-.2,.1))
def film_divide():
    """A cell pulls its chromosomes apart: every pair is torn into halves that are dragged to opposite sides."""
    import numpy as np
    world((.0014,.0002,.0002)); ch=hide("ch",(.050,.026,.024),.36,.15,.40,.30,5); kt=hide("kt",(.16,.05,.035),.35,.3,.3,.2); sp=hide("sp",(.075,.030,.026),.45,.2,.2,.15); r_=random.Random(12); rn=np.random.default_rng(12)
    POLE=[Vector((-12.5,2.5,.4)),Vector((12.5,2.5,-.2))]
    def rod(n,seed):
        """Beads on the skin of a coiled rod, pinched in the middle. Returns their places and how far along the rod they are."""
        v=rn.uniform(-1,1,n); q=v*2*math.pi*19+rn.normal(0,.55,n); w=np.abs(v+.06); r=(.41-.17*np.exp(-(w/.15)**2))*np.sqrt(np.clip(1-np.abs(v)**9,0,1)); r=r*(1+.10*np.sin(q*5.3)+rn.normal(0,.055,n)); x=np.stack([r*np.cos(q),r*np.sin(q)+.16*np.sin(v*3.1+seed),1.62*v],1); return x.astype(np.float32),v.astype(np.float32)
    seats=[(-.05,-3.1,.35),(.15,-1.7,2.75),(-.1,-1.5,-2.55),(.1,.7,1.15),(-.15,1.1,-.95),(.05,2.9,3.7),(-.1,3.3,-3.5),(.1,4.6,.3),(-.05,5.6,2.2),(.1,6.0,-1.9)]
    H=[]
    for k_,(x,y,z) in enumerate(seats):
        x+=r_.uniform(-.24,.24); ax=Vector((r_.uniform(-.26,.26),r_.uniform(-.70,.70),1)).normalized(); e=ax.cross(Vector((1,0,0))).normalized(); B=np.array([ax.cross(e)*-1,e,ax]).T.astype(np.float32); size=r_.uniform(.80,1.02)
        for sd in (-1,1):
            near=y<0; n1,n2=(3000,900) if near else (1900,500); o=[]
            for n,rad in ((n1,.078),(n2,.112)):
                P,v=rod(n,k_+sd); me=bpy.data.meshes.new("h"); me.from_pydata([(0,0,0)]*n,[],[]); ob=bpy.data.objects.new("h",me); link(ob); b=ball(ch,rad*size,2 if near else 1); b.parent=ob; ob.instance_type="VERTS"; ob.show_instancer_for_render=False; o.append((me,P*size,v))
            H.append(dict(o=o,B=B,c=Vector((x,y,z)),sd=sd,lag=r_.uniform(-.05,.05),ph=r_.uniform(0,6.28),size=size,tw=r_.uniform(-.25,.25)))
    pull,still_,knob=Live(sp,.030),Live(sp,.016),Live(kt,.105,3)
    free=[(Vector((0,r_.uniform(-3.5,9),r_.uniform(-4.6,4.6))),r_.uniform(.6,1.25),r_.uniform(0,6.28)) for _ in range(70)]
    bow=lambda a,b,sag,n=18:[a.lerp(b,i/n)+sag*math.sin(math.pi*i/n) for i in range(n+1)]
    def each(f):
        t=f/FPS; L=[];K=[]
        for h in H:
            u=soft(30,132,f+h["lag"]*90); go=.40+5.1*u**1.15; shake=.030*(1-u)*math.sin(t*9+h["ph"]); aim=(POLE[(h["sd"]+1)//2]-h["c"]).normalized(); c=h["c"]+aim*(go+shake)+Vector((0,.05*math.sin(t*1.1+h["ph"]),.06*math.sin(t*1.4+h["ph"])))
            bend=(.10+1.15*soft(.02,.55,u))*h["size"]; back=np.array(-aim,np.float32)
            for me,P,v in h["o"]:
                a=np.abs(v+.06); g=P@h["B"].T; g=g+back[None]*(bend*a**1.35)[:,None]; g=g-np.outer(np.sign(v)*a**2*.45*soft(.05,.6,u)*h["size"],h["B"][:,2]); me.vertices.foreach_set("co",(g+np.array(c,np.float32)).ravel()); me.update()
            k=c+aim*.30*h["size"]; K+=[k+Vector((0,q*.10,w*.13)) for q,w in ((0,1),(0,-1),(1,0))]; p=POLE[(h["sd"]+1)//2]
            for i in range(7): q=2*math.pi*i/7+h["ph"]; s_=Vector((0,math.cos(q),math.sin(q))); L.append(bow(k+s_*.13,p+s_*.35,s_*(.42+.05*math.sin(t*2+i))+Vector((0,0,.05*(h["c"].z)))))
        pull.tubes(L); knob.beads(K); still_.tubes([bow(POLE[0],POLE[1],(q*s_)*1.02+Vector((0,.06*math.sin(t+ph),.06*math.cos(t*.9+ph))),40) for q,s_,ph in free])
    EACH.append(each)
    for o in (area((1.5,16,8),(0,2,0),9500,4,4,(1,.17,.12)),area((-10,7,7),(-1,0,0),3000,2,5,(1,.26,.16)),area((10,6,-5),(1,0,0),1500,2,5,(1,.18,.12)),area((-3,-12,6),(0,-2,0),520,4,3,(1,.62,.50))): o.data.volume_factor=0
    sun=(.6,17,3.2)
    def air(w):
        p=w.pos(); near=w.f("POWER",w.span(w.v("DISTANCE",p,sun),0,25,1,0),1.7); n1=w.noise(p,.15,6,.55,.7,5,.5); n2=w.noise(w.v("ADD",p,(1.2,.8,1.7)),.15,6,.55,.7,5,.5); d=w.f("MULTIPLY",w.span(n1,.36,.68,.18,1.25),w.level(((0,.085),(40,.058),(LAST,.048)))); lit=w.f("MULTIPLY",near,w.span(w.f("SUBTRACT",n1,n2),-.13,.15,.28,1.6)); lit=w.f("MULTIPLY",lit,w.f("MULTIPLY_ADD",w.span(w.noise(w.v("NORMALIZE",w.v("SUBTRACT",p,sun)),7,3,.5,.5,2),.46,.70,0,1),.55,.62))
        return d,w.f("MULTIPLY",w.f("MULTIPLY_ADD",lit,w.level(((0,1.2),(40,1.5),(LAST,2.7))),.010),d),w.ramp(lit,(0,(.12,.003,.006)),(.42,(.56,.012,.016)),(1,(1,.095,.070))),.45
    volume("air",(60,44,32),(0,14,0),air)
    sn=glow("sn",(1,.36,.26),.8); drifting(2200,((-9,9),(-10,-4),(-6,6)),.0046,sn,(.25,0,-.3),(-.25,0,.3)); drifting(1700,((-10,10),(-5,3),(-7,7)),.0085,sn,(.2,0,-.2),(-.2,0,.2)); drifting(800,((-13,13),(2,11),(-8,8)),.016,sn,(.1,0,-.1),(-.1,0,.1))
    camera((-.6,-12.6,-.7),(.05,0,.05),29,1.8,(0,-2.9,.2)); key(sc.camera,"location",((0,(-1.1,-13.4,-1.1)),(LAST,(.2,-11.9,-.3))))
