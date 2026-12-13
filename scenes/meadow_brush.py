"""Painting primitives for strokes, foliage, oil dabs and translucent glazes."""
from curves import *

def hue(txt):
    if isinstance(txt,str):
        return tuple(bytes.fromhex(txt))
    return rgb(txt)

def grade(col,amount=0,tint=(0,0,0)):
    return rgb(np.asarray(hue(col))+amount+np.array(tint))

def sfumato(im,s,seed,scales):
    """Displace fine edges by a brush-scale random field."""
    h,w=im.shape[:2]
    y,x=np.mgrid[:h,:w].astype('f')
    for j,(length,a) in enumerate(scales):
        x+=noise2d((w,h),s*length,seed+2*j)*(a*s)
        y+=noise2d((w,h),s*length,seed+2*j+1)*(a*s)
    return cv.remap(im,x,y,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)

def tooth(im,s,seed,scales):
    h,w=im.shape[:2]
    n=np.zeros((h,w),np.float32)
    for j,(length,a) in enumerate(scales):
        n+=noise2d((w,h),s*length,seed+j)*a
    return cv.add(im,alpha3(n.astype(np.int16)),dtype=cv.CV_8U)

def daub(dst,s,x,y,rx,ry,angle,col):
    cv.ellipse(dst,(round(x*s*16),round(y*s*16)),(round(rx*s*16),round(ry*s*16)),angle,0,360,hue(col),-1,cv.LINE_AA,4)

def glow(dst,s,x,y,rx,ry,color,density=1.,edge=.5):
    """One softly blended oval dab in paint coordinates."""
    h,w=dst.shape[:2]
    l,b=max(0,int((x-rx)*s)),max(0,int((y-ry)*s))
    r,t=min(w,int((x+rx)*s)+1),min(h,int((y+ry)*s)+1)
    if b>=t or l>=r:return
    u=(np.arange(l,r,dtype='f')+.5-x*s)/(rx*s)
    v=(np.arange(b,t,dtype='f')+.5-y*s)/(ry*s)
    alpha=np.clip((1-(u**2+v[:,None]**2))/edge,0.,1.)
    alpha=density*alpha*alpha*(3-2*alpha)
    target=dst[b:t,l:r]
    target[:]=((1-alpha[...,None])*target+alpha[...,None]*np.asarray(hue(color),np.float32)).astype(np.uint8)

def filbert(dst,s,seed,N,w,h,painterly=1):
    """Dry brush broken strokes in the local pigment."""
    g=rng(seed)
    copy=dst.copy()
    for _ in range(N):
        x,y=g.uniform(0,w),g.uniform(0,h)
        r=g.uniform(1,5)
        col=grade(copy[int(y*s),int(x*s)],g.normal(0,10),g.normal(0,[9,6,5],3))
        daub(copy,s,x,y,r,r*g.uniform(.22,.7),g.uniform(-62,60),col)
    return over(dst,copy,painterly)

def transparent(im):
    """Convert paint on black to a premultiplied plate. No black pigment used."""
    a=cv.inRange(im,(0,0,0),(0,0,0))
    return cv.merge((*cv.split(im),255-a))

def grass(dst,s,g,x,y,length,lean,dark,mid,lit,weight=1):
    """One curved grass blade, with a shaded fold and gilt vein."""
    r=length*weight*.11
    top=np.array([x+lean,y-length])
    foot=np.array([x,y])
    t=np.arange(9)[:,None]/8
    vec=top-foot
    norm=np.array([-vec[1],vec[0]])
    norm=norm/(np.linalg.norm(norm)+1.e-6)
    bend=g.uniform(-.3,.2)*length
    p=foot+t*vec+norm*np.sin(t*3.14)*bend
    wing=norm*r*np.sin(t*math.pi)
    poly(dst,np.vstack((p+wing,(p-wing)[::-1])),hue(dark),s)
    poly(dst,np.vstack((p,(p-wing*.86)[::-1])),hue(mid),s)
    if length>18:path(dst,p[1:-1],hue(lit),max(.4,weight*.8),s)

def calyx(dst,s,x,y,r,c,g,n=9,ratio=.66,density=1.):
    """A small impasto bloom, used in the middle distance."""
    for j in range(n):
        ang=2*math.pi*j/n
        xx=x+.63*r*math.cos(ang)
        yy=y+.63*r*ratio*math.sin(ang)
        color=grade(c,g.uniform(-20,20)-6*math.sin(ang))
        daub(dst,s,xx,yy,r*g.uniform(.3,.56),r*ratio*g.uniform(.25,.47),math.degrees(ang),color)
    daub(dst,s,x,y,r*.52,r*.44*ratio,0,grade(c,-14))
    if density>.3:
        daub(dst,s,x,y,r*.17,r*.17*ratio,0,grade(c,-44))
        for _ in range(int(r*.24*density)):
            daub(dst,s,x+g.uniform(-r*.58,r*.58),y+g.uniform(-r*.29,r*.29),.9,.43,0,grade(c,25,(0,8,0)))

