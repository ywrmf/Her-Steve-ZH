"""FOUND / the painting / a letter left in the dark. Source 1628 <= n < 1828."""
from gfx import *
from .meadow_actor import actor
from .meadow_canvas import focus,cover_bottom,composite
from .meadow_type import letter_mask
from .meadow_exit import darken,letter_I

def lettering(im,n,s):
    a=letter_mask(n,s)
    col=(251,251,251) if n<1651 else (253,253,253)
    b=frame(s,col)
    return over(im,b,a)

def person(im,n,s,heads=None):
    u,v,body=actor(n,s)
    # Focus reveals the grass between the viewer and the actor's boots.
    yy=(np.arange(body.shape[0],dtype='f')+.5)/s+v/s
    belt=at(n,'meadow/body')
    y=belt[5]+belt[7]
    fade=np.clip((yy-y-12)/(66.+18*smooth(n,1720,1796)),0.,1.)
    fade=fade*fade*(3-2*fade)
    k=line(n,1656,0.,1658,.03,1660,.28,1664,.71,1668,.9,1673,.94,1708,.96,1770,.9,
           1796,.89,1802,.52,1807,.2,1808,.0)
    if k>0:
        mask=np.repeat(np.uint8(255*(1.-fade*k))[:,None],body.shape[1],axis=1)
        body=cv.multiply(body,cv.merge([mask]*4),scale=1/255.)
    # The flower field already contains its own pigment and blur. Cut
    # holes only in the figure below the hands to avoid double exposure.
    if heads is not None and n>1656:
        k=line(n,1656,0.,1658,.045,1660,.17,1663,.38,1666,.67,1670,.94,1672,1.)
        clip=np.s_[v:v+body.shape[0],u:u+body.shape[1]]
        front=heads[clip][:,:,3]
        w=np.clip((yy-y-.25)/1.2,0.,1.)
        a=255-np.uint8(front*(k*w[:,None]))
        body=cv.multiply(body,cv.merge([a]*4),scale=1/255.)
    roi=im[v:v+body.shape[0],u:u+body.shape[1]]
    roi[:]=composite(roi,body)
    return im

def lens(a,n,s):
    """A small amount of uneven light and natural color diffusion."""
    if n<1645:return a
    strength=line(n,1645,.18,1654,.89,1660,.78,1670,.71,1778,.77,1809,.79,1819,.62,1826,.32,1828,.22)
    # Luma still holds the cut edges when a saturated edge goes out of focus.
    y,u,v=cv.split(cv.cvtColor(a,cv.COLOR_RGB2YCrCb))
    b=s*line(n,1645,.66,1657,1.18,1667,1.05,1712,1.1,1797,1.12,1812,1.37,1827,1.08)
    bleed=cv.cvtColor(cv.merge((y,blur(u,b),blur(v,b))),cv.COLOR_YCrCb2RGB)
    a=over(a,bleed,strength)
    return grain(a,n,line(n,1645,.26,1651,.8,1656,1.7,1668,1.3,1796,1.48,1813,1.2,1825,.69,1828,.33),1650)

def render(n,s=1):
    if n<=1644:
        a=frame(s)
        heads=buds=None
    else:
        a,heads,buds=focus(n,s)
    if n>=1791:a,alive=darken(a,n,s)
    bg=a
    a=lettering(a,n,s)
    if n<1808:
        a=person(a,n,s,heads)
        if heads is not None:a=cover_bottom(a,buds,n,s)
    else:
        a=letter_I(a,bg,heads,buds,alive,n,s)
    return lens(a,n,s)
