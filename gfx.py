"""Small CPU compositor. RGB, straight 8-bit color unless noted. Pixel centers at +0.5."""
from motion import *
import cv2 as cv
cv.setNumThreads(1)
def frame(s=1,c=(0,0,0),wh=(720,720),channels=3):
    w,h=wh
    shape=(int(h*s),int(w*s))
    if channels>1:shape=shape+(channels,)
    if isinstance(c,tuple) and not any(c) or isinstance(c,(int,float)) and c==0:return np.zeros(shape,np.uint8)
    return np.full(shape,c,np.uint8)
def pts(xy,s=1):
    return np.rint((np.asarray(xy).reshape(-1,2)*s-.5)*64).astype(np.int32)
def poly(dst,xy,c,s=1,aa=True):
    cv.fillPoly(dst,[pts(xy,s)],c if isinstance(c,(int,tuple)) else rgb(c),lineType=cv.LINE_AA if aa else 8,shift=6)
def path(dst,xy,c,width=1,s=1,closed=False):
    cv.polylines(dst,[pts(xy,s)],closed,c if isinstance(c,(int,tuple)) else rgb(c),max(1,round(s*width)),cv.LINE_AA,6)
def disk(dst,x,y,r,c,s=1):
    cv.circle(dst,(round((x*s-.5)*64),round((y*s-.5)*64)),round(64*r*s),c if isinstance(c,(int,tuple)) else rgb(c),-1,cv.LINE_AA,6)
def box(dst,x0,y0,x1,y1,c,s=1):
    h,w=dst.shape[:2]
    x0=max(0,round(x0*s));x1=min(w,round(x1*s))
    y0=max(0,round(y0*s));y1=min(h,round(y1*s))
    if x1>x0 and y1>y0: dst[y0:y1,x0:x1]=c
def size(im,w,h=None,mode=cv.INTER_LINEAR):
    return cv.resize(im,(int(w),int(w if h is None else h)),interpolation=mode)
def blur(im,b,edge=cv.BORDER_REFLECT):
    if b<.28:return im
    h,w=im.shape[:2];d=min(max(1,int(b/1.9)),max(1,min(w,h)//3))
    if d==1:return cv.GaussianBlur(im,(0,0),b,borderType=edge)
    lo=size(im,max(1,w//d),max(1,h//d),cv.INTER_AREA)
    return size(cv.GaussianBlur(lo,(0,0),b/d,borderType=edge),w,h)
def alpha3(a):
    if a.ndim==3:return a
    return cv.merge((a,a,a))
def over(dst,src,a):
    if isinstance(a,(int,float,np.number)):
        if a>=1.:return src
        if a<=0.:return dst
        return cv.addWeighted(dst,1-a,src,a,0.)
    if a.dtype!=np.uint8:a=np.clip(a*255,0,255).astype(np.uint8)
    if dst.ndim==3:a=alpha3(a)
    return cv.add(cv.multiply(dst,cv.bitwise_not(a),scale=1./255),cv.multiply(src,a,scale=1./255))
def tint(mask,c):
    return cv.transform(mask,(np.array(c,dtype=np.float32)/255.).reshape(3,1))
def mul(im,c):
    if type(c) in (int,float,np.float64,np.float32):return cv.convertScaleAbs(im,alpha=c)
    return cv.transform(im,np.diag(np.array(c,dtype=np.float32)))
def shift(im,x,y=0,edge=cv.BORDER_CONSTANT):
    return cv.warpAffine(im,np.float32([[1,0,x],[0,1,y]]),im.shape[1::-1],borderMode=edge)
def aberrate(im,a,v=0):
    r,g,b=cv.split(im)
    return cv.merge((shift(r,a,v),g,shift(b,-a,-v)))
def place(dst,src,x,y,alpha=None,method='over'):
    x=int(round(x));y=int(round(y)); h,w=dst.shape[:2]
    a,b=max(0,x),max(0,y); c,d=min(w,x+src.shape[1]),min(h,y+src.shape[0])
    if a>=c or b>=d:return dst
    roi=dst[b:d,a:c]; fg=src[b-y:d-y,a-x:c-x]
    if alpha is not None and not np.isscalar(alpha):alpha=alpha[b-y:d-y,a-x:c-x]
    if method=='add':cv.add(roi,fg,roi)
    elif method=='max':cv.max(roi,fg,roi)
    elif alpha is None:roi[:]=fg
    else:roi[:]=over(roi,fg,alpha)
    return dst
def warp(im,corners,s=1,wh=(720,720),interp=cv.INTER_LINEAR,edge=cv.BORDER_CONSTANT):
    h,w=im.shape[:2]
    a=np.float32([[0,0],[w,0],[w,h],[0,h]])-.5
    b=np.float32(corners).reshape(4,2)*s-.5
    mat=cv.getPerspectiveTransform(a,b)
    return cv.warpPerspective(im,mat,tuple(round(j*s)for j in wh),flags=interp,borderMode=edge)
def transform(im,m,wh,mode=cv.INTER_LINEAR,edge=cv.BORDER_CONSTANT):
    return cv.warpAffine(im,np.array(m,np.float32)[:2],tuple(map(int,wh)),flags=mode,borderMode=edge)
def readpic(name,alpha=False):
    im=cv.imread(str(ASSETS/name),cv.IMREAD_UNCHANGED)
    if im is None: raise FileNotFoundError(name)
    if len(im.shape)==2:return im
    if alpha and im.shape[-1]==4:return cv.cvtColor(im,cv.COLOR_BGRA2RGBA)
    return cv.cvtColor(im,cv.COLOR_BGR2RGB)
def writepic(name,im):
    if im.ndim==3:im=cv.cvtColor(im,cv.COLOR_RGB2BGR if im.shape[2]==3 else cv.COLOR_RGBA2BGRA)
    assert cv.imwrite(str(name),im,[cv.IMWRITE_PNG_COMPRESSION,2])
def noise2d(wh,r,seed=0):
    w,h=wh
    if np.isscalar(r): r=(r,r)
    a=rng(seed).standard_normal((max(2,int(h/r[1])),max(2,int(w/r[0]))),dtype=np.float32)
    return size(a,w,h,cv.INTER_CUBIC)
def gradient(ycol,s=1,wh=(720,720)):
    """Linear RGB gradient defined by rows (y,r,g,b)."""
    ycol=np.asarray(ycol)
    a=np.array([np.interp((np.arange(wh[1]*s)+.5)/s,ycol[:,0],v)for v in ycol[:,1:].T]).T
    return np.repeat(np.rint(a).astype(np.uint8)[:,None,:],wh[0]*s,axis=1)
@lru_cache(16)
def dither_source(seed):
    return rng(seed).normal(0,1,(180,180)).astype('f')
def grain(im,t,amount=1.4,seed=95):
    # low-dynamic-range moving grain at two spatial frequencies
    h,w=im.shape[:2]
    if amount==0:return im
    tick=int(t//3); u=(t/3)%1
    c=cv.addWeighted(dither_source(seed+tick%12),1.-u,dither_source(seed+(tick+1)%12),u,0)
    a=size(c,w,h)
    noise=np.int16(np.round(a*amount+size(c[::4,::4],w,h)*amount*.44))
    return cv.add(im,alpha3(noise),dtype=cv.CV_8U)
