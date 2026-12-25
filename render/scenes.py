def scene_cell():
    # a cell seen by an electron microscope, particles leaving it; the only colour is red
    world((.004,.004,.004)); g=scan("g",(.035,.034,.030),(.60,.57,.50),1.6,.55,1.7); h=scan("h",(.05,.049,.044),(.74,.71,.63),1.25,.40); red=scan("r",(.10,.004,.007),(.95,.11,.13),1.15,.14,16,0,.25,1.6)
    sh=lambda v:v*(1+.16*fbm(v,1.1)+.05*fbm(v,4.5)-.10*max(0,noise.noise(v*2.4+Vector((9,2,1)))))
    o=ball(g,3,7,shape=lambda v:sh(v/3)*3); V=o.data.vertices; ids=random.sample(range(len(V)),21000); L=[];P=[]
    for i in ids:
        p,n=V[i].co.copy(),V[i].normal.copy()
        if noise.noise(p*.9)<-.18: continue
        d=(n+.55*Vector((noise.noise(p*3),noise.noise(p*3+Vector((5,0,0))),noise.noise(p*3+Vector((0,7,0)))))).normalized(); l=random.uniform(.12,.40)*(1+.9*max(0,noise.noise(p*1.4))); b=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1)))*.13
        L.append([p+d*l*k/6+b*(k/6)**2 for k in range(7)])
    many(L,.0125,h,1,lambda u:1.15-.75*u)
    for i in random.sample(range(len(V)),26000):
        p,n=V[i].co,V[i].normal
        if noise.noise(p*1.25+Vector((3,3,3)))>.20: P.append(p+n*random.uniform(.05,.42))
    swarm(P[:700],.070,red); swarm(P[700:1500],.050,red); swarm(P[1500:1900],.088,red); swarm([Vector((random.uniform(-6,6),random.uniform(-5,1),random.uniform(-3.4,3.6))) for _ in range(46)],.07,red)
    camera((1.7,-7.6,1.2),(1.35,0,.55),46,.5,(1.5,-2.9,.9))
def scene_inject():
    # a needle enters a cell held by a pipette
    world((.010,.016,.019)); 
    bg=material("bg",lambda t:(lambda e,z,r,m:(t.links.new(z.outputs[0],r.inputs[0]),t.links.new(r.outputs[0],e.inputs[1]),e.outputs[0])[-1])(*[(lambda e:(e.inputs[0].__setattr__("default_value",(.30,.42,.46,1)),e)[1])(t.nodes.new("ShaderNodeEmission")),t.nodes.new("ShaderNodeTexNoise"),(lambda r:(r.inputs[3].__setattr__("default_value",.015),r.inputs[4].__setattr__("default_value",.16),r)[2])(t.nodes.new("ShaderNodeMapRange")),None]))
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,16,0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(bg)
    zona=scan("z",(.05,.07,.08),(.70,.82,.86),2.9,0,0,.985); body=scan("b",(.020,.030,.034),(.58,.70,.74),1.7,0,1.8,.72); nuc=scan("n",(.030,.042,.048),(.70,.82,.86),1.7,0,3.2,.55); gl=scan("gl",(.02,.03,.034),(1,1.08,1.12),2.6,0,0,.9); dot=scan("d",(.05,.06,.065),(.5,.6,.64),1.2,0); gold=glow("gold",(1,.56,.14),5)
    dent=lambda v:v-Vector((1,0,0))*(.30*math.exp(-((v.y**2+v.z**2)/.10)))*(1 if v.x>0 else 0)
    ball(zona,2.35,6,shape=lambda v:v*(1+.012*fbm(v,.8))); ball(body,1.98,6,shape=lambda v:dent(v*(1+.02*fbm(v,.9))/1.98)*1.98); ball(nuc,.74,5,(.15,.1,.12))
    P=[]
    while len(P)<900:
        p=Vector((random.uniform(-1.8,1.8),random.uniform(-1.8,1.8),random.uniform(-1.8,1.8)))
        if p.length<1.8 and (p-Vector((.15,.1,.12))).length>.8: P.append(p)
    swarm(P[:520],.045,dot,2); swarm(P[520:],.075,dot,2)
    a,b=smooth([(-9,0,0),(-4,0,0),(-2.75,0,0),(-2.38,0,0)],[1.40,1.34,1.12,.80]); tube(a,1,gl,res=24,radii=b); a,b=smooth([(-9,0,0),(-2.75,0,0),(-2.38,0,0)],[.62,.52,.40]); tube(a,1,gl,res=24,radii=b)
    N=[(10,0,1.32),(4.4,0,.56),(2.2,0,.27),(.44,0,.13)]; a,b=smooth(N,[.70,.30,.10,.012]); tube(a,1,gl,res=24,radii=b); a,b=smooth(N,[.20,.085,.030,.006]); tube(a,1,gold,res=10,radii=b)
    camera((.9,-11,.35),(.75,0,.12),47,.7,(.3,-.3,.1))
def scene_amber():
    # the opening shot: black shapes against burning light
    global FOG; world((.0,.0,.0))
    def sky(t):
        e=t.nodes.new("ShaderNodeEmission"); z=t.nodes.new("ShaderNodeTexNoise"); z.inputs["Scale"].default_value=.055; z.inputs["Detail"].default_value=3; tc=t.nodes.new("ShaderNodeTexCoord"); r=t.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.44; r.color_ramp.elements[0].color=(.004,.0012,.0002,1); r.color_ramp.elements[1].position=.66; r.color_ramp.elements[1].color=(.62,.20,.022,1); t.links.new(tc.outputs["Object"],z.inputs["Vector"]); t.links.new(z.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],e.inputs[0]); e.inputs[1].default_value=1.0; return e.outputs[0]
    bpy.ops.mesh.primitive_plane_add(size=120,location=(0,30,0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(material("sky",sky))
    FOG=((.085,.027,.003),11,40); k=solid("k",(.004,.004,.004),.30,0,.4)
    helix(lambda u:Vector((-9+20*u,2.2*math.sin(u*2.2),-4.2+7.6*u+.5*math.sin(5*u))),1.25,5.6,460,.20,.10,k,k,.4)
    helix(lambda u:Vector((-14+30*u,11,5.2-5*u)),.95,9,460,.15,.075,k,k,1.4); helix(lambda u:Vector((-16+38*u,19,-5.5+4*u)),.95,11,460,.15,.075,k,k,2.4)
    swarm([Vector((random.uniform(-9,9),random.uniform(-5,16),random.uniform(-5,5))) for _ in range(240)],.030,k,2)
    for x,y,z,r in ((5.6,-3.2,-2.7,1.25),(6.9,-2.4,-1.2,.7),(-6.8,4,3.4,1.0)): ball(k,r,5,(x,y,z),lambda v:v*(1+.10*fbm(v,2.0)))
    area((2,14,8),(0,0,0),900,10,3,(1,.50,.16)); camera((0,-11.5,-.4),(.2,0,-.2),36,.55,(0,0,-.3))
def scene_deep():
    # under a membrane, looking up, as if under the surface of the sea
    global FOG; w=(.0016,.022,.032); world(w); FOG=(w,5,19); hd=scan("hd",(.002,.020,.028),(.55,.92,.98),1.5,.35,.42,0,.02,3.0); tl=scan("tl",(.002,.016,.022),(.10,.28,.32),1.5,0); st=scan("st",(.006,.035,.045),(.66,.93,.97),1.6,.3); pr=scan("pr",(.004,.024,.032),(.36,.66,.72),1.3,.35,3); gold=scan("gd",(.35,.12,.01),(1.6,.80,.22),1.2,.1)
    sf=lambda x,y:3.1+.95*noise.noise(Vector((x*.17,y*.17,T*.5)))+.30*noise.noise(Vector((x*.55,y*.55,T)))
    H=[]
    for i in range(-80,81):
        for j in range(-24,150):
            x,y=i*.215+(.107 if j%2 else 0)+random.gauss(0,.022),j*.187+random.gauss(0,.022)
            if (x-1.4)**2+(y-4.6)**2>.55: H.append(Vector((x,y,sf(x,y))))
    swarm(H,.108,hd); R=[]
    for k in range(420): a=random.uniform(0,6.283); v=random.uniform(-1,1); c=.80+.20*math.cos(v*2.2)+random.gauss(0,.07); R.append(Vector((1.4+c*math.cos(a),4.6+c*math.sin(a),sf(1.4,4.6)-.15+v*.62)))
    swarm(R,.125,pr)
    helix(lambda u:Vector((1.4-3.4*u**1.6,4.6-3.5*u,4.8-8.0*u)),.36,9,620,.058,.032,st,st,.3,hot=(.40,.62),mh=gold)
    swarm([Vector((random.uniform(-7,7),random.uniform(-1,12),random.uniform(-4,2.6))) for _ in range(420)],.012,st,2)
    camera((-1.6,-3.6,-.9),(1.0,4.6,2.05),25,.8,(1.0,3.9,2.0),roll=-.42)
def scene_ringtop():
    # a closed molecule held by a machine, from directly above
    world((.002,.0022,.0024)); st=solid("st",(.36,.38,.39),.30,1); dk=solid("dk",(.028,.030,.032),.45,.6); bk=solid("bk",(.010,.011,.012),.35,0,.2); cn=solid("cn",(.30,.30,.29),.85); red=solid("red",(.30,.018,.012),.5); wh=solid("wh",(.75,.76,.76),.35,.2); gold=solid("gd",(.95,.55,.14),.25,1,0,.25)
    box((0,0,-1.2),(40,40,.2),bk,0)
    for s in (-1,1):
        for k in range(-3,4): box((s*8.9,k*2.45,-.95),(4.6,2.40,.35),cn,.03)
        box((s*6.45,0,-.92),(.18,20,.4),dk)
    # grating under the ring
    many([[Vector((-3.4,y*.22,-1.0)),Vector((3.4,y*.22,-1.0))] for y in range(-15,16)]+[[Vector((x*.22,-3.4,-1.0)),Vector((x*.22,3.4,-1.0))] for x in range(-15,16)],.028,dk,1)
    def ring(r,t,z,m,h=.12):
        bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=t,major_segments=200,minor_segments=12,location=(0,0,z)); o=bpy.context.object; o.scale.z=h/t; o.data.materials.append(m); o.data.shade_smooth()
    ring(5.35,.085,-.80,red,.05); ring(5.0,.24,-.86,dk,.16); ring(4.42,.13,-.72,st,.12); ring(3.05,.12,-.76,st,.12)
    for k in range(120):
        a=k*math.pi/60; big=k%10==0; o=box((4.98*math.cos(a),4.98*math.sin(a),-.68),(.30 if big else .13,.030,.03),wh,0); o.rotation_euler.z=a
    for k in range(48): a=(k+.5)*math.pi/24; cyl((4.42*math.cos(a),4.42*math.sin(a),-.58),.045,.07,dk,6)
    helix(lambda u:Vector((3.74*math.cos(u*2*math.pi),3.74*math.sin(u*2*math.pi),.05)),.30,26,1500,.062,.034,wh,st,hot=(.055,.165),mh=gold,per=11)
    for k in range(4):
        a=math.pi/4+k*math.pi/2; c,s=math.cos(a),math.sin(a)
        def part(r,w,sz,z,m,off=0): o=box((r*c-off*s,r*s+off*c,z),(w,*sz),m,.035); o.rotation_euler.z=a
        part(5.55,2.0,(1.25,.7),-.5,dk); part(5.75,1.3,(.8,.5),.0,bk); part(4.72,.9,(.34,.30),.05,st); part(4.18,.26,(.95,.55),.10,st); [part(4.02,.5,(.12,.2),.42,st,q) for q in (-.32,.32)]
        [cyl(((5.1+.9*i)*c-j*.44*s,(5.1+.9*i)*s+j*.44*c,-.10),.085,.10,st,6) for i in (0,1) for j in (-1,1)]
        many([[Vector(((6.2+i*.5)*c-(q*.16+.12*math.sin(i))*s,(6.2+i*.5)*s+(q*.16+.12*math.sin(i))*c,.1-.05*i)) for i in range(9)] for q in (-1,0,1)],.055,bk,3)
    area((-5,6,9),(0,0,0),1500,1.2,9,(.90,.95,1)); area((7,-3,8),(0,0,0),700,1,7); area((0,0,12),(0,0,0),180,3,3)
    camera((0,0,17.5),(0,.0001,0),50)
def scene_cas():
    # out of the dark: a protein closing on its target
    global FOG; world((.0006,.0007,.0008)); bk=solid("bk",(.016,.017,.018),.30,0,.35); st=solid("st",(.30,.32,.33),.26,1); yl=solid("yl",(.95,.62,.10),.38,0,.3); gd=solid("gd",(.95,.55,.14),.25,1,0,.35); P=[];Y=[]
    lobes=((-1.05,.1,.75,1.35),(1.0,.25,.65,1.25),(-.35,.2,-1.05,1.15),(1.2,.0,-.75,.95),(.1,.75,.1,1.4),(-1.55,.1,-.35,.8)); ax=lambda x:Vector((x,-.55+.05*x,.20*x-.05))
    dist=lambda p:min((p-Vector(l[:3])).length-l[3]*(1+.22*noise.noise(p*1.5)) for l in lobes)
    while len(P)<7200:
        p=Vector((random.uniform(-2.8,2.8),random.uniform(-1.7,2.2),random.uniform(-2.6,2.5))); d=dist(p)
        if abs(d)<.07 and (Vector((0,p.y,p.z))-Vector((0,ax(p.x).y,ax(p.x).z))).length>.60: (Y if .55<p.x<.80 and noise.noise(p*2)>-.2 else P).append(p)
    swarm(P[:4600],.125,bk); swarm(P[4600:],.155,bk); swarm(Y,.127,yl)
    helix(lambda u:ax(-9+18*u),.36,17,1300,.062,.034,st,st,.7,hot=(.455,.56),mh=gd)
    area((-6,5,4.5),(0,0,0),1500,.5,7,(.88,.94,1)); area((6.5,4,1.5),(0,0,0),1150,.4,7,(.95,.97,1)); area((0,2,7.5),(0,0,0),380,6,.5); area((-3,-7,-3),(0,0,0),35,3,3)
    camera((-2.6,-8.4,1.5),(.55,0,.0),50,1.0,(0,-.9,.1),roll=.16)
