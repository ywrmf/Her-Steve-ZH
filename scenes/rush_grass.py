"""Sliding meadow with distinct low runners, fanned clumps and a band of tufts.
Each group is rooted in the pasture. The nearer shoots flatten out the least.
"""
from scenes.rush_paint import *

# x, depth, nominal width and height, shade density, growth habit
_GROWTH=(
 (-139,77,129,55,.848,1),(-112,164,159,76,.721,1),(-83,39,69,21,.19,0),
 (22,120,123,53,.763,1),(54,45,136,21,.297,0),(104,175,157,71,.638,1),
 (202,50,277,31,.959,0),(265,48,119,39,.971,2),(213,123,143,43,.463,1),
 (322,151,137,24,.254,0),(389,111,137,59,.713,1),(477,47,99,29,.537,1),
 (499,93,93,25,.343,0),(518,135,102,24,.153,0),(589,171,164,66,.84,1),
 (652,76,121,49,.934,1),(730,158,146,61,.801,2),(730,24,181,19,.57,0),
 (816,71,100,38,.573,1),(917,43,92,19,.41,0),(985,139,133,56,.67,1),
 (1034,48,216,31,.579,0),(1096,86,89,32,.431,1),(1168,136,121,38,.581,1),
 (1224,59,188,28,.437,0),(1270,168,143,51,.671,2),(1411,47,134,33,.46,0))
_MARGIN=301

def blades(seed,style):
    """A clump includes a shared ground shadow and independently bent blades."""
    g=rng(817+seed)
    span=42 if style==0 else 23
    a=frame(1,0,(span+3,16),1)
    box(a,1,11,span+1,13,128)
    box(a,3,10,span,12,159)
    box(a,5,12,span-3,14,98)
    for i in range(1,span-1,2):
        d=2.*i/span-1.
        h=int(round((1.-abs(d)**1.65)*g.uniform(3.,10.1)))
        if style==1:
            h=int(round(np.interp(abs(d),[0.,.21,.41,.63,.82,1.],[12.,3.,9.,2.,5.,1.])))
            h+=int(g.integers(0,2))
        if style==2:h=round(h*(1.-.45*d))
        w=1+int(g.random()<.61)
        v=int(g.integers(136,229))
        bend=int(np.sign(d)) if (style==1 or g.random()<.43) else 0
        if h<=1:continue
        h=min(12,h)
        mid=12-h//2
        box(a,i+1,mid,i+w+1,13,v)
        box(a,i+bend+1,12-h,i+bend+w+1,mid+1,v)
        if h>6:
            box(a,i+bend+1,12-h,i+bend+w+1,14-h,min(255,int(v*1.12)))
        if g.random()>.56:
            box(a,i+1,12,i+w+1,int(g.integers(14,17)),max(30,v-69))
    if style==1:
        box(a,span//2+1,1,span//2+3,13,197)
        box(a,4,10,span-1,13,169)
        box(a,2,11,span,13,165)
        box(a,6,13,7,16,128)
        box(a,14,12,15,15,127)
    elif style==0:
        box(a,5,10,span-2,14,171)
    else:
        box(a,6,5,8,13,172)
        box(a,8,8,12,14,198)
    return a

@lru_cache(1)
def pasture():
    shade=frame(1,0,(1824,282),1)
    g=rng(2915)
    # Long, low marks on the distant shelf are briefer and fainter.
    for i in range(845):
        x=int(g.integers(0,1810))
        y=int(g.integers(5,275))
        w=int(g.integers(4,16))
        h=int(g.integers(2,8))
        v=int(g.integers(4,41))
        if i%5==0:
            w*=2
            h=max(2,h//2)
        box(shade,x,y,x+w,y+h,v)
        if i%6==0:box(shade,x+w,y+h*.6,x+w*1.9,y+h*1.6,int(v*.82))
    for i,(x,y,w,h,density,style) in enumerate(_GROWTH):
        a=mul(size(blades(i,style),w,h,cv.INTER_NEAREST),density)
        place(shade,a,x+_MARGIN-w*.5,y-h*.815,method='max')
    return shade

def project(t,s,w,h,x0,sc):
    rise=line(t,1849.,.78,1851.,.845,1854.,.916,1857.,.982,1860.,1.,1866.,1.,1872.,1.014)
    sx=sc*rise
    shift=line(t,1849.,-2.,1851.,-8.,1854.,-5.,1856.,-4.,1860.,-2.,1864.,0.,1869.,4.,1871.,-1.,1874.,-5.)
    ty=line(t,1849.,-2.,1851.,1.,1854.,-1.,1857.,.5,1861.,3.,1868.,.6,1874.,2.)
    transform=np.float32([[sx*s,0.,(x0+shift-(415.+_MARGIN)*sx)*s],[0.,sc*s,ty*s]])
    grass=cv.warpAffine(pasture(),transform,(w,h),flags=cv.INTER_LINEAR)
    if t<1858.:
        grass=motion_blur(grass,.47*s,line(t,1849.,4.8,1852.,4.2,1855.,3.2,1858.,0.)*s)
    return grass

