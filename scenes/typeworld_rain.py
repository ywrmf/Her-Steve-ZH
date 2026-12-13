"""The red room opens onto angled, moving slats in the rain."""
from gfx import *
from scenes import typeworld_letters as L, typeworld_verses as V
from scenes.typeworld_gallery import soften
from scenes.typeworld_type import draw

# Measured top and bottom of each aperture, from top to bottom of the wall.
_SLATS=[
(2156,-140,83,115,365,505,740,740,799,822,914,943,1056),
(2160,-106,93,132,378,497,725,725,779,808,897,925,1032),
(2163,-77,109,147,382,493,712,712,760,786,881,901,1010),
(2166,-36,125,157,383,481,715,715,727,754,848,871,984),
(2168,-13,135,174,384,471,715,715,706,732,823,847,961),
(2170,8,145,182,384,463,690,690,703,719,805,830,939),
(2172,31,157,191,381,452,647,647,684,705,793,810,911),
(2174,44,162,194,375,445,616,616,668,686,774,790,899),
(2176,53,165,195,369,439,595,595,656,676,762,779,879),
(2178,58,169,199,365,435,579,581,651,671,757,773,860),
(2180,64,169,202,362,433,572,575,646,665,751,766,846),
(2182,66,169,202,358,429,557,564,643,661,747,762,846),
(2184,66,168,200,355,423,544,553,632,649,736,748,836),
(2186,61,165,196,351,416,533,550,626,644,732,741,829),
(2188,58,160,192,343,405,524,541,616,634,720,729,818),
(2190,50,154,184,336,395,511,536,608,621,706,719,806),
(2192,42,143,172,326,380,496,524,596,608,694,709,793),
(2194,33,131,161,316,367,482,516,588,599,685,708,791),
(2196,19,120,149,306,353,468,508,580,591,676,697,783),
(2198,7,110,137,296,340,454,496,570,581,666,687,771),
(2200,-5,98,125,287,328,442,491,560,570,657,677,761),
(2202,-18,86,116,279,317,431,483,555,566,652,669,752),
(2204,-26,79,108,271,308,422,477,548,558,645,663,747),
(2206,-35,71,98,264,298,413,472,544,552,639,657,740),
(2208,-41,63,91,259,290,406,467,538,547,634,649,733),
(2210,-51,57,84,254,284,399,463,534,543,630,646,728),
(2212,-57,50,77,249,278,394,460,533,539,626,642,725),
(2214,-64,44,70,244,272,388,458,529,536,623,639,722),
(2216,-70,38,64,240,266,383,454,527,533,620,636,719),
(2218,-77,33,59,236,261,379,452,524,531,618,634,718),
(2220,-84,28,55,232,256,375,450,522,530,616,632,718),
(2222,-90,21,49,228,252,372,448,520,529,615,632,718),
(2224,-96,15,42,225,247,368,446,520,528,615,632,718),
(2226,-101,12,34,221,243,366,445,519,529,615,632,719),
(2228,-110,6,27,218,238,363,444,519,528,615,633,720),
(2230,-119,0,20,214,234,361,444,519,528,618,636,722),
(2232,-130,-7,11,210,229,358,444,520,528,620,640,726),
(2234,-139,-16,1,207,224,357,444,521,529,624,644,732),
(2236,-150,-27,-10,203,219,356,444,523,530,628,650,738),
(2238,-162,-38,-21,199,214,354,446,525,534,633,656,746),
(2240,-176,-52,-34,194,209,353,446,528,538,638,664,754),
(2242,-192,-69,-51,189,202,352,449,534,544,648,673,765),
(2244,-211,-88,-71,182,194,351,451,541,549,659,684,778),
(2246,-237,-112,-93,175,186,351,454,547,554,671,698,791),
(2248,-266,-140,-123,166,176,350,457,554,562,684,710,807),
(2250,-302,-181,-159,156,165,350,462,564,573,702,728,829),
(2253,-363,-240,-230,136,144,348,472,585,595,733,755,858),
(2258,-487,-350,-367,95,100,342,502,635,646,799,821,947)]

def bounds(t):
    return kf(t,_SLATS).reshape(-1,2)

# Scenic cloth, lit behind the silhouette. The first three fixtures share
# a dimmer, the strips near the floor are independently driven.
_RED=[
(2156,2,4,1,1,2,1,1),(2160,5,12,3,2,3,2,1),(2164,14,26,13,6,14,9,4),
(2167,23,47,25,13,32,20,6),(2170,37,65,44,20,52,25,10),
(2173,58,91,59,42,87,38,15),(2176,75,117,82,53,110,48,18),
(2179,99,159,110,73,134,65,20),(2180,116,193,139,79,144,80,22),
(2182,151,238,196,93,166,98,22),(2185,188,250,218,137,172,119,22),
(2187,198,242,222,147,171,130,18),(2188,207,233,224,159,171,134,14),
(2191,217,241,238,196,173,137,15),(2194,218,245,251,211,177,141,15),
(2198,214,243,253,212,177,147,15),(2204,211,242,251,211,178,154,15),
(2214,210,238,252,209,178,155,14)]
_SHADOW=[
(2156,378,51,950,238),(2160,377,64,875,226),(2164,373,77,818,198),
(2167,371,93,757,167),(2170,366,118,700,143),(2173,363,151,673,128),
(2176,362,167,651,117),(2179,361,174,645,108),(2182,361,175,641,104),
(2186,361,169,630,100),(2190,361,157,594,96),(2194,361,143,576,94),
(2198,361,118,531,92),(2202,361,91,507,92),(2207,361,59,470,93),
(2212,361,36,429,94)]

def shadow(t):
    cx,top,base,w=kf(t,_SHADOW)
    h=base-top
    m=frame(1,0,channels=1)
    def part(xy):
        poly(m,np.float32(xy)*[w,h]+[cx,top],255)
    part([(-.54,.00),(.54,.00),(.54,.245),(-.54,.245)])
    part([(-.57,.24),(.57,.24),(.57,.633),(-.57,.633)])
    for d in (-1,1):
        part([(d*.52,.24),(d*1.05,.24),(d*1.58,.597),(d*1.03,.63)])
        part([(d*.53,.591),(d*.052,.591),(d*.131,1.),(d*.758,1.)])
    return blur(m,line(t,2160,8.,2176,5.1,2183,3.8,2190,3.25,2198,4.01,2205,4.4))

@lru_cache(2)
def redgrain():
    return noise2d((720,720),(15,7),554)*1.3+noise2d((720,720),(5,3),47)*2.6

def redroom(t,apertures):
    strengths=kf(t,_RED)
    values=strengths[:6];g=strengths[6]
    y=np.arange(720,dtype='f')[:,None]+.5
    x=y.T
    field=np.zeros_like(y)
    owner=np.zeros_like(y)-1
    for j,(u,v) in enumerate(apertures):
        if u>=v or v<=0 or u>=720:continue
        f=np.clip((y-u)/(v-u),0.,1.)
        spot=(.91+.09*(1.-(2*f-1.)**2))
        if j==1:
            spot*=1.-np.float32(f>.73)*line(t,2160,.26,2185,.21,2190,.013)
        inside=(y>u)&(y<v)
        field=np.where(inside,values[j]*spot,field)
    u=1.-.29*((x-360.)/360.)**2
    u*=.99
    r=field*u
    r+=redgrain()*min(1.33,g/15.)
    k=line(t,2160,.32,2174,.32,2178,.27,2181,.213,2186,.188,2188,.115,2195,.122)
    green=r*k
    canvas=np.clip(np.stack([r,green,green*.933],2)+.5,0,255).astype('u1')
    if t<2212:
        dark=shadow(t)
        keep=np.ones_like(y)
        keep[y>=apertures[2,0]]=line(t,2190,1.,2192,.91,2194,.48,2196,.156,2198,.056,2202,.015)
        keep[y>=apertures[3,0]]=line(t,2191,1.,2194,.91,2197,.71,2200,.14,2202,0.)
        keep[y>=apertures[4,0]]=0.
        keep*=line(t,2170,1.,2198,1.,2208,.9,2212,0.)
        canvas=over(canvas,frame(1,(1,1,2)),np.uint8(np.clip(dark*keep,0,255)))
    if t>=2181:
        for j in (1,2):
            u,v=apertures[j]
            r=rng(169+j)
            for i in range(6):
                h=r.uniform(u+6,v-4)
                x0=r.uniform(404,620)
                path(canvas,[(x0,h),(x0+r.uniform(43,242),h-.6)],
                     rgb((values[j]*.95,values[j]*k+7,values[j]*k+6)),.8)
    return canvas

# The distant figures are built on an eight-unit square grid. Separate
# eyes and forearms remain visible through gaps in the rain and lettering.
def girl(im,x,y,scale=1.,turn=0,shade=1.,stride=0.):
    def ink(c):
        return rgb(np.float32(tuple(bytes.fromhex(c)))*shade)
    def rect(a,b,c,d,color):
        box(im,x+a*scale,y+b*scale,x+c*scale,y+d*scale,ink(color))
    def slab(a,b,c,d,color,lean):
        poly(im,[[x+a*scale,y+b*scale],[x+c*scale,y+b*scale],
                 [x+(c+lean)*scale,y+d*scale],[x+(a+lean)*scale,y+d*scale]],ink(color))
    for sign in (-1,1):
        a=-4 if sign<0 else 0
        slab(a,19,a+4,30,'4a3527' if sign<0 else '623a24',stride*sign)
        rect(a+stride*sign,28,a+4+stride*sign,32,'39343a')
    rect(-4,8,4,20,'52954e')
    rect(-4,8,4,11,'76ac59')
    rect(-4,13,4,16,'64ac63')
    rect(-4,16,4,20,'583a26')
    rect(-4,19,4,22,'45353a')
    rect(2,17,4,21,'874a2b')
    for sign in (-1,1):
        a=-7 if sign<0 else 4
        lean=(sign*stride*.42)
        slab(a,8,a+3,12,'4b994e' if sign<0 else '396e32',lean)
        slab(a+lean,11,a+3+lean,16,'ebc797' if sign<0 else 'c78c5f',lean)
        rect(a,12,a+.86,16,'ffe3b1' if sign<0 else 'b07647')
    rect(-4,0,4,8,'a76423')
    rect(-4,2,4,8,'d98a37')
    rect(-3+turn,2,3+turn,8,'eabd83')
    rect(-3+turn,3,-2+turn,4,'d9945c')
    for d in (-2,1):
        rect(d-1+turn,4,d+1+turn,5,'fbfbdd')
        rect(d+turn,4,d+1+turn,5,'47733e')
    rect(-1+turn,6,1+turn,7,'bc714c')
    rect(-4,0,4,2,'bf7626')
    rect(-3,0,0,1,'df9a42')
    rect(0,0,4,3,'af5a1d')
    rect(2,2,4,9,'ac5c21')
    rect(1,7,3,10,'c56d2c')
    rect(-1,9,2,11,'d58439')
    rect(-4,1,-3,7,'955122')
    rect(3,0,4,5,'804519')

def grass(im,x,y,w,h,count,r,colors):
    for i in range(count):
        u=r.uniform(x,x+w)
        v=r.uniform(.3,1.)*h
        l=r.uniform(-.59,.59)*v
        m=r.uniform(1,4)
        poly(im,[(u,y),(u+l*.44,y-v*.64),(u+l,y-v),(u+l+m,y-v*.84),(u+m*1.4,y)],colors[i%len(colors)])

def stones(im,r):
    for j in range(9):
        for i in range(-1,22):
            x=103+i*26+r.integers(-5,6)+(j%2)*12
            y=-9+j*19+r.integers(-3,4)
            w=r.integers(18,29)
            h=r.integers(15,23)
            lit=r.uniform(.69,1.28)
            poly(im,[(x,y+h*.4),(x+w*.3,y),(x+w*.86,y+1),(x+w,y+h*.77),
                     (x+w*.7,y+h),(x+w*.2,y+h)],rgb(np.array([77,76,84])*lit))
            poly(im,[(x+2,y+h*.37),(x+w*.29,y+1),(x+w*.73,y+2),(x+w*.81,y+h*.33),
                     (x+w*.31,y+h*.62)],rgb(np.array([127,126,132])*lit))
            box(im,x+w*.23,y+2,x+w*.73,y+5,rgb(np.array([169,168,173])*lit))
            box(im,x+w*.58,y+h*.87,x+w,y+h+2,rgb(np.array([46,41,47])*lit))

@lru_cache(7)
def scenery(j):
    # Inset margins allow for lens breathing on the retreat.
    height=(108,110,70,118,73,87,83)[j]
    im=frame(1,(41,33,29),wh=(800,height))
    r=rng(518+j)
    def ground(y,pal):
        for i in range(80):
            x=int(r.integers(0,800));u=int(r.integers(y,height))
            box(im,x,u,x+r.integers(12,82),u+r.integers(3,22),pal[i%len(pal)])
    if j in (0,6):
        im[:]=(46,31,26)
        poly(im,[(0,0),(800,0),(800,height),(628,height),(473,7),(0,38)],(153,170,183))
        poly(im,[(0,0),(331,0),(326,9),(279,9),(279,19),(190,29),(0,32)],(26,52,30))
        for k in range(72):
            x=r.uniform(0,683)
            y=5+max(0.,x-470.)*.46+r.uniform(-11.,19.)
            box(im,x,y,x+r.uniform(5,24),y+r.uniform(7,22),
                [(56,41,31),(27,47,26),(46,59,34),(55,39,28)][k%4])
        for x in (86,686,740):box(im,x,0,x+49,abs(height),(59,29,21))
        girl(im,388,3,6.1,0,.29)
        f=np.clip((np.arange(800)-542.)/123.,0.,1.)[None,:,None]
        if j==6:
            sky=np.float32(im)
            sky+=(sky.mean(2)>89)[:,:,None]*((1.-f)*[43.,47.,33.]+f*[-56.,-70.,48.])
            im=np.clip(sky,0,255).astype('u1')
    if j==1:
        im=gradient([(0,44,34,24),(50,76,64,46),(68,56,44,33),(91,52,38,23),(110,109,91,53)],wh=(800,height))
        ground(0,[(55,41,32),(63,51,33),(55,49,26),(58,45,36),(66,53,40)])
        box(im,0,61,800,79,(44,34,28))
        grass(im,0,65,800,36,235,r,[(83,70,41),(76,68,39),(59,51,34),(50,48,27)])
        grass(im,0,111,800,32,167,r,[(119,106,61),(86,78,42),(106,88,53),(77,63,42)])
        girl(im,388,2,5.52,-.5,.84,1.24)
    if j==2:
        im=gradient([(0,105,94,76),(27,128,111,84),(53,93,79,60),(70,69,60,47)],wh=(800,height))
        for x in (0,271,491,730):
            box(im,x,0,x+31,height,(55,45,36))
            box(im,x+29,0,x+35,height,(80,70,57))
            box(im,x+34,0,x+36,height,(151,136,113))
        for y in (19,32,33,59):box(im,0,y,800,y+1,(143,125,99))
        box(im,288,0,488,height,(71,57,45))
        girl(im,386,-16,5.11,-.5,.55,.6)
    if j==3:
        im[:]=(56,55,55)
        stones(im,r)
        for a,b in [(0,135),(614,800)]:
            box(im,a,0,b,height,(56,41,31))
            box(im,a,44,b,height,(53,71,35))
            grass(im,a,90,b-a,49,89,r,[(42,60,34),(61,84,41),(59,76,42)])
        grass(im,554,118,104,43,72,r,[(57,83,39),(73,98,46),(64,89,42)])
        grass(im,112,117,57,37,41,r,[(53,85,33),(74,97,43),(68,92,48)])
        box(im,323,0,428,height,(86,57,43))
        girl(im,377,-17,5.94,-.54,1.02,.5)
    if j==4:
        im[:]=(62,41,30)
        ground(0,[(85,62,38),(71,51,35),(70,81,38),(63,85,37),(72,63,37)])
        for x in (69,255,328,474,496,520):
            box(im,x,-6,x+21,16,(124,65,40))
            box(im,x+2,0,x+14,12,(233,187,88))
            box(im,x+5,0,x+11,11,(255,239,157))
        box(im,0,42,800,64,(56,39,30))
        box(im,0,38,800,45,(53,69,32))
        for x in (204,288,450,528,635):
            grass(im,x,42,87,30,36,r,[(51,88,41),(91,107,49),(65,91,44)])
        for x in (162,311,477,566,634):
            grass(im,x,73,65,28,37,r,[(61,91,36),(88,119,42),(68,85,40)])
        girl(im,389,-54,4.6,0,.59,.9)
    if j==5:
        im=gradient([(0,202,218,240),(50,214,231,247),(87,179,186,189)],wh=(800,height))
        poly(im,[(0,0),(96,0),(209,79),(209,88),(0,88)],(43,57,48))
        for k in range(17):
            box(im,88+k*6,k*5,94+k*6,k*5+13,(86,84,88))
        for i in range(86):
            x=r.uniform(207.,723.)
            y=r.uniform(41,95)
            c=r.uniform(.46,1.)
            box(im,x,y,x+24,y+r.uniform(13,37),rgb(np.array([74,113,86])*c))
        for x,y in [(568,44),(656,43),(712,36)]:
            box(im,x,y,x+82,88,(83,77,81))
            box(im,x-4,y-9,x+87,y,(132,145,162))
        box(im,592,36,615,62,(35,82,42))
        box(im,576,32,599,56,(53,86,45))
        # A second row of soft, receding treetops above the near parapet.
        for x in range(165,605,7):
            y=r.uniform(47.,79.)
            disk(im,x,y,r.uniform(6.,17.),rgb([r.uniform(106.,167.),r.uniform(135.,181.),r.uniform(139.,174.)]))
        for x in range(180,577,8):
            y=r.uniform(65.,96.)
            disk(im,x,y,r.uniform(9.,17.),rgb([r.uniform(35.,75.),r.uniform(65.,89.),r.uniform(49.,81.)]))
        for x in (562,614,697):
            box(im,x,61,x+63,87,(74,60,67))
            box(im,x+2,40,x+65,62,(111,113,134))
        disk(im,586,44,16,(38,61,45))
        for x in range(73,171,4):
            y=(x-73)*.76+r.uniform(-11.,8.)
            box(im,x,y,x+7,y+r.uniform(6,14),(65,67,73))
        im=blur(im,3.58)
        girl(im,404,13,3.62,0,.9,.18)
    if j==3:
        for k in range(140):
            x=int(r.integers(110,648));y=int(r.integers(height))
            if 317<x<436:continue
            w=r.integers(4,14)
            tip=(x+3,y-2)
            poly(im,[(x,y),tip,(x+w,y+1),(x+w-2,y+4),(x+2,y+4)],(115,115,117))
        y0=cv.cvtColor(im,cv.COLOR_RGB2GRAY)
        f=im[:,90:692]
        f[:]=over(f,alpha3(y0)[:,90:692],.31)
        im[:,122:323]=over(im[:,122:323],alpha3(y0)[:,122:323],.69)
        im[:,428:617]=over(im[:,428:617],alpha3(y0)[:,428:617],.69)
        im=soften(im,1.42,1.16)
    if j in (0,6):
        h,w=im.shape[:2]
        x,y=np.meshgrid(np.arange(w,dtype='f'),np.arange(h,dtype='f'))
        u=(2.3*noise2d((w,h),(16,5),37)+7.6*noise2d((w,h),(36,11),31))
        v=3.7*noise2d((w,h),(18,9),33)
        im=cv.remap(im,x+u,y+v,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
        im=blur(im,2.81)
        if j==6:
            # Blue light at the exit of the lane.
            screen=np.exp(-((x-630.)/73.)**2-((y-16.)/62.)**2)
            im=cv.add(im,np.uint8(screen[:,:,None]*[3,11,69]))
    t0=noise2d((800,height),(6,4),721+j)*5.+noise2d((800,height),2.,438+j)*4.
    im=cv.add(im,alpha3(np.int16(t0)),dtype=cv.CV_8U)
    c=[(5,4,6),(9,6,5),(5,7,9),(1,1,4),(14,10,15),(3,0,2),(5,3,5)][j]
    im=cv.add(im,np.full_like(im,c))
    return im

def split(ap,t):
    a,b=ap[1]
    mid=b-line(t,2190,56.,2200,60.,2209,66.,2221,73.,2229,78.,2237,86.,2242,93.,2248,104.,2255,127.)
    return [ap[0],(a,mid),(mid,b),*ap[2:]]

# Timing of the diagonal shutter markers and the second pass that replaces
# the red cyclorama with the little painted views behind it.
_SHUTTERS=[
 (2194,67.,88.,.354,2200,[0,1,2,2,3,4,5,6,6,7,8]),
 (2191,49.3,93.,.361,2197,[0,0,1,2,3,4,4,5,6,7,8]),
 (2194,25.,77.,.349,2201,[0,1,1,2,3,4,5,5,6,7,8,9,10]),
 (2194,19.6,102.1,.358,2200,[0,0,1,2,3,4,4,5,6,7,8]),
 (2194,18.1,64.4,.340,2200,[0,0,1,2,3,4,4,5,6,7,8,8,9,10,11,12]),
 (2186,44.,72.55,.361,2191,[0,1,1,2,3,4,5,5,6,7,8,9,9,10]),
 (2205,74.,88.,.275,2210,[0,0,1,2,3,4,4,5,6,7,8])]
_SCALE=[(2186,1.,1.,1.,1.,1.,1.,1.),(2208,1.,1.,1.,1.,1.,1.,1.),
 (2216,1.016,1.024,1.018,1.028,1.016,1.02,1.017),
 (2222,1.045,1.049,1.034,1.065,1.041,1.046,1.034),
 (2228,1.078,1.088,1.065,1.101,1.065,1.072,1.071),
 (2234,1.116,1.153,1.105,1.165,1.098,1.111,1.13),
 (2240,1.223,1.244,1.174,1.268,1.156,1.181,1.211),
 (2243,1.313,1.32,1.226,1.373,1.191,1.237,1.273),
 (2246,1.425,1.42,1.31,1.487,1.248,1.31,1.35),
 (2250,1.621,1.623,1.45,1.688,1.344,1.428,1.52),
 (2258,2.1,2.1,1.8,2.3,1.62,1.77,1.9)]
def curtains(dst,t,j,y0,y1,s):
    start,first,pitch,slope,reveal,index=_SHUTTERS[j]
    if t<start or y1<=0. or y0>=720.:return
    u=max(0,int(round(y0*s)));v=min(720*s,int(round(y1*s)))
    if v<=u:return
    slip=kf(t,_SCALE)[j]
    n=int(t-start)
    origin=360.+(first-360.)*slip
    pitch*=slip
    if j==1:
        origin+=line(t,2193,0.,2219,1.,2229,1.,2246,2.)
    if j==2:origin-=2.
    if j==3:
        origin+=line(t,2194,0.,2213,1.,2232,0.,2246,-3.)
    x=(np.arange(720*s,dtype='f')[None,:]+.5)/s
    y=(np.arange(u,v,dtype='f')[:,None]+.5)/s
    X=x+slope*(y-(y0+y1)*.5)
    z=(X-origin)/pitch
    d=(z-np.rint(z))*pitch
    w=(4.08,4.23,3.13,4.62,2.52,3.31,3.41)[j]*slip
    if j==1 and t<2193:
        n=0
    elif j==1:n-=2
    m=np.clip((w+.87-np.abs(d))/1.74,0.,1.)
    m[z>n+.33]=0.
    m[z<-.53]=0.
    if j==4:
        m*=line(t,2194,.88,2203,1.)
    layer=dst[u:v]
    if t>=reveal:
        last=origin+pitch*index[min(int(t-reveal),len(index)-1)]
        part=scenery(j)
        sx=s*slip
        sy=s*(y1-y0)/part.shape[0]
        mat=np.float32([[sx,0.,s*360.-sx*400.],[0.,sy,y0*s-u]])
        art=transform(part,mat,layer.shape[1::-1],edge=cv.BORDER_REPLICATE)
        alpha=np.clip((last-X+2.)*.25,0.,1.)
        layer[:]=over(layer,art,alpha)
    # Small changes in exposure and focus move down each stroke.
    falloff=1.-np.minimum(.66,.68*((x-360.)/361.)**2.0)
    m*=np.clip(falloff*(1.+.039*np.cos(y*.114+.3*t)),0,1)
    lines=np.uint8(np.clip(m*255.+.5,0,255))
    layer[:]=over(layer,np.full_like(layer,255),lines)
    # Slightly separated colour channels on the centre and trailing sides.
    delta=(2.5,3.05,2.19,2.66,1.99,2.23,2.57)[j]*slip*s
    if t>=reveal:
        # Cyan-green appears on the leading edge, magenta on the tail.
        r,g,b=cv.split(layer)
        ghost=cv.merge((shift(r,delta,edge=cv.BORDER_REPLICATE),
                        shift(g,-delta*.9,edge=cv.BORDER_REPLICATE),
                        shift(b,delta*.57,edge=cv.BORDER_REPLICATE)))
        layer[:]=over(layer,ghost,.94)
    else:
        layer[:]=over(layer,aberrate(layer,delta*.57),.61)
    halo=blur(lines,3.9*s)
    layer[:]=cv.add(layer,tint(halo,(26,31,35)))
    lift=(1.-.33*((x-360.)/360.)**2)
    if t>=reveal:
        gain=1.-(1.-lift)*np.maximum(.97*alpha,m)
        layer[:]=np.uint8(np.clip(layer*gain[:,:,None],0.,255.))
    else:
        layer[:]=np.uint8(np.clip(layer*(1.-(1.-lift)*m)[:,:,None],0.,255.))

def backdrop(t,s):
    ap=bounds(t)
    scene=redroom(t,ap)
    if s>1:scene=size(scene,720*s)
    if t>=2186:
        for j,(u,v) in enumerate(split(ap,t)):
            curtains(scene,t,j,u,v,s)
    im=frame(s)
    for j,(a,b) in enumerate(ap):
        if a>=720 or b<=0 or a>=b:continue
        u=max(0,round(a*s));v=min(720*s,round(b*s))
        if v<=u:continue
        radius=(3.86,3.04,2.11,1.9,2.93,2.41)[j]
        focus=line(t,2160,6.1,2175,4.5,2184,2.99,2191,1.83,2199,1.78,2208,radius,2236,radius,2249,radius*1.06)
        if t<2183:focus*=1.13
        im[u:v]=blur(scene[u:v],focus*s)
    return blur(im,line(t,2160,7.5,2176,4.,2184,2.1,2196,1.43,2210,1.19,2225,1.01,2249,1.24)*s)

def chorus(im,t,s):
    if t<2205:
        old=frame(s)
        V.cards(old,t,s)
        # The ghost of the earlier words shares the red figure's shadow.
        mask=np.minimum(255,old.max(2).astype('u2')*3).astype('u1')
        old=blur(old,line(t,2164,0.,2172,.98,2179,1.79,2188,2.4,2197,2.9)*s)
        if t>=2190:
            y0=round(bounds(t)[2,0]*s)
            k=line(t,2190,1.,2192,.84,2195,.29,2197,.02,2199,0.)
            mask[y0:]=mul(mask[y0:],k)
            old[y0:]=mul(old[y0:],k)
        im=cv.add(cv.multiply(im,alpha3(255-mask),scale=1/255.),old)
    # Ghosting is more pronounced near the edges of the travelling optics.
    before=im.copy() if t>=2174 else None
    words=[('stressI','I',2174,2208),('stresswas','once',2178,2208),
           ('stressed','stressed',2183,2228),('til',"'til",2197,2252),
           ('rainI','I',2209,2238),('found','found',2229,2258)]
    for key,word,a,b in words:
        if t<a or t>=b:continue
        q=L.quad(t,key)
        if key=='til':q=q.mean(0)+(q-q.mean(0))*[1.,.76]
        if key in ('stressI','rainI'):
            q=q.mean(0)+(q-q.mean(0))*[1.45,.67]
        if key=='rainI':q[:,1]-=70*smooth(t,2220,2229)
        if key=='found':q[:,1]+=96*(1-smooth(t,2229,2240))
        glow=.052
        if key.startswith('stress'):
            bx=line(t,2174,1.68,2185,1.18,2193,1.23,2200,1.41,2212,1.7,2223,2.76,2227,3.69)
            by=line(t,2174,2.12,2186,1.24,2194,1.61,2200,1.94,2211,2.16,2226,3.63)
            if key=='stressed':
                bx+=.41;by+=.21
        else:
            bx=line(t,2197,.95,2204,.87,2219,.86,2234,1.16,2242,1.36,2254,1.83)
            by=bx*1.2
        alpha=1.
        if key=='rainI' and t>=2229:
            alpha=line(t,2229,.77,2230,.47,2231,.23,2232,.0)
        if key=='til':alpha*=line(t,2243,1.,2245,.94,2249,.78,2251,.49)
        if key.startswith('stress'):
            bx+=line(t,2174,.77,2183,.66,2195,.61,2203,.94,2213,1.11,2221,1.35)
            by+=line(t,2174,.9,2183,.56,2194,1.,2203,1.16,2212,1.44,2221,1.63)
            alpha*=line(t,2174,.979,2183,.984,2195,.979,2207,.974,2219,.941)
            glow=.086
        else:
            bx+=.18;by+=.27
            if key=='found':bx+=.14
        draw(im,t,s,word,q,focus=(bx,by),alpha=alpha,aura=glow,
             spread=(.39,.41)if key.startswith('stress')else(.23,.19),
             shutter=(.22,by*.57))
    if before is not None:
        lift=cv.subtract(im,before)
        if t<2228:
            h,w=im.shape[:2]
            x=np.arange(w,dtype='f')[None,:]/w
            y=np.arange(h,dtype='f')[:,None]/h
            # Zoom smear from two nearby shutter times.
            echo=transform(lift,[[1.017,0.,-5.9*s],[0.,1.012,-4.1*s]],(w,h))
            fade=.056+.53*np.minimum(1.,((x-.5)/.48)**2+((y-.47)/.66)**2)
            im=cv.add(before,over(lift,echo,fade))
        im=cv.add(im,mul(blur(lift,5.3*s),.035))
    return im

def rain(t,s=1):
    im=backdrop(t,s)
    im=chorus(im,t,s)
    im=blur(im,line(t,2157,.82,2168,1.02,2181,1.22,2197,1.22,2207,1.24,2218,1.11,2238,1.06,2253,1.39)*s)
    # Low-level emulsion haze and a double frequency of moving grain.
    if t>2173:
        glow=blur(im,6.9*s)
        im=over(im,glow,line(t,2173,.02,2185,.067,2199,.08,2212,.075,2246,.083))
        im=cv.add(im,mul(blur(im,16.1*s),.022))
        cb=cv.cvtColor(im,cv.COLOR_RGB2YCrCb)
        y=cb[:,:,0].copy()
        cb=blur(cb,1.19*s)
        cb[:,:,0]=y
        im=cv.cvtColor(cb,cv.COLOR_YCrCb2RGB)
    factor=line(t,2243,1.,2244,.978,2245,.939,2246,.855,2247,.758,2248,.678,
             2249,.598,2250,.535,2251,.451,2252,.385,2253,.326,2254,.214,
             2255,.161,2256,.093,2257,.045,2258,0.)
    if factor<1.:im=mul(im,factor)
    return grain(im,t,line(t,2160,1.1,2178,1.97,2195,2.47,2205,2.89,2252,2.64)*factor,814)
