"""The hardtop jeep, side on, nose to the right (f=1). Needs g, core and props in scope: jeepb = far half, jeepf = near half (riders sit between)."""
def _J(x,y,f): return lambda u,v,z:(x+f*u,y+v,z)
def _rodaj(P,u,v,k,r=12.5):
    c=P(u,v,r)
    def m(X,V,lx,lv,w,h,w3):
        a=np.arctan2(w3[2]-c[2],w3[0]-c[0]);d=np.hypot(w3[2]-c[2],w3[0]-c[0]);q=np.where(d>r*.62,R('black'),np.where(d>r*.52,R('metal'),np.where(d<3,R('gold'),R('white'))));t=np.where(d>r*.62,.1-.7*(np.mod(a*14/pi+k*3,1)<.3)*(d>r*.86),np.where(d<3,.3,-.3-1.6*(np.abs(np.mod((a-k)*5/(2*pi),1)-.5)<.2)*(d>4)));return q,t,0
    return [(lambda Q:np.maximum(np.hypot(Q[0]-c[0],Q[2]-c[2])-r,np.abs(Q[1]-c[1])-4.2)-.6,m,1)]
def _catj(x,f,ca,cb):
    def m(X,V,lx,lv,w,h,w3):
        u=(w3[0]-x)*f;z=w3[2];r=np.where(z>35.5,R(cb),R(ca));r=np.where(np.abs(z-34.6)<1.1,R('white'),r);t=.25+.25*(vn(w3[0]*.06,z*.1,4)-.5)-.9*((np.abs(u+6)<.5)|(np.abs(u-24)<.5))*(z>17)*(np.abs(w3[1])>12)-.9*np.clip(1-(z-14)/9,0,1)*(vn(w3[0]*.16,z*.2,9)>.42);return r,t,0
    return m
def jeepb(x,y,f=1,k=0.,ca='maroon',cb='cream',a_=0):
    P=_J(x,y,f);m=_catj(x,f,ca,cb);g.obj();g.sdf((x-70,x+70,y-22,y-8,0,30),_rodaj(P,-34,-15,k)+_rodaj(P,37,-15,k))
    g.obj();g.sdf((x-68,x+72,y-21,y+17,9,50),[(smin(3,box(P(-16,-15,28),(45,3.4,9.5),2),box(P(-58,0,28),(3,17,9.5),2)),m,2),(box(P(-14,0,20),(44,16,2.4),1),('black',.2),1),(smin(3,box(P(42,0,31),(21,15,8.5),4.5),box(P(61,0,26),(3.6,16,7),2)),m,2.5),(box(P(25,0,39),(2.2,16,5),1),('black',.3),1)])
    for u in(-24,8): g.obj();g.sdf((P(u,0,0)[0]-12,P(u,0,0)[0]+12,y-12,y+12,20,52),[(smin(2,box(P(u,0,26),(8,11,3.4),2),box(P(u-8,0,38),(2.6,11,10),2)),('walnut',.2),1.5)])
    g.obj();g.sdf((P(21,0,0)[0]-9,P(21,0,0)[0]+9,y-9,y+9,36,54),[(torus(P(20,0,45),6,1,0),('black',.5),1.5)])
    for u in(-59,-8,26): g.obj();a=P(u,0,0)[0];g.front(a-1.4,a+1.4,36,72+a_,y-16,(cb,-.5))
def jeepf(x,y,f=1,k=0.,ca='maroon',cb='cream',roof='white',lampu=True,a_=0):
    P=_J(x,y,f);m=_catj(x,f,ca,cb)
    g.obj();g.sdf((x-68,x+70,y+8,y+21,9,46),[(box(P(-16,15,28),(45,3.4,9.5),2),m,2),(box(P(-34,17.5,27.5),(16,3.4,2.2),1.4),(ca,-.5),1.5),(smin(2,box(P(38,16.5,28.5),(18,4.4,2.6),1.6),box(P(21,16.5,22),(2.4,4.4,7),1.4)),(ca,.1),2),(box(P(2,18.2,15),(20,2.2,1.4),.8),('metal',-.2),1.5),(cap(P(8,18.6,33),P(13,18.6,33),.9),('metal',1),1)])
    g.obj();g.sdf((x-70,x+72,y+9,y+22,0,30),_rodaj(P,-34,16,k)+_rodaj(P,37,16,k))
    for u in(-59,-8,27): g.obj();a=P(u,0,0)[0];g.front(a-1.6,a+1.6,37,73+a_,y+16,(cb,.3))
    g.obj();g.line((P(27,0,0)[0],y+16-72-a_),(P(31,0,0)[0],y+16-38),2.2,cb,4.2,y+16.2)
    g.obj();g.sdf((x-70,x+44,y-22,y+24,70+a_,84+a_),[(smin(2,box(P(-15,0,75.4+a_),(50,19,2.8),2.4),box(P(-15,0,77+a_),(45,15,2.6),2.)),lambda X,V,lx,lv,w,h,w3:(np.full(np.shape(w3[0]),R(roof)),.3-.8*(np.abs(np.mod(w3[0]-x+6,16)-8)<.5)*(w3[2]>77+a_),0),2)])
    g.obj();g.sdf((x-66,x+30,y-18,y+19,79+a_,90+a_),[(cap(P(-56,s*13,84+a_),P(22,s*13,84+a_),.9),('black',.4),1.5) for s in(-1,1)]+[(cap(P(u,-13,84+a_),P(u,13,84+a_),.8),('black',.4),1.5) for u in(-54,-30,-6,18)]+[(cap(P(u,s*13,79+a_),P(u,s*13,84+a_),.9),('black',.3),1) for u in(-54,18) for s in(-1,1)])
    a=P(64.5,0,0)[0];g.obj();g.sdf((a-4,a+4,y-16,y+19,10,40),[(box(P(65,1,17.5),(2.2,17,2.6),1),('metal',.3),2)]+[(ell(P(64.5,s*9+1,31),(2.4,3.6,3.6)),('white',.6),2) for s in(-1,1)])
    if lampu: g.gr=4;g.ball(P(65,0,0)[0],y+10-31,2.6,'glow',5.6,y+15,.9);g.gr=0;g.ball(P(-62,0,0)[0],y+15-30,1.8,'maroon',4.6,y+19)
    g.obj();c=P(-61,16,40);g.ball(c[0]-f*3,y+8-36,9.5,'black',2.3,y+7);g.ball(c[0]-f*4,y+8-36,4,'white',3.8,y+7.2)
