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
        if not s.o: s.c=bpy.data.curves.new("l","CURVE"); s.c.dimensions="3D"; s.c.bevel_depth=s.r; s.c.bevel_resolution=6; s.c.use_fill_caps=True; s.c.materials.append(s.m); s.o=bpy.data.objects.new("l",s.c); link(s.o)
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
def unseen(o):
    """Specks this small throw no shadow worth drawing, and leaving them out makes a frame many times faster."""
    o.visible_shadow=False
    for c in o.children_recursive: c.visible_shadow=False
def drifting(n,box,rad,m,frm,to,turn=.08):
    """Specks carried by the water."""
    w=empty(made(lambda:swarm([Vector([random.uniform(*b) for b in box]) for _ in range(n)],rad,m,2))); unseen(w); key(w,"location",((0,frm),(LAST,to))); key(w,"rotation_euler",((0,0),(LAST,turn)),1); straight(w)
def debris(n,box,rad,m,frm,to,turn=.10):
    """Scraps of protein in the current: no two of them round."""
    for q in range(4):
        def one(q=q):
            P=[Vector([random.uniform(*b) for b in box]) for _ in range(n//4)]; me=bpy.data.meshes.new("p"); me.from_pydata([tuple(p) for p in P],[],[]); o=bpy.data.objects.new("p",me); link(o); z=rad*(.55,.8,1.0,1.5)[q]
            b=ball(m,z,3,(0,0,0),lambda v:Vector((v.x*(1.5,1.0,1.25,.8)[q],v.y,v.z*(.7,1.2,.9,1.1)[q]))*(1+.75*noise.noise(v*1.5/z+Vector((q*5,0,0))))); b.parent=o; o.instance_type="VERTS"; o.show_instancer_for_render=False
        w=empty(made(one)); unseen(w); k_=1+.25*q; key(w,"location",((0,tuple(c*k_ for c in frm)),(LAST,tuple(c*k_ for c in to)))); key(w,"rotation_euler",((0,0),(LAST,turn*k_)),1); straight(w)
def puffs(w,p,sun,vals,seed=2.0,scale=.30,lo=.45,hi=.68):
    """Curls of dust hanging in the light. Gives their density, and how much each side of a curl is lit."""
    a=w.noise(p,scale,5,.60,.8,seed,.35); d=(Vector(sun)).normalized()*1.7; b=w.noise(w.v("ADD",p,tuple(d)),scale,3,.60,.8,seed,.35); q=w.f("MULTIPLY",w.span(a,lo,hi,0,1),w.level(vals)); return q,w.f("MULTIPLY",q,w.span(w.f("SUBTRACT",a,b),-.13,.15,.04,1.25))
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
    line,base=Live(th,.052),Live(th,.032); UP=.145; TURN=2*math.pi/1.45
    def each(f):
        t=f/FPS; L,Q,B,G_=[],[],[],[]
        for i,q,ph,ln in out:
            la,lo,sc_,_=G[i]; P,d=sph(la,lo); a,b_=frame_of(d); full=ln+.42*t*2.2; side=1 if (i%2 or i==main) else -1; axis=[]
            for e in range(int(full/.03)+1):
                s=e*.03; g_=soft(.6,5,s); axis.append(P+d*((s-.5)*.86)+Vector((1.0,.25,0))*(.055*s*s*side*q)+g_*(.62*math.sin(s*1.15-t*1.1+ph)*a+.62*math.cos(s*.93-t*.9+ph*1.7)*b_)+g_*(.30*nz(s*.55+t*.12,i)*a+.30*nz(s*.5-t*.1,i+.4)*b_))
            if len(axis)<20: continue
            F=transport(axis,a); m0=-full  # the strand is pushed out from below, so a base keeps its place on it
            def at(k_): s=k_*.03; m=m0+s; tw,r,_g=loose(m*3,i); h=TURN*m+.8*tw; r=.285*r*(1-.55*soft(full-.9,full,s)); u,v=F[k_]; return axis[k_]+r*(math.cos(h)*u+math.sin(h)*v)
            L.append([at(k_) for k_ in range(len(axis))]); Q.append([swell((m0+k_*.03)/UP*.36,i,1,.36)*(1-.35*soft(full-.5,full,k_*.03)) for k_ in range(len(axis))])
            for j in range(math.ceil(m0/UP)+1,-1):
                k_=int((j*UP-m0)/.03)
                if not 0<k_<len(axis)-1: continue
                x=L[-1][k_]; far_=x.lerp(axis[k_],1.30+.35*nz(j*.7,i+2))+(axis[k_+1]-axis[k_-1]).normalized()*(.09*nz(j*.9,i+3)); B.append([x.lerp(far_,z_) for z_ in (0,.18,.42,.7,1)]); g=1+.3*nz(j*.8,i+6); G_.append([1.8,1.1*g,1.0*g,1.35*g,1.05*g])
        line.tubes(L,Q); base.tubes(B,G_)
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
def transport(P,a):
    """Side vectors that follow a bent line without twisting. a is the first one."""
    F=[]
    for i in range(len(P)):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); a=(a-d*a.dot(d)).normalized(); F.append((a,d.cross(a)))
    return F
def hermite(p,dp,q,dq,n): return [(2*t**3-3*t*t+1)*p+(t**3-2*t*t+t)*dp+(-2*t**3+3*t*t)*q+(t**3-t*t)*dq for t in (i/n for i in range(1,n))]
# DNA as it is in water: turns wound tighter and looser, pairs that lean and buckle, a thread that swells instead of beads on a stick
def nz(x,q=0): return noise.noise(Vector((x,q*3.7+.5,q*1.3+.2)))
def loose(m,q): return 1.25*nz(m*.21,q)+.30*nz(m*.8,q+1),1+.26*nz(m*.31,q+2),2.45+.75*nz(m*.27,q+3)
def lean(j,q): return .06+.30*nz(j*.47,q+4)
def swell(m,q,side,rise):
    j=round(m/rise); return 1+.62*max(math.exp(-((m-i*rise-side*lean(i,q)*rise)/.115)**2)*(1+.45*nz(i*1.7,q+5+side)) for i in (j-1,j,j+1))
def pair(a,b,j,q,axis):
    bow=axis*(.42*nz(j*.61,q+7))+(b-a).cross(axis).normalized()*(.24*nz(j*.53,q+8)); return [a.lerp(b,x)+bow*(4*x*(1-x)) for x in (0,.12,.28,.42,.5,.58,.72,.88,1)]
def girth(j,q): g=1+.30*nz(j*.9,q+9); return [1.9,1.25*g,1.0*g,1.12*g,.74,1.12*g,1.0*g,1.25*g,1.9]
def film_crossing(): film_recombine(True)
def film_recombine(flat=False):
    """Midnight. Two DNA molecules meet, cross and trade strands: a Holliday junction, held by a protein with four lobes."""
    world((.0003,.0006,.0014)); k=hide("k",(.016,.019,.026),.28,.25,.5,.12); kk=hide("kk",(.010,.012,.017),coat=.25,bump=.3)
    R,RISE,PITCH,STEP,C0,LEN=.92,.36,3.8,.045,1.15,21 if flat else 14; W=2*math.pi/PITCH; N=int(LEN/STEP); n=Vector((0,-1,0)); st,rg=Live(k,.148),Live(k,.080)
    arm=((36,.55,-.30),(144,-.62,-.34),(216,.50,-.26),(324,-.70,-.36))  # angle at the crossing, drift in depth, how fast it levels out
    four=empty(made(lambda:(clump([(1.75*math.cos(math.radians(q)),.35*(-1)**i,1.45*math.sin(math.radians(q)),1.15) for i,q in enumerate((0,90,180,270))]+[(0,.55,0,1.0)],5200,.125,kk,box=3.4,skin=.06),clump([(1.75*math.cos(math.radians(q)),.35*(-1)**i,1.45*math.sin(math.radians(q)),1.15) for i,q in enumerate((0,90,180,270))]+[(0,.55,0,1.0)],1100,.175,kk,box=3.4,sub=3)))); four.location=(0,4.3 if flat else 2.65,0)
    def each(f):
        t=f/FPS; T=t*.30; A,B=[],[]; way=lambda i:T if i%2==0 else -T
        for i,(q,dep,lev) in enumerate(arm):
            q=math.radians(q); d0=Vector((math.cos(q),0,math.sin(q))); u0=n.cross(d0); p=d0*C0; P=[]
            for j in range(N):
                s=j*STEP; w=1-math.exp(-s*(.95 if flat else .42)); z=math.sin(q)*(1-w)+math.copysign(.03 if flat else .10,math.sin(q))*w+((.62 if flat else 1.05)*nz(s*(.16 if flat else .22)+t*.05,i+20)+.16*nz(s*.5+t*.1,i+30))*soft(.3,4,s); d=Vector((math.copysign(math.sqrt(max(.05,1-z*z)),math.cos(q)),dep*w+(.70 if flat else 1.0)*nz(s*(.14 if flat else .19)-t*.04,i+40)*soft(.3,4,s),z)).normalized(); P.append(p.copy()); p=p+d*STEP
            F=transport(P,u0); a,b=[],[]
            for j,(c,(u,v)) in enumerate(zip(P,F)):
                s=j*STEP; e=soft(0,2.6,s); tw,r,gr=loose(s-way(i),i*11); h=W*s+tw*e; r=R*(1+(r-1)*e); g=math.pi+(gr-math.pi)*soft(.4,4,s); a.append(c+r*(math.cos(h)*u+math.sin(h)*v)); b.append(c+r*(math.cos(h+g)*u+math.sin(h+g)*v))
            A.append((a,P)); B.append((b,P))
        lines,fat,rungs,thick=[],[],[],[]; at=lambda L,s:L[int(s/STEP)].lerp(L[int(s/STEP)+1],s/STEP%1)
        for i in range(4):
            o=(i+1)%4; a,b=A[i][0],B[o][0]; g=(b[0]-a[0]).length*1.15+.35; mid=hermite(a[0],(a[0]-a[1]).normalized()*g,b[0],(b[1]-b[0]).normalized()*g,30); lines.append(a[::-1]+mid+b)
            ra=[swell(j*STEP-way(i),i*11,1,RISE) for j in range(N)]; rb=[swell(j*STEP-way(o),o*11,-1,RISE) for j in range(N)]; fat.append(ra[::-1]+[ra[0]+(rb[0]-ra[0])*k/30+.45*math.exp(-((k/30-.5)/.13)**2) for k in range(1,30)]+rb)
            for j in range(math.ceil((.25-way(i))/RISE),int((LEN-1-way(i))/RISE)):
                m=j*RISE+way(i); l=lean(j,i*11)*RISE*min(1,m/1.5); x,y=at(A[i][0],max(0,m+l)),at(B[i][0],max(0,m-l)); ax=(at(A[i][1],m+.2)-at(A[i][1],m)).normalized(); rungs.append(pair(x,y,j,i*11,ax)); thick.append(girth(j,i*11))
        st.tubes(lines,fat); rg.tubes(rungs,thick); four.rotation_euler=(.05*math.sin(t*.8),t*.05,0)
    EACH.append(each)
    area((5,15,13),(0,0,.5),16000,7,5,(.34,.58,1)); area((-14,3,6),(0,0,0),1700,1.2,6,(.42,.66,1)); area((7,-8,7),(1,0,0),260,3,4,(.62,.78,1))
    def sky(w):
        p=w.pos(); sun=(4.2,16,8.5); near=w.f("POWER",w.span(w.v("DISTANCE",p,sun),2,30,1,0),1.8); bank=w.span(w.noise(p,.15,6,.58,.5,9.0,.5),.36,.68,.22,1.3); wide=w.span(w.noise(w.v("NORMALIZE",w.v("SUBTRACT",p,sun)),4.5,3,.5,.3,2.0),.36,.70,.35,1.25); q=w.f("MULTIPLY",bank,w.level(((0,.095),(40,.066),(LAST,.052)))); lit=w.f("MULTIPLY",near,wide)
        cu,cl=puffs(w,p,sun,((0,.24),(26,.12),(60,.050),(LAST,.036)))
        return w.f("ADD",q,cu),w.f("MULTIPLY",w.f("MULTIPLY_ADD",lit,1.9,.012),w.f("MULTIPLY_ADD",cl,.55,q)),w.ramp(lit,(0,(.004,.010,.030)),(.35,(.016,.080,.26)),(1,(.30,.60,1))),.5
    volume("sky",(60,42,32),(0,14,0),sky); sn=glow("sn",(.55,.76,1),.8); drifting(4200,((-9,9),(-10,-3),(-6,6)),.0055,sn,(.3,0,.3),(-.4,0,-.3)); drifting(3000,((-12,12),(-4,6),(-8,8)),.0095,sn,(.1,0,.2),(-.2,0,-.2)); drifting(1500,((-14,14),(2,11),(-9,9)),.017,sn,(.1,0,.1),(-.1,0,-.1)); drifting(46,((-3,3),(-11.4,-9.2),(-2,2)),.0055,sn,(.2,0,.2),(-.3,0,-.2))
    debris(150,((-9,9),(-7,4),(-6,6)),.050,kk,(.3,0,.25),(-.35,0,-.25)); camera((-.6,-13.2,.6),(0,0,0),22 if flat else 33,1.6,(0,-1.2,0)); key(sc.camera,"location",((0,(-1.1,-14.0,1.0)),(LAST,(.1,-12.4,.2))))
def film_uptake():
    """Natural transformation. A bacterium pulls foreign DNA in through a ring of protein in its outer membrane; the light comes from inside the cell."""
    world((.0010,.0003,.0002)); k=hide("k",(.024,.014,.012),.28,.25,.5,.12); sk=hide("sk",(.075,.030,.025),.40,.0,0,.30,4.2,(.36,.60)); pr=hide("pr",(.050,.022,.018),.36,.05,0,.07,1.6,(.28,.44))
    c=Vector((2.75,1.2,0)); n=Vector((-.80,-.60,.02)).normalized(); e=n.cross(Vector((0,0,1))).normalized(); g=e.cross(n); HOLE=2.02; r_=random.Random(12)
    mouth=lambda q:HOLE*(1+.17*noise.noise(Vector((1.25*math.cos(q),1.25*math.sin(q),4.2)))+.075*noise.noise(Vector((3.1*math.cos(q),3.1*math.sin(q),9.1))))
    # the wall of the cell: curved, swollen around the mouth, uneven at every scale
    M=420; rows=[]
    for a in range(22): u=a/22; rows.append((None,u))
    r=0
    while r<34: rows.append((r,1)); r+=.055+.022*r
    V=[]
    for r,u in rows:
        for j in range(M):
            q=2*math.pi*j/M; w=mouth(q); x=math.cos(q); y=math.sin(q)
            if r is None: rr=w*(1+.30*(1-u)**2+.05*math.sin(u*9+q*3)); h=-2.3+2.35*u+.10*noise.noise(Vector((x*2,y*2,u*3)))
            else:
                rr=w+r; X,Y=rr*x,rr*y; v=Vector((X,Y,1.7)); near=math.exp(-(r/2.6)**2); lip=(.70+.60*noise.noise(Vector((1.7*x,1.7*y,2.2))))*math.exp(-((r-.95)/.80)**2)
                fold=1-abs(noise.noise(v*.62+Vector((0,0,5)))*2); h=.05+lip*.85-(X*X/46+Y*Y/92)+.95*noise.noise(v*.20)*(1-near)+.34*fold**2*(1-.5*near)+.17*noise.noise(v*1.35)+.075*noise.noise(v*3.1)+.035*noise.noise(v*6.7)
            V.append(tuple(c+rr*(x*e+y*g)+n*h))
    me=bpy.data.meshes.new("cell"); me.from_pydata(V,[],[(i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j) for i in range(len(rows)-1) for j in range(M)]); me.materials.append(sk)
    for q in me.polygons: q.use_smooth=True
    link(bpy.data.objects.new("cell",me))
    # the ring of protein: thirteen parts, no two alike
    parts=[]
    for i in range(13):
        q=2*math.pi*i/13+r_.uniform(-.11,.11); z=r_.uniform(.46,.70); w=mouth(q)+z*.72; long=r_.uniform(1.05,1.55); tall=r_.uniform(.85,1.25)
        def lump(v,i=i,z=z): d=v.normalized(); return v*(1+.34*noise.noise(d*1.25+Vector((i*3.1,0,0)))+.05*noise.noise(d*3.0+Vector((0,i*2.3,0))))
        o=ball(pr,z,5,(w*math.cos(q),w*math.sin(q),.42+r_.uniform(-.16,.26)),lump); o.scale=(long,r_.uniform(.95,1.2),tall); o.rotation_euler=(r_.uniform(-.3,.3),r_.uniform(-.35,.15),q); parts.append(o)
    ring=empty(parts); ring.matrix_world=Matrix.Translation(c)@Matrix((e,g,n)).transposed().to_4x4()
    R,RISE,PITCH,STEP=1.02,.39,4.1,.045; W=2*math.pi/PITCH; st,rg=Live(k,.156),Live(k,.085)
    def each(f):
        t=f/FPS; move=-.62*t; way=Vector((-1,-.42,.02)).normalized()
        def head(s):  # which way the thread points: straight at the mouth, in long loose curves away from it
            o=soft(.2,2.4,s); base=n.lerp(way,soft(3,9,s)); return (base+o*((-.92*math.cos(.56*(s-1.1)+t*.05)+.38*nz(s*.34-t*.06,50))*g+(.34*math.sin(.50*s+.6+t*.08)+.34*nz(s*.30-t*.05,52))*e)+(1-o)*(.25*nz(s*.2-t*.05,54)*g+.25*nz(s*.2,55)*e)).normalized()
        half=int(13/STEP); near,deep=[c.copy()],[]; q=c.copy()
        for i in range(1,int(28/STEP)-half): q=q+head(i*STEP)*STEP; near.append(q.copy())
        q=c.copy()
        for i in range(1,half+1): q=q-head(-i*STEP)*STEP; deep.append(q.copy())
        P=deep[::-1]+near
        F=transport(P,e)
        def spot(m): x=min(max(0,(m+move+13)/STEP),len(P)-1.001); i=int(x); return P[i].lerp(P[i+1],x-i),F[i]
        def at(m,side): o,(u,v)=spot(m); tw,r,gr=loose(m,3); q=W*m+tw+(0 if side>0 else gr); return o+R*r*(math.cos(q)*u+math.sin(q)*v)
        lo,hi=-13-move+.1,14.4-move; M_=[lo+j*STEP for j in range(int((hi-lo)/STEP))]; st.tubes([[at(m,q) for m in M_] for q in (1,-1)],[[swell(m,3,q,RISE) for m in M_] for q in (1,-1)]); rungs,thick=[],[]
        for j in range(math.ceil(lo/RISE)+1,int(hi/RISE)-1): m=j*RISE; l=lean(j,3)*RISE; rungs.append(pair(at(m+l,1),at(m-l,-1),j,3,(spot(m+.2)[0]-spot(m)[0]).normalized())); thick.append(girth(j,3))
        rg.tubes(rungs,thick)
    EACH.append(each); L=8.5; sun=c-n*L
    area(tuple(sun-n*2),tuple(c),12000,5,5,(1,.100,.042)).data.volume_factor=0; dry=[area(tuple(c+n*2.6),tuple(c),260,3,3,(1,.12,.05)),area(tuple(c-n*3.0),tuple(c+n),1200,3.4,3.4,(1,.16,.07)),area(tuple(c+n*3.2+g*10-e*5),tuple(c-g*1.0+e),3400,6,1.2,(1,.26,.17)),area((-13,-6,7),(-2,-1,0),620,1.0,8,(1,.40,.28))]
    for o in dry: o.data.volume_factor=0
    dry[0].data.use_shadow=False  # it hangs inside the helix: a passing rung would switch it off
    area((-6,-12,-4),(0,0,0),60,3,4,(1,.50,.40)).data.volume_factor=0
    def beam(w):
        p=w.pos(); d=w.v("SUBTRACT",p,tuple(c)); h=w.v("DOT_PRODUCT",d,tuple(n)); rad=w.v("LENGTH",w.v("SUBTRACT",d,w.v("SCALE",tuple(n),scale=h))); rho=w.f("MULTIPLY",rad,w.f("DIVIDE",L,w.f("MAXIMUM",w.f("ADD",h,L),.5)))
        ray=w.span(w.noise(w.v("NORMALIZE",w.v("SUBTRACT",p,tuple(sun))),16,3,.5,.5,2.0),.38,.68,.45,1.2); front=w.f("MULTIPLY",w.f("MULTIPLY",w.span(rho,HOLE*.55,HOLE*1.06,1,0),w.span(h,-1,17,1,.05)),ray); lit=front
        bank=w.span(w.noise(p,.22,6,.58,.6,9.0,.4),.34,.68,.45,1.25); out_=w.span(h,-.7,-.1,0,1); q=w.f("MULTIPLY",w.f("MULTIPLY",bank,out_),.050); cu,cl=puffs(w,p,tuple(-n),((0,.20),(26,.090),(60,.032),(LAST,.024)),5.0); cu,cl=w.f("MULTIPLY",cu,out_),w.f("MULTIPLY",cl,out_)
        return w.f("ADD",q,cu),w.f("MULTIPLY",w.f("MULTIPLY_ADD",lit,3.4,.012),w.f("MULTIPLY_ADD",cl,.45,q)),w.ramp(lit,(0,(.05,.003,.002)),(.4,(.62,.030,.012)),(1,(1,.17,.06))),.4
    volume("beam",(60,42,32),(4,10,0),beam)
    # the fire behind the opening is a surface, so that it burns evenly from frame to frame
    w=Net("fire"); p=w.pos(); o=c-n*5; r=w.v("DISTANCE",p,tuple(o+e*1.2+g*.6)); z=w.span(w.noise(p,.30,5,.56,.7,4.0,.5),.30,.70,.55,1.25); m=w.n("Emission"); w.put(m,"Color",w.ramp(w.f("MULTIPLY",w.span(r,0,6.5,1,.30),z),(0,(.10,.006,.003)),(.45,(.55,.036,.011)),(1,(1,.150,.048)))); w.put(m,"Strength",1.15)
    me=bpy.data.meshes.new("fire"); V=[o+9*(math.cos(q*math.pi/32)*e+math.sin(q*math.pi/32)*g) for q in range(64)]; me.from_pydata([tuple(v) for v in V],[],[tuple(range(64))]); me.materials.append(w.done(m.outputs[0])); fire=bpy.data.objects.new("fire",me); link(fire); fire.visible_shadow=False
    sn=glow("sn",(1,.36,.22),.9); drifting(4000,((-9,9),(-10,-2),(-6,6)),.0055,sn,(.5,.2,.1),(-.5,-.2,-.1)); drifting(2600,((-10,7),(-4,3),(-6,6)),.0095,sn,(.4,.2,.1),(-.4,-.2,-.1)); drifting(900,((-14,2),(0,9),(-8,8)),.016,sn,(.3,.1,.1),(-.3,-.1,-.1)); drifting(46,((-5.5,-.5),(-11.2,-9),(-1.6,2.6)),.0055,sn,(.3,.1,.1),(-.3,-.1,-.1))
    debris(140,((-9,3),(-7,1),(-5,5)),.050,pr,(.5,.2,.1),(-.5,-.2,-.1))
    camera((-3.0,-13.0,.8),(-.3,0,.05),29,1.8,tuple(c+n*3.4)); key(sc.camera,"location",((0,(-3.6,-13.6,1.1)),(LAST,(-2.5,-12.3,.5))))
