"""A rising grassy floor, stepped trees at different depths and the changing sky."""
from scenes.rush_paint import *
from scenes import rush_foliage,rush_grass
from scenes import rush_sky

# 720-space horizon, x of one clump, ground scale. The small downward hitch
# as HER appears is intentional.
_GROUND=[
 [1849,692,422,.748],[1850,668,428,.758],[1851,644,431,.768],
 [1852,622,437,.782],[1853,600,441,.790],[1854,580,447,.804],
 [1855,588,461,.808],[1856,576,462,.834],[1857,564,461,.853],
 [1858,552,464,.875],[1859,548,465,.885],[1860,536,454,.903],
 [1861,536,458,.926],[1862,528,457,.937],[1863,528,446,.945],
 [1864,528,440,.958],[1865,528,433,.978],[1866,530,426,.989],
 [1867,532,415,1.],[1868,534,401,1.016],[1869,536,385,1.028],
 [1870,536,365,1.043],[1871,536,340,1.061],[1872,538,309,1.087],
 [1873,538,272,1.114],[1874,537,227,1.135],[1875,538,178,1.151],
 [1876,538,125,1.174],[1877,534,73,1.192],[1878,534,22,1.205],
 [1879,534,-27,1.220],[1880,534,-76,1.232],[1881,534,-119,1.246],
 [1885,530,-270,1.275]]
_GCOLOR=[
# n, sky end, upper meadow center, camera-side floor
 [1849,142,195,60,134,188,48,86,145,21],
 [1851,163,217,77,157,209,43,94,163,31],
 [1853,153,213,73,137,203,42,94,162,29],
 [1854,142,203,73,119,185,36,82,142,23],
 [1855,145,205,61,114,185,34,77,137,22],
 [1856,134,203,62,116,190,32,84,157,31],
 [1858,146,211,63,118,192,33,84,162,30],
 [1861,145,209,65,121,195,33,87,164,30],
 [1863,136,198,61,111,182,28,82,151,27],
 [1866,147,211,76,122,193,32,89,162,28],
 [1868,147,211,73,123,190,31,89,161,28],
 [1869,147,204,62,126,185,29,91,159,26],
 [1870,159,202,55,135,182,23,96,146,24],
 [1871,176,192,48,160,175,22,117,141,19],
 [1872,204,177,44,183,158,20,143,118,15],
 [1873,223,159,47,197,137,13,172,98,9],
 [1874,248,153,28,223,121,7,194,83,3],
 [1875,254,152,24,234,121,5,197,84,3],
 [1876,253,149,21,236,120,6,197,84,3],
 [1877,250,153,20,236,124,7,203,87,4],
 [1878,227,154,23,218,137,11,184,101,5],
 [1879,158,122,32,144,104,20,111,81,11],
 [1880,71,68,24,66,64,17,49,51,15],
 [1881,10,30,35,9,23,30,8,18,31],
 [1884,8,27,38,7,21,29,7,15,24]]
def grass_colors(t):
    return kf(t,_GCOLOR).reshape(3,3)
def horizon(t):
    return kf(t,_GROUND)

def draw_grass(im,t,s):
    if t<1849:return
    hy,x0,sc=horizon(t)
    cut=round(hy*s)
    if cut>=len(im):return
    h,w=im.shape[:2]
    band=im[cut:]
    # A loose crop at half size suffices for illumination.
    J=max(2,(h-cut)//(2*s))
    x,y=coords(360,J)
    y=y*((720.-hy)/720.)
    u=(x-x0)/sc+415.
    v=y/sc
    top,mid,bot=grass_colors(t)
    dawn=smooth(t,1870.,1874.)
    high=lerp(np.float32(top),np.float32(mid),np.clip(v[...,None]/41.,0.,1.))
    base=lerp(high,np.float32(bot),np.clip((v[...,None]-63.)/127.,0.,1.)**1.3)
    shadow=smooth(t,1855,1866)*.11+.251-dawn*.103
    dark=1.-shadow*((x-354.)/390.)**2
    dark=dark-fade(y,52.,190.)*.09*(1.-dawn)
    dark*=line(t,1849,1.,1852,.975,1854,.958,1855,.914,1857,.924,1859,.991,
                 1861,.968,1863,1.,1864,.947,1866,.996,1868,1.,1871,.984,1873,.969,1875,.96,1878,.988,1880,1.)
    dark-=.073*spot(x,y,x0-212,55,128,9)
    # Ground light catches the right end of the grass when the room arrives.
    dark+=.08*spot(x,y,x0+205,8,160,77)
    rough=hashgrid(u,v,7.1,seed=920)*2.65+hashgrid(u,v,15.5,5.8,seed=151)*1.68
    rough+=hashgrid(u,v,8.4,seed=712)*fade(y,53,172)*5.8
    dark=dark-.09*fade(y,131.,190.)*fade(abs(x-335),154.,314.)
    dark-=.08*fade(y,75.,178.)*(1.-smooth(t,1866.,1870.))
    base=base*dark[...,None]+color(rough*(1.-.6*smooth(t,1878,1882)),(1.,.77,.32))
    # Sun grazing the short blades makes the top edge glint yellow,
    # then a colder blue-green band crosses the near turf.
    pool=spot(x,y,338.,41.,222.,79.)
    gulf=spot(x,y,428.,143.,135.,63.)
    rim=fade(abs(x-361.),166.,346.)
    light=line(t,1849.,.59,1851.,1.,1854.,.84,1856.,.23,1860.,.1,1864.,.016,1871.,0.)
    base+=color(light*pool,(13.,13.,-.65))
    base+=color((1.-dawn)*gulf,(2.,12.,-.65))
    base+=color((1.-dawn)*rim,(-9.,7.,.4))
    base+=(1.-dawn)*np.float32([-1.,3.,-2.2])
    base-=color(dawn*(.15+.71*rim+.18*pool)*(1.-fade(t,1876.,1879.)),(14.,12.,13.))
    # Fine raked light travels in from the left, while the first hillside
    # remains in deep shade under a low shelf of cloud.
    morning=1.-fade(t,1851.,1854.)
    twilight=fade(t,1877.,1880.)
    base-=color(morning*spot(x,y,341.,27.,483.,78.),(11.,11.,6.))
    base-=color(morning*spot(x,y,670.,46.,141.,57.),(21.,16.,3.))
    base+=color(spot(x,y,186.,111.,295.,63.)*(1.-dawn),(4.1,2.,.7))
    base-=color(spot(x,y,621.,28.,145.,74.)*fade(t,1855.,1858.)*(1.-dawn),(6.,4.,-2.))
    base+=color(spot(x,y,337.,112.,481.,169.)*twilight,(5.,8.,5.))
    # Cast the flickering shadow of a distant row of foliage across the
    # pasture, and a shorter contact shadow under the main tree.
    tx,ty,tb=kf(t,_TREES[0])
    distance=tb-hy
    jitter=hashgrid(u,v,15.6,7.5,seed=1028)
    crown=spot(x,y,tx-148.,distance+2.7,97.,7.6)
    crown*=fade(t,1855.,1857.)*(1.-fade(t,1874.,1877.))
    crown*=1.+.46*jitter
    root=spot(x,y,tx-7.,distance+1.2,38.,3.9)
    root*=fade(t,1855.,1857.)*(1.-fade(t,1874.,1877.))
    base-=color(crown,(23.,25.,5.))
    base-=color(root,(14.,18.,4.))
    # Broad square patches are visible through the ground haze.
    tiles=hashgrid(u,v,16.7,10.5,seed=998)*3.7+hashgrid(u,v,7.9,6.1,seed=876)*1.7
    base+=color(tiles,(.93,.96,.23))
    crop=size(byte(base),w,h-cut)
    linework=rush_grass.project(t,s,w,h-cut,x0,sc)
    dim=mul(linework,.586)
    ink=mix([1.,.638,.18],[.74,.987,.63],dawn)
    factors=cv.bitwise_not(tint(dim,ink*255.))
    band[:]=cv.multiply(crop,factors,scale=1./255.)
    if t<1852.5:
        end=int(line(t,1849,9,1850,7,1851,3,1852,0)*s)
        if end:im[-end:]=[12,32,30]

# Trees share a stepped silhouette. A third dimension is suggested by
# separating the intersecting lobes into planes before calculating shade.
@lru_cache(5)
def tree_pattern(seed):
    H,W=426,336
    Y,X=np.mgrid[:H,:W].astype('f')
    X-=168.
    x=X+.5;y=Y+.5
    a=frame(1,0,(W,H),1)
    # Nearly square blocks along the top and at the silhouette.
    outline=[(-71,1),(-33,1),(-33,-1),(12,-1),(12,1),(69,1),(69,15),(88,15),
         (88,70),(112,70),(112,83),(128,83),(128,112),(159,112),(159,192),
         (145,192),(145,207),(130,207),(130,221),(111,221),(111,238),
         (61,238),(61,253),(46,253),(46,242),(29,242),(29,245),(-27,245),
         (-27,239),(-40,239),(-40,254),(-57,254),(-57,238),(-79,238),(-79,222),
         (-92,222),(-92,193),(-108,193),(-108,175),(-143,175),(-143,150),
         (-159,150),(-159,99),(-144,99),(-144,80),(-88,80),(-88,68),(-102,68),
         (-102,31),(-90,31),(-90,15),(-71,15)]
    poly(a,np.float32(outline)+[168,4],255)
    # Discontinuous light across neighboring leaves keeps the square silhouette.
    g=rng(2901+seed)
    cell=16.8
    jitter=hashgrid(x,y,cell,seed=17+seed,u=13,v=7)
    qx=np.floor((x+3*jitter)/cell)*cell+cell*.5
    qy=np.floor((y+1.5*jitter)/cell)*cell+cell*.5
    value=.595+.23*np.tanh((qx+42)/33.)-.42*fade(qy,167,231)
    value-=.185*spot(qx,qy,-47,104,25,95)
    value+=.15*spot(qx,qy,16,6,130,37)
    value-=.13*spot(qx,qy,118,94,21,155)
    value+=.25*spot(qx,qy,-119,115,40,38)
    value+=hashgrid(x,y,cell,cell*1.1,seed=441+seed,u=4,v=8)*.131
    value+=hashgrid(x,y,cell*.71,cell*.64,seed=554+seed,u=-2,v=-6)*.035
    value-=.087*fade(y,185,228)
    # Broad interlocking squares across the lit side.
    value+=.116*hashgrid(x,y,17.,17.5,seed=109+seed,u=3.,v=6.)
    value+=.056*(x>54)*(y<184)
    value-=.065*(x<-57)*(y>173)
    if not seed:
        # The front is built from overlapping cubes, with smaller checks
        # in the shadow band and quite large uninterrupted lit blocks.
        edge=fade(qx,-34.,15.)
        value-=.091*edge*(1.-fade(qy,46.,158.))
        value+=.1*spot(qx,qy,-63.,108.,69.,111.)
        value+=.162*spot(qx,qy,67.,182.,86.,38.)
        check=hashgrid(x+.019*y,y-.011*x,16.63,16.77,seed=659)
        flare=hashgrid(x-.035*y,y+.027*x,19.,17.,seed=674)
        alternate=(np.floor((x+9.)/16.3)+np.floor((y+.037*x)/16.4))%2.
        lit=.52+.298*edge+.106*check+.083*flare+.069*(alternate-.5)
        lit-=.497*fade(qy,154.,237.)
        lit-=.235*spot(qx,qy,-49.,99.,32.,103.)
        lit-=.142*spot(qx,qy,89.,78.,28.,91.)
        lit+=.101*spot(qx,qy,79.,8.,104.,51.)
        value=lerp(value,lit,.387+.271*edge)
        value-=.097*spot(qx,qy,-104.,115.,43.,48.)
        # Pick a separate block size on each side of the seam. A number
        # of the cubes carry the same light on neighbouring faces.
        seam=fade(qx,-13.,32.)
        brush_x=np.floor((x+7.4+y*.029)/16.47)
        brush_y=np.floor((y+2.1-x*.031)/16.42)
        patches=hashgrid(brush_x,brush_y,1.,seed=462)
        raised=((brush_x+brush_y)%2.-.5)
        value+=.076*patches+.125*raised
        value+=.085*spot(qx,qy,-21.,106.,55.,58.)
        value-=.055*spot(qx,qy,111.,155.,29.,75.)
        value+=.027*hashgrid(x,y,4.3,4.4,seed=1934)
    out=np.clip(value,0,1)
    if seed:a,out=rush_foliage.crown(seed)
    trunk=np.zeros_like(a)
    trunk_shape=[(-31,229),(31,229),(31,409),(23,409),(23,404),(12,404),
                 (12,409),(2,409),(2,401),(-14,401),(-14,409),(-30,409)]
    poly(trunk,np.float32(trunk_shape)+[168,4],255)
    if not seed:
        # A pair of projecting feet with the notch between them.
        box(trunk,136,391,151,411,255)
        box(trunk,151,398,163,414,0)
        box(trunk,165,402,178,412,255)
        box(trunk,181,405,190,414,0)
        box(trunk,193,398,200,411,255)
        box(trunk,136,337,150,397,255)
    bark=.42+.3*np.tanh((x+7.)/15.)+.2*spot(x,y,14,313,10,60)
    bark=bark-(y<284)*.37
    bark+=hashgrid(x,y,7.,48.,seed=668+seed)*.072+hashgrid(x,y,3.,18.,seed=174+seed)*.047
    if not seed:
        bark+=.091*hashgrid(x,y,9.,22.7,seed=516)
        bark+=.064*hashgrid(x,y,15.,31.,seed=495)
        bark+=.041*spot(x,y,-2.,304.,18.,31.)
        bark-=.09*spot(x,y,16.,369.,15.,39.)
    return a,out,trunk,np.clip(bark,0,1)

_LEAVES=[
 [1852,24,65,37,47,125,31,112,197,16],
 [1856,18,75,33,50,142,26,123,225,16],
 [1859,15,69,36,53,149,29,116,237,11],
 [1863,17,71,33,49,141,26,103,219,14],
 [1866,17,76,34,44,141,26,109,224,14],
 [1869,23,69,28,53,136,20,119,221,7],
 [1870,25,63,21,65,136,19,135,219,10],
 [1871,32,58,14,88,131,14,177,210,12],
 [1872,33,49,11,111,134,10,197,184,13],
 [1873,43,38,8,134,107,5,221,161,9],
 [1874,52,33,5,161,88,4,225,139,5],
 [1876,44,23,4,157,69,2,217,111,8],
 [1878,38,27,8,141,61,3,203,90,9],
 [1880,21,29,25,70,56,24,106,82,30]]
_BARK=[
 [1852,36,30,23,89,58,33,169,103,52],
 [1858,44,26,19,110,62,28,192,109,44],
 [1863,49,29,22,109,62,29,194,106,49],
 [1866,48,35,20,111,66,31,191,111,52],
 [1870,44,32,23,111,53,25,191,101,49],
 [1872,50,22,16,119,36,23,207,82,39],
 [1874,45,9,3,139,29,2,242,62,13],
 [1878,29,10,7,111,32,7,211,48,9]]
def tree(t,seed=0):
    a,v,wood,k=tree_pattern(seed)
    l,m,h=kf(t,_LEAVES).reshape(3,3)
    # A separate response for the distant trees in the shade.
    if seed:
        dark=[1.,.915,.938,.92,.975][seed]
        cool=.9*(1.-smooth(t,1870.,1873.))
        l=mix(l,[27,71,50],.4*cool);m=mix(m,[46,132,43],.35*cool);h=mix(h,[90,211,33],.27*cool)
        if seed in (1,3,4):
            wood=wood.copy()
            wood[:257]=0
            if seed==4:wood[:]=0
        l*=dark;m*=dark;h*=dark
    lo,mi,hi=kf(t,_BARK).reshape(3,3)
    l+=np.float32([0.,4.,1.]);m+=np.float32([.3,3.,1.])*(1.-smooth(t,1870,1873))
    hi+=np.float32([15.,6.,8.]);mi+=np.float32([3.,4.,2.])
    if not seed:
        a=cv.resize(a,(336,435),interpolation=cv.INTER_NEAREST)[:426]
        v=cv.resize(v,(336,435),interpolation=cv.INTER_NEAREST)[:426]
        wood=wood.copy()
        wood[:237]=0
    if seed:lo*=.9;mi*=.832;hi*=.654
    if not seed:
        l,m,h=rush_foliage.sunlight(t,l,m,h)
        woodshade=fade(t,1870.,1873.2)
        lo+=np.float32([3.,3.,-.8])
        mi+=np.float32([1.,5.,-4.])+np.float32([-6.,-9.,-4.])*woodshade
        hi+=np.float32([-7.,-1.,-4.])+np.float32([-21.,-14.,-3.])*woodshade
    def palette(u,col):
        return byte(np.stack([np.interp(np.arange(256),[0,128,255],v)for v in np.asarray(col).T],1))[byte(u*255)]
    if seed==0:
        qx=np.arange(336,dtype='f')[None,:]
        qy=np.arange(426,dtype='f')[:,None]
        side=fade(qx,146.,210.)
        v0=(v-.55)*(1.121-.219*side)+.561
        early=line(t,1852.,.11,1857.,.16,1861.,.7,1864.,.41,1866.,.521,1869.,.724,1871.,.6,1872.,0.)
        v0+=side*early*.044
        v0-=spot(qx,qy,127.,76.,201.,107.)*line(t,1852.,.001,1864.,.031,1868.,.024,1870.,.015,1872.,.12,1874.,.132,1877.,.106)
        v0+=line(t,1852.,0.,1860.,.04,1863.,.011,1866.,.024,1870.,.049,1872.,0.)*spot(qx,qy,226.,142.,65.,57.)
        v0-=line(t,1852.,0.,1868.,0.,1871.,.086,1874.,.14,1877.,0.)*spot(qx,qy,123.,241.,121.,65.)
        v=np.clip(v0,0.,1.)
        saturation=line(t,1853.,.61,1861.,.68,1865.,.89,1868.,1.,1870.,.868,1873.,.74,1877.,.62)
        k=.45+(k-.45)*saturation
    if seed==0:
        v=rush_foliage.light_tiles(v,t)
        lamp=line(t,1853.,.13,1857.,.02,1861.,.74,1866.,.54,1869.,.72,1871.,.81,1874.,1.,1878.,.63)
        mi+=np.float32([10.,6.,1.])*lamp
        lo+=np.float32([7.,4.,2.])*lamp
        hi+=np.float32([3.,5.,3.])*lamp*fade(t,1858.,1861.)
        hi+=np.float32([8.,4.,-2.])*lamp
    else:
        leftshadow=line(t,1854.,0.,1857.,.17,1860.,.14,1862.,.31,1866.,.71,1868.,1.,1871.,1.,1873.,.64,1877.,0.)
        if seed==3:
            m*=np.float32([1.-.49*leftshadow,1.-.367*leftshadow,1.09])
            h*=np.float32([1.-.49*leftshadow,1.-.46*leftshadow,.92])
        if seed in (1,2):
            k=.39+(k-.39)*.76
            lo+=np.float32([.5,3.,1.7])
            mi+=np.float32([-5.,3.,1.2])
            hi+=np.float32([-9.,4.,1.6])
            l+=np.float32([1.,2.,2.])
            m+=np.float32([2.,7.,4.])
            h+=np.float32([4.,11.,2.])
        if seed==4:
            m*=np.float32([1.-.17*leftshadow,1.-.073*leftshadow,1.])
            h*=np.float32([1.-.083*leftshadow,1.-.03*leftshadow,1.])
    foliage=palette(v,(l,m,h))
    bark=palette(k,(lo,mi,hi))
    rgba=np.dstack([cv.multiply(foliage,alpha3(a),scale=1./255),a])
    bark=np.dstack([cv.multiply(bark,alpha3(wood),scale=1./255),wood])
    inv=alpha3(cv.bitwise_not(wood))
    sprite=cv.add(cv.multiply(rgba,cv.merge((*cv.split(inv),inv[:,:,0])),scale=1./255.),bark)
    if seed:
        sprite=blur(sprite,1.18 if seed in (1,2) else 1.48)
    if 1852.5<=t<1869:
        # The near shrubs stay in shade, while early crowns have a cool,
        # deeply shaded underside. Relight in tree space before projection.
        u=np.arange(336,dtype='f')[None,:]
        q=np.arange(426,dtype='f')[:,None]
        close=seed in (1,3,4)
        early=1.-smooth(t,1854.,1865.)
        strength=line(t,1852.5,.78,1855,.97,1859,1.,1863,1.,1866,.76,1869,0.)
        bottom=fade(q,94,226)
        pale=fade(u,120.,278.)
        body=fade(q,242.,285.)
        luma=.038+.152*bottom+.089*early+.042*(1.-pale)*early
        if close:
            luma+=.117*bottom+.043*early+.034*(seed in (3,4))
            luma-=.07*body
        luma-=.19*body
        luma=np.clip(luma,0,.64)*strength
        tint=1.-luma[...,None]*np.float32([1.,.72,.08])
        a=sprite[:,:,3:4].astype('f')/255.
        cool=luma[...,None]*np.float32([5,23,18])
        sprite[:,:,:3]=byte(tint*sprite[:,:,:3]+cool*a)
        sprite=blur(sprite,(1.-smooth(t,1859.,1867.))*(.82 if seed==0 else 2.12))
    if seed:sprite=rush_foliage.small_lights(sprite,seed,t)
    return sprite

# Apparent center x, crown top and root baseline. Entries before the first
# visible root are beyond the edge of the film.
_TREES=[
 [[1852.5,432,713,860],[1853,430,642,792],[1854,430,579,749],[1855,419,543,730],
  [1856,417,489,707],[1857,414,438,678],[1858,417,379,653],[1859,415,338,637],
  [1860,404,290,613],[1861,405,254,603],[1862,405,222,589],[1863,392,198,581],
  [1864,385,181,578],[1865,375,174,577],[1866,366,166,577],[1867,353,162,580],
  [1868,339,159,583],[1869,319,155,584],[1870,295,150,584],[1871,268,144,586],
  [1872,234,140,588],[1873,194,134,589],[1874,143,125,592],[1875,89,118,596],
  [1876,30,108,599],[1877,-32,101,602],[1878,-89,94,604],[1879,-146,89,608],[1881,-256,81,613]],
 [[1853,280,748,846],[1854,275,663,781],[1855,258,622,764],[1856,252,582,738],
  [1857,245,536,699],[1858,243,495,672],[1859,238,466,658],[1860,222,427,635],
  [1861,221,411,622],[1862,217,381,611],[1864,189,347,602],[1866,166,327,601],
  [1868,143,317,602],[1870,116,311,605],[1872,72,297,607],[1874,5,287,609],
  [1876,-91,273,612],[1878,-195,265,615]],
 [[1854,218,763,843],[1855,212,702,802],[1856,213,657,765],
  [1857,204,604,722],[1858,200,546,687],[1859,193,503,666],[1860,178,453,636],
  [1861,178,409,610],[1862,169,368,596],[1863,155,334,582],[1864,141,308,572],
  [1865,128,285,565],[1866,116,269,560],[1867,102,254,556],[1868,88,244,555],
  [1870,56,234,553],[1872,9,221,551],[1874,-57,209,549],[1876,-143,196,548]],
 [[1857,84,811,902],[1858,78,743,857],[1859,57,647,784],[1860,40,580,749],
  [1861,39,523,705],[1862,27,479,680],[1863,10,438,661],[1864,-7,404,651],
  [1865,-24,374,639],[1866,-38,351,627],[1868,-77,325,613],
  [1870,-122,303,610],[1872,-188,285,607]],
 [[1859,322,785,888],[1860,307,694,829],[1861,302,620,791],
  [1862,288,558,757],[1863,273,517,738],[1864,259,486,725],[1865,242,458,714],
  [1866,229,435,695],[1867,213,417,691],[1868,192,404,682],[1869,166,386,675],
  [1870,141,372,667],[1872,74,347,657],[1874,-13,328,648],[1877,-171,301,640]]]
def plant_trees(im,t,s):
    for i in (2,1,3,0,4):
        track=_TREES[i]
        if t<track[0][0] or t>track[-1][0]:continue
        cx,y0,y1=kf(t,track)
        height=(y1-y0)
        w=height*.823
        if i==1:
            w*=.91
        if i==4:
            w*=1.14
        # The closest firs occupy slightly wider and lower portions of
        # the scene, their hanging leaves cover much of their trunks.
        gain=1.-smooth(t,1864.,1868.)
        if i in (1,2,3,4):
            w*=1.+.098*gain
            y0+=.01*height*gain
            if i in (1,3,4):height*=1.+.064*gain
            if i in (1,2,3):
                y0-=line(t,1854.,.1,1858.,4.1,1862.,6.,1866.,4.2,1868.,3.,1872.,1.)
                if i==3:height*=1.-.061*gain
                if i==1:height*=1.-.068*gain*(1.-fade(t,1860.,1861.7))
                if i==2:height*=1.+.021*gain
        if i==0:
            y0+=line(t,1852.,0.,1855,0.,1861,3.,1868,0.)
            cx+=line(t,1852.,0.,1856,0.,1861,2.,1868,0.)
        cx,y0,w,height=rush_foliage.project(i,t,cx,y0,w,height)
        if cx+w*.5<0 or y0>720:continue
        a=tree(t,i)
        if i==4:
            # Only a fern-like crown for this late-rising shrub.
            a[296:]=0
        rise=line(t,1852,9.,1855,7.2,1856,6.1,1858,4.8,1861,2.8,1864,1.,1866,0.)
        if rise>0:
            a=motion_blur(a,-.13*rise*336/w,rise*426/height)
        stamp(im,a,(cx-w*.5)*s,(y0-height*.009)*s,w*s,height*1.045*s,
              mode=cv.INTER_LINEAR)

# Sky color at the top, horizon and the additional central glow. The tint
# changes over successive frames while the trees continue across the image.
_SKY=[
 [1855,12,46,64,79,171,193,39,55,66],
 [1856,12,47,67,85,181,200,49,62,74],
 [1858,16,51,76,92,190,207,56,66,78],
 [1859,19,57,89,101,199,212,61,68,83],
 [1861,24,59,105,92,187,203,61,70,77],
 [1863,28,63,107,86,179,198,57,64,72],
 [1865,33,71,114,88,188,202,58,70,78],
 [1866,35,80,124,89,186,203,60,69,77],
 [1868,38,81,115,91,183,198,55,65,72],
 [1869,38,73,94,104,179,190,63,65,70],
 [1870,55,72,83,147,165,163,71,75,72],
 [1871,75,67,67,184,164,132,77,85,82],
 [1872,94,62,55,196,146,93,87,80,63],
 [1873,95,61,43,198,141,80,92,76,48],
 [1874,93,58,42,198,133,69,80,63,36],
 [1876,84,51,41,184,111,60,71,52,36],
 [1877,64,45,34,174,90,52,73,47,28],
 [1878,49,38,33,147,73,50,76,45,31],
 [1879,39,26,22,95,50,38,51,44,30],
 [1880,18,20,24,48,48,49,35,39,33],
 [1881,10,18,27,18,28,41,27,35,35],
 [1885,5,14,24,8,21,31,24,46,54]]
_SUN=[
# Top left and top/bottom of bright face, angle
 [1855,371,53,60,0],[1856,365,44,70,0],[1857,357,37,81,0],
 [1858,355,24,91,0],[1859,347,22,104,0],[1860,331,9,116,0],
 [1861,330,2,131,0],[1862,322,-9,143,0],[1863,308,-19,154,0],
 [1864,296,-24,166,0],[1865,286,-30,174,0],[1866,277,-34,182,0],
 [1867,265,-38,188,0],[1868,240,-35,194,-.3],[1869,219,-37,196,-1.],
 [1870,176,-32,203,-3.5],[1871,125,-35,209,-5.8],[1872,66,-40,216,-8.5],
 [1873,-13,-49,221,-10.],[1874,-109,-64,230,-13.],[1875,-196,-129,242,-18.],
 [1876,-281,-156,252,-21.],[1877,-372,-201,265,-24.]]
def sun(im,t,s):
    if t>=1877:return
    x,y,w,angle=kf(t,_SUN)
    d=w*.99
    if t>=1858:d-=line(t,1858,2,1863,3,1865,-5,1868,-6,1871,-13,1874,-27)
    # Tilt the square and its halo together.
    a=np.deg2rad(angle);cs,sn=np.cos(a),np.sin(a)
    shape=np.float32([[0,0],[w,0],[w,d],[0,d]])@np.float32([[cs,sn],[-sn,cs]])+[x,y]
    l=frame(1,0,channels=1)
    poly(l,shape,255,1)
    glow=blur(l,23.)
    broad=blur(l,69.)
    warm=smooth(t,1868,1875)
    bright=line(t,1855,.95,1857,.991,1860,1.,1864,.962,1866,1.,1867,.972,1868,1.,1872,.975,1875,.883)
    white=kf(t,[[1855,250,255,255],[1858,255,255,254],[1860,255,255,252],
               [1863,255,251,250],[1866,255,255,251],[1868,254,253,243],
               [1870,250,245,227],[1872,253,239,203],[1874,223,188,97],
               [1876,184,137,70]])*bright
    col=tint(glow,mix((185,172,191),(182,159,89),warm))
    col=cv.add(col,tint(broad,mix((94,104,136),(128,97,39),warm)))
    im[:]=screen(im,grow(col,s))
    # The square drifts partly into the edge shade as the sky turns.
    # Its low edge stays luminous while the upper rim warms and dims.
    X,Y=coords()
    u=(X-x)/max(w,1.)
    v=(Y-y)/max(d,1.)
    screen_edge=1.-fade(X,-12.,219.)
    thin=spot(u,v,.46,.35,.65,.53)
    veil=1.-fade(v,.22,.89)
    dusk=fade(t,1868.,1872.)*(1.-fade(t,1872.,1874.))
    start=fade(t,1865.,1867.)*(1.-fade(t,1868.,1870.))
    across=fade(t,1871.,1873.)*(1.-fade(t,1872.,1874.))
    lamp=white-color(veil*start,(8.,11.,10.))
    lamp-=color(veil*dusk,(19.,21.,24.))
    lamp=lamp-color(screen_edge*across,(22.,25.,16.))
    lamp+=color(fade(v,.51,.9)*thin*dusk,(16.,17.,8.))
    lamp+=color(thin*fade(t,1872.,1874.),(12.,26.,9.))
    # A narrow cyan reflection runs vertically through the square.
    pulse=line(t,1855.,.11,1860.,.05,1865.,.52,1868.,1.,1871.,.48,1874.,0.)
    lamp-=color(spot(u,v,.497,.48,.0054,.37)*pulse,(21.,7.,4.))
    im[:]=over(im,grow(byte(lamp),s),grow(l,s))
    if t>1860.:
        surround=spot(X,Y,x+.47*w,y+.69*d,.71*w,.58*d)
        skirt=(255.-size(l,360,360).astype('f'))/255.
        light=line(t,1860.,0.,1862.,.66,1864.,.74,1866.,.79,1868.,1.,1870.,.94,1872.,.14,1874.,0.)
        warm=color(skirt*surround*light,(23.,12.,-7.))
        im[:]=cv.add(im,grow(np.rint(warm).astype('i2'),s),dtype=cv.CV_8U)

def cloud_pass(im,t,s):
    clouds=rush_sky.clouds(t,s,True)
    if t>1868.:
        clouds=motion_blur(clouds,s*line(t,1868.,0.,1870.,3.3,1872.,5.6,1875.,8.1,1878.,10.,1880.,5.),0.)
    m=clouds[:,:,:3]
    glow=blur(m,10*s)
    strength=line(t,1855,.99,1858,.94,1862,1.,1864,.96,1866,.99,1868,.99,1872,.98,1875,1.,1878,1.,1879,.79,1881,0.)
    if strength<=0:return
    # The clouds go gold then dissolve to orange in the twilight.
    day=mul(m,[1.02,.986,.984])
    colored=mul(m,kf(t,[[1855,1.,.99,.98],[1867,1.,.975,.93],[1869,1.03,.98,.89],
                  [1871,1.04,.97,.79],[1873,1.13,.90,.59],[1875,1.1,.865,.505],
                  [1877,1.03,.722,.346],[1878,.99,.55,.245],[1879,.86,.45,.28],
                  [1881,.81,.35,.28]]))
    tint_level=smooth(t,1868.,1872.)*(1.-smooth(t,1877.,1879.))
    if tint_level:
        r,g,b=cv.split(m)
        alpha=mul(g,1.15)
        painted=tint(alpha,kf(t,[[1868,250,244,228],[1871,255,236,195],
                     [1873,254,225,156],[1875,251,206,102],[1877,253,164,71],[1879,211,95,69]]))
        colored=over(colored,painted,tint_level*.88)
    # Keep the soft cyan along the lower edge when there is blue sky behind.
    treated=over(cv.max(im,colored),screen(im,day),line(t,1855,.22,1864,.19,1869,.11,1872,.042,1875,.0))
    # The large bank hides the sky behind its white puffs. The low
    # edge is thinner, with cyan or gold showing through the shadow.
    opacity=line(t,1855.,.44,1858.,.27,1861.,.33,1864.,.54,1867.,.85,1869.,.89,1871.,.76,
                 1873.,.61,1875.,.37,1878.,.25,1880.,.0)
    if opacity>0.:
        paint=mul(m,kf(t,[[1855,1.,1.,1.],[1863,1.,1.,.996],[1866,1.015,1.04,1.006],
              [1868,1.021,1.05,1.032],[1870,1.038,1.014,.933],[1872,1.05,.92,.697],
              [1874,1.04,.802,.501],[1876,1.046,.761,.398],[1878,.927,.58,.321],[1880,.83,.43,.29]]))
        op=cv.add(cv.multiply(im,alpha3(cv.bitwise_not(clouds[:,:,3])),scale=1./255),paint)
        treated=over(treated,op,opacity)
        yellow=fade(t,1869.5,1872.)*(1.-fade(t,1876.,1879.))
        if yellow:
            lamp=kf(t,[[1870.,240.,229.,200.],[1871.,252.,229.,173.],[1872.,255.,230.,155.],
                   [1873.,255.,226.,142.],[1875.,255.,219.,120.],[1877.,255.,175.,75.],
                   [1879.,228.,95.,53.]])
            cream=tint(over(clouds[:,:,3],m[:,:,1],.46),lamp)
            sunlit=cv.add(cv.multiply(im,alpha3(cv.bitwise_not(clouds[:,:,3])),scale=1./255),cream)
            treated=over(treated,sunlit,yellow*.755)
    im[:]=over(im,treated,strength)
    im[:]=screen(im,mul(glow,.06*strength))

def sky(t,s):
    x,y=coords()
    top,edge,glow=np.float32(kf(t,_SKY)).reshape(3,3)
    q=smooth(t,1855,1863)
    shift_x=line(t,1855,0,1861,13,1867,69,1871,134,1874,260,1878,409)
    scale=line(t,1855,4.1,1863,4.9,1870,5.1,1878,5.7)
    mot=line(t,1855,0,1862,59,1867,70,1878,103)
    texture=hashgrid(x,y,scale,seed=184,u=shift_x,v=mot)
    texture+=.72*hashgrid(x,y,scale*1.8,seed=750,u=shift_x,v=mot)
    texture+=.33*hashgrid(x,y,scale*3.2,seed=750,u=shift_x,v=mot)
    color_scale=line(t,1855,5.75,1859,6.45,1867,6.45,1869,7.,1872,11.3,1874,12.,1878,11.8,1881,3.6)
    primary=lerp(top,edge,fade(y,-38.,line(t,1855,402.,1862,433.,1866,414.,1868,453.,1875,554.))[...,None])
    center=line(t,1855,355,1861,354,1866,356,1871,308,1874,298,1876,300,1879,304)
    R=spot(x,y,center,line(t,1855,226.,1868,190.,1872,208.,1874,226.,1878,370.),204.,319.)
    base=primary+color(R,glow)
    day=1.-smooth(t,1869,1873)
    band=line(t,1855,173,1856,143,1857,101,1858,71,1859,40,1860,-28,1867,-135)
    # Remnants of the blue voxel lettering, seen behind the new white type.
    if t<1866:
        h0=fade(y,band-38.,band+165.)
        base+=color((1.-h0)*day,(3.,13.,14.))
        band2=band+hashgrid(x,y,79,137,seed=543)*8.
        left_cap=(1.-smooth(t,1855.,1859.))
        band2=band2-left_cap*105.*(1.-fade(x,187.,221.))
        k=fade(y,band2-5.,band2+6.)
        kfwd=smooth(t,1862.,1867.)
        wash=lerp(np.float32([36,149,167]),np.float32([78,188,201]),fade(y,89.,431.)[...,None])
        wash=wash+color(R,(43,65,64))
        wash-=color(spot(x,y,104.,153.,152.,210.)*day,(13,1,2))
        base=lerp(base,wash,(k*(1.-kfwd)*.83)[...,None])
        # Two partial glyph counterforms receding through the cyan wash.
        low=(1.-smooth(t,1855,1858))
        if low>0:
            shadow=frame(.5,0,channels=1)
            for a,b,r,d in [(16,193,88,273),(165,291,196,414),(375,269,385,466),
                 (403,174,414,216),(34,422,57,476),(27,491,133,537),
                 (87,537,260,606),(256,571,375,596),(543,496,558,595),
                 (576,567,720,597),(489,489,561,503),(269,160,286,184),
                 (309,243,341,269),(138,270,158,288),(0,454,62,465),
                 (480,407,529,437),(499,442,540,463),(709,274,730,477)]:
                du=(t-1855)*(a-355)/9
                box(shadow,a+du,b-(t-1855)*15,r+du,d+(t-1855)*2,255,.5)
            base=lerp(base,base*[.64,.68,.77],(shadow/255.*low)[...,None])
            shines=frame(.5,0,channels=1)
            for a,b,r,d in [(575,157,729,173),(45,324,60,339),(86,325,103,339),
                       (212,186,227,200),(505,239,520,254),(244,394,259,410),
                       (252,408,271,429),(455,405,472,421),(518,407,531,422),
                       (577,564,695,569)]:
                box(shines,a,b,r,d,255,.5)
            base=lerp(base,np.float32([255,254,246]),(shines/255.*low)[...,None])
    if t>1867:
        hot=smooth(t,1868,1872)*(1.-smooth(t,1874,1878))
        base+=color(spot(x,y,center,250.,218.,197.)*hot,(18,23,27))
    # Aperture occlusion and colored counterforms from the retreating type.
    if 1855<=t<1866:
        wake=1.-smooth(t,1855.,1858.)
        below=1.-smooth(t,1862.,1866.)
        base+=color(spot(x,y,429,83,73,108)*below,(0,24,10))
        base-=color(spot(x,y,665,92,97,118)*wake,(9,17,13))
        base+=color(spot(x,y,168,479,106,52)*wake,(12,11,14))
        base+=color(spot(x,y,595,216,118,107)*below,(4,2,1))
        base+=color(spot(x,y,305,422,160,125)*below,(3,1,7))
        base-=color(spot(x,y,325,238,193,88)*wake,(11,12,4))
        base-=color(spot(x,y,205,312,170,106)*wake,(15,1,1))
        base-=color(spot(x,y,365,10,365,100)*wake,(7,3,2))
        texture=texture*(1.-wake*.47*fade(283.-y,0.,220.))
    base+=color(texture*color_scale,(1.,1.,.96))
    base+=kf(t,[[1855,-11,-13,-11],[1856,-3,-3,1],[1858,-7,-10,-7],[1859,-1,-4,1],
             [1861,-3,-13,-9],[1863,-6,-12,-10],[1864,-14,-13,-13],[1865,-10,-4,-6],
             [1866,-10,5,0],[1868,0,8,8],[1869,4,9,10],[1870,-1,1,-2],[1871,3,-1,-10],
             [1872,0,-4,-10],[1874,2,-6,-9],[1876,6,-8,-9],[1878,3,-5,-5],[1881,0,0,0]])
    # A cool seam remains at the top of the cyan layer.
    base-=color(spot(x,y,355.,-15.,420.,111.)*(1.-smooth(t,1859.,1865.)),(1.,3.,4.))
    # Saturated sky light above the trees and a second, cooler pool
    # near the tall cloud, followed by the first shadow of the cabin.
    pool=line(t,1855.,0.,1857.,.03,1859.,.52,1861.,.86,1863.,.81,1864.,.37,1866.,.722,1867.,.42,
              1868.,.81,1869.,.81,1870.,.41,1871.,.17,1872.,0.)
    left,sy,width,_=kf(t,_SUN)
    sx=left+.5*width
    glow_a=spot(x,y,sx-61.,87.,187.,120.)
    glow_b=spot(x,y,sx+219.,121.,148.,143.)
    air=spot(x,y,635.,113.,153.,197.)
    base+=color((glow_a+.82*glow_b)*pool,(-4.,20.,6.))
    base+=color(air*pool,(2.,8.,9.))
    base+=color(spot(x,y,181.,309.,263.,207.)*pool,(1.,3.,1.))
    base+=color(spot(x,y,615.,238.,186.,171.)*pool,(-4.,-2.,3.))
    base-=color(spot(x,y,625.,403.,131.,123.)*pool,(3.,8.,5.))
    sunward=fade(t,1870.,1872.)
    frost=spot(x,y,300.,250.,173.,223.)
    base-=color(frost*sunward*(1.-fade(t,1874.,1876.)),(4.,6.,13.))
    base+=color(spot(x,y,484.,159.,221.,147.)*spot(np.float32(t),0.,1871.,0.,1.1),(8.,12.,9.))
    base+=color(spot(x,y,666.,98.,123.,163.)*spot(np.float32(t),0.,1873.,0.,1.23),(14.,1.,11.))
    im=grow(byte(base),s)
    sun(im,t,s)
    if t<1881:cloud_pass(im,t,s)
    if t>1870.:
        # The moving room crosses the key light a little ahead of the post.
        cast=line(t,1870.,0.,1871.,.18,1872.,.43,1873.,.77,1874.,.24,1875.,.72,1876.,.58,1877.,.17,1879.,0.)
        v=spot(x,y,31.,0.,161.,138.)
        v+=.31*spot(x,y,218.,47.,131.,132.)
        im=cv.subtract(im,grow(byte(color(v*cast,(33.,39.,27.))),s))
    return im

# 34-square capitals with stepped serifs. Stroke coordinates are in the
# lettering's own plane, which follows the distant sky, behind the trees.
@lru_cache(32)
def her(t=None):
    a=frame(1,0,(760,492),1)
    import zh
    reach=0 if t is None else line(t,1855.,.21,1857.,.36,1860.,.61,1861.,.68,1862.,.73,1863.,.92,1864.,1.,1867.,.93)
    zh.center(a,'她',369-5*reach,243,478-10*reach,438)
    return a

_HER=[
# x at left serif, cap top, x scale, baseline, opacity
 [1855,18,57,.947,491,.47],[1856,14,53,.956,493,.63],
 [1857,7,47,.975,492,.735],[1858,4,42,1.,493,.81],
 [1859,0,44,1.01,501,.93],[1860,-14,34,1.024,496,.972],
 [1861,-13,37,1.035,504,.985],[1862,-17,31,1.05,500,.982],
 [1863,-28,30,1.063,501,.82],[1864,-36,27,1.077,503,.547],
 [1865,-47,26,1.091,504,.322],[1866,-56,25,1.102,505,.128],
 [1867,-68,21,1.113,507,.076],[1868,-84,18,1.126,508,0.]]
def white_type(im,t,s):
    if t>=1868 or t<1855:return
    x,y,k,d,alpha=kf(t,_HER)
    h=(d-y)/450.
    a=her(t)
    l=x-25*k;b=y-17*h
    mask=cv.warpAffine(a,np.float32([[k*s,0,l*s+(k*s-1)*.5],[0,h*s,b*s+(h*s-1)*.5]]),(720*s,720*s))
    m=soft(mask,s,line(t,1855,1.13,1861,1.55,1867,1.41))
    glow=soft(m,s,17.)
    pink=smooth(t,1855,1861)*(1.-smooth(t,1862,1867))
    light=mul(glow,line(t,1855,.47,1860,.8,1864,.68,1868,.0))
    im[:]=screen(im,tint(light,(165+74*pink,66,166+16*pink)))
    x0,y0=coords(180,180)
    mid=spot(x0,y0,349.,370.,250.,239.)
    shade=(mid*.72+spot(x0,y0,361.,277.,183.,343.)*.38)
    c=lerp(np.float32([163,173,185]),np.float32([255,255,255]),np.minimum(shade[...,None],1.08))
    c+=color(spot(x0,y0,368.,-65.,380.,428.),(40*pink,5,27*pink))
    # The translucent upper face of the incoming type is still blue at first.
    top=(1.-fade(y0,81.,307.))*(.91+.12*np.sin(x0*.017))
    early=line(t,1855,1.,1856,.64,1857,.46,1858,.38,1859,.32,1862,.23,1865,.0)
    c-=color(top*early,(53,20,28))
    c-=color(spot(x0,y0,695,120,80,125)*early,(64,43,31))
    c+=color(spot(x0,y0,360,436,176,97),(13,9,8))
    c+=color(np.cos(y0/86.)+np.zeros_like(x0),(2,1,0))
    c+=color(spot(x0,y0,374.,269.,305.,380.),(17*pink,8*pink,2*pink))
    # Blue counterforms have a narrow purple rim around the cream center.
    edge=cv.subtract(soft(m,s,17.),m)
    im[:]=cv.subtract(im,tint(mul(edge,alpha),[49*pink,128*pink,13*pink]))
    im[:]=over(im,grow(byte(c),s),mul(m,alpha))
    im[:]=screen(im,tint(mul(soft(m,s,4.),alpha*.44),[138,49,89]))
    # Linear flare through the E and illumination from the square sun.
    x0,y0=coords(360,360)
    r0,u0,ww,_=kf(t,_SUN)
    cx=r0+ww*.48
    streak=spot(x0,y0,cx-2,157.,28.,114.)+.45*spot(x0,y0,cx+60,170.,14.,168.)
    streak+=.24*spot(x0,y0,cx-74,186.,14.,202.)
    streak+=.31*spot(x0,y0,cx,128.,132.,154.)
    bright=line(t,1855,.45,1857,1.,1859,1.12,1862,1.05,1863,.805,1866,.19)
    im[:]=screen(im,grow(byte(color(streak*bright,(108,60,108))),s))
    im[:]=cv.subtract(im,grow(byte(color(spot(x0,y0,cx,83.,45.,84.)*pink,(0,14,3))),s))
    grazed_light(im,t,s,x,y,k,d,alpha)
    aperture_light(im,t,s,x,y,k,d,m)
    if t<1864:
        # A little of the foreground cloud passes over the R.
        vapor=rush_sky.clouds(t,s)
        im[:]=over(im,cv.max(im,vapor),.78*alpha)

def grazed_light(im,t,s,x,y,k,d,alpha):
    # Colored ghosting from the tall, bright faces of HER. The center flare
    # and the edge highlights move with the text instead of the dark clouds.
    if t>1865:return
    w,h=coords(360,360)
    r=(w-x)/k
    q=(h-y)*450./(d-y)
    green=smooth(t,1857.,1860.)*(1.-smooth(t,1862.,1865.))
    frosty=line(t,1855,1.,1857,.87,1859,.74,1861,1.,1863,.91,1865,0.)
    ice=line(t,1855,.65,1856,.88,1857,1.,1859,.9,1862,1.,1863,.75,1865,.0)
    # A light in each counter and a darker, slightly offset rim following it.
    cool=np.zeros((360,360),'f')
    rim=cool.copy()
    tinting=cool.copy()
    for i,(a,wid) in enumerate(((87,17),(144,22),(233,18),(293,14),(365,18),
                               (415,14),(472,16),(519,13),(591,21),(691,17))):
        pulse=.75+.25*np.cos(t*.071+i*2.)
        cool+=pulse*spot(r,q,a,194,wid,180)
        rim+=pulse*spot(r,q,a+8,185,wid*.53,161)
        tinting+=pulse*spot(r,q,a+28,160,wid*.71,180)
    mid=spot(r,q,343,296,180,180)
    central=spot(r,q,404,102,18,93)
    left=spot(r,q,200,313,42,181)
    edges=spot(r,q,21,201,87,266)+spot(r,q,649,110,90,230)
    glow=color(cool*ice,(3,21,16))+color(rim*ice,(6,13,6))
    glow+=color(mid*ice,(16,20,22))+color(left*ice,(11,18,22))
    glow+=color(central*frosty,(38,10,13))
    glow+=color(spot(r,q,356,84,14,53)*green,(2,30,4))
    # The light at the small lower cloud blooms across the inside of the H.
    glow+=color(spot(r,q,187,383,72,50)*frosty,(22,15,17))
    # Pink reflected light near the stepped edges of the R.
    glow+=color(spot(r,q,494,208,39,119)*frosty,(48,3,5))
    glow+=color(spot(r,q,682,279,43,174)*frosty,(34,7,5))
    im[:]=screen(im,grow(byte(glow),s))
    tint=color(tinting*ice,(2,10,4))+color(edges*frosty,(4,2,3))
    tint+=color(spot(r,q,458,267,20,93)*ice,(28,40,12))
    tint+=color(spot(r,q,335,83,61,79)*(1.-smooth(t,1855.,1856.)),(8,10,14))
    tint+=color(spot(r,q,349,-14,218,34)*green,(4,18,8))
    # A narrow purple seam in the sun's reflection.
    tint+=color(spot(r,q,394,129,5,100)*ice,(3,20,4))
    tint+=color(spot(r,q,446,138,10,94)*ice,(8,13,6))
    im[:]=cv.subtract(im,grow(byte(tint),s))
    # The square sunrise and the strokes of the E expose each other twice,
    # leaving red and blue-green seams on opposing sides of the openings.
    X,Y,W,_=kf(t,_SUN)
    sunrise=1.-smooth(t,1863.,1865.)
    u=w-X-W*.5
    v=h-Y-W*.57
    square=(1.-fade(abs(u),W*.44,W*.54))*(1.-fade(abs(v+W*.07),W*.46,W*.52))
    flash=spot(r,q,366,92,73,116)*ice
    seam=spot(r,q,355,124,14,117)
    flare=spot(r,q,411,99,21,114)
    shadow=spot(r,q,391,129,9,99)
    gold=spot(r,q,428,151,9,74)
    split=spot(r,q,447,135,10,79)
    # Rim ghost is offset from the aperture. Its separation widens as the
    # virtual camera moves through the lettering.
    hot=color(square*sunrise,(48,74,50))
    hot+=color(flash,(31,60,35))
    hot+=color(seam*ice,(18,92,66))
    hot+=color(flare*ice,(44,22,41))
    hot+=color(shadow*frosty,(55,0,5))
    hot+=color(gold*ice,(0,50,48))
    hot+=color(split*ice,(65,15,33))
    hot+=color(spot(r,q,469,153,11,116)*ice,(0,60,39))
    hot+=color(spot(r,q,291,206,12,197)*ice,(29,0,14))
    hot+=color(spot(r,q,212,187,11,166)*ice,(39,0,22))
    hot+=color(spot(r,q,136,146,18,148)*frosty,(23,5,13))
    hot+=color(spot(r,q,122,166,14,175)*frosty,(0,27,36))
    hot+=color(spot(r,q,355,386,179,78)*ice,(42,19,4))
    im[:]=screen(im,grow(byte(hot),s))
    # Thin warm band through the top of the sunlight.
    soft_band=spot(r,q,358,-9,238,15)*green
    diff=color(soft_band,(1,11,15))
    diff+=color(spot(r,q,386,90,7.4,27.)*green,(0,27,17))
    diff+=color(spot(r,q,393,116,8,67.)*green,(0,9,6))
    diff+=color(spot(r,q,578,63,98,126.)*ice,(12,3,3))
    im[:]=cv.subtract(im,grow(byte(diff),s))

def aperture_light(im,t,s,x,y,k,d,mask):
    # The type admits cold light through its counters. As the camera
    # clears the centre, the white strokes reflect a warmer second pass.
    X,Y=coords()
    u=(X-x)/k;v=(Y-y)*(450./(d-y))
    wash=fade(t,1856.5,1859.2)*(1.-fade(t,1863.,1867.4))
    pulse=fade(t,1857.,1859.8)*(1.-fade(t,1862.,1864.))
    thin=fade(t,1861.,1864.)*(1.-fade(t,1864.,1867.))
    early=1.-fade(t,1855.,1859.)
    opening=1.-size(mask,360,360).astype('f')/255.
    air=spot(u,v,122.,148.,49.,153.)
    side=spot(u,v,596.,111.,87.,116.)
    cool=color((air+.73*side)*wash*opening,(-1.,22.,3.))
    cool+=color(spot(u,v,187.,135.,73.,181.)*pulse,(4.,8.,7.))
    cool+=color(spot(u,v,644.,117.,94.,179.)*pulse,(15.,8.,5.))
    cool+=color(spot(u,v,373.,51.,73.,91.)*pulse,(4.,11.,6.))
    cool+=color(spot(u,v,337.,286.,127.,177.)*pulse,(13.,4.,3.))
    cool+=color(spot(u,v,388.,60.,54.,144.)*wash,(1.,3.,-4.))
    cool+=color(spot(u,v,473.,106.,66.,151.)*pulse,(9.,3.,-2.))
    # Broad cool shadows in the first translucent exposure.
    cool-=color(spot(u,v,264.,129.,63.,144.)*early,(16.,11.,5.))
    cool-=color(spot(u,v,437.,101.,73.,78.)*early,(36.,18.,16.))
    cool-=color(spot(u,v,515.,118.,41.,95.)*early,(17.,22.,13.))
    cool-=color(spot(u,v,645.,291.,90.,102.)*early,(22.,11.,3.))
    cool+=color(spot(u,v,635.,96.,63.,89.)*early,(14.,11.,7.))
    cool-=color(spot(u,v,58.,19.,113.,136.)*early,(6.,9.,7.))
    cool-=color(spot(u,v,56.,64.,72.,82.)*thin,(24.,8.,13.))
    cool-=color(spot(u,v,643.,87.,87.,153.)*thin,(8.,3.,7.))
    cool-=color(spot(u,v,289.,164.,86.,129.)*thin,(5.,6.,4.))
    # Two narrow offset glints remain in the E.
    cool+=color(spot(u,v,353.,111.,9.,95.)*wash,(6.,18.,7.))
    cool+=color(spot(u,v,453.,134.,14.,113.)*wash,(2.,19.,6.))
    cool-=color(spot(u,v,424.,111.,8.,91.)*wash,(16.,19.,8.))
    im[:]=cv.add(im,grow(np.rint(cool).astype('i2'),s),dtype=cv.CV_8U)

def distant_hills(im,t,s):
    if t<1855:return
    y,x0,k=horizon(t)
    x,w,h=kf(t,[[1855,610,45,13],[1858,620,86,38],[1860,620,117,52],
                 [1864,617,152,66],[1867,605,154,78],[1870,580,151,91],
                 [1872,538,150,95],[1874,493,159,98],[1877,414,171,101],
                 [1881,328,179,105],[1884,282,184,108]])
    c=kf(t,[[1855,46,143,98],[1858,40,155,78],[1864,39,146,72],
            [1869,50,144,74],[1871,81,126,67],[1872,105,107,54],
            [1874,141,70,33],[1876,153,65,22],[1878,135,70,32],
            [1880,21,52,49],[1881,11,33,33]])
    for dx,width,height in [(-.83,.5,.17),(1.,.8,.31),(.09,.95,.56),(0.,.76,1.),
                             (-1.9,.65,.14),(-2.5,1.,.12),(1.8,.73,.7)]:
        u=x+w*dx
        width*=w;height*=h
        for j,(r,q) in enumerate(((.43,1.),(.58,.91),(.69,.85),(.69,.62),(1.,.49),(1.12,.18))):
            b=rgb(c*(1.-j*.019+.015*dx)+[4,8,5])
            box(im,u-r*width*.5,y-q*height,u+r*width*.5,y+2,b,s)
def outdoor(t,s):
    if t<1855:im=rush_sky.first(t,s)
    else:
        im=sky(t,s)
        white_type(im,t,s)
        distant_hills(im,t,s)
    draw_grass(im,t,s)
    if t>=1852.5:plant_trees(im,t,s)
    return im
