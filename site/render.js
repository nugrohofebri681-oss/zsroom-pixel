// Renderer: pixel-art G-buffer (albedo, normal, height) relit per pixel in half-float HDR.
'use strict';
const K = 2, VIEW_W = 1280, VIEW_H = 720;
let OX = 20, OY = 122, ROOM_W = 1280, ROOM_H = 720; // follow the current map, see setMap()
const VS = `#version 300 es
in vec2 p; out vec2 uv; void main(){ uv=p*.5+.5; gl_Position=vec4(p,0.,1.); }`;
const HEAD = `#version 300 es
precision highp float; precision highp int; precision highp sampler2D;
`;
/* still water: the painted reflection sways; pool texels carry a full blue in the light map */
const POOL = `bool kolam(ivec2 q){ vec3 e=texelFetch(roomE,q,0).rgb; return e.b>.99&&int(e.g*255./20.+.5)!=6; }
ivec2 riak(ivec2 q){ if(!kolam(q)) return q; float y=float(q.y),x=float(q.x); vec2 o=vec2(1.2*sin(y*.21+time*1.5)+.7*sin(y*.53-time*2.1+x*.02)+.5*sin(x*.05+time),.6*sin(x*.06+y*.1+time*1.3)); ivec2 k=q+ivec2(floor(o+.5)); return kolam(k)?k:q; }
`;
const FS_ROOM = HEAD + `
uniform sampler2D room,roomG,roomE; uniform float time;` + POOL + `
uniform ivec2 size; uniform vec2 cam; uniform vec2 view; layout(location=0) out vec4 c; layout(location=1) out vec4 g;
void main(){ ivec2 q=ivec2(gl_FragCoord.x+cam.x, view.y-gl_FragCoord.y+cam.y);
 if(q.x<0||q.y<0||q.x>=size.x||q.y>=size.y){ c=vec4(.055,.03,.085,0.); g=vec4(.5,1.,0.,0.); return; }
 q=riak(q); c=vec4(texelFetch(room,q,0).rgb,0.); g=vec4(texelFetch(roomG,q,0).rgb,0.); }`;
const VS_SPR = `#version 300 es
in vec2 p; uniform vec4 dst; uniform vec2 view; out vec2 l; void main(){ vec2 a=p*.5+.5; l=a; vec2 s=dst.xy+a*dst.zw; gl_Position=vec4(s.x/view.x*2.-1.,1.-s.y/view.y*2.,0.,1.); }`;
const FS_SPR = HEAD + `
uniform sampler2D spr,sprG,roomG,roomE; uniform vec4 src; uniform vec2 cam,view; uniform vec4 foot; /* x=plane Y, y=foot row in cell, z=lift, w=mode */
uniform vec3 tint; uniform float oy,zs; in vec2 l; layout(location=0) out vec4 c; layout(location=1) out vec4 g;
void main(){ vec2 lp=floor(l*src.zw); ivec2 t=ivec2(src.xy+lp); vec4 a=texelFetch(spr,t,0); if(a.a<.5) discard;
 ivec2 q=ivec2(gl_FragCoord.x+cam.x, view.y-gl_FragCoord.y+cam.y);
 float h=max(0.,(foot.y-lp.y)/2.)+foot.z; vec4 rg=texelFetch(roomG,q,0); float ry=(float(q.y)+.5-oy)/2.+rg.b*zs;
 if(foot.w>3.5){ if(abs(texelFetch(roomE,q,0).g*255.-200.)>4.||q.x<0||q.y<0) discard; vec4 m=texelFetch(sprG,t,0); c=vec4(a.rgb*tint,0.); g=vec4(m.r,m.g,m.b,.2+.2*(foot.w-4.)); return; }
 if(foot.w>2.5){ if(rg.b*zs>1.||rg.g<.9) discard; c=vec4(a.rgb*tint,0.); g=vec4(rg.rgb,0.); return; }
 if(foot.w>1.5){ if(abs(texelFetch(roomE,q,0).g*255.-220.)>4.) discard; c=vec4(a.rgb*tint,0.); g=vec4(rg.rgb,0.); return; }
 if(foot.w<.5 && ry>foot.x+1.2) discard;
 vec4 n=texelFetch(sprG,t,0); c=vec4(a.rgb*tint,1.); g=vec4(n.r,n.g,h/zs,1.); }`;
const FS_LIGHT = out => HEAD + (out ? '#define OUT\n' : '') + `
#define NL 12
#define NA 7
uniform float rain,hzn,geser,dalam,kaca,gunung,kabut,tfog; uniform vec4 asap[2]; uniform sampler2D A,Gt,roomE,roomH,viewT,viewE; uniform vec2 cam,view; uniform float time;
uniform vec3 sunDir,sunCol,ambS,ambG,skyT,skyH,fill; uniform vec4 lp[NL]; uniform vec3 lc[NL]; uniform float grp[8];
uniform vec3 actor[NA]; uniform ivec2 size; uniform vec2 org,hsz,hof; uniform float zs,roomW; uniform vec4 pr[2]; uniform float split; uniform vec4 sunPos; uniform float stars,viewLit,qual; uniform vec3 viewTint;
out vec4 o;
vec3 lin(vec3 c){ return pow(c,vec3(2.2)); }
vec2 H2(vec2 p){ return texture(roomH,(p+hof)/hsz).rg*zs; }
float H(vec2 p){ return H2(p).r; }
float hash(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float noise(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y); }
float fbm(vec2 p){ return noise(p)*.55+noise(p*2.1+7.)*.3+noise(p*4.3+3.)*.15; }
// light that still passes the window frame at wall point (x,z)
vec4 rect(float x){ return x<split?pr[0]:pr[1]; }
float pane(vec2 q,float s){ vec4 R=rect(q.x); q=vec2(170.,46.)+(q-R.xz)*vec2(120.,50.)/(R.yw-R.xz); vec2 a=smoothstep(vec2(170.-s,46.-s),vec2(170.+s,46.+s),q)*(1.-smoothstep(vec2(290.-s,96.-s),vec2(290.+s,96.+s),q)); float w=a.x*a.y;
 float b=min(abs(q.x-210.),abs(q.x-250.)); w*=smoothstep(1.1-s*.3,1.9+s,b)*.9+.1; w*=smoothstep(.6,1.4+s,abs(q.y-81.))*.9+.1;
 float c=mix(26.,8.,smoothstep(.0,1.,abs(q.y-61.)/34.)); float e=min(q.x-170.,290.-q.x); float top=abs(q.y-61.)/36.; w*=smoothstep(10.+18.*top*top-2.-s,12.+18.*top*top+s,e+6.); return w; }
#ifdef OUT
float march(vec3 P,vec3 d,float len,int n,float j,float capn){ float r=1.; for(int i=0;i<n;i++){ float k0=(float(i)+j)/float(n),t=len*k0*mix(.45,1.,k0); vec3 q=P+d*t; if(q.y<-18.) break; vec2 h=H2(q.xy); float k=smoothstep(.0,4.,h.x-q.z); if(h.y>1.) k*=smoothstep(-1.,3.,q.z-h.y); r=min(r,1.-k*(1.-smoothstep(.72,1.,t/len))); } return r; }
#else
float march(vec3 P,vec3 d,float len,int n,float j,float capn){ float r=1.; for(int i=0;i<n;i++){ float t=len*(float(i)+j)/float(n); vec3 q=P+d*t; if(q.y<8.) break; float h=H(q.xy); if(q.y<57.) h=min(h,capn); r=min(r,1.-smoothstep(.0,3.,h-q.z)*.92); } return r; }
#endif
` + POOL + `
float actorShadow(vec3 P,vec3 d,float self){ float r=1.; for(int i=0;i<NA;i++){ vec3 a=actor[i]; if(a.z<1.) continue; vec2 e=a.xy-P.xy; if(self>.5&&dot(e,e)<300.) continue; float t=max(0.,dot(e,d.xy)/dot(d.xy,d.xy)); vec3 q=P+d*t; float w=a.z>40.?8.5:6.; float k=smoothstep(w,w-2.5,length(q.xy-a.xy))*smoothstep(a.z+3.,a.z-3.,q.z)*step(.5,t); r=min(r,1.-.85*k); } return r; }
float drops(vec2 p,float w,float len,float sp,float sd){ p.x+=p.y*.14; float i=floor(p.x/w); float h=hash(vec2(i,sd)); float y=fract((p.y/(90.+60.*h))-time*sp*(.8+.4*h)+h*7.); return step(.72,hash(vec2(i*1.7,sd+floor(time*2.+h*9.))))*smoothstep(0.,len,y)*step(y,len)*step(abs(fract(p.x/w)-.5),.5/w+.02); }
vec3 outside(vec2 q){ // q: fine px inside glass, 0..240 x 0..104 (y down)
 float y=q.y/104.; vec3 c=mix(skyT,skyH,smoothstep(.0,.78,y)); vec2 sp=(q-sunPos.xy); float d=length(sp);
 c+=skyH*exp(-d/38.)*sunPos.w*1.1; c=mix(c,vec3(1.7,1.45,1.05)*max(sunPos.w,.25)*1.6+vec3(0.,0.,.1),smoothstep(sunPos.z+.6,sunPos.z-.6,d));
 if(stars>.01){ vec2 g=floor(q/5.); float h=hash(g+3.); vec2 o=vec2(hash(g+9.),hash(g+17.))*4.; float s=step(.86,h)*step(length(floor(q-g*5.-o)),.5); c+=vec3(.9,.95,1.2)*s*stars*(.55+.45*sin(time*2.+h*90.))*smoothstep(.8,.3,y); }
 float cl=fbm(vec2(q.x*.022+time*.006,q.y*.07)); float cb=smoothstep(.50,.62,cl)*smoothstep(.95,.25,y); float ed=smoothstep(.50,.56,fbm(vec2(q.x*.022+time*.006+.03,q.y*.07+.10))); c=mix(c,mix(skyH*1.25+.06,skyT*.8+.1,ed*.75),cb*.8);
 ivec2 v=ivec2(q.x+26.,q.y+8.); vec4 t=texelFetch(viewT,clamp(v,ivec2(0),ivec2(299,127)),0); float e=texelFetch(viewE,clamp(v,ivec2(0),ivec2(299,127)),0).r;
 if(t.a>.5){ vec3 b=lin(t.rgb)*viewTint; float haze=smoothstep(1.,.3,y)*.35; b=mix(b,skyH*.8,haze); b=mix(b,vec3(2.2,1.25,.42),e*viewLit); c=b; }
 if(rain>.01) c+=(skyH*.55+.03)*rain*(drops(q,5.,.16,1.5,3.)+.6*drops(q+31.,3.,.10,1.9,8.)); return c; }
#ifdef OUT
// under water: light nets on everything, shafts from above, the far side fading into blue
float jala(vec2 p){ float a=abs(noise(p+vec2(time*.22,-time*.13))-.5),b=abs(noise(p*1.37+vec2(-time*.17,time*.20)+9.)-.5); return smoothstep(.085,.0,a)*.55+smoothstep(.07,.0,b)*.45; }
vec3 bawah(vec3 c,vec3 P,vec2 q,vec3 N,float ak){ float hari=clamp(dot(ambS+sunCol*.4,vec3(.55)),.12,1.1); float jauh=ak>.5?0.:smoothstep(150.,-120.,P.y); vec2 w=ak>.5?vec2(P.x,P.y-P.z*1.4):P.y>58.?P.xy*vec2(1.,1.7):vec2(P.x,P.z*1.1);
 float j=jala(floor(w)*.052)*(.35+.65*max(N.z,.25))*(1.-.45*jauh); c*=vec3(.74,.98,1.05); c+=c*j*1.15*hari+vec3(.05,.13,.13)*j*hari*.6;
 float s=q.x+q.y*.42-cam.x*.12,a=noise(vec2(s*.016+time*.05,3.)),b=noise(vec2(s*.041-time*.07,8.)); float sb=smoothstep(.56,.86,a*.6+b*.4)*smoothstep(430.,0.,q.y-cam.y); c+=vec3(.16,.42,.46)*sb*hari*.55;
 vec3 air=mix(vec3(.010,.085,.180),vec3(.045,.330,.430),clamp(1.-q.y/620.,0.,1.))*(.35+.75*hari); c=mix(c,air,.10+.44*jauh); float n=step(.9965,hash(floor((q+vec2(time*3.,-time*5.))/3.)));
 return c+vec3(.10,.22,.22)*n*hari; }
// where the sun or moon stands, in canvas px: it stays in view along the whole beach
float sunX(){ return gunung>.5?view.x*sunPos.x+cam.x*.985:hzn>200.?view.x*(sunPos.x+(stars>.3?0.:.36))+cam.x*.97:view.x*sunPos.x+cam.x*.82; }
// volcano smoke: p in screen px, asap = vent (screen px), size of one unit of height, strength
vec3 asapi(vec3 c,vec2 p){ for(int i=0;i<2;i++){ vec4 A_=asap[i]; if(A_.w<.01) continue; vec2 d=floor((p-A_.xy)/2.)*2./A_.z; float y=-d.y; if(y<-.06||y>3.4||abs(d.x)>4.) continue;
  float dr=.34*y+.20*y*y+.07*sin(time*.23+y*2.1),w=.13+.30*y+.05*y*y; vec2 u=vec2((d.x-dr)*2.1/(.45+.5*y),y*1.9-time*.15); float n=fbm(u+float(i)*9.),n2=fbm(u+vec2(.16*sign(sunPos.x-.5),.18)+float(i)*9.);
  float a=smoothstep(1.,.15,abs(d.x-dr)/w+(n-.5)*1.5)*smoothstep(-.06,.05,y)*smoothstep(3.4,.9,y); vec3 hi=skyH*.62+sunCol*.50+ambS*.25,lo=ambS*.75+skyH*.16+skyT*.1; c=mix(c,mix(lo,hi,smoothstep(-.10,.12,n-n2)),clamp(a*A_.w,0.,1.)); } return c; }
// the mountains themselves: lit from where the sun really is, hazier by layer, drowned in moving mist below the fog line
vec3 kabutC(float pu){ return mix(skyH*.42+ambS*.55+skyT*.10,skyH*.70+sunCol*.40+ambS*.18,smoothstep(.34,.64,pu)); }
vec3 panorama(vec3 al,vec3 N,float fm,float lay,vec2 p){ float hi=smoothstep(.40,.80,sunDir.z); vec3 sd=stars>.3?normalize(vec3(.45,.55,.7)):normalize(vec3(clamp((sunPos.x-.5)*2.4,-1.,1.),mix(.34,.62,hi),mix(.30,1.,hi)));
 float nl=max(0.,dot(N,sd)); vec3 c=al*(mix(ambG,ambS,N.z*.5+.5)*1.02+sunCol*nl*1.25); vec3 air=mix(skyH,skyT,.25)*.84+ambS*.05; float lh=clamp(.05+.66*lay,0.,.8)*(1.-.35*step(.3,stars)); c=mix(c,air,lh);
 vec2 k=floor(p/2.)*2.+vec2(cam.x*.16,0.); float t1=fbm(vec2(k.x*.0062+tfog*.9+lay*5.,k.y*.020-tfog*.35)),t2=fbm(vec2(k.x*.016-tfog*1.3,k.y*.047+3.)),pu=t1*.6+t2*.4; float d=fm*kabut*1.75+(pu-.47)*1.5*smoothstep(0.,.22,fm)*min(1.,kabut*1.6); c=mix(c,kabutC(pu),smoothstep(.14,.66,d)*.94);
 return mix(c,air,rain*.55); }
// open sky: q in canvas px, drifting a little slower than the street as the camera pans
vec3 sky(vec2 q){ vec2 p=vec2(q.x-cam.x*.82,q.y); float k0=hzn/150.,y=clamp(q.y/hzn,0.,1.); vec3 c=mix(skyT,skyH,smoothstep(.0,1.,hzn>200.?pow(y,1.5):y)); vec2 S=vec2(sunX()-cam.x*.82,stars>.3?sunPos.y:sunPos.y*k0),sp=p-S; float d=length(sp);
 c+=skyH*exp(-length(sp*vec2(.5,1.))/150.)*sunPos.w; if(hzn>200.&&stars<.3&&sunPos.w>.2){ float on=smoothstep(.3,.1,stars)*smoothstep(.2,.5,sunPos.w); sp.y-=15.*on; d=length(sp); c*=mix(vec3(1.),vec3(.98,.44,.20),on*clamp(.95*exp(-abs(sp.y)/85.)*exp(-abs(sp.x)/700.)+.25*exp(-d/60.),0.,1.)); c+=vec3(.55,.15,.02)*exp(-d/46.)*on; c=mix(c,mix(vec3(3.2,1.05,.10),vec3(2.4,.34,.05),clamp(sp.y/50.+.6,0.,1.)),smoothstep(32.,30.6,d)*on); } if(stars>.3) c=mix(c,vec3(1.5,1.5,1.35),smoothstep(sunPos.z+.6,sunPos.z-.6,d)*smoothstep(sunPos.z-2.,sunPos.z,length(sp-vec2(5.,-3.)))*stars);
 if(stars>.01){ vec2 g=floor(p/6.); float h=hash(g+3.); vec2 o=vec2(hash(g+9.),hash(g+17.))*5.; float s=step(.88,h)*step(length(floor(p-g*6.-o)),.5); c+=vec3(.9,.95,1.2)*s*stars*(.55+.45*sin(time*2.+h*90.))*smoothstep(1.,.3,y); }
 if(gunung>.5&&stars>.02){ vec2 g=floor(p/4.); float h=hash(g+41.); vec2 o=vec2(hash(g+5.),hash(g+27.))*3.; float b=p.x*.42+p.y-hzn*.62,ml=exp(-b*b/(2.*58.*58.)); float dz=fbm(p*.013+3.),dk=smoothstep(.45,.66,fbm(vec2(b*.03,p.x*.008)+11.)); float s=step(.93-.10*ml,h)*step(length(floor(p-g*4.-o)),.5); c+=mix(vec3(.75,.85,1.25),vec3(1.2,.95,.75),step(.5,hash(g+77.)))*s*stars*(.28+.5*hash(g+13.))*(.7+.3*sin(time*1.4+h*200.))*smoothstep(1.,.5,y); c+=stars*ml*smoothstep(.35,.75,dz)*(1.-.75*dk)*vec3(.080,.075,.125)*smoothstep(1.05,.5,y); }
 vec2 k=floor(p/2.)*2.; for(int i=0;i<2;i++){ float o=float(i); vec2 w=vec2(k.x*(.0065+o*.004)+time*(.008+.006*o)+o*9.,k.y*(.030+o*.012)); float n=fbm(w),n2=fbm(w+vec2(-.10,.22)); float a=smoothstep(.50,.66,n)*smoothstep(1.15,.35,y)*(1.-.75*gunung*stars); vec3 hi=skyH*1.15+vec3(.10)*(1.-stars),lo=mix(skyT,skyH,.55)*.85; c=mix(c,mix(lo,hi,smoothstep(-.05,.10,n-n2)),a*(.85-.35*o)); }
 return c; }
// the sea: d is the distance to the resting waterline (+ on land), all motion comes from time
vec3 sea(vec2 q,vec3 P,vec3 al,float e,vec3 L,float sunlit){ float d=e*2.-1.; d=d<0.?-130.*d*d:26.*d*d; float px=floor(P.x*2.)/2.,py=floor(P.y*2.)/2.; float nl=.5+.27*sin(px*.011+.6)+.20*sin(px*.027+1.7),n2=noise(vec2(px*.07,time*.10));
 float ph=time*.62+nl*6.3; float line=6.5*sin(ph)-1.+3.2*(n2-.5)+1.4*(noise(vec2(px*.25,floor(time*3.)*.2))-.5); float u=line-d; // u>0 is under water
 float wet=smoothstep(-9.,-1.,line+3.-d-3.*step(cos(ph),0.)); vec3 dry=al*L; vec3 R=mix(skyH,skyT,.35);
 if(u<0.){ vec3 c=mix(dry,dry*vec3(.60,.58,.60)+R*.07,wet); float lace=smoothstep(.62,.70,noise(vec2(px*.22,(d-line)*.5+nl*9.)))*smoothstep(-9.,-1.,u)*step(cos(ph),.1); return c+lace*(ambS*.55+sunCol*sunlit*.35); }
 float far=clamp(-P.y/110.,0.,1.); float st=mix(.55,1.5,far);
 float w1=fbm(vec2(px*.030+time*.10,py*.16*st+time*.34)),w2=noise(vec2(px*.10-time*.22,py*.62*st+time*.75)); float w=w1*.65+w2*.35;
 vec3 deep=mix(vec3(.018,.100,.190),vec3(.014,.060,.150),far),mid=vec3(.045,.300,.360),sh=vec3(.26,.62,.55); float k=smoothstep(8.,46.,u+6.*(nl-.5)),k2=smoothstep(34.,120.,u+16.*(w1-.5)); vec3 wc=mix(mix(sh,mid,k),deep,k2);
 wc=mix(al*vec3(.66,.72,.66),wc,smoothstep(0.,13.,u)*.92); wc*=.80+.45*w; vec3 Lw=ambS*1.05+ambG*.2+sunCol*(.34+.30*sunlit); vec3 c=wc*Lw;
 // mirrored sky, stronger on the back of each ripple and toward the horizon
 float rp=smoothstep(.50,.60,w2*.55+w1*.45); c=mix(c,R*(.62+.25*far),(.10+.20*rp+.30*far*far)*smoothstep(2.,16.,u));
 c+=wc*.5*Lw*smoothstep(.60,.66,w)*(1.-far*.5);
 // rolling breakers
 float fo=0.; for(int i=0;i<3;i++){ float o=float(i); float t=fract(time*.045+o/3.+nl*.35); float at=mix(92.,2.,t); float b=u-at+5.*(noise(vec2(px*.03+o*7.,time*.12))-.5); float a=smoothstep(.18,.55,t)*smoothstep(1.,.90,t); float th=mix(.7,3.6,t); float br=smoothstep(.36,.60,noise(vec2(px*.055+o*13.,time*.20+o))); fo=max(fo,a*br*smoothstep(th,th*.4,abs(b))); fo=max(fo,a*br*.55*smoothstep(.55,.72,noise(vec2(px*.20,b*.55+o*5.)))*smoothstep(0.,2.,b)*smoothstep(13.*t,2.,b)); c*=1.-.28*a*br*smoothstep(-6.,-1.,b)*smoothstep(0.5,-1.,b); }
 // edge of the swash
 float ed=smoothstep(2.6+1.6*nl,.4,u); float net=smoothstep(.50,.60,noise(vec2(px*.20+nl*4.,u*.42-time*.25)))*smoothstep(16.,2.,u)*.75; fo=max(fo,max(ed,net));
 c=mix(c,(ambS*1.25+sunCol*(.50+.35*sunlit))*vec3(.92,.97,1.),clamp(fo,0.,1.)*.92);
 // glitter below the sun or the moon
 float dx=abs(q.x-sunX()); float col=exp(-dx*dx/(2.*pow(mix(120.,34.,far*far),2.))); float sp=step(.80-.22*col*far-.10*col,noise(vec2(q.x*.30+time*.7,floor(q.y*.5)*1.7+floor(time*5.)*.31)))*smoothstep(4.,20.,u);
 vec3 gc=stars>.3?vec3(.75,.85,1.2)*1.1:mix(sunCol*.55,vec3(2.5,1.25,.50),smoothstep(.2,.6,sunPos.w)); c+=gc*sp*(col*(.30+.9*max(sunPos.w*1.2,stars*.5))+.05);
 if(rain>.01){ vec2 s=vec2(13.,8.),uu=P.xy/s,cc=floor(uu); float h=hash(cc),t=fract(time*(.9+h*.5)+h*9.); vec2 kk=(fract(uu)-.5)*s; c+=(skyH*.20+.02)*rain*smoothstep(.8,.15,abs(length(kk*vec2(1.,1.8))-t*3.6))*(1.-t); c=mix(c,R*.5,.25*rain); }
 return mix(c,skyH*.80+skyT*.10,smoothstep(.86,1.,far)*.45); }
#endif
void main(){ ivec2 f=ivec2(gl_FragCoord.xy); vec4 a=texelFetch(A,f,0), g=texelFetch(Gt,f,0); vec2 q=vec2(gl_FragCoord.x+cam.x, view.y-gl_FragCoord.y+cam.y); ivec2 iq=ivec2(q);
 bool inb=iq.x>=0&&iq.y>=0&&iq.x<size.x&&iq.y<size.y; float isA=g.a; bool kol=inb&&isA<.5&&kolam(iq); vec3 E=inb?texelFetch(roomE,kol?riak(iq):iq,0).rgb:vec3(0.); int gr=isA>.5?0:int(E.g*255./20.+.5); /* whoever stands in front of the sky is not sky */
 vec3 al=lin(a.rgb); float nx=(g.r*2.-1.), nz=(g.g*2.-1.); vec3 N=vec3(nx,sqrt(max(.02,1.-nx*nx-nz*nz)),nz); float z=g.b*zs;
 vec3 P=vec3((q.x-org.x)/2.,(q.y-org.y)/2.+z,z); float bay=float((iq.x&1)*2+((iq.x+iq.y)&1))/4.;
#ifdef OUT
 vec2 sp_=vec2(gl_FragCoord.x,view.y-gl_FragCoord.y); if(gunung>.5&&isA>.1&&isA<.45){ vec3 v=panorama(al,N,g.b,(isA-.2)*5.,sp_); v=asapi(v,sp_); if(rain>.01) v+=(skyH*.20+ambS*.10+.012)*rain*(.9*drops(sp_,5.,.18,1.7,1.)+.55*drops(sp_+57.,3.,.11,2.2,5.)); o=vec4(v,1.); return; }
#endif
 vec3 L=mix(ambG,ambS,N.z*.5+.5)*(.9+.1*N.y); vec3 P0=P+N*2.2; float sunlit=0.;
#ifdef OUT
 float far=gr==9?1.:0.; // trees and hills behind the houses skip the shadow march
 { float nl=max(0.,dot(N,sunDir)); nl=isA>.5?nl*.75+.25:nl; float m=far>.5?.85:march(P0,sunDir,min(190.,(200.-P.z)/sunDir.z),qual>.5?46:22,.5+bay*.35,0.)*actorShadow(P,sunDir,isA); sunlit=nl*m; L+=sunCol*sunlit; L*=mix(1.,.72,far*(1.-smoothstep(40.,150.,P.z))); }
#else
 L*=mix(1.,.80,smoothstep(60.,0.,min(P.x,roomW-P.x))*.6);
 // soft skylight from the window
 vec4 R0=rect(P.x); vec3 w=vec3((R0.x+R0.y)*.5,2.,(R0.z+R0.w)*.5)-P; float dw=length(w); L+=fill*max(0.,dot(N,w/dw)*.7+.3)/(1.+dw*dw/5200.);
 if(P.y>4.){ float t=P.y/-sunDir.y; vec3 Q=P+sunDir*t; float s=.5+P.y*.010; float pn=pane(Q.xz,s); if(pn>.01){ float nl=max(0.,dot(N,sunDir)); nl=isA>.5?nl*.8+.2:nl; sunlit=pn*nl*march(P0,sunDir,min(t,120.),qual>.5?16:9,.4+bay*.5,34.)*actorShadow(P,sunDir,isA); sunlit*=mix(.42,1.,smoothstep(44.,70.,P.y)); L+=sunCol*sunlit; } }
#endif
 if(isA>.5) L+=vec3(.30,.21,.19)*grp[1]*(.55+.45*N.y)*(.7+.3*N.z);
 for(int i=0;i<NL;i++){ float I=dot(lc[i],vec3(1.)); if(I<.01) continue; vec3 v=lp[i].xyz-P; float d=length(v); float R=lp[i].w; if(d>R) continue; vec3 u=v/d; float att=1.-d/R; att=att*att*(1.+10./(6.+d*.25)); float nl=max(0.,dot(N,u)*.72+.28); float sh=1.; if(i<4){ 
#ifdef OUT
 sh=1.;
#else
 sh=d>18.?march(P0,u,d-15.,qual>.5?9:5,.4+bay*.5,200.):1.;
#endif
 sh=mix(.22,1.,sh)*mix(.4,1.,actorShadow(P,u,isA)); } L+=lc[i]*att*nl*sh; }
 // contact shadow beneath actors
 if(isA<.5) for(int i=0;i<NA;i++){ vec3 c=actor[i]; if(c.z<1.) continue; float r=c.z>40.?10.:8.; vec2 d=(P.xy-c.xy)*vec2(1.,1.7); L*=1.-.50*smoothstep(r,r*.3,length(d))*step(P.z,max(16.,c.z-38.))*step(.5,N.z); }
#ifdef OUT
 if(gr==10) { vec3 v=inb?sky(q):skyT; if(gunung>.5) v=asapi(v,sp_); if(gunung>.5&&rain>.01) v+=(skyH*.20+ambS*.10+.012)*rain*.9*drops(sp_,5.,.18,1.7,1.); o=vec4(v,1.); return; }
 al=mix(al,vec3(dot(al,vec3(.33))),far*.08);
#endif
 vec3 col=al*L;
#ifdef OUT
 bool wat=isA<.5&&gr==6; if(dalam>.5){ o=vec4(inb?bawah(col,P,q,N,isA):vec3(.006,.03,.05),1.); return; } if(wat) col=sea(q,P+vec3(geser,0.,0.),al,E.b,L,sunlit);
#else
 bool wat=false;
#endif
 if(isA<.5){ if(gr==10){ vec4 R1=rect(P.x); col=outside(floor(q-vec2(R1.x*2.+org.x,org.y+3.-R1.w*2.))); float rf=smoothstep(3.,0.,abs(mod(q.x+q.y*.7,92.)-30.))*.05+smoothstep(7.,0.,abs(mod(q.x+q.y*.7,92.)-44.))*.045; col+=rf*(ambS+.15); }
  else if(gr==11){ col=al*(L*.55+ambS*.5+.05)+sunCol*.02; if(kaca>.5){ col=al*(ambS*1.15+sunCol*.22+.02)*clamp(dot(skyH,vec3(.55)),.34,1.); float ky=clamp((q.y-org.y+190.)/190.,0.,1.); vec2 k=vec2(q.x*mix(.10,.030,ky),q.y*mix(.62,.2,ky)); float n=noise(k+vec2(time*.30,-time*.55)),m=noise(k*1.9+vec2(-time*.5,time*.8)); col*=.78+.44*n; col=mix(col,skyH*.7+skyT*.2,.10+.26*smoothstep(.52,.66,n*.6+m*.4)); col+=(sunCol*.9+skyH*.25+stars*vec3(.10,.12,.2))*smoothstep(.72,.9,m)*(.12+.5*n); } }
  else if(gr>0&&gr<8&&!wat){ float on=grp[gr]; float fl=gr==5?.86+.14*noise(vec2(time*7.,1.)):1.; if(gr==1) fl=.72+.28*sin(time*1.6+floor((q.x-40.)/16.8)*2.1); col=mix(al*L*(1.-.35*E.r),al*(1.2+al*2.2)*fl*(gr==4?1.1:1.9),E.r*on); if(gr==4) col*=mix(.07,1.,min(1.,on*2.)); } }
#ifdef OUT
 if(kol){ vec2 w=P.xy; float n=noise(vec2(w.x*.10+time*.35,w.y*.34-time*.25)),m=noise(vec2(w.x*.42-time*.8,w.y*1.1+time*.5)); col=mix(col*.86,skyH*.32+skyT*.42+vec3(.0,.02,.03)*L,.20+.20*n); col+=(sunCol*.55+vec3(1.,.72,.38)*grp[3]*.55)*smoothstep(.80,.93,m)*(.35+.65*n); float rr=length((w-vec2(800.,108.))*vec2(1.,1.5)); col+=(skyH*.16+vec3(.20,.15,.09)*grp[3])*smoothstep(.72,1.,sin(rr*.55-time*4.))*smoothstep(74.,24.,rr); }
 float hz=smoothstep(-52.,-59.5,P.y); if(!wat) col=mix(col,skyH*.8+skyT*.15,hz*.55*(1.-step(.5,isA))+.045*far);
 if(gunung>.5&&kabut>.01){ float dp=smoothstep(260.,-30.,P.y); vec2 k=floor(vec2(P.x,P.y*1.1-P.z*.8)*2.)/2.; float n=fbm(vec2(k.x*.0085+tfog*1.9,k.y*.021-tfog*.6)),m=fbm(vec2(k.x*.022-tfog*2.4,k.y*.05+5.)),pu=n*.62+m*.38; float f=kabut*(.06+.62*dp)*smoothstep(.30,.68,pu+.10*dp)*(isA>.5?.55:1.); col=mix(col,kabutC(pu),clamp(f,0.,.82)); }
 if(rain>.01){ if(isA<.5&&N.z>.55&&P.z<4.&&P.y>58.&&!wat){ float road=step(150.,P.y); col*=1.-.26*rain; vec2 m=vec2(P.x*.05,P.y*.02); float pud=smoothstep(.50,.66,fbm(P.xy*vec2(.016,.034)+3.)); col=mix(col,skyH*.55+L*.05,rain*(.06+.05*road+.30*pud)*(.8+.2*noise(vec2(P.x*.5,P.y*.2+time*2.))));
   for(int i=0;i<2;i++){ vec2 s=vec2(15.,11.)*(1.+.4*float(i)),u=(P.xy+float(i)*7.)/s,c=floor(u); float h=hash(c+float(i)*5.),t=fract(time*(.9+h*.5)+h*9.); vec2 k=(fract(u)-.5-.25*(vec2(h,hash(c+2.))-.5))*s; float r=length(k*vec2(1.,1.6)); col+=(skyH*.22+.02+L*.04)*rain*smoothstep(.75,.15,abs(r-t*4.6))*(1.-t)*step(.25,h); } }
  vec2 w=vec2(gl_FragCoord.x,view.y-gl_FragCoord.y); col+=(skyH*.20+ambS*.10+.012)*rain*(.9*drops(w,5.,.18,1.7,1.)+.55*drops(w+57.,3.,.11,2.2,5.)); }
#else
 // light shafts with drifting dust
 float sb=max(sunCol.r,sunCol.b); if(sb>.05){ float ac=0.; int n=qual>.5?9:5; for(int i=0;i<n;i++){ float s=(float(i)+.35+bay*.6)*66./float(n); vec3 p=P+vec3(0.,s,s); if(p.z>100.||p.y<3.) continue; float t=p.y/-sunDir.y; vec3 Q=p+sunDir*t; ac+=pane(Q.xz,1.2+p.y*.02)*exp(-p.y*.011); } ac/=float(n); col+=sunCol*ac*.060*(.75+.5*fbm(P.xy*.03+time*.05)); }
#endif
 if(!inb) col=vec3(.006,.003,.012); o=vec4(col,1.); }`;
const FS_PART = HEAD + `uniform vec4 col; uniform float kind; in vec2 l; out vec4 o;
void main(){ vec2 p=floor(l*16.)-7.5; float a; if(kind<.5) a=smoothstep(8.,0.,length(p)); else if(kind<1.5){ vec2 h=vec2(abs(p.x)-3.,p.y+2.); a=(length(h)<4.2||(abs(p.x)+p.y<5.5&&p.y>-2.))?1.:0.; } else a=1.; if(a<.01) discard; o=vec4(col.rgb*a*col.a,a*col.a*(kind>.5?1.:0.)); }`;
const FS_BLUR = HEAD + `uniform sampler2D t; uniform vec2 d; uniform float thr; in vec2 uv; out vec4 o; void main(){ vec3 s=vec3(0.); float w=0.; for(int i=-6;i<=6;i++){ float k=exp(-float(i*i)/14.); vec3 c=texture(t,uv+d*float(i)).rgb; if(thr>0.){ float m=max(c.r,max(c.g,c.b)); c*=smoothstep(thr,thr*2.2,m); } s+=min(c,vec3(6.))*k; w+=k; } o=vec4(s/w,1.); }`;
const FS_GRADE = HEAD + `uniform sampler2D t,b1,b2; uniform vec2 view; uniform vec3 lift; uniform float fade; in vec2 uv; out vec4 o;
vec3 aces(vec3 x){ return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.); }
void main(){ vec3 c=texelFetch(t,ivec2(gl_FragCoord.xy),0).rgb; c+=texture(b1,uv).rgb*.34+texture(b2,uv).rgb*.30; c=aces(c*.98); c=pow(c,vec3(1./2.2)); float l=dot(c,vec3(.3,.59,.11)); c=mix(vec3(l),c,1.04); c=mix(c+lift*(1.-l)*.10,c,.2);
 vec2 v=uv-.5; c*=1.-dot(v,v)*.42; float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))); o=vec4((c+(n-.5)/255.)*fade,1.); }`;
const FS_UP = HEAD + `uniform sampler2D t; uniform vec2 view,outp; out vec4 o; void main(){ float s=outp.x/view.x; vec2 p=gl_FragCoord.xy/s, f=fract(p); vec2 q=floor(p)+clamp(f*s,0.,.5)+clamp((f-1.)*s+.5,0.,.5); o=vec4(texture(t,q/vec2(textureSize(t,0))).rgb,1.); }`;

class Renderer {
  constructor(cv) {
    this.cv = cv; const gl = this.gl = cv.getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'high-performance' });
    if (!gl) throw new Error('webgl2');
    this.hdr = !!(gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float'));
    gl.getExtension('OES_texture_float_linear');
    const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3, -1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    this.P = {}; for (const [n, v, f] of [['room', VS, FS_ROOM], ['spr', VS_SPR, FS_SPR], ['light', VS, FS_LIGHT(false)], ['lightO', VS, FS_LIGHT(true)], ['part', VS_SPR, FS_PART], ['blur', VS, FS_BLUR], ['grade', VS, FS_GRADE], ['up', VS, FS_UP]]) this.P[n] = this.prog(v, f);
    this.tex = {}; this.qual = 1; this.zoom = 1; this.fade = 1;
  }
  prog(v, f) {
    const gl = this.gl, p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); gl.attachShader(p, o); }
    gl.bindAttribLocation(p, 0, 'p'); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    const u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i).name.replace('[0]', ''); u[a] = gl.getUniformLocation(p, a); } return { p, u };
  }
  drop(name) { if (this.tex[name]) { this.gl.deleteTexture(this.tex[name]); delete this.tex[name]; } }
  load(name, img) {
    const gl = this.gl, t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, img); const f = name.endsWith('_h') ? gl.LINEAR : gl.NEAREST;
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); this.tex[name] = t;
  }
  setMap(m) { this.map = m; OX = m.OX; OY = m.OY; ROOM_W = m.cw; ROOM_H = m.ch; }
  target(w, h, hdr, n = 1, lin = false) {
    const gl = this.gl, fb = gl.createFramebuffer(), tx = []; gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
    for (let i = 0; i < n; i++) { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); hdr && this.hdr ? gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA16F, w, h, 0, gl.RGBA, gl.HALF_FLOAT, null) : gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); const f = lin ? gl.LINEAR : gl.NEAREST; gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0 + i, gl.TEXTURE_2D, t, 0); tx.push(t); }
    gl.drawBuffers(tx.map((_, i) => gl.COLOR_ATTACHMENT0 + i)); return { fb, tx, w, h };
  }
  free(t) { if (t) { t.tx.forEach(x => this.gl.deleteTexture(x)); this.gl.deleteFramebuffer(t.fb); } }
  resize(W, H) {
    const s = Math.max(1, W / VIEW_W, H / VIEW_H) * this.zoom; const vw = Math.ceil(W / s), vh = Math.ceil(H / s); this.scale = s;
    if (this.cv.width === W && this.cv.height === H && this.vw === vw && this.vh === vh) return;
    this.cv.width = W; this.cv.height = H; this.vw = vw; this.vh = vh; [this.G, this.Lt, this.b1, this.b1b, this.b2, this.b2b, this.F].forEach(t => this.free(t));
    const q = n => [Math.max(8, vw >> n), Math.max(8, vh >> n)]; this.G = this.target(vw, vh, false, 2); this.Lt = this.target(vw, vh, true, 1, true); this.b1 = this.target(...q(1), true, 1, true); this.b1b = this.target(...q(1), true, 1, true); this.b2 = this.target(...q(3), true, 1, true); this.b2b = this.target(...q(3), true, 1, true); this.F = this.target(vw, vh, false, 1, true);
  }
  use(n) { this.gl.useProgram(this.P[n].p); return this.P[n].u; }
  bind(u, i, t) { const gl = this.gl; gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, t); gl.uniform1i(u, i); }
  to(t) { const gl = this.gl; gl.bindFramebuffer(gl.FRAMEBUFFER, t ? t.fb : null); gl.viewport(0, 0, t ? t.w : this.cv.width, t ? t.h : this.cv.height); }
  frame(S) {
    const M = this.map, rt = k => T[M.tex + k], gl = this.gl, T = this.tex, vw = this.vw, vh = this.vh, cx = S.cam[0], cy = S.cam[1]; let u; gl.disable(gl.BLEND);
    this.to(this.G); u = this.use('room'); this.bind(u.room, 0, rt('')); this.bind(u.roomG, 1, rt('_g')); this.bind(u.roomE, 2, rt('_e')); gl.uniform1f(u.time, S.time % 1000); gl.uniform2i(u.size, ROOM_W, ROOM_H); gl.uniform2f(u.cam, cx, cy); gl.uniform2f(u.view, vw, vh); gl.drawArrays(gl.TRIANGLES, 0, 3);
    u = this.use('spr'); gl.uniform2f(u.cam, cx, cy); gl.uniform2f(u.view, vw, vh); this.bind(u.roomG, 2, rt('_g')); this.bind(u.roomE, 3, rt('_e')); gl.uniform1f(u.oy, OY * 2); gl.uniform1f(u.zs, M.zs);
    for (const s of S.sprites) { if (!T[s.sheet]) continue; if (s.mode >= 4) { this.bind(u.spr, 0, T[s.sheet]); this.bind(u.sprG, 1, T[s.sheet + '_g']); gl.uniform4f(u.dst, s.x, s.y - cy, s.w, s.h); gl.uniform4f(u.src, s.sx, s.sy, s.w, s.h); gl.uniform4f(u.foot, 0, 0, 0, s.mode); gl.uniform3fv(u.tint, [1, 1, 1]); gl.drawArrays(gl.TRIANGLE_STRIP, 3, 4); continue; } this.bind(u.spr, 0, T[s.sheet]); this.bind(u.sprG, 1, T[s.sheet + '_g']); const x = Math.round((s.x + OX) * K - s.w / 2) - cx, y = Math.round((s.y - (s.lift || 0) + OY) * K - s.foot) - cy; gl.uniform4f(u.dst, x, y, s.w, s.h); gl.uniform4f(u.src, s.sx, s.sy, s.w, s.h); gl.uniform4f(u.foot, s.plane ?? s.y, s.foot, s.lift || 0, s.mode || 0); gl.uniform3fv(u.tint, s.tint || [1, 1, 1]); gl.drawArrays(gl.TRIANGLE_STRIP, 3, 4); }
    this.to(this.Lt); u = this.use(M.out ? 'lightO' : 'light'); [['A', this.G.tx[0]], ['Gt', this.G.tx[1]], ['roomE', rt('_e')], ['roomH', rt('_h')], ['viewT', T.view], ['viewE', T.view_e]].forEach(([n, t], i) => this.bind(u[n], i, t));
    gl.uniform2f(u.cam, cx, cy); gl.uniform2f(u.view, vw, vh); gl.uniform1f(u.time, S.time % 1000); gl.uniform2i(u.size, ROOM_W, ROOM_H); gl.uniform2f(u.org, OX * 2, OY * 2); gl.uniform2fv(u.hsz, M.hsz); gl.uniform2fv(u.hof, M.hof); gl.uniform1f(u.zs, M.zs); gl.uniform1f(u.roomW, M.W); gl.uniform4fv(u.pr, M.win); gl.uniform1f(u.split, M.split); const E = S.env; for (const k of ['sunDir', 'sunCol', 'ambS', 'ambG', 'skyT', 'skyH', 'fill', 'viewTint']) gl.uniform3fv(u[k], E[k]); gl.uniform4fv(u.sunPos, E.sunPos); gl.uniform1f(u.stars, E.stars); gl.uniform1f(u.viewLit, E.viewLit); gl.uniform1f(u.qual, this.qual); gl.uniform1f(u.rain, this.rain || 0); gl.uniform1f(u.hzn, M.hzn || 150); gl.uniform1f(u.geser, S.geser || 0); gl.uniform1f(u.dalam, M.dalam || 0); gl.uniform1f(u.kaca, M.kaca || 0);
    { const V = S.gunung; gl.uniform1f(u.gunung, V ? 1 : 0); if (V) { gl.uniform1f(u.kabut, V.kabut); gl.uniform1f(u.tfog, V.t); gl.uniform4fv(u.asap, V.asap); } } gl.uniform4fv(u.lp, S.lp); gl.uniform3fv(u.lc, S.lc); gl.uniform1fv(u.grp, S.grp); gl.uniform3fv(u.actor, S.actors); gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); u = this.use('part'); gl.uniform2f(u.view, vw, vh); for (const p of S.parts) { const r = p.s; gl.uniform4f(u.dst, Math.round((p.x + OX) * K - r / 2) - cx, Math.round((p.y + OY) * K - r / 2) - cy, r, r); gl.uniform4fv(u.col, p.c); gl.uniform1f(u.kind, p.k); gl.drawArrays(gl.TRIANGLE_STRIP, 3, 4); } gl.disable(gl.BLEND);
    u = this.use('blur'); const B = (src, dst, dx, dy, th) => { this.to(dst); this.bind(u.t, 0, src.tx[0]); gl.uniform2f(u.d, dx, dy); gl.uniform1f(u.thr, th); gl.drawArrays(gl.TRIANGLES, 0, 3); };
    B(this.Lt, this.b1b, 1 / vw, 0, .85); B(this.b1b, this.b1, 0, 2 / vh, 0); B(this.b1, this.b2b, 6 / vw, 0, 0); B(this.b2b, this.b2, 0, 8 / vh, 0);
    this.to(this.F); u = this.use('grade'); this.bind(u.t, 0, this.Lt.tx[0]); this.bind(u.b1, 1, this.b1.tx[0]); this.bind(u.b2, 2, this.b2.tx[0]); gl.uniform3fv(u.lift, E.lift); gl.uniform1f(u.fade, this.fade); gl.drawArrays(gl.TRIANGLES, 0, 3);
    this.to(null); u = this.use('up'); this.bind(u.t, 0, this.F.tx[0]); gl.uniform2f(u.view, this.cv.width / this.scale, this.cv.height / this.scale); gl.uniform2f(u.outp, this.cv.width, this.cv.height); gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
}
