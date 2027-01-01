# shared pieces for campus interiors
def jendela(x0,x1,z0,z1,Y=1.5,cur=None):
    """a tall window onto the trees"""
    g.obj();g.front(x0-4,x1+4,z0-4,z1+4,Y,('white',.3));g.gr=COOL;g.obj(0);w=x1-x0
    def f(X,V,lx,lv,ww,h,w3=None):
        n=vn(X*.05,0*V+3,int(x0))+.16*vn(X*.3,V*.3,4);m=vn(X*.11,V*.13,7);k=h2(X//3,V//2,5);tr=(lv<h*(.30+.5*n));nr=(lv<h*(.14+.35*vn(X*.07,0*V,int(x0)+9)+.05*k));r=np.where(nr,R('grass'),np.where(tr,R('leaf'),R('blue')));t=np.where(nr,-.5+.9*k,np.where(tr,-.9+1.1*m+1.0*(k>.62)-.5*(k<.2)+.8*(lv/h),1.1+.6*(lv/h)));q=np.abs(np.mod(lx+lv*.8,70)-20)<5;return r,t+.6*q,full(X,'blue')*0+.34
    g.front(x0,x1,z0,z1,Y+.2,f,False);g.gr=0
    for i in range(1,3): g.front(x0+w*i/3-.9,x0+w*i/3+.9,z0,z1,Y+.5,('white',.4),False)
    g.front(x0,x1,(z0+z1)/2+8,(z0+z1)/2+9.6,Y+.5,('white',.3),False);g.obj();g.cube(x0-6,1,z0-6,w+12,5,3,('white',.4))
def acin(x,z): g.obj();g.cube(x,1,z,46,9,13,('white',.2),('white',.5));g.front(x+3,x+43,z+2,z+4,10.2,('black',-.4),False);g.obj(3);g.ball(x+41,10.4-z-10,.9,'leaf',5,11)
def jam(x,z): g.obj();g.paint(x-8,x+8,1.5-z-8,1.5-z+8,lambda X,V:(np.hypot(X-x,V+z-1.5)<7.4,np.where(np.hypot(X-x,V+z-1.5)>6,R('walnut'),R('white')),4.6-.06*(X-x)),1.5);g.line((x,1.5-z),(x,1.5-z-4.6),.8,'black',2,1.9);g.line((x,1.5-z),(x+3.4,1.5-z+1),.8,'black',2,1.9)
def kuliah(x,y,rn='navy',stuff=0,back=True):
    """lecture chair seen from behind: seat, writing arm on the right, backrest nearest to us"""
    for a in(-8,7): g.obj();g.cube(x+a,y-9,0,1.6,1.6,15,('metal',.3));g.cube(x+a,y+5,0,1.6,1.6,30,('metal',.4))
    g.obj();g.cube(x-9,y-10,15,18,15,3,(rn,.2),(rn,.6));g.obj();g.cube(x+5,y-17,24,13,15,1.8,wood('oak','x',.3),wood('oak','x',.7))
    if stuff: g.obj();g.cube(x+7,y-15,25.9,9,8,1,('white',.4),('white',.7));g.line((x+8,y-10-27),(x+14,y-13-27),.9,('maroon','blue','leaf')[stuff%3],4,y-8)
    if back: g.obj();g.cube(x-9,y+5,22,18,2,13,(rn,.1),(rn,.7))
    solid(x-9,x+9,y-9,y+7,20)
