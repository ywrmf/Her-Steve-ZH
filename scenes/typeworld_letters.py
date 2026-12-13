from gfx import *
import zh
TRANSLATE={"With":"有","Without":"没有","H":"她","e":"她","r":"她","I'm":"我","a":"就","mess":"一团糟",
 "There":"那段","was":"爱","nothing":"从头到尾","'bout":"没有","that":"一处","love":"能让","again":"我","made":"想得","sense":"明白",
 'I':'我','once':'曾经','stressed':'喘不过气',"'til":'直到','found':'找到'}
@lru_cache(180)
def plate(word,extra=None,channel=None,density=40):
    txt=TRANSLATE[word]
    if word=='Without':
        a=frame(1,0,(720,320),1)
        i=int(channel[0]!=0)
        zh.center(a,txt[i],180+360*i,160,318,311)
        return a
    return zh.mask(txt)

def reflow(q,word):
    line=q[1]-q[0]
    height=(np.linalg.norm(q[3]-q[0])+np.linalg.norm(q[2]-q[1]))/2
    length=max(1,np.linalg.norm(line))
    f=np.clip(height*len(TRANSLATE[word])/length,.55,1.85)
    if word in ['mess',"I'm"]:f=.87
    if word in ['I','a']:f=1.58
    mid=np.array([q[:2].mean(0)]*2+[q[2:].mean(0)]*2)
    return mid+(q-mid)*f

def rect(cx,cy,w,h,deg=0,slant=0):
    a=np.deg2rad(deg)
    u=np.array([np.cos(a),np.sin(a)])
    v=np.array([-np.sin(a),np.cos(a)])+slant*u
    q=np.array([cx,cy])
    u*=.5*w;v*=.5*h
    return np.array([q-u-v,q+u-v,q+u+v,q-u+v])

def rotate(xy,deg,origin=(0,0)):
    a=np.deg2rad(deg)
    cs=np.cos(a);sn=np.sin(a)
    return (np.asarray(xy)-origin)@np.array([[cs,sn],[-sn,cs]])+origin

def quad(t,name):
    return at(t,'typeworld/'+name).reshape(4,2)

def mask(word,corners,s=1,b=0,offset=(0,0),wh=(720,720),extra=None,channel=None):
    p=plate(word,extra,channel)
    q=np.asarray(corners).reshape(4,2)-offset
    return blur(warp(p,q,s,wh),s*b,cv.BORDER_CONSTANT)

def paint(im,s,word,corners,c=255,b=.7,opacity=1.,extra=None,channel=None,offset=(0,0)):
    """Composite a moving text plane and restrict work to its visible extent."""
    if opacity<=0:return
    q=np.asarray(corners).reshape(4,2)-offset
    pad=3*b+2
    x,y=np.maximum(np.floor(q.min(0)-pad),0).astype(int)
    r,d=np.minimum(np.ceil(q.max(0)+pad),np.array(im.shape[1::-1])//s).astype(int)
    if r<=x or d<=y:return
    dst=im[y*s:d*s,x*s:r*s]
    a=mask(word,q,s,b,(x,y),(r-x,d-y),extra,channel)
    if opacity<1.:a=mul(a,opacity)
    if np.isscalar(c):src=np.full_like(dst,round(c))
    elif np.ndim(c)==1:src=np.full_like(dst,rgb(c))
    else:src=c[y*s:d*s,x*s:r*s]
    dst[:]=over(dst,src,a)
