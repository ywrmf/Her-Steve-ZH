"""Projected lyric planes. All artwork starts at the printer's square in
typeworld_letters. The planes carry local gradients, independent shutter
lengths, blending modes and occlusion before the view is composited.
"""
from gfx import *
from scenes import typeworld_letters as L
from scenes.typeworld_gallery import soften

def colors_at(t,table):
    flat=[[t,*np.ravel(c)] for t,*c in table]
    return kf(t,flat).reshape(-1,3)

def draw(dst,t,s,word,key,c=(255,255,255),focus=1.,alpha=1.,aura=.04,
         screen=0.,ink=None,extra=None,soft_clip=None,shift_x=0.,shift_y=0.,
         colors_x=False,channel=None,shutter=None,spread=0.):
    if alpha<=0:return
    if isinstance(key,str):
        q=L.quad(t,key)
    else:q=np.asarray(key).reshape(4,2)
    q=L.reflow(q,word)+np.array([shift_x,shift_y])
    if isinstance(focus,tuple):bx,by=focus
    else:bx=by=focus
    pad=3.*max(bx,by)+2
    if aura:pad+=6
    if shutter is not None:pad+=max(map(abs,shutter))
    x,y=np.maximum(0,np.floor(q.min(0)-pad)).astype(int)
    r,d=np.minimum(np.ceil(q.max(0)+pad),np.array(dst.shape[1::-1])//s).astype(int)
    if x>=r or y>=d:return
    target=dst[s*y:s*d,s*x:s*r]
    # Warp and focus premultiplied ink to avoid a black halo at grazing angles.
    q=q-[x,y]
    if ink is None:ink=L.plate(word,extra,channel)
    if np.ndim(c)<2:
        texture=ink
    else:
        cols=np.atleast_2d(c)
        h,w=ink.shape[:2]
        grad=np.stack([np.interp(np.linspace(0,1,w if colors_x else h),
            np.linspace(0,1,len(cols)),chan) for chan in cols.T],axis=1)
        grad=grad[None,:,:] if colors_x else grad[:,None,:]
        grad=np.uint8(np.clip(grad+.5,0,255))
        texture=np.dstack((np.uint8(grad*(ink[:,:,None]/255.)),ink))
    p=warp(texture,q,s,(r-x,d-y))
    if spread:
        rx,ry=spread if isinstance(spread,tuple) else (spread,spread)
        # Projector halation: broaden the lit edge in screen space by
        # a fractional pixel. Use the same coverage for ink and colour.
        for axis,radius in enumerate((rx,ry)):
            if radius<=0.:continue
            v=radius*s
            kernel=np.ones(((1,3) if axis==0 else (3,1)),np.uint8)
            j=int(v)
            if j:p=cv.dilate(p,kernel,iterations=j)
            if v>j:p=over(p,cv.dilate(p,kernel),v-j)
    if shutter is not None and max(map(abs,shutter))>.1:
        offset_x,offset_y=shutter
        u=shift(p,offset_x*s,offset_y*s)
        v=shift(p,-offset_x*s,-offset_y*s)
        p=over(p,over(u,v,.5),.51)
    p=soften(p,bx*s,by*s)
    if p.ndim==2:a=p;src=tint(a,c)
    else:a=p[:,:,3].copy();src=p[:,:,:3].copy()
    if soft_clip is not None:
        if callable(soft_clip):clip=soft_clip(x,y,r,d,s)
        else:clip=soft_clip[y*s:d*s,x*s:r*s]
        a=cv.multiply(a,clip,scale=1./255)
        src=cv.multiply(src,alpha3(clip),scale=1./255)
    if alpha<1.:
        a=mul(a,alpha)
        src=mul(src,alpha)
    if screen>0.:
        # Projectors add light in their overlaps. With a full mask they
        # screen the new colour over the previous wall.
        a=over(alpha3(a),src,screen)
    y0=cv.multiply(target,alpha3(255-a),scale=1./255)
    target[:]=cv.add(y0,src)
    if aura:cv.add(target,mul(blur(src,5.5*s),aura),target)

def im(t,s,dst):
    if not 2078<=t<2109:return
    # The card is read from behind at first. It crosses edge-on at 2089.
    q=L.quad(t,'im')
    if abs(q[1,0]-q[0,0])<1.2:
        x=(q[1,0]+q[0,0])*.5
        q[:,0]=[x-.65,x+.65,x+.65,x-.65]
    b=line(t,2078,.89,2084,.96,2088,1.25,2093,1.,2098,1.25,2100,1.44,2103,2.1,2108,3.2)
    power=line(t,2078,1.,2081,1.,2083,.93,2086,.92,2087,.75,
               2088,.37,2089,.6,2091,.91,2096,.99,2107,1.)
    draw(dst,t,s,"I'm",q,focus=(b,b*1.16),alpha=power,aura=.08,
         shutter=(0,line(t,2093,.3,2097,.85,2102,1.84,2107,3.4)))

def article(t,s,dst):
    if t<2081 or t>=2102:return
    b=line(t,2081,1.32,2084,1.01,2088,.98,2096,1.12,2100,1.28)
    draw(dst,t,s,'a','a',focus=(b,1.7*b),alpha=line(t,2081,.81,2082,.95,2083,1.),
         aura=.076,shutter=(0,line(t,2081,1.22,2083,.52,2096,.76,2101,2.6)))

# Entry, exit, gradient in the local y direction of the word, and defocus.
_STACK={
1:(2085,2090,[(2085,(212,212,215)),(2088,(211,211,211)),(2089,(206,206,207))],(1.73,1.39)),
2:(2086,2092,[
    (2086,(152,96,151),(136,41,145),(134,29,149),(109,37,145),(145,167,175)),
    (2087,(86,82,149),(74,55,142),(90,42,139),(79,62,144),(117,148,170)),
    (2088,(144,150,152),(143,145,147),(147,147,148),(149,151,151),(149,151,151)),
    (2091,(162,163,161),(164,164,164),(164,164,164),(162,162,162),(162,164,164))],(1.64,1.48)),
3:(2087,2094,[
    (2087,(121,155,190),(77,95,191),(58,66,193),(67,43,176),(215,88,213)),
    (2088,(133,191,193),(82,157,188),(69,132,196),(78,89,181),(221,85,221)),
    (2089,(179,190,199),(148,175,193),(145,148,201),(159,98,193),(228,57,213)),
    (2090,(208,202,208),(184,178,196),(194,151,199),(199,111,198),(224,75,207)),
    (2091,(214,211,215),(216,215,216),(216,215,217),(216,215,217),(209,204,212)),
    (2093,(207,202,207),(208,207,210),(211,210,211),(204,202,206),(201,199,206))],(1.28,1.29)),
4:(2088,2096,[
    (2088,(158,214,211),(205,220,220),(224,224,226)),
    (2090,(174,220,216),(216,222,225),(229,228,231)),
    (2091,(220,229,229),(231,231,233),(233,232,234)),
    (2095,(219,223,224),(225,225,228),(227,230,230))],(.92,.99)),
5:(2090,2098,[
    (2090,(128,1,181),(112,1,178),(44,1,182)),
    (2091,(151,1,186),(113,0,186),(42,0,183)),
    (2092,(190,1,197),(178,1,195),(68,0,187)),
    (2094,(190,2,196),(172,1,195),(55,1,191)),
    (2095,(185,0,193),(181,1,192),(105,1,179)),
    (2096,(188,123,195),(177,119,198),(100,110,184)),
    (2097,(202,200,204),(200,200,202),(195,194,193))],(1.22,1.21)),
6:(2091,2101,[
    (2091,(224,168,221),(231,151,229),(226,148,227)),
    (2093,(214,171,224),(229,149,228),(224,146,225)),
    (2094,(222,187,227),(230,165,229),(222,157,221)),
    (2095,(211,112,216),(220,115,220),(221,155,218)),
    (2096,(210,111,220),(220,110,220),(220,158,221)),
    (2097,(202,47,206),(212,59,211),(220,166,223)),
    (2098,(201,52,212),(214,76,215),(222,170,221)),
    (2099,(222,204,225),(222,191,218),(223,207,224)),
    (2100,(215,215,215),(211,211,211),(208,208,208))],(2.34,1.97)),
7:(2092,2104,[
    (2092,(1,143,141),(0,140,134)),
    (2095,(2,150,147),(1,137,138)),
    (2098,(4,143,144),(42,135,144)),
    (2099,(22,143,142),(88,131,135)),
    (2100,(59,145,141),(124,137,132)),
    (2101,(95,141,141),(130,133,134)),
    (2102,(114,132,145),(135,133,129)),
    (2103,(130,136,144),(140,137,137))],(1.38,1.44)),
8:(2093,2111,[
    (2093,(0,255,253)),(2098,(0,255,253)),(2100,(0,249,250)),
    (2102,(1,252,252)),(2103,(177,251,251)),(2104,(255,255,255)),(2110,(255,255,255))],(1.,1.))}

@lru_cache(12)
def glass_letters(variant):
    # The upper pair of cards sweep across a second pane at a grazing
    # angle. Model the sliding projection of the four separately set sorts.
    p=L.plate('mess')
    w=p.shape[1]
    canvas=np.zeros_like(p)
    if variant==2:bounds=(0,.16,.388,.69,1.)
    else:bounds=(0,.155,.37,.655,1.)
    canvas[:]=p
    # A second reflection separates more strongly at the outer end.
    x,y=np.meshgrid(np.arange(w,dtype='f'),np.arange(p.shape[0],dtype='f'))
    echo=cv.remap(canvas,x*.909+1.2,y+2.6,cv.INTER_LINEAR)
    return cv.max(canvas,mul(echo,.74))

def stack(t,s,dst):
    if t<2085:return
    for i in (2,1,3,4,5,7,6,8):
        start,end,palette,focus=_STACK[i]
        if t<start or t>=end:continue
        c=colors_at(t,palette)
        if len(c)==1:c=c[0]
        screen=0.
        glow=.034
        alpha=1.
        if i in (2,3,6):screen=.29
        if i==1 and t>=2089:alpha=.84
        if i==2:alpha=line(t,2086,.94,2087,.94,2088,.99)
        if i==3:alpha=.954
        if i==5:glow=.073
        if i==7:screen=.23
        if i==8:
            focus=kf(t,[(2093,1.08,1.08),(2096,1.09,1.13),(2099,1.21,1.29),
                (2102,1.44,1.53),(2104,1.64,1.83),(2106,1.58,2.37),
                (2108,1.73,3.04),(2110,2.26,3.5)])
            focus=tuple(focus)
            glow=.06
        ink=None
        if (i==2 and t<2087)or(i==3 and t<2088):ink=glass_letters(i)
        if i in (2,3,4,5,6,7):
            extra={2:(.53,.21),3:(.565,.18),4:(.59,.17),5:(.575,.19),6:(.66,.21),7:(.65,.2)}[i]
        else:extra=None
        if i==6:
            focus=(3.2,2.08)
            glow=.051
        if i in (3,5):
            focus=(1.66,1.31)
        draw(dst,t,s,'mess','mess'+str(i),c,focus,alpha,glow,screen,ink,extra)
