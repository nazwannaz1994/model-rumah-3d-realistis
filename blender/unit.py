# ===== one unit (Type B), metres, origin = front-left corner on the plan; +y = rear
def unit():
    use('shell')
    # outer walls
    wall('y',0,0,Y,T,'ext','wall')
    wall('x',0,0,X,T,'accent','wall',[(.58,2.36,.55,2.3),(3.43,5.65,0,2.35)],mo='ext')
    wall('x',Y,0,X,T,'wall','ext',[(.50,1.20,0,2.1),(1.53,3.02,1.05,2.1),(3.12,3.90,0,2.1),(4.32,5.81,.95,2.1)],mo='ext')
    # inner walls
    xm=3.04
    wall('y',xm,0,7.83,t,'wall','wall',[(2.50,3.33,0,2.1),(4.98,5.82,0,2.1),(6.06,7.52,1.0,2.1)])
    wall('x',3.49,0,xm,t,'wall','bathtile',[(1.47,2.17,0,2.1)])
    wall('x',4.86,0,xm,t,'bathtile','wall')
    wall('x',7.83,0,xm,t,'wall','wall')
    wall('y',1.41,7.83,Y,t,'bathtile','wall')
    wall('y',4.07,7.41,Y,t,'wall','wall',[(7.55,8.38,0,2.1)])
    wall('x',7.41,4.0125,X,t,'wall','wall')
    # bath cladding on outer walls
    f=T/2
    box(f,f+.012,3.55,4.80,0,2.7,'bathdark');box(f+.012,xm-t/2,4.79,4.803,0,2.7,'bathtile')
    box(f,f+.012,7.89,Y-f,0,2.7,'bathtile');box(f+.012,1.352,7.887,7.9,0,2.7,'bathdark')
    # floors
    rect(0,X,0,Y,-.012,'concrete',.2)
    L=[(3.04,0),(X,0),(X,7.41),(4.07,7.41),(4.07,Y),(1.41,Y),(1.41,7.83),(3.04,7.83)]
    plate(L,0,'marble',.01);rect(4.07,X,7.41,Y,.0005,'marble',.01)
    rect(0,3.04,0,3.49,.001,'oak',.01);rect(0,3.04,4.86,7.83,.001,'oak',.01)
    rect(0,3.04,3.49,4.86,-.004,'bathdark',.006);rect(0,1.41,7.83,Y,-.004,'bathdark',.006)
    # skirting
    def sk(x0,x1,y0,y1):box(x0,x1,y0,y1,0,.09,'white',.003)
    s=.012;w=xm+t/2;f=T/2
    sk(w,w+s,f,2.44);sk(w,w+s,3.39,4.92);sk(w,w+s,5.88,7.89);sk(X-f-s,X-f,f,7.35);sk(4.07,X-f,7.3525-s,7.3525);sk(w,3.4,f,f+s)
    v=xm-t/2
    sk(f,f+s,f,3.43);sk(f,v,f,f+s);sk(f,1.41,3.4325-s,3.4325);sk(2.23,v,3.4325-s,3.4325);sk(v-s,v,f,2.44)
    sk(f,f+s,4.92,7.77);sk(f,v,7.7725-s,7.7725);sk(v-s,v,5.88,7.77)
    # openings
    window('x',0,.58,2.36,.55,2.3,3,sill=-1)
    window('x',Y,1.53,3.02,1.05,2.1,3,sill=1);window('x',Y,4.32,5.81,.95,2.1,3,sill=1);window('y',xm,6.06,7.52,1.0,2.1,3)
    # sliding door: fixed frame, one leaf slid half open
    a,b=3.43,5.65
    for p,q,l,h in((a,b,2.29,2.35),(a,a+.05,0,2.35),(b-.05,b,0,2.35),(a,b,0,.02)):bar('x',0,p,q,l,h,.13,'black')
    for p,q,y in((a+.05,a+1.13,.03),(a+.75,a+1.83,-.03)):
        for c,d,l,h in((p,q,.02,.09),(p,q,2.23,2.29),(p,p+.055,.02,2.29),(q-.055,q,.02,2.29)):bar('x',y,c,d,l,h,.04,'black')
        bar('x',y,p+.05,q-.05,.09,2.23,.008,'glass')
    door('y',xm,2.50,3.33,'b',-82);door('y',xm,4.98,5.82,'a',82)
    door('x',3.49,1.47,2.17,'b',-80,m='white',frame='white')
    door('y',4.07,7.55,8.38,'a',-78);door('x',Y,.50,1.20,'b',75,m='white',frame='black',t=.15);door('x',Y,3.12,3.90,'b',-85,m='black',frame='black',t=.15)
    # ---------- ceiling (goes away with the roof)
    use('ceil')
    rect(0,X,0,Y,H+.12,'ceil',.12)
    # dropped tray with warm cove in living + dining
    zc=H-.14
    for x0,x1,y0,y1 in((w,w+.45,f,7.35),(X-f-.45,X-f,f,7.35),(w+.45,X-f-.45,f,.5),(w+.45,X-f-.45,3.75,4.1),(w+.45,X-f-.45,6.95,7.35)):box(x0,x1,y0,y1,zc,H,'ceil')
    for y0,y1 in((.5,3.75),(4.1,6.95)):
        for x in(w+.43,X-f-.45):box(x,x+.02,y0,y1,zc+.03,zc+.05,'strip')
    def dl(x,y,z=H):cyl((x,y,z-.008),.055,.008,'white',20);cyl((x,y,z-.010),.038,.004,'lamp',16)
    for y in(1.2,2.6,4.9,6.1):dl(w+.22,y,zc);dl(X-f-.22,y,zc)
    for p in((.6,.9),(2.4,.9),(.6,2.7),(2.4,2.7),(.7,5.4),(2.3,5.4),(.7,7.2),(2.3,7.2),(.6,4.2),(2.0,4.2),(.7,8.5),(.7,9.9),(2.2,8.6),(3.4,8.6),(2.2,9.8),(3.4,9.8),(5,8.4),(5,9.8)):dl(*p)
    # ceiling fan (living)
    c=(4.62,2.12);cyl((*c,2.62),.018,.38,'blackm');lathe((*c,2.50),[(.03,0),(.1,.02),(.12,.07),(.09,.13),(.02,.15)],'blackm')
    for k in range(3):turn(turn(box(c[0]+.09,c[0]+.68,c[1]-.065,c[1]+.065,2.555,2.567,'walnuth',.004),R(8),(*c,2.56),'X'),R(120*k+25),(*c,0))
    # dining pendant
    d=(5.0,5.45)
    for k in(-.42,0,.42):
        tube([(d[0],d[1]+k,H),(d[0],d[1]+k,1.92)],.004,'blackm',6)
        lathe((d[0],d[1]+k,1.66),[(.15,0),(.145,.05),(.11,.13),(.05,.2),(.02,.26)],'brass',32);lathe((d[0],d[1]+k,1.68),[(.001,0),(.035,.01),(.045,.045),(.03,.08),(.001,.09)],'lamp',16)
    furnish(w,v,f)
def cushseat(x0,x1,y0,y1,z0,z1,m):return box(x0,x1,y0,y1,z0,z1,m,.055,seg=4)
def bed(cx,cy,w,l,duv,pil,thr):
    # headboard on low-x side
    x0=cx;hb='sofa'
    n=int(w/.2)
    for i in range(n):box(x0,x0+.09,cy-w/2-.08+(w+.16)*i/n+.003,cy-w/2-.08+(w+.16)*(i+1)/n-.003,.12,1.12,hb,.03,seg=3)
    box(x0+.09,x0+l+.06,cy-w/2-.03,cy+w/2+.03,.10,.30,'walnuth',.012)
    box(x0+.10,x0+l+.04,cy-w/2,cy+w/2,.30,.50,'fab_white',.05,seg=4)
    # duvet: draped grid
    n1,n2=46,46;V_=[];X0=x0+.62;X1=x0+l+.09
    for i in range(n1+1):
        for j in range(n2+1):
            u=i/n1;q=j/n2*2-1;y=q*(w/2+.055);x=X0+(X1-X0)*u
            e=max(0,(abs(q)-.93)/.07);g=max(0,(u-.965)/.035)
            z=.575+.013*sin(x*9+3*sin(y*4))+.012*sin(y*11+x*5)+.008*sin(x*23-y*17)
            z+=.02*(1-abs(q)**4);k=max(e,g);z=z-.27*k**1.6
            V_.append((x,y+cy,z))
    F_=[(i*(n2+1)+j,(i+1)*(n2+1)+j,(i+1)*(n2+1)+j+1,i*(n2+1)+j+1) for i in range(n1) for j in range(n2)]
    add('duvet',V_,F_,duv,True,ang=89)
    box(x0+.52,x0+.86,cy-w/2-.05,cy+w/2+.05,.56,.625,'fab_white',.03,seg=3)
    for s in(-1,1):
        pillow((x0+.30,cy+s*w*.24,.70),(.42,w*.44,.17),'fab_white',ry=-.55);pillow((x0+.44,cy+s*w*.21,.71),(.36,w*.36,.15),pil,ry=-.75)
    pillow((x0+.60,cy,.70),(.27,.5,.13),thr,ry=-.8)
    b=box(x0+l*.72,x0+l*.72+.42,cy-w/2-.07,cy+w/2+.07,.622,.650,thr,.012)
    for s in(-1,1):box(x0+l*.72,x0+l*.72+.42,cy+s*(w/2+.065)-.008,cy+s*(w/2+.065)+.008,.33,.645,thr,.006)
def table_lamp(x,y,z):
    lathe((x,y,z),[(.06,0),(.075,.03),(.09,.09),(.06,.17),(.018,.22),(.012,.28)],'ceramic');lathe((x,y,z+.25),[(.13,0),(.10,.17)],'sheer',28);lathe((x,y,z+.29),[(.001,0),(.03,.02),(.03,.06),(.001,.08)],'lamp',12)
def chair(cx,cy,a,m):
    o=[cushseat(cx-.22,cx+.22,cy-.22,cy+.22,.43,.50,m)]
    n=9;v=[];g=[]
    for i in range(n):  # curved back shell
        th=R(-52+104*i/(n-1));x=cx+.255*sin(th);y=cy+.02+.225*cos(th);
        for r,z in((0,.60),(0,.82),(.035,.82),(.035,.60)):v.append((x+r*sin(th),y+r*cos(th),z))
    for i in range(n-1):
        for k in range(4):q=(k+1)%4;g.append((i*4+k,i*4+q,i*4+4+q,i*4+4+k))
    g+=[(0,3,2,1)[::-1],tuple(4*(n-1)+k for k in(0,3,2,1))]
    b=add('back',v,g,m,True,ang=50);bm=bmesh.new();bm.from_mesh(b.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(b.data);bm.free();o.append(b)
    for sx in(-1,1):
        o.append(tube([(cx+sx*.17,cy-.17,.44),(cx+sx*.21,cy-.21,0)],.016,'walnut',10,.010));o.append(tube([(cx+sx*.2,cy+.13,.72),(cx+sx*.19,cy+.15,.44),(cx+sx*.22,cy+.23,0)],.016,'walnut',10,.010))
    for q in o:turn(q,a,(cx,cy,0))
def cab(x0,x1,y0,y1,z0,z1,m,face,n,handle='brass',gap=.004,hz=None):
    """cabinet run with n doors on side face ('+x','-x','+y','-y')"""
    box(x0,x1,y0,y1,z0,z1,m);d=.018;ax=face[1];s=1 if face[0]=='+' else -1
    a,b=(y0,y1) if ax=='x' else(x0,x1);pos=((x1 if s>0 else x0) if ax=='x' else(y1 if s>0 else y0))+s*d/2
    for i in range(n):
        p=a+(b-a)*i/n+gap/2;q=a+(b-a)*(i+1)/n-gap/2;w='y' if ax=='x' else 'x'
        bar(w,pos,p,q,z0+.003,z1-.003,d,m,.002)
        if handle:
            hp=(q-.035) if i%2==0 else(p+.035);c=hz or (z0+z1)/2;bar(w,pos+s*.02,hp-.005,hp+.005,c-.09,c+.09,.012,handle,.003)
def wc(x,y,a):
    o=[lathe((x,y-.40,.02),[(.11,0),(.115,.12),(.15,.27),(.185,.36),(.19,.385),(.14,.39)],'ceramic',32,1,1.25),lathe((x,y-.40,.41),[(.192,0),(.196,.015),(.17,.03),(.001,.034)],'ceramic',32,1,1.25),
       box(x-.115,x+.115,y-.42,y-.05,0,.38,'ceramic',.03,seg=3),box(x-.19,x+.19,y-.20,y-.005,.38,.78,'ceramic',.03,seg=3),box(x-.2,x+.2,y-.21,y,.78,.81,'ceramic',.01),cyl((x,y-.1,.81),.025,.006,'chrome')]
    for q in o:turn(q,a,(x,y,0))
def basin(x,y,a):
    """against wall at y, facing -y"""
    o=[box(x-.27,x+.27,y-.42,y,.60,.80,'walnuth',.004),box(x-.29,x+.29,y-.44,y,.80,.825,'stone',.003),
       lathe((x,y-.22,.825),[(.12,0),(.17,.05),(.185,.11),(.178,.115),(.15,.06),(.02,.02)],'ceramic',36,1.15,.9),
       tube([(x,y-.03,.83),(x,y-.03,1.05),(x,y-.06,1.09),(x,y-.13,1.09),(x,y-.15,1.06)],.011,'chrome'),
       box(x-.24,x+.24,y-.022,y,1.15,1.95,'mirror',.002),box(x-.25,x+.25,y-.012,y,1.14,1.96,'strip')]
    for q in o:turn(q,a,(x,y,0))
def plant(x,y,z,s=1,a=0):
    e=bpy.data.objects.new('plant',PL);coll(cur).objects.link(e);e.data=PL.copy();e.data.transform(M.Translation((x,y,z))@M.Rotation(a,4,'Z')@M.Scale(s,4));return e
def sansev(x,y,z,s=1,seed=1,pot='white'):
    r=random.Random(seed);lathe((x,y,z),[(.11*s,0),(.16*s,.30*s),(.15*s,.30*s),(.145*s,.26*s)],pot,28);cyl((x,y,z+.20*s),.14*s,.05*s,'soil')
    v=[];f=[]
    for k in range(16):
        a=r.uniform(0,2*pi);q=r.uniform(0,.08)*s;h=r.uniform(.5,1.0)*s;ln=r.uniform(.05,.3)*h;w=.028*s;tw=r.uniform(0,pi);b=len(v)
        for i in range(8):
            u=i/7;ww=w*(1.2*(u+.15)**.4*(1-u)**.45+.02);c=V((x+cos(a)*(q+ln*u*u),y+sin(a)*(q+ln*u*u),z+.24*s+h*u));d=V((cos(tw+u*.8),sin(tw+u*.8),0));v+=[c-d*ww,c+V((-d.y,d.x,0))*ww*.35,c+d*ww]
        for i in range(7):f+=[(b+3*i,b+3*i+1,b+3*i+4,b+3*i+3),(b+3*i+1,b+3*i+2,b+3*i+5,b+3*i+4)]
    add('sans',v,f,'leafy',True,ang=80)
def furnish(w,v,f):
    use('furn');xr=X-f
    # ---------- LIVING: sofa on party wall, TV on bedroom wall
    y0,y1=.45,2.85;xs=xr-.93
    box(xs+.06,xr-.05,y0+.03,y1-.03,.12,.27,'sofa',.03,seg=3);box(xr-.24,xr-.03,y0+.05,y1-.05,.2,.70,'sofa',.06,seg=4)
    for a in(y0,y1-.17):box(xs+.04,xr-.03,a,a+.17,.1,.58,'sofa',.055,seg=4)
    m=(y0+y1)/2
    for a,b in((y0+.175,m-.003),(m+.003,y1-.175)):
        cushseat(xs,xr-.24,a,b,.27,.45,'sofa');turn(cushseat(xr-.42,xr-.22,a+.01,b-.01,.44,.82,'sofa'),R(10),(xr-.3,0,.44),'Y')
    pillow((xr-.47,y0+.42,.63),(.45,.45,.16),'fab_rust',ry=-1.2,rz=.15);pillow((xr-.47,y1-.42,.63),(.45,.45,.16),'fab_teal',ry=-1.2,rz=-.2);pillow((xr-.54,y1-.80,.60),(.32,.5,.14),'fab_white',ry=-1.15,rz=.08)
    for a in(y0+.1,y1-.1):
        for b in(xs+.14,xr-.12):cyl((b,a,0),.016,.11,'walnut',12,.02)
    box(3.55,xs+.25,.55,2.95,.0,.014,'rug',.005)
    for c,r,h in(((4.42,1.52),.36,.40),((4.18,2.12),.25,.32)):
        lathe((*c,h-.03),[(r-.012,0),(r,.008),(r,.022),(r-.008,.03)],'stone' if r>.3 else 'ashh',48);lathe((*c,0.014),[(r*.45,0),(r*.42,.02),(r*.32,h*.5),(r*.45,h-.045)],'walnut',36)
    for i,(k,mm) in enumerate((('fab_white',(.24,.17)),('fab_teal',(.21,.15)))):turn(box(4.35-mm[0]/2,4.35+mm[0]/2,1.45-mm[1]/2,1.45+mm[1]/2,.40+.022*i,.42+.022*i,k,.002),.3+.35*i,(4.35,1.45,0))
    lathe((4.50,1.68,.40),[(.03,0),(.055,.04),(.05,.10),(.02,.15),(.025,.18)],'ceramic',24);sansev(3.28,.36,0,1.15,3,'white')
    # TV wall: fluted timber + floating console
    for i in range(36):box(w,w+.022,.42+i*.05,.42+i*.05+.036,.0,H-.14,'walnut',.004)
    box(w+.02,w+.40,.30,2.36,.22,.50,'ashh',.004)
    for i in range(3):box(w+.40,w+.418,.302+i*.687,.302+i*.687+.68,.225,.495,'ashh',.003)
    box(w+.05,w+.085,.62,2.08,.88,1.70,'blackm',.006);box(w+.085,w+.088,.63,2.07,.89,1.69,'screen')
    box(w+.12,w+.22,.85,1.75,.50,.565,'blackm',.02);lathe((w+.2,2.18,.50),[(.05,0),(.08,.06),(.07,.14),(.03,.2),(.035,.24)],'fab_rust',24)
    # AC
    box(w,w+.21,3.42,4.27,2.34,2.62,'white',.03,seg=4);box(w+.17,w+.215,3.45,4.24,2.355,2.375,'dark')
    # art above sofa
    for a in(1.15,2.15):
        box(xr-.03,xr,a-.36,a+.36,1.25,2.2,'black',.003);box(xr-.032,xr-.0295,a-.335,a+.335,1.275,2.175,'fab_white');o=box(xr-.034,xr-.032,a-.26,a+.26,1.38,2.07,'art')
    # sheer + curtain at sliding door
    drape(w+.02,3.44,.16,.01,2.72,'curtain',folds=4);drape(5.55,xr-.03,.16,.01,2.72,'curtain',folds=5);tube([(w,.16,2.73),(xr,.16,2.73)],.012,'black')
    # ---------- DINING
    dx,dy=5.0,5.45;box(dx-.42,dx+.42,dy-.8,dy+.8,.715,.745,'walnuth',.012,seg=3)
    for sx in(-1,1):
        for sy in(-1,1):tube([(dx+sx*.33,dy+sy*.68,.72),(dx+sx*.37,dy+sy*.75,0)],.026,'walnut',14,.016)
    for sy in(-.37,.37):chair(dx-.50,dy+sy,R(90),'fab_teal');chair(dx+.50,dy+sy,R(-90),'fab_sand')
    lathe((dx,dy,.745),[(.06,0),(.15,.03),(.19,.075),(.185,.078),(.14,.04),(.02,.02)],'ceramic',36)
    for k,(a,b) in enumerate(((0,0),(.07,.04),(-.06,.05),(-.02,-.08))):lathe((dx+a,dy+b,.775+.012*(k==0)),[(.001,0),(.03,.012),(.04,.04),(.03,.07),(.001,.078)],'fab_rust' if k%2 else 'fab_sand',18)
    for sy in(-.37,.37):
        for sx in(-1,1):lathe((dx+sx*.26,dy+sy,.746),[(.08,0),(.13,.012),(.128,.014),(.02,.004)],'ceramic',32)
    # sideboard on utility wall
    cab(4.35,5.85,6.98,7.35,.16,.78,'ashh','-y',4);box(4.33,5.87,6.96,7.35,.78,.80,'walnuth',.003)
    for a in(4.45,5.75):
        for b in(7.03,7.29):cyl((a,b,0),.015,.16,'blackm',10)
    plant(4.62,7.15,.80,.62);table_lamp(5.62,7.17,.80)
    for q,z,k in(([(.38,0),(.38,.02),(.001,.021)],0,'brass'),([(.365,.0215),(.001,.022)],0,'mirror')):
        o=lathe((0,0,0),q,k,64);o.data.transform(M.Translation((5.1,7.3525,1.62))@M.Rotation(R(90),4,'X'))
    # ---------- KITCHEN (L): sink under window, hob on bath wall
    kx=1.4675;ky=Y-f
    cab(kx,3.06,ky-.58,ky,.1,.86,'cabg','-y',3,hz=.74);cab(kx,kx+.58,8.72,ky-.58,.1,.86,'cabg','+x',3,hz=.74)
    box(kx,3.06,ky-.54,ky,0,.1,'dark');box(kx,kx+.54,8.72,ky,0,.1,'dark')
    sx0,sx1=2.05,2.85  # worktop with sink cut-out
    for a in((kx,sx0,ky-.62,ky),(sx1,3.08,ky-.62,ky),(sx0,sx1,ky-.62,ky-.52),(sx0,sx1,ky-.1,ky),(kx,kx+.62,8.70,ky-.62)):box(*a,.86,.90,'stone')
    box(sx0-.01,sx1+.01,ky-.53,ky-.09,.68,.69,'steel')
    for a in((sx0-.01,sx0,ky-.53,ky-.09),(sx1,sx1+.01,ky-.53,ky-.09),(sx0,sx1,ky-.53,ky-.52),(sx0,sx1,ky-.1,ky-.09)):box(*a,.68,.902,'steel')
    tube([(2.45,ky-.06,.9),(2.45,ky-.06,1.2),(2.45,ky-.09,1.27),(2.45,ky-.16,1.30),(2.45,ky-.23,1.27),(2.45,ky-.25,1.2)],.012,'chrome')
    box(kx,kx+.012,8.72,ky,.9,1.52,'bathtile');box(kx,1.53,ky-.012,ky,.9,1.52,'bathtile')
    box(kx+.08,kx+.52,9.0,9.7,.90,.908,'screen',.002)
    for a in(9.17,9.53):lathe((kx+.28,a,.908),[(.07,0),(.075,.012),(.03,.022),(.001,.024)],'blackm',24);[turn(box(kx+.18,kx+.38,a-.006,a+.006,.93,.94,'blackm'),R(q),(kx+.28,a,0)) for q in(0,90)]
    lathe((kx+.28,9.17,.942),[(.09,0),(.105,.01),(.105,.11),(.10,.112),(.095,.02),(.01,.012)],'steel',32);tube([(kx+.385,9.17,1.03),(kx+.53,9.19,1.045)],.009,'blackm')
    box(kx,kx+.34,8.72,8.98,1.52,2.35,'cab');cab(kx,kx+.34,8.70,9.0,1.52,2.35,'cab','+x',1,hz=1.66);cab(kx,kx+.34,9.72,ky,1.52,2.35,'cab','+x',2,hz=1.66)
    box(kx,kx+.45,9.02,9.70,1.52,1.58,'steel',.005);box(kx,kx+.28,9.2,9.52,1.58,H,'steel',.003)
    # fridge
    box(kx+.02,kx+.66,7.93,8.64,.03,1.80,'steel',.012);
    for a,b in((.05,1.12),(1.13,1.79)):box(kx+.665,kx+.70,7.935,8.635,a,b,'steel',.008)
    for a,b in((.55,1.02),(1.22,1.55)):box(kx+.72,kx+.735,8.55,8.57,a,b,'black',.004)
    lathe((kx+.3,ky-.3,.9),[(.045,0),(.06,.03),(.055,.14),(.045,.16)],'ceramic',20);turn(box(kx+.05,kx+.08,ky-.52,ky-.2,.9,1.25,'ashh',.008),R(-8),(kx+.05,0,.9),'Y')
    for i,k in enumerate(('fab_rust','fab_sand','cabg')):cyl((kx+.15,8.80+i*.06,.9),.028,.15-.02*i,k,16)
    # ---------- UTILITY: washer, dryer, shelving, ironing
    ux=4.1275;uy=Y-f
    for a in(xr-.66,xr-1.32):
        box(a+.01,a+.63,uy-.62,uy-.02,.02,.86,'white',.015);
        c=(a+.32,uy-.62,.44);o=lathe((0,0,0),[(.23,0),(.225,.03),(.17,.035),(.16,.01)],'steel',36);p=lathe((0,0,.0),[(.165,.012),(.10,.03),(.001,.036)],'screen',30)
        for q in(o,p):q.data.transform(M.Translation(c)@M.Rotation(R(90),4,'X'))
        box(a+.05,a+.59,uy-.626,uy-.61,.74,.83,'dark',.003)
    box(xr-1.36,xr,uy-.66,uy,.88,.91,'ashh',.003)
    cab(xr-.36,xr,7.55,9.3,1.5,2.3,'cab','-x',4,hz=1.6);box(xr-.40,xr,7.55,9.3,.0,.0+.02,'ashh')
    for z in(.45,.9):box(xr-.40,xr,7.55,9.3,z,z+.025,'ashh',.003)
    for a in(7.56,8.4,9.27):box(xr-.40,xr-.005,a,a+.025,0,.92,'ashh',.002)
    for i,(a,z,k) in enumerate(((7.65,.03,'fab_sand'),(8.05,.03,'fab_sand'),(8.5,.03,'fab_grey'),(8.9,.03,'fab_grey'),(7.7,.475,'fab_white'),(8.55,.475,'towel'))):box(xr-.36,xr-.04,a,a+.32,z,z+.26,k,.03,seg=3)
    for i in range(4):box(xr-.34,xr-.06,7.7,8.05,.925+i*.05,.970+i*.05,('fab_white','towel','fab_teal','fab_white')[i],.018,seg=3)
    # ---------- MASTER
    bed(f+.01,1.33,1.6,2.0,'fab_white','fab_teal','fab_rust')
    for a in(.27,2.40):
        box(f,f+.42,a-.2,a+.2,.16,.52,'ashh',.005);box(f+.42,f+.437,a-.196,a+.196,.165,.515,'ashh',.003);table_lamp(f+.2,a,.52)
        for b in(-.16,.16):[cyl((f+c,a+b,0),.012,.16,'blackm',8) for c in(.05,.38)]
    cab(f,1.36,2.86,3.43,.04,2.5,'cab','-y',3,hz=1.1);box(f,1.36,2.88,3.43,0,.04,'dark')
    box(f,f+.02,.09,2.65,1.2,1.225,'walnuth')
    box(f,f+.03,.98,1.68,1.45,2.05,'black',.003);box(f+.03,f+.032,1.02,1.64,1.49,2.01,'art')
    box(f+1.5,v-.25,.5,2.2,.002,.013,'rug',.005)
    drape(f+.03,.62,.17,.02,2.6,'curtain',folds=6);drape(2.32,v-.03,.17,.02,2.6,'curtain',folds=6);drape(.60,2.34,.12,.02,2.58,'sheer',folds=18,amp=.022);tube([(f,.15,2.61),(v,.15,2.61)],.012,'black')
    # ---------- BEDROOM 1
    bed(f+.01,6.75,1.2,1.95,'fab_sand','fab_grey','fab_teal')
    cab(f,1.95,4.925,5.47,.04,2.5,'cab','+y',4,hz=1.1)
    box(f,f+.38,5.75,6.0,.18,.5,'ashh',.005);table_lamp(f+.2,5.87,.5)
    box(f,f+.03,6.45,7.05,1.45,2.0,'black',.003);box(f+.03,f+.032,6.49,7.01,1.49,1.96,'art')
    # blind on internal window
    for i in range(20):turn(box(v-.045,v-.02,6.08,7.50,2.12-i*.026,2.123-i*.026,'white'),R(25),(v-.03,0,2.12-i*.026),'Y')
    # ---------- BATH 1 (rear wall y=4.79)
    yb=4.788;basin(1.47,yb,0);wc(2.50,yb,0)
    bar('y',1.0,3.56,4.78,.0,2.05,.01,'frost');box(.985,1.015,3.55,4.79,2.05,2.07,'chrome');box(.985,1.015,3.55,4.79,0,.02,'chrome')
    def shower(x,y,s):tube([(x,y,1.0),(x,y,2.15),(x,y+s*.06,2.2),(x,y+s*.3,2.2)],.011,'chrome');lathe((x,y+s*.3,2.17),[(.11,0),(.11,.01),(.02,.03)],'chrome',32);box(x-.12,x+.12,y,y+s*.05,1.0,1.05,'chrome',.01)
    shower(.5,yb-.03,-1);box(2.02,2.1,yb-.03,yb,.68,.80,'chrome',.004);box(2.15,2.75,yb-.2,yb,1.15,1.17,'walnuth',.003);[box(2.3,2.6,yb-.18,yb-.02,1.17+i*.05,1.215+i*.05,('fab_white','towel')[i%2],.02,seg=3) for i in range(3)]
    # ---------- BATH 2 (rear access): basin + wc on the left wall, shower at the end
    basin(f+.013,10.05,R(90));wc(f+.013,9.18,R(90));shower(.72,7.93,1)
    bar('x',8.72,f+.01,.80,0,2.05,.01,'frost');box(f+.01,.80,8.705,8.735,2.05,2.07,'chrome')
