"""Tools for the painted planes in the running shot.

Plate is an editable local surface. A world pixel means a 720-space unit at
the chosen key view. For a floor, the fourth entry of camera() gives a depth
slope. Foliage planes use a fixed distance, with distinct parallax per plane.
RGBA plates are premultiplied, including the interpolated contours.
"""
from gfx import *

def col(c):
    if isinstance(c,str):return tuple(bytes.fromhex(c.removeprefix('#')))
    return rgb(c)

def vec(c):return np.float32(col(c))
def mask8(x):return np.uint8(np.clip(x*255.+.5,0,255))
def limit(x):return np.clip(x,0.,1.)
def fade(x,l,r):
    a=limit((x-l)/(r-l))
    return a*a*(3-2*a)
def hline(x,pts):return np.interp(x,pts[::2],pts[1::2]).astype('f')
def afield(x,rows):
    rows=np.asarray(rows)
    return np.stack([np.interp(x,rows[:,0],v)for v in rows[:,1:].T],axis=-1).astype('f')

def swatch(x,*pairs):
    points=np.array(pairs[::2])
    colors=np.float32([col(c)for c in pairs[1::2]])
    return np.stack([np.interp(x,points,v) for v in colors.T],axis=-1).astype('f')
def rolloff(xx,yy,cx,cy,rx,ry=0):
    return np.exp(-np.square((xx-cx)/rx)-np.square((yy-cy)/(ry or rx)))
def sun(xx,yy,cx,cy,rx,ry=0):
    return 1/(1.+np.square((xx-cx)/rx)+np.square((yy-cy)/(ry or rx)))

def camera(mag=1,x=0,y=0,slope=0,center=(360,440),tilt=0,squeeze=1):
    """Homogeneous projection, including roll and foreshortening of a ground plane."""
    cx,cy=center
    A=np.array([[1,0,-cx],[0,1,-cy],[0,0,1.]])
    C=np.array([[1,0,cx+x],[0,1,cy+y],[0,0,1.]])
    B=np.array([[mag,-tilt,0],[tilt,mag*squeeze,0],[0,-slope,1.]])
    return C@B@A

def through(P,xy):
    p=np.asarray(xy,float).reshape(-1,2)
    v=p@P[:2,:2].T+P[:2,2]
    return v/(p@P[2,:2].T+P[2,2])[:,None]

def rematrix(P,s,border):
    ox,oy=border
    return np.array([[s,0,-.5],[0,s,-.5],[0,0,1.]])@P@np.array([[1,0,.5-ox],[0,1,.5-oy],[0,0,1.]])

def under(dst,fg,weight=1.):
    """Over a full frame RGB background, accepting a scalar or a 2d opacity."""
    if fg.shape[2]==3:return over(dst,fg,weight)
    if np.isscalar(weight):
        if weight>=1:layer=fg
        elif weight<=0:return dst
        else:layer=mul(fg,weight)
    else:
        if weight.dtype!=np.uint8:weight=mask8(weight)
        layer=cv.multiply(fg,cv.merge([weight]*4),scale=1./255)
    a=cv.extractChannel(layer,3)
    back=cv.multiply(dst,alpha3(cv.bitwise_not(a)),scale=1./255)
    return cv.add(back,cv.cvtColor(layer,cv.COLOR_RGBA2RGB))

def grade(im,gain=(1,1,1),bias=(0,0,0)):
    """Color in 8-bit display space, taking premultiplication into account."""
    rgba=im.shape[2]==4
    M=np.eye(4 if rgba else 3,4,dtype='f')
    M[np.arange(3),np.arange(3)]=gain
    M[:3,3]=np.float32(bias)/(255 if rgba else 1)
    return cv.transform(im,M)

def pixel(im,cell,s,method=cv.INTER_AREA,offset=(0,0)):
    if cell<=.95/s:return im
    h,w=im.shape[:2]
    nx,ny=max(1,round(w/(s*cell))),max(1,round(h/(s*cell)))
    if offset==(0,0):
        return size(size(im,nx,ny,method),w,h,cv.INTER_NEAREST_EXACT)
    u,v=offset[0]*s,offset[1]*s
    b=shift(im,u,v,cv.BORDER_REPLICATE)
    return shift(size(size(b,nx,ny,method),w,h,cv.INTER_NEAREST_EXACT),-u,-v,cv.BORDER_REPLICATE)

def surface_blur(im,s,b,shiftx=0):
    im=blur(im,s*b)
    if shiftx:
        r,g,blue=cv.split(im)
        r=shift(r,s*shiftx,0,cv.BORDER_REPLICATE)
        blue=shift(blue,-s*shiftx,0,cv.BORDER_REPLICATE)
        return cv.merge([r,g,blue])
    return im

class Plate:
    def __init__(self,border=140,fill=None):
        self.ox,self.oy=(border,border) if np.isscalar(border) else border
        self.w,self.h=720+2*self.ox,720+2*self.oy
        self.im=frame(1,0,(self.w,self.h),4 if fill is None else 3)
        if fill is not None:self.im[:]=col(fill)
    def coords(self):
        return ((np.arange(self.w,dtype='f')+.5-self.ox)[None,:],
                (np.arange(self.h,dtype='f')+.5-self.oy)[:,None])
    def noise(self,period,seed):
        return noise2d((self.w,self.h),period,seed)
    def xy(self,P):
        return np.float32(P).reshape(-1,2)+(self.ox,self.oy)
    def color(self,c):
        q=col(c)
        return q+(255,) if self.im.shape[2]==4 and len(q)==3 else q
    def polygon(self,c,*P):
        poly(self.im,self.xy(P),self.color(c),aa=False)
    def line(self,c,width,*P):
        path(self.im,self.xy(P),self.color(c),width)
    def rectangle(self,c,x0,y0,x1,y1):
        box(self.im,x0+self.ox,y0+self.oy,x1+self.ox,y1+self.oy,self.color(c))
    def circle(self,c,x,y,r):
        disk(self.im,x+self.ox,y+self.oy,r,self.color(c))
    def oval(self,c,x,y,rx,ry,angle=0):
        cv.ellipse(self.im,(round(x+self.ox),round(y+self.oy)),(max(1,round(rx)),max(1,round(ry))),angle,0,360,self.color(c),-1)
    def branch(self,c,*taper):
        """Polyline of round joints with an independently tapering diameter."""
        h=np.float32(taper).reshape(-1,3)
        for x,y,w in h:self.circle(c,x,y,w*.5)
        for (x0,y0,w0),(x1,y1,w1) in zip(h,h[1:]):
            dx=x1-x0;dy=y1-y0
            u,v=np.array([-dy,dx])*(.5/max(1e-6,math.hypot(dx,dy)))
            self.polygon(c,x0-u*w0,y0-v*w0,x0+u*w0,y0+v*w0,x1+u*w1,y1+v*w1,x1-u*w1,y1-v*w1)
    def paint(self,im,a=1.):
        if not isinstance(im,np.ndarray) or im.ndim==1:
            im=np.full_like(self.im,self.color(im))
        if im.dtype!=np.uint8:im=np.uint8(np.clip(im+.5,0,255))
        if self.im.shape[-1]==3:
            self.im=over(self.im,im,a)
        else:
            if im.shape[-1]==3:im=cv.cvtColor(im,cv.COLOR_RGB2RGBA)
            if np.isscalar(a):self.im=over(self.im,im,a)
            else:
                if a.dtype!=np.uint8:a=mask8(a)
                q=cv.merge([a]*4)
                self.im=cv.add(cv.multiply(self.im,255-q,scale=1/255.),cv.multiply(im,q,scale=1/255.))
        return self
    def texture(self,cell=3,wobble=2,gain=0,seed=0,aa=.5):
        """Stabilize paint marks and short pixel steps in the plane's local space."""
        src=self.im
        if gain:
            v=self.noise(25,seed+1)*.62+self.noise(8,seed+2)*.65+self.noise(2,seed+3)*.41
            v=(1.+gain*v)
            src[:,:,:3]=np.clip(src[:,:,:3]*v[:,:,None],0,255).astype(np.uint8)
        if wobble:
            x,y=self.coords()
            u=x+self.ox-.5+wobble*(self.noise(13,seed+6)*.6+self.noise(4,seed+5)*.7)
            v=y+self.oy-.5+wobble*(self.noise(14,seed+8)*.6+self.noise(4,seed+9)*.7)
            src=cv.remap(src,u,v,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
        if cell>1.:
            w,h=round(self.w/cell),round(self.h/cell)
            lo=over(size(src,w,h,cv.INTER_NEAREST_EXACT),size(src,w,h,cv.INTER_AREA),aa)
            src=size(lo,self.w,self.h,cv.INTER_NEAREST_EXACT)
        self.im=src
        return self
    def view(self,P,s=1,mode=cv.INTER_LINEAR,edge=None):
        M=rematrix(P,s,(self.ox,self.oy))
        if edge is None:edge=cv.BORDER_REPLICATE if self.im.shape[2]==3 else cv.BORDER_CONSTANT
        if P[2,0]==0 and P[2,1]==0:
            return cv.warpAffine(self.im,M[:2],(720*s,720*s),flags=mode,borderMode=edge)
        return cv.warpPerspective(self.im,M,(720*s,720*s),flags=mode,borderMode=edge)

def clump(p,R,colors,x,y,rx,ry,count,mean,stretch=1,slant=0,tend=1,angles=0):
    """Uneven scatter of short rectangular or oval brush marks."""
    a=R.random(count)*math.tau
    r=R.random(count)**(.5*tend)
    u=np.cos(a)*r;v=np.sin(a)*r
    xx=x+u*rx;yy=y+v*ry+u*slant
    diam=mean*R.uniform(.46,1.46,count)
    index=R.integers(0,len(colors),size=count)
    cs=[p.color(c)for c in colors]
    for i,j,d,k in zip(xx+p.ox,yy+p.oy,diam,index):
        if angles:
            cv.ellipse(p.im,(round(i),round(j)),(max(1,round(d)),max(1,round(stretch*d))),int(angles),0,360,cs[k],-1)
        else:
            box(p.im,i-d,j-d*stretch,i+d,j+d*stretch,cs[k])
