"""Cracks, ember halos and small pieces swept off the backlit figure."""
from gfx import *
from scenes.burn_chips import DRAWINGS
KEYS=np.array(list(DRAWINGS))
X0=240;Y0=344;W=327;H=417
def scatter(wh,radii,seed):
    v=0
    for i,(x,y,d) in enumerate(radii):v=v+noise2d(wh,(x,y),seed+21*i)*d
    return v
@lru_cache(6)
def breakup(key):
    # Work in a plane with the figure frozen at its pose on this drawing.
    k=2; w=W*k;h=H*k
    rim,cuts,flakes,sparks=DRAWINGS[key]
    a=frame(k,0,(W,H),1)
    if rim:
        points=np.array(rim).reshape(-1,2)-[X0,Y0]
        poly(a,np.vstack([[0,0],[0,points[0,1]],points,[W,points[-1,1]],[W,0]]),255,k,False)
    elif key<1492:a[:]=255
    for shapes,c in ((cuts,0),(flakes,255)):
        for x,y,rx,ry,*angle in shapes:
            cv.ellipse(a,(round(k*(x-X0)),round(k*(y-Y0))),(max(1,round(k*rx)),max(1,round(k*ry))),
                       angle[0] if angle else 0,0.,360.,c,-1)
    seed=key*100+57
    z=frame(k,0,(W,H),1)
    for x,y,rx,ry,power in sparks:
        cv.ellipse(z,(round(k*(x-X0)),round(k*(y-Y0))),(round(k*rx),round(k*ry)),11.,0.,360.,round(255.*power),-1)
    if key>=1390:
        inside=cv.distanceTransform(a,cv.DIST_L2,3)
        outside=cv.distanceTransform(255-a,cv.DIST_L2,3)
        d=(inside-outside)/k
        # Anisotropic turbulence. The long vertical lobes break into shorter
        # grains at the ends of the figure and the edges of every hole.
        noise=scatter((w,h),[(12,21,2.6),(5,12,2.1),(4,5,1.52),(2,3,1.14),(1.35,1.65,.71)],seed)
        amplitude=line(key,1390,.44,1394,.66,1398,.93,1405,.81,1425,.82,1455,.78,1473,.72,1480,.56,1492,.53)
        front=d+noise*np.float32(amplitude)
        m=np.clip(.5+front*.57,0,1)
        haze=np.clip(1.-np.abs(front)/17.,0.,1.)**2
        glow=np.clip(.15+noise2d((w,h),(5,9),seed+85)*.28,0.,.64)
        opacity=np.clip(m*(1.-haze*glow),0.,1.)
        # Isolated flecks of pigment veil the bright opening near the rim.
        pigment=np.clip((noise2d((w,h),(3,6),seed+40)-.38)*.27,0.,.45)
        vapor=np.exp(-np.abs(front)*.125)*pigment
        opacity=np.minimum(1.,opacity+vapor*(1.-opacity))
        if key>=1477:
            # Speckled light penetrates the shrinking face. A few fine glints
            # cross the sleeves on a separate plane from the moving silhouette.
            x=(np.arange(w,dtype='f')/k+X0)[None,:]
            y=(np.arange(h,dtype='f')/k+Y0)[:,None]
            veil=np.float32(line(key,1458,.04,1468,.12,1473,.24,1477,.30,1484,.39,1489,.56,1495,.46))
            out=np.clip((np.abs(x-363.)-16.)/39.,.0,1.)
            fog=np.clip(noise2d((w,h),(3.1,6.4),seed+722)+.32,0.,2.2)
            irr=.012+.13*out+.67*np.exp(-np.abs(front)*.18)
            opacity*=np.clip(1.-veil*irr*fog,.22,1.)
            scatter_light=np.exp(-np.abs(front)*.13)*np.clip(noise2d((w,h),(3.,4.),seed+610)+.29,0.,1.7)
            opacity+=scatter_light*(1.-opacity)*.138
        a=np.uint8(np.round(opacity*255))
        a=blur(a,k*line(key,1390,.91,1398,.74,1418,.61,1444,.57,1465,.68,1478,.98,1484,1.31,1489,2.12,1499,2.81))
    if sparks:
        v=scatter((w,h),[(14,25,.42),(6,8,.24),(1.8,3,.18)],seed+177)
        rim=np.uint8(np.clip(z.astype('f')*(.52+v),0,209))
        a=cv.multiply(a,255-blur(rim,k*1.34),scale=1./255)
    return a
def erode(t,s,alpha,base,dx,dy):
    if t<1383:return alpha,base
    n=int(KEYS[np.searchsorted(KEYS,t,side='right')-1])
    if n>=1510:
        return np.zeros_like(alpha),np.zeros_like(base)
    drawing=breakup(n)
    # Follow the actor between holds. Scale about the shoulders in perspective.
    x0,y0,r0,l0,b0,*_=at(n,'burn/man')
    x,y,r,l,b,*_=at(t,'burn/man')
    sx=(r-x)/(r0-x0)
    sy=np.interp(n,[1380,1405,1430,1473,1495],[.0046,.0041,.0037,.0036,.0024])
    sy=1.-sy*(t-n)
    left=x+(X0-x0)*sx
    top=b+(Y0-b0)*sy
    M=np.float32([[sx*s*.5,0.,(left-dx)*s],[0.,sy*s*.5,(top-dy)*s]])
    alive=cv.warpAffine(drawing,M,alpha.shape[::-1],borderMode=cv.BORDER_REPLICATE)
    if n<=1477:alpha,base=flecks(alpha,base,n,s,M)
    v=line(t,1480,1.,1485,.96,1488,.93,1491,.9,1492,.62,1493,.55,1495,.65,
           1497,.56,1499,.48,1502,.37,1503,.33,1505,.21,1506,.192,1507,.04,1510,0.)
    if v<1.:alive=mul(alive,v)
    return (cv.multiply(alpha,alive,scale=1./255),cv.multiply(base,alpha3(alive),scale=1./255))
@lru_cache(5)
def edgegrain(key):
    """A rim of fine translucent specks on the sleeves and trouser hems."""
    seed=2441+key*137
    # Turbulence in body coordinates remains attached during a held drawing.
    a=scatter((W,H),[(3.4,6.8,.62),(1.3,1.75,.62),(.7,.89,.39)],seed)
    b=scatter((W,H),[(5.,8.,.66),(1.,1.7,.44)],seed+1)
    p=np.clip(a-.25,0,2.)*.46
    v=np.arange(H,dtype='f')+Y0
    height=line(key,1383,628,1394,580,1405,535,1424,529,1445,498,1469,460)
    g=np.clip((v-height+56)/115.,0.,1.)[:,None]
    return cv.merge([a*g,b*g,p*g])
def flecks(alpha,base,n,s,M):
    z=edgegrain(n)
    h,w=alpha.shape
    u=M.copy();u[:,:2]*=2.
    waves=cv.warpAffine(z,u,(w,h),borderMode=cv.BORDER_REPLICATE)
    dx,dy,p=cv.split(waves)
    v=np.float32(line(n,1383,.08,1394,.84,1405,1.,1422,.68,1447,.72,1465,.57,1480,.28)*s*.46)
    ax=np.arange(w,dtype='f')[None,:]+dx*v
    ay=np.arange(h,dtype='f')[:,None]+dy*v*.7
    alpha=cv.remap(alpha,ax,ay,cv.INTER_LINEAR)
    base=cv.remap(base,ax,ay,cv.INTER_LINEAR)
    # Some gaps catch sharp highlights before they reach the outside edge.
    q=3*s
    inside=cv.erode(alpha,np.ones((4*q+1,2*q+1),'uint8'))
    border=cv.subtract(alpha,inside).astype('f')
    strength=np.float32(line(n,1383,.04,1394,.18,1405,.24,1420,.18,1435,.15,1454,.12,1469,.1))
    veil=np.uint8(np.clip((border+.038*alpha)*p*strength,0,82))
    alpha=cv.subtract(alpha,veil)
    return alpha,cv.multiply(base,alpha3(255-veil),scale=1./255)
