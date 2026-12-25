"""Pictures for the homepage: one process for every instrument, built from the same parts as the films. Loaded by film.py."""
def threads(k,g,s=1.0): return Live(k,.148*s),Live(k,.080*s),Live(g,.150*s),Live(g,.084*s)
def sit(e,x,s,turn,size):
    """Put a protein on the DNA at s, with its groove along the thread."""
    c=x.mid(s)[0]; n=(x.mid(s+.1)[0]-x.mid(s-.1)[0]).normalized(); e.location=c; e.scale=(size,)*3; e.rotation_mode="QUATERNION"; e.rotation_quaternion=n.to_track_quat("Z","Y")@Matrix.Rotation(turn,3,"Z").to_quaternion()
def protein(lobes,m,hole=.98,box=2,n=2700): return empty(made(lambda:(clump(lobes,n,.080,m,lambda p:math.hypot(p.x,p.y)>hole,box=box,skin=.05),clump(lobes,n//5,.110,m,lambda p:math.hypot(p.x,p.y)>hole+.04,box=box,sub=3))))
def film_primers():
    """PCR. The two strands have come apart, a short primer sits on each and a polymerase has found its end."""
    world((.0010,.0006,.0004)); k=hide("k",(.026,.019,.014),.28,.25,.5,.12); kk=hide("kk",(.013,.011,.010),coat=.25,bump=.3); g=hide("g",(.150,.118,.092),.30,.15,.5,.12); st,rg,ln,bs=threads(k,g)
    pol=[protein(HAND,kk) for _ in (0,1)]; up=Vector((0,-.3,1)).normalized(); E=3.4
    M=((Vector((-.7,.2,-.55)),Vector((.90,-.16,.36)).normalized(),12,1.0),(Vector((1.4,6.2,2.5)),Vector((-.95,.10,.10)).normalized(),33,2.4))
    def each(f):
        t=f/FPS; L,T,R_,G,A,W_,B,H=[],[],[],[],[],[],[],[]
        for i,(o,d,q,turn) in enumerate(M):
            P,a=rope(o,d,-13,13,q,t,.75); free=lambda x,side:(.42*(1-soft(-E-1.6,-E,x)*soft(E+2.6,E+1.0,x)),Vector()); x=Duplex(P,a,q+3,up,gap=free)
            l,w=x.strand(-12.6,12.6,-1); L.append(l); T.append(w); p,w=x.strand(-E,E,1); A.append(p); W_.append(w)
            for r,h in (x.stubs(-12.4,-E-.1,-1),x.stubs(E+.1,12.4,-1)): R_+=r; G+=h
            r,h=x.pairs(-E+.05,E-.05); B+=r; H+=h; sit(pol[i],x,E+.55,turn+.1*math.sin(t),1.18)
        st.tubes(L,T); rg.tubes(R_,G); ln.tubes(A,W_); bs.tubes(B,H)
    EACH.append(each); sun=(5.5,17,8.0)
    area((6,16,12),(0,1,.5),11000,7,5,(1,.34,.075)); area((-14,4,6),(0,0,0),2300,1.2,6,(1,.52,.24)); area((-3,-9,7),(0,0,0),420,3,4,(1,.72,.50))
    water(sun,((0,(.020,.005,.0015)),(.35,(.34,.066,.010)),(1,(1,.30,.050))),((0,.085),(LAST,.055)),((0,.12),(LAST,.05)),.80); specks((1,.55,.24),kk); camera((1.15,-13.2,.4),(1.05,0,.05),31,1.8,(.4,-.6,0))
def film_ligate():
    """Cloning. A plasmid has been cut open and the insert turns into the gap, loose ends first."""
    world((.0003,.0011,.0012)); k=hide("k",(.013,.021,.022),.28,.25,.5,.12); kk=hide("kk",(.010,.015,.016),coat=.25,bump=.3); g=hide("g",(.190,.270,.265),.30,.15,.5,.12); st,rg,ln,bs=threads(k,g,.64); E=2.7; SIZE=dict(R=.58,RISE=.23,PITCH=2.4)
    lig=[protein(HAND,kk,.90) for _ in (0,1)]; o=Vector((-.62,.5,0)); up=Vector((1,-.35,0)).normalized(); RHO=5.6  # the ring closes to the left, away from the reader
    def each(f):
        t=f/FPS; P,a=rope(o,Vector((0,0,1)),-15,15,24,t,.42,lambda s:Vector((-math.sin(s/RHO),.35*math.sin(s/RHO)*(1 if s>0 else -1),math.cos(s/RHO)-1))); x=Duplex(P,a,9,up,**SIZE); C=x.mid(0)[0]
        turn=Matrix.Rotation(.34,3,"Y")@Matrix.Rotation(-.30,3,"X"); pad=int(1.4/STEP); n0=int((-E-a)/STEP)-pad; n1=int((E-a)/STEP)+1+pad; y=Duplex([C+turn@(p-C)+Vector((1.62,-1.3,.05)) for p in P[n0:n1]],a+n0*STEP,9,turn@up,**SIZE)
        for th,ba,parts in ((st,rg,(x.piece(-14.6,-E,0,1),x.piece(E,14.6,-1,0))),(ln,bs,(y.piece(-E+Duplex.END+.1,E-Duplex.END-.1,-1,1),))): th.tubes(*zip(*(z for q in parts for z in q[0]))); ba.tubes(*zip(*(z for q in parts for z in q[1])))
        for i,s in enumerate((-E-1.0,E+1.0)): sit(lig[i],x,s,1.1+i*2.2,.80)
    EACH.append(each); sun=(2.2,17,9.0)
    area((3,14,14),(0,0,.5),10500,7,5,(.20,.80,.90)); area((-14,3,5),(0,0,0),1900,1.2,6,(.20,.72,.80)); area((7,-9,6),(1,0,0),560,3,4,(.48,.86,.90))
    water(sun,((0,(.003,.016,.018)),(.35,(.018,.150,.165)),(1,(.22,.80,.90))),power=1.05); specks((.55,.95,1),kk); camera((.85,-14.7,.2),(.16,0,0),31,1.9,(.6,-.8,0))
def film_plasmid():
    """The whole construct: one closed ring of DNA with two genes on it and the protein that reads one of them."""
    world((.0005,.0007,.0009)); k=hide("k",(.018,.020,.023),.28,.25,.5,.12); kk=hide("kk",(.011,.012,.014),coat=.25,bump=.3); g=hide("g",(.240,.262,.285),.30,.15,.5,.12); st,rg,ln,bs=threads(k,g,.56)
    pol=[protein(HAND,kk,.90) for _ in range(3)]; N=760; RR=5.2; tip=Matrix.Rotation(math.radians(-52),3,"X")@Matrix.Rotation(math.radians(9),3,"Y")
    def each(f):
        t=f/FPS; Q=[]
        for i in range(N+1): h=2*math.pi*i/N; c,s=math.cos(h),math.sin(h); r=RR*(1+.16*nz(1.1*c+4+.1*t,.31*s+2)+.07*nz(2.6*s+9,.6*c)); Q.append(tip@Vector((r*c*1.12,.95*nz(1.3*c+7,.35*s+1),r*s)))
        P=[Q[0]]; left=STEP
        for p,q in zip(Q,Q[1:]):  # the same step all the way round
            n=(q-p).length; z=left
            while z<n: P.append(p.lerp(q,z/n)); z+=STEP
            left=z-n
        end=(len(P)-1)*STEP; x=Duplex(P,0,6,Vector((0,-1,.2)),R=.50,RISE=.20,PITCH=2.10); J=((.0,.9,0),(.9,8.6,1),(8.6,12.6,0),(12.6,20.4,1),(20.4,end,0)); D,B=([],[],[],[]),([],[],[],[])
        for a,b,on in J:
            q=B if on else D
            for side in (1,-1): l,w=x.strand(a,b+STEP,side); q[0].append(l); q[1].append(w)
            r,h=x.pairs(a+.02,b); q[2].extend(r); q[3].extend(h)
        st.tubes(D[0],D[1]); rg.tubes(D[2],D[3]); ln.tubes(B[0],B[1]); bs.tubes(B[2],B[3])
        for i,s in enumerate((.12,15.6,end*.80)): sit(pol[i],x,s,.6+i*1.7,(.74,.78,.60)[i])
    EACH.append(each); sun=(-4.6,16,8.5)
    area((-5,15,13),(0,0,.5),9500,7,5,(.62,.80,1)); area((14,3,6),(0,0,0),1900,1.2,6,(.78,.90,1)); area((-5,-10,8),(0,0,0),620,3,4,(1,.92,.82))
    water(sun,((0,(.006,.009,.012)),(.35,(.060,.090,.115)),(1,(.50,.72,.90))),power=.95); specks((.80,.90,1),kk); camera((.3,-16.2,.6),(0,0,-.1),31,2.4,(0,-2.6,-2.4))
GRIP=((1.45,.30,.62,1.18),(1.05,-1.05,.95,.86),(.75,1.30,.55,.80),(1.90,-.35,1.55,.72),(.30,1.35,1.30,.52),(.25,-1.42,.35,.50))
def film_enzymes():
    """Restriction enzymes. Two identical halves close around the DNA, turned half a circle against each other, the way EcoRI holds its site."""
    world((.0010,.0003,.0004)); k=hide("k",(.024,.015,.016),.28,.25,.5,.12); kk=hide("kk",(.016,.011,.012),coat=.25,bump=.3); g=hide("g",(.052,.034,.035),.32,.2,.45,.2); st,rg=Live(k,.148),Live(k,.080)
    both=GRIP+tuple((-x,y,-z,r) for x,y,z,r in GRIP); up=Vector((0,-.25,1)).normalized()  # half a turn around the axis that points at the reader
    enz=[protein(both,g if i==0 else kk,1.02,3.2,(8200,5200,5200)[i]) for i in range(3)]; M=((Vector((0,.2,0)),Vector((.93,.26,.24)).normalized(),14,((0,0),)),(Vector((2.6,7.2,2.7)),Vector((.96,-.12,-.22)).normalized(),45,((1,-5.6),(2,1.9))))
    def each(f):
        t=f/FPS; L,T,R_,G=[],[],[],[]
        for o,d,q,on in M:
            P,a=rope(o,d,-14,14,q,t,.75); x=Duplex(P,a,q+2,up)
            for side in (1,-1): l,w=x.strand(-13.6,13.6,side); L.append(l); T.append(w)
            r,h=x.pairs(-13.4,13.4); R_+=r; G+=h
            for i,s in on: sit(enz[i],x,s,math.pi/2+(0,.9,-1.3)[i]+.08*math.sin(t+i),(1.18,1.0,1.0)[i])
        st.tubes(L,T); rg.tubes(R_,G)
    EACH.append(each); sun=(4.8,16,8.5)
    area((5.5,15,13),(0,0,.5),9800,7,5,(1,.20,.13)); area((-14,3,6),(0,0,0),1900,1.2,6,(1,.36,.26)); area((-5,-9,7),(0,0,0),430,3,4,(1,.74,.66))
    water(sun,((0,(.016,.002,.002)),(.35,(.26,.022,.018)),(1,(1,.17,.11))),((0,.085),(LAST,.055)),((0,.12),(LAST,.05)),.72); specks((1,.42,.32),kk); camera((.1,-14.2,.5),(0,0,.1),31,1.9,(0,-1.2,0))
