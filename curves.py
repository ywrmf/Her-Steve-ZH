"""A small absolute-coordinate path reader and variable-weight brush."""
from gfx import *
import re
FLOAT_PATTERN=r'[MmLlHhVvQqCcZz]|[-+]?(?:\d*\.\d+|\d+\.?\d*)'
@lru_cache(4096)
def contours(pathstr):
    """Polygonalize cubic or quadratic Béziers in a text outline."""
    tokens=re.findall(FLOAT_PATTERN,pathstr)
    i=0; out=[];a=[];cmd='M';cur=np.array([0.,0.])
    while i<len(tokens):
        if tokens[i].isalpha():
            cmd=tokens[i];i+=1
        mode=cmd.upper()
        if mode=='Z':
            if a:
                cur=a[0];out.append(np.array(a));a=[]
            continue
        count={'M':2,'L':2,'Q':4,'C':6,'V':1,'H':1}[mode]
        nums=np.array(tokens[i:i+count],float);i+=count
        if len(nums)!=count:raise ValueError(pathstr)
        if mode in ['H','V']:
            pt=cur.copy();axis=int(mode=='V')
            pt[axis]=nums[0]+cur[axis]*int(cmd.islower())
            a.append(pt);cur=pt;continue
        pts=nums.reshape(-1,2)
        if cmd.islower():pts=pts+cur
        if mode=='M':
            if a:out.append(np.asarray(a))
            a=[pts[0]];cmd='L' if cmd.isupper() else 'l'
        elif mode=='L':a.append(pts[0])
        else:
            length=np.linalg.norm(np.diff(np.vstack([cur,pts]),axis=0),axis=1).sum()
            t=np.linspace(0,1,min(96,max(6,round(length/3))))[1:,None]
            if mode=='C':curve=(1-t)**3*cur+3*(1-t)**2*t*pts[0]+3*(1-t)*t*t*pts[1]+t**3*pts[2]
            else:curve=(1-t)**2*cur+2*t*(1-t)*pts[0]+t*t*pts[1]
            a.extend(curve)
        cur=pts[-1]
    if a:out.append(np.asarray(a))
    return out
def inkpath(dst,txt,c=255,s=1,offset=(0,0),scale=1.,matrix=None):
    def adapt(xy):
        if matrix is not None:xy=cv.perspectiveTransform(np.float32(xy).reshape(-1,1,2),matrix)[:,0]
        return pts(np.array(offset)+np.array(scale)*xy,s)
    p=[adapt(xy) for xy in contours(txt)]
    cv.fillPoly(dst,p,c if isinstance(c,(int,tuple)) else rgb(c),cv.LINE_AA,shift=6)
def maskpath(wh,paths,s=1):
    im=frame(s,0,wh,1)
    for txt in paths:inkpath(im,txt,255,s)
    return im
def penfield(wh,guides):
    """Timing along pen trajectories using the nearest sampled centerline."""
    w,h=wh
    m=np.ones((h,w),np.uint8);n=np.full((h,w),9999,np.float32)
    for route in guides:
        for (x0,y0,t0),(x1,y1,t1) in zip(route,route[1:]):
            v=np.linspace(0.,1.,int(math.hypot(x1-x0,y1-y0))*2+2)
            x=np.clip(np.int32(x0+v*(x1-x0)),0,w-1)
            y=np.clip(np.int32(y0+v*(y1-y0)),0,h-1)
            m[y,x]=0
            n[y,x]=np.minimum(n[y,x],t0+v*(t1-t0))
    _,ids=cv.distanceTransformWithLabels(m,cv.DIST_L2,5,labelType=cv.DIST_LABEL_PIXEL)
    values=np.zeros(int(ids.max())+1,np.float32)
    values[ids[m==0]]=n[m==0]
    return values[ids]
