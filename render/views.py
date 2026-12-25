"""What the screens show: three more processes, built from the helices, proteins and water of acts.py. Loaded by film.py when a scene is not in acts.py."""
STEP=.045
def rope(o,d,a,b,q,t,amp=.6,steer=None):
    """The middle line of a thread through o, from a to b along it. It bends, but it never stretches."""
    def head(s): e=amp*Vector((nz(s*.17-t*.05,q),nz(s*.15+t*.04,q+1),nz(s*.16-t*.045,q+2)))+.14*Vector((nz(s*.5+t*.1,q+3),nz(s*.47-t*.1,q+4),nz(s*.53,q+5))); return (d+e+(steer(s) if steer else Vector())).normalized()
    fwd,back=[o.copy()],[]; p=o.copy()
    for i in range(1,int(b/STEP)+1): p=p+head(i*STEP)*STEP; fwd.append(p.copy())
    p=o.copy()
    for i in range(1,int(-a/STEP)+1): p=p-head(-i*STEP)*STEP; back.append(p.copy())
    return back[::-1]+fwd,-len(back)*STEP
class Duplex:
    """DNA on a middle line, with the same loose turns, leaning pairs and swelling strands as in the films."""
    END=.95  # how far a sticky end reaches
    def __init__(s,P,a,q,up,slide=0,R=.92,RISE=.36,PITCH=3.8,gap=None): s.P,s.a,s.q,s.slide,s.R,s.RISE,s.gap=P,a,q,slide,R,RISE,gap; s.W=2*math.pi/PITCH; s.F=transport(P,up)
    def mid(s,x): u=min(max(0,(x-s.a)/STEP),len(s.P)-1.001); i=int(u); return s.P[i].lerp(s.P[i+1],u-i),s.F[i]
    def raw(s,x,side): c,(u,v)=s.mid(x); m=x-s.slide; tw,r,gr=loose(m,s.q); h=s.W*m+tw+(0 if side>0 else gr); return c+s.R*r*(math.cos(h)*u+math.sin(h)*v)
    def at(s,x,side):
        p=s.raw(x,side)
        if s.gap: w,off=s.gap(x,side); p=p.lerp(s.mid(x)[0]+off,w) if w>0 else p
        return p
    def strand(s,x0,x1,side): X=[x0+i*STEP for i in range(int((x1-x0)/STEP)+1)]; return [s.at(x,side) for x in X],[swell(x-s.slide,s.q,side,s.RISE) for x in X]
    def pairs(s,x0,x1,get=None):
        get=get or s.at; L,G=[],[]
        for j in range(math.ceil((x0-s.slide)/s.RISE),int((x1-s.slide)//s.RISE)+1): x=j*s.RISE+s.slide; l=lean(j,s.q)*s.RISE; L.append(pair(get(x+l,1),get(x-l,-1),j,s.q,(s.mid(x+.2)[0]-s.mid(x)[0]).normalized())); G.append(girth(j,s.q))
        return L,G
    def stubs(s,x0,x1,side,to=None,k=.62):
        """Bases that have lost their partner."""
        L,G=[],[]
        for j in range(math.ceil((x0-s.slide)/s.RISE),int((x1-s.slide)//s.RISE)+1):
            x=j*s.RISE+s.slide; p=s.at(x,side); d=((to(x) if to else s.mid(x)[0])-p).normalized(); d=(d+.45*Vector((nz(j*.7,s.q+11),nz(j*.8,s.q+12),nz(j*.9,s.q+13)))).normalized(); g=1+.3*nz(j*.9,s.q+9); L.append([p+d*(k*s.R*z) for z in (0,.2,.45,.75,1)]); G.append([1.9,1.2*g,1.05*g,1.45*g,1.05*g])
        return L,G
    def piece(s,u0,u1,h0,h1):
        """A stretch with one strand longer at each end; h>0 lets the first strand run on, h<0 the second. Returns strands and rungs, each with its thickness."""
        S,B=[],[]
        for side in (1,-1):
            e0=u0-(s.END if h0 and (h0>0)==(side>0) else 0); e1=u1+(s.END if h1 and (h1>0)==(side>0) else 0); S.append(s.strand(e0,e1,side))
            for z0,z1,on in ((e0,u0-.1,e0<u0),(u1+.1,e1,e1>u1)):
                if on: B+=zip(*s.stubs(z0+.05,z1,side))
        return S,B+list(zip(*s.pairs(u0+.05,u1-.05)))
def rna(P,q,push,up,r0=.36,UP=.27,PITCH=2.7,grow=1.0):
    """One strand on its own: a loose coil with its bases turned inwards. push slides it along the line."""
    F=transport(P,up); W=2*math.pi/PITCH; n=len(P)
    def at(i): m=i*STEP-push; tw,r,_=loose(m*1.6,q); h=W*m+.8*tw; u,v=F[i]; return P[i]+r0*r*soft(0,grow,i*STEP)*(math.cos(h)*u+math.sin(h)*v)
    A=[at(i) for i in range(n)]; T=[swell((i*STEP-push)/UP*.36,q,1,.36)*(1-.4*soft((n-14)*STEP,(n-1)*STEP,i*STEP)) for i in range(n)]; L,G=[],[]
    for j in range(math.ceil(-push/UP)+1,int(((n-3)*STEP-push)/UP)):
        i=int((j*UP+push)/STEP)
        if not 1<i<n-1: continue
        p=A[i]; c=P[i]+(P[i+1]-P[i-1]).normalized()*(.20*nz(j*.9,q+3)); d=c-p; d=d.normalized()*(.40+.12*nz(j*.7,q+2)) if d.length>.05 else F[i][0]*.4; g=1+.3*nz(j*.8,q+6); L.append([p+d*z for z in (0,.18,.42,.7,1)]); G.append([1.8,1.1*g,1.0*g,1.35*g,1.0*g])
    return A,T,L,G
def water(sun,ramp,dens=((0,.095),(40,.066),(LAST,.052)),dust=((0,.16),(40,.06),(LAST,.03)),power=1.9,reach=30,seed=9.0):
    """The lit water of the blue film in any colour."""
    def f(w):
        p=w.pos(); near=w.f("POWER",w.span(w.v("DISTANCE",p,sun),2,reach,1,0),1.8); bank=w.span(w.noise(p,.15,6,.58,.5,seed,.5),.36,.68,.22,1.3); wide=w.span(w.noise(w.v("NORMALIZE",w.v("SUBTRACT",p,sun)),4.5,3,.5,.3,2.0),.36,.70,.35,1.25); q=w.f("MULTIPLY",bank,w.level(dens)); lit=w.f("MULTIPLY",near,wide); cu,cl=puffs(w,p,sun,dust,seed)
        return w.f("ADD",q,cu),w.f("MULTIPLY",w.f("MULTIPLY_ADD",lit,power,.012),w.f("MULTIPLY_ADD",cl,.55,q)),w.ramp(lit,*ramp),.5
    volume("water",(60,42,32),(0,14,0),f)
def specks(c,dk,k=1.0):
    sn=glow("sn",c,.8); drifting(int(3600*k),((-10,10),(-10,-3),(-6.5,6.5)),.0055,sn,(.3,0,.2),(-.4,0,-.2)); drifting(int(2600*k),((-13,13),(-4,6),(-8,8)),.0095,sn,(.1,0,.2),(-.2,0,-.2)); drifting(int(1300*k),((-15,15),(2,11),(-9,9)),.017,sn,(.1,0,.1),(-.1,0,-.1)); debris(150,((-10,10),(-6,5),(-6,6)),.048,dk,(.3,0,.2),(-.35,0,-.2))
FOUR=[(1.75*math.cos(math.radians(q)),.35*(-1)**i,1.45*math.sin(math.radians(q)),1.15) for i,q in enumerate((0,90,180,270))]+[(0,.55,0,1.0)]
HAND=((.72,.05,.55,.62),(-.50,.62,.12,.60),(-.40,-.66,-.32,.56),(.52,.50,-.62,.54),(.1,-.7,.6,.44))
def film_tree():
    """A gene being read by many machines at once. Each has walked further than the one before it, so each trails a longer strand of RNA."""
    world((.0010,.0006,.0004)); k=hide("k",(.026,.019,.014),.28,.25,.5,.12); kk=hide("kk",(.013,.011,.010),coat=.25,bump=.3); st,rg,ln,bs=Live(k,.148),Live(k,.080),Live(k,.088),Live(k,.055)
    d=Vector((.90,.40,.17)).normalized(); o=Vector((-.6,1.2,-.1)); N=6; up=Vector((0,-.2,1))
    pol=[empty(made(lambda:(clump(HAND,2600,.080,kk,lambda p:math.hypot(p.x,p.y)>.98,box=2,skin=.05),clump(HAND,520,.110,kk,lambda p:math.hypot(p.x,p.y)>1.02,box=2,sub=3)))) for _ in range(N)]
    r_=random.Random(3); side=[(1 if i%2 else -1)*(1+.0*i) for i in range(N)]; tilt=[r_.uniform(-.75,.75) for _ in range(N)]
    def each(f):
        t=f/FPS; P,a=rope(o,d,-15,19,60,t,.62); x=Duplex(P,a,7,up); L,T=[],[]
        for s_ in (1,-1): l,w=x.strand(-14.8,18.6,s_); L.append(l); T.append(w)
        st.tubes(L,T); rg.tubes(*x.pairs(-14.6,18.4)); A,W_,B,G=[],[],[],[]
        for i in range(N):
            s=-9.4+3.95*i+.42*t; c,(u,v)=x.mid(s); n=(x.mid(s+.1)[0]-x.mid(s-.1)[0]).normalized(); out=(Vector((-.10,-.25+tilt[i]*.6,side[i]))).normalized(); out=(out-n*out.dot(n)).normalized()
            pol[i].location=c; pol[i].rotation_mode="QUATERNION"; pol[i].rotation_quaternion=n.to_track_quat("Z","Y")@Matrix.Rotation(i*1.9+.25*t,3,"Z").to_quaternion(); pol[i].scale=(1.02,)*3
            full=1.9+1.95*i+.42*t; curl=lambda y,i=i:Vector((.55*math.sin(y*.55+i*1.7-t*.10),.35*math.sin(y*.47+i*2.3),.55*math.cos(y*.50+i*.9+t*.08)))*soft(.6,2.6,y)
            Q,_=rope(c+out*.95,out,0,full,70+i*6,t,1.15,curl); a_,w_,b_,g_=rna(Q,i*4+2,full,n,.34); A.append(a_); W_.append(w_); B+=b_; G+=g_
        ln.tubes(A,W_); bs.tubes(B,G)
    EACH.append(each); sun=(6.5,17,8.0)
    area((7,16,12),(0,1,.5),11000,7,5,(1,.34,.075)); area((-14,4,6),(0,0,0),2100,1.2,6,(1,.52,.24)); area((5,-9,7),(0,0,0),300,3,4,(1,.70,.46))
    water(sun,((0,(.020,.005,.0015)),(.35,(.34,.066,.010)),(1,(1,.30,.050))),((0,.080),(40,.056),(LAST,.044)),((0,.12),(40,.045),(LAST,.026)),1.05); specks((1,.55,.24),kk); camera((-.4,-16.6,1.0),(0,0,.1),32,2.0,(0,-.4,0)); key(sc.camera,"location",((0,(-1.1,-17.4,1.5)),(LAST,(.5,-15.7,.5)))); straight(sc.camera)
def film_guide():
    """CRISPR at its address. The guide RNA has pushed one strand of the DNA aside and paired with the other."""
    world((.0005,.0007,.0009)); k=hide("k",(.018,.020,.023),.28,.25,.5,.12); kk=hide("kk",(.011,.012,.014),coat=.25,bump=.3); g_=hide("g",(.090,.104,.118),.30,.20,.5,.12); st,rg,ln,bs=Live(k,.148),Live(k,.080),Live(g_,.112),Live(g_,.062)
    body=empty(made(lambda:(clump(FOUR,5200,.125,kk,box=3.4,skin=.06),clump(FOUR,1100,.175,kk,box=3.4,sub=3)))); body.location=(.1,3.1,-.1); body.scale=(1.22,1.0,1.12)
    d=Vector((.96,-.22,.16)).normalized(); o=Vector((0,0,-.25)); up=Vector((0,-.35,1)).normalized(); E=3.3
    def each(f):
        t=f/FPS; P,a=rope(o,d,-14,14,40,t,.55,lambda s:Vector((0,0,.20*math.sin(s*.33+.4))))
        def gap(x,side):
            w=soft(-E-.7,-E+.9,x)*soft(E+.7,E-.9,x)
            if side<0: return 0,Vector()
            z=math.cos(max(-1,min(1,x/(E+.5)))*math.pi/2); return w,up*(.35+1.75*z)+Vector((.25*nz(x*.5+t*.12,80),-.45*z+.35*nz(x*.45-t*.1,81),.30*nz(x*.6+t*.1,82)))
        x=Duplex(P,a,5,up,gap=gap); L,T=[],[]
        for s_ in (1,-1): l,w=x.strand(-13.6,13.6,s_); L.append(l); T.append(w)
        st.tubes(L,T); R1,G1=x.pairs(-13.4,-E-.1); R2,G2=x.pairs(E+.1,13.4); R3,G3=x.stubs(-E+.2,E-.2,1); R4,G4=x.pairs(-E+.35,E-.35,x.raw); rg.tubes(R1+R2+R3,G1+G2+G3)
        # the guide: in the place of the strand it moved, then out to the right and back on itself
        X=[-E+.25+i*STEP for i in range(int((2*E-.5)/STEP))]; A=[x.raw(y,1) for y in X]; W_=[swell(y,5,1,.36) for y in X]; h=(A[-1]-A[-2]).normalized()
        Q,_=rope(A[-1].copy(),(h*.6+Vector((.35,-.55,-.75))).normalized(),0,10.5,90,t,.85,lambda y:Vector((.9*math.sin(y*.62),-.10,.85*math.cos(y*.62+.5)-.35))); a_,w_,b_,g2=rna(Q,31,0,up,.46,.30,3.3,grow=1.8); ln.tubes([A+a_[1:]],[W_+w_[1:]]); bs.tubes(R4+b_,[[z*.95 for z in q] for q in G4]+g2); body.rotation_euler=(.05*math.sin(t*.8),t*.04,0)
    EACH.append(each); sun=(-4.6,16,8.5)
    area((-5,15,13),(0,0,.5),9500,7,5,(.62,.80,1)); area((14,3,6),(0,0,0),1700,1.2,6,(.78,.90,1)); area((-6,-8,7),(0,0,0),420,3,4,(1,.92,.82))
    water(sun,((0,(.006,.009,.012)),(.35,(.060,.090,.115)),(1,(.50,.72,.90))),power=1.25); specks((.80,.90,1),kk); camera((.5,-13.6,.7),(.05,0,.15),31,1.7,(0,-.9,0)); key(sc.camera,"location",((0,(1.1,-14.4,1.1)),(LAST,(-.3,-12.8,.3)))); straight(sc.camera)
def film_insert():
    """Cloning. The DNA has been cut open and a new piece settles into the gap, short loose ends first."""
    world((.0003,.0011,.0012)); k=hide("k",(.013,.021,.022),.28,.25,.5,.12); kk=hide("kk",(.010,.015,.016),coat=.25,bump=.3); st,rg=Live(k,.148),Live(k,.080); E=3.0
    lig=[empty(made(lambda:(clump(HAND,2700,.080,kk,lambda p:math.hypot(p.x,p.y)>.92,box=2,skin=.05),clump(HAND,540,.110,kk,lambda p:math.hypot(p.x,p.y)>.96,box=2,sub=3)))) for _ in (0,1)]
    d=Vector((.95,.18,-.10)).normalized(); o=Vector((0,.8,-1.55)); up=Vector((0,-.25,1)).normalized()
    def each(f):
        t=f/FPS; bow=lambda s:Vector((0,.05*s*.5,.085*s)); P,a=rope(o,d,-14,14,24,t,.55,bow); x=Duplex(P,a,9,up); L,T,R_,G=[],[],[],[]
        put=lambda q:[A.append(v) for A,v in [(L,l) for l,_ in q[0]]+[(T,w) for _,w in q[0]]+[(R_,r) for r,_ in q[1]]+[(G,g) for _,g in q[1]]]; put(x.piece(-13.6,-E,0,1)); put(x.piece(E,13.6,-1,0))
        z=1-.62*soft(0,1,t/5.2); turn=Matrix.Rotation(-.34*z,3,"Y")@Matrix.Rotation(.30*z,3,"Z"); sway=Vector((.45*z+.12*math.sin(t*.7),-1.7*z,3.9*z+.10*math.sin(t*.9))); C=x.mid(0)[0]; n0=int((-E-a)/STEP); n1=int((E-a)/STEP)+1; pad=int(1.4/STEP)
        Q=[C+turn@(p-C)+sway for p in P[n0-pad:n1+pad]]; y=Duplex(Q,a+(n0-pad)*STEP,9,turn@up); put(y.piece(-E+Duplex.END+.12,E-Duplex.END-.12,-1,1))
        st.tubes(L,T); rg.tubes(R_,G)
        for i,s in enumerate((-E-1.5,E+1.5)):
            c=x.mid(s)[0]; n=(x.mid(s+.1)[0]-x.mid(s-.1)[0]).normalized(); lig[i].location=c; lig[i].scale=(1.12,)*3; lig[i].rotation_mode="QUATERNION"; lig[i].rotation_quaternion=n.to_track_quat("Z","Y")@Matrix.Rotation(1.1+i*2.2+.12*math.sin(t+i),3,"Z").to_quaternion()
    EACH.append(each); sun=(1.8,17,10.5)
    area((2.5,14,15),(0,0,.5),10500,7,5,(.20,.80,.90)); area((-14,3,5),(0,0,0),1500,1.2,6,(.20,.72,.80)); area((8,-8,6),(1,0,0),260,3,4,(.48,.86,.90))
    water(sun,((0,(.003,.016,.018)),(.35,(.018,.150,.165)),(1,(.22,.80,.90))),power=1.35); specks((.55,.95,1),kk); camera((-.3,-15.2,.5),(0,0,.30),31,1.8,(0,-.6,.4)); key(sc.camera,"location",((0,(-1.0,-16.0,1.0)),(LAST,(.5,-14.4,.1)))); straight(sc.camera)
