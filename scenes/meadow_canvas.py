"""Parallax, bloom and focus for the separate canvas layers."""
from gfx import *
from . import meadow_paint as paint
from threading import RLock
from .meadow_reveal import reveal,border_light

_build_lock=RLock()
@lru_cache(1)
def _start():
    """Build the static painted layers once in memory at delivery resolution."""
    sky=paint.sky(2)
    field=paint.field(2)
    blue=paint.bluebells(2)
    close=paint.front(2)
    buds=paint.buds(2)
    border=paint.scrolls(2)
    return sky,field,blue,close,buds,border

def layers():
    with _build_lock:return _start()

def project(im,s,offset,wh=(720,720),padding=False):
    """Project a painted 2x plate using an independent perspective scale."""
    z,dx,dy=offset
    k=z*s*.5
    u=(360*(1-z)+dx)*s+.5*(k-1.)
    v=(360*(1-z)+dy)*s+.5*(k-1.)
    M=np.array([[k,0,u],[0,k,v]],'f')
    return cv.warpAffine(im,M,(int(wh[0]*s),int(wh[1]*s)),flags=cv.INTER_LINEAR,
                         borderMode=cv.BORDER_REPLICATE if padding else cv.BORDER_CONSTANT)
def composite(dst,im,opacity=1.):
    """Premultiplied alpha over. Return a new RGB canvas."""
    if im is None or opacity<=0:return dst
    if opacity<1:im=mul(im,opacity)
    c=im[:,:,:3];a=im[:,:,3]
    return cv.add(c,cv.multiply(dst,alpha3(cv.bitwise_not(a)),scale=1./255))

@lru_cache(1)
def _retire():
    """Drying time of each flower in the front plane.  Time runs faster
    toward a falling petal's edge, leaving a short diagonal wisp of color.
    """
    y,x=np.mgrid[:360,:360].astype('f')*2.+1.
    speed=np.full_like(x,1840.)
    dist=np.full_like(x,1.e4)
    bend=noise2d((360,360),3.73,1796)*.46+noise2d((360,360),1.9,1799)*.27
    def mark(x0,y0,a,b,t,dx=0.,dy=0.,edge=1.):
        u=(x-x0)/a
        v=(y-y0)/b
        r=u*u+v*v
        m=r<dist
        dist[m]=r[m]
        speed[m]=t+r[m]*(-edge)+u[m]*dx+v[m]*dy
    for i,head in enumerate(paint.HEADS):
        _,xx,yy,w,h=head[:5]
        when,dx,dy,edge={
          (164,465):(1807.6,1.86,-1.1,.95),
          (248,466):(1815.,1.4,0.,1.7),
          (286,451):(1819.,1.3,1.,1.8),
          (558,421):(1816.,-1.9,0.,1.4),
          (650,426):(1802.7,-.87,-.1,.87),
          (612,458):(1809.,-.87,-.25,1.05),
          (662,474):(1807.,-.75,-.5,.9),
          (227,529):(1817.,1.08,-.35,1.2),
          (168,587):(1798.,.2,-1.1,.98),
          (255,635):(1792.,-.56,-.55,.93),
          (332,661):(1791.8,-.27,-.6,1.06),
          (145,667):(1790.5,-.35,-.2,1.2),
          (491,657):(1804.9,-1.4,-.8,1.3),
          (576,609):(1806.,-1.9,-2.,1.7),
          (633,533):(1805.8,-2.4,-1.,.75),
          (511,508):(1815.7,-3.6,-2.8,1.05),
          (409,597):(1828.,-.71,-1.,1.),
        }.get((xx,yy),(1836.,0.,0.,0.))
        mark(xx,yy,w*.54,h*.55,when,dx,dy,edge)
    for x0,y0,a,b,t in [(112,628,22,21,1798),(217,677,22,21,1794),
                        (287,695,17,17,1793),(302,560,32,32,1824),
                        (298,592,36,36,1822),(436,506,30,30,1811)]:
        mark(x0,y0,a,b,t)
    return speed+bend

def retire(heads,n,s,near):
    if n<1786:return heads
    gate=np.clip(.5+(_retire()-n)/3.75,0,1)
    gate=np.uint8(255*gate*gate*(3.-2.*gate))
    # Texture coordinates are stored at half-size. Project them with the
    # same camera as the corresponding heads, then soften the moving edge.
    z,dx,dy=near
    k=z*s*2
    M=np.float32([[k,0,(360*(1-z)+dx)*s+.5*(k-1)],
                  [0,k,(360*(1-z)+dy)*s+.5*(k-1)]])
    a=cv.warpAffine(gate,M,(720*s,720*s),flags=cv.INTER_LINEAR)
    a=blur(a,2.6*s)
    return cv.multiply(heads,cv.merge([a]*4),scale=1./255.)

def focus(n,s):
    """Create the painting first. The foreground is also used as an occluder."""
    sky_raw,field_raw,blue_raw,close_raw,buds_raw,border_raw=layers()
    near,border,far=at(n,'meadow/push').reshape(3,3)
    # Focus changes at different speeds on each plane.
    bgwidth=line(n,1644,12,1652,8,1654,5.8,1657,3.15,1659,2.23,1665,1.49,1670,1.22,1699,1.2,1713,1.39,1744,1.28,1781,1.24,1798,1.2,1805,1.5,1810,2.4,1818,4.5,1827,6.8)
    fw=line(n,1644,13,1650,8.8,1654,6.1,1657,4.1,1660,3.4,1664,2.,1667,1.76,1671,1.26,1695,1.25,1715,1.42,1750,1.42,1779,1.37,1792,1.7,1797,2.55,1799,2.9,1801,3.7,1805,4.7,1811,6.,1817,7.6,1827,9)
    cw=line(n,1644,14,1654,6.6,1658,4.5,1663,3.0,1666,2.3,1669,1.5,1672,1.12,1694,1.12,1714,1.31,1750,1.29,1784,1.26,1796,1.6,1799,2.23,1802,3.32,1805,4.35,1811,5.2,1818,6.5,1827,7.5)
    border_op=line(n,1651,0.,1653,.035,1655,.12,1657,.27,1660,.55,1665,.99,1668,1.,1787,1.,1790,.68,1794,.27,1798,.12,1803,0.)
    light=line(n,1644,0.,1645,.024,1646,.058,1647,.101,1648,.16,1649,.23,
               1650,.32,1651,.419,1652,.514,1653,.617,1654,.70,
               1655,.795,1656,.87,1657,.945,1658,.952,1660,.976,1664,.997,1666,1.)
    blue_op=line(n,1651,.08,1655,.24,1658,.45,1662,.59,1664,.83,1667,1.)
    flower_op=line(n,1650,.55,1656,.61,1662,.67,1666,.82,1669,.96,1671,1.)
    sky=blur(project(sky_raw,s,far,(720,270),True),bgwidth*s)
    a=frame(s)
    a[:270*s]=sky
    land=project(field_raw,s,near,padding=True)
    spires=project(blue_raw,s,near)
    if n>=1787:
        # The upper flower clusters go before the warm cloud behind them.
        yy,xx=np.mgrid[:360,:360].astype('f')*2
        low=np.clip((yy-110)/106.,0.,1.)
        left=np.clip((145.-xx)/110.,0.,1.)
        t=1797.4+12.2*low-6.1*left
        t+=np.clip((yy-350)/110,0.,1.)*19.
        dissolve=np.clip(.5+(t-n)/7.,0.,1.)
        alpha=size(np.uint8(255*dissolve*dissolve*(3.-2.*dissolve)),720*s)
        spires=cv.multiply(spires,cv.merge([alpha]*4),scale=1./255.)
    land=cv.add(cv.multiply(land,cv.merge([255-mul(spires[:,:,3],blue_op)]*4),scale=1./255),mul(spires,blue_op))
    a=composite(a,blur(land,fw*s))
    # Poppies are a separate plate, with the waist-level cluster as a second matte.
    heads=blur(retire(project(close_raw,s,near),n,s,near),cw*s)
    buds=blur(project(buds_raw,s,near),cw*s)
    a=composite(a,heads,flower_op)
    if n<1670:a=reveal(a,n,s)
    if border_op>.002 or n<1663:
        bw=line(n,1653,5.,1663,2.12,1665,1.74,1685,1.84,1714,1.95,1777,1.83,1798,3.02)
        ornament=blur(project(border_raw,s,border),bw*s)
        if n<1663:
            a=composite(a,border_light(ornament,n,s,border_op*.96))
        else:
            a=composite(a,ornament,border_op*.919)
    # Overall light and warmth rise slightly part-way through the shot.
    gain=light*line(n,1668,1.,1706,1.,1716,1.038,1724,1.054,1798,1.05,1818,1.02)
    rgbgain=gain*np.array([1.015,1.018,1.035])
    lift=light*line(n,1650,.8,1663,1.4,1685,.7,1749,.8,1790,.8,1805,0.)
    a=cv.transform(a,np.c_[np.diag(rgbgain),[lift,lift,lift]].astype('f'))
    if n<1664:
        # The lower corners enter more slowly.
        fade=line(n,1644,.22,1651,.14,1657,.045,1664,0.)
        y=(np.arange(a.shape[0],dtype='f')+.5)/s
        v=1-fade*np.clip((y-170)/345,0.,1.)
        a=cv.multiply(a,alpha3(np.repeat(np.uint8(255*v[:,None]),a.shape[1],axis=1)),scale=1./255)
    if n>1656:
        for im in [heads,buds]:
            im[:,:,:3]=mul(im[:,:,:3],rgbgain)
    if n>=1659:
        # Residual skylight on the central meadow.
        y=np.arange(720*s,dtype='f')/s
        z=np.interp(y,[0,99,225,316,424,505,667,720],[1.1,.78,.34,1.,1.,.36,0.,0.])
        shine=line(n,1659,0.,1666,1.,1718,1.,1788,1.18,1806,1.0,1813,.0)
        v=np.round(z[:,None]*shine*np.float32([[2.,3.,3.]])).astype('B')
        a=cv.add(a,np.repeat(v[:,None],720*s,axis=1))
    return a,heads,buds

def cover_bottom(im,buds,n,s,opacity=1.):
    """Flower/arm overlap. Let the stems show between individual petal edges."""
    k=line(n,1656,0.,1658,.045,1660,.17,1663,.38,1666,.67,1670,.94,1672,1.)
    if not k or not opacity:return im
    # This separate plate crosses the shirt. Its own edges supply the mask.
    sl=np.s_[429*s:,191*s:538*s]
    im[sl]=composite(im[sl],buds[sl],k*opacity)
    return im
