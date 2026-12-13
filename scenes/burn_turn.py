"""Turn in front of the type.

The cuboid head turns ahead of the shoulders, the two cuffs overlap the
jacket, and finally the side of the legs becomes visible below the sleeve.
Six vertices bound the projected head. Y is down and right is positive X.
"""
from gfx import *

# top, front and base foreshorten on different curves during the turn
# frame, left corner, upper left, upper right, right, lower right, lower left
HEAD = [
 (1602,332,359,332,331,383,331,384,359,383,383,332,383),
 (1606,332,358,332,331,384,331,384,358,384,383,332,383),
 (1610,331,358,333,329,383,329,386,359,385,383,331,383),
 (1614,326,359,332,327,381,328,389,361,384,384,328,386),
 (1616,323,360,332,326,380,328,390,362,383,387,328,391),
 (1618,319,360,332,325,380,328,391,363,382,389,328,397),
 (1620,315,359,331,324,380,327,392,364,381,390,327,400),
 (1622,311,357,331,324,378,326,393,365,378,390,326,400),
 (1624,306,355,333,322,376,325,394,366,373,387,324,398),
 (1625,304,353,334,321,374,324,394,366,374,384,324,398),
 (1626,303,352,335,320,373,323,394,366,375,382,324,397),
 (1627,303,350,336,319,373,322,394,366,376,380,324,396),
 (1628,302,347,339,317,372,321,394,365,355,386,324,394)]
# frame, shoulder edges, shoulder line, left wrist, right wrist, trousers,
# projected y of left and right hem, width of the counterturned lower plane
COAT = [
 (1602,321,392,380,312,465,401,459,330,385,545,535,15),
 (1604,321,392,380,312,466,401,459,331,385,545,535,15),
 (1606,321,392,380,312,466,401,459,331,385,546,536,16),
 (1608,321,392,380,312,466,400,459,332,385,546,536,17),
 (1610,322,391,380,313,466,400,459,333,384,546,537,18),
 (1612,323,390,380,315,466,398,459,334,383,547,537,19),
 (1614,324,388,380,317,466,396,458,334.6,382.5,548,537,20),
 (1616,326,386,380,320,466,393,458,336,382,549,537,21),
 (1618,328,384,381,324,466,390,458,337.5,380,550,537,22),
 (1620,332,381,381,329,466,386,458,339,378.4,551,538,23),
 (1622,338,378,381,334,467,381,459,342,376,552,540,24),
 (1623,342,374,381,338,467,378,460,344,374,553,542,25),
 (1624,345,372,381,342,467,375,460,345.5,373,553,547,25),
 (1625,347,375,380,346,467,374,465,346.5,374,554,554,26),
 (1626,343,379,379,345,464,378,466,344.5,376.5,550,555,-24),
 (1627,340,382,377,343,463,381,466,342.5,378.2,546,556,-24),
 (1628,337.5,384,379,341,463,384,465,340,381,544,555,-25)]
FOCUS = [(1602,16.1),(1603,14.9),(1604,13.5),(1605,12.28),(1606,11.9),(1607,11.52),
         (1608,11.1),(1609,10.06),(1611,9.08),(1613,7.99),(1615,6.98),
         (1617,5.98),(1619,5.43),(1621,4.67),(1623,3.94),(1625,3.39),
         (1627,2.91),(1628,3.05)]
# Colour changes just before the hard cut. Hair, jacket, sleeve, and shoes.
DYES = [(1602,32,23,10, 22,20,16, 20,18,17, 17,15,13),
        (1606,34,24,12, 24,22,19, 20,19,17, 17,15,14),
        (1612,34,23,10, 22,21,18, 20,19,16, 16,14,13),
        (1616,32,22,9, 20,20,17, 22,21,19, 15,14,12),
        (1620,32,21,8, 19,20,16, 22,20,18, 13,12,11),
        (1625,31,21,7, 15,19,17, 20,20,17, 12,11,10),
        (1627,30,20,6, 15,18,17, 20,20,16, 12,11,10),
        (1628,25,16,6, 13,13,12, 14,14,13, 11,11,11)]

# Render to a transparent local plane. Bokeh is computed in premultiplied space.
X0=231;Y0=260;W=254;H=362
def figure(t,k=2):
    head=kf(t,HEAD).reshape(-1,2)
    a,b,y,l,ly,r,ry,p,q,pl,pr,w=kf(t,COAT,True)
    # Allow for antialiasing at the intersecting sleeve and hair planes.
    # The crown gets narrower before the shoulders rotate.
    head[:,0]+=kf(t,[(1602,.94,1.37,-1.01,-1.34,-.35,1.19),
        (1606,1.51,1.91,-1.63,-1.27,-1.14,1.68),
        (1614,1.56,1.22,-1.09,-1.5,-.8,1.02),
        (1620,1.75,1.35,-1.48,-1.88,-.56,1.58),
        (1624,1.93,1.35,-1.41,-1.47,.38,1.84),
        (1627,1.23,1.36,-1.35,-1.27,.99,.65),
        (1628,.36,.29,-.29,-.35,.1,.31)])
    head[:,1]+=kf(t,[(1602,2.4,2.6,2.6,2.4,.0,.0),
        (1608,.85,1.65,1.65,.48,.1,.1),(1618,0.,.49,.5,0.,0.,-.55),
        (1625,0.,.74,.62,-.5,.0,-.48),(1628,0.,.5,.5,0.,0.,-.5)])
    a+=line(t,1602,2.5,1609,3.11,1614,1.4,1622,.7,1627,.44)
    b-=line(t,1602,1.97,1609,1.57,1614,.69,1622,.63,1627,.65)
    l+=line(t,1602,2.13,1608,2.29,1614,.58,1622,-.06,1625,-.26,1626,1.75,1628,.52)
    r-=line(t,1602,1.92,1608,1.83,1614,.28,1622,-.11,1625,.42,1627,.48)
    p+=line(t,1602,1.53,1609,.8,1611,-.16,1618,.25,1628,.46)
    q-=line(t,1602,.84,1609,.98,1611,.22,1617,.63,1628,.47)
    pl-=line(t,1602,2.,1608,.84,1615,.4,1624,.69,1628,.38)
    pr-=line(t,1602,.94,1615,.41,1624,.51,1628,.4)
    hair,coat,sleeve,shoes=kf(t,DYES).reshape(4,3)
    plane=frame(k,0,(W,H),4)
    def side(xy,col):
        px=np.array(xy)-[X0,Y0]
        poly(plane,px,(*rgb(col),255),k)
    # Both feet project to the same corner as the actor passes side-on.
    width=q-p
    hinge=p+w if w>=0 else q+w
    if t>=1625 and t<1626:hinge=q+(t-1625)*(-width+4)
    hinge=np.clip(hinge,p+.5,q-.5)
    heel=max(pl,pr)
    side([(p,451),(hinge,451),(hinge,heel),(p,pl)],shoes)
    side([(hinge,451),(q,451),(q,pr),(hinge,heel)],shoes*.90)
    side([(p,530),(hinge,531),(hinge,heel),(p,pl)],shoes*1.08)
    # Coat, two sleeves and hands. A separate lower plane closes each wrist.
    left=min(a,p);right=max(q,b)
    side([(left,y),(right,y),(q,467),(p,470)],coat)
    side([(p,442),(q,441),(q,469),(p,473)],coat*1.04)
    cuff=line(t,1602,22,1614,20,1620,18,1624,17,1625,24,1628,25)
    s1=sleeve
    s2=mix(sleeve,coat,.30)
    for x,sx,sy,sign,dye in [(a,l,ly,1,s1),(b,r,ry,-1,s2)]:
        iw=sign*cuff
        flare=line(t,1602,3.25,1606,2.53,1610,1.89,1615,.5,1619,.08,1623,.28,1628,.0)
        elbow=x+(sx-x)*.45-sign*flare
        fore=sx+iw
        wrist=sy+sign*2.
        side([(x,y),(x+iw,y),(fore,wrist),(sx,sy),(elbow,418)],dye)
        side([(x,y),(x+iw,y),(elbow+iw,418),(elbow,418)],mix(dye,coat,.89))
        side([(sx,sy),(fore,wrist-2),(fore-sign*3,wrist+2),(sx+4*sign,sy+4)],dye*.78)
    # Rotate the visible top, side and bottom of the block about the neck.
    left,ul,ur,corner,lr,ll=head
    pivot=mix(left,corner,.535)
    base=mix(ll,lr,.66)
    # The rear plane of the head meets the collar at a short chamfer.
    if t>1619:
        f=smooth(t,1619,1626)
        side([mix(ll,lr,.22),mix(ll,lr,.62),mix(ll,lr,.56)+[0,3.9*f],ll],hair*.61)
        side([corner,lr,lr+[3.27*f,-.32*f]],hair*.83)
    side(head,hair)
    side([left,ul,pivot,base,ll],hair*.82)
    side([ul,ur,corner,pivot],hair*1.12)
    side([pivot,corner,lr,base],hair*.98)
    side([mix(left,ll,.56),mix(pivot,base,.45),mix(corner,lr,.55),lr,ll],hair*.63+[0,1,3])
    side([mix(ul,pivot,.14),mix(ur,corner,.14),mix(ur,corner,.31),mix(ul,pivot,.33)],hair*1.15)
    return plane

@lru_cache(2)
def frontal():
    return figure(1602.,2)

# The subject first appears between "what" and "was" before the hard type cut.
# Horizontal and vertical magnification, then the screen-space radius of defocus.
APPROACH = [
 (1563,357.2,426.6,.010,.011,1.18),(1564,357.3,426.6,.016,.018,1.20),
 (1565,357.3,426.6,.026,.028,1.67),(1566,357.3,426.6,.035,.038,2.06),
 (1567,357.3,426.8,.047,.055,2.74),(1568,357.3,427.0,.061,.068,3.16),
 (1569,357.3,427.2,.082,.089,4.39),(1570,357.3,427.4,.106,.111,5.41),
 (1571,357.3,427.7,.130,.142,6.90),(1572,357.2,428.1,.159,.170,8.04),
 (1573,356.9,428.7,.232,.225,11.19),(1574,356.9,428.8,.250,.252,12.09),
 (1575,357.0,428.8,.331,.293,15.29),(1576,357.1,429.4,.378,.367,17.36),
 (1577,356.7,431.4,.415,.429,19.08),(1578,356.8,431.6,.456,.470,20.56),
 (1579,356.8,432.1,.48,.483,21.51),(1580,356.9,432.2,.536,.551,23.30),
 (1582,356.9,433.1,.613,.625,24.58),(1584,356.95,433.1,.659,.671,25.47),
 (1586,356.98,433.6,.701,.718,25.97),(1588,357.,433.7,.762,.763,25.94),
 (1590,357.07,433.6,.805,.815,25.6),(1591,357.08,433.85,.792,.80,24.6),(1592,357.10,434.1,.852,.850,24.85),
 (1594,357.22,434.,.899,.899,22.77),(1596,357.27,433.9,.92,.919,20.94),
 (1598,357.30,433.7,.942,.936,19.43),(1599,357.35,433.6,.928,.932,18.14),(1600,357.35,433.4,.969,.962,17.75),
 (1601,357.30,433.1,.971,.977,17.11),(1602,357.26,433.,.951,.963,15.66),
 (1603,357.19,432.7,1.,.998,14.97),(1605,357.06,432.3,.996,.996,12.26),
 (1607,357.,432.,1.,1.,11.52)]

def draw(t,s,im):
    if t<1563:return
    if t<=1607:
        x,y,sx,sy,b=kf(t,APPROACH)
    else:
        x,y,sx,sy=357.,432.,1.,1.
        b=kf(t,FOCUS)[0]
    raw=frontal() if t<=1602 else figure(t,2)
    # Integrate in camera space, before reducing the subject to a tiny speck.
    # The padded plane is transparent to prevent rectangular edges in the blur.
    d=max(1,int(2*b/min(sx,sy)/2.45))
    dw,dh=max(9,raw.shape[1]//d),max(12,raw.shape[0]//d)
    small=size(raw,dw,dh,cv.INTER_AREA) if d>1 else raw
    ratio_x=sx*W/dw
    ratio_y=sy*H/dh
    small=cv.GaussianBlur(small,(0,0),sigmaX=b/ratio_x,sigmaY=b/ratio_y,borderType=cv.BORDER_CONSTANT)
    ox=x+(X0-357.)*sx
    oy=y+(Y0-432.)*sy
    iw=math.ceil(W*sx*s)+1
    ih=math.ceil(H*sy*s)+1
    ix,iy=math.floor(ox*s),math.floor(oy*s)
    A=np.float32([[s*ratio_x,0.,ox*s-ix+(s*ratio_x-1)*.5],
                  [0.,s*ratio_y,oy*s-iy+(s*ratio_y-1)*.5]])
    z=cv.warpAffine(small,A,(iw,ih),flags=cv.INTER_CUBIC)
    roi=im[iy:iy+ih,ix:ix+iw]
    roi[:]=cv.add(cv.multiply(roi,alpha3(255-z[:,:,3]),scale=1./255),z[:,:,:3])
