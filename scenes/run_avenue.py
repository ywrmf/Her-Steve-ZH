"""Birch wood and the avenue across the plaza. Independent canopy, trunks,
footpath and skyline projected around the runners' eye line."""
from .run_land import *
from .run_alps import peaks,sky,alpine_camera
from .run_sunset import grass
from .run_player import paper
from .run_plaza import view_architecture,old_canopy,old_hedge,old_floor,street_trees,street_floor

def block_leaves(p,R,x0,y0,x1,y1,unit=9.,color=1.,side=1):
    n0=int((x1-x0)/unit)+1;n1=int((y1-y0)/unit)+1
    for i in range(n0):
        for j in range(n1):
            q=R.uniform(.64,1.28)
            if R.random()<.16:continue
            a=x0+i*unit+R.normal(0,.7);b=y0+j*unit+R.normal(0,.7)
            bright=.5+.44*math.sin(i*.16+j*.12)+.78*R.random()**3
            bright+=.65*max(0,(i/n0-.6)*2.5*side)
            c=np.float32([10,26,16])*bright*q*color+np.array([1,3,5])
            z=unit*R.uniform(.28,.61)
            p.rectangle(c,a-z,b-z,a+z,b+z)
            if R.random()<.54:p.rectangle(c*1.27,a-z,b-z,a+z,b-.32*z)

def birch(p,R,x,y,w,h,strength):
    v=np.float32([75,99,148])*strength
    p.rectangle(v*.65,x-w*.5,y-h,x+w*.5,y)
    p.rectangle(v*.92,x-w*.38,y-h,x+w*.35,y)
    p.rectangle(v*.84,x+w*.35,y-h,x+w*.5,y)
    p.rectangle(v*.7,x-w*.43,y-6,x+w*.42,y)
    for i in range(round(h/(w*.325))):
        a=y-i*w*.325-R.uniform(2,8)
        for j in range(R.integers(1,3)):
            b=x+R.uniform(-.5,.31)*w;d=min(x+w*.49,b+R.uniform(.095,.3)*w)
            c=R.choice(['050c1e','081325','16213a'])
            p.rectangle(c,b,a-w*.06,d,a)
            p.rectangle(c,b+w*.05,a,d-w*.03,a+w*.041)
    p.rectangle(v*.79,x-w*.5,y-h,x+w*.5,y-h*.92)

@lru_cache(1)
def birch_far():
    p=Plate(108,'55819a');x,y=p.coords();R=rng(498)
    b=swatch(y,0,'436288',114,'649ab6',204,'a2bfd8',291,'657e98',430,'354937')
    p.paint(b+p.noise(42,8)[:,:,None]*1.72)
    p.polygon('384160',113,381,120,310,244,297,279,232,304,218,354,198,
              392,167,455,169,497,215,514,252,707,319,751,411,0,423)
    p.rectangle('273454',293,226,511,354)
    for i in range(29):
        a=R.uniform(242,482);y0=189.+max(0.,366-a)*.4
        h=R.uniform(13,43)
        p.rectangle('2d3650',a,y0-h,a+4,y0+21)
        block_leaves(p,R,a-13,y0-h-11,a+17,y0-h+8,5,1.43)
    for y0 in (279,333,372,402,432):
        for x0 in range(-70,805,33):
            k=R.uniform(.59,1.)
            p.rectangle(vec('32362d')*k,x0,y0,x0+35,y0+42)
            p.rectangle(vec('435632')*k,x0,y0,x0+35,y0+5)
            if R.random()<.27:
                p.rectangle('453932',x0+7,y0-43,x0+15,y0)
                block_leaves(p,R,x0-25,y0-68,x0+36,y0-18,5,1.55)
    return p.texture(2.62,1.4,.07,663,.71)

@lru_cache(1)
def lawn():
    p=Plate((218,165));x,y=p.coords()
    n=p.noise(2,44)*.67+p.noise(6,43)*.49+p.noise(39,241)*.23
    base=swatch(y,414,'182e1e',523,'153a2b',647,'255139',805,'193321')+n[:,:,None]*5.7
    sunlit=rolloff(x+(y-431)*1.21,y,277,525,83,147)*.84+rolloff(x,y,350,431,100,58)*.89
    base+=sunlit[:,:,None]*np.float32([75,80,25])
    base+=rolloff(x,y,122,693,321,178)[:,:,None]*np.float32([13,9,2])
    p.paint(base,fade(y,429,444)+x*0)
    return p

@lru_cache(3)
def woods(depth):
    p=Plate((213,180));R=rng(652+depth)
    if depth==0:
        for x,y,w,h,br in [(166,447,41,204,.72),(624,469,58,267,.71),(706,454,56,280,.68)]:
            birch(p,R,x,y,w,h,br)
        p.rectangle('04090f',-81,-164,179,319)
        block_leaves(p,R,-87,-124,180,319,9,.63)
        p.rectangle('020909',548,-159,902,368)
        block_leaves(p,R,547,-133,900,370,9,.59)
    if depth==1:
        birch(p,R,10,473,80,291,.68)
        birch(p,R,655,361,54,255,.82)
        p.rectangle('030909',-148,-147,105,209)
        block_leaves(p,R,-148,-146,105,208,8,.65)
        p.rectangle('020709',78,-113,323,156)
        p.rectangle('030a0d',265,107,351,205)
        block_leaves(p,R,75,-116,353,112,8,.83)
        block_leaves(p,R,273,109,351,207,9,.65)
        block_leaves(p,R,501,-113,821,130,9,.75)
    if depth==2:
        birch(p,R,222,480,67,323,1.03)
        p.rectangle('9eabaf',246,207,256,474)
        p.rectangle('e6ead7',251,251,257,458)
        birch(p,R,553,495,76,204,1.02)
        p.rectangle('020b0c',474,202,877,373)
        p.rectangle('05100f',523,139,635,271)
        p.rectangle('030a0c',412,270,602,365)
        block_leaves(p,R,417,276,797,377,9,1.)
        block_leaves(p,R,471,206,723,301,9,.95)
        block_leaves(p,R,500,125,631,230,9,.93)
        block_leaves(p,R,661,113,867,239,9,.67)
        block_leaves(p,R,446,249,553,373,9,1.11)
    return p.texture(2.38,.72,.058,120+depth,.58)

def birch_proj(t,k):
    u=t-2344
    return camera(1+u*k,-u*1.26,-u*.14,0,(359,369),.00046*u)

def forest(t,s):
    bg=birch_far().view(birch_proj(t,.003),s)
    u=t-2344
    bg=under(bg,lawn().view(camera(1.,-.7*u,0,.000069*u,(346,401)),s))
    for j,k in enumerate([.010,.0157,.0124]):
        bg=under(bg,woods(j).view(birch_proj(t,k),s))
    if t<2339:
        p=camera(1.04,-7-(t-2331)*.9,-1,0,(350,240))
        z=peaks().view(p,s)
        a=grade(sky().view(p,s),(.62,.76,1.),(-29,-15,3))
        cloud=cv.cvtColor(sky().view(p,s),cv.COLOR_RGB2GRAY)
        light=mask8(fade(cloud.astype('f'),181,216))
        a=over(a,grade(sky().view(p,s),(.87,.88,.87)),light)
        snow=grade(z,(1.71,1.6,1.74),(-125,-139,-199))
        x,y=np.ogrid[1:720:2,1:720:2][::-1]
        f=fade(y,196,134)*fade(x,406,357)+fade(y,156,99)*fade(x,424,491)
        f=np.maximum(f,fade(y,302,153)*fade(x,351,254))
        f=np.maximum(f,fade(y,300,159)*fade(x,492,575))
        f=np.maximum(f,fade(y,110,76))
        f*=1.-rolloff(x,y,425,169,69,67)*.57
        zz=under(a,snow)
        bg=over(bg,zz,size(mask8(f),720*s))
        bg=grade(bg,(.84,.88,.97))
        m=rolloff(x,y,348,652,326,162)
        bg=cv.add(bg,tint(size(mask8(m),720*s),(38,40,10)))
    return bg

@lru_cache(1)
def reeds():
    p=Plate(110);R=rng(566)
    for i in range(44):
        x=R.normal(225,32);h=R.uniform(42,148)
        p.branch('051c12',x,756,7,x+R.uniform(-27,24),756-h,3)
    return p.texture(2.6,1.14,.11,24)
def near_reeds(im,t,s):
    if not 2328<=t<2335:return im
    return under(im,reeds().view(camera(1.+.023*(t-2328),-(t-2328)*5,(t-2328)*12.),s))

@lru_cache(1)
def far_edge():
    p=Plate(160);R=rng(163)
    p.rectangle('68809d',-158,448,877,480)
    p.rectangle('5978a1',-158,455,877,480)
    p.rectangle('456085',-158,465,877,478)
    p.rectangle('324666',-158,475,877,482)
    p.rectangle('8cc277',-158,481,877,525)
    for j in range(-3,9):
        p.line('324064',1.25,j*103+23,450,j*103+24,477)
    for i in range(91):
        a=R.choice([-2,247,505,762])+R.uniform(-54,52)
        grass(p,R,a,R.uniform(484,495),R.uniform(7,27),'234538','305840')
    for j in range(11):
        a=R.uniform(-7,51)
        grass(p,R,a,R.uniform(476,483),R.uniform(17,35),'11212a','1f373c')
    return p.texture(1.62,.48,.032,126,.74)

@lru_cache(1)
def slab():
    # Front face, with slightly reflected blue paving at the top.
    p=Plate(180);x,y=p.coords()
    c=swatch(y,505,'304a72',517,'263d62',536,'142541',548,'0d1732',552,'09132a')
    c=c+np.float32([12,13,14])*rolloff(x,y,132,507,295,75)[:,:,None]
    c=c*np.float32([.82,.86,.96])+p.noise(29,861)[:,:,None]*1.59
    p.paint(c,fade(y,503,505)*fade(y,555,551)+0*x)
    for i in range(-3,9):
        a=i*99+18
        p.line('142748',1.25,a,505,a,550)
        p.line('425e8c',1.06,a+1.6,508,a+1.6,541)
    return p.texture(1.56,.56,.057,126,.63)

def edging(b,t,s,z):
    # Each part is at a different depth. The cap widens as the runners
    # approach, even though the rear stone remains at the horizon.
    _,cap,face,foot=kf(t,[
       [2364,455,484,501,545],[2369,455,482,510,556],
       [2373,455,484,520,575],[2376,455,488,532,586],
       [2377,455,489,535,593],[2380,465,495,550,610],
       [2383,473,502,566,630],[2388,486,513,593,661]])
    tilt=line(t,2364,-.009,2367,.001,2369,.013,2374,.022,2378,.021,2384,.004,2388,0.)
    rise=line(t,2364,-.003,2366,-.001,2369,.013,2374,.038,2377,.043,2381,.049,2388,.045)
    ty=line(t,2364,454,2367,454,2369,455,2374,454,2377,454,2381,458,2388,472)
    b=under(b,far_edge().view(camera(z,0,ty-448+tilt*282,0,(382,448),tilt,1/z),s))
    cap_color=[(0,157,166,163),(62,89,103,126),(165,97,116,146),(396,161,174,185),(550,206,206,209),(719,172,181,186)]
    rampdata=np.float32(cap_color)
    xs=np.arange(720*s)/s
    col=np.stack([np.interp(xs,rampdata[:,0],a) for a in rampdata.T[1:]],axis=-1)
    ylo=max(0,int((cap-9)*s));yhi=min(720*s,int((face+33)*s))
    ys=np.arange(ylo,yhi)[:,None]/s
    yy=ys-rise*(xs[None,:]-100.)
    blend=fade(yy,cap-1,cap+1)
    light=.95+.12*fade(yy,cap,face)
    if t>=2377:light*=.87+.12*fade(xs,193,439)[None,:]
    b[ylo:yhi]=over(b[ylo:yhi],np.uint8(col[None,...]*light[...,None]),mask8(blend))
    for j in range(-4,5):
        x1=382+(j*99+18-382)*z
        x0=x1+(382.-x1)*.12
        path(b,[x0,cap+rise*(x0-100),x1,face+tilt*(x1-100)],(54,74,108),1.18,s)
    L=camera(z,0,face-505+tilt*282,0,(382,505),tilt,(foot-face)/48/z)
    return under(b,slab().view(L,s))

def crossfade_city(t,s,b):
    b=old_floor(t,s,b)
    v=t-2357
    plane=camera(1+.007*v,-v*1.24,.09*v,0,(342,419),.00048*v)
    b=under(b,old_hedge().view(plane,s))
    b=old_canopy(b,t,s)
    x,y=np.ogrid[1:720:2,1:720:2][::-1]
    bounced=rolloff(x,y,350,451,232,36)*.58+rolloff(x,y,625,441,163,23)*.91
    b=cv.add(b,tint(size(mask8(bounced),720*s),(36,45,59)))
    return grade(b,line(t,2352,.873,2355,.90,2359,.94,2362,.982,2363.5,1.))

def city(t,s):
    k=t-2366
    b=view_architecture(t,s)
    if t<2364:return crossfade_city(t,s,b)
    x,y=np.ogrid[1:720:2,1:720:2][::-1]
    z=1/(1-k*.0151)
    b=street_floor(t,s,b)
    if t<2377:
        strength=fade(y,367,422)*fade(y,497,455)
        b=over(b,grade(b,.90 if t<2372 else 1.04),size(mask8(strength),720*s))
    b=edging(b,t,s,z)
    b=street_trees(b,t,s)
    if t<2377:
        sunlit=rolloff(x,y,460,113,59,229)*.28+rolloff(x,y,381,256,88,141)*.24
        sunlit+=rolloff(x,y,336,377,171,75)*.25
        sunlit+=rolloff(x,y,108,443,119,80)*.24
        sunlit+=rolloff(x,y,611,429,143,58)*.18
        luminous=rolloff(x,y,541,163,41,108)*.28
        b=cv.add(b,tint(size(mask8(luminous),720*s),(24,43,12)))
        b=cv.add(b,tint(size(mask8(sunlit),720*s),(40,49,52)))
        return grade(b,line(t,2364,.966,2369,.997,2372,1.01,2373,.90,2376.5,.87))
    b=grade(b,(1.69,1.84,1.77),(1,2,4))
    # A narrow dark face of the stone under the sunlit cap.
    h0=line(t,2377,536,2380,551,2383,567,2388,594)
    recess=fade(y-.018*x,h0-1,h0+13)*fade(y-.018*x,h0+65,h0+44)
    b=over(b,grade(b,(.71,.75,.89)),size(mask8(recess*.97),720*s))
    # Diffuse highlights on the stone, with a colder reflection in shade.
    cyan=rolloff(x,y,108,686,254,105)+rolloff(x,y,213,649,235,52)*.39
    b=cv.add(b,tint(size(mask8(cyan),720*s),(20,22,4)))
    top=rolloff(x,y,145,5,98,60)*.35+rolloff(x,y,662,42,106,108)*.22
    b=cv.add(b,tint(size(mask8(top),720*s),(24,47,44)))
    floor=fade(y,h0+38,h0+81)*fade(x-.52*(y-620),401,453)*.93
    b=over(b,grade(b,(.18,.17,.16),(181,185,187)),size(mask8(floor),720*s))
    rim=rolloff(x,y,607,125,51,84)*.32+rolloff(x,y,588,255,62,123)*.33
    b=cv.add(b,tint(size(mask8(rim),720*s),(43,57,57)))
    sweep=rolloff(x,y,339,362,160,35)*.65
    b=over(b,grade(b,(.73,.71,.71),(24,40,52)),size(mask8(sweep),720*s))
    skyhot=rolloff(x,y,372,105,99,252)+rolloff(x,y,381,341,137,223)*.23
    skyhot+=rolloff(x,y,350,519,372,42)*.23
    skyhot+=rolloff(x,y,102,436,180,31)*.30
    skyhot+=rolloff(x,y,605,440,164,39)*.22
    b=cv.add(b,tint(size(mask8(skyhot),720*s),(118,103,69)))
    luminous=rolloff(x,y,571,164,41,122)*.38+rolloff(x,y,277,265,16,153)*.41
    luminous+=rolloff(x,y,133,378,137,67)*.29
    edge=rolloff(x,y,549,202,52,157)*.29+rolloff(x,y,29,150,34,213)*.38
    edge+=rolloff(x,y,213,657,150,139)*.19
    b=cv.add(b,tint(size(mask8(edge),720*s),(53,46,54)))
    b=cv.add(b,tint(size(mask8(luminous),720*s),(10,69,42)))
    a=line(t,2377,0.,2379,.022,2381,.116,2382,.207,2383,.343,2384,.532,2385,.692,
           2386,.802,2387,.928,2388,.984,2389,1.)
    b=grade(b,.968)
    return over(b,paper(t,s),a)
