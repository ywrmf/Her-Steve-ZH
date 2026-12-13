"""The silhouette turning to face the viewer, lit block by block.

All shapes are redrawn here in model space. The shoulders, swinging arms,
turning cube and hair are animated independently of the lyrics and canvas.
"""
from gfx import *

# Angled head: top-left, crown, upper-right, lower-right, chin, left cheek.
# The side plane narrows as the head turns to show the full face.
HEAD=[
 (1628,302,347,339,317,372,321,394,365,355,386,324,394,.32),
 (1630,301,346,339,315,371,315,394,364,355,386,323,394,.36),
 (1633,300,342,338,310,370,310,394,363,355,385,323,394,.41),
 (1636,301,337,339,308,369,306,393,364,355,384,323,393,.49),
 (1639,300,333,338,312,371,306,396,363,352,378,321,391,.55),
 (1642,300,326,339,311,377,302,398,363,353,377,318,390,.58),
 (1645,300,319,341,307,386,300,402,363,356,377,317,386,.60),
 (1647,300,316,343,306,392,297,405,364,359,376,316,384,.62),
 (1649,304,312,344,305,396,298,405,364,363,375,314,383,.67),
 (1651,311,304,350,301,399,299,402,366,374,374,315,381,.71),
 (1652,314,302,352,300,401,299,401,366,378,374,318,379,.76),
 (1654,319,298,355,296,399,295,399,369,386,372,321,375,.87),
 (1656,322,295,359,294,398,293,398,370,393,371,323,372,.95),
 (1657,323,294,360,294,397,294,397,371,397,371,323,371,1.),
]
# first turn: shoulders, waist, front edge, feet
TURN=[
 (1628,337.5,384.,379.,465.,340.,381.,555.,.11),
 (1630,333.4,388.,378.,467.,338.,383.,558.,.18),
 (1633,325.3,395.3,379.,466.,335.,386.,560.,.34),
 (1636,318.6,402.,380.,468.,332.,389.,562.,.46),
 (1639,311.4,407.,379.,469.,330.,389.,563.,.56),
 (1642,305.6,411.,378.,470.,329.,391.,564.,.64),
 (1645,302.5,414.,376.,472.,327.,392.,567.,.72),
 (1648,301.,418.,374.,474.,326.,393.,572.,.80),
 (1651,300.,420.,373.,476.,326.,394.,579.,.89),
 (1653,299.,421.,372.,478.,326.,395.,581.,.93),
 (1656,298.,422.,370.,480.,325.,396.,590.,.99),
]
# Body palette under ambient light and sunset. Face, hair and shirt do not
# brighten simultaneously with the background.
PALETTE={
    'hair':((153,96,3),(169,103,1)),
    'eye':((145,153,135),(159,158,143)),
    'pupil':((17,51,12),(16,56,10)),
    'skin':((163,117,75),(176,124,80)),
    'mouth':((156,104,75),(169,111,80)),
    'neck':((167,118,75),(179,126,80)),
    'armL':((166,124,78),(171,124,77)),
    'armR':((155,115,69),(179,129,81)),
    'shirt':((68,113,65),(74,120,65)),
    'sleeve':((71,116,68),(75,121,68)),
    'cuff':((78,75,36),(86,87,43)),
    'braid':((155,95,4),(169,104,1)),
    'pants':((60,35,12),(63,38,13)),
    'boot':((42,40,37),(49,45,41)),
}
def palette(n):
    k=smooth(n,1704,1721)
    w=line(n,1628,.086,1635,.083,1643,.079,1648,.076,1651,.083,1652,.116,
           1653,.151,1654,.194,1655,.251,1656,.345,1657,.456,1658,.572,
           1659,.708,1660,.835,1661,.931,1662,.995,1663,1.)
    light=kf(n,[(1796,0,0,0),(1797,3,3,4),(1798,6,8,9),(1799,13,12,13),
                (1800,20,18,22),(1801,27,26,30),(1802,35,34,39),(1803,43,41,48),
                (1804,50,49,58),(1805,58,59,69),(1806,66,67,80),(1807,75,77,93),
                (1808,83,86,101),(1810,98,101,122),(1814,128,134,163),(1818,168,172,198)])
    p={name:w*mix(c1,c2,k)+light for name,(c1,c2) in PALETTE.items()}
    if n<1656:
        t=smooth(n,1650,1656)
        for key,dark in [('hair',(18,12,5)),('skin',(18,13,10)),('neck',(15,13,10)),
                         ('shirt',(11,14,11)),('sleeve',(13,14,12)),('pants',(10,10,7)),
                         ('boot',(10,10,10)),('armL',(15,13,11)),('armR',(16,13,12))]:
            p[key]=mix(dark,p[key],t)
    p['armL']+=kf(n,[(1675,1,0,0),(1700,-1,-1,-1),(1725,0,1,1),(1740,-7,-5,-6),
                     (1758,-7,-5,-6),(1780,-2,-1,-1),(1793,7,4,4),(1800,8,5,1)])
    p['armR']+=kf(n,[(1675,0,0,0),(1704,4,1,3),(1725,0,-1,0),(1786,0,0,0),
                     (1797,-7,-5,-3),(1807,-8,-5,-3)])
    if n>=1796:
        # Warm reflected light arrives earlier on the hair and the shirt.
        p['hair']=kf(n,[(1796,169,103,1),(1800,189,119,23),(1804,218,146,62),
                         (1808,253,176,99),(1811,253,198,144),(1814,249,208,176),
                         (1816,241,232,218),(1819,247,249,247)])
        p['braid']=p['hair']+[0,1,1]
        p['shirt']+=kf(n,[(1796,0,0,0),(1800,0,2,-2),(1804,1,5,-5),
                           (1808,7,3,-16),(1811,19,6,-10),(1814,23,-4,-10),
                           (1817,27,-13,-16)])
        skin=kf(n,[(1796,0,0,0),(1804,1,0,-8),(1808,0,-4,-17),
                   (1811,0,-5,-8),(1814,-9,-35,-28),(1816,-33,-46,-34)])
        for key in ('skin','armL','armR','neck','mouth'):
            p[key]+=skin
        p['mouth']=mix(p['mouth'],p['skin'],smooth(n,1797,1811)*.91)
        p['pupil']+=kf(n,[(1796,0,0,0),(1804,4,-5,-3),(1808,8,0,-7),
                          (1811,26,5,-2),(1814,22,-5,-9),(1816,23,-15,-26)])
    return p

OX,OY=233,192
W,H=291,528

def actor(n,s=1):
    """Return x, y and a premultiplied RGBA close-up of the actor."""
    aa=3 if s==1 else 4
    im=frame(aa,0,(W,H),4)
    p=palette(n)
    def paint(xy,c,offset=0):
        co=p[c] if isinstance(c,str) else c
        poly(im,np.asarray(xy).reshape(-1,2)-[OX,OY],(*rgb(co+offset),255),aa,aa=False)
    def rect(x,y,r,b,c,off=0):paint([(x,y),(r,y),(r,b),(x,b)],c,off)
    ex,ey,q,tilt,mx,my,bw,bh,dl,dr=at(n,'meadow/body')
    x0,x1=mx-bw/2,mx+bw/2
    ux,uy=bw/8,bh/12
    y1=my+bh
    if n<1655:
        L,R,Y,Z,pl,pr,F,k=kf(n,TURN)
        # Narrow side face of torso and the receding far arm.
        h=(R-L)
        arm=15.+11*k
        left=L+arm*k
        right=R-arm
        foot=(1-k)*5
        paint([(pl,Y+6),(pr,Y+6),(pr+1,F-1),(pl+foot,F),(pl,F-foot)],'pants')
        paint([(pl,Z+(F-Z)*.54),(pr+1,Z+(F-Z)*.55),(pr+1,F-1),
               (pl+foot,F),(pl,F-foot)],'boot')
        paint([(L,Y+3),(left+3,Y),(left+3,Z-2),(L,Z-4)],'armL',-3)
        paint([(L,Y+3),(left+3,Y),(left+2,Y+33),(L,Y+32)],'sleeve',-3)
        paint([(left,Y),(right+7,Y-1),(right+7,Z),(left,Z-4)],'shirt')
        paint([(right-2,Y),(R,Y-1),(R+1,Z-2),(right-1,Z+2)],'armR')
        paint([(right-2,Y),(R,Y-1),(R,Y+30),(right-1,Y+30)],'sleeve')
        paint([(right-1,Y+23),(R,Y+23),(R,Y+32),(right-1,Y+32)],'cuff')
        span=max(0,right-left)
        paint([(left+span*.17,Y),(left+.78*span,Y),(left+span*.56,Y+25),(left+.37*span,Y+22)],'neck')
        paint([(left+span*.69,Y),(right+5,Y),(right+2,Y+16),(right-8,Y+20),(right-19,Y+39)],'braid')
    else:
        # The lower legs move behind the flower heads, visible before the
        # waist-level buds and close poppy finish coming into focus.
        rect(x0+1,y1-2*uy,x1-.5,y1+bh,'pants')
        rect(x0+1,y1+bh*.52,x1-.5,y1+bh,'boot')
        def arm(side,swing):
            anchor=x0 if side<0 else x1
            aw=ux*2.9
            def pt(f,t):
                return (anchor+f*aw*side+swing*t+(side*.4)*t,
                        my+t*bh-f*side*swing*aw/bh)
            for lo,hi,color in [(0,.266,'sleeve'),(.25,.338,'cuff'),(.331,1.,'armL' if side<0 else 'armR')]:
                paint([pt(0,lo),pt(1,lo),pt(1,hi),pt(0,hi)],color)
        arm(-1,dl);arm(1,dr)
        def body(xy,c):
            paint(np.array(xy).reshape(-1,2)*[ux,uy]+[x0,my],c)
        body([0,0,8,0,8,12,7,12,7,11,2,11,2,12,0,12],'shirt')
        body([1,0,7,0,7,2,6,2,6,3,5,3,5,4,3,4,3,3,2,3,2,2,1,2],'cuff')
        body([2,-.5,6,-.5,6,2,5,2,5,3,3,3,3,2,2,2],'neck')
        body([5,-.3,8.92,-.3,8.92,2,8,2,8,3,7,3,7,4,6,4,6,5,5,5,5,2,6,2,6,1,5,1],'braid')
    # One independent eight-unit face. A side plane covers part of it
    # during the turn, then folds out of sight.
    if n<1657:
        a=kf(n,HEAD)
        A,B,C,D,E,F=a[:-1].reshape(6,2)
        u=a[-1]
        top=mix(A,C,u)
        low=mix(F,D,u)
        if n<1651:
            top=mix(B,top,smooth(n,1633,1651))
            low=mix(E,low,smooth(n,1632,1651))
        paint([A,B,C,D,E,F],'hair')
        paint([top,C,D,low],'hair',3 if n<1634 else 1)
        if n<1641:paint([A,B,C,top],'hair',-2)
        shape=np.array([A,top,low,F])
    else:
        shape=np.array([[ex-4*q,ey-4.50*q],[ex+4*q,ey-4.50*q],[ex+3.81*q,ey+3.50*q],[ex-3.88*q,ey+3.50*q]])
        # Face projects slightly beyond the neck at the right edge.
        shape[2:,0]+=np.array([.055,-.015])*q
        shape[:,1]+=tilt*(shape[:,0]-ex)
    def face(xy,c,off=0,pad=0.):
        uv=np.asarray(xy).reshape(-1,2)/8
        u=uv[:,0:1];v=uv[:,1:2]
        A,B,D,C=shape
        out=(1-v)*((1-u)*A+u*B)+v*((1-u)*C+u*D)
        if pad:out+=pad*(uv-.5)*q
        paint(out,c,off)
    face([0,0,8,0,8,8,0,8],'skin')
    if n>1644:
        for l,r,c in [(1,2,'eye'),(6,7,'eye'),(2,3,'pupil'),(5,6,'pupil')]:
            face([l,4,r,4,r,5,l,5],c)
        face([3,6,5,6,5,7,3,7],'mouth')
    face([0,0,8,0,8,4,7,4,7,3,6,3,6,2,4,2,4,3,3,3,3,4,0,4],'hair',pad=.059 if n>=1657 else 0.)
    # At the cut the actor is soft, while the letters are already sharp.
    b=line(n,1628,3.05,1632,2.3,1635,1.3,1639,.84,1645,.66,1653,.93,
           1659,1.05,1666,1.05,1681,1.01,1697,1.02,1710,.99,1720,1.1,1798,1.14,1816,1.35)
    plate=blur(size(im,W*s,H*s,cv.INTER_AREA),s*b)
    return OX*s,OY*s,plate
