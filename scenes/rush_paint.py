"""Small drawing tools shared across the fast camera moves."""
from gfx import *

def byte(v):
    return np.clip(np.rint(v),0,255).astype(np.uint8)
def lerp(a,b,t):
    return a+(b-a)*t
def fade(t,x,y):
    v=np.clip((t-x)/(y-x),0.,1.)
    return v*v*(3.-2.*v)
@lru_cache(8)
def coords(w=360,h=360):
    return ((np.arange(w,dtype='f')[None,:]+.5)*(720./w),
            (np.arange(h,dtype='f')[:,None]+.5)*(720./h))
def spot(x,y,cx,cy,rw,rh=None):
    if rh is None:rh=rw
    return np.exp(-.5*((x-cx)/rw)**2-.5*((y-cy)/rh)**2)
def color(v,c):
    return v[...,None]*np.asarray(c,np.float32)
def screen(a,b):
    return cv.bitwise_not(cv.multiply(cv.bitwise_not(a),cv.bitwise_not(b),scale=1./255))
def rampmap(y,colors):
    a=np.asarray(colors)
    return np.stack([np.interp(y,a[:,0],ch).astype('f') for ch in a[:,1:].T],axis=-1)
def grow(inline,s,interp=cv.INTER_LINEAR):
    return size(inline,720*s,720*s,interp)

@lru_cache(28)
def samples(seed,mode):
    R=rng(seed)
    if mode=='uniform':return R.uniform(0,1,(192,192)).astype('f')
    return R.standard_normal((192,192),dtype='f')
def hashgrid(x,y,w,h=None,seed=0,mode='normal',u=0.,v=0.):
    if h is None:h=w
    # Evaluate the same texture at different scales without re-seeding.
    return samples(seed,mode)[np.floor((y+v)/h).astype(np.int32)%192,np.floor((x+u)/w).astype(np.int32)%192]

def soft(im,s,b):
    return blur(im,s*b)
def motion_blur(im,dx,dy,steps=5):
    """One-axis shutter with triangular temporal response and replicated borders."""
    if abs(dx)+abs(dy)<.3:return im
    if abs(dy)<.3:
        n=max(1,round(abs(dx)/2))
        return cv.blur(im,(n*2+1,1),borderType=cv.BORDER_REPLICATE)
    if abs(dx)<.3:
        n=max(1,round(abs(dy)/2))
        return cv.blur(im,(1,n*2+1),borderType=cv.BORDER_REPLICATE)
    out=im.astype(np.uint16)*2
    for a in np.linspace(0,.5,steps//2+1)[1:]:
        for d in (-a,a):out+=shift(im,d*dx,d*dy,cv.BORDER_REPLICATE)
    return cv.convertScaleAbs(out,alpha=1./(2+2*(steps//2)))

def stamp(im,rgba,x,y,w,h,alpha=1.,mode=cv.INTER_LINEAR):
    """Paste a premultiplied sprite with subpixel position and clipping."""
    if w<.01 or h<.01 or alpha<=.001:return
    b=max(0,int(x)-1);c=max(0,int(y)-1)
    e=min(im.shape[1],int(x+w)+2);f=min(im.shape[0],int(y+h)+2)
    if e<=b or f<=c:return
    k=w/rgba.shape[1];j=h/rgba.shape[0]
    layer=cv.warpAffine(rgba,np.float32([[k,0,x-b+(k-1)*.5],[0,j,y-c+(j-1)*.5]]),(e-b,f-c),flags=mode)
    dest=im[c:f,b:e]
    if alpha!=1.:layer=mul(layer,alpha)
    a=alpha3(cv.bitwise_not(layer[:,:,3]))
    if dest.shape[2]==4:
        dest[:]=cv.add(cv.multiply(dest,cv.merge((a,a[:,:,0])),scale=1/255.),layer)
    else:
        dest[:]=cv.add(cv.multiply(dest,a,scale=1/255.),layer[:,:,:3])
def layer_over(im,layer,strength=1.):
    if strength<=0:return
    if strength<1.:layer=mul(layer,strength)
    im[:]=cv.add(cv.multiply(im,alpha3(cv.bitwise_not(layer[:,:,3])),scale=1./255.),layer[:,:,:3])
def pix(c):
    return (*rgb(c),255)
