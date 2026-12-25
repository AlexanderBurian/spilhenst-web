"""Instruments for genetic engineering, in painted metal and steel, with the wordmark cut into them. Loaded by film.py after desk.py. One unit is ten centimetres."""
import bmesh,re
LOOK=("AgX","AgX - Medium High Contrast",0); TRACE=True
D_=re.search(r' d="([^"]+)"',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","src","assets","img","logo.svg"),encoding="utf-8").read()).group(1)
def outlines(n=7):
    """The nineteen closed shapes of the wordmark, 1552 by 100, y down."""
    R=[]
    for sub in D_.split("M")[1:]:
        P=[]
        for c,a in re.findall(r"([MLQ]?)([^MLQZ]+)","M"+sub):
            v=[float(x) for x in a.split()]
            if c=="Q": p=Vector(P[-1]); q,r=Vector(v[:2]),Vector(v[2:]); P+=[tuple((1-t)**2*p+2*t*(1-t)*q+t*t*r) for t in (i/n for i in range(1,n+1))]
            else: P.append(tuple(v))
        if (Vector(P[0])-Vector(P[-1])).length<.01: P.pop()
        R.append(P)
    return R
def mark(width,out,into,m,wrap=0):
    """The wordmark as solid letters facing -y, its middle at the origin, reaching out towards the viewer and into the body behind it. wrap bends it onto a cylinder of that radius around z."""
    k=width/1552; bm=bmesh.new()
    for P in outlines():
        f=[bm.verts.new(((x-776)*k,-out,(50-y)*k)) for x,y in P]; g=[bm.verts.new(((x-776)*k,into,(50-y)*k)) for x,y in P]; n=len(P); bm.faces.new(f); bm.faces.new(g[::-1])
        for i in range(n): bm.faces.new((f[(i+1)%n],f[i],g[i],g[(i+1)%n]))
    if wrap:
        for i in range(1,160): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=((i/160-.5)*width,0,0),plane_no=(1,0,0))
        for v in bm.verts: a=v.co.x/wrap; r=wrap-v.co.y; v.co=(r*math.sin(a),-r*math.cos(a),v.co.z)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new("mark"); bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new("mark",me); link(o); return o
def baked(o,smooth=None):
    """Applies every modifier. smooth: the angle in degrees under which two faces share their shading."""
    bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=me
    me.polygons.foreach_set("use_smooth",[smooth is not None]*len(me.polygons))
    if smooth is not None: me.set_sharp_from_angle(angle=math.radians(smooth))
    return o
def cut(o,tools,smooth=None):
    """Takes the tools out of the body. The cut faces keep the material of the tool."""
    for t in tools:
        b=o.modifiers.new("cut","BOOLEAN"); b.object=t; b.operation="DIFFERENCE"; b.solver="EXACT"; b.use_self=True; b.material_mode="TRANSFER"
    baked(o,smooth); [bpy.data.objects.remove(t) for t in tools]; return o
def engrave(o,width,at,m,depth=.05,wrap=0,turn=0,smooth=None):
    """Mills the wordmark into a body. at is the middle of the mark on the surface, or with wrap the height on the axis."""
    t=mark(width,.12,depth,m,wrap); t.location=at; t.rotation_euler.z=turn; return cut(o,[t],smooth)
def brushed(w,p,grain,dist,edge,normal=None):
    b=w.n("Bevel"); b.samples=5; w.put(b,"Radius",edge); u=w.n("Bump"); w.put(u,"Strength",grain); w.put(u,"Distance",dist); w.put(u,"Height",p); w.put(u,"Normal",b.outputs[0]); return u.outputs[0]
def paint(name,c,rough=.44,metal=.30,grain=.10,edge=.014):
    """Satin ceramic paint on metal: a fine tooth, faint clouds of wear, soft edges that catch the light."""
    w=Net(name); b=w.n("BsdfPrincipled"); p=w.pos(); z=w.noise(p,.55,6,.62); w.put(b,"Base Color",w.v("SCALE",c,scale=w.span(z,.3,.7,.84,1.12))); w.put(b,"Metallic",metal); w.put(b,"Roughness",w.f("ADD",w.span(w.noise(p,1.7,7,.68,0,3),.32,.68,rough-.08,rough+.08),w.span(w.noise(p,40,2),.3,.7,-.03,.03)))
    w.put(b,"Normal",brushed(w,w.noise(p,90,2,.5),grain,.004,edge)); return w.done(b.outputs[0])
def steel(name,c=(.50,.51,.52),rough=.27,along=0,centre=None,edge=.012,grain=.10):
    """Bare metal with the lines of the tool: along an axis, or turned around a centre."""
    w=Net(name); b=w.n("BsdfPrincipled"); p=w.pos()
    if centre is None: s=[70,70,70]; s[along]=.8; q=w.v("MULTIPLY",p,tuple(s))
    else: d=w.v("SUBTRACT",p,centre); q=w.n("CombineXYZ"); w.put(q,0,w.f("MULTIPLY",w.v("LENGTH",w.v("MULTIPLY",d,(1,1,0))),75)); w.put(q,1,w.f("MULTIPLY",w.axis(d,2),75)); q=q.outputs[0]
    l=w.noise(q,1,3,.6); w.put(b,"Base Color",(*c,1)); w.put(b,"Metallic",1.0); w.put(b,"Roughness",w.f("ADD",w.span(w.noise(p,.9,6,.65),.3,.7,rough-.06,rough+.09),w.span(l,.3,.7,-.05,.05))); w.put(b,"Normal",brushed(w,l,grain,.004,edge)); return w.done(b.outputs[0])
def glassy(name,c=(1,1,1),rough=0,ior=1.47):
    w=Net(name); b=w.n("BsdfPrincipled"); w.put(b,"Base Color",(*c,1)); w.put(b,"Roughness",rough); w.put(b,"Transmission Weight",1.0); w.put(b,"IOR",ior); x=w.n("MixShader"); w.put(x,0,w.n("LightPath").outputs["Is Shadow Ray"]); w.put(x,1,b.outputs[0]); w.put(x,2,w.n("BsdfTransparent").outputs[0]); return w.done(x.outputs[0])
def revolve(P,m,loc=(0,0,0),seg=200,smooth=32):
    """A turned part from its profile, a list of (radius, height) going up."""
    V,F=[],[]; n=len(P)
    for r,z in P: V+=[(max(r,1e-5)*math.cos(TAU_*i/seg),max(r,1e-5)*math.sin(TAU_*i/seg),z) for i in range(seg)]
    for j in range(n-1): F+=[(j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i) for i in range(seg)]
    F+=[tuple(range(seg))[::-1],tuple((n-1)*seg+i for i in range(seg))]
    me=bpy.data.meshes.new("rev"); me.from_pydata(V,[],F); me.materials.append(m); me.polygons.foreach_set("use_smooth",[True]*len(F)); me.set_sharp_from_angle(angle=math.radians(smooth)); o=bpy.data.objects.new("rev",me); o.location=loc; link(o); return o
TAU_=2*math.pi
ROD={}
def rod(loc,r,h,m,seg=32):
    """A plain pin along z. Pins of one size share their mesh."""
    k=(round(r,4),round(h,4),m.name,seg)
    if k not in ROD: e=min(.02,h*.15,r*.2); o=revolve([(0,-h/2),(r-e,-h/2),(r,-h/2+e),(r,h/2-e),(r-e,h/2),(0,h/2)],m,seg=seg,smooth=50); ROD[k]=o.data; bpy.data.objects.remove(o)
    o=bpy.data.objects.new("rod",ROD[k]); o.location=loc; link(o); return o
def aim(o,p,n):
    """Puts a part made along z at p, its top towards n."""
    o.location=p; o.rotation_euler=Vector(n).to_track_quat("Z","Y").to_euler(); return o
SCREW={}
def screws(P,n,r,m,gap):
    """Socket head screws sunk into a surface with the normal n. gap is the dark ring around each."""
    k=(m.name,round(r,4))
    if k not in SCREW:
        s=24; hexa=lambda a,q:q*math.cos(math.pi/6)/math.cos((a%(math.pi/3))-math.pi/6); R=[[(q*math.cos(a),q*math.sin(a),z) for a,q in ((TAU_*i/s,f(TAU_*i/s)) for i in range(s))] for f,z in ((lambda a:r*1.20,.0012),(lambda a:r*1.0,.0012),(lambda a:r,r*.10),(lambda a:r*.90,r*.20),(lambda a:hexa(a,r*.56),r*.20),(lambda a:hexa(a,r*.56),-r*.02))]
        V=sum(R,[]); F=[(j*s+i,j*s+(i+1)%s,(j+1)*s+(i+1)%s,(j+1)*s+i) for j in range(5) for i in range(s)]+[tuple(5*s+i for i in range(s))]; me=bpy.data.meshes.new("screw"); me.from_pydata(V,[],F); me.materials.append(m); me.materials.append(gap)
        for i,f in enumerate(me.polygons): f.material_index=1 if i<s or i>=4*s else 0
        SCREW[k]=me
    for i,p in enumerate(P): o=bpy.data.objects.new("screw",SCREW[k]); link(o); aim(o,p,n); o.rotation_euler.rotate_axis("Z",i*1.7)
def front(w,h,t,r,m,x,y,z,bev=.03):
    """A plate that stands and faces -y. Its back is at y."""
    o=plate(w,h,t,r,m,(x,y,z),bev,4); o.rotation_euler=(math.pi/2,0,0); return o
def ring(n,r,z=0,a0=0): return [Vector((r*math.cos(a0+TAU_*i/n),r*math.sin(a0+TAU_*i/n),z)) for i in range(n)]
def knurl(r,h,m,loc,n=60,deep=.035):
    """A grip: a ring with fine teeth."""
    V,F=[],[]
    for z in (0,h): V+=[((r-(deep if i%2 else 0))*math.cos(TAU_*i/(2*n)),(r-(deep if i%2 else 0))*math.sin(TAU_*i/(2*n)),z) for i in range(2*n)]
    s=2*n; F=[(i,(i+1)%s,s+(i+1)%s,s+i) for i in range(s)]+[tuple(range(s))[::-1],tuple(range(s,2*s))]; me=bpy.data.meshes.new("kn"); me.from_pydata(V,[],F); me.materials.append(m); o=bpy.data.objects.new("kn",me); o.location=loc; link(o); return o
def honey(w,h,t,cell,m,x,y,z):
    """A honeycomb grille that faces -y."""
    V,F=[],[]; dx=cell*math.sqrt(3); dz=cell*1.5; j=0; zz=-h/2+cell
    while zz<=h/2-cell+1e-6:
        xx=-w/2+dx/2+(dx/2 if j%2 else 0)
        while xx<=w/2-dx/2+1e-6:
            b=len(V)
            for q,yy in ((1.0,0),(.80,0),(.80,t),(1.0,t)): V+=[(xx+cell*q*math.sin(TAU_*i/6),yy,zz+cell*q*math.cos(TAU_*i/6)) for i in range(6)]
            for k in range(3): F+=[(b+k*6+i,b+k*6+(i+1)%6,b+k*6+6+(i+1)%6,b+k*6+6+i) for i in range(6)]
            xx+=dx
        zz+=dz; j+=1
    me=bpy.data.meshes.new("honey"); me.from_pydata(V,[],F); me.materials.append(m); o=bpy.data.objects.new("honey",me); o.location=(x,y,z); link(o); return o
def windows(n,step,w,h,z,power,c,place):
    """Tall workshop windows with bars. place turns a point (along, depth, height) into the room."""
    g=glow("day",c,power); d=solid("bar",(.012,.013,.014),.5)
    for i in range(n):
        a=(i-(n-1)/2)*step
        def quad(x0,x1,z0,z1,dep,m): me=bpy.data.meshes.new("q"); me.from_pydata([place(x0,dep,z0),place(x1,dep,z0),place(x1,dep,z1),place(x0,dep,z1)],[],[(0,1,2,3)]); me.materials.append(m); link(bpy.data.objects.new("q",me))
        quad(a-w/2,a+w/2,z-h/2,z+h/2,0,g)
        for k in range(5): q=a-w/2+w*k/4; quad(q-.22,q+.22,z-h/2,z+h/2,.4,d)
        for k in range(7): q=z-h/2+h*k/6; quad(a-w/2,a+w/2,q-.16,q+.16,.45,d)
def hall(floor=0,power=3.2,c=(.80,.90,1),side=1,wet=1):
    """A dark assembly hall: high windows behind and at one side, a damp concrete floor."""
    world((.10,.13,.17),.05); w=Net("floor"); b=w.n("BsdfPrincipled"); p=w.pos(); z=w.noise(p,.045,7,.6); s=w.noise(p,1.4,6,.65)
    w.put(b,"Base Color",w.ramp(s,(.25,(.030,.032,.034)),(.75,(.074,.077,.080)))); w.put(b,"Roughness",w.f("ADD",w.span(z,.44,.56,.07 if wet else .34,.46),w.span(s,.3,.7,-.03,.06))); u=w.n("Bump"); w.put(u,"Strength",w.span(z,.44,.56,.01,.22)); w.put(u,"Distance",.05); w.put(u,"Height",s); w.put(b,"Normal",u.outputs[0])
    bpy.ops.mesh.primitive_plane_add(size=420,location=(0,40,floor)); bpy.context.object.data.materials.append(w.done(b.outputs[0]))
    wall=paint("wall",(.030,.034,.038),.6,0,.2); box((0,92,floor+40),(420,1,80),wall,0); box((-side*96,0,floor+40),(1,300,80),wall,0)
    windows(6,34,22,34,floor+24,power,c,lambda a,d,z:(a,91-d,z)); windows(5,36,22,34,floor+26,power*1.25,c,lambda a,d,z:(-side*(95-d),a,z))
    for i in range(7): x=(i-3)*34+17; box((x,86,floor+40),(1.6,3.2,80),wall,.1)
def bench(m,z=0,w=60,d=22): plate(w,d,.55,.3,m,(0,0,z-.55),.05,3)
def hose(P,r,m,n=26):
    """A line that leaves its first point and enters its last along the given directions. P: point, direction, point, direction."""
    p,a,q,b=(Vector(v) for v in P); return tube([p]+[(2*t**3-3*t*t+1)*p+(t**3-2*t*t+t)*a+(-2*t**3+3*t*t)*q+(t**3-t*t)*b for t in (i/n for i in range(1,n))]+[q],r,m,res=6)
def film_rotor():
    """The rotor of an ultracentrifuge: one turned block of black titanium that holds eight tubes."""
    hall(-9,3.4); blk=paint("ti",(.050,.054,.060),.34,.70,.05,.02); st=steel("st",centre=(0,0,0),rough=.22); raw=steel("raw",(.80,.81,.82),.46); gap=solid("gap",(.004,.004,.004),.8); top=paint("top",(.020,.021,.023),.42,.2)
    bench(top); body=revolve([(0,0),(3.62,0),(3.62,.16),(4.02,.22),(4.30,.50),(4.30,.62),(4.24,.66),(4.24,.74),(4.30,.78),(4.30,1.98),(4.12,2.20),(1.98,3.52),(1.84,3.55),(1.84,3.30),(0,3.30)],blk)
    T=[]; A=[TAU_*(i+.36)/8 for i in range(8)]; tilt=math.radians(23); C=lambda a,s:Vector((3.02*math.cos(a),3.02*math.sin(a),2.86))+s*Vector((-math.sin(tilt)*math.cos(a),-math.sin(tilt)*math.sin(a),math.cos(tilt)))
    for a in A: o=cyl((0,0,0),.60,2.8,raw,72); o.modifiers.clear(); aim(o,C(a,.10),C(a,1)-C(a,0)); T.append(o)
    cut(body,T,30); engrave(body,6.2,(0,0,1.38),raw,.055,4.30,turn=math.radians(-13),smooth=30)
    for i,a in enumerate(A):
        if i in (5,): continue
        n=C(a,1)-C(a,0); parts=[revolve([(0,-1.2),(.555,-1.2),(.555,.20),(.50,.24),(0,.24)],st,seg=80),knurl(.50,.34,st,(0,0,.24),46,.03),revolve([(0,.58),(.44,.58),(.44,.62),(.40,.66),(.16,.66),(.14,.52),(0,.52)],st,seg=64)]
        aim(empty(parts),C(a,0),n)
    revolve([(1.78,3.22),(1.78,3.44),(1.70,3.50),(1.30,3.50),(1.26,3.40),(1.26,3.22)],st); knurl(1.12,.62,blk,(0,0,3.34),72,.045); revolve([(0,3.94),(1.04,3.94),(1.04,4.02),(.98,4.08),(.40,4.08),(.40,3.80),(0,3.80)],st); screws(ring(6,1.52,3.50),(0,0,1),.085,raw,gap)
    area((-9,-3,13),(0,0,2),1300,5,9,(.86,.93,1)); area((10,4,6),(0,0,1.5),900,1.6,9,(1,.93,.84)); area((-5,-17,2.6),(0,-4,1.4),420,9,2.2,(.92,.96,1))
    camera((-4.6,-19.6,6.0),(.25,0,1.75),62,.13,(-.4,-4.2,1.5)); key(sc.camera,"location",((0,(-5.4,-19.4,6.2)),(LAST,(-3.8,-19.8,5.8)))); straight(sc.camera)
def film_node():
    """A stack of computers for sequence work: sealed cases, cooled by their own fins."""
    hall(-9,3.0,side=-1); case=paint("case",(.095,.102,.110),.44); dark=paint("dark",(.014,.015,.017),.50,.2); raw=steel("raw",(.80,.81,.82),.44); fin=steel("fin",(.115,.120,.128),.36,1); gap=solid("gap",(.003,.003,.003),.8); rub=solid("rub",(.010,.010,.010),.62); amb=paint("amb",(.62,.30,.035),.5,0); st=steel("st",rough=.24)
    bench(paint("top",(.020,.021,.023),.42,.2)); H=2.05
    for k in range(3):
        z=.45+k*(H+.10); box((0,4.6,z+H/2),(8.7,9.0,H-.10),dark,.05); f=front(9.2,H,.30,.10,case,0,.10,z+H/2,.045)
        well=front(2.0,1.24,.9,.07,dark,-3.25,.45,z+H/2,0); well.name="tool"; cut(f,[well]); honey(1.98,1.22,.20,.098,case,-3.25,-.13,z+H/2)
        if k==1: engrave(f,5.1,(.80,-.20,z+H/2+.06),raw,.05)
        else:
            for j in range(3): x=-.72+j*1.12; aim(empty([revolve([(0,0),(.40,0),(.40,.10),(.33,.12),(.33,.20),(0,.20)],dark,seg=64),knurl(.30,.34,st if (j+k)%2 else dark,(0,0,.18),40,.022),revolve([(0,.50),(.27,.50),(.27,.54),(.24,.58),(0,.58)],dark,seg=64)]),(x,-.20,z+H/2),(0,-1,0))
        screws([Vector((sx*4.36,-.20,z+q)) for sx in (-1,1) for q in (.24,H-.24)]+[Vector((x,-.20,z+q)) for x in (-2.02,.8) for q in (.16,H-.16)],(0,-1,0),.085,raw,gap)
        for sx in (-1,1):
            x=sx*3.86; tube([Vector((x,-.20,z+.30)),Vector((x,-.62,z+.32)),Vector((x,-.80,z+.46)),Vector((x,-.80,z+H-.46)),Vector((x,-.62,z+H-.32)),Vector((x,-.20,z+H-.30))],.085,st,res=8) if sx>0 else None
        plate(.42,.05,.02,.02,glow("led",(.86,.94,1),5),(3.02,0,0),0).matrix_world=Matrix.Translation((3.05,-.20,z+.34))@Matrix.Rotation(math.pi/2,4,"X")
    zt=.45+3*(H+.10)-.10; V,F=[],[]
    for i in range(46):
        x=-4.28+i*8.56/45; b=len(V); V+=[(x+sx*.034*q,y,zz) for zz,q in ((zt,1.25),(zt+.80,.85)) for y in (.2,9.0) for sx in (-1,1)]; F+=[(b,b+1,b+5,b+4),(b+2,b+3,b+7,b+6)[::-1],(b,b+4,b+6,b+2),(b+1,b+3,b+7,b+5),(b+4,b+5,b+7,b+6)]
    me=bpy.data.meshes.new("fins"); me.from_pydata(V,[],F); me.materials.append(fin); link(bpy.data.objects.new("fins",me)); box((0,4.6,zt+.02),(8.7,9.0,.08),dark,.02)
    for sx in (-1,1):
        for y in (.55,8.6): box((sx*4.86,y,3.75),(.34,.62,7.9),case,.035); screws([Vector((sx*5.03,y,.55+j*.62)) for j in range(11)],(sx,0,0),.075,raw,gap)
        for z in (.12,7.52): box((sx*4.86,4.6,z),(.30,7.6,.30),case,.03)
        box((sx*4.86,.233,6.95),(.342,.02,.30),amb,0)
    for sx in (-1,1):
        for y in (.6,8.5): revolve([(0,-.0),(.34,0),(.34,.05),(.2,.10),(0,.10)],rub,(sx*4.6,y,0),48)
    for j in range(3): x=-.72+j*1.12; hose([(x,-.75,.45+H/2),(0,-1.9,-.1),(x+2.4+j*.35,-3.4-j*.7,.10),(5.0,-.8,0)],.115,rub,40)
    area((9,-10,10),(0,0,4),3200,4,10,(.88,.94,1)); area((-13,-3,8),(-4,2,4),2200,1.8,10,(1,.93,.85)); area((0,8,17),(0,4,7),1900,12,5,(.80,.90,1)); area((-4,-17,3.2),(.8,0,3.7),520,12,3,(.93,.97,1))
    camera((-9.8,-19.0,10.4),(.35,1.2,3.55),52,.16,(.2,-.2,3.6)); key(sc.camera,"location",((0,(-10.4,-18.7,10.7)),(LAST,(-9.2,-19.3,10.1)))); straight(sc.camera)
def flange(P,n,r,m,ring_):
    """A pipe end held by a clamp: P is where it meets the wall, n where it points."""
    return aim(empty([revolve([(0,0),(r,0),(r,.42),(r*1.45,.44),(r*1.45,.50),(0,.50)],m,seg=72),revolve([(r*1.2,.36),(r*1.66,.36),(r*1.70,.40),(r*1.70,.60),(r*1.66,.64),(r*1.2,.64)],ring_,seg=72),revolve([(0,.50),(r*1.45,.50),(r*1.45,.56),(r,.58),(r,.95),(0,.95)],m,seg=72),box((r*1.95,0,.50),(r*.8,.13,.13),ring_,.03),box((r*2.3,0,.50),(.10,.24,.16),ring_,.03)]),P,n)
def film_vessel():
    """A bioreactor: a polished steel vessel with its lid, its stirrer and its pipes."""
    hall(-5,1.7,side=1); st=steel("st",(.56,.57,.58),.20,centre=(0,0,0),grain=.05); pol=steel("pol",(.60,.61,.62),.14,2,grain=.03); raw=steel("raw",(.86,.87,.88),.46); dk=paint("dk",(.030,.033,.037),.42); gap=solid("gap",(.003,.003,.003),.8); w=Net("medium"); e=w.n("Emission"); p=w.pos(); w.put(e,"Color",w.ramp(w.f("ADD",w.span(w.axis(p,2),5.2,6.3,.95,.10,False),w.f("MULTIPLY",w.f("SUBTRACT",w.noise(p,3.2,5,.6),.5),.5)),(.05,(.010,.003,.001)),(.55,(.34,.075,.006)),(.95,(1,.40,.06)))); w.put(e,"Strength",.75); med=w.done(e.outputs[0]); g=glassy("sight",rough=.02); R=3.0
    dome=lambda z,h,r=R,n=16,up=1:[(r*math.cos(math.pi/2*i/n),z+up*h*math.sin(math.pi/2*i/n)) for i in range(n+1)]
    body=revolve(dome(-.2,1.15,up=-1)[::-1]+[(R,.02),(R+.03,.05),(R+.03,.10),(R,.13),(R,5.02),(R+.03,5.05),(R+.03,5.10),(R,5.13),(R,6.50),(R+.34,6.54),(R+.34,6.84),(0,6.84)],st,seg=320,smooth=24)
    band=revolve([(R-.1,2.42),(R+.09,2.42),(R+.12,2.45),(R+.12,3.75),(R+.09,3.78),(R-.1,3.78)],dk,seg=360,smooth=24); engrave(band,4.7,(0,0,3.10),raw,.07,R+.12,turn=math.radians(-16),smooth=24)
    revolve([(0,6.88),(R+.34,6.88),(R+.34,7.18),(R+.04,7.22)]+dome(7.22,1.05)[1:],st,seg=320,smooth=24)
    for i,p in enumerate(ring(16,R+.22,7.18)): rod(p+Vector((0,0,.10)),.085,.28,pol,24); rod(p+Vector((0,0,.06)),.15,.13,pol,6); rod(p+Vector((0,0,-.36)),.15,.13,pol,6)
    revolve([(0,8.1),(.95,8.1),(.95,8.36),(.62,8.42),(.62,8.9),(.86,8.94),(.86,9.06),(0,9.06)],pol,seg=120); knurl(.80,1.9,dk,(0,0,9.06),30,.09); revolve([(0,10.96),(.82,10.96),(.82,11.10),(.70,11.22),(0,11.22)],dk,seg=96)
    out=lambda a,e:Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))
    for a,r in ((-2.35,.24),(-1.75,.18),(-1.15,.24),(-.45,.20),(.4,.24),(1.4,.2),(2.6,.24)): flange(Vector((1.95*math.cos(a),1.95*math.sin(a),7.90)),(0,0,1),r,pol,dk)
    a=math.radians(-138); n=out(a,.0); aim(empty([revolve([(0,0),(.62,0),(.62,.30),(.86,.32),(.86,.56),(.60,.58),(.56,.40),(0,.40)],pol,seg=120),revolve([(0,.41),(.55,.41)],med,seg=80),revolve([(0,.46),(.57,.46),(.57,.52),(0,.52)],g,seg=80)]),Vector((R*math.cos(a),R*math.sin(a),5.78))-n*.04,n); screws([Vector((R*math.cos(a),R*math.sin(a),5.78))+n*.52+.73*(math.cos(k)*Vector((-math.sin(a),math.cos(a),0))+math.sin(k)*Vector((0,0,1))) for k in (TAU_*i/8+.2 for i in range(8))],n,.06,pol,gap)
    for a in (math.radians(-38),math.radians(-150)):  # side ports with valves
        for z in (.62,1.45): n=out(a,0); flange(Vector((R*math.cos(a),R*math.sin(a),z)),n,.17,pol,dk)
    for i,(a0,a1,z1) in enumerate(((-1.15,-.62,1.45),(-.45,-.10,.6),(-2.35,-2.75,1.9))):  # pipes from the lid down the side
        p=Vector((1.95*math.cos(a0),1.95*math.sin(a0),8.85)); q=out(a1,0)*(R+1.05); k=.55; P=[p,p+Vector((0,0,.35))]; top=p.z+.95; c=Vector((q.x,q.y,0))
        def bend(A,B,C,n=9): return [(1-t)**2*A+2*t*(1-t)*B+t*t*C for t in (j/n for j in range(n+1))]
        t1=Vector((p.x,p.y,top)); t2=Vector((q.x,q.y,top)); d=(t2-t1).normalized(); tube([p]+bend(t1-Vector((0,0,k)),t1,t1+d*k)+bend(t2-d*k,t2,t2-Vector((0,0,k)))+[Vector((q.x,q.y,-5))],.15,pol,res=10)
        for z in (z1,z1+3.1): flange(Vector((q.x,q.y,z-.25)),(0,0,1),.17,pol,dk)
        box((q.x,q.y,z1+1.7),(.55,.55,.80),pol,.06); aim(empty([rod((0,0,.35),.09,.7,pol,24),knurl(.42,.24,dk,(0,0,.62),18,.05)]),Vector((q.x,q.y,z1+1.7)),out(a1,0))
    for a in (math.radians(-95),math.radians(25),math.radians(145)): rod((2.4*math.cos(a),2.4*math.sin(a),-3.0),.20,4.2,pol,48); rod((2.4*math.cos(a),2.4*math.sin(a),-4.9),.42,.16,dk,48)
    area((-15,-9,9),(0,0,3),3400,2.2,14,(.88,.94,1)); area((14,-10,6),(0,0,4),1500,1.6,12,(1,.92,.82)); area((-2,-20,12),(0,0,4),900,16,3,(.9,.95,1))
    camera((-6.4,-22.5,2.2),(.62,0,4.25),58,.14,(-.8,-3.1,3.2)); key(sc.camera,"location",((0,(-7.0,-22.3,2.1)),(LAST,(-5.8,-22.7,2.3)))); straight(sc.camera)
def film_quantum():
    """A dilution refrigerator: gold plated stages, each colder than the one above, and the lines that reach the processor at the bottom."""
    hall(-14,1.1,side=-1); au=steel("au",(.86,.56,.27),.20,centre=(0,0,0),grain=.05); auv=steel("auv",(.86,.56,.27),.22,2,grain=.04); st=steel("st",(.60,.61,.62),.18,2,grain=.04); body=paint("body",(.045,.049,.054),.40,.45); raw=steel("raw",(.86,.87,.88),.46); dk=paint("dk",(.026,.028,.031),.45); gap=solid("gap",(.003,.003,.003),.8)
    top=revolve([(0,8.3),(3.45,8.3),(3.50,8.35),(3.50,9.75),(3.45,9.80),(3.95,9.84),(3.95,10.20),(0,10.20)],body,seg=360,smooth=24); engrave(top,5.0,(0,0,9.04),raw,.06,3.50,turn=math.radians(-12),smooth=24)
    for p in ring(28,3.72,9.82): rod(p-Vector((0,0,.10)),.13,.16,st,6)
    L=((7.0,3.05,.16),(5.45,2.85,.20),(4.05,2.65,.20),(2.80,2.45,.18),(1.45,2.30,.24)); za=8.3
    for i,(z,r,t) in enumerate(L):
        revolve([(0,z-t),(r-.03,z-t),(r,z-t+.03),(r,z-.03),(r-.03,z),(0,z)],au,seg=240,smooth=30)
        screws(ring(30,r-.14,z),(0,0,1),.045,st,gap); screws(ring(30,r-.14,z-t),(0,0,-1),.045,st,gap); screws(ring(18,r-.52,z-t,.1),(0,0,-1),.060,st,gap)
        for p in ring(3,r-.42,0,.5+i*.35)+ring(3,r-.95,0,1.2-i*.3): rod((p.x,p.y,(za+z)/2),.075,za-z,st if i%2 else auv,28); [rod((p.x,p.y,q),.17,.14,auv,32) for q in (z+.07,za-(.0 if i==0 else L[i-1][2])-.07)]
        for a0,m in ((-2.32,auv),(-1.38,st),(-.55,auv),(.6,st),(2.3,auv)):  # rows of coaxial lines, each with one loop to take up the shrinking
            for k in range(8):
                e=Vector((math.cos(a0),math.sin(a0),0)); f=Vector((-e.y,e.x,0)); b=e*(r-.98 if m is st else r-.80)+f*((k-3.5)*.155); h0=za-(0 if i==0 else L[i-1][2]); rl=.17+.02*nz(k*.9,i); mid=(h0+z)/2+.10*nz(k*1.3+i,4)
                P=[b+Vector((0,0,h0)),b+Vector((0,0,mid+.30))]+[b+f*(rl*math.sin(q))*1.0+e*(.10*q/TAU_-.05)+Vector((0,0,mid+rl*(math.cos(q)-1)*1.0+.20)) for q in (TAU_*j/22 for j in range(1,23))]+[b+Vector((0,0,mid-.12)),b+Vector((0,0,z))]
                tube(P,.021,m,res=4); [rod((b.x,b.y,q),.052,.26,auv if (k+i)%3 else st,16) for q in (z+.15,z-t-.12)]
        za=z-0
    for (z0,r0,h,m) in ((5.45,.72,.85,st),(4.05,.60,.70,auv),(1.45,.78,.86,auv)): revolve([(0,z0),(r0,z0),(r0,z0+.08),(r0-.07,z0+.10),(r0-.07,z0+h-.10),(r0,z0+h-.08),(r0,z0+h),(0,z0+h)],m,seg=120)
    tube([Vector(((.62+.03*math.sin(t*3))*math.cos(t),(.62)*math.sin(t),2.80+.12+.90*t/(TAU_*7))) for t in (TAU_*7*i/420 for i in range(421))],.050,st,res=6)
    for p in ring(3,1.25,0,-1.9): rod((p.x,p.y,.55),.07,1.6,auv,24)
    revolve([(0,-.05),(1.55,-.05),(1.58,-.02),(1.58,.10),(1.55,.13),(0,.13)],au,seg=200); screws(ring(20,1.42,-.05),(0,0,-1),.045,st,gap)
    revolve([(0,-2.35),(.82,-2.35),(.90,-2.27),(.90,-.30),(1.02,-.28),(1.02,-.05),(0,-.05)],au,seg=200); screws(ring(12,.96,-.165),(0,0,-1),.03,st,gap)
    for x in (-5.4,5.4): box((x,0,1),(.55,.55,30),dk,.04); screws([Vector((x,-.275,-9+j*1.1)) for j in range(19)],(0,-1,0),.09,st,gap)
    box((0,0,10.62),(12,1.0,.80),dk,.05); box((0,0,10.62),(1.0,9,.80),dk,.05)
    area((-13,-11,8),(0,0,4),3000,2.4,14,(.90,.95,1)); area((13,-9,4),(0,0,4),2000,2,14,(1,.90,.78)); area((0,-16,-7),(0,0,3),700,12,3,(.9,.95,1)); area((-6,-15,10.5),(-.7,-3.4,9),420,7,1.6,(.93,.97,1))
    camera((-5.2,-24.5,3.6),(.10,0,5.75),50,.14,(-.7,-3.2,7.6)); key(sc.camera,"location",((0,(-6.0,-24.3,3.4)),(LAST,(-4.4,-24.7,3.8)))); straight(sc.camera)
def film_chrom():
    """A chromatography system: two glass columns that part a mixture into bands, and the valves that feed them."""
    hall(-9,2.4,side=1); case=paint("case",(.095,.102,.110),.42); dark=paint("dark",(.016,.0175,.019),.46,.2); raw=steel("raw",(.86,.87,.88),.46); st=steel("st",(.58,.59,.60),.20,2,grain=.05); gap=solid("gap",(.003,.003,.003),.8); g=glassy("glass"); peek=solid("peek",(.42,.33,.20),.42); blue=solid("line",(.02,.09,.22),.30); amb=paint("amb",(.62,.30,.035),.5,0)
    bench(paint("top",(.020,.021,.023),.42,.2)); W_,H=6.2,8.0
    box((0,2.5,.30+H/2),(W_-.12,4.6,H-.1),dark,.08)
    head=front(W_,1.55,.34,.12,case,0,.30,.30+H-.78,.05); engrave(head,5.2,(0,-.04,.30+H-.74),raw,.06)
    low=front(W_,5.95,.34,.12,case,0,.30,.30+3.35,.05); cut(low,[front(2.25,5.15,.9,.10,dark,-1.72,.62,3.68,0)])
    front(W_,.42,.34,.08,dark,0,.30,.52,.03); box((W_/2-.35,-.045,.52),(.34,.02,.10),amb,0)
    for sx in (-1,1): box((sx*(W_/2-.02),2.5,.30+H/2),(.10,4.4,H-.5),case,.03); screws([Vector((sx*(W_/2+.03),y,z)) for y in (.6,4.4) for z in (.9,3.0,5.1,7.2)],(sx,0,0),.08,raw,gap)
    screws([Vector((x,-.04,z)) for x in (-W_/2+.24,W_/2-.24) for z in (7.98,6.98,6.42,.98)],(0,-1,0),.080,raw,gap)
    def bed(name,bands):
        w=Net(name); b=w.n("BsdfPrincipled"); p=w.pos(); z=w.f("ADD",w.axis(p,2),w.f("MULTIPLY",w.f("SUBTRACT",w.noise(p,2.2,3,.5),.5),.10)); c=None
        k=w.n("CombineXYZ"); [w.put(k,i,v) for i,v in enumerate((.62,.63,.62))]; c=k.outputs[0]
        for h,t,q in bands: a=w.f("MULTIPLY",w.span(z,h-t,h,0,1),w.span(z,h,h+t*.55,1,0)); mx=w.n("Mix"); mx.data_type="RGBA"; w.put(mx,0,a); w.put(mx,6,c); w.put(mx,7,(*q,1)); c=mx.outputs[2]
        w.put(b,"Base Color",c); w.put(b,"Roughness",.75); w.put(b,"Subsurface Weight",.25); w.put(b,"Subsurface Scale",.05); return w.done(b.outputs[0])
    B=(bed("bed1",((4.55,.42,(.09,.035,.42)),(3.35,.30,(.02,.16,.42)),(2.55,.24,(.50,.18,.02)))),bed("bed2",((5.05,.30,(.09,.035,.42)),(4.55,.22,(.02,.16,.42)))))
    for i,x in enumerate((-2.28,-1.18)):
        y=-.30; r=.36; z0,z1=1.75,5.65
        o=revolve([(r-.055,z0),(r,z0),(r,z1),(r-.055,z1),(r-.055,z0)],g,(x,y,0),seg=96,smooth=40); revolve([(0,z0+.05),(r-.065,z0+.05),(r-.065,z1-.62-.25*i),(0,z1-.62-.25*i)],B[i],(x,y,0),seg=72)
        for z,up in ((z0,-1),(z1,1)):
            q=[revolve([(0,-.10),(r+.05,-.10),(r+.05,.10),(r+.13,.12),(r+.13,.42),(r+.09,.46),(0,.46)],st,seg=96),knurl(r+.10,.22,dark,(0,0,.46),44,.03),revolve([(0,.68),(.16,.68),(.16,.92),(.10,.94),(0,.94)],peek,seg=6)]; e=empty(q,(x,y,z)); e.rotation_euler.x=0 if up>0 else math.pi
        for z in (2.35,5.05): box((x,.02,z),(.30,.55,.24),st,.03); o=revolve([(r+.01,-.13),(r+.09,-.13),(r+.09,.13),(r+.01,.13),(r+.01,-.13)],st,(x,y,z),seg=96); 
    ports=[]
    for j,(x,z) in enumerate(((.42,5.55),(2.02,5.55),(.42,3.95),(2.02,3.95),(.42,2.35),(2.02,2.35))):
        aim(empty([revolve([(0,0),(.60,0),(.60,.05),(.56,.09),(.50,.09),(.50,.34),(.46,.38),(0,.38)],st,seg=120),revolve([(0,.38),(.22,.38),(.22,.52),(.19,.55),(0,.55)],dark,seg=64)]+[aim(rod((0,0,0),.012,.10,raw,8),(.33*math.cos(a),.33*math.sin(a),.385),(0,0,1)) for a in (TAU_*k/8 for k in range(8))]),(x,-.04,z),(0,-1,0))
        for k in range(8):
            a=TAU_*(k+.5)/8; d=Vector((math.cos(a),0,math.sin(a))); p=Vector((x,-.26,z))+d*.50; aim(empty([revolve([(0,0),(.075,0),(.075,.16),(.05,.20),(.05,.26),(0,.26)],peek if (j+k)%3 else dark,seg=6,smooth=20)]),p,d); ports.append((p+d*.25,d,j,k))
    at={(j,k):(q,d) for q,d,j,k in ports}
    def line(a,b,r,m,far=.9): (p,d),(q,e)=at[a],at[b]; L=(q-p).length; o=Vector((0,-far,0)); hose([p,d*(.7+L*.40)+o,q,-(e*(.7+L*.40)+o)],r,m,44)
    for j in (0,1,2,3): line((j,5),(j+2,2),.034,st); line((j,6),(j+2,1),.034,peek if j%2 else st,1.15)  # each valve feeds the one below it
    for j in (0,2,4): line((j,0),(j+1,3),.034,st,.6); line((j,7),(j+1,4),.034,(blue,peek,blue)[j//2],.8)
    for i,x in enumerate((-2.28,-1.18)):
        for z,up,m in ((5.65+.92,1,st),(1.75-.92,-1,blue)):
            q,d=at[(0,3 if i else 2)] if up>0 else at[(4,4 if i else 5)]; hose([(x,-.30,z),(0,-.3,up*(1.5-.3*i)),q,-(d*1.5+Vector((0,-.8,0)))],.036,m,50)
    for sx in (-1,1):
        for y in (.7,4.3): rod((sx*2.7,y,.13),.30,.34,dark,48)
    area((-11,-13,10),(0,0,4),2600,2.6,11,(.88,.94,1)); area((12,-7,7),(0,0,4),1500,1.6,10,(1,.92,.82)); area((0,-15,14),(0,0,5),900,10,4,(.92,.96,1)); area((-1.7,.36,3.7),(-1.7,-3,3.7),26,1.9,4.4,(.93,.97,1))
    camera((-7.6,-22.6,6.4),(.45,0,4.62),55,.15,(-.2,-.3,5.0)); key(sc.camera,"location",((0,(-8.3,-22.3,6.6)),(LAST,(-6.9,-22.9,6.2)))); straight(sc.camera)
def film_sequencer():
    """A sequencer: a painted steel body with a lit slot, and in the slot the glass on which the bases are read."""
    hall(-9,2.0,side=1); case=paint("case",(.100,.107,.115),.42,.25,.10,.02); dark=paint("dark",(.034,.037,.041),.44); ink=solid("ink",(.006,.0065,.007),.5); raw=steel("raw",(.86,.87,.88),.46); st=steel("st",(.58,.59,.60),.22,0,grain=.05); gap=solid("gap",(.003,.003,.003),.8); g=glassy("glass",(.86,.90,1)); amb=paint("amb",(.62,.30,.035),.5,0)
    bench(paint("top",(.020,.021,.023),.42,.2)); W_=10.4; hx=W_/2
    def side(P,x0,x1,m,bev=.05):
        n=len(P); me=bpy.data.meshes.new("sd"); me.from_pydata([(x0,y,z) for y,z in P]+[(x1,y,z) for y,z in P],[],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new("sd",me); link(o)
        b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=4; b.limit_method="ANGLE"; b.angle_limit=math.radians(20); return o
    lo=[(.10,.45),(.10,4.30),(8.0,4.30),(8.0,.45)]; up=[(.34,6.20),(1.86,9.86),(2.5,10.2),(8.0,10.2),(8.0,6.20)]; side(lo,-hx+.06,hx-.06,ink); side(up,-hx+.06,hx-.06,ink); side([(3.4,4.2),(3.4,6.3),(8.0,6.3),(8.0,4.2)],-hx+.08,hx-.08,case)
    for sx in (-1,1):  # cheeks: one plate each side, open where the slot is
        P=[(-.02,.35),(-.02,4.42),(.30,4.62),(3.3,4.62),(3.5,4.82),(3.5,5.92),(3.3,6.12),(.12,6.12),(1.70,9.98),(2.42,10.34),(8.1,10.34),(8.1,.35)]; o=side(P,sx*hx,sx*(hx+.26),case,.04); screws([Vector((sx*(hx+.26),y,z)) for y,z in ((.35,.75),(.35,4.0),(3.0,4.25),(3.0,6.5),(1.0,6.5),(2.3,9.7),(7.7,9.9),(7.7,.75),(7.7,5.3),(4.2,.75),(5.0,9.9))],(sx,0,0),.10,raw,gap)
        for k in range(9): box((sx*(hx+.262),6.1,1.7+k*.30),(.012,2.6,.10),ink,.0)
    f=front(W_-.10,3.80,.30,.08,dark,0,.10,2.42,.04); cut(f,[front(W_-1.5,1.30,.9,.08,ink,0,.5,1.55,0)]); honey(W_-1.54,1.28,.18,.125,case,0,-.13,1.55); box((-4.15,-.205,3.62),(.80,.02,.09),amb,0); box((3.95,-.205,3.62),(1.1,.02,.05),glow("led",(.86,.94,1),3),0)
    screws([Vector((x,-.20,z)) for x in (-4.9,-1.65,1.65,4.9) for z in (.68,4.04)],(0,-1,0),.09,raw,gap)
    hd=front(W_-.10,3.82,.30,.08,case,0,0,0,.04); engrave(hd,8.5,(0,-.30,.52),raw,.07); T=[Vector((x,-.30,z)) for x in (-4.86,-1.6,1.6,4.86) for z in (-1.62,1.62)]; b4=set(bpy.data.objects); screws(T,(0,-1,0),.09,raw,gap); e=empty([hd]+[o for o in bpy.data.objects if o not in b4]); e.location=(0,1.12,8.06); e.rotation_euler.x=-math.atan2(1.52,3.66)
    # inside the slot
    plate(W_-.3,3.3,.10,.05,st,(0,1.82,4.30),.02); box((0,1.6,4.52),(7.6,.30,.18),st,.03); box((0,2.7,4.52),(7.6,.30,.18),st,.03); plate(3.3,2.0,.24,.08,dark,(-1.9,2.1,4.62),.03)
    w=Net("lanes"); b=w.n("BsdfPrincipled"); p=w.pos(); k=w.f("ABSOLUTE",w.f("SUBTRACT",w.f("FRACT",w.f("MULTIPLY",w.axis(p,1),4.2)),.5)); sp=w.f("GREATER_THAN",w.noise(p,34,1,.5),.62); w.put(b,"Base Color",(.02,.022,.03,1)); w.put(b,"Roughness",.12); w.put(b,"Emission Color",w.ramp(w.noise(p,21,1,.5,0,4),(.40,(.12,.05,1)),(.60,(.55,.75,1)))); w.put(b,"Emission Strength",w.f("MULTIPLY",w.f("MULTIPLY",w.span(k,.28,.34,1,0),sp),3.2)); plate(2.7,1.30,.03,.04,w.done(b.outputs[0]),(-1.9,2.0,4.86),0); plate(2.9,1.5,.07,.05,g,(-1.9,2.0,4.90),.012)
    box((1.5,2.5,5.42),(2.5,1.5,1.0),dark,.07); box((0,3.1,5.72),(W_-.3,.4,.34),st,.03); revolve([(0,4.98),(.30,4.98),(.34,5.05),(.44,5.30),(.44,5.6),(0,5.6)],st,(.82,1.7,0),96); knurl(.50,.26,dark,(.82,1.7,5.28),50,.03); screws([Vector((x,1.75,z)) for x in (1.6,2.55) for z in (5.1,5.75)],(0,-1,0),.07,raw,gap)
    area((0,1.2,6.08),(0,2.0,4.4),210,8.8,.5,(.90,.95,1)); area((0,.9,5.7),(0,3.4,5.2),60,9,.4,(.90,.95,1)); box((0,.62,6.15),(W_-.3,.10,.05),glow("slit",(.90,.95,1),3.0),0)
    for sx in (-1,1):
        for y in (.9,7.2): rod((sx*4.6,y,.17),.42,.36,ink,48)
    area((-13,-13,14),(0,0,6),3800,4,12,(.88,.94,1)); area((15,-7,8),(2,2,5),2400,1.8,12,(1,.92,.82)); area((0,6,20),(0,4,9),1500,12,4,(.85,.92,1)); area((-6,-18,14),(0,1,8),900,12,3,(.93,.97,1))
    camera((-12.0,-24.0,7.2),(.45,1.6,5.35),50,.17,(-.6,.8,7.2)); key(sc.camera,"location",((0,(-12.8,-23.6,7.4)),(LAST,(-11.2,-24.4,7.0)))); straight(sc.camera)
def grid(w,u,v,su,sv,gap):
    """1 on the joints between panels of su by sv, 0 on the panels, and a number for each panel."""
    e=lambda q,k:w.f("LESS_THAN",w.f("ABSOLUTE",w.f("SUBTRACT",w.f("FRACT",w.f("ADD",w.f("DIVIDE",q,k),.5)),.5)),gap/k)
    c=w.n("CombineXYZ"); w.put(c,0,w.f("FLOOR",w.f("DIVIDE",u,su))); w.put(c,1,w.f("FLOOR",w.f("DIVIDE",v,sv))); n=w.n("TexWhiteNoise",noise_dimensions="3D"); w.put(n,"Vector",c.outputs[0]); return w.f("MAXIMUM",e(u,su),e(v,sv)),n.outputs["Value"]
def clad(name,c,iu,iv,su,sv,gap=.006,rough=.4,metal=0,spread=.10,streak=0,off=(0,0),joint=.25):
    """A wall or a floor of panels. iu, iv: the axes along which they repeat."""
    w=Net(name); b=w.n("BsdfPrincipled"); p=w.pos(); u=w.f("ADD",w.axis(p,iu),off[0]); v=w.f("ADD",w.axis(p,iv),off[1]); j,n=grid(w,u,v,su,sv,gap); t=w.span(n,0,1,1-spread,1+spread,False)
    if streak: k=[1.2,1.2,1.2]; k[iu]=26 if iv==2 else 1.2; k[iv]=1.0; g=w.noise(w.v("ADD",w.v("MULTIPLY",p,tuple(k)),w.v("SCALE",(7,3,5),scale=n)),1,6,.62,distort=.6); t=w.f("MULTIPLY",t,w.span(g,.3,.7,1-streak,1+streak))
    else: t=w.f("MULTIPLY",t,w.span(w.noise(p,.9,6,.6),.3,.7,.92,1.08))
    w.put(b,"Base Color",w.v("SCALE",c,scale=w.f("MULTIPLY",t,w.span(j,0,1,1,joint,False)))); w.put(b,"Metallic",metal); w.put(b,"Roughness",w.f("ADD",w.span(w.noise(p,.35,6,.6),.3,.7,rough-.05,rough+.06),w.f("MULTIPLY",j,.3))); return w.done(b.outputs[0])
def film_lobby():
    """The entrance hall of the headquarters. One unit is a metre."""
    world((.5,.55,.6),.06); floor=clad("floor",(.215,.215,.212),0,1,1.2,2.4,.004,.17,0,.06); ceil=clad("ceil",(.30,.305,.31),0,1,60,1.6,.03,.7,0,.02,joint=.05); white=solid("white",(.42,.43,.44),.55); wood=clad("wood",(.105,.052,.026),0,2,1.25,1.9,.006,.42,0,.10,.24); wood2=clad("wood2",(.105,.052,.026),1,2,1.25,1.9,.006,.42,0,.10,.24); blk=solid("blk",(.010,.011,.012),.30); st=steel("st",(.60,.61,.62),.24,0,edge=0); dk=solid("dk",(.012,.0135,.016),.38,.3)
    F=lambda V,m:(lambda me:(me.from_pydata(V,[],[(0,1,2,3)]),me.materials.append(m),link(bpy.data.objects.new("f",me))))(bpy.data.meshes.new("f")); H=7.4; Y=9.0
    F([(-40,-40,0),(60,-40,0),(60,60,0),(-40,60,0)],floor); F([(-40,-40,H),(-40,60,H),(60,60,H),(60,-40,H)],ceil)
    w=Net("back"); e=w.n("Emission"); p=w.pos(); z=w.axis(p,2); j,n=grid(w,w.axis(p,0),z,2.6,3.7,.007); lo=w.f("POWER",w.span(z,0,2.6,1,0,False),2.2); hi=w.f("POWER",w.span(z,H-3.6,H,0,1,False),2.0); k=w.f("ADD",w.f("ADD",.34,w.f("MULTIPLY",lo,.80)),w.f("MULTIPLY",hi,1.5))
    hx=w.f("ABSOLUTE",w.f("SUBTRACT",w.axis(p,0),-5.2)); hz=w.f("ABSOLUTE",w.f("SUBTRACT",z,3.98)); halo=w.f("MULTIPLY",w.span(hx,4.8,9.5,1,0),w.span(hz,.10,2.3,1,0)); k=w.f("ADD",k,w.f("MULTIPLY",halo,.50)); k=w.f("MULTIPLY",w.f("MULTIPLY",k,w.span(n,0,1,.95,1.05,False)),w.span(j,0,1,1,.35,False)); k=w.f("MULTIPLY",k,w.span(w.noise(p,.7,5,.6),.3,.7,.95,1.05))
    w.put(e,"Color",(.83,.92,1,1)); w.put(e,"Strength",k); gl=w.n("BsdfGlossy"); w.put(gl,"Roughness",.10); w.put(gl,"Color",(.05,.05,.05,1)); ad=w.n("AddShader"); w.put(ad,0,e.outputs[0]); w.put(ad,1,gl.outputs[0]); F([(-24,Y,0),(5,Y,0),(5,Y,H),(-24,Y,H)],w.done(ad.outputs[0]))
    box((-9.5,Y-.06,3.50),(29,.16,.07),st,.008); box((-9.5,Y-.05,.10),(29,.12,.20),st,.008); box((-9.5,Y-.12,H-.05),(29,.4,.10),blk,0)
    m=mark(12.0,.13,.0,dk); m.location=(-5.2,Y-.05,3.535+12.0*50/1552); b=m.modifiers.new("b","BEVEL"); b.width=.012; b.segments=2; b.limit_method="ANGLE"
    # the display at the end of the wall
    box((3.4,Y-.28,4.15),(4.3,.30,6.1),blk,.02); w=Net("show"); t=w.n("TexImage",interpolation="Cubic"); t.image=bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","src","photos","own-strands.jpg")); w.put(t,"Vector",w.n("TexCoord").outputs["UV"]); e=w.n("Emission"); w.put(e,"Color",t.outputs["Color"]); w.put(e,"Strength",1.5); me=bpy.data.meshes.new("show"); me.from_pydata([(1.35,Y-.44,1.2),(5.45,Y-.44,1.2),(5.45,Y-.44,7.1),(1.35,Y-.44,7.1)],[],[(0,1,2,3)]); me.uv_layers.new(); u0=.40; u1=u0+4.1/5.9*9/16; me.uv_layers[0].data.foreach_set("uv",[u0,0,u1,0,u1,1,u0,1]); me.materials.append(w.done(e.outputs[0])); link(bpy.data.objects.new("show",me))
    # the gallery on the right, its light, the passage under it
    zs=3.25; F([(5.6,Y+7,zs),(30,Y+7,zs),(30,Y+7,H),(5.6,Y+7,H)],wood); gx=17.0; F([(gx,Y+7,zs),(gx,-14,zs),(gx,-14,H),(gx,Y+7,H)],wood2); box((23.5,Y-3,zs-.10),(13.4,22.4,.20),white,.01); F([(5.0,Y,0),(5.0,Y+7,0),(5.0,Y+7,H),(5.0,Y,H)],white)
    warm=(1,.66,.38); area((11.3,Y+6.7,H-.05),(11.3,Y+7.0,zs),260,11.4,.10,warm); area((gx-.25,1.5,H-.05),(gx,1.5,zs),520,24,.10,warm); box((gx-.5,1.2,H-.06),(.10,25,.10),blk,0); box((11.3,Y+6.5,H-.06),(11.4,.10,.10),blk,0)
    F([(5,Y+7,0),(13.0,Y+7,0),(13.0,Y+7,zs),(5,Y+7,zs)],white); F([(17.2,Y+7,0),(30,Y+7,0),(30,Y+7,zs),(17.2,Y+7,zs)],white); box((15.1,Y+7.1,zs/2),(4.2,.3,zs),blk,0)
    for x in (14.2,16.0): box((x,Y+6.92,1.30),(1.72,.06,2.6),dk,.01); box((x+(.62 if x<15 else -.62),Y+6.84,1.30),(.05,.06,1.5),st,.01)
    # downlights
    L=glow("spot",(1,.93,.84),26)
    def down(x,y,z,e): o=rod((x,y,z-.004),.075,.012,L,24); l=bpy.data.lights.new("d","SPOT"); l.energy=e; l.spot_size=math.radians(74); l.spot_blend=.9; l.shadow_soft_size=.07; l.color=(1,.94,.87); q=bpy.data.objects.new("d",l); q.location=(x,y,z-.03); link(q)
    for x in (-15,-10,-5,0,5,10,15): [down(x,y,H,210) for y in (-6.4,-1.6,3.2,7.0)]
    for x in (7.4,9.8,12.2): down(x,Y+4.6,H,420)
    area((13,2,H-.2),(13,8,0),260,12,12,(1,.95,.90))
    for x in (18.4,21.0,23.6): [down(x,y,zs-.2,170) for y in (2,7,12)]
    # the desk: a block of dark stone with a white top
    w=Net("stone"); b=w.n("BsdfPrincipled"); p=w.pos(); v=w.f("ABSOLUTE",w.f("SUBTRACT",w.noise(p,1.5,9,.62,distort=1.4),.5)); w.put(b,"Base Color",w.ramp(w.f("ADD",w.f("MULTIPLY",w.span(v,0,.035,1,0),.55),w.f("MULTIPLY",w.noise(p,5,6,.65),.45)),(.10,(.022,.023,.025)),(.45,(.060,.060,.062)),(.95,(.26,.25,.24)))); w.put(b,"Roughness",.20); stone=w.done(b.outputs[0])
    plate(7.2,1.5,.98,.70,stone,(3.2,5.0,.10),.02,3); plate(7.36,1.66,.10,.74,solid("top",(.62,.63,.64),.22),(3.2,5.0,1.08),.015,3); plate(6.9,1.2,.10,.60,blk,(3.2,5.0,0),0); area((3.2,4.62,.095),(3.2,4.45,0),9,6.2,.25,(.86,.94,1))
    for x in (1.2,1.9,4.9): box((x,5.2,1.42),(.62,.03,.36),blk,.01); box((x,5.24,1.24),(.05,.04,.16),blk,0)
    # four chairs and a table
    sh=solid("shell",(.030,.036,.046),.62)
    for i,(x,y) in enumerate(((20.6,9.6),(23.0,9.6),(20.6,12.0),(23.0,12.0))):
        rt=math.atan2(10.8-y,21.8-x); V,Q=[],[]
        for j in range(25):
            a=(j/24-.5)*3.9; h=.42+.62*max(0,math.cos(a*.62))**.8
            for r,zz in ((.40,.36),(.47+.07*h,h+.02),(.52+.07*h,h),(.46,.30)): V.append((-r*math.cos(a),r*math.sin(a),zz))
        for j in range(24): Q+=[(j*4+k,j*4+(k+1)%4,j*4+4+(k+1)%4,j*4+4+k) for k in range(4)]
        me=bpy.data.meshes.new("ch"); me.from_pydata(V,[],Q); me.materials.append(sh); me.polygons.foreach_set("use_smooth",[True]*len(Q)); o=bpy.data.objects.new("ch",me); e=empty([o,revolve([(0,.28),(.42,.28),(.46,.34),(.42,.44),(0,.46)],sh,seg=64),rod((0,0,.15),.035,.28,st,20),revolve([(0,0),(.30,0),(.30,.015),(0,.03)],st,seg=48)],(x,y,0)); link(o); e.rotation_euler.z=rt
    revolve([(0,.40),(.42,.40),(.42,.43),(0,.43)],blk,(21.8,10.8,0),64); rod((21.8,10.8,.2),.04,.4,st,20)
    for q in bpy.data.objects:
        if q.type=="LIGHT": q.visible_camera=False
    camera((-12.6,-11.2,1.75),(-.15,9,3.18),25); key(sc.camera,"location",((0,(-13.0,-11.4,1.75)),(LAST,(-12.2,-11.0,1.75)))); straight(sc.camera)
def film_facade():
    """The headquarters from the street: panels of brushed metal, the wordmark on them, trees in front. One unit is a metre."""
    sun=Vector((-.55,-.62,.52)).normalized(); w=bpy.data.worlds.new("sky"); sc.world=w; w.use_nodes=True; N=Net.__new__(Net); N.m=None; N.t=w.node_tree; N.keys=[]; N.t.nodes.clear()
    d=N.n("TexCoord").outputs["Generated"]; z=N.f("MAXIMUM",N.axis(d,2),.03); c=N.n("CombineXYZ"); N.put(c,0,N.f("DIVIDE",N.axis(d,0),N.f("ADD",z,.12))); N.put(c,1,N.f("DIVIDE",N.axis(d,1),N.f("ADD",z,.12))); q=c.outputs[0]
    n1=N.noise(q,1.15,10,.60,0,1.7,.35); n2=N.noise(N.v("ADD",q,(-.10,-.12,0)),1.15,8,.60,0,1.7,.35); cover=N.span(n1,.40,.60,0,1); shade=N.span(N.f("SUBTRACT",n1,n2),-.07,.07,0,1); blue=N.ramp(z,(.03,(.36,.45,.55)),(.35,(.13,.23,.38)),(.9,(.05,.11,.22))); cloud=N.ramp(shade,(.0,(.20,.235,.28)),(.55,(.44,.48,.53)),(1,(.86,.87,.88)))
    mx=N.n("Mix"); mx.data_type="RGBA"; N.put(mx,0,cover); N.put(mx,6,blue); N.put(mx,7,cloud); bg=N.n("Background"); N.put(bg,0,mx.outputs[2]); N.put(bg,1,.85); o=N.n("OutputWorld"); N.t.links.new(bg.outputs[0],o.inputs[0])
    l=bpy.data.lights.new("sun","SUN"); l.energy=2.3; l.angle=.03; l.color=(1,.94,.86); so=bpy.data.objects.new("sun",l); so.rotation_euler=sun.to_track_quat("Z","Y").to_euler(); link(so)
    pan=clad("panel",(.30,.325,.35),0,2,5.0,1.10,.022,.36,.55,.06,off=(0,.0),joint=.22); pan2=clad("panel2",(.30,.325,.35),1,2,5.0,1.10,.022,.36,.55,.06,joint=.22); dk=solid("ink",(.010,.0125,.016),.42,.2); base=solid("base",(.060,.064,.068),.7); win=solid("win",(.012,.018,.024),.05); st=solid("frame",(.20,.215,.23),.4,.6)
    X=62; HH=15.4; Z0=4.4; F=lambda V,m:(lambda me:(me.from_pydata(V,[],[(0,1,2,3)]),me.materials.append(m),link(bpy.data.objects.new("f",me))))(bpy.data.meshes.new("f"))
    F([(0,0,Z0),(X,0,Z0),(X,0,HH),(0,0,HH)],pan); F([(0,40,Z0),(0,0,Z0),(0,0,HH),(0,40,HH)],pan2); F([(0,0,HH),(X,0,HH),(X,40,HH),(0,40,HH)],base); box((X/2,.9,Z0/2),(X-1,.6,Z0),win,0); box((X/2,-.02,Z0-.12),(X+.2,.20,.30),base,.01); box((X/2,-.02,HH+.02),(X+.1,.14,.14),st,.01); F([(0,0,Z0),(0,40,Z0),(X,40,Z0),(X,0,Z0)],base)
    for z in (12.1,6.6):
        box((X-8,-.01,z),(26,.10,1.10),win,0); [box((X-8+s_*13,-.03,z),(.10,.16,1.2),st,0) for s_ in (-1,1)]; [box((X-8,-.03,z+s_*.58),(26,.16,.08),st,0) for s_ in (-1,1)]; [box((X-21+k*2.0,-.03,z),(.05,.14,1.1),st,0) for k in range(1,13)]
    m=mark(33.0,.26,-.06,dk); m.location=(20.2,0,9.35); b=m.modifiers.new("b","BEVEL"); b.width=.02; b.segments=2; b.limit_method="ANGLE"
    # trees: branches that fork, leaves as small cards
    bark=solid("bark",(.050,.040,.032),.85); lw=Net("leaf"); a=lw.n("BsdfDiffuse"); t=lw.n("BsdfTranslucent"); r=lw.n("ObjectInfo"); wn=lw.n("TexWhiteNoise",noise_dimensions="3D"); lw.put(wn,"Vector",lw.v("FLOOR",lw.v("SCALE",lw.pos(),scale=5.0))); col=lw.ramp(wn.outputs["Value"],(0,(.060,.085,.020)),(.6,(.135,.160,.030)),(1,(.30,.27,.055))); lw.put(a,"Color",col); lw.put(t,"Color",col); x=lw.n("MixShader"); lw.put(x,0,.45); lw.put(x,1,a.outputs[0]); lw.put(x,2,t.outputs[0]); leaf=lw.done(x.outputs[0])
    rr=random.Random(11)
    def tree(x,y,h,full=1.0):
        B,T=[],[]
        def grow(p,d,L,r,n):
            P=[(p,r)]
            for k in range(5): d=(d+Vector((rr.uniform(-.22,.22),rr.uniform(-.22,.22),rr.uniform(.0,.20)))).normalized(); p=p+d*L/5; P.append((p,r*(1-.12*(k+1))))
            B.append(P)
            if n<=1: T.extend(q for q,_ in P[1:])
            if n: [grow(P[rr.choice((3,4,5))][0],(d+Vector((rr.uniform(-.75,.75),rr.uniform(-.75,.75),rr.uniform(.0,.55)))).normalized(),L*rr.uniform(.58,.90),r*.55,n-1) for _ in range(rr.choice((2,3,3)))]
        [grow(Vector((x+rr.uniform(-.5,.5),y+rr.uniform(-.5,.5),0)),Vector((rr.uniform(-.35,.35),rr.uniform(-.35,.35),1)).normalized(),h*rr.uniform(.27,.37),.042,5) for _ in range(3)]
        c=bpy.data.curves.new("b","CURVE"); c.dimensions="3D"; c.bevel_depth=1; c.bevel_resolution=1; c.materials.append(bark)
        for P in B:
            sp=c.splines.new("POLY"); sp.points.add(len(P)-1)
            for q,(v,r) in zip(sp.points,P): q.co=(*v,1); q.radius=max(r,.004)
        link(bpy.data.objects.new("b",c)); V,Q=[],[]
        for p in T:
            for _ in range(int(5*full+rr.random())):
                q=p+Vector((rr.gauss(0,.13),rr.gauss(0,.13),rr.gauss(0,.11))); u=Vector((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(0,.6))).normalized(); v=u.cross(Vector((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(0,1)))).normalized(); s_=rr.uniform(.030,.062); i=len(V); V+=[q-u*s_,q+v*s_*.5,q+u*s_*1.1,q-v*s_*.5]; Q.append((i,i+1,i+2,i+3))
        me=bpy.data.meshes.new("l"); me.from_pydata(V,[],Q); me.materials.append(leaf); link(bpy.data.objects.new("l",me))
    for x,y,h,f in ((-7.6,-20.5,4.6,.25),(-5.4,-21,4.0,.6),(-3.0,-20,3.2,1),(-.9,-21,2.7,1.1),(1.5,-20,3.0,1),(3.9,-20.5,2.7,1.1),(6.2,-19.5,2.9,1),(8.6,-19,2.8,1),(11.0,-18.5,3.0,1),(13.6,-17.5,3.1,1),(16.4,-16.5,3.3,1),(-10.2,-19,5.0,.2)): tree(x,y,h,f)
    F([(-120,-120,0),(160,-120,0),(160,120,0),(-120,120,0)],base)
    camera((-6.5,-33,1.7),(11.8,0,13.6),32,1.4,(12,0,9)); key(sc.camera,"location",((0,(-7.1,-33,1.7)),(LAST,(-5.9,-33,1.7)))); straight(sc.camera)
