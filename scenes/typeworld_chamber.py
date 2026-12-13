"""Front-to-back reflections in the first, nearly black part of the room."""
from gfx import *
from scenes import typeworld_letters as L

def mirror(im,t,x,dx,power):
    # Reflected wires belonging to the reverse side of the mirror.
    g=frame(1,0,channels=1)
    for k in range(-15,16):
        slope=line(t,2048,.034,2051,.078,2054,.104,2057,.157,2058,.258)
        y=357+k*line(t,2048,42.,2052,26.7,2055,20.,2058,14.)
        u=x+dx*y/720
        path(g,[(u,y),(u+385,y+slope*k*17)],round(power*18/(1.+.021*k*k)),1.5+abs(k)*.65)
    g=mul(blur(g,line(t,2048,3.5,2051,2.51,2054,2.1)),.47)
    im=cv.add(im,alpha3(g))
    a=frame(1,0,channels=1)
    for j in (-1,0,1):
        u=x+15+j*10.
        poly(a,[(u,-25),(u+8,-25),(u+dx+8,751),(u+dx,751)],round(8*power))
    im=cv.subtract(im,alpha3(blur(a,5.4)))
    return im

def icon(x,y,k,p,b,t):
    # A floating red stepped contour, a cloudy centre and an anamorphic
    # glint on the upper-left inside corner. The projection folds as it
    # moves to grazing view on each side of the shot.
    z=np.float32([[-4,-2],[-3,-2],[-3,-3],[-1,-3],[-1,-2],[1,-2],[1,-3],[3,-3],
          [3,-2],[4,-2],[4,0],[3,0],[3,1],[2,1],[2,2],[1,2],[1,3],[-1,3],
          [-1,2],[-2,2],[-2,1],[-3,1],[-3,0],[-4,0]])
    yaw=(x-354.)/367.
    roll=line(t,2046,-13.,2049,-7.,2052,-3.,2055,2.4,2058,5.)
    tilt=roll-yaw*line(t,2046,24.,2052,19.,2058,18.)
    h=line(t,2046,1.14,2049,1.08,2054,1.03,2057,1.09)
    r=1.-min(.45,abs(yaw)*.19)
    skew=.075*np.sign(yaw)
    def view(shape):
        return L.rotate(np.asarray(shape)@np.array([[r,0.],[skew,h]])*k,tilt)+[x,y]
    g=frame()
    poly(g,view(z),(77,9,11))
    poly(g,view(z*.79),(54,54,54))
    poly(g,view(z*.64),(51,59,60))
    head=np.array([-2.27,-1.65])
    poly(g,view(np.array([[-.83,-.42],[.71,-.54],[.72,.59],[-.77,.47]])+head),(196,202,204))
    poly(g,view(np.array([[-.78,-.78],[-.42,-.88],[-.23,.93],[-.49,1.24]])+head),(193,190,184))
    g=blur(g,.918*b)
    M=cv.getRotationMatrix2D((x,y),9.1,1.)
    g=over(g,transform(g,M,(720,720)),.36)
    return mul(g,p*.946)

def prism(a,s,x,y,w,h,up=0.,skew=0.,v=255):
    q=np.float32([[x,y],[x+w,y+up],[x+w+skew,y+up+h],[x+skew,y+h]])
    poly(a,q,int(round(v)),s)
    return a

def shutters(t,s):
    # Separately moving reflections become an H on the approaching wall.
    a=frame(1,0,channels=1)
    x,k,lum=kf(t,[(2048,793,.79,.21),(2049,588,.98,.84),(2051,504,1.0,.94),(2052,396,1.06,1.)])
    def mark(x0,y0,w,h,du,sx,level):
        u=x+(x0-504)*k
        prism(a,1,u,y0,w*k,h,du,sx,level*lum)
    if t<2050:
        mark(617,142,49,36,-33,1,202)
        mark(587,184,59,55,-23,6,207)
        mark(584,373,46,39,6,5,159)
        mark(558,236,128,6,-31,2,128)
        mark(553,264,194,5,-35,4,98)
    else:
        for q in [(500,241,21,35,-12,4,177),(560,198,37,61,-22,6,217),
              (613,126,42,21,-24,4,201),(652,177,37,62,-29,6,222),
              (681,191,35,41,-18,7,189),(618,234,80,37,-24,4,181),
              (559,293,170,20,-45,4,217),(582,362,39,54,-11,5,196),
              (665,348,64,89,4,7,206),(686,262,61,55,-14,4,144),
              (638,476,53,12,12,1,183),(610,506,69,6,17,0,103)]:
            mark(*q)
    ang=line(t,2048,.06,2051,.092)
    base=cv.GaussianBlur(a,(0,0),7.6,sigmaY=4.7)
    ghost=transform(base,[[1.+ang,.017,-72.],[0.,1.03,-10.]],(720,720))
    m=over(base,ghost,.34)
    m=over(m,shift(base,-12,5),.22)
    if s>1:m=size(m,720*s)
    return m

def letter(m,t,s,word):
    if word=='H':
        if t<2054.8:
            if t<2053.1:
                # The upper part is split from the first crossbar.
                prism(m,s,397,52,298,126,-41,3,0)
                prism(m,s,431,268,128,17,-34,2,0)
                prism(m,s,442,203,38,70,-24,6,250)
                prism(m,s,530,172,53,84,-24,10,250)
                prism(m,s,456,302,45,168,-9,16,255)
            else:
                # The far H upright has been absorbed by the first
                # narrow dark panel, leaving the crossbar to sweep by.
                prism(m,s,188,297,129,239,-23,3,0)
        if 2056<t<2057.7:
            prism(m,s,190,308,34,181,-4,8,142)
        if t>=2057.7:
            m=mul(m,.63)
        if 2054.7<t<2057.7:m=cv.dilate(m,np.ones((1,s*7+1),'u1'))
    elif word=='e':
        if t<2053.2:
            prism(m,s,596,262,145,59,-52,6,245)
            prism(m,s,620,323,51,121,-7,18,249)
            prism(m,s,649,344,145,42,-24,3,238)
        elif t<2054.6:
            prism(m,s,514,252,195,144,-39,14,240)
            prism(m,s,576,333,94,45,-6,0,171)
            prism(m,s,465,301,131,16,-21,7,245)
            prism(m,s,507,426,58,48,-4,6,236)
        elif t<2056.1:
            prism(m,s,521,290,79,131,-8,6,237)
            prism(m,s,378,247,69,66,-5,4,238)
            prism(m,s,354,366,302,68,0,0,243)
            prism(m,s,406,497,121,55,8,2,238)
        elif t<2057.9:
            prism(m,s,244,234,86,61,-5,5,249)
        else:
            prism(m,s,72,229,64,74,0,2,246)
    elif word=='r':
        if t<2056:m=shift(m,7*s,-4*s)
        if 2056.5<=t<2059:m=cv.dilate(m,np.ones((1,5*s+1),'u1'))
    return m

def glare(a,t,s):
    # Broken points of the capital letter caught above the main reflection.
    x,y,w,h,p=kf(t,[(2052,469,128,41,33,.94),(2054,546,156,84,69,.98),
         (2055,421,139,94,73,.96),(2057,334,88,65,31,.91),(2058,219,9,48,18,0.)])
    z=round(250*p)
    prism(a,s,x,y,w,h,-29,3,z)
    prism(a,s,x+w*.48,y-h*.71,w*.62,h*.75,-22,4,z)
    if t<2053.2:
        for q in ((506,130,44,34,-24,3,221),(529,166,59,41,-33,6,195),
              (665,139,79,32,-54,4,174),(693,113,52,42,-49,4,200),
              (580,184,28,45,-17,5,173),(490,411,37,13,12,5,243)):
            prism(a,s,*q)
    elif t<2054.8:
        prism(a,s,589,89,55,57,-31,3,227)
        prism(a,s,531,222,178,7,-51,2,144)
        prism(a,s,557,143,75,60,-19,7,233)
    elif t<2056:
        prism(a,s,473,91,57,63,-21,3,232)
        prism(a,s,429,141,95,66,-22,4,241)
        prism(a,s,641,48,55,62,-18,5,162)
    elif t<2058:
        prism(a,s,371,76,34,38,-10,5,224)
    return a

def pan(a,t,s):
    # During this yaw top and bottom rays shear in opposite directions.
    # Sample both rotating images of the letter, with separate foci.
    w,h=a.shape[1],a.shape[0]
    k=line(t,2052,1.,2054,.95,2055,.87,2057,.59,2058,.42)
    def drift(f):
        c=k*f
        return transform(a,[[1+.062*c,.021*c,-18*s*c],[.011*c,1+.063*c,-25*s*c]],(w,h),edge=cv.BORDER_REPLICATE)
    d=over(drift(-1.),drift(.83),.57)
    broad=over(drift(-.48),drift(.37),.52)
    m=over(a,over(d,broad,.56),line(t,2052,.73,2054,.61,2055,.58,2057,.54,2058,.43))
    p=shift(m,line(t,2052,11,2055,13,2057,18)*s)
    return over(m,p,line(t,2052,.27,2054,.17,2055,.11,2057,.13))

def beams(layer,t,s):
    # Slender, sharp streaks ride on top of the wider blurred lettering.
    a=frame(s,0,channels=1)
    if t<2053:
        for q in [(441,309,318,17,-58,1,207),(589,355,174,8,-30,3,182),
                (608,381,191,12,-30,2,231),(480,419,62,11,14,9,231),
                (470,458,28,21,10,5,188),(502,316,205,5,-29,2,254),
                (616,364,171,12,-7,2,193)]:prism(a,s,*q)
    elif t<2054.7:
        for q in [(394,307,365,13,-45,2,246),(487,372,290,11,-24,1,240),
                   (515,421,267,18,-3,2,243),(510,380,213,6,-32,2,249),
                   (534,230,158,5,-35,1,109)]:prism(a,s,*q)
    elif t<2056.5:
        prism(a,s,365,303,417,13,-33,1,249)
        prism(a,s,375,383,419,8,-21,1,239)
        prism(a,s,408,398,149,5,-18,1,228)
    a=blur(a,s*2.53)
    layer=cv.max(layer,a)
    return cv.add(layer,mul(blur(layer,14*s),line(t,2052,.023,2055,.005,2057,.001)))

def flashes(im,t,s):
    # Orbital glints remain visible through the type at oblique angles.
    if t<2049 or t>2059:return im
    z=frame(s,0,channels=1)
    specs=[]
    if 2050<=t<2053.2:
        u=line(t,2051,664,2052,531)
        specs=[(u,540,64,16,18),(u+117,554,57,13,26)]
    elif 2053.2<=t<2055:
        specs=[(404,595,60,15,14),(543,610,36,9,33),(376,76,14,30,-3)]
    elif 2055<=t<2057:
        specs=[(637,35,80,37,-27),(596,64,41,13,-9)]
    elif 2057<=t<2058:
        specs=[(352,85,49,26,-14),(659,56,73,13,-39)]
    for x,y,w,h,r in specs:prism(z,s,x,y,w,h,r,8,169)
    im=cv.add(im,tint(blur(z,7.23*s),(179,182,185)))
    x,y,rx,ry=kf(t,[(2049,1040,310,36,66),(2051,721,415,61,62),
           (2052,542,464,56,71),(2054,445,468,44,66),(2055,364,458,43,65),
           (2057,248,471,48,63),(2058,127,487,62,64),(2059,51,503,69,65)])
    # Only the bright red rim and speck remain over a lit surface.
    ring=frame(s,0,channels=1)
    path(ring,[(x-rx,y-ry*.64),(x-rx*.52,y-ry),(x,y-.55*ry),(x+rx*.48,y-ry*.92),
               (x+rx,y-ry*.67),(x+rx,y-ry*.12),(x,y+ry),(x-rx,y-ry*.28)],110,7.1,s,True)
    ring=blur(ring,6.62*s)
    im=cv.subtract(im,tint(ring,(0,20,26)))
    im=cv.add(im,tint(ring,(35,0,0)))
    return im

def turn(p,t,s,b):
    # A short exposure of the orbit creates the diagonal highlights at
    # the shoulders and cuff, with a sharper core near the waist pivot.
    p=blur(p,b*s*.78)
    k=line(t,2046,1.15,2049,1.,2051,.93,2052,1.14,2054,1.23,2055,.81,2057,.82,2058,.72,2060,.38)
    def sway(i):
        i*=k
        return transform(p,[[1+.017*i,.028*i,-14.*i*s],
                           [-.011*i,1+.026*i,-4.*i*s]],p.shape[1::-1])
    return over(p,over(sway(-1.),sway(.95),.45),.44)
