"""The threshold and the three typeset walls behind the turning figure.
The camera moves on twos interleaved with held beats in the first room.
"""
from gfx import *
from scenes import typeworld_letters as L, typeworld_person as P
from scenes.typeworld_gate import heart, lens
from scenes.typeworld_break import scatter
from scenes import typeworld_chamber as chamber, typeworld_rear as rear

def phase(n):
    # There really are three identical 60 Hz samples at a rest.
    if 2046<=n<2078:
        f=int(n)
        if (f-2047)%3==0:return f-1+(n-f)*2
        if (f-2046)%3==0:return float(f)
    return n

def soften(a,bx,by):
    if bx<.3 and by<.3:return a
    if max(bx,by)>7.3:
        h,w=a.shape[:2]
        d=max(1,min(4,int(min(bx,by)/1.2)))
        if d>1:
            p=size(a,w//d,h//d,cv.INTER_AREA)
            return size(soften(p,bx/d,by/d),w,h)
    return cv.GaussianBlur(a,(0,0),max(.24,bx),sigmaY=max(.24,by))

def panel(dst,q,c,b=0,alpha=1.):
    m=frame(1,0,channels=1)
    poly(m,q,round(255*alpha))
    if isinstance(b,tuple):m=soften(m,*b)
    elif b:m=blur(m,b)
    if np.ndim(c)==1:src=np.full_like(dst,rgb(c))
    else:src=c
    return over(dst,src,m)

def room(t):
    # Wires of light converge towards the yawing vanishing point.
    c=frame(1,(2,2,4))
    y0,p0,y1,p1,focus=kf(t,[(2046,434,115,277,96,3.5),(2048,422,94,291,83,2.86),
        (2049,410,79,296,73,2.3),(2051,405,65,308,49,1.6),
        (2052,395,51,317,36,1.27),(2054,390,38,332,23,1.08),
        (2055,385,30,342,15,.93),(2057,378,21,348,7,.86),
        (2058,375,15,353,5,.9),(2060,370,11,357,3,1.),(2063,368,9,359,2,1.)])
    fade=ramp(t,2059,2056)
    if fade:
        a=frame(1,0,channels=1)
        for i in range(-31,31):
            if i==0:continue
            v=round(62*(.45+.55*ramp(t,2046,2052))/(1+.122*i*i)*fade)
            path(a,[(0,y0+p0*i),(720,y1+p1*i)],v,round(1.13+i*i*.146))
        for i in range(-28,28):
            u=387.5+p0*.82*i
            z=line(t,2046,151,2054,85)
            path(a,[(u-z,-320),(u+z,1010)],round(31*(.24+.76/(1+i*i))*fade*ramp(t,2055,2048)),2)
        v=blur(a,focus*1.28)
        c=cv.add(c,alpha3(v))
        path(a,[(0,y0),(720,y1)],round(80*fade),1)
        m=frame(1,0,channels=1)
        path(m,[(0,y0),(720,y1)],round(100*fade),1)
        c=cv.add(c,alpha3(blur(m,line(t,2046,.59,2051,.81,2056,.74))))
    # A second black wall catches the light under the first Her.
    if 2048<=t<2060:
        x,dx,p=kf(t,[(2048,761,111,.8),(2051,640,93,.7),(2052,554,78,1.),
                      (2054,362,70,1.),(2055,244,70,1.),(2057,102,40,.9),
                      (2058,-281,42,.53),(2060,-842,36,.1)])
        c=panel(c,[(x,0),(x+356,0),(x+460,242),(x+283,720),(x+dx,720)],(34,34,36),5.7,p)
        c=chamber.mirror(c,t,x,dx,p)
    if t<2049:
        if t<2048:
            c=panel(c,[(627,626),(684,792),(642,786),(620,667)],(132,145,133),12.,.86*ramp(t,2048,2046))
        x,y,f=kf(t,[(2046,519,251,.68),(2048,654,558,.13),(2049,795,679,0.)])
        c=panel(c,[(x-72,-170),(x-42,-170),(x+54,y),(x+14,y)],(29,47,48),14.2,f)
        x,y,f=kf(t,[(2046,395,589,.86),(2048,542,723,.42),(2049,703,897,0.)])
        c=panel(c,[(x,y),(x+33,y+42),(x+93,795),(x+40,803)],(51,70,84),7.4,f)
    if 2059<t<2063:
        k=line(t,2059,0.,2060,.04,2061,1.,2063,0.)
        c=panel(c,[(-240,-27),(523,-30),(364,395),(42,331)],(36,40,44),52,k)
        c=panel(c,[(-216,-166),(19,-32),(392,460),(-188,206)],(54,3,4),71,.87*k)
    return c

# End points of the vertical edge closest to the corner of the room. The
# two slopes are independent. No finite quadrilateral fits the whole turn,
# because the plane passes behind the eye.
_OUTER=[
# t       x    y     x     y      top    bottom   trim    horizontal focus
 (2057, 814, -66, 864,827, -.83, .79, 48,10.),
 (2058, 614, -29, 653,690, -.76, .72, 71,10.),
 (2060, 440,  32, 472,665, -.61, .59, 83,8.),
 (2061, 300,  54, 321,660, -.48, .42, 89,6.),
 (2063, 156,  49, 169,669, -.25, .20,111,5.),
 (2064,  24,  26,  30,694, -.064,.032,98,5.),
 (2066, 574,  53, 587,658, .101,-.117,86,5.),
 (2067, 468,  95, 479,616, .248,-.252,62,4.4),
 (2069, 386, 123, 392,588, .397,-.387,52,3.6),
 (2070, 324, 143, 332,568, .534,-.523,41,3.),
 (2072, 278, 159, 283,553, .661,-.663,34,2.5),
 (2073, 245, 173, 249,539, .811,-.815,28,2.25),
 (2075, 219, 182, 222,532, .949,-.954,25,1.93),
 (2076, 200, 189, 204,526, 1.11,-1.12,21,1.72),
 (2078, 186, 199, 189,524, 1.26,-1.31,18,1.65),
 (2079, 173, 202, 176,525, 1.43,-1.52,17,1.74),
 (2080, 169, 205, 172,526, 1.49,-1.62,16,1.81),
 (2081, 161, 205, 164,526, 1.59,-1.85,15,1.87),
 (2082, 155, 208, 158,529, 1.73,-1.96,14,1.96),
 (2083, 148, 209, 150,532, 1.81,-2.18,13,2.11),
 (2084, 140, 209, 142,542, 1.94,-2.35,12,2.28),
 (2085, 132, 207, 135,551, 2.13,-2.53,11,2.51),
 (2086, 121, 205, 123,569, 2.25,-2.84,11,2.72),
 (2087, 110, 202, 112,582, 2.38,-3.06,10,2.98),
 (2088,  97, 194, 100,596, 2.50,-3.32,10,3.17),
 (2089,  88, 189,  92,606, 2.59,-3.42,9,3.45),
 (2090,  75, 184,  78,617, 2.68,-3.53,9,3.74),
 (2091,  59, 174,  62,635, 2.86,-3.69,8,4.06),
 (2092,  40, 160,  43,655, 3.03,-3.83,8,4.36),
 (2093,  18, 143,  18,683, 3.22,-4.00,7,4.78),
 (2094,  -7, 139,  -6,700, 3.33,-4.26,7,5.41),
 (2095, -33, 111, -34,744, 3.49,-4.46,6,5.91)]
# All the glass plates have their own depth, producing parallax between
# the coral, yellow, scarlet and brass layers when the viewer turns away.
_GLASS=[
# t       left shell    coral       yellow        scarlet      brass     deep black
 (2058, 800,1960, 824,1890, 937,1730, 1040,1690, 1162,1533, 1200,1321),
 (2060, 563,1500, 578,1463, 710,1280,  763,1190,  883,1110,  948,1060),
 (2061, 413,1128, 426,1075, 523,992,   595,940,   750,915,   804,865),
 (2063, 288,949,  302,913,  365,820,   413,762,   504,675,   554,632),
 (2064, 169,652,  194,610,  258,557,   281,533,   324,482,   368,442),
 (2066, 70,531,   97,489,   133,426,   163,390,   195,340,   230,298),
 (2067,-35,405,    8,395,    29,328,    68,291,    78,211,   108,177),
 (2069,-175,320, -140,299,  -89,248,   -93,202,   -42,115,    12,83),
 (2070,-267,279, -221,268, -198,183,  -177,133,   -94,27,    -52,-4),
 (2072,-385,240, -330,222, -284,148,  -251,66,   -151,-46,  -111,-76),
 (2073,-418,209, -411,184, -378,109,  -317,9,    -211,-98,  -171,-112),
 (2075,-428,186, -445,152, -406,67,   -350,-54,  -241,-163, -217,-179),
 (2076,-467,169, -490,129, -456,34,   -414,-103, -298,-214, -272,-224),
 (2078,-496,155, -554,107, -505,-25,  -471,-155, -346,-254, -323,-274),
 (2079,-511,145, -558,84,  -540,-68,  -509,-199, -388,-280, -347,-301),
 (2080,-556,140, -599,74,  -574,-96,  -543,-224, -418,-314, -383,-348),
 (2081,-569,132, -610,58,  -595,-125, -558,-250, -453,-349, -407,-379),
 (2082,-589,126, -628,41,  -611,-158, -576,-292, -464,-380, -425,-401),
 (2083,-604,120, -656,20,  -647,-184, -611,-327, -510,-412, -462,-432),
 (2084,-622,113, -671,0,   -659,-222, -636,-351, -547,-446, -513,-469),
 (2085,-653,108, -690,-21, -701,-253, -667,-384, -577,-514, -541,-534)]
@lru_cache(1)
def atmosphere():
    y,x=np.mgrid[:720,:720].astype('f')
    v=1.-.144*((x-359.5)**2+(y-359.5)**2)/129600.
    return np.clip(v,0,1)

def corridor(im,t):
    if t<2057 or t>=2095:return im,0
    x,y,u,d,mt,mb,edge,bx=kf(t,_OUTER)
    if 2064<t<2066:
        # Pivot across the front of the plate. The corner switches sides.
        h=ramp(t,2064,2066)
        x,y,u,d,mt,mb,edge,bx=mix([24,26,30,694,-.064,.032,98,5],
            [-108,-16,-97,738,.101,-.117,86,5],h)
    front=t<=2064
    sign=1 if front else -1
    if 2064<t<2066:sign=1
    xl,yr=x,y
    def side(near_x,far_x,pad=0):
        left,right=near_x,far_x
        return np.float32([[left,y+(left-x)*mt-pad],[right,y+(right-x)*mt-pad],
            [right+u-x,d+(right-x)*mb+pad],[left+u-x,d+(left-x)*mb+pad]])
    far=1010 if sign>0 else -260
    if 2064<t<2066:far=mix(790.,574.,ramp(t,2064,2066))
    q=side(x,far)
    shell=side(x-sign*edge,far+sign*edge,line(t,2064,18.,2067,15.,2076,7.,2086,4.))
    im=panel(im,shell,(36,36,16),max(1.1,bx*.7),.96)
    if t>2066:
        for j,col in [(1,(13,40,26)),(4,(30,32,14)),(8,(19,36,23))]:
            a=q[:2]-[0,j*2.5]
            path(im,a,col,1.62)
    path(im,q[2:]+[0,3.2],(77,36,43),5.5)
    path(im,q[:2]-[0,4.2],(43,89,61),2.)
    color=mul(np.full_like(im,(255,255,245)),(1.,1.,1.))
    val=np.minimum(1.028,atmosphere()+line(t,2057,.036,2060,.112,2064,.03,2066,.07,
        2069,.033,2072,.042,2076,.027,2079,.026,2086,.013,2093,-.005))
    color=cv.multiply(color,alpha3(val),dtype=cv.CV_8U)
    im=panel(im,q,color,(bx,1.8+bx*.23))
    def gl(a,x,y,g):
        c=(x+y)*.5
        return a+(c-a)*g
    xa,xb,ca,cb,ya,yb,ra,rb,ba,bb,ka,kb=kf(t,_GLASS)
    if t>=2085:xb=x-line(t,2085,24,2092,14)
    if t>=2093:return im,0
    def surface(a,b,f,shift=0):
        # Tilt and height follow the same moving horizon as the front pane.
        a=max(-110,a);b=min(b,840)
        z1=(y+(a-x)*mt); z2=(y+(b-x)*mt)
        z3=d+(b-x)*mb; z4=d+(a-x)*mb
        l=(z1+z4)*.5+shift; r=(z2+z3)*.5+shift
        xa=(z4-z1)*f*.5; xb=(z3-z2)*f*.5
        dx=(u-x)*f*.51
        return np.float32([[a-dx,l-xa],[b-dx,r-xb],[b+dx,r+xb],[a+dx,l+xa]])
    # The black recess shows at grazing angles as the coloured planes slide
    # past each other. Its edge stays attached to the white outer wall.
    m=ramp(t,2068,2072)
    if m>0:
        qb=surface(xa,xb,line(t,2070,.56,2075,.613,2085,.69,2093,.73))
        im=panel(im,qb,(1,1,1),(line(t,2070,7,2078,4.,2088,6.),14.),m)
        if t>2075:
            path(im,[qb[1]+[-24,-18],qb[1]+[-24,16]],(102,103,100),3.5)
            h=line(t,2078,4.,2085,16)
            path(im,[[xb-22,411],[xb-17,401],[xb-31,415],[xb-18,413],[xb-19,420]],(52,50,51),.66)
            path(im,[[xb-50,422],[xb-46,422],[xb-44,434]],(34,37,33),1.)
    if t<2085:
        ca=max(-145,ca)
        c=surface(ca,cb,line(t,2058,.631,2064,.60,2070,.604,2076,.596,2083,.57))
        cast=mul(np.full_like(im,(231,183,158)),(1.,1.,1.))
        cast=cv.multiply(cast,alpha3(np.clip(atmosphere()-.04,0,1)),dtype=cv.CV_8U)
        im=panel(im,c,cast,(line(t,2060,17.,2066,12.,2070,7.,2072,2.8,2078,1.2),line(t,2060,22.,2069,15.,2073,7.,2076,2.1)))
        if t>=2075:
            q=c[:2];path(im,q,(36,92,76),1.17)
            path(im,c[2:],(147,19,68),1.33)
        if t<2079:
            yellow=surface(ya,yb,line(t,2058,.47,2064,.432,2069,.423,2072,.416,2076,.364))
            im=panel(im,yellow,cv.multiply(np.full_like(im,(255,232,156)),alpha3(atmosphere()),dtype=cv.CV_8U),8.1)
            if t>2069:im=panel(im,surface(yb,yb+14,.34),(51,20,11),6.,.8*ramp(t,2069,2074))
        if t<2075:
            if t>2065:
                q=surface(ra-7,rb+line(t,2067,11.,2072,31.,2075,51.),.327)
                im=panel(im,q,(61,31,12),7.,ramp(t,2065,2072))
            im=panel(im,surface(ra-4,rb+8,.371),(255,152,44),6.7,.87)
            im=panel(im,surface(ra,rb,.351),cv.multiply(np.full_like(im,(191,63,37)),alpha3(atmosphere()),dtype=cv.CV_8U),9.9)
        if t<2072:
            im=panel(im,surface(ba-3,bb+line(t,2064,11.,2069,28.,2071,31.),.218),(29,13,0),5.)
            im=panel(im,surface(ba,bb,.196),(238,233,132),(3.7,2.5))
            im=panel(im,surface(bb-14,bb+2,.199),(147,146,63),(5.4,7.1))
            im=panel(im,surface(ba-2,ba+12,.192),(252,227,130),4.3)
            im=panel(im,surface(ka-8,kb+10,.118),(36,31,18),2.6)
            im=panel(im,surface(ka,kb,.101),(206,204,199),2.63)
            im=panel(im,surface(ka+6,kb-4,.078),(12,12,15),1.63)
            im=panel(im,surface(ka,kb,.096),(160,156,131),4.3,.24)
            im=panel(im,surface(ka+18,kb-13,.078),(3,3,4),1.48)
            im=panel(im,surface(ka+5,ka+17,.073),(181,178,173),1.2,.47)
            # Tiny silver twinkle on the far door.
            cc=(ka+kb)*.5
            a=surface(cc-9,cc+6,.004)
            path(im,[(cc-13,a[0,1]),(cc+14,a[0,1])],(134,101,122),1.)
        # Successive reflections of the bright slits on the rotating glass.
        if 2058<t<2076:
            a,b,cx,cy,w,f=kf(t,[(2060,596,650,706,472,18,.54),(2061,446,515,675,485,17,.6),
               (2063,319,362,551,481,14,.5),(2064,221,271,435,470,14,.65),
               (2066,138,181,334,461,13,.83),(2067,59,110,252,462,11,.85),
               (2069,-9,49,202,458,10,.95),(2070,-69,8,159,450,9,.84),
               (2072,-109,-21,130,448,7,.79),(2073,-168,-83,113,446,6,.6),
               (2075,-199,-142,93,440,5,.37)])
            bars=frame(1,0,channels=1)
            for k,r,h,g in [(a-27,253,404,12),(a,126,204,w),(a+14,311,411,w),
                 (b,456,541,w),(b+32,481,565,w),(cx,cy+56,cy+81,w),
                 (cx-95,198,236,w*.59),(cx+35,137,181,w*.79),(b+61,223,251,w*.64)]:
                box(bars,k,r,k+g,h,204)
            im=over(im,np.full_like(im,(255,251,236)),mul(blur(bars,3.4),f))
    return im,(ca,cb)

def wires(im,t):
    if not 2057<=t<=2079:return im
    x,y,p,dx,ang,alpha=kf(t,[(2057,758,352,13,108,0,0.),
        (2058,602,355,11.3,117,-.027,.9),(2060,442,356,10.67,115,-.05,.9),
        (2061,289,356,10.,108,-.03,.965),(2063,142,356,9.75,126,-.014,1.),
        (2064,19,357,9.4,96,-.012,.96),(2066,611,359,9.2,113,-.023,.89),
        (2067,505,359,8.75,117,-.034,.82),(2069,414,359,7.9,91,-.046,.78),
        (2072,297,359,7.2,74,-.065,.66),(2076,212,359,6.5,48,-.087,.6),
        (2079,181,359,6.,34,-.131,.15)])
    if 2064<t<2066:return im
    a=frame(1,0,channels=1)
    for i in range(-24,24):
        power=1./(1.+.006*(i-4)**2)
        path(a,[[x-dx*.5,y+i*p-dx*.5*ang],[x+dx*.5,y+i*p+dx*.5*ang]],round(159*power),1)
    a=blur(a,.991)
    return cv.add(im,tint(a,np.array((118,103,55))*alpha))

# The floating hearts are separate from both the walls and the torso. The
# centres here are screen positions, before the highlights are attached.
_ORBITS=[
 [(2046,278,413,13,1.,5.1),(2048,256,421,15,.94,6.2),(2049,211,423,16,1.,6.8),
  (2051,155,435,18,.9,9.7),(2052,86,439,19,.88,10.1),(2054,-95,453,22,.83,12.)],
 [(2046,464,202,10.2,.83,4.6),(2048,441,200,10.8,.76,5.2),(2049,403,197,11,.82,5.2),
  (2051,329,192,11.4,.72,5.),(2052,259,187,11.4,.76,5.8),(2054,160,224,11.5,.92,6.6),(2055,28,230,13.2,.73,8.4),(2057,-230,241,17.,.4,9.)],
 [(2046,54,217,7.3,.49,6.2),(2048,-17,216,9.,.54,6.3),(2049,-110,208,9.4,.56,6.)],
 [(2046,221,44,5.,.34,6.2),(2048,188,33,5.5,.43,6.5),(2049,146,18,6.,.45,6.1),(2051,39,-42,7.,.44,6.)],
 [(2049,451,148,6.8,.0,6.2),(2051,219,163,7.5,.62,6.5),(2052,120,162,9.5,.57,7.1),(2054,-49,175,12.,.5,7.6)],
 [(2051,643,610,13.,.59,9.6),(2052,549,632,16,.71,8.7),(2054,435,615,15,.81,7.5),
  (2055,306,643,11.6,.83,6.),(2057,136,651,11.8,.66,6.4),(2058,-92,656,14.1,.52,7.5)],
 [(2051,726,414,13.7,.39,11.),(2052,557,462,13.4,.83,8.2),(2054,420,459,13.,.79,6.9),
  (2055,337,465,13.9,.69,7.),(2057,242,485,12.5,.63,6.3),(2058,123,487,13.8,.56,6.),(2060,-68,510,17,.56,7.)],
 [(2054,798,92,17,.55,13.),(2055,722,128,19.1,.62,9.9),(2057,633,157,17.6,.72,8.7),
  (2058,526,172,17.2,.7,8.4),(2060,316,181,14.7,.45,9.8),(2061,173,186,13.6,.26,16.),(2063,-94,206,15.,.18,21.)],
 [(2055,651,115,6.,.62,5.),(2057,527,116,5.7,.46,5.2),(2058,389,122,5.3,.42,4.),
  (2060,121,146,5.2,.63,4.),(2061,12,170,7.2,.49,6.),(2063,-147,170,8.7,.38,7.)],
 [(2066,812,318,9.1,.5,6.),(2067,636,333,7.8,.65,5.),(2069,527,345,7.,.79,4.2),
  (2070,446,341,7.8,.83,4.6),(2072,359,344,7.,.74,4.),(2073,306,347,6.8,.69,3.8),(2075,233,349,6.1,.38,4.)],
 [(2069,827,353,8.4,.63,6.),(2070,708,349,7.2,.51,3.9),(2072,606,362,3.4,.79,2.4),
  (2073,513,362,3.7,.86,2.1),(2075,450,363,3.5,.61,2.),(2076,368,368,3.6,.52,2.3)],
 [(2072,609,61,5.2,.36,4.),(2073,584,89,5.5,.51,3.),(2075,518,107,4.3,.64,2.65),
  (2076,466,145,3.7,.76,2.1),(2078,425,176,3.2,.87,2.0),(2079,395,198,3.1,.79,2.05),
  (2080,384,210,2.9,.85,1.9),(2082,358,224,2.8,.82,1.8),(2084,339,236,2.5,.83,1.6),
  (2086,321,241,2.3,.92,1.5),(2089,304,255,2.2,.6,1.4),(2091,295,260,2.1,.25,1.4)],
 [(2079,739,61,4.9,.45,2.8),(2080,638,103,3.8,.51,2.5),(2081,593,132,3.1,.69,2.5),
  (2083,529,180,2.6,.71,2.1),(2086,459,226,2.2,.63,1.6),(2089,411,251,2.2,.46,1.5)],
 [(2072,738,670,3.6,.48,2.4),(2073,709,598,3.9,.64,2.4),(2075,625,569,3.7,.78,2.2),
  (2076,533,542,3.2,.68,2.1),(2078,473,509,3.1,.71,2.),(2080,409,471,3.2,.66,2.1)],
 [(2073,744,781,4.6,.57,2.5),(2075,534,666,4.6,.62,2.3),(2076,511,677,4.2,.78,2.35),(2078,518,662,4.2,.75,2.3),
  (2080,427,593,3.3,.56,2.2),(2083,364,538,3.1,.49,2.1),(2085,334,522,2.6,.22,2.)]]
def hearts(im,t):
    for traj in _ORBITS:
        if t<traj[0][0] or t>traj[-1][0]:continue
        x,y,w,p,b=kf(t,traj)
        if x<-7*w or x>720+7*w:continue
        # A red outer facet and a dim centre with a small ivory window.
        if t<2060:
            g=chamber.icon(x,y,w,p,b,t)
        else:g=heart(frame(),x,y,w,0,p,b)
        im=cv.add(im,g)
    return im

def room_title(im,t,s,occlusion=0):
    if t<2048.1:return im
    if t<2052:
        # The title first breaks through a fan of mirrored slits.
        x,alpha=kf(t,[(2048,778,.18),(2049,642,.48),(2051,503,.83),(2052,456,1.)])
        m=L.mask('H',L.rect(x+130,340,300,360,-9),s)
        a=cv.max(mul(soften(m,8*s,4*s),alpha),mul(chamber.shutters(t,s),.28))
        return cv.max(im,alpha3(a))
    group=1 if t<2065 else 2
    a=frame(s,0,channels=1)
    for g in ([group] if t<2084 else [group,3]):
        for word in ('Her' if g!=3 else 'He'):
            tab='wall'+str(g)+'_'+word
            q=L.quad(t,tab)
            if q[:,0].min()>775 or q[:,0].max()<-55:continue
            extra=(.35,.16)
            if word=='H' and g==2:extra=(.605,.16)
            if word=='r':extra=(.38,.16)
            if word=='e' and t>=2072:extra=(.428,.16)
            q=q.mean(0)+(q-q.mean(0))*.83
            if q[1,0]<q[0,0]:q=q[[1,0,3,2]]
            m=L.mask(word,q,s,extra=extra)
            if g==1 and t<2059:m=over(m,chamber.letter(m.copy(),t,s,word),.22)
            if word=='r' and occlusion:
                xl,xr=occlusion
                if t<2065:
                    m[:,int(max(0,xl)*s):]=0
                elif t<2085:
                    m[:,:int(max(0,xr)*s)]=0
                    if t>=2076:
                        # The reverse r is clipped by the row of glass panels.
                        x=line(t,2076,210,2078,193,2080,179,2084,155)
                        r=int(max(0,x)*s)
                        m[:,:r]=mul(m[:,:r],.97)
                if 2064<t<2066:m[:]=0
            if g==3:m=mul(m,line(t,2084,.15,2086,.68,2089,.96,2093,.87))
            a=cv.max(a,m)
    if t<2058:a=chamber.glare(a,t,s)
    b,c=kf(t,[(2052,8.4,3.9),(2054,6.6,3.1),(2055,5.7,3.2),(2057,7.1,2.8),
        (2058,4.6,2.7),(2060,5.7,2.4),(2063,5.7,2.2),(2066,5.5,2.2),
        (2069,4.4,1.92),(2072,3.6,1.62),(2073,2.8,1.49),(2075,2.6,1.42),
        (2076,2.8,1.46),(2078,2.45,1.4),(2082,1.9,1.18),(2092,1.16,1.1),(2113,1.6,1.5)])
    z=soften(a,b*s*.56,c*s*.76)
    if 2052<=t<2058:
        z=chamber.pan(z,t,s)
    a=over(z,blur(a,.93*s),line(t,2052,.025,2054,.042,2055,.087,2058,.185,2061,.198,2064,.22,
          2066,.39,2072,.46,2075,.54,2078,.36,2082,.32,2089,.06))
    k=line(t,2052,238,2054,243,2055,239,2057,224,2058,237,2060,245,2064,235,2066,230,
           2067,224,2069,226,2070,232,2072,231,2073,227,2075,211,2076,210,2078,198,
           2079,186,2080,179,2081,163,2082,145,2083,129,2084,111,2085,94,2086,77,
           2087,64,2088,54,2089,49,2090,45,2092,39,2094,31,2100,25,2109,22,2114,14,2116,0)
    shade=np.clip(1.-line(t,2052,.195,2058,.14,2064,.17,2069,.22,2076,.175,2084,.158,2115,.28)*lens(s),0.,1.)
    layer=cv.multiply(a,shade,scale=k/255.,dtype=cv.CV_8U)
    if t<2058:
        layer=chamber.beams(layer,t,s)
    return cv.max(im,alpha3(layer))

def person(im,t,s):
    if t>=2095:return im
    if t>=2075:
        return reflection(im,scatter(t,s),t,s)
    p=rear.actor(t,s) if t<2060 else P.actor(t,s)
    if 2068<t<2075:
        for side,quad in [(0,P._LEFT_ARM),(1,P._RIGHT_ARM)]:
            cord=kf(t,quad)[:-1].reshape(3,3,2)
            x=int(cord[1:,0,0].min()*s);r=int(cord[1:,2,0].max()*s)
            yy=cord[1,:,1].mean()
            k=ramp(t,2068,2073)
            for y,h,color in [(2,11,(164,107,46)),(18,15,(209,48,41)),(35,7,(97,83,58))]:
                h=round(s*h)
                j=round(s*(yy+y))
                slit=p[j:j+h,x:r,:3]
                a=p[j:j+h,x:r,3]
                slit[:]=over(slit,tint(a,color),(.65 if not side else .38)*k)
    b=line(t,2046,5.4,2048,4.6,2049,3.6,2051,2.6,2052,2.1,2055,2.2,2058,1.7,
           2061,1.48,2064,1.68,2067,1.32,2072,1.3,2075,1.0)
    if t<2060:
        p=chamber.turn(p,t,s,b)
    else:p=blur(p,b*s)
    return reflection(im,p,t,s)

def reflection(im,p,t,s):
    k=line(t,2066,0,2069,.43,2072,.60,2075,.65,2078,.68,2085,.72,2089,.56,2094,.25)
    if k>0:
        y=line(t,2067,1234,2069,1165,2070,1132,2072,1097,2073,1065,2075,1036,
               2076,1011,2078,991,2079,976,2080,970,2081,963,2082,958,2083,954,2085,952,
               2086,954,2087,956,2088,960,2089,964,2090,970,2091,980,2096,1013)
        mat=[[1,0,0],[0,-1,round(y*s)-1]]
        r=transform(p,mat,im.shape[1::-1])
        im=cv.add(im,mul(blur(r[:,:,:3],2.43*s),k))
    return cv.add(cv.multiply(im,alpha3(255-p[:,:,3]),scale=1/255.),p[:,:,:3].copy())

def gallery(n,s):
    t=phase(n)
    im=room(t) if t<2063 else frame()
    if t<=2058:im=hearts(im,t)
    im,block=corridor(im,t)
    im=wires(im,t)
    if t>2058 and t<2092:im=hearts(im,t)
    if s>1:im=size(im,s*720)
    im=room_title(im,t,s,block)
    if t<2060:im=chamber.flashes(im,t,s)
    if t>=2078:
        from scenes import typeworld_type as lyrics
        lyrics.im(t,s,im)
    im=person(im,t,s)
    if t>=2078:
        lyrics.article(t,s,im)
        lyrics.stack(t,s,im)
    # Blue and red spill in the specular highlights of the fast pan.
    focus=line(t,2046,2.34,2049,1.89,2052,1.77,2055,1.96,2058,1.69,2063,1.48,
            2066,1.42,2069,1.19,2072,1.06,2076,.99,2080,.86,2095,.77)
    im=blur(im,focus*s)
    if t<2075:
        y=cv.cvtColor(im,cv.COLOR_RGB2GRAY)
        cb=blur(cv.cvtColor(im,cv.COLOR_RGB2YCrCb),1.83*s);cb[:,:,0]=y
        im=cv.cvtColor(cb,cv.COLOR_YCrCb2RGB)
    return grain(im,t,.98,390)
