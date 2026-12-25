"""Hardware shots: the application on a laptop in a dark room, and a display from very close. Loaded by film.py when a scene is not in acts.py or views.py. One unit is ten centimetres."""
import os
SCR=os.environ.get("SCREENS",__file__.replace("film.py","screens"))  # one folder of numbered pictures for each process, made by ui.py
LOOK=("Standard","None",0)  # the picture on the screen is already finished: show it as it is
WW,DD,TT,LT=3.13,2.21,.115,.050  # width, depth, thickness of the base, thickness of the lid
def outline(w,d,r,n=28): return [(sx*(w/2-r)+r*math.cos(a),sy*(d/2-r)+r*math.sin(a)) for sx,sy,q in ((1,1,0),(-1,1,1),(-1,-1,2),(1,-1,3)) for a in ((q+i/n)*math.pi/2 for i in range(n+1))]
def plate(w,d,h,r,m,loc=(0,0,0),bev=.012,seg=3):
    """A flat piece with round corners and a soft edge. loc is the middle of its underside."""
    P=outline(w,d,r); n=len(P); me=bpy.data.meshes.new("pl"); me.from_pydata([(x,y,0) for x,y in P]+[(x,y,h) for x,y in P],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); me.materials.append(m); o=bpy.data.objects.new("pl",me); o.location=loc; link(o)
    for q in me.polygons: q.use_smooth=True
    if bev: b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=seg; b.limit_method="ANGLE"; b.angle_limit=math.radians(50); b.harden_normals=True
    return o
def metal(name,c,rough=.34,grain=.018):
    """Blasted aluminium: fine grain that breaks up every reflection."""
    w=Net(name); b=w.n("BsdfPrincipled"); w.put(b,"Base Color",(*c,1)); w.put(b,"Metallic",1.0); w.put(b,"Roughness",rough); z=w.noise(w.n("TexCoord").outputs["Object"],240,2,.6); u=w.n("Bump"); w.put(u,"Strength",grain); w.put(u,"Distance",.01); w.put(u,"Height",z); w.put(b,"Normal",u.outputs[0]); return w.done(b.outputs[0])
def lit(name,power=1.0,cells=0,edge=0):
    """A panel that shows a picture. cells>0: from this close its pixels can be seen. edge: how much it darkens towards its left side."""
    w=Net("lit"); t=w.n("TexImage",interpolation="Cubic"); at=lambda f:f"{SCR}/{name}/{f:04}.jpg"; t.image=im=bpy.data.images.load(at(60)); EACH.append(lambda f:(setattr(im,"filepath",at(f)),im.reload())); uv=w.n("TexCoord").outputs["UV"]; w.put(t,"Vector",uv); c=t.outputs["Color"]
    if cells:
        x=w.f("MULTIPLY",w.axis(uv,0),cells); y=w.f("MULTIPLY",w.axis(uv,1),cells*10/16); gap=lambda v:w.span(w.f("ABSOLUTE",w.f("SUBTRACT",w.f("FRACT",v),.5)),.24,.50,1,.30)
        k=w.f("MULTIPLY",gap(x),gap(y)); rgb=w.n("CombineXYZ"); [w.put(rgb,i,w.f("MULTIPLY",k,w.f("MULTIPLY_ADD",w.f("COSINE",w.f("MULTIPLY",w.f("ADD",x,.5-i/3),2*math.pi)),.22,1.30))) for i in range(3)]; c=w.v("MULTIPLY",c,rgb.outputs[0])
    if edge: c=w.v("SCALE",c,scale=w.span(w.axis(uv,0),.02,.34,1-edge,1))
    b=w.n("BsdfPrincipled"); w.put(b,"Base Color",(.004,.004,.005,1)); w.put(b,"Roughness",.10); w.put(b,"Specular IOR Level",.10); w.put(b,"Emission Color",c); w.put(b,"Emission Strength",power); return w.done(b.outputs[0])
def panel(m,w,h,y=0,z=0):
    me=bpy.data.meshes.new("screen"); me.from_pydata([(-w/2,y,z),(w/2,y,z),(w/2,y,z+h),(-w/2,y,z+h)],[],[(0,1,2,3)]); me.uv_layers.new(); me.uv_layers[0].data.foreach_set("uv",[0,0,1,0,1,1,0,1]); me.materials.append(m); o=bpy.data.objects.new("screen",me); link(o); return o
def laptop(name,opened,power=1.0):
    """The whole machine, front towards -y. Returns the empty that carries it."""
    al=metal("al",(.24,.245,.26)); ink=solid("ink",(.0030,.0030,.0034),.38); cap=hide("cap",(.010,.010,.011),.5,0,0,.06,40,(.40,.56)); under=glow("under",(.70,.84,1),.16); parts=[]
    parts.append(plate(WW,DD,TT,.12,al,(0,0,0),.022,4)); top=TT
    kw,kd=2.76,1.06; ky=DD/2-.20-kd/2; parts.append(plate(kw,kd,.002,.05,ink,(0,ky,top),0)); parts.append(plate(kw-.03,kd-.03,.001,.05,under,(0,ky,top+.0022),0))
    rows=((14,.10,0),(14,.19,1.45),(14,.19,1.7),(13,.19,2.0),(12,.19,2.6)); y=ky+kd/2-.02; g=.026
    for n,h,wide in rows:  # wide: the last key of the row
        u=(kw-.04-g*(n-1))/(n-1+(wide or 1)); x=-kw/2+.02
        for i in range(n): w_=u*(wide or 1) if i==n-1 else u; parts.append(plate(w_,h-.004,.011,.018,cap,(x+w_/2,y-h/2,top+.003),.004,2)); x+=w_+g
        y-=h+g*.62
    x=-kw/2+.02
    for w_ in (.19,.19,.19,.24,1.06,.24,.19,.19): parts.append(plate(w_,.18,.011,.018,cap,(x+w_/2,y-.09,top+.003),.004,2)); x+=w_+g
    parts.append(plate(1.32,.80,.0015,.05,metal("pad",(.15,.155,.165),.30,.03),(0,-DD/2+.10+.40,top),0)); parts.append(plate(.62,.03,.004,.014,ink,(0,-DD/2+.012,top-.003),0))
    LH=DD-.02; sw=WW-.080; sh=sw*10/16; foot=LH-.046-sh  # the screen, and how high above the hinge it starts
    lid=[plate(WW,LH,LT,.12,al,(0,0,0),.014,6)]; lid[0].rotation_euler=(math.pi/2,0,0); lid[0].location=(0,LT,LH/2)  # stands up: outer side to +y
    gh=LH-.012-foot+.040; gl=plate(WW-.024,gh,.0025,.108,ink,(0,0,0),.001,2); gl.rotation_euler=(math.pi/2,0,0); gl.location=(0,.0008,LH-.012-gh/2); lid.append(gl)
    lid.append(panel(lit(name,power),sw,sh,-.0030,foot)); lid.append(tube([Vector((-1.18,.022,-.004)),Vector((1.18,.022,-.004))],.036,ink,res=12))
    turn=empty(lid,(0,DD/2-.03,TT+.014)); turn.rotation_euler=(-math.radians(opened-90),0,0); parts.append(turn); return empty(parts)
def desk_room(c,x):
    """Black, with one breath of colour far behind the machine."""
    world((0,0,0)); w=Net("top"); b=w.n("BsdfPrincipled"); z=w.noise(w.n("TexCoord").outputs["Object"],3.0,6,.6); w.put(b,"Base Color",(.0035,.0038,.0042,1)); w.put(b,"Specular IOR Level",.22); w.put(b,"Roughness",w.span(z,.3,.7,.40,.50)); bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,-.012)); bpy.context.object.data.materials.append(w.done(b.outputs[0]))
    w=Net("back"); p=w.pos(); e=w.n("Emission"); w.put(e,"Color",(*c,1)); w.put(e,"Strength",w.f("MULTIPLY",w.span(w.v("DISTANCE",p,(x,16,3)),0,13,1,0),w.span(w.noise(p,.18,4,.5),.3,.7,.5,1.0))); bpy.ops.mesh.primitive_plane_add(size=80,location=(0,16,0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(w.done(e.outputs[0]))
def only(name,objects,lights):
    """These lights reach these things and nothing else. The picture on the screen never mirrors a lamp."""
    c=bpy.data.collections.new(name); [c.objects.link(o) for o in objects if o.type=="MESH" and o.name[:6]!="screen"]
    for l in lights: l.light_linking.receiver_collection=c
def studio(m,side,tint):
    """A thin strip behind the machine for the edge of the lid, one at its side that the metal under the screen mirrors, a low one behind for the keys, and a wide faint one from above."""
    lid=next(o for o in m.children if o.type=="EMPTY")
    only("lid",lid.children,[area((side*4.4,5.4,1.8),(side*1.2,1.4,1.2),150,.35,3.6,tint)])
    only("chin",lid.children,[area((side*6.2,1.1,1.5),(side*.6,1.2,.25),10,3.2,1.3,tint)])
    only("deck",[o for o in m.children_recursive if o.parent is not lid],[area((side*3.0,6.0,.95),(side*.5,0,.1),6,4,.5,tint)])
    only("machine",m.children_recursive,[area((side*1.5,3.6,5.2),(side*.4,.2,.1),17,5,1.4,tint)])
def film_console():
    """The laptop fills the right side of the picture, the left is night. Seen from a little above the keys, the left side running away."""
    global TRACE; TRACE=True; desk_room((.0020,.0042,.0076),-7); m=laptop(os.environ.get("SHOW","guide"),104); m.rotation_euler.z=math.radians(-35.8); studio(m,-1,(.76,.87,1))
    camera((1.778,-7.632,1.041),(.877,-3.734,1.016),85,1.5,(-.6,1.3,.95)); key(sc.camera,"location",((0,(1.492,-7.702,1.120)),(LAST,(2.068,-7.558,0.960)))); straight(sc.camera)
def film_bench():
    """The same machine from the other side, from the height of its keys: the right side runs away into the dark."""
    global TRACE; TRACE=True; desk_room((.0070,.0180,.0270),10); m=laptop(os.environ.get("SHOW","insert"),104); m.rotation_euler.z=math.radians(34.6); studio(m,1,(.72,.92,1))
    camera((-3.459,-7.076,.607),(-1.81,-3.436,.762),85,1.5,(.2,.9,.95)); key(sc.camera,"location",((0,(-3.188,-7.207,0.682)),(LAST,(-3.732,-6.943,0.538)))); straight(sc.camera)
def film_display():
    """A display from a hand's breadth away: the process fills it, and its pixels show."""
    world((0,0,0)); o=panel(lit(os.environ.get("SHOW","tree"),.74,380,.85),16,10,0,-5); o.rotation_euler=(math.radians(1),0,math.radians(-4)); camera((-.25,-14.2,.55),(-.45,0,.55),39,.045,(3.2,.1,.6)); key(sc.camera,"location",((0,(-.80,-14.6,.70)),(LAST,(.30,-13.8,.40)))); straight(sc.camera)
