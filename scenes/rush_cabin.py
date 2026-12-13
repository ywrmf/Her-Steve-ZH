"""Cutaway cabin, moving from sunset to firelight and descending into the mine.

The reveal of each plank is independent of the bed, walls, outside lettering
and glass. Coordinates for the details are in the local rear-wall plane.
"""
from scenes.rush_paint import *
from scenes import rush_field,rush_sky

# Left jamb, inside left, inside right, roof, bottom, lintel height,
# top and left of the sill beam. The roof appears before the lower beam.
_FRONT=[
 [1867,696,776,1286,672,756,76,672,696],
 [1868,683,760,1274,624,695,72,624,683],
 [1869,670,750,1260,577,640,72,577,770],
 [1870,648,730,1240,520,644,72,577,770],
 [1871,624,708,1220,454,646,71,577,770],
 [1872,595,679,1192,390,648,71,579,770],
 [1873,558,643,1161,329,650,72,579,764],
 [1874,514,597,1122,276,653,73,580,765],
 [1875,461,546,1074,226,655,74,581,760],
 [1876,400,487,1023,190,657,76,582,724],
 [1877,338,429,972,161,659,78,582,644],
 [1878,283,374,925,141,661,79,583,531],
 [1879,235,330,888,129,663,81,582,435],
 [1880,193,290,853,123,664,82,580,355],
 [1881,156,255,826,117,665,84,581,292],
 [1882,123,224,801,112,665,85,580,240],
 [1883,95,197,779,107,665,85,579,200],
 [1884,68,172,759,102,665,86,578,172],
 [1885,44,150,741,96,663,86,576,150],
 [1886,24,130,726,90,662,87,573,130],
 [1887,6,112,713,84,660,87,570,112],
 [1888,-11,95,703,76,657,88,567,95],
 [1889,-27,79,694,68,652,89,562,79],
 [1890,-42,65,685,59,647,89,556,65],
 [1891,-55,52,677,48,641,90,549,52],
 [1892,-68,40,668,37,633,90,541,40],
 [1893,-80,29,660,24,624,90,532,29],
 [1894,-90,18,654,8,613,90,520,18],
 [1895,-102,7,650,-8,600,90,507,7],
 [1896,-112,-3,646,-27,584,91,489,-3],
 [1897,-121,-11,644,-51,564,91,467,-11],
 [1898,-130,-20,643,-76,539,92,442,-20],
 [1899,-138,-28,644,-109,509,93,414,-28],
 [1900,-146,-36,647,-153,469,96,372,-36],
 [1901,-154,-43,652,-206,422,98,322,-43],
 [1902,-162,-51,658,-271,359,99,256,-51],
 [1903,-169,-58,665,-354,277,101,175,-58],
 [1904,-178,-66,672,-435,202,103,100,-66],
 [1905,-186,-74,680,-515,124,105,21,-74],
 [1906,-194,-82,689,-580,64,107,-41,-82],
 [1907,-202,-90,697,-643,7,108,-101,-90],
 [1908,-210,-99,706,-693,-45,109,-155,-99]]
# x, y, width and height of the opening in the rear wall
_WINDOW=[
 [1878,479,362,162,71],[1879,452,361,163,71],
 [1880,424,356,166,71],[1881,400,351,169,72],[1882,378,344,174,73],
 [1883,359,340,177,74],[1884,342,337,180,74],[1885,326,334,183,75],
 [1886,312,331,185,76],[1887,299,328,186,76],[1888,287,324,188,76],
 [1889,276,321,190,77],[1890,266,316,192,78],[1891,257,311,193,78],
 [1892,249,305,194,78],[1893,241,298,196,79],[1894,234,289,197,79],
 [1895,227,279,199,79],[1896,221,265,200,78],[1897,216,246,202,78],
 [1898,211,226,204,75],[1899,206,204,206,72],[1900,202,177,209,72],
 [1901,197,144,213,69],[1902,194,97,218,68],[1903,191,35,223,71],
 [1904,187,-28,228,72],[1905,182,-92,233,73],[1907,175,-201,240,74]]
# Left edge of mattress, cyan shirt y, right edge of second mattress,
# red blanket front edge, right corner of the rug, top of the rear pillows.
_BED=[
 [1872,673,608,783,656,882,596],
 [1873,629,582,742,634,850,570],
 [1874,578,547,712,602,830,530],
 [1875,530,508,670,578,792,498],
 [1876,477,481,633,551,762,469],
 [1877,422,460,592,532,720,447],
 [1878,367,443,563,520,689,431],
 [1879,326,435,540,511,648,424],
 [1880,300,432,513,508,618,419],
 [1881,270,429,486,507,590,416],
 [1882,244,427,463,506,568,414],
 [1883,220,426,442,505,546,413],
 [1884,201,424,424,503,528,411],
 [1885,182,422,408,502,512,409],
 [1886,165,421,392,500,498,405],
 [1887,151,418,380,497,486,403],
 [1888,137,416,369,494,474,400],
 [1889,124,413,358,490,462,397],
 [1890,110,409,348,485,452,393],
 [1891,99,404,340,481,442,388],
 [1892,88,398,332,473,434,382],
 [1893,79,391,324,465,427,376],
 [1894,70,382,316,455,419,367],
 [1895,62,370,310,442,414,354],
 [1896,54,353,304,426,409,340],
 [1897,47,332,299,405,405,321],
 [1898,41,307,294,380,402,299],
 [1899,35,277,288,350,400,271],
 [1900,29,243,283,314,398,237],
 [1901,22,196,276,268,395,193],
 [1902,16,139,270,210,390,135],
 [1903,8,73,265,143,385,69],
 [1904,0,5,260,77,380,2],
 [1905,-8,-65,254,7,375,-68],
 [1906,-16,-125,248,-53,370,-130],
 [1907,-24,-182,242,-110,365,-187]]

def front(t):
    return kf(t,_FRONT)
def rear(t):
    return kf(t,_WINDOW)
def bottom(t):
    return float(front(t)[4])
def map_back(t):
    x,y,w,h=rear(t)
    k=w/192.
    ph=h/78.
    def xy(a,b):
        return (a-266.)*k+x,(b-316.)*ph+y
    return xy

@lru_cache(1)
def moon_sprite():
    a=frame(1,0,(176,176),4)
    # An 8-unit stepped image with a cool bright face and a violet lower edge.
    g=rng(656)
    for j in range(8):
        for i in range(8):
            value=202+g.normal(0,9)
            if i==0 or j>=6:value-=44
            if i==1:value-=18
            if (i+j)%6==0:value+=11
            if (i==2 and j in (2,3,4)) or (i in (3,4) and j==5):value+=21
            box(a,i*22,j*22,i*22+22,j*22+22,pix([value-3,value+3,value+10]))
    for x,y,w,h,C in [(1,5,2,1,(159,176,199)),(3,2,2,2,(221,227,231)),
                     (5,2,1,2,(181,190,205)),(6,5,1,2,(223,224,234)),
                     (1,6,1,1,(142,156,179)),(2,6,1,1,(197,208,222)),
                     (2,1,4,1,(232,236,239)),(7,1,1,4,(205,200,217))]:
        box(a,22*x,22*y,22*(x+w),22*(y+h),pix(C))
    return a

def moon(im,t,s):
    if t<1875.5 or t>1894:return
    x,y,w,degrees=kf(t,[[1875.5,783,104,151,23],[1876,742,79,156,22],[1877,694,47,159,20],
                      [1878,635,14,163,18],[1879,583,-2,167,16],[1880,527,-13,169,13],
                      [1881,478,-20,172,11],[1882,428,-28,176,9],[1883,394,-34,178,7],
                      [1884,361,-39,181,5],[1885,336,-45,182,3],[1886,315,-51,183,2],
                      [1888,284,-62,185,1],[1890,266,-75,188,0],[1892,257,-89,191,-1],
                      [1894,255,-108,195,-2]])
    cs=np.cos(np.deg2rad(degrees));sn=np.sin(np.deg2rad(degrees))
    p=np.float32([[0,0],[w,0],[w,w],[0,w]])@np.float32([[cs,sn],[-sn,cs]])+[x,y]
    layer=warp(moon_sprite(),p,s)
    # Blue penumbra along the leading edge and warm red refraction on the far side.
    shape=layer[:,:,3]
    bound=soft(shape,s,7.)
    left=cv.subtract(shift(bound,-14*s),shape)
    right=cv.subtract(shift(bound,14*s),shape)
    im[:]=screen(im,tint(left,(31,64,78)))
    im[:]=screen(im,tint(right,(51,11,21)))
    halo=soft(layer[:,:,3],s,27.)
    im[:]=screen(im,tint(halo,(131,181,255)))
    layer[:,:,:3]=mul(layer[:,:,:3],line(t,1876,.85,1879,.985,1882,1.,1885,1.015,1891,1.024))
    layer_over(im,layer,line(t,1876,.69,1877,.89,1879,.95,1882,.9,1888,.82))
    im[:]=screen(im,tint(soft(layer[:,:,3],s,10.),(60,77,128)))

def night_her(im,t,s):
    if not 1878.5<=t<1895:return
    x,y,k,a=kf(t,[[1878.5,114,40,.912,.092],[1879,100,37,.915,.278],
                  [1880,85,34,.923,.398],[1881,74,31,.922,.663],
                  [1882,63,29,.925,.773],[1883,54,27,.931,.86],
                  [1884,45,25,.933,.881],[1886,31,22,.942,.92],
                  [1888,18,17,.949,.94],[1890,10,11,.956,.94],
                  [1892,3,5,.96,.965],[1894,-2,-1,.967,.965]])
    a0=rush_field.her()
    mask=cv.warpAffine(a0,np.float32([[k*s,0,(x-25*k)*s],[0,k*s,(y-17*k)*s]]),(720*s,720*s))
    u,v=coords(180,180)
    cols=[91.,104.,141.]+color(spot(u,v,346.,144.,222.,194.),(72,79,56))
    base=grow(byte(cols),s)
    halo=blur(mask,17.*s)
    im[:]=screen(im,tint(mul(halo,a),(29,40,65)))
    im[:]=over(im,base,mul(mask,a))
    im[:]=screen(im,tint(shift(mul(soft(mask,s,10.),a),-7*s,-9*s),(9,33,19)))
    # Narrow green and violet rims remain after sundown.
    rim=mul(soft(mask,s,8.),a)
    im[:]=screen(im,tint(cv.subtract(shift(rim,-14*s),mask),(15,41,13)))
    im[:]=screen(im,tint(cv.subtract(shift(rim,13*s),mask),(28,5,51)))
    im[:]=cv.subtract(im,tint(mul(mask,a),(8,12,11)))
    im[:]=cv.subtract(im,tint(mul(mask,a*(1.-smooth(t,1880.,1884.))),(17,27,19)))

def night_sky(t,s):
    x,y=coords(180,180)
    horizon=spot(x,y,364.,397.,184.,105.)
    v=spot(x,y,356.,158.,235.,211.)
    dark=[3.,8.,20.]+color(v,(2,9,15))+color(horizon,(8,21,36))
    return grow(byte(dark),s)

@lru_cache(6)
def timber(key,kind):
    g=rng(key)
    upright=kind=='post'
    w,h=(96,576) if upright else (720,90)
    x,y=np.meshgrid(np.arange(w,dtype='f'),np.arange(h,dtype='f'))
    if upright:
        grain=hashgrid(x,y,9.,32.,seed=key)*6.2
        grain+=hashgrid(x,y,5.,22.,seed=key+1)*3.
        grain+=hashgrid(x,y,18.,77.,seed=key+2)*3.2
        grain-=7.*fade(y,350.,576.)
        grain-=8.*(x<4.5)+4.*(x>=90)
    else:
        grain=hashgrid(x,y,42.,5.,seed=key)*1.95
        grain+=hashgrid(x,y,92.,18.,seed=key+1)*1.35
        grain+=np.sin((y+9.)*(np.pi/9))*5.23
        grain-=9.6*((y%18)<4)
        for j in range(5):
            for px in np.arange((j%2)*64+19,w,117):
                grain[j*18:(j+1)*18,px:px+4]-=8.4
        grain-=6.*fade(y,75.,89.)
    return np.float32(grain)

def board(im,t,s,x0,x1,y0,y1,key,kind):
    if y1<=0 or x0>720 or x1<=0 or y0>=720 or y1<=y0:return
    lo=max(0,round(y0*s));hi=min(720*s,round(y1*s))
    l=max(0,round(x0*s));r=min(720*s,round(x1*s))
    if hi<=lo or r<=l:return
    z=timber(key,kind)
    if kind=='post':
        c=kf(t,[[1868,111,75,44],[1869,96,59,36],[1871,91,56,36],[1874,104,63,41],
                [1876,107,63,43],[1877,101,61,40],[1878,67,43,35],[1879,45,30,31],
                [1880,43,29,29],[1881,39,26,28],[1883,39,26,27],[1887,35,23,24],
                [1890,32,21,23],[1898,33,22,23],[1904,31,20,23]])
        amount=line(t,1877,1.,1878,.72,1879,.42,1884,.4,1893,.35)
    else:
        roof=kind=='roof'
        c=kf(t,[[1867,119,80,49],[1868,127,87,50],[1871,142,88,53],[1874,165,99,54],
              [1876,163,93,53],[1877,145,82,49],[1878,105,62,40],[1879,83,52,43],
              [1880,77,52,45],[1883,73,49,44],[1886,70,47,42],[1892,70,47,42],
              [1898,70,46,42],[1901,81,53,45],[1902,83,55,46],[1903,73,47,42],[1906,58,37,32]])
        if roof:c*=line(t,1878,.986,1882,.99,1888,.978,1892,.922,1894,.882)
        amount=line(t,1876,2.35,1877,2.18,1878,1.65,1879,1.21,1882,1.,1897,.95)
    u=max(.01,(x1-x0)/z.shape[1]);v=max(.01,(y1-y0)/z.shape[0])
    tt=cv.warpAffine(z,np.float32([[u*s,0,x0*s-l],[0,v*s,y0*s-lo]]),(r-l,hi-lo),borderMode=cv.BORDER_REPLICATE)
    part=im[lo:hi,l:r]
    col=np.float32(c)+color(tt*amount,(1.,.73,.69))
    uh=(np.arange(l,r,dtype='f')/s-350.)/360.
    edge=1.-.295*uh**2*smooth(t,1874,1882) if kind!='post' else 1.
    if np.isscalar(edge):part[:]=byte(col)
    else:part[:]=byte(col*edge[None,:,None])
    if kind=='roof' and t<1880:
        # Window light runs over the front edge while the upper blocks rise.
        k=line(t,1871,.12,1874,.17,1876,.22,1879,0.)
        u,v=np.meshgrid(np.linspace(0,1,r-l,dtype='f'),np.linspace(0,1,hi-lo,dtype='f'))
        add=color(spot(u,v,.06,.82,.53,.5)*k,(198,151,65))
        part[:]=cv.add(part,byte(add))

def frame_house(im,t,s):
    left,L,R,T,B,beam,F,P=front(t)
    if t<1867:return
    board(im,t,s,P,R,F,B,726,'floor')
    if t<1869:return
    board(im,t,s,L,R,T,T+beam,723,'roof')
    board(im,t,s,left,L,T,B,721,'post')
    board(im,t,s,R,R+L-left,T,B,725,'post')

def warm(t):
    return line(t,1881,0.,1884,.045,1885,.13,1886,.32,1887,.616,
                1888,.813,1889,.94,1890,1.,1892,.996,1897,1.02,
                1899,.893,1901,.84,1903,.675,1905,.592)

def sunset(im,t,s):
    if not 1874.5<=t<1886:return
    x,y=coords()
    # The last cloud passes across the lettering and through the fading walls.
    u,v,w,h=kf(t,rush_sky._CLOUDS[3])
    u+=line(t,1875,5.,1877,32.,1878,54.,1879,88.,1880,70.,1881,63.,1883,32.)
    u-=smooth(t,1881.,1884.)*44.
    warmshot=np.float32(kf(t,[[1874,0,0,0],[1875,0,8,4],[1876,5,18,7],
                 [1877,26,29,12],[1878,17,16,10],[1879,41,17,12],
                 [1880,27,9,14],[1881,25,19,16],[1882,24,16,14],
                 [1883,8,5,5],[1884,4,2,3],[1886,0,0,0]]))
    flare=spot(x,y,248.,387.,356.,222.)*fade(y,562.,481.)
    flare+=spot(x,y,125.,392.,127.,110.)*.44
    if t>=1881:flare+=.55*spot(x,y,267,460,269,55)
    im[:]=cv.add(im,grow(byte(color(flare,warmshot)),s))
    if t>=1876.:
        amount=line(t,1876,0.,1877,.38,1878,.54,1879,1.,1880,.61,1881,0.)
        floor=fade(y,481.,571.)*(.5+fade(x,201.,381.))
        im[:]=cv.subtract(im,grow(byte(color(floor*amount,(41.,32.,9.))),s))
    if t<=1876.:return
    amount=line(t,1876,.0,1877,.53,1878,.84,1879,.95,1880,.749,1881,.318,1882,.1,1883,.055,1884,0.)
    dusk=kf(t,[[1877,255,181,71],[1878,255,154,58],[1879,253,119,62],[1880,201,66,49],
               [1881,183,82,52],[1883,139,59,32]])
    col=frame(s,0,channels=4)
    for j,px,py,pw,ph in [(3,u,v,w,h),(1,-136.,359.,235.,99.),(0,-180.,130.,242.,102.)]:
        fleck=rush_sky.cloud_sprite(j==3).copy()
        lum=fleck[:,:,1]
        fleck[:,:,:3]=tint(lum,dusk)
        stamp(col,fleck,px*s,py*s,pw*s,ph*s,1.)
    mask=col[:,:,3]
    glow=tint(soft(mask,s,21.),(69,26,9))
    layer_over(im,col,amount*.87)
    im[:]=screen(im,mul(glow,amount))
    im[:]=screen(im,grow(byte(color(spot(x,y,u+135.,268.,39.,31.)*amount,(91.,57.,34.))),s))
    if t>=1881:
        # A few silhouettes of the old skyline protrude below the baseline.
        a=1.-smooth(t,1881.,1886.)
        low=frame(s,0,channels=4)
        for d0,d1,ht in [(0,102,512),(49,204,504),(128,179,495),(113,349,513),(312,712,521),(412,680,497)]:
            off=line(t,1881,0.,1885,-88.)
            box(low,d0+off,ht,d1+off,720,pix((4,19,27)),s)
        box(low,0,533,720,720,pix((4,15,23)),s)
        layer_over(im,low,a)

def room(im,t,s):
    # Ray/box intersections between the front aperture and the back plane.
    # During the plunge these planes have different vertical speeds. The
    # ceiling becomes visible while the floor disappears behind the sill.
    if t<1877 or t>=1907:return
    left,L,R,T,B,beam,F,P=front(t)
    x0,y0,w,h=rear(t)
    U=T+beam
    a=w/192.;b=h/78.
    x,y=coords()
    X=x0-78*a;Y=y0-77*a;W=357*a;H=254*a
    # Signed depth: 0 at rear wall, 1 at jambs.
    zl=(X-x)/max(4.,X-L)
    zr=(x-X-W)/max(4.,R-X-W)
    zc=(Y-y)/max(3.,Y-U)
    zf=(y-Y-H)/max(3.,F-Y-H)
    zside=np.maximum(zl,zr)
    zup=np.maximum(zc,zf)
    z=np.clip(np.maximum(zside,zup),0.,1.)
    u=(x-X+z*(X-L))/((1.-z)*W+z*(R-L))
    v=(y-Y+z*(Y-U))/((1.-z)*H+z*(F-U))
    # The rear and side planks share the same seam heights.
    uboard=np.where(z>0,np.where(zside>zup,1.+z,u),u)
    vboard=np.where((z>0)&(zside<zup),z,v)
    xu=uboard*357.;yv=vboard*254.
    grain=hashgrid(xu,yv,42.,4.7,seed=728)*1.76
    grain+=hashgrid(xu,yv,109.,21.,seed=729)*2.6
    grain-=np.sin(yv*.311)*4.8
    grain-=31.*((yv%21.)<4.7)
    grain-=19.*(((xu+36.*np.floor(yv/21.))%113.)<5.)
    grain-=6.8*(v>.253)*(v<.27)
    # Upper boards face the camera lengthwise.
    ceil=(z>0)&(zside<zup)
    grain2=hashgrid(357.*u,148.*z,5.7,49.,seed=730)*2.2
    grain2+=hashgrid(357.*u,148.*z,19.,69.,seed=731)*2.23
    grain2-=11.*(((357.*u+11.)%22.)<3.)
    grain=np.where(ceil,grain2,grain*(1.-.63*fade(zside,.02,.41)))
    c=warm(t)
    rearwall=spot(u,v,.5,.282,.54,.49)
    near=(1.-.75*z)
    lamp=spot(u,v,.068,.134,.171,.197)+spot(u,v,.91,.118,.184,.184)
    gleam=spot(u,v,.467,.317,.302,.14)
    base=(33.,26.,23.)+color(rearwall*near,(25.,17.,15.))
    hue=spot(u,v,.44,.62,.51,.287)
    base+=color(hue*near,(10.,6.,4.))
    base+=color(near*rearwall*c,(98.,46.,7.))
    base+=color(lamp*near*c,(27.,7.,3.))
    base+=color(gleam*c,(22.,17.,7.))
    # Change the wall cladding half-way down the room at the window sill.
    base-=color((v>.265).astype('f')*near*(1.-gleam*.87),(10.,6.,3.))
    darkside=.44*(zside>0)*fade(z,.1,.76)
    darkside-=.144*fade(z,.1,.68)*(zside>0)*fade(v,.15,.69)
    base-=color(darkside*c,(39.,21.,4.))
    base-=color(spot(u,v,.035,.353,.098,.238)*c,(17.,9.,4.))
    base-=color(spot(u,v,.94,.343,.098,.159)*c,(13.,8.,5.))
    base-=color(spot(u,v,.5,.235,.51,.36)*(1.-c),(0.,5.,8.))
    base+=color(spot(u,v,.967,.48,.094,.11)*near*c,(10.,18.,23.))
    floor=(30.,20.,19.)+color(spot(u,z,.55,.12,.38,1.32),(33.,27.,20.))
    roof=(34.,23.,19.)+color(spot(u,z,.50,.19,.338,.96),(43.,24.,11.))*c
    roof+=color(spot(u,z,.53,.04,.22,.38),(19.,15.,8.))*c
    ceiling=np.where((zf>zc)[...,None],floor,roof)
    base=np.where(ceil[...,None],ceiling,base)
    base+=color(grain*(.4+.62*c),(1.,.69,.49))
    base-=color((.33*fade(z,.08,.54)+.67*fade(zside,.04,.48))*c,(12.,9.,3.))
    # Recessed shadow inside the posts and the top plank.
    side=(zside>.64)&(zside>zup)
    jamb=(19.,14.,18.)+color(hashgrid(x,y,9.,41.,seed=732),(1.8,1.4,1.2))
    jamb+=color(near,(6.,4.,2.))
    base=np.where(side[...,None],jamb,base)
    a0=line(t,1877,0.,1879,.07,1880,.149,1881,.234,1882,.32,1883,.375,
            1884,.491,1885,.62,1886,.766,1887,.916,1888,.975,1889,1.)
    alpha=a0+z*.144+.58*side+.175*ceil
    alpha=np.minimum(alpha,smooth(t,1878.,1884.5)*.84+.16*a0)
    alpha=np.maximum(alpha,(.65-1.9*fade(y,U,U+98.))*smooth(t,1877.5,1881.))
    alpha=np.maximum(alpha,(.91*side+.37*ceil)*smooth(t,1878.,1882.))
    alpha=np.maximum(alpha,(.98*side+.78*ceil)*smooth(t,1880.,1885.))
    alpha=np.maximum(alpha,a0)
    alpha=np.clip(alpha,0.,1.)
    alpha*=((x>=L-1)&(x<=R+1)&(y>=U-1)&(y<F+5))
    alpha*=1.-fade(zf,1.1,1.8)
    im[:]=over(im,grow(byte(base),s),grow(byte(alpha*255.),s))
    # Wall lamps on the back plane, with firelight independent of wall reveal.
    if t<1880:return
    xy=map_back(t)
    lampim=frame(s,0,channels=4)
    def R(a,b,d,e,C):box(lampim,*xy(a,b),*xy(d,e),pix(C),s)
    intensity=line(t,1880,.025,1881,.22,1882,.251,1884,.32,1885,.419,1886,.726,
                   1887,.938,1888,.992,1899,1.,1902,.9)
    # Separate front strip on the left flame lifts as the camera drops.
    rise=line(t,1883,0.,1893,0.,1903,18.)
    pulse=.65+np.sin((t-1889.)*1.65)*.18
    for j,xx in enumerate((217.,508.)):
        yy=262.-7.*j+rise*.22
        R(xx-1,yy-9,xx+11,yy+53,(87,44,29))
        R(xx-5,yy,xx+5,yy+42,(130,60,21))
        R(xx-5,yy,xx+1,yy+37,(153,71,19))
        if j==0:
            R(xx-5,yy-36-rise,xx+5,yy-5,(209,126,19))
            R(xx-3,yy-28-rise,xx+3,yy+8,(255,151,5))
        R(xx-11,yy-11,xx+12,yy+12,(222,134,14))
        R(xx-9,yy-10,xx+6,yy+10,(247,176,27))
        R(xx-9,yy-3,xx+1,yy+10,(248,198,39))
        R(xx+5,yy+4,xx+10,yy+11,(237,141,13))
        R(xx-8,yy-8,xx-3,yy-2,(251,192,35))
    # A slender glazed slit in the right wall.
    wx,wy=xy(614.,312.)
    wx=.715*wx+.285*(front(t)[2]-71.)
    lineh=h*1.08
    box(lampim,wx-4,wy,wx+5,wy+lineh,pix((38,25,23)),s)
    box(lampim,wx-1.4,wy+3,wx+1.8,wy+lineh-3,pix((101,96,110)),s)
    for d in [0.,.089,.94]:
        box(lampim,wx-1.8,wy+d*lineh,wx+3.3,wy+d*lineh+4.3,pix((104,128,149)),s)
    layer_over(im,lampim,intensity)
    glow=spot(x,y,*xy(217,257),25.,28.)+spot(x,y,*xy(507,254),26.,30.)
    glow+=.53*(spot(x,y,*xy(217,257),62.,73.)+spot(x,y,*xy(507,254),68.,67.))
    lampglow=color(intensity*(pulse*.24+.72)*glow,(85.,31.,5.))
    im[:]=screen(im,grow(byte(lampglow),s))

def glass(im,t,s):
    if t<1880 or t>=1905:return
    x,y,w,h=rear(t)
    xy=map_back(t)
    strength=line(t,1880,.07,1881,.48,1882,.659,1883,.846,1884,.935,1886,.982,1887,1.)
    # The letter's moving verticals are visible through the glass. These
    # positions belong to the sky plane, independent of the wooden window.
    u1,u2,u3=kf(t,[
        [1880,405,440,494],[1881,364,408,476],[1882,348,395,467],
        [1883,340,389,457],[1884,332,383,450],[1885,324,373,444],
        [1886,317,367,438],[1887,311,363,435],[1888,304,358,437],
        [1889,300,353,435],[1890,296,348,433],[1891,288,345,429],
        [1892,282,341,426],[1893,287,339,422],[1894,283,337,419],
        [1895,281,335,414],[1896,280,332,412],[1897,278,331,407],
        [1898,277,329,404],[1899,276,328,402],[1900,275,327,400],
        [1901,275,327,398],[1902,275,327,398],[1904,274,326,396]])
    phi=line(t,1880,.89,1882,1.,1887,1.015,1890,1.,1894,1.04,1897,.964,
             1900,.931,1902,.922,1904,.853)
    gl=frame(s,0,channels=4)
    wood=warm(t)
    c=rgb(mix((97,113,145),(192,180,157),wood))
    box(gl,x,y,x+w,y+h,pix(c),s)
    # Night sky seen through the glazing.
    for i in range(49):
        px=x+(i+.5)*w/49
        col=np.array([14.,33.,68.])
        col+=np.exp(-.5*((px-u2-6.)/16.)**2)*np.array([36.,20.,65.])
        col+=np.exp(-.5*((px-u3-44.)/19.)**2)*np.array([38.,28.,52.])
        col+=np.exp(-.5*((px-u1+3.)/22.)**2)*np.array([19.,42.,21.])
        col+=np.exp(-.5*((px-u3+11.)/20.)**2)*np.array([2.,39.,14.])
        col+=np.exp(-.5*((px-u1+71.)/14.)**2)*np.array([29.,24.,55.])
        box(gl,x+i*w/49,y+3,x+(i+1)*w/49,y+h-3,pix(col*phi),s)
    yc=y+h*.5
    L=x+9.;R=x+w-9.
    import zh
    m=frame(s,0,channels=1)
    zh.center(m,'她',(u2+15)*s,(yc+max(0,t-1892)*6)*s,116*s,108*s)
    m[:round((y+3)*s)]=0
    m[max(0,round((y+h-3)*s)):]=0
    m[:,:round((x+4)*s)]=0
    m[:,round((x+w-4)*s):]=0
    gl[:]=over(gl,np.full_like(gl,pix(np.array([181,199,223])*phi)),cv.merge([m]*4))
    # Lit reveal, trim and glass specks.
    trim=line(t,1880,.38,1882,.515,1885,.774,1889,1.,1895,1.,1901,.935)
    for a,b,d,e,cc in [
        (266,316,276,395,(191,186,167)),(447,315,459,395,(175,167,155)),
        (274,316,449,326,(184,181,170)),(274,387,450,394,(187,191,182)),
        (276,325,446,327,(125,149,165)),(445,326,448,385,(178,179,190))]:
        box(gl,*xy(a,b),*xy(d,e),pix(np.array(cc)*trim),s)
    # Faceted highlights in each pane. Bright over the blue, dark over white.
    for ax,ay,w0 in [(286,337,9),(295,347,9),(384,336,9),(393,347,8),
                    (388,326,8),(420,370,8),(330,371,7)]:
        px,py=xy(ax,ay)
        light=u1+1.<px+w0*.5<u2 or u3<px+w0*.5<u3+39
        highlight=(156,169,181) if light else (193,210,214)
        box(gl,px,py,px+w0,py+w0,pix(highlight),s)
    layer_over(im,gl,strength)
    x1,y1=coords(180,180)
    glint=spot(x1,y1,x+w*.5,y+h*.49,w*.56,h*.48)
    im[:]=screen(im,grow(byte(color(glint*strength,(13.,15.,17.))),s))

def furniture(im,t,s):
    if t<1880 or t>1905.5:return
    a=line(t,1880,.03,1881,.215,1882,.342,1883,.486,1884,.625,1885,.785,1886,.889,1887,.966,1888,1.)
    heat=warm(t)
    j=map_back(t)
    start_x,start_y,ww,hh=rear(t)
    def xy(u,v):
        px,py=j(u,v)
        # Objects in front of the glazing show increasing parallax as the
        # camera descends. Account for the second depth plane at the stove.
        py-=smooth(t,1893.,1905.)*(18.+(v-315.)*.014)
        px+=line(t,1881,6.,1886,1.,1890,0.,1896,-2.,1904,-5.)
        return px,py
    lay=frame(s,0,channels=4)
    def C(c):
        return pix(mix(np.array(c)*np.array([.41,.52,.835])+[2,4,13],c,heat))
    def R(x0,y0,x1,y1,c):box(lay,*xy(x0,y0),*xy(x1,y1),C(c),s)
    def P(p,c):poly(lay,[xy(x,y) for x,y in p],C(c),s)
    # Gold chest, lid and raised clasp.
    R(267,397,471,494,(31,23,20))
    R(272,411,462,488,(75,45,24))
    for z,wid,c in [(416,13,(132,77,28)),(423,19,(108,65,29)),
                    (436,9,(97,57,30)),(443,8,(40,24,19)),
                    (451,15,(86,51,25)),(461,15,(81,48,23)),
                    (475,10,(73,46,25))]:
        R(273,z,461,z+wid,c)
    R(461,410,470,493,(38,27,23))
    R(276,415,461,424,(44,30,25))
    P([(271,416),(285,396),(452,396),(462,416)],(124,70,31))
    P([(288,411),(292,404),(452,404),(457,411)],(148,83,35))
    R(400,435,416,461,(65,46,46))
    R(402,435,414,456,(84,73,91))
    R(402,435,414,440,(104,87,104))
    R(403,446,409,454,(87,75,86))
    R(411,442,416,456,(65,51,65))
    # Tool bench occupying the low block of the right-hand stack.
    R(468,388,572,494,(26,17,20))
    P([(456,391),(476,398),(476,493),(456,487)],(33,24,24))
    R(480,392,517,491,(63,46,31))
    R(481,400,515,432,(89,66,43))
    R(483,423,516,446,(77,55,32))
    R(482,447,517,462,(66,48,31))
    R(482,464,515,469,(55,40,29))
    R(483,476,515,487,(53,40,31))
    R(526,401,565,491,(50,36,27))
    R(529,403,566,420,(78,55,36))
    R(538,420,565,432,(29,19,19))
    R(533,427,543,454,(64,53,48))
    R(547,423,560,436,(23,19,19))
    R(541,434,545,453,(105,82,56))
    R(537,438,545,445,(71,64,71))
    R(552,440,558,473,(56,49,60))
    R(549,440,563,450,(68,64,75))
    # Stone stove. Both apertures have stepped block edges.
    P([(456,317),(472,311),(572,311),(572,403),(474,403),(456,394)],(49,33,40))
    P([(456,317),(475,314),(475,399),(456,394)],(86,61,70))
    P([(460,320),(470,317),(470,396),(460,392)],(98,74,84))
    R(475,314,568,399,(67,49,62))
    R(481,321,563,392,(83,59,72))
    R(492,322,558,395,(91,68,78))
    R(484,327,510,343,(92,65,79))
    R(482,347,495,374,(101,72,83))
    R(489,359,536,377,(100,76,88))
    R(482,376,518,390,(93,72,79))
    R(512,358,556,366,(94,68,80))
    R(551,354,564,385,(88,70,83))
    R(533,317,565,334,(81,62,77))
    R(536,377,556,390,(73,54,67))
    for x,y,d,e in [(490,344,554,356),(492,339,551,348),(501,331,545,340),
                    (512,368,534,377),(501,375,545,387),(492,385,553,402),
                    (508,391,544,409)]:
        R(x,y,d,e,(38,23,34))
    R(489,345,492,357,(60,43,53))
    R(480,397,564,402,(29,17,28))
    P([(468,317),(479,311),(571,311),(564,318)],(71,50,62))
    layer_over(im,lay,a)
    # Soft reflection under the glass.
    x,y=coords(180,180)
    glint=spot(x,y,*xy(302,401),57.,27.)*heat
    im[:]=screen(im,grow(byte(color(glint*a,(29.,18.,10.))),s))

def bed(im,t,s):
    if not 1872<=t<1906:return
    l,Y,r,D,rug,pillow=kf(t,_BED)
    left,L,R,T,B,beam,F,P=front(t)
    ray=(r-l)/238.
    deep=(D-Y)/76.
    # The front and back of the mattresses project to different scales.
    # Their depth collapses as the camera approaches the level of the beds.
    def xy(x,y):
        xx=l+(x-110.)*ray
        if y<409:yy=lerp(pillow,Y,(y-393)/16)
        else:yy=Y+(y-409.)*deep
        return xx,yy
    day=1.-smooth(t,1877.,1879.5)
    flame=warm(t)
    strength=line(t,1872,.73,1874,.9,1875,.965,1876,.988,1877,1.)
    night=np.float32([80.,16.,22.])
    fshadow=1.-.39*smooth(t,1900.,1903.)
    lay=frame(s,0,channels=4)
    def C(c):
        # Warm bounce from the setting sun falls away in two frames.
        sun=np.array(c)*[1.15,1.15,1.07]+np.array([21.,8.,-3.])
        return pix(mix(c,sun,day)*fshadow)
    def R0(x0,y0,x1,y1,c):
        box(lay,*xy(x0,y0),*xy(x1,y1),C(c),s)
    def P0(p,c):
        poly(lay,[xy(x,y) for x,y in p],C(c),s)
    # A floor-length crimson rug follows the sill, separately from the bed.
    if t>=1874:
        rug_base=line(t,1874,642.,1875,624.,1876,609.,1877,596.,1878,589.,
                      1879,580.,1880,580.,1881,581.,1882,580.)
        if t>=1882:rug_base=F
        rug_back=min(rug_base-4.,D+6.)
        rug_left=l+line(t,1874,-19.,1879,-29.,1887,-44.,1896,-60.,1903,-48.)
        q=[(rug_left+43.,rug_back),(rug-37.,rug_back),(rug,rug_base),(rug_left,rug_base)]
        col=np.array([59,13,17])
        low=frame(s,0,channels=4)
        poly(low,q,pix(mix(col,[157,45,8],day)*fshadow),s)
        poly(low,[(rug_left,rug_base),(rug,rug_base),(rug-4,rug_base-8),(rug_left+6,rug_base-8)],
             pix(mix((43,8,11),(115,39,7),day)*fshadow),s)
        layer_over(im,low,line(t,1874,.11,1877,.54,1878,.66,1879,.87,1880,.96,1881,1.))
    # Shared dark timber support with individual block feet.
    R0(111,479,344,498,(49,34,22))
    R0(112,486,343,493,(52,39,27))
    for x0,x1 in ((112,129),(210,225),(227,246),(326,344)):
        R0(x0,488,x1,520,(52,39,29))
        R0(x0+2,494,x1-6,515,(59,43,30))
        R0(x1-6,496,x1,521,(46,34,27))
    # Small shadows beneath the blankets, in the gap above the legs.
    R0(128,495,210,505,(32,16,15))
    R0(246,495,326,505,(35,15,16))
    red=kf(t,[[1875,117,40,7],[1877,118,43,15],[1878,82,39,25],[1879,76,28,29],
              [1880,67,19,28],[1882,58,16,23],[1885,67,14,20],[1888,80,16,22],
              [1895,80,16,22],[1900,77,16,22],[1904,29,12,18]])
    P0([(110,446),(169,407),(350,407),(348,446)],red*[1.4,1.6,1.63])
    R0(110,441,348,485,red)
    R0(110,477,347,485,red*[.855,.848,.903])
    R0(109,449,225,479,red*[.88,.862,.93])
    R0(224,449,228,482,(59,12,16))
    R0(245,451,309,463,red*[.75,.8,.76])
    # Left pillow and dark hair, right pillow struck by lamplight.
    R0(157,404,235,419,mix((62,42,47),(117,84,72),flame))
    R0(171,396,233,410,(87,26,24))
    R0(174,393,225,398,mix((82,32,34),(186,99,72),flame))
    R0(176,397,225,409,mix((57,15,20),(95,32,26),flame))
    R0(225,396,232,409,(173,65,45))
    R0(274,406,353,420,mix((95,61,60),(182,120,89),flame))
    R0(281,396,340,411,mix((103,44,44),(236,148,99),flame))
    R0(285,393,336,398,mix((131,62,55),(255,220,157),flame))
    R0(287,399,332,407,mix((81,37,44),(214,112,78),flame))
    # Cyan torso, warm brown block hand, and foreshortened blue trousers.
    shirt=kf(t,[[1875,30,123,155],[1877,24,130,173],[1879,22,101,134],
                 [1882,28,93,117],[1885,27,112,143],[1888,25,139,171],
                 [1891,34,133,159],[1895,27,119,145],[1898,26,97,125],[1903,24,67,93]])
    hand=kf(t,[[1876,134,54,32],[1878,111,45,41],[1879,101,45,46],[1883,124,54,50],
               [1887,155,79,64],[1890,133,58,44],[1896,113,49,37],[1903,101,47,42]])
    P0([(111,421),(142,410),(175,410),(151,422)],hand*.74)
    P0([(125,422),(169,409),(250,409),(208,424)],shirt)
    P0([(152,419),(178,415),(222,415),(205,421)],shirt*.756)
    P0([(202,420),(220,413),(243,413),(235,420)],hand*[1.36,1.59,1.49])
    R0(201,420,239,442,hand)
    P0([(235,420),(243,413),(248,433),(240,442)],hand*[1.4,1.4,1.42])
    R0(208,435,241,442,hand*.829)
    P0([(111,427),(150,419),(213,419),(179,428)],(24,46,119))
    P0([(177,427),(209,419),(205,441),(180,454)],(35,27,84))
    P0([(112,426),(179,427),(180,454),(113,454)],(20,10,27))
    R0(118,431,175,451,(17,10,23))
    # Second sleeper, set a little higher against the reflected glass.
    cap=kf(t,[[1876,123,91,70],[1879,85,83,79],[1883,109,85,86],[1886,154,135,109],
              [1889,189,167,127],[1894,179,162,123],[1898,155,117,92],[1904,113,95,83]])
    arm=mix((117,64,68),(213,123,101),flame)
    P0([(244,425),(259,415),(277,409),(354,409),(344,426)],cap)
    R0(301,416,340,441,cap*[.596,.594,.54])
    R0(316,413,335,432,cap*[.7,.75,.54])
    R0(330,414,351,441,arm)
    P0([(329,415),(338,409),(355,409),(350,416)],arm*[1.14,1.24,1.124])
    P0([(348,417),(355,409),(354,435),(349,441)],arm*[1.172,1.418,1.32])
    P0([(246,424),(269,417),(324,417),(315,427)],(129,79,76))
    P0([(313,426),(325,417),(326,441),(318,454)],(91,51,55))
    P0([(246,426),(316,427),(318,455),(250,455)],(33,17,25))
    R0(254,431,312,450,(29,15,22))
    R0(251,451,318,455,(38,18,25))
    feet=max(0,int((D-1)*s))
    if feet<len(lay):
        lay[feet:]=mul(lay[feet:],line(t,1872,.23,1877,.365,1879,.418,1881,.74,1886,.91))
    layer_over(im,lay,strength)
    if t>=1881:
        x,y=coords(180,180)
        m=spot(x,y,*xy(313,405),45.,13.)*flame
        glint=color(m,(77.,62.,43.))
        im[:]=screen(im,grow(byte(glint),s))

def cabin(im,t,s):
    if t<1867 or t>1907.5:return
    if t>=1877:
        room(im,t,s)
        glass(im,t,s)
        furniture(im,t,s)
    bed(im,t,s)
    frame_house(im,t,s)
