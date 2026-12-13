"""Camera dive through the soil into two intersecting mine galleries.

The entrance, brick pier, near fire and cart tracks occupy different depths.
Each character is independently posed behind the crossbeams or falling web.
"""
from scenes.rush_paint import *
from scenes import rush_cabin

# Center and top of the lit cap block, apparent width and height, bottom
# of the supporting timber, and upper-left corner of the rear crossbeam.
_PIER=[
 [1898,363,755,127,148,1168,123,914],
 [1899,363,722,131,149,1141,118,873],
 [1900,362,691,136,152,1113,109,843],
 [1901,360,649,139,154,1075,102,799],
 [1902,360,591,141,157,1018,95,741],
 [1903,361,522,143,164,954,88,683],
 [1904,363,453,146,168,892,83,628],
 [1905,368,389,152,168,839,78,572],
 [1906,374,334,156,168,794,76,519],
 [1907,382,286,159,168,751,80,463],
 [1908,393,232,162,171,702,91,397],
 [1909,406,196,164,172,676,100,363],
 [1910,422,169,165,173,651,111,332],
 [1911,441,145,166,173,632,126,301],
 [1912,461,123,166,173,612,143,278],
 [1913,485,103,166,173,596,163,255],
 [1914,509,87,166,173,582,186,235],
 [1915,538,71,166,173,569,214,218],
 [1916,568,57,165,174,555,247,202],
 [1917,602,46,165,174,543,283,187],
 [1918,642,35,164,175,532,327,174],
 [1919,690,24,163,176,521,377,162],
 [1920,744,17,162,176,511,430,152],
 [1921,810,10,160,176,504,484,144],
 [1922,886,6,158,176,500,558,136],
 [1923,970,2,156,176,497,644,130],
 [1924,1068,-1,155,176,493,747,126],
 [1925,1186,-4,154,176,490,865,122],
 [1926,1300,-6,153,176,488,999,120],
 [1927,1430,-7,153,176,486,1135,118]]
# Start of foreground sleepers, upper and lower rail edge, near left
# entrance x, y and slope, far vanishing point of the receding track.
_RAIL=[
 [1906,-281,845,870,99,704,168,611],
 [1907,-252,789,816,128,759,185,642],
 [1908,-213,744,771,148,720,198,599],
 [1909,-186,716,744,161,692,205,559],
 [1910,-157,688,717,173,661,215,537],
 [1911,-124,664,697,186,639,237,510],
 [1912,-91,644,679,204,620,258,491],
 [1913,-59,626,663,226,603,284,472],
 [1914,-22,609,650,248,587,309,451],
 [1915,16,593,635,276,570,338,431],
 [1916,57,578,622,308,555,371,414],
 [1917,96,563,611,346,541,411,400],
 [1918,137,550,600,388,526,456,388],
 [1919,181,539,590,432,510,503,375],
 [1920,233,528,582,489,499,557,365],
 [1921,302,518,572,557,491,624,355],
 [1922,374,512,563,629,483,701,349],
 [1923,454,506,556,715,476,789,343],
 [1924,545,500,550,826,470,896,338],
 [1925,652,494,544,948,467,1014,333],
 [1926,774,490,541,1061,465,1127,329],
 [1927,915,488,538,1208,463,1268,327]]
# Left tip, the slope's knuckle, high ledge and lower edge of the molten pool.
_FIRE=[
 [1903,486,995,562,648,899,1069],[1904,460,918,540,652,820,1002],
 [1905,442,782,522,627,670,931],[1906,426,737,513,630,620,859],
 [1907,428,699,515,630,576,819],[1908,441,661,529,658,532,774],
 [1909,455,630,543,668,504,739],[1910,470,608,559,683,481,709],
 [1911,487,585,576,700,449,691],[1912,506,563,598,725,438,675],
 [1913,530,545,622,748,437,661],[1914,555,530,646,772,433,648],
 [1915,583,515,674,800,434,634],[1916,615,502,705,833,430,622],
 [1917,652,491,742,869,425,613],[1918,694,480,784,912,421,602],
 [1919,743,469,834,964,411,591]]
# The right hand web enters as the ceiling descends.
_WEB_R=[
 [1900,515,733,133,162],[1901,526,681,134,164],[1902,535,619,136,168],
 [1903,548,550,138,171],[1904,557,470,140,174],[1905,565,404,142,179],
 [1906,574,345,144,182],[1907,590,298,146,185],[1908,610,235,149,189],
 [1909,626,200,151,191],[1910,644,172,153,191],[1911,664,146,154,192],
 [1912,685,125,155,192],[1913,709,106,156,192],[1914,735,90,157,192]]
_WEB_L=[
 [1910,-220,197,139,139],[1911,-183,174,139,140],[1912,-151,152,140,140],
 [1913,-118,132,141,140],[1914,-88,113,142,140],[1915,-60,98,143,139],
 [1916,-30,84,144,138],[1917,5,72,146,137],[1918,42,62,148,136],
 [1919,89,52,149,134],[1920,140,44,150,132],[1921,203,36,151,130],
 [1922,278,31,150,129],[1923,363,24,150,127],[1924,467,20,149,126],
 [1925,581,16,146,124],[1926,708,14,144,122],[1927,845,12,143,121]]

def pier(t):return kf(t,_PIER)
def soil(im,t,s):
    if t<1882:return
    top=rush_cabin.bottom(t)
    x,y=coords()
    c,d,w,h,foot,bx,by=pier(t)
    u=x+line(t,1883,0.,1889,84.,1894,136.,1899,187.,1903,194.,1907,168.)
    if t>1907:u=x+168.-(c-382.)
    v=y-top
    if t>1907:v=y-d+279.
    grain=hashgrid(u,v,16.,16.,seed=736)*2.8+hashgrid(u,v,32.,23.,seed=737)*2.2
    grain+=hashgrid(u,v,9.,6.,seed=738)*1.6
    grain+=hashgrid(u,v,53.,37.,seed=744)*1.9
    intensity=smooth(t,1881.,1892.)
    cen=spot(x,y,456.,top+114.,219.,191.)
    col=[13.,8.,5.]+color(cen,(25.,11.,9.))+color(grain,(1.,.59,.5))
    col=lerp(np.float32([5.,14.,20.]),col,intensity)
    hole=fade(u,222.,250.)*fade(u,472.,437.)*fade(v,31.,54.)*(1.-fade(v,61.,91.))
    col=lerp(col,np.float32([3.,14.,20.]),hole[...,None]*(1.-smooth(t,1895.,1898.)))
    if t>=1896:
        # Large courses in the soil give way to narrower blocks at tunnel level.
        broad=hashgrid(u,v,23.,18.,seed=745)*3.21
        broad+=hashgrid(u,v,46.,37.,seed=746)*2.43
        broad+=hashgrid(u,v,9.,10.,seed=747)*2.8
        broad+=hashgrid(u,v,16.,28.,seed=748)*1.8
        seamdepth=hashgrid(u+((v//32.)%2.)*45.,v,72.,32.,seed=801)
        broad+=seamdepth*3.9
        broad-=10.*((v%32.)<6.)
        broad+=7.*(((v+10.)%32.)<6.)
        broad-=6.*((v%42.)<5.)
        broad-=4.*(((u+(v//42.)*58.)%86.)<4.)
        w0=spot(x,y,c+75.,d-47.,294.,321.)
        w1=spot(x,y,c+154.,d+224.,248.,207.)
        vol=[19.,10.,6.]+color(w0,(25.,10.,6.))+color(w1,(23.,9.,2.))
        vol+=color(broad*(.46+.89*w0),(1.,.6,.41))
        col=lerp(col,vol,smooth(t,1896.,1903.))
        if t>=1901:
            # Dark spandrel: a shallow stone-brick arch over the opening.
            street=spot(x,y,c-45.,d-32.,224.,117.)*smooth(t,1902.,1907.)
            seam=np.abs(((x-c)/53.+np.floor((y-d)/37.)*.5)%1.-.5)
            cells=hashgrid(x-c,y-d,53.,37.,seed=748)
            ledge=((y-d)%37.)<8.
            rr=cells*3.7+6.*(seam<.34)-8.*ledge
            col+=color(rr*street,(1.07,.652,.45))
            col+=color(spot(x,y,c+264.,d+85.,176.,113.)*smooth(t,1901.,1905.),(13.,7.,2.))
    lo=max(0,round((top-2)*s))
    if t>1907:lo=0
    im[lo:]=grow(byte(col),s)[lo:]

def brick_noise(u,v,span=53.,high=43.):
    # Raised, chipped flat stones. Color, edge tint and roughness are seeded
    # by position in the wall, so the brickwork follows the camera.
    row=np.floor(v/high)
    x=u+row*span*.475
    px=x%span;py=v%high
    h=hashgrid(x,v,span,high,seed=750)
    facets=hashgrid(x,v,13.,11.,seed=751)
    facets+=.44*hashgrid(x,v,6.,6.,seed=752)
    rim=fade(px,0.,8.)*fade(px,span,span-7.)
    rim*=fade(py,.5,10.)*fade(py,high,high-8.)
    val=.262*h+rim+.187*facets
    val+=.28*(py<14.)*(py>6.)*rim
    val-=.29*((px<5.)|(px>span-6.))
    val-=.13*((py<4.)|(py>high-4.))
    val-=.19*((py+facets*2.)>high-12.)
    return val

def tunnel(im,t,s):
    if t<1902:return
    c,d,w,h,foot,bx,by=pier(t)
    x,y=coords()
    u=x-bx;v=y-by
    key=smooth(t,1903.,1908.)
    where=(v>=-94.)&(v<foot-by+68.)
    # Back wall in shadow, interrupted by a second timber frame.
    k=spot(x,y,c+48.,d+236.,215.,183.)
    hue=(32.,15.,8.)+color(k,(28.,10.,2.))
    grain=hashgrid(u,v,12.,12.,seed=754)*2.+hashgrid(u,v,28.,37.,seed=755)*2.6
    grain+=hashgrid(u,v,63.,89.,seed=756)*2.3
    hue+=color(grain,(1.,.61,.42))
    side=brick_noise(u,v-20.,48.,41.)
    sand=spot(x,y,c-230.,d+164.,280.,319.)
    hue+=color(side*sand,(11.,7.,1.))
    # Shaft, shadow and horizontal ceiling block, inset from the bright pier.
    power=line(t,1902,.33,1905,.64,1909,.92,1913,1.,1917,.94,1921,.74,1925,.44)
    q=(u>=96.)&(u<299.)&(v<238.)
    shaft=[26.,13.,6.]+color(spot(x,y,bx+167.,by+146.,114.,137.),(18.,10.,8.))
    shaft+=color(grain*.63,(1.,.53,.37))
    hue=np.where(q[...,None],shaft,hue)
    hue+=color((side-1.)*.6,(4.,2.,1.))
    beam=(u>=-6.)&(u<266.)&(v>0.)&(v<56.)
    strip=hashgrid(u,v,47.,16.,seed=757)*4.+1.4*grain
    lspot=spot(x,y,bx+48.,by+17.,58.,23.)
    beamcol=[70.,25.,8.]+color(lspot,(67.,18.,2.))
    beamcol+=color(strip,(1.,.46,.25))
    beamcol+=color(spot(x,y,bx+162.,by+10.,65.,7.),(49.,19.,8.))
    beamcol-=color(fade(v,24.,49.)+np.zeros_like(u),(26.,10.,1.))
    beamcol+=color(((v%34.)<5.)+np.zeros_like(u),(6.,3.,1.))
    hue=np.where(beam[...,None],beamcol*(.39+.73*power),hue)
    attic=(u>-8.)&(u<101.)&(v<=0.)&(v>=-87.)
    za=[59.,27.,9.]+color(strip*.91,(1.,.51,.32))
    za+=color(((v<-10.)&(v>-45.))*(u>23.),(19.,8.,2.))
    za-=color((((v+9.)%39.)<6.)+np.zeros_like(u),(10.,5.,1.))
    hue=np.where(attic[...,None],za,hue)
    # Repeated supports in darkness. Their varying widths establish depth.
    for z,width in [(-245.,39.),(-111.,46.),(-70.,43.),(-34.,36.),(6.,43.),(57.,42.)]:
        sel=(u>=z)&(u<z+width)&(v>=57.)&(v<290.)
        light=spot(x,y,bx+z+width*.81,by+101.,width*.75,142.)
        wood=[38.,19.,9.]+color(light,(27.,13.,3.))
        wood+=color(grain*1.26,(1.,.63,.35))
        wood-=color(((v%41.)<8.)+np.zeros_like(u),(9.,5.,2.))
        wood-=color(((u-z)<9.)+np.zeros_like(v),(9.,6.,2.))
        hue=np.where(sel[...,None],wood,hue)
    # Narrow entrance at the left rear, through which the second figure is seen.
    X0,ws,cap,h0=kf(t,_WEB_L)
    on=spot(x,y,X0+77.,ws+249.,124.,233.)
    hue+=color(on,(17.,11.,10.))
    hue-=color(spot(x,y,X0-97.,ws+236.,59.,248.),(8.,3.,1.))
    hue+=color(spot(x,y,X0-45.,ws+75.,67.,42.),(22.,10.,1.))
    # Right wall receives grazing red light from the flow.
    joint=c+21.
    p=brick_noise(x-joint,y-d-23.,54.,46.)
    z=spot(x,y,c+176.,d+282.,185.,160.)
    heat=spot(x,y,c+92.,d+160.,179.,176.)*.24+.84*z
    side=[39.,16.,8.]+color(heat,(34.,10.,2.))
    side+=color((.51+.78*heat)*p,(34.,14.,4.))
    side+=color(spot(x,y,c+155.,foot-44.,128.,130.),(34.,5.,-5.))
    side+=color(grain,(.67,.32,.17))
    side+=color(hashgrid(x-joint,y-d,12.,13.,seed=791)*heat,(11.,5.,2.))
    side-=color(spot(x,y,c+84.,foot-54.,48.,71.),(19.,6.,2.))
    side*=line(t,1902,.565,1904,.59,1906,.665,1907,.766,1908,.944,1910,1.,1914,.946,1917,.748,1919,.612)
    side-=color(fade(y,d+104.,d+8.)+np.zeros_like(x),(12.,4.,1.))
    flank=(x>joint)&(y>d+64.)&(y<foot+62.)
    hue-=color(spot(x,y,c-156.,foot-172.,280.,220.)*(1.-smooth(t,1907.,1913.)),(23.,10.,4.))
    hue-=color(spot(x,y,c-217.,d+226.,244.,156.)*(1.-smooth(t,1905.,1912.)),(11.,5.,3.))
    hue+=color(spot(x,y,c-124.,foot-213.,94.,76.)*smooth(t,1908.,1912.),(7.,3.,1.))
    hue+=color(spot(x,y,c-135.,by+78.,79.,148.)*(1.-smooth(t,1908.,1910.)),(35.,14.,5.))
    hue-=color(spot(x,y,c-91.,by+93.,62.,170.)*smooth(t,1915.,1920.),(20.,5.,0.))
    hue=np.where(flank[...,None],side,hue)
    where=where|flank
    # Use a feather only at the cut into the ceiling, retain block corners.
    border=fade(v,-116.,-69.)+np.zeros_like(x)
    strength=where*border
    top=rush_cabin.bottom(t) if t<1908 else -18
    strength*=y>=top-1.
    im[:]=over(im,grow(byte(hue),s),grow(byte(strength*255.),s))

def pavement(im,t,s):
    if t<1906:return
    c,d,w,h,foot,bx,by=pier(t)
    st,rt,rb,tx,ty,px,py=kf(t,_RAIL)
    x,y=coords()
    u=(x-tx)/(1.+(y-rt)*.0009)
    v=y-rt
    square=hashgrid(u,v,33.,14.,seed=763)*2.1+hashgrid(u,v,14.,9.,seed=764)*1.6
    square+=hashgrid(u,v,98.,29.,seed=765)*1.4
    square-=4.*((v%40.)<4.)
    light=spot(x,y,c-8.,rb-64.,237.,213.)
    deep=spot(x,y,tx+4.,py+112.,134.,60.)
    wash=spot(x,y,c+131.,rb-24.,189.,106.)
    base=[37.,18.,12.]+color(light,(26.,8.,2.))+color(deep,(14.,8.,5.))+color(wash,(27.,8.,1.))
    base+=color(square,(1.36,.72,.44))
    base+=color(spot(x,y,tx+92.,rb+29.,146.,73.)*smooth(t,1910.,1917.),(11.,7.,3.))
    base-=color(spot(x,y,tx-128.,ty-16.,321.,142.)*(1.-smooth(t,1908.,1915.)),(21.,9.,6.))
    base-=color(fade(y,rb+45.,rb+152.)+np.zeros_like(x),(7.,4.,2.))
    # Shadow of the near edge, directly under the cross-track.
    base-=color(spot(x,y,tx-77.,rb+13.,269.,14.),(17.,6.,3.))
    base+=color(spot(x,y,tx-142.,rb+6.,173.,6.),(10.,6.,2.))
    strength=np.maximum(fade(y,foot-82.,foot-41.),fade(y,py-14.,py+21.)*fade(x,px-146.,px-59.)*fade(x,px+118.,px+61.))
    strength*=fade(x,c+12.,c-28.)+np.zeros_like(y)
    strength=np.maximum(strength,fade(y,rb-12.,rb+3.))
    im[:]=over(im,grow(byte(base),s),grow(byte(strength*255.),s))
    # Rail disappearing into the dark gallery, vanishing to the upper right.
    scale=line(t,1907,.82,1911,.94,1916,1.,1925,1.16)
    rail=frame(s,0,channels=4)
    def rbpt(f,r):
        xx=lerp(px+33.,tx+57.,f)
        return xx+(29.+20.*f)*r*scale,lerp(py,ty,f)
    def quad(a,b,l,r,c):
        poly(rail,[rbpt(a,l),rbpt(a,r),rbpt(b,r),rbpt(b,l)],pix(c),s)
    quad(0.,1.,-1.04,1.24,(80,39,16))
    for j in range(8):
        t0=(j/8.)**1.45
        t1=((j+.51)/8.)**1.45
        quad(t0,t1,-.93,1.13,mix([72,33,17],[97,41,11],t0))
    for k in (-.96,.76):
        for j in range(9):
            g=j/9.
            quad(g,(j+1)/9.,k-.076,k+.06,mix([72,44,32],[134,62,26],g))
            quad(g,(j+1)/9.,k-.13,k-.05,mix([68,42,33],[106,50,18],g))
    layer_over(im,rail,line(t,1907,.23,1910,.59,1914,.892,1918,1.,1923,.74))
    # A brighter rail at right angles across the front of the room.
    V=rb-rt
    luminous=spot(x,y,c-140.,rt+9.,202.,122.)
    edge=fade(x,st,st+109.)
    slots=39.+line(t,1907,-7.,1911,-2.,1918,4.,1923,11.)
    q=(x-st-(rb-y)*.14)%slots/slots
    heat=.24+.79*luminous
    planks=(q>.10)&(q<.59)
    tones=[53.,23.,14.]+color(heat,(68.,15.,-3.))
    tones-=color(planks*heat,(47.,9.,1.))
    tones+=color(heat*line(t,1910,-.51,1913,.1,1916,.85,1918,1.,1920,.865,1921,.698,1922,.226,1923,-.31),(27.,8.,0.))
    tones+=color(square,(1.5,.74,.36))
    tones+=color(heat*((v<5.)|(v>V-6.)),(16.,12.,3.))
    tones+=color(heat*((v>3.)&(v<10.)),(12.,8.,3.))
    tones+=color(spot(x,y,c-134.,rt+19.,110.,47.),(10.,5.,2.))
    alpha=(x>st)&(y>=rt+V*.37*(1.-edge))&(y<rb)
    opacity=alpha*(.55+edge*.39)*line(t,1910,.75,1914,.88,1918,1.,1921,.93,1923,.76,1925,.4)
    im[:]=over(im,grow(byte(tones),s),grow(byte(opacity*255.),s))

def fire(im,t,s):
    if not 1904<=t<1919:return
    x,y=coords()
    tip,level,knuckle,summit,high,base=kf(t,_FIRE)
    c,d,w,h,foot,bx,by=pier(t)
    hot=line(t,1903,.55,1905,.73,1907,.872,1909,.955,1911,.987,1913,1.,1917,.966,1919,.873)
    u=x-tip;v=y-level
    # Independent sliding surface and core flecks. The current rounds
    # the corner in stairsteps before spilling into the foreground trough.
    scroll=(t-1909.)*2.2
    lane=hashgrid(u+scroll,v+scroll,21.,18.,seed=780,mode='uniform')
    dots=hashgrid(u-scroll*.61,v-scroll*.8,12.,14.,seed=781,mode='uniform')
    cells=hashgrid(u-scroll,v-scroll,26.,25.,seed=782,mode='uniform')
    sharp=hashgrid(u-scroll,v-scroll,7.,7.,seed=783)
    flow=fade(lane*.7+cells*.3,.58,.91)*.786
    flow+=fade(dots,.68,.98)*.32
    flow+=.166*cells+.041*sharp
    glow=spot(x,y,tip+85.,level+36.,127.,84.)
    col=[177.,31.,3.]+color(flow,(45.,76.,4.))
    col+=color(fade(flow,.687,1.),(15.,42.,11.))
    col+=color(glow,(8.,2.,0.))
    for ox,oy,a,b,cc in [(12,-2,35,10,(245,151,19)),(25,22,21,17,(252,151,17)),
                          (51,87,22,21,(234,144,12)),(68,35,14,31,(227,121,9)),
                          (90,1,24,20,(219,95,5)),(106,-22,25,17,(253,145,14)),
                          (126,48,11,29,(239,148,8)),(149,-39,36,18,(251,154,13))]:
        sel=(u>=ox)&(u<=ox+a)&(v>=oy)&(v<oy+b)
        col[sel]=lerp(col[sel],np.float32(cc),.69+.09*np.sin(t*.72+ox))
    col+=color(spot(u,v,10.,68.,4.,22.),(51.,56.,12.))
    col*=hot*np.float32([1.,.926,1.])
    ridge=np.maximum(high,level-(np.maximum(0.,np.round((x-knuckle)/7.)*7.))*((level-high)/(summit-knuckle)))
    front=y>ridge
    tipmask=u>=np.maximum(0.,v/(base-level)-.57)*30.
    outline=(y<base)&tipmask&front
    im[:]=over(im,grow(byte(col),s),grow(byte(outline*255.),s))
    glow+=.36*spot(x,y,summit+56.,high,154.,188.)
    fl=spot(x,y,tip+15.,level+18.,78.,55.)
    burn=color((glow*.54+fl*.67)*hot,(38.,14.,1.))
    im[:]=screen(im,grow(byte(burn),s))

def pillar(im,t,s):
    if t>=1921:return
    cx,py,w,h,foot,bx,by=pier(t)
    x,y=coords()
    u=(x-cx)/w*166.
    v=(y-py)/h*173.
    n=hashgrid(u,v,18.,16.,seed=767)
    n+=hashgrid(u,v,7.,9.,seed=768)*.53
    n+=hashgrid(u,v,41.,42.,seed=769)*1.04
    near=line(t,1899,.51,1900,.59,1901,.67,1903,.843,1906,.91,1909,.992,
              1912,.986,1914,.966,1916,.966,1918,.876,1919,.731,1920,.637,1921,.545)
    shimmer=.46+.38*spot(u,v,-37.,54.,94.,126.)+.14*spot(u,v,34.,153.,71.,103.)
    # Slender timber in front, illuminated more intensely on the right.
    post=(u>-38)&(u<20.)&(v>=148.)&(y<foot)
    light=spot(x,y,cx-18.,py+h+102.,51.,116.)
    shaft=[121.,37.,10.]+color(light,(48.,20.,12.))
    shaft+=color(spot(u,y,-3.,foot-55.,21.,55.),(24.,7.,1.))
    shaft-=color(fade(u,-22.,-37.)+np.zeros_like(v),(29.,9.,1.))
    gap=((y-py-156.)%70.)
    shaft-=color(((gap<10.)|(gap>66.))+np.zeros_like(u),(42.,15.,5.))
    shaft-=color(spot(x,y,cx-22.,foot,41.,19.),(59.,14.,2.))
    shaft+=color(n,(8.1,3.1,1.8))
    shaft+=color((hashgrid(u,v,20.,24.,seed=792)+.82*hashgrid(u,v,11.,9.,seed=793)),(6.,2.,1.))
    shaft*=line(t,1902,.756,1905,.805,1907,.842,1908,1.,1916,1.027,1920,.957)
    shaft+=color(spot(u,v,15.,275.,34.,56.),(18.,6.,4.))
    shadow=spot(x,y,cx-17.,foot+23.,35.,85.)
    im[:]=cv.subtract(im,grow(byte(color(shadow,(29.,10.,3.))),s))
    band=post.copy()
    # The crown consists of staggered bricks with broad, blocky joints.
    mask=(u>=-82)&(u<82)&(v>=0)&(v<171.)
    base=(111.,34.,10.)+color(shimmer,(43.,10.,2.))
    face=(v<38.)&((u>=-67)&(u<73.))
    face|=(v>55.)&(v<114.)&(u<-3.)&(u>-79.)
    face|=(v>57.)&(v<112.)&(u>12.)&(u<68.)
    face|=(v>129.)&(v<165.)&(u>=-78.)&(u<73.)
    ridge=(v>=38.)&(v<=56.)&(u<90.)
    ridge|=(v>113.)&(v<131.)
    ridge=ridge|((v>48.)&(v<116.)&(u>-4.)&(u<13.))
    ridge|=((v>22.)&(v<40.)&(u>=-34.)&(u<-18.))
    base+=color(face,(33.,17.,3.))
    base-=color(ridge,(44.,8.,2.))
    base-=color(((u< -69.)|(u>=68.))+np.zeros_like(v),(26.,9.,2.))
    base+=color(n,(8.2,3.5,1.75))
    base+=color(hashgrid(u,v,15.,14.,seed=795),(5.,1.94,1.2))
    base-=color(spot(u,v,-66.,79.,27.,41.),(19.,8.,1.))
    base*=line(t,1900,.88,1903,.919,1905,.976,1908,1.021,1911,1.,1914,.924,1917,.817,1921,.676)*np.float32([1.,.949,.961])
    base+=color(spot(u,v,26.,89.,43.,23.)*key_light(t),(12.,4.,0.))
    shaft=np.where(mask[...,None],base,shaft)
    band|=mask
    # Edge extrusion appears on the left while the object is off-centre.
    side=(u>=-96.)&(u<-81.)&(v>=26.)&(v<=163.)
    band|=side
    shaft=np.where(side[...,None],shaft*.598+np.float32([9.,2.,0.]),shaft)
    shaft*=near
    im[:]=over(im,grow(byte(shaft),s),grow(byte(band*255.),s))
    aura=.79*spot(x,y,cx,py+h*.55,w*.69,h*.6)+.7*spot(x,y,cx-18.,foot-171.,69.,121.)
    im[:]=screen(im,grow(byte(color(aura*near,(21.,10.,3.))),s))

def key_light(t):
    return line(t,1905,.8,1908,1.,1912,.99,1914,1.,1918,.812,1922,.58,1925,.57)

@lru_cache(2)
def web_sprite(left):
    # Hand-drawn cobweb, with diagonal anchor threads and interrupted bands
    # of cream, rose and charcoal. A second web is rotated against the wall.
    g=rng(776+left)
    img=frame(1,0,(168,168),4)
    step=12.
    def strand(i,j,amount=1.):
        if i<0 or j<0 or i>=14 or j>=14:return
        shade=1.+.154*g.normal()
        shade*=amount
        if left:
            shade*=1.-smooth(j,7.,13.)*.31
            shade*=1.+.39*smooth(i,4.,11.)*smooth(j,12.,5.)
            c=np.array((148.,91.,72.))
        else:
            shade*=1.-smooth(i,6.,13.)*.33
            shade*=1.+.21*smooth(j,3.,7.)*smooth(j,11.,8.)
            c=np.array((207.,141.,103.))
        color0=rgb(c*shade)
        box(img,i*step,j*step,(i+1)*step,(j+1)*step,pix(color0))
    for d in range(14):
        strand(d,d,.85)
        strand(13-d,d,1.06)
    for a,b in [(2,11),(4,9),(6,7)]:
        for j in range(a,b+1):
            if (j+a)%7!=4:strand(a,j)
            if (j+b)%6!=2:strand(b,j)
            if j!=7:strand(j,a)
            strand(j,b,.87)
    for x0,y0 in [(6,1),(7,1),(8,2),(5,2),(1,6),(2,7),(1,8),
                  (6,12),(8,11),(8,12),(12,8),(13,8),(7,4),(6,5)]:
        strand(x0,y0)
    for i,j in [(3,5),(3,6),(4,2),(7,2),(4,4),(5,4),(8,5),(8,8),
                (9,8),(1,7),(2,8),(8,10),(10,7),(10,4),(1,9),(5,10)]:
        strand(i,j,.859)
    if left:
        for x0,y0 in [(11,3),(11,4),(12,3)]:
            box(img,x0*step,y0*step,(x0+1)*step,(y0+1)*step,pix((232,198,152)))
        for x0,y0 in [(12,12),(4,5),(8,5),(6,2),(9,9)]:
            box(img,x0*step,y0*step,(x0+1)*step,(y0+1)*step,(0,0,0,0))
    return img

def webs(im,t,s):
    if t<1900:return
    if t<1914:
        X,Y,W,H=kf(t,_WEB_R)
        a=line(t,1900,.59,1902,.71,1905,.931,1908,1.,1912,.93,1914,.88)
        stamp(im,web_sprite(False),X*s,Y*s,W*s,H*s,a)
    if t>=1912:
        X,Y,W,H=kf(t,_WEB_L)
        a=line(t,1911,.71,1914,.977,1918,.989,1921,1.,1924,.946,1926,.714)
        stamp(im,web_sprite(True),X*s,Y*s,W*s,H*s,a)
    # Wet stones set into the darker left branch of the corridor.
    cx,cy,w,h,foot,bx,by=pier(t)
    def P(x0,y0,x1,y1,c):
        box(im,bx+x0,by+y0,bx+x1,by+y1,c,s)
    if t<1923:
        P(-105,-31,-72,-15,(122,69,47))
        P(-95,-28,-72,-14,(164,97,63))
        P(-76,-39,-56,-23,(180,108,68))
        P(-113,-83,-89,-72,(133,77,54))
        P(-86,-57,-77,-50,(62,32,21))
        P(-188,-17,-173,2,(99,58,37))
        P(-32,-97,-25,-88,(84,52,30))
        for i in range(16):
            y0=-96.+i*8.
            if i in (1,5,8,14):continue
            x0=-18.+11.*np.sin(i*.56+.17)
            P(x0,y0,x0+3.4,y0+8.,rgb(np.float32([165,94,57])*(.38+.54*smooth(i,5,13))))
    if t>=1912:
        # Bevelled strands from the web continue down over the dark stones.
        X,Y,W,H=kf(t,_WEB_L)
        g=rng(796)
        for j in range(8):
            ax,ay=X+g.uniform(20.,102.),Y+g.uniform(87.,118.)
            ex,ey=ax+g.uniform(-39.,46.),ay+g.uniform(21.,62.)
            path(im,[(ax,ay),(ex,ey)],rgb(np.float32([106,78,64])*g.uniform(.68,1.3)),g.uniform(1.,4.),s)
        # Refracted glints around the stone near the turquoise figure.
        X,Y,W,H=kf(t,_WEB_L)
        g=rng(794)
        for j in range(119):
            z=g.uniform(0.,2.*np.pi)
            a=g.uniform(.92,1.17)
            px=X+75.+84.*np.cos(z)*a
            py=Y+275.+175.*np.sin(z)*a
            u=g.uniform(2.,11.);v=g.uniform(4.,13.)
            col=np.float32([132.,79.,52.])
            col*=g.uniform(.42,1.18)
            if np.cos(z)>.73:
                u*=.57;v*=1.35
                col*=1.24
            box(im,px,py,px+u,py+v,rgb(col),s)

# Bent elbow and wrist locations of the figure behind the ladder. Expressed
# in projected coordinates; a centre post crosses in front of the figure.
_HIDDEN=[
 [1909,276,402,259,537,327,475,0.],
 [1910,302,373,266,497,366,458,.28],
 [1911,323,335,293,461,394,430,.59],
 [1912,343,309,324,443,414,394,.91],
 [1913,365,284,354,418,438,374,.958],
 [1914,390,258,384,400,458,346,1.],
 [1915,420,243,420,382,482,352,1.],
 [1916,452,225,451,365,523,336,1.],
 [1917,490,209,487,350,563,295,1.],
 [1918,532,200,530,339,602,281,.974],
 [1919,579,197,577,327,651,271,.951],
 [1920,637,197,638,313,711,262,.765],
 [1921,702,194,701,303,769,255,.37],
 [1922,782,190,777,296,844,250,0.]]
def rear_actor(im,t,s):
    c,d,w,h,foot,bx,by=pier(t)
    if t<1903 or t>1922:return
    X=dX=c-110.
    Y=by+2.
    if t>=1909:
        px,py,hx,hy,rx,ry,a=kf(t,_HIDDEN)
        X=lerp(X,px+9.,smooth(t,1908.,1912.))
        if a>.001:
            body=frame(s,0,channels=4)
            lean=line(t,1910,.35,1912,.195,1914,.083,1916,.0,1918,-.073,1919,-.094,1921,-.116)
            # A small gap between the head and post exposes the orange fringe.
            top=py+3.
            tilt=lean*13.
            def q(p,c):poly(body,p,pix(c),s)
            def rr(x0,y0,x1,y1,c):box(body,x0,y0,x1,y1,pix(c),s)
            q([(px+1.,py),(px+65,py+12),(px+64.,py+64.),(px-16.,py+50.)],(99,47,14))
            q([(px+53.,py+16.),(px+76.,py+18.),(px+68.,py+55.),(px+50.,py+54.)],(40,33,28))
            q([(px+3.,top),(px+19.,top+6.),(px+10.,py+53.),(px-16.,py+49.)],(218,101,13))
            q([(px+4.,py+7.),(px+17.,py+8.),(px+8.,py+54.),(px-4.,py+49.)],(237,115,9))
            q([(px+28.,py+17.),(px+65.,py+20.),(px+58.,py+44.),(px+29.,py+45.)],(157,82,19))
            q([(px+24.,py+56.),(px+62.,py+62.),(px+63.,py+151.),(px+6.,py+150.)],(68,44,24))
            q([(px+6.,py+143.),(px+68.,py+148.),(px+65.,py+215.),(px+13.,py+210.)],(48,32,25))
            q([(px-15.,py+54.),(px+12.,py+57.),(hx+17.,hy+2.),(hx-15.,hy-3.)],(97,84,53))
            q([(px-17.,py+80.),(px-4.,py+81.),(hx+2.,hy-1.),(hx-18.,hy-4.)],(151,90,76))
            q([(px-19.,py+85.),(px-15.,py+82.),(hx-11.,hy-3.),(hx-18.,hy-5.)],(174,104,91))
            q([(px-14.,py+56.),(px+8.,py+59.),(px+5.,py+79.),(px-17.,py+74.)],(91,94,55))
            rr(px-4.,py+57.,px+4.,py+71.,(170,91,16))
            rr(px+37.,py+59.,px+61.,py+104.,(67,58,37))
            # Arm visible through a second slot swings on the off-beat.
            ax=px+42.;ay=py+75.
            raise0=line(t,1912,0.,1914,.22,1915,1.,1916,.96,1917,.36,1918,.0)
            q([(ax,ay-11.),(ax+11,ay-9.),(ax+7,ay+14.),(ax,ay+12.)],(131,90,68))
            q([(ax+10.,ay-9.+raise0*17.),(rx+13.,ry-9.),(rx+10.,ry+12.),(ax+8.,ay+14.+raise0*14.)],
              mix((141,79,60),(209,129,104),raise0))
            q([(ax+10.,ay-9.+raise0*17.),(rx+13.,ry-10.),(rx+12.,ry-5.),(ax+11.,ay-5.+raise0*17.)],
              mix((157,102,86),(239,152,117),raise0))
            rr(px+58.,py+101.-39.*raise0,px+73.,py+110.-36.*raise0,(48,80,72))
            rr(px+68.,py+100.-37.*raise0,px+73.,py+105.-37.*raise0,(77,111,88))
            layer_over(im,body,a)
    # A pair of staggered beams and a vertical support obscure the pose.
    if t<1910:X=c-103.
    X=lerp(dX,X,smooth(t,1909.,1911.))
    Y=by+2.
    K=line(t,1902,.37,1906,.48,1909,.514,1912,.93,1915,1.,1918,.848,1920,.708,1922,.522)
    if t<1909:return
    for j,bottom in enumerate((14.,72.,170.,212.)):
        a=X-3.;b=Y+bottom
        box(im,a,b,a+82.,b+18.,rgb(np.float32([83.,40.,21.])*K),s)
        box(im,a,b,a+82.,b+5.,rgb(np.float32([96.,47.,23.])*K),s)
        box(im,a,b+14.,a+82.,b+20.,rgb(np.float32([61.,27.,13.])*K),s)
    width=line(t,1907,32.,1916,33.,1921,35.)
    for j in range(8):
        v=Y+31.6*j+3.
        end=v+32.
        f=line(j,0.,76.,3.,129.,5.,109.,8.,54.)
        g=29.+(f-64.)*.34;b=16.+(f-64.)*.21
        box(im,X,v,X+width,end,rgb(np.float32([f,g,b])*K),s)
        box(im,X,v,X+width,v+3,rgb(np.float32([f*.64,g*.7,b*.72])*K),s)
        box(im,X+width-4.,v+2,X+width,end,rgb(np.float32([f*.91,g*.9,b*.9])*K),s)
    # Dust hangs in the shaft through the two slots.
    x,y=coords(180,180)
    haze=spot(x,y,X-27.,Y+108.,86.,126.)*K
    view=spot(x,y,X-95.,Y+151.,62.,133.)*K
    im[:]=screen(im,grow(byte(color(haze,(15.,10.,7.))+color(view,(6.,4.,5.))),s))

_BACK=[
 [1912,-93.,382.,593.,0.],
 [1913,-51.,365.,577.,0.],
 [1914,-19.,343.,557.,0.],
 [1915,9.,324.,531.,0.],
 [1916,41.,307.,512.,0.],
 [1917,77.,294.,500.,0.],
 [1918,115.,282.,489.,.969],
 [1919,160.,269.,478.,.518],
 [1920,215.,261.,470.,.04],
 [1921,279.,254.,463.,0.],
 [1922,354.,246.,457.,0.],
 [1923,442.,239.,453.,.019],
 [1924,540.,232.,452.,.895],
 [1925,646.,227.,450.,.541],
 [1926,761.,223.,446.,.142],
 [1927,893.,220.,442.,.0]]
def front_actor(im,t,s):
    if not 1912<=t<1927:return
    x0,y0,bottom,arm=kf(t,_BACK)
    arm=sat(arm)
    k=line(t,1912,.97,1916,1.,1920,1.035,1923,1.02,1925,.975,1927,.91)
    ky=(bottom-y0)/209.
    brightness=line(t,1912,.556,1914,.74,1916,.85,1918,.94,1919,.963,1920,1.,1922,1.085,
                    1923,1.,1924,.928,1925,.842,1926,.676)
    def C(c):return rgb(np.float32(c)*brightness)
    def point(x,y):return x0+x*k,y0+y*ky
    def R(x0,y0,x1,y1,c):box(im,*point(x0,y0),*point(x1,y1),C(c),s)
    def P(p,c):poly(im,[point(*q)for q in p],C(c),s)
    # Soft warm reflection under both feet.
    xx,yy=coords(180,180)
    pool=spot(xx,yy,x0,bottom+15.,55.,13.)*brightness
    im[:]=screen(im,grow(byte(color(pool,(47.,28.,15.))),s))
    # Back view and angular square jaw, with warm reflected rim at each ear.
    R(-40,-75,41,6,(59,29,21))
    R(-35,-68,36,-54,(66,33,24))
    R(-29,-60,-18,-51,(58,29,23))
    R(-6,-67,21,-58,(74,36,26))
    R(17,-74,36,-66,(48,25,23))
    R(-36,-31,33,-14,(62,31,21))
    R(-38,-19,-21,-10,(143,66,41))
    R(19,-19,39,-10,(157,68,45))
    R(-29,-9,24,3,(49,24,14))
    R(31,-12,40,-6,(108,45,29))
    # Separate blocks let the trouser cuffs and shirt silhouette tilt.
    R(-40,80,0,207,(25,47,73))
    R(0,80,40,207,(26,48,72))
    R(-39,149,-8,160,(28,54,76))
    R(20,155,39,166,(31,55,75))
    R(-39,182,-2,201,(30,48,64))
    R(1,181,39,202,(29,46,64))
    R(-40,205,40,211,(41,32,32))
    R(-3,108,2,205,(35,46,67))
    P([(-42,0),(40,0),(40,95),(18,95),(18,100),(11,100),(11,106),(5,106),
       (5,112),(-4,112),(-4,107),(-10,107),(-10,101),(-19,101),(-19,96),(-42,96)],(28,87,87))
    R(-37,3,-11,91,(26,85,85))
    R(-11,6,28,91,(28,88,88))
    R(-38,88,-17,97,(25,82,85))
    # Left sleeve hangs, right sleeve swings outward twice.
    P([(-40,0),(-73,1),(-76,39),(-40,43)],(26,81,79))
    P([(-74,39),(-40,42),(-44,117),(-83,114)],(141,59,37))
    P([(-80,40),(-69,40),(-75,113),(-83,114)],(118,52,33))
    P([(-48,43),(-40,43),(-44,112),(-52,112)],(154,64,41))
    # Foreshortening shows the right side of the block instead of a flat warp.
    sy=-6.*arm
    tipx=72.+6.*arm
    P([(38,sy+3),(tipx,sy+1),(tipx+1,40-5*arm),(38,39+4*arm)],(26,85,85))
    if arm>.075:
        length=max(0.,79.*arm-31.)
        offset=25.*arm
        P([(41,36.),(72.,32.-6.*arm),(71.+offset,30.+length),(43.+offset,37.+length)],(121,53,36))
        P([(50,34.),(71.,32.-6.*arm),(79.+offset,26.+length),(65.+offset,30.+length)],(151,63,40))
        P([(37.,4.),(53.,-5.-arm),(77.,20.),(77.,34.),(56.,47.),(36.,29.)],(17,79,79))
        P([(36,4.),(54,-6.),(58,1.),(36.,14.)],mix([21,83,83],[24,145,141],arm))
        P([(58,46.),(74,33.),(80,43.),(63,54.)],(167,68,43))

def cave(im,t,s):
    soil(im,t,s)
    if t<1899:return
    tunnel(im,t,s)
    pavement(im,t,s)
    fire(im,t,s)
    webs(im,t,s)
    rear_actor(im,t,s)
    pillar(im,t,s)
    front_actor(im,t,s)
    # A dim veil of airborne dust, warm at the fire and cool in the shaft.
    cx,d,w,h,foot,bx,by=pier(t)
    evt=line(t,1899,0.,1903,.51,1907,.83,1910,.934,1916,1.,1922,.715,1927,.52)
    x,y=coords(180,180)
    beam=spot(x,y,cx-157.,by+214.,76.,141.)
    rim=spot(x,y,cx+146.,foot-66.,172.,185.)
    fog=color(beam*evt,(4.,4.,5.))+color(rim*evt,(12.,3.,0.))
    # Warm lens flare around the quartz and dull blue near the advancing character.
    if t>=1912:
        gx,gy,*_=kf(t,_WEB_L)
        fog+=color(spot(x,y,gx+75.,gy+97.,83.,54.)*smooth(t,1913.,1917.),(19.,12.,9.))
        fog+=color(spot(x,y,gx+80.,gy+266.,173.,236.),(4.,4.,6.))
        fog+=color(spot(x,y,gx+153.,gy+253.,17.,114.),(32.,16.,8.))
        fog+=color(spot(x,y,gx+113.,gy+443.,75.,27.),(11.,5.,2.))
    if t<1908:fog*=fade(y,rush_cabin.bottom(t),rush_cabin.bottom(t)+81.)[...,None]
    im[:]=screen(im,grow(byte(fog),s))
    # Short block motion and broken focus scatter the fire through the dust.
    if t>=1902:
        x,y=coords()
        pickup=hashgrid(x-cx,y-d,12.,14.,seed=797)
        pickup+=.52*hashgrid(x-cx,y-d,8.,7.,seed=798)
        pickup+=.43*hashgrid(x-cx,y-d,21.,22.,seed=799)
        fac=1.+pickup*.026
        if t<1908:fac=lerp(1.,fac,fade(y,rush_cabin.bottom(t),rush_cabin.bottom(t)+79.))
        fac=lerp(1.,fac,evt)
        low=size(im,360,360)
        variance=color(pickup*evt,(.844,.59,.45))
        texture=low*(fac[...,None]-1.)+variance
        im[:]=cv.add(im,grow(np.int16(np.rint(texture)),s),dtype=cv.CV_8U)
    if t>1905:
        x,y=coords(180,180)
        # Uneven depth of field around the front rail, right flank and the
        # back of the dark shaft. The hand maintains its in-focus edge.
        deep=spot(x,y,cx-162.,by+119.,71.,173.)
        edge=spot(x,y,cx+140.,by+99.,112.,142.)
        rail=spot(x,y,cx-302.,foot+38.,232.,54.)
        light=np.clip(.69*edge+.358*deep+.65*rail,0.,.89)
        im[:]=over(im,soft(im,s,4.8),grow(byte(light*255.),s))
        bright=soft(im,s,10.6)
        im[:]=over(im,bright,line(t,1905,0.,1908,.104,1914,.16,1918,.141,1923,.182,1925,.232))
