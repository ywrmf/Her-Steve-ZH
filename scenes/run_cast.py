"""The last run. Two independently animated rigs in a weak perspective camera.

All lengths use the 720 master. A foot uses a heel edge and a toe edge so its
sole can turn towards the camera independently of the shin. Left and right
in the track names are screen directions, as seen from behind the actors.
"""
from gfx import *
from dataclasses import dataclass
import csv

X0,Y0=151,339
W,H=420,381

@lru_cache(None)
def _light():
    with (TRACKS/'run/light.csv').open() as fp:
        rows=list(csv.reader(fp))[1:]
    return np.array([[float(n),*(v for c in cols for v in bytes.fromhex(c))]
                     for n,*cols in rows],dtype=float)

def V(x,y):
    return np.array([x,y],float)

def discrete(t,changes):
    return math.floor(t) if math.ceil(t) in changes else t

def palette(t):
    z=discrete(t,{2328,2352,2377})
    return kf(z,_light(),linear=True).reshape(-1,3)

@dataclass
class Runner:
    t:float
    boy:bool
    scale:float
    head:np.ndarray
    hip:np.ndarray
    gait:np.ndarray
    light:np.ndarray
    @property
    def hair(self):return self.light[2*self.boy]
    @property
    def shirt(self):return self.light[1+2*self.boy]
    @property
    def skin(self):return self.light[4+self.boy]
    @property
    def pants(self):return self.light[6+self.boy]
    @property
    def shoe(self):return self.light[8+self.boy]
    @property
    def sole(self):return self.light[10]
    @property
    def dim(self):return line(self.t,2232,0,2244,0,2248,.35,2253,.82,2259,1.)
    @property
    def city(self):return 2352<=self.t<2377
    @property
    def out(self):return self.t>=2377
    def tone(self,base,amount):
        return base*(1+(amount-1)*self.dim)
    def local(self,x,y):
        return self.hip+V(x,y)*self.scale
    def foot(self,side):
        i=0 if side<0 else 3
        x,h,s=self.gait[i:i+3]
        return self.local(side*x,s)

@lru_cache(None)
def _full_stride(boy):
    q=track('run/steps_'+('right' if boy else 'left'))
    out=np.concatenate((q[-2:],q,q[:2]),axis=0)
    out[:2,0]-=25;out[-2:,0]+=25
    return out

# Final step, measured at the lower edge of the dropping player.
_LAST_LEFT=[
 [2396,19,83,84,11,64,105],[2397,21,90,91,10,62,104],
 [2398,23,96,97,10,70,108],[2399,25,104,105,12,77,110],
 [2399.5,26,108,109,13,80.5,111]]
_LAST_RIGHT=[
 [2396,16,126,127,28,91,103],[2397,15,133,134,24,86,94],
 [2398,15,134,137,23,87,93],[2399,16,137,145,20,93,99],
 [2399.5,16,138.5,149,18.5,96,102]]
_JOINED=[
# Two foreshortened forearms in the opening white figures.
 [2238,49,90,59,64,54,-5,.44,43,91,58,62,51,4,-.2],
 [2241,49,90,60,67,61,-10,.84,43,91,57,51,53,7,-.4],
 [2243,48,92,58,66,66,-10,.83,44,90,58,42,51,3,-.42],
 [2244,48,92,59,63,67,-7,.76,45,90,59,42,53,0,-.29],
 [2245,48,92,60,59,68,-4,.56,45,91,60,44,58,-6,-.14],
 [2246,48,92,62,55,65,3,.18,45,91,61,49,65,-10,.19],
 [2247,49,91,64,50,66,12,-.19,45,92,62,57,70,-11,.42],
 [2248,50,91,64,43,62,15,-.42,45,93,60,62,73,-11,.61],
 [2249,50,91,64,41,56,16,-.56,45,94,59,66,74,-9,.76],
 [2251,49,91,61,39,51,14,-.74,45,95,56,74,73,-6,.93],
 [2253,49,89,56,34,51,12,-1,46,96,55,79,73,-3,1]]

# Projected centers of the inward sleeves during the first arm swing.
# The diagonal overlap is visible while the two shirts are turning from white.
_HANDS=[
# n   left cuff/palm      right cuff/palm
 [2240,352,716,349,724,367,688,368,750],
 [2242,353,678,348,700,366,659,366,729],
 [2243,354,669,347,692,365,653,364,714],
 [2244,353,658,346,686,366,645,364,702],
 [2245,352,647,346,676,367,637,365,687],
 [2246,351,638,348,663,367,629,366,670],
 [2247,352,626,349,653,365,622,365,653],
 [2248,350,615,349,639,363,614,369,639],
 [2249,351,606,351,626,363,611,372,631],
 [2250,351,593,349,619,364,607,374,628],
 [2251,350,580,349,610,367,599,375,621],
 [2252,351,566,349,613,370,597,375,618],
 [2253,327,553,329,621,352,594,357,613]]

def actors(t):
    # A few one-frame bumps in the early camera move belong to the shot.
    cam=at(discrete(t,{2253,2256,2257,2328}),'run/camera')
    light=palette(t)
    dt=at(t,'run/stride_time',linear=True)
    for i in [0,1]:
        a=cam[1+7*i:8+7*i]
        ph=(t-2377.)%25.
        stride=kf((ph+dt[i])%25.,_full_stride(i))
        stride[6:]=kf((ph+dt[i+2])%25.,_full_stride(i))[6:]
        if t>=2396:
            stop=_LAST_RIGHT if i else _LAST_LEFT
            stride[:6]=mix(stride[:6],kf(t,stop),ramp(t,2396,2397))
        if i and t<2253:
            linked=kf(t,_JOINED)
            stride[6:]=mix(linked,stride[6:],ramp(t,2249,2253))
        # Per-take pose offsets are in the same local bone axes as the stride.
        # Keep the toe in front of its heel on the foot's return stroke.
        if 2239<t<2397:
            trim=at(discrete(t,{2253,2256,2257}),'run/pose_trim').reshape(2,18)[i]
            stride[:6]+=trim[:6]
            stride[6:12]+=trim[6:12]
            stride[13:19]+=trim[12:18]
            stride[2]=max(stride[1]+.25,stride[2])
            stride[5]=max(stride[4]+.25,stride[5])
        yield Runner(t,bool(i),cam[0],a[:5],a[5:],stride,light)

class Painter:
    def __init__(self,s):
        self.s=s
        self.im=frame(s,0,(W,H),4)
        self.origin=V(X0,Y0)
    def poly(self,c,*points):
        poly(self.im,np.asarray(points)-self.origin,rgb(c)+(255,),self.s)
    def quad(self,c,p,u,v):
        self.poly(c,p,p+u,p+u+v,p+v)
    def span(self,c,a,b,z,d,top,bot):
        self.poly(c,a+(z-a)*top,b+(d-b)*top,b+(d-b)*bot,a+(z-a)*bot)
    def shade(self,c,a,b,z,d,start,end,light,dark,count=4):
        y=start
        for i in range(count):
            j=start+(end-start)*(i+1)/count
            self.span(c*(light+(dark-light)*(i+.5)/count),a,b,z,d,y,j)
            y=j

def head(p,r):
    x,y,roll,h,side=r.head
    s=r.scale
    if not r.boy:roll-=.041*smooth(side,1.,9.)
    if r.boy:roll+=.029*smooth(side,3.,12.)
    fw=(68.7 if r.boy else 69.4)*s
    u=V(fw,roll*fw)
    v=V(-roll*h,h)
    q=V(x,y+h*.5)-.5*(u+v)
    sign=1 if r.boy else -1
    hair=r.hair
    if side>.2:
        q1=q if r.boy else q+u
        f=V(-sign*side,side*(.92 if r.boy else 1.34))
        f1=V(f[0],-side*.14)
        c=r.tone(hair,.86 if r.boy else 1.04)
        p.poly(c,q1,q1+v,q1+v+f1,q1+f)
        skin=r.tone(r.skin,.50 if r.boy else .96)
        p.poly(skin,q1+.76*v+.63*f1,q1+.86*v,q1+v,q1+v+f1,
               q1+.70*v+f1,q1+.70*v+.63*f1)
        if not r.boy:
            p.poly(c,q1,q1+.76*v,q1+.74*v+.87*f1,q1+f)
    p.quad(hair,q,u,v)
    p.shade(hair,q,q+v,q+u,q+u+v,0.,1.,1.0+.056*r.dim,1.-.045*r.dim,8)
    edge=mix(hair,hair*.92,.47*r.dim)
    p.quad(edge,q+.88*u,.12*u,v)
    p.quad(r.tone(hair,.9),q+.94*v,u,.06*v)
    if r.boy:
        # Ear patches have slightly different exposure as the head turns.
        ear=r.skin.copy()
        if r.t<2258:ear=mix([255,252,246],ear,ramp(r.t,2253,2259))
        else:ear=r.tone(ear,.85 if not r.city else 1.23)
        p.quad(ear,q+.818*v,u*.22,v*.11)
        p.quad(r.tone(ear,.95),q+u*.791+v*.818,u*.209,v*.11)
        p.quad(r.tone(hair,.53),q+v*.948,u,v*.064)
    else:
        p.quad(r.tone(hair,.7),q+v*.976,u,v*.049)

def torso(p,r):
    x,y,a,h,depth=r.head
    s=r.scale
    top=V(x-h*a*.5,y+h)-r.hip
    height=-top[1]+5*s
    shift=np.clip(top[0]*.43,-3*s,3*s)
    # The shirt keeps its own axis while the square head rotates over it.
    x0=r.hip[0]-.5*75*s;y0=r.hip[1]
    u=V(75*s,.015*a*height)
    v=V(-shift*.82-.85*a*s,height)
    q=V(x0,y0)-v
    shirt=r.shirt
    p.quad(shirt,q,u,v)
    if r.dim>.01:
        p.shade(shirt,q,q+v,q+u,q+u+v,0.,1.,1.+.042*r.dim,1.-.048*r.dim,9)
    p.shade(shirt,q,q+v,q+u,q+u+v,0.,.26,1.-.24*r.dim,1.,6)
    p.shade(shirt,q,q+v,q+u,q+u+v,.72,1.,1.,1.-.22*r.dim,6)
    p.shade(shirt,q,q+u,q+v,q+u+v,0.,.32,1.-.35*r.dim,1.,8)
    if r.boy:
        # Stepped seam between cyan and dark blue at the waist.
        p.quad(shirt,q+v+u*.248,u*.504,V(0,6*s))
        p.quad(shirt,q+v+u*.362,u*.276,V(0,12*s))
        p.quad(shirt,q+v+u*.442,u*.116,V(0,18.5*s))
        p.quad(r.tone(shirt,.49),q+u*.048,u*.905,V(0,8*s))
    else:
        lock=mix(r.hair,[.85*r.hair[0],.67*r.hair[1],.67*r.hair[2]],r.dim)
        p.quad(lock,q+u*.04,u*.674,V(0,18*s))
        p.quad(lock,q+u*.04,u*.441,V(0,23*s))
        p.quad(r.tone(lock,.84),q+u*.04,u*.78,V(0,8*s))
        p.quad(r.tone(lock,.82),q+u*.16,u*.41,V(0,12*s))

def leg(p,r,side):
    i=0 if side<0 else 3
    x,y,y2=r.gait[i:i+3]
    z=sat((y2-y)/43.)
    s=r.scale
    pitch=sat((y2-(87 if r.boy else 72))/(44 if r.boy else 48)+z*.8)
    xfoot=side*x
    xhip=side*18.4
    root=r.local(xhip,-2.)
    knee=r.local(mix(xhip,xfoot,.33+.3*(1-z)),min(57 if r.boy else 48,y*.78))
    heel=r.local(xfoot,y)
    toe=r.local(xfoot+.8*side+z*(2.0 if r.boy else -1),y2)
    u=V(19.1*s,0);v=V((18.5+.7*pitch)*s,0)
    w=V((17.1+2.1*pitch+2.7*z)*s,-side*.85*s*(.5+z*.5))
    top=r.tone(r.pants,.48+.52*pitch)
    lower=r.tone(r.shoe,.48+.52*pitch)
    if r.boy and r.city and side<0 and z>.3:
        lower=mix(lower,[162,160,151],sat(z)*.85)
    elif r.boy and 2335<=r.t<2347 and side>0:
        lower=mix(lower,[176,165,162],smooth(z,.2,.8)*.84)
    elif not r.boy and r.t<2257:
        lower=mix(lower,[161,189,201],.48)
    elif not r.boy and r.t<2377:
        lower=r.tone(lower,.72+.36*z)
    # Side face of a forward knee disappears when the shin is straight.
    sideface=V((xhip-xfoot)*s*.31,-2*s)*z
    if z>.05:
        q=w if xfoot<xhip else -w
        p.poly(r.tone(lower,.6),heel+q,toe+q,toe+q+sideface,heel+q+sideface)
    p.poly(top,root-u,root+u,knee+v,knee-v)
    trouser_end=min(y-1,(56 if r.boy else 35)*(.65+.35*pitch))
    if r.boy:
        # Light on the back of the calves follows the swing, with a crease
        # behind the knee and a reflected blue stripe on a raised ankle.
        crease=r.tone(top,.42+.58*pitch)
        p.poly(crease,knee-v,knee+v,heel+w,heel-w)
        p.shade(top,root-u,root+u,knee-v,knee+v,0.,.8,1.,1.-.24*(1-pitch)*r.dim,6)
        p.span(crease,root-u,root+u,knee-v,knee+v,.77,1.)
        accent=mix(top,[1,108,222],.57*r.dim*(1-pitch))
        p.shade(accent,knee-v,knee+v,heel-w,heel+w,0.,1.,
                1.-r.dim*.26,1.+r.dim*.1,6)
        if r.city and side<0 and z>.4:
            p.span(mix(top,[9,125,211],.79),knee-v,knee+v,heel-w,heel+w,.46,1.)
        elif 2335<=r.t<2347 and side>0:
            p.span(mix(top,[9,131,218],.75*smooth(z,.12,.8)),knee-v,knee+v,heel-w,heel+w,.48,1.)
        # The shaft of the shoe shortens as its sole faces the camera.
        shoe_start=sat((y-knee[1]/s+r.hip[1]/s-15*(1-z*.83))/max(1.,y-(knee[1]-r.hip[1])/s))
        p.span(lower,knee-v,knee+v,heel-w,heel+w,shoe_start,1.)
    else:
        p.poly(lower,knee-v,knee+v,heel+w,heel-w)
        knee_y=(knee[1]-r.hip[1])/s
        if trouser_end<knee_y:
            p.span(lower,root-u,root+u,knee-v,knee+v,
                   sat((trouser_end+2)/(knee_y+2)),1.)
        p.shade(lower,knee-v,knee+v,heel-w,heel+w,0.,1.,
                1.-r.dim*.30,1.+r.dim*.07,5)
    if y2-y>1.2:
        p.poly(r.sole,heel-w,heel+w,toe+w*.968,toe-w*.968)
        if z>.38:
            p.span(r.tone(r.sole,1.25),heel-w,heel+w,toe-w*.968,toe+w*.968,0.,.095)
    if r.boy and side>0 and r.t>2398.45:
        # A tilted view of the far shoe is still visible near the end.
        rise=ramp(r.t,2398.4,2399.45)
        p.poly(r.sole,toe-w,toe+w,toe+w+V(3,7)*s*rise,toe+.16*w)


def arm(p,r,side):
    i=6 if side<0 else 13
    tx,ty,bx,by,cx,cy,z=r.gait[i:i+7]
    s=r.scale; boy=r.boy
    # Viewed in perspective, the far arm is tucked behind the rib cage.
    far=smooth(z,.2,-.89)
    bx-=far*(1.5 if boy else 4.)
    cx-=far*(2.8 if boy else 4.3)
    cy+=far*(3.2 if boy else 1.)
    if not boy and side<0:
        bx-=3.8*smooth(z,.12,.87)
        cx+=3.*smooth(z,.27,.93)
        cy-=3.*smooth(z,.12,.7)
    if not boy and side>0:
        cx+=2.*smooth(z,.25,.7)
        cx+=far*2.
    if boy and side<0 and r.t<2253:
        cy-=2.*ramp(r.t,2247,2251)
    if r.t>=2253:
        outgoing=(1. if boy and side>0 or not boy and side<0 else .37)
        tx-=outgoing*(1.7+3*far)
        bx-=outgoing*(1.8+2.1*far)
        cx-=outgoing*(1.8+2.2*far)
        if not boy and side<0:
            bx-=2.8*smooth(z,.01,.68)
            cx+=3.9*smooth(z,.1,.65)
            cy+=.5*abs(z)
        if boy and side>0:cx-=1.5*smooth(z,.64,.96)
    # Coordinates are for the centers of the shoulder, cuff and palm.
    A=r.local(side*tx,-ty);B=r.local(side*bx,-by);C=r.local(side*cx,-cy)
    linked=ramp(r.t,2239,2242)*ramp(r.t,2252.75,2251.8) if (boy and side<0 or not boy and side>0) else 0.
    if linked:
        bx,by,cx,cy=kf(r.t,_HANDS).reshape(2,4)[int(boy)]
        B=mix(B,V(bx+(4 if boy else -7),by-3),linked)
        C=mix(C,V(cx+(1 if boy else -2),cy-(2 if boy else 0)),linked)
        A[0]+=linked*side*(0 if boy else 1)
    elif boy and side>0 and r.t<2250:
        C[0]+=line(r.t,2240,0,2243,-2,2245,2,2248,-2,2250,0)
        C[1]+=line(r.t,2240,0,2243,5,2245,8,2247,3,2250,0)
    reach=(z+1.)*.5
    angle=(.14+.25*(1-abs(z))+.06*max(0,z))*side
    width=(35.9 if boy else 28.4)*(1.-.12*far)
    # Project short axis of a sleeve, then the independent hand rotation.
    u=V(side*width*.47,-width*.085)*s
    v=V(side*width*.48,-width*abs(angle)*.5)*s
    w=V(side*width*(.47+.062*reach),-width*(.06 if z>=0 else .17))*s
    if linked:
        u[1]+=linked*(5 if boy else 5)
        v[1]+=linked*(-1 if boy else 2)
        w[1]+=linked*line(r.t,2242,6,2245,7,2247,6,2249,4,2251,2)*side
        if not boy:w[0]+=2*linked
    A0,A1=A-u,A+u
    B0,B1=B-v,B+v
    C0,C1=C-w,C+w
    depth=max(0.,(1-abs(z)))*7*s
    bright=smooth(z,-.75,.8)
    base=r.shirt
    # Backlight in the plaza falls on the shoulders but misses the torso.
    lit=mix([36,218,240],[70,218,236],.2) if boy else np.array([162,226,215])
    if r.t<2258:
        lit=mix([255,255,255],lit,ramp(r.t,2248,2258))
    if r.t<2262 or not r.out:
        hi=lit
        if r.t<2256:
            lo=base
        else:
            lo=r.tone(base,.66 if boy else .67)
        sleeve=mix(lo,hi,.76*bright)
        if r.city and boy:
            sleeve=mix(lo,hi,.64*smooth(z,-.60,.62))
            if side<0:
                sleeve=mix(sleeve,base,.72)
                if z<0:sleeve=r.tone(base,.78)
            else:sleeve=mix(sleeve,hi,.25)
        if r.city and not boy:sleeve=mix(lo,hi,.58*smooth(z,-.20,.91))
    else:
        hi=base
        sleeve=r.tone(base,.74+.29*bright)
    if not boy and linked:
        sleeve=mix(sleeve,np.array([170,221,206]),.78*linked*ramp(r.t,2243,2247))
    p.poly(sleeve,A0,A1,B1,B0)
    if z<.25:
        d=V(0, (13 if not boy else 21)*s*smooth(z,.25,-.89))
        d[0]=side*(4 if not boy else 1)*s*smooth(z,.25,-.89)
        cap=r.tone(base,1.02 if not boy else 1.22)
        if boy and side<0:cap=mix(cap,hi,.76*far if not r.city else .05)
        if not boy and side>0:cap=mix(cap,hi,.78*far)
        if r.city:cap=mix(cap,hi,.16 if boy and side<0 else .43)
        p.poly(cap,A0,A1,A1+d*.64,A0+d)
        p.poly(r.tone(base,.52),A0+d,B0,B0+v*.35,A0+d+.37*v)
    if boy:
        # A rotating forearm has a narrow light band just below the cuff.
        hue=r.tone(r.skin,.63+.37*smooth(z,.16,.94))
        if r.t<2256:hue=mix(r.skin,hue,ramp(r.t,2253,2257))
        if r.out:hue=r.tone(r.skin,.51+.5*smooth(z,-.6,.57))
    else:
        hue=r.tone(r.skin,.72+.28*smooth(z,-.26,.65))
    if linked and not boy:hue=mix(hue,np.array([252,239,221]),.59*linked*ramp(r.t,2244,2249))
    xturn=sat((.48-z)*.88)
    E=mix(B,C,.27)+V(side*depth*.58,0)
    e=V(side*width*.51,-width*(.055+.1*xturn))*s
    E0,E1=E-e,E+e
    p.poly(hue,B0,B1,E1,E0)
    p.poly(hue,E0,E1,C1,C0)
    p.shade(hue,E0,E1,C0,C1,0.,1.,1.+r.dim*.09,1.-r.dim*.09,6)
    # Elbow face, in shade as the hand returns in front of the chest.
    if z<.7:
        p.poly(r.tone(hue,.65),B0,B0+v*.32,E0+.42*e,C0+w*.44,C0,E0)
    if z<.15:
        p.poly(r.tone(hue,.76+.21*linked),E0,E1,C1,C0)
    if r.out:
        band=r.tone(hue,1.08)
    else:
        band=mix(hue,np.array([255,235,198]) if boy else np.array([255,251,242]),.93)
        if r.t<2255:band=mix([250,250,249],band,ramp(r.t,2248,2255))
        elif r.t<2276:band=r.tone(band,.84)
        if r.city:band=r.tone(band,.74 if boy else .89)
    if not r.out:
        band=mix(hue,band,.13+.85*smooth(z,-.42,.75))
        if far>.5:band=mix(hue,band,.19 if r.city else .38)
        if r.t<2253:band=mix([252,249,245],band,ramp(r.t,2248,2254))
    cutoff=sat(0.49+(.48 if boy else .35)*(1-abs(z)))
    p.span(band,B0,B1,E0,E1,0.,cutoff)
    if z>.36:
        h=(8 if boy else 5)*s*smooth(z,.40,1.)
        d=V(-side*.18*h,h)
        p.poly(r.tone(hue,.42 if boy else .54),C0,C1,C1-d,C0-d)
    elif z<-.24:
        p.poly(r.tone(hue,.94+.055*linked if not boy else .92),E0,E1,C1,C0)
    if z<-.55 or abs(z)<.45:
        # Narrow outside plane at the moment either forearm points down.
        p.poly(r.tone(hue,.83),E1,C1,C1-.42*w,E1-.33*e)

def draw_cast(t,s):
    p=Painter(s)
    for r in actors(t):
        if r.gait[2]-r.gait[1]>r.gait[5]-r.gait[4]:
            leg(p,r,1);leg(p,r,-1)
        else:
            leg(p,r,-1);leg(p,r,1)
        for side,z in [(-1,r.gait[12]),(1,r.gait[19])]:
            if z<0:arm(p,r,side)
        torso(p,r)
        for side,z in [(-1,r.gait[12]),(1,r.gait[19])]:
            if z>=0:arm(p,r,side)
        head(p,r)
    return p.im

def runners(dst,t,s,sigma=None):
    if sigma is None:
        sigma=line(t,2232,1.4,2248,1.61,2257,1.75,2268,1.63,2282,1.97,
                   2301,1.98,2316,1.9,2328,1.45,2349,1.34,2361,1.41,2377,1.14,2386,.96,2399,.7)
    bg=dst[Y0*s:(Y0+H)*s,X0*s:(X0+W)*s]
    im=draw_cast(t,s)
    if t>2251:
        # Lighting on the top and side faces, including contact darkening
        # beneath the square heads and the verge of the shirts.
        layer=cv.cvtColor(im,cv.COLOR_RGBA2RGB)
        alpha=cv.extractChannel(im,3)
        shade=np.zeros_like(alpha)
        for r in actors(t):
            x,y,a,h,side=r.head
            x-=X0;y-=Y0
            strength=.57 if r.city else .46
            cv.ellipse(shade,(round(x*s),round((y+h+3)*s)),(round(38*s),round(11*s)),
                       0,0,360,round(255*strength),-1)
            xx,yy=r.hip
            cv.ellipse(shade,(round((xx-X0)*s),round((yy-Y0+5)*s)),(round(39*s),round(9*s)),
                       0,0,360,91 if r.city else 49,-1)
        shade=blur(shade,6*s)
        layer=over(layer,mul(layer,(.35,.42,.49)),shade)
        # Light reflected by the nearest part of the surroundings.
        rim=cv.subtract(alpha,cv.erode(alpha,np.ones((1+6*s,1+7*s),np.uint8)))
        sky=blur(bg,s*9.1)
        contact=blur(rim,1.58*s)
        layer=over(layer,sky,mul(contact,line(t,2251,.16,2257,.32,2269,.22,2318,.19,2331,.26,
                                              2351,.23,2352,.15,2376,.21,2378,.1,2389,.08,2398,.04)))
        if t<2377:
            y0,x0=np.ogrid[Y0:Y0+H:1/s,X0:X0+W:1/s]
            # A narrow rim on the illuminated side of the blond head.
            r=next(actors(t))
            g=np.exp(-np.square((x0-r.head[0]-32)/8)-np.square((y0-r.head[1]-39)/33))
            level=line(t,2255,.64,2258,1.,2262,.22,2327,.23,2328,1.,2351,.73,2352,.28,2376,.46)
            glow=cv.multiply(np.uint8(g*255*level),alpha,scale=1/255.)
            layer=cv.add(layer,tint(glow,(68,57,27)))
        im[:,:,:3]=cv.min(layer,alpha3(alpha))
    im=blur(im,s*sigma)
    bg[:]=cv.add(im[:,:,:3],cv.multiply(bg,alpha3(255-im[:,:,3]),scale=1/255))
    return dst
