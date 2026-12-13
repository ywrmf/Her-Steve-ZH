"""Rising striped spark, opening orange stars, secondary white/gold clusters."""
from scenes.rush_paint import *

# Birth position and width of the rising red point before it breaks.
_RISE=[[1950,435,326,23],[1951,432,276,22],[1952,430,243,22],
       [1953,428,211,21],[1954,427,179,20],[1955,425,144,20],
       [1956,423,85,19],[1957,421,42,19],[1958,420,3,18],[1959,418,-26,17]]
# Small sparks distributed along the tail. x,y, x/y drift per tick, edge,
# and pigment identifier at first light of the large bloom.
_SPARKS=[
 (415,106,-1.,4.,6,1),(417,117,.5,8.,7,2),(413,129,-2.,6.,5,0),
 (412,137,-3.,3.,6,0),(429,134,3.,4.,7,1),(403,156,-6.,6.,4,0),
 (431,159,6.,4.,8,2),(434,172,6.,-.4,8,1),(414,186,-2.,13.,6,2),
 (431,187,3.,4.,4,3),(412,204,-2.,11.,10,3),(428,205,4.,8.,5,0),
 (437,205,4.,.3,4,1),(422,235,.1,5.,6,1),(431,243,3.,9.,3,2),
 (453,258,5.,3.,7,3),(425,262,.36,4.,5,0),(439,279,4.,7.,8,2),
 (453,288,6.,3.,6,3),(443,306,3.6,6.8,8,0),(391,331,-5.3,3.5,8,0),
 (453,335,5.5,10.,5,3),(394,345,-5.4,9.8,9,0),(424,345,0.,7.,3,0),
 (459,372,5.41,7.,9,2),(442,373,3.51,13.4,7,0),(388,396,-4.5,3.,5,0),
 (391,428,-5.2,12.,8,1),(407,435,-2.5,14.,4,1),(408,472,-2.,14.,3,3),
 (372,485,-5.3,5.6,8,1),(362,493,-5.9,5.9,7,3),(464,494,3.4,6.6,7,0),
 (382,504,-4.,5.8,4,3),(389,523,-3.,3.4,5,2),(391,536,-5.,14.4,5,1),
 (478,547,4.8,8.,5,1),(427,568,1.4,7.4,3,0)]
def chip(a,x,y,d,c,s):
    r=d*.5
    box(a,x-r,y-r,x+r,y+r,c,s)
def tail(im,t,s):
    if not 1950.5<=t<1968:return
    px,py,w=kf(t,_RISE)
    fg=frame(s,0,channels=4)
    a=frame(s)
    pencil=np.float32([(255.,194.,4.),(255.,182.,80.),(255.,243.,188.),(230.,74.,31.)])
    dt=t-1959.
    off=min(0.,dt)
    drag=dt-.071*off**2-.012*max(dt,0.)**2
    lift=line(t,1951,-114.,1952,-73.,1953,-45.,1954,-31.,1955,-21.,1956,-11.,
        1957,-4.,1958,-1.,1959,0.,1965,1.,1967,5.)
    for i,(x0,y0,u,v,d,p) in enumerate(_SPARKS):
        if t<1954.5:continue
        x=x0+u*drag
        x=lerp(px,x,smooth(t,1949.8,1953.8))
        y=y0+v*dt+lift
        if y<py+46. or (t<1952 and y>py+72.):continue
        if t<1953.5 and y>py+line(t,1951.,72.,1952.,152.,1953.,226.,1954.,325.):continue
        f=(.883+.133*math.cos(t*1.4+i*7.07))*(1.-smooth(t,1965.,1968.))
        c=rgb(pencil[p]*f*.958)
        chip(fg,x,y,d*.92,pix(c),s)
        chip(a,x,y,d*.908,c,s)
    for j in range(10 if 1954.5<=t<1959 else 0):
        x=px+math.sin(j*10.4+t)*(.5+j*.25)
        y=py+44.+j*6.
        c=pencil[j%4]
        d=4.+math.cos(j)*2.
        chip(fg,x,y,d*.92,pix(c),s)
        chip(a,x,y,d,rgb(c),s)
    if t<1959.:
        def P(vertices,c):poly(fg,np.float32(vertices)*(w/20.)+[px,py],pix(c),s)
        P([(-6.,12.),(6.,12.),(6.,51.),(-6.,51.)],(187,10,11))
        P([(-6.,17.),(.8,15.),(-6.,24.)],(248,237,223))
        P([(-6.,31.),(6.,20.),(6.,30.),(-6.,41.)],(254,248,241))
        P([(-1.,46.),(6.,39.),(6.,50.)],(247,245,229))
        P([(2.,0.),(6.,7.),(10.,12.),(10.,17.),(-10.,17.),(-10.,11.)],(154,13,13))
        P([(2.,0.),(.5,8.),(.5,16.),(-7.,16.),(-7.,9.)],(202,14,12))
        chip(a,px,py+13.,15.,(59,8,5),s)
    if t<1954.5:
        for first,last,ex,ey,p in [(1951.,1952.,428.,340.,0),(1952.,1953.,427.,304.,0),(1952.,1953.,422.,365.,0),
            (1952.,1953.,429.,386.,1),(1953.,1954.,424.,288.,1),
            (1953.,1954.,425.,314.,0),(1953.,1954.,417.,359.,0),
            (1953.,1954.,412.,386.,0),(1953.,1954.,416.,421.,3),(1953.,1954.,435.,414.,0),
            (1954.,1954.5,424.,244.,0),(1954.,1954.5,425.,257.,1),
            (1954.,1954.5,425.,275.,0),(1954.,1954.5,427.,313.,2),
            (1954.,1954.5,418.,323.,0),(1954.,1954.5,422.,341.,1),
            (1954.,1954.5,418.,365.,0),(1954.,1954.5,409.,377.,0),
            (1954.,1954.5,403.,404.,0),(1954.,1954.5,441.,433.,0),
            (1954.,1954.5,417.,437.,1),(1954.,1954.5,410.,449.,3)]:
            if first<=t<last:
                chip(a,ex,ey+16.*(t-first),8.,rgb(pencil[p]),s)
                chip(fg,ex,ey+16.*(t-first),8.,pix(pencil[p]),s)
    layer_over(im,fg,line(t,1955,.96,1957,.9,1958,.745,1959,.931))
    im[:]=screen(im,mul(soft(a,s,3.6),.75))
    im[:]=screen(im,mul(soft(a,s,8.2),.571))

# Paths of the largest embers at t=1968, in the plane of the first bloom.
# x, y, large chip edge, palette, length of life past first light, drag.
_HEADS=[
 (727,191,22,0,17,.97),(588,189,18,0,18,1.02),(584,154,18,0,16,.92),
 (643,309,24,1,21,.97),(571,341,19,1,19,.94),(529,322,13,1,19,.92),
 (586,275,16,1,16,.94),(518,276,14,1,18,.88),(506,300,13,1,21,.88),
 (444,351,19,1,19,.87),(487,414,21,1,19,.85),(451,391,15,1,19,.87),
 (428,384,14,1,24,.864),(379,453,20,2,21,.87),(361,409,24,2,15,.91),
 (362,376,12,2,14,.86),(338,316,13,2,19,.81),(281,463,23,2,21,.917),
 (308,385,16,2,17,.92),(285,363,24,2,23,.92),(235,393,13,1,18,.887),
 (208,337,13,1,21,.88),(262,252,15,1,18,.82),(198,275,19,1,24,.78),
 (247,244,20,1,16,.82),(152,216,22,1,17,.92),(195,196,16,1,19,.919),
 (156,151,20,0,16,.86),(202,187,14,1,18,.843),(195,122,17,0,18,.864),
 (220,125,19,0,21,.83),(280,120,20,0,20,.788),(263,153,17,1,21,.81),
 (165,54,24,0,21,.91),(230,7,16,2,18,.89),(290,-18,17,0,20,.87),
 (334,35,18,0,18,.859),(307,33,17,0,20,.86),(392,44,16,0,18,.91),
 (428,4,15,2,19,.92),(365,18,14,2,19,.88),(481,6,16,1,17,.917),
 (515,31,14,0,21,.835),(568,2,21,0,17,.91),(641,37,20,0,18,.868),
 (544,78,16,0,24,.84),(526,106,14,0,20,.88),(491,128,16,1,17,.78),
 (552,131,14,0,19,.82),(394,351,14,1,19,.87),(405,318,14,2,16,.79)]

# Collapse and arc of the expanding shell. Depth changes the speed of each
# ray independently. The y origin includes the upward pan and gravity.
_SHELL=[
 [1958.4,419,-9,.0,.0],
 [1959,418,5,.158,.189],[1960,417,24,.283,.326],
 [1961,416,42,.392,.451],[1962,415,62,.493,.563],
 [1963,414,83,.589,.65],[1964,413,103,.681,.732],
 [1965,412,124,.766,.806],[1966,410,146,.851,.875],
 [1967,408,167,.926,.94],[1968,407,186,1.,1.],
 [1969,406,202,1.077,1.046],[1970,404,219,1.145,1.089],
 [1971,402,234,1.21,1.13],[1972,400,250,1.264,1.18],
 [1973,399,265,1.317,1.219],[1974,397,281,1.365,1.247],
 [1975,395,295,1.408,1.276],[1976,393,309,1.451,1.296],
 [1977,391,321,1.489,1.319],[1978,389,334,1.526,1.343],
 [1979,387,344,1.558,1.363],[1980,385,355,1.589,1.386],
 [1983,381,381,1.668,1.439],[1986,379,403,1.717,1.49],
 [1989,376,419,1.754,1.514],[1993,372,438,1.782,1.532]]
@lru_cache(1)
def ember_seeds():
    g=rng(961)
    q=[]
    pigments=np.float32([[214,86,12],[247,97,12],[254,56,7],[255,142,19],[255,198,18]])
    for i,(hx,hy,edge,p,life,drift) in enumerate(_HEADS):
        u,v=hx-407.,hy-186.
        count=int(g.integers(10,17))
        for j in range(count):
            head=j==0
            r=1. if head else 1.-(j+g.uniform(-.32,.38))/(count+.3)
            reach=g.uniform(.2,2.) if head else g.uniform(1.1,7.)
            a=u*r+g.normal()*reach
            b=v*r+g.normal()*reach
            width=edge if head else g.uniform(5.,13.4)*(.85+.14*r)
            hot=g.uniform(0.,1.)
            pigment=p
            if not head and r<.48 and hot<.43:pigment=3 if hot>.145 else 4
            cc=pigments[pigment]*g.uniform(.873,1.057)
            alive=life+g.uniform(-3.,3.) if not head else life
            start=0. if head else (.15+.388*(1.-r))*g.uniform(-1.,2.)
            q.append([a,b,width,*cc,alive,drift,r,start,g.uniform(.1,6.2),int(head),i])
    # The bright core resolves into four small streaks when the shell opens.
    for hx,hy,count,spread in [(414,181,56,13.),(448,107,53,23.),(358,216,59,21.),
          (455,185,39,24.),(395,244,44,27.),(335,196,27,19.),(485,76,33,15.)]:
        for j in range(count):
            a=hx-407.+g.normal()*spread
            b=hy-186.+g.normal()*spread
            drift=g.uniform(.74,.94)
            width=g.uniform(4.1,11.7)
            cc=pigments[int(g.choice([1,2,3,4,4]))]*g.uniform(.88,1.141)
            life=g.uniform(8.,15.6)
            q.append([a,b,width,*cc,life,drift,g.uniform(.05,.38),g.uniform(.6,2.9),g.uniform(.1,6.2),0,-1])
    return np.float32(q).T

# Perspective changes the speed of each spoke as it comes closer or recedes.
# The offsets are differences in x,y at 1962, 1965, 1968, 1971 and 1974
# relative to the common expansion; the last row is for the loose core.
_PARALLAX={
 0:(-6,7,-3,7,-3,0,-9,-2,-17,-8),
 1:(6,9,3,5,-9,0,-6,-11,-7,-25),
 2:(13,11,7,9,-2,3,-17,-8,-35,-17),
 3:(-8,-2,-9,-4,-5,-2,-22,-7,-42,-15),
 4:(6,6,6,9,0,-2,-20,-27,-29,-40),
 5:(6,5,8,3,2,4,-10,-11,-26,-54),
 6:(5,1,3,0,3,0,8,-1,29,-3),
 7:(5,0,2,4,-6,2,5,-1,15,2),
 8:(4,2,4,5,1,4,-3,-8,-8,-21),
 9:(0,2,1,1,1,2,4,4,9,-21),
 10:(4,13,3,8,0,0,-6,-12,-13,-32),
 11:(1,5,2,3,0,-5,-2,-19,-6,-45),
 12:(5,11,3,8,1,-3,1,-13,4,-53),
 13:(1,3,-1,0,0,0,1,0,6,-14),
 14:(0,4,4,5,6,3,15,-3,23,-10),
 15:(-1,2,0,3,13,2,22,-3,30,-8),
 16:(-3,4,-2,2,-2,2,-5,1,-3,-6),
 17:(0,-4,-7,-15,-14,-21,-19,-19,-18,13),
 18:(-1,6,-9,0,-1,0,4,-4,-7,-5),
 19:(-3,7,-3,7,1,-4,7,-11,12,-6),
 20:(-4,10,-4,4,1,0,2,-1,-4,9),
 21:(-9,13,-8,14,1,0,2,-1,3,-10),
 22:(-7,5,-4,2,1,-1,3,-1,2,7),
 23:(-10,20,-7,15,-1,-4,4,-10,8,-20),
 24:(-9,11,-5,8,1,0,-9,-7,-13,-12),
 25:(-15,12,-10,14,1,1,14,-6,20,-13),
 26:(8,-4,6,0,1,0,-3,0,-12,-2),
 27:(-3,13,-7,12,1,1,5,-5,3,-9),
 28:(11,1,5,5,0,0,-2,0,-11,-1),
 29:(-14,13,-10,7,5,-1,17,-8,27,-16),
 30:(-2,14,-1,7,1,-3,1,-7,9,2),
 31:(-7,13,-1,8,5,1,14,-5,19,-1),
 32:(-13,16,-9,7,1,0,5,-1,4,-7),
 33:(5,18,14,12,1,0,-3,-5,-5,-9),
 34:(7,16,4,10,6,4,16,3,25,-2),
 36:(-5,11,0,2,2,-3,7,-4,9,1),
 37:(-5,9,-3,2,0,1,5,0,8,2),
 38:(-1,19,-2,17,0,0,4,-8,6,-27),
 39:(4,19,2,14,0,1,0,-8,1,-20),
 41:(4,6,3,9,1,0,-3,-12,-8,-23),
 42:(8,14,4,7,-4,8,-11,4,-24,-3),
 44:(7,4,3,0,0,-2,-3,-14,-7,-21),
 45:(8,8,6,1,2,-2,2,-3,6,-6),
 46:(7,6,4,1,0,1,-4,-1,-9,-3),
 47:(11,8,8,5,0,1,-12,-1,-14,-4),
 48:(5,6,5,4,0,0,-1,7,-7,-13),
 49:(0,4,-1,5,0,0,1,-2,-13,-12),
 50:(-4,5,-2,3,0,0,-5,-8,-9,-11)}
@lru_cache(1)
def ray_table():
    knots=np.zeros((7,len(_HEADS)+1,2),'f')
    for j,vals in _PARALLAX.items():
        knots[1:6,j]=np.float32(vals).reshape(5,2)
    knots[-1]=knots[-2]*1.175
    return [[t,*p.ravel()] for t,p in zip([1958.5,1962.,1965.,1968.,1971.,1974.,1980.],knots)]

def draw_chips(fg,x,y,d,c,f,s):
    # Interpolate alpha independently of pigment. This preserves the red
    # square silhouettes against the pale moon and the later flash.
    ok=(x>-16.)&(x<736.)&(y>-16.)&(y<736.)&(d>.41)&(f>.018)
    if not np.any(ok):return
    x=x[ok];y=y[ok];r=d[ok]*.5
    corners=np.rint(np.stack([x-r,y-r,x+r,y+r],axis=1)*s).astype(int).tolist()
    opacity=np.minimum(f[ok],1.)[:,None]
    colors=byte(np.concatenate((c[ok]*opacity,opacity*255.),axis=1)).tolist()
    sz=720*s
    for (u,v,j,k),col in zip(corners,colors):
        if u>=sz or v>=sz or j<1 or k<1:continue
        if u==j:j+=1
        if v==k:k+=1
        cv.rectangle(fg,(u,v),(j-1,k-1),col,-1)
def flame(im,t,s):
    if t<1958.5 or t>=1990.:return
    dt=t-1958.67
    a,b,w,r,g,k,life,drift,reach,start,phase,head,index=ember_seeds()
    x0,y0,mx,my=kf(t,_SHELL)
    hold=smooth(t,1967.5,1982.)
    drag=(1.-drift)*hold
    xx=x0+a*mx*(1.-drag*.91)
    yy=y0+b*my*(1.-drag*.841)
    yy+=smooth(t,1967.,1979.)*np.maximum(0.,-b)*-.057
    yy+=smooth(t,1973.,1982.)*np.maximum(0.,b)*-.131
    correction=kf(t,ray_table()).reshape(-1,2)[index.astype(np.int32)]
    xx+=correction[:,0]*reach
    yy+=correction[:,1]*reach
    xx+=np.sin(phase+dt*.314)*smooth(t,1960.,1976.)*2.
    yy+=np.cos(phase+dt*.241)*smooth(t,1960.,1976.)*3.21
    bend=4.*reach*(1.-reach)*smooth(t,1961.,1972.)
    xx+=np.sin(phase*4.6+reach*3.)*bend*3.7
    yy-=bend*line(t,1959.,0.,1964.,4.,1968.,11.,1974.,22.,1979.,36.)
    yy+=np.sin(phase*1.9)*bend*3.7
    # A few red and amber crumbs continue in front of the next light wipe.
    life=life+smooth(t,1969.,1976.)*(2.1+4.4*fade(np.cos(phase),-.1,1.))
    fade_size=np.clip((life+5.4-dt)/7.,.33,1.)
    size0=w*fade_size*line(t,1959,.832,1962,.956,1968,.932,1972,.883,1977,.732,1981,.572,1988,.496)
    size0*=1.+(.071+.129*np.sin(phase*7.4+dt*1.281))*(1.-head)
    size0*=1.-.047*fade(np.abs(a)+np.abs(b),65.,206.)*smooth(t,1961.,1965.)
    size0*=1.-smooth(t,1967.,1977.)*head*fade(np.abs(a)+np.abs(b),141.,262.)*.24
    visibility=fade(dt-start+.975,-.63,1.)*(1.-fade(dt-life,-1.2,5.))
    visibility*=1.-.145*fade(np.sin(phase*2.1+dt*.536),.34,.81)*smooth(t,1962.,1968.)
    # Separate the trajectories over the moon, where the middle falls dark.
    scoop=spot(xx,yy,394.,117.,45.,101.)
    discard=fade(.81*scoop-(np.cos(phase*3.28)+1.)*.5,-.095,.103)
    visibility*=1.-discard*smooth(t,1963.,1968.)*(1.-head*.973)
    visibility*=np.where(index==-1,.438,1.)
    visibility*=np.where(index==27,.11,1.)
    visibility*=np.where(index==1,.75,1.)
    visibility*=np.where((index==33)|(index==4),.876,1.)
    visibility*=1.-.229*fade(np.cos(phase*3.7),.2,.95)*(1.-head)
    visibility*=1.-.275*smooth(t,1972.,1978.)*head
    visibility*=1.-.347*fade(np.cos(phase*4.6),.1,.96)*smooth(t,1973.,1978.)
    gain=.907+.091*np.sin(phase+dt*.978)
    gain+=.40*(1.-reach)*smooth(t,1960.,1964.)
    gain*=line(t,1958.5,.832,1959,.96,1961,.945,1964,.968,1969,.937,1972,.941,1976,.907,1984,.963)
    visibility*=line(t,1958.5,.23,1959,.936,1961,.99,1966,.961,1971,.941,1982,.91)
    gain*=line(t,1960.,1.,1963.,.965,1966.,1.083,1969.,1.,1972.,1.047,1975.,1.17,1980.,1.05)
    c=np.stack((r,g,k),axis=1)*gain[:,None]
    # Amber and occasional pale tips pick out the central band.
    core=spot(xx,yy,405.,y0+4.,98.,108.)*(1.-smooth(t,1972.,1978.))
    c[:,1]+=core*(8.+27.*np.cos(phase*3.6))
    c[:,2]+=core*18.+np.maximum(0.,c[:,1]-145.)*.194
    c[:,0]*=1.+core*.13
    c[:,1]*=.96+.124*np.sin(dt*1.671+phase)
    c[:,1]*=1.-core*.121
    c[:,1]*=1.-.16*fade(np.cos(.72*phase+index*.38),-.065,.6)*(1.-reach)*core
    c[:,1]*=1.-.151*head-.116*fade(np.abs(a),102.,221.)
    c[:,2]+=6.*head
    c[:,0]*=1.+.063*fade(t,1964.,1968.)
    c[:,1]*=1.-.071*fade(t,1962.,1967.)*(1.-fade(t,1971.,1975.))
    c[:,1]+=head*line(t,1960.,0.,1963.,14.,1968.,11.,1973.,12.,1976.,7.,1980.,0.)
    # Lift the colours of a few square tips without overfilling the ray.
    for i in (19.,33.,38.):
        visibility=np.where((index==i)&(head>.5),np.maximum(visibility,.93*(1.-smooth(t,1970.,1976.))),visibility)
    # The compact front of the old bloom dissolves behind the longer arcs.
    visibility*=1.-.239*smooth(t,1971.,1977.)*(1.-.27*reach)
    # Keep clear space between the thin streaks after the first flash.
    first=fade(t,1965.7,1968.)*(1.-fade(t,1972.9,1975.))
    # The centre of the shell parts at the bottom edge of the moon.
    # A second opening develops between the lower rays.
    lip=spot(xx,yy,352.,212.+(t-1968.)*7.,46.,8.)
    strip=spot(xx,yy,369.,269.+(t-1968.)*12.,52.,24.)
    visibility*=1.-first*np.maximum(.979*lip,.618*strip)*(1.-.38*head)
    visibility*=1.-first*.324*spot(xx,yy,369.,169.,59.,56.)
    size0*=1.-first*(.051+.062*(1.-head))
    visibility*=1.-first*fade(.6-reach,0.,.5)*.165
    fg=frame(s,0,channels=4)
    # Fine, moving fringes make the outside edges less mechanically regular.
    flecks=1.-.56*head
    f=phase*7.4
    for p in (-1.,1.):
        x1=xx+np.cos(f+p*.9+dt*.28)*(.47*size0+2.4)*p
        y1=yy+np.sin(f+p*1.01+dt*.28)*(.52*size0+2.8)*p
        w1=size0*(.296+.119*np.sin(phase*3.+p))+.643
        g1=visibility*flecks*(.674+.311*np.sin(f+p+dt*.22))
        c1=c*np.array([1.09,1.35,.98])+np.float32([4,14,5])
        draw_chips(fg,x1,y1,w1,np.clip(c1,0.,255.),g1,s)
    draw_chips(fg,xx,yy,size0,np.minimum(c,255.),visibility,s)
    layer_over(im,fg)
    rgb0=fg[:,:,:3]
    halo=soft(rgb0,s,4.2)
    q=line(t,1959,.16,1962,.312,1966,.49,1969,.47,1973,.381,1979,.365)
    im[:]=screen(im,mul(halo,(q,q*.88,q*.708)))
    im[:]=screen(im,mul(soft(rgb0,s,13.6),q*.276))
    # White-hot flecks form short streaks across the larger orange squares.
    # Their position is linked to the ray, not to any individual frame.
    if 1960.<t<1982.:
        ph=phase*4.72+dt*.654
        glimmer=fade(np.sin(phase*11.3+dt*.431),-.513,.531)
        glimmer*=visibility*line(t,1960.,0.,1963.,.331,1966.,.518,1969.,.447,1975.,.398,1982.,0.)
        dx=(xx-x0)*.024
        dy=(yy-y0)*.027
        sx=xx+.311*size0*np.cos(ph)
        sy=yy+.31*size0*np.sin(ph)
        gleam=frame(s,0,channels=4)
        pale=np.float32([250.,211.,92.])+color(np.sin(phase*2.1),(5.,32.,43.))
        draw_chips(gleam,sx+dx,sy+dy,1.15+size0*.168,pale,glimmer*.85,s)
        draw_chips(gleam,sx,sy,1.5+size0*.275,pale,glimmer,s)
        pin=gleam[:,:,:3]
        im[:]=screen(im,pin)
        im[:]=screen(im,mul(soft(pin,s,2.9),1.02))

# Each small star opens from a moving anchor. Birth time, anchor, velocity,
# number of chips, palette, radial drift and persistence. First light remains
# distinct from the core of the older orange shell.
_BOUQUETS=[
 (1970.72,97,186,.4,5.5,41,1,8.4,8.2),
 (1970.77,166,414,.1,4.9,52,1,9.4,10.9),
 (1970.78,179,499,.45,4.5,56,1,9.1,11.3),
 (1970.53,298,-7,.48,10.6,44,0,7.35,8.4),
 (1969.78,294,220,.76,7.8,74,0,8.7,9.8),
 (1969.94,459,255,-1.32,9.4,91,0,7.2,10.4),
 (1970.43,396,297,-1.,8.87,79,0,8.3,10.5),
 (1970.47,478,311,-.61,4.77,36,1,7.2,8.4),
 (1970.27,359,168,1.26,9.87,43,1,9.51,9.67),
 (1970.5,408,191,-1.35,9.79,62,0,9.4,11.2),
 (1970.88,265,210,-1.34,9.81,51,1,8.45,9.73),
 (1970.84,498,116,2.81,8.34,57,1,8.2,11.19),
 (1971.23,470,142,-.32,8.78,54,0,7.86,9.98),
 (1971.3,340,123,-1.52,8.64,39,0,8.11,8.71),
 (1971.23,217,316,1.43,7.09,62,0,8.35,10.29),
 (1971.52,120,271,.5,5.78,57,0,8.41,10.72),
 (1971.62,610,200,-2.33,6.86,43,1,8.74,9.21),
 (1971.78,546,147,-2.57,12.34,57,0,8.76,10.4),
 (1972.38,250,77,.16,9.67,53,1,8.39,10.65),
 (1972.48,219,235,.84,10.58,57,1,9.17,11.11),
 (1972.43,267,315,-.84,6.73,41,1,8.9,10.2),
 (1972.45,444,167,-.8,9.28,51,0,8.64,9.62),
 (1973.3,549,435,-1.98,2.84,66,1,9.93,8.87),
 (1973.54,434,481,.54,6.54,66,0,9.59,10.97),
 (1973.86,722,99,-11.37,9.38,52,0,8.93,9.88),
 (1973.94,227,251,-.59,12.16,71,1,7.71,10.28),
 (1974.14,394,345,-.87,8.71,52,0,8.11,10.76),
 (1974.4,252,199,-.44,8.29,54,0,8.62,9.48),
 (1974.4,407,237,-1.89,8.08,67,0,8.73,10.43),
 (1974.56,459,311,-1.31,6.46,70,0,8.14,10.47),
 (1974.6,137,374,-.5,6.48,39,1,8.31,10.47),
 (1974.69,400,388,-.65,5.34,55,0,9.15,10.61),
 (1975.26,82,317,.64,5.39,40,1,8.11,10.24),
 (1975.85,600,470,-6.44,1.42,58,0,8.67,10.47),
 (1975.67,498,575,-3.4,1.27,62,1,9.29,10.41),
 (1975.61,168,228,2.51,6.1,55,0,8.37,10.2),
 (1975.8,331,434,1.43,3.1,54,0,7.78,10.8),
 (1975.9,134,218,2.54,5.98,54,1,8.41,10.92),
 (1976.43,487,84,-1.36,8.92,62,1,8.52,11.3),
 (1976.54,548,365,-2.07,2.79,71,1,8.96,11.2),
 (1976.73,232,284,-1.05,9.73,60,1,8.27,11.1),
 (1977.36,287,439,1.47,4.49,55,1,8.5,10.63),
 (1977.23,396,258,-1.83,6.24,69,1,8.14,10.61),
 (1977.57,284,349,1.14,6.82,48,1,8.21,11.42),
 (1977.97,447,555,-.35,2.39,49,0,7.9,10.64),
 (1978.37,518,343,-1.38,2.18,55,0,8.4,11.01),
 (1979.02,376,321,-.89,4.79,50,1,8.43,10.93),
 (1975.42,304,81,-1.1,7.69,43,1,8.2,12.97),
 (1982.15,150,136,1.6,3.93,49,0,8.62,8.88),
 (1982.19,589,198,-2.87,4.63,45,0,8.08,9.15)]

@lru_cache(1)
def satellites():
    q=[]
    g=rng(962)
    for j,(birth,x,y,u,v,count,hue,speed,life) in enumerate(_BOUQUETS):
        for i in range(count):
            phi=g.uniform(0.,2.*math.pi)
            z=g.uniform(-1.,1.)
            r=speed*math.sqrt(1.-z*z)*g.uniform(.37,1.55)
            dx,dy=math.cos(phi)*r,math.sin(phi)*r
            if i<2:dx*=.24;dy*=.24
            d=g.uniform(3.2,7.19) if i else 10.
            var=g.uniform(.68,1.22)
            lifespan=life*g.uniform(.801,1.38)
            q.append([birth+g.uniform(-.22,.41),x,y,u,v,dx,dy,d,var,
                  g.uniform(.0,6.28),lifespan,hue,1. if i==0 else 0.,j])
    return np.float32(q).T

def stardust(im,t,s):
    if not 1969.5<=t<1995:return
    birth,x0,y0,u,v,dx,dy,w,gain,phase,life,hue,core,group=satellites()
    dt=t-birth
    age=np.maximum(dt,0.)
    # Fast separation, then air resistance and a soft fall.
    spread=.21+age*1.151-.018*age*age
    grouped=(group==8.)|(group==11.)|(group==26.)|(group==29.)|(group==31.)
    spread*=np.where(grouped,.87,1.)
    spread*=np.where((group==33.)|(group==36.)|(group==39.),.84,1.)
    drift=age*(1.-.019*age)
    x=x0+drift*u+spread*dx
    y=y0+drift*v+spread*dy+.093*age**2
    # Pull towards the centre as the last wave recedes.
    x=360.+(x-360.)*(1.-.087*smooth(t,1979.,1992.))
    # The dust at the foot of the moon rises in the image as the lens pulls
    # back. The two most distant bouquets have very little parallax.
    y-=fade(y,305.,555.)*(1.-fade(np.abs(x-392.),43.,138.))*smooth(t,1974.,1982.)*19.
    falloff=1.-fade(age/life,.571,1.231)
    twinkle=np.sin(phase*3.7+age*1.3)
    force=(1.03+twinkle*.281)*gain
    f=fade(dt,-.27,.167)*falloff*np.minimum(1.,force)
    f*=1.-.194*fade(age,1.,11.)
    f*=.854+.138*fade(np.sin(phase*3.3+1.5*dt),-.14,.31)
    f*=1.-.187*fade(hue,.4,1.)*(1.-fade(age,1.,4.))
    f*=.54+.46*fade(age,0.,1.34)
    f*=line(t,1969.5,.911,1972.,.82,1975.,.932,1978.,.96,1982.,1.,1986.,.982)
    f*=np.where(group<=2.,.779,1.)
    f*=np.where((x0>=510.)&(y0>=300.),.864,1.)
    f*=np.where((x0>=470.)&(y0<=170.),.846,1.)
    f*=np.where((x0>=350.)&(x0<450.)&(y0>=292.),.864,1.)
    d=w*(1.+.18*twinkle+.156*core)*(1.-.254*fade(age,3.,11.))*.961
    # The small flashes recede before the last pale centres go out.
    slide=fade(age,.52,3.2)*(1.-fade(age,7.7,12.7))
    crowded=(x0>=320.)&(x0<479.)&(y0>=260.)&(y0<=450.)
    density=np.where(crowded,.76,.897)
    d*=1.-slide*(1.-density)*fade(t,1970.,1974.)
    d*=1.-.061*fade(t,1971.,1974.)*(1.-fade(t,1979.,1982.))
    f*=1.-.161*fade(t,1971.,1976.)*crowded
    f*=1.+.179*fade(t,1973.,1976.)*(1.-fade(t,1979.,1983.))*fade(hue,.1,.98)
    early=fade(t,1973.,1976.)*(1.-fade(t,1979.,1983.))
    # Open channels between drifting clusters. This is applied in each
    # bouquet's local space so that a sparse outer tip keeps moving.
    outer=fade(np.hypot(dx,dy),2.1,9.33)
    f*=1.-.493*outer*early*grouped
    f*=1.-.279*fade(t,1976.,1979.)*(1.-fade(t,1984.,1987.))*fade(age,1.37,6.7)
    f*=np.where((group==31.)|(group==6.),.512,1.)
    f*=np.where((group==26.)|(group==5.)|(group==7.),.752,1.)
    f*=np.where((group==32.)|(group==39.),.716,1.)
    f*=np.where((group==22.)|(group==47.),.657,1.)
    f*=np.where((group==14.)|(group==20.)|(group==3.),1.173,1.)
    d*=1.+.106*fade(t,1974.,1976.)*(1.-fade(t,1977.,1979.))*(.9-.47*outer)
    heat=fade(age,.12,2.84)
    cool=fade(age,4.51,11.)
    white=np.float32([255.,252.,189.])+color(hue,(0.,-13.,-112.))
    bright=np.float32([255.,240.,142.])+color(hue,(0.,-51.,-133.))
    cc=white+heat[:,None]*(bright-white)
    cc+=color(cool,(2.,-52.,-53.))
    cc*=np.minimum(force*1.17,1.215)[:,None]
    cc[:,0]+=15.*fade(t,1973.,1976.)
    cc[:,2]*=1.-.221*fade(age,.44,3.8)
    fg=frame(s,0,channels=4)
    fine=(np.cos(phase*2.7)>.16)*fade(age,.5,2.6)
    d*=1.-.297*fine
    d*=np.where(group<=2.,.88,1.)
    warm=cc*np.float32([1.02,.926,.603])
    for sign in (-1.,1.):
        u=x+np.cos(phase*9.1+sign)*sign*(3.8+spread*.73)
        z=y+np.sin(phase*5.6-sign)*sign*(3.2+spread*1.25)
        draw_chips(fg,u,z,d*.726,np.clip(warm,0.,255.),f*fine*.86,s)
    draw_chips(fg,x,y,d,np.clip(cc,0.,255.),f,s)
    stars=fg[:,:,:3]
    im[:]=screen(im,stars)
    im[:]=screen(im,mul(soft(stars,s,1.91),(.997,.993,.882)))
    im[:]=screen(im,mul(soft(stars,s,6.93),(.337,.349,.298)))

# Small warm remnants stay visible even in front of the brilliant white sun.
# Co-ordinates are on the plane of the glow at t=1990.
_RESIDUE=[
 (164,155,.31,5.8,8.,1990.5),(148,164,-.65,4.,7.,1992.5),(164,171,.25,6.,8.,1993.4),
 (494,130,-1.7,6.,6.,1991.5),(485,139,-1.21,5.8,6.,1992.4),
 (570,222,-.2,5.1,8.3,1993.4),(393,292,.25,3.55,7.8,1994.),
 (397,304,.96,5.21,6.5,1992.8),(428,322,-1.33,4.19,8.,1993.),
 (445,337,.21,4.68,5.,1991.2),(297,394,-.23,6.33,6.,1992.6),
 (341,303,.89,1.91,7.6,1989.8),(353,356,.2,5.08,5.1,1990.1),
 (492,357,-1.7,3.23,6.2,1989.7),(507,353,-1.56,4.43,6.6,1989.9)]
@lru_cache(1)
def residue_seeds():
    g=rng(965)
    seeds=[]
    for x,y,count,w,h in [(407.,301.,123,41.,52.),(496.,131.,74,69.,83.),
             (522.,420.,73,78.,86.),(139.,229.,54,64.,61.),(444.,515.,46,72.,86.),
             (251.,385.,74,53.,88.),(173.,424.,63,46.,71.),(645.,343.,26,73.,87.)]:
        for i in range(count):
            u=x+g.normal()*w;v=y+g.normal()*h
            vx=(u-362.)*.0045+g.normal()*1.2
            vy=g.uniform(3.78,7.61)
            d=g.uniform(3.,6.6)
            born=g.uniform(1981.,1986.4)
            clear=g.uniform(1988.3,2005.8)
            seeds.append((u,v,vx,vy,d,born,clear,g.uniform(.2,.78),g.uniform(0.,6.28)))
    return np.float32(seeds).T

def residues(im,t,s):
    if not 1980.5<=t<2009.:return
    a,b,u,v,d,born,end,strength,phase=residue_seeds()
    dt=t-1990.
    x=a+u*dt
    y=b+v*dt+.076*dt*dt
    if t>=2001.:
        z=1.+line(t,2001.,0.,2005.,.1,2008.,.33)
        x=(x-360.)*z+360.
        y=(y-360.)*z+360.
    f=strength*fade(t-born,-1.,1.4)*(1.-fade(t-end,-1.75,1.81))
    f*=.811+.157*np.sin(phase+dt*.92)
    f*=line(t,1982,.639,1986,.904,1991,.584,1994,.455,1998,.332,2004,.24,2007,.116)
    fg=frame(s,0,channels=4)
    # Fine flecks alternate between pale cream and old gold.
    hue=.52+.48*np.cos(phase*3.7)
    cc=np.float32([246.,210.,92.])+color(hue,(-56.,-66.,-75.))
    draw_chips(fg,x,y,d,cc,f,s)
    layer_over(im,fg)
    im[:]=screen(im,mul(soft(fg[:,:,:3],s,3.2),1.1))
    spots=frame(s,0,channels=4)
    for j,(x0,y0,u0,v0,w,k) in enumerate(_RESIDUE):
        light=smooth(t,1984.+j%3,1986.37+j%3)*(1.-smooth(t,k-1.,k))
        if light<.02:continue
        xx=x0+dt*u0;yy=y0+dt*v0
        c=np.float32([213.,45.,4.])+np.float32([3.,41.,7.])*(.51+.47*np.cos(j*1.7))
        chip(spots,xx,yy,w,(*rgb(c*light),round(255.*light)),s)
    layer_over(im,spots,.916)
# Bright knots at the crossing of the orange rays. The head of each knot
# moves in perspective, while sparks inside it have short independent arcs.
# First light, peak, extinction, lengths along/across, angle, temperature,
# then tracked centers at t=1960, 1962, 1965, 1968, 1971, 1974 and 1978.
_KNOTS=[
 (1959.4,1963.8,1976.5,10,6,22,1.16,
  417,64,415,114,401,166,389,222,386,254,383,283,381,317),
 (1959.7,1967.2,1975.1,11,7,53,1.24,
  416,30,412,76,408,134,411,181,411,208,404,232,395,256),
 (1960.4,1964.3,1971.7,12,6,-58,1.02,
  430,22,447,88,445,140,444,152,444,188,444,218,440,246),
 (1961.1,1965.1,1974.3,14,7,-38,.97,
  429,5,446,54,448,106,444,117,443,121,447,150,460,191),
 (1962.3,1966.7,1975.1,18,7,-35,.87,
  438,9,465,32,470,67,462,92,448,111,454,149,471,187),
 (1960.6,1963.6,1969.4,12,7,-37,.81,
  387,42,379,80,372,130,370,163,362,196,353,228,338,259),
 (1963.2,1965.9,1972.1,19,6,13,.88,
  377,39,363,85,347,128,338,186,325,216,307,248,278,291),
 (1964.5,1968.8,1974.6,20,6,-23,.89,
  384,48,336,84,306,141,284,178,274,210,264,245,246,276),
 (1966.2,1971.3,1974.8,12,6,-18,.94,
  382,49,321,79,294,138,271,181,252,214,239,248,227,288),
 (1962.4,1966.8,1973.7,16,6,27,.84,
  389,44,376,92,363,173,356,221,341,251,336,279,330,318),
 (1965.1,1968.8,1974.9,18,7,-58,.81,
  382,43,355,104,350,183,336,262,329,310,319,354,304,401),
 (1964.3,1968.1,1974.6,17,7,78,.89,
  409,66,413,134,398,231,388,302,383,331,381,366,372,402),
 (1963.7,1968.8,1973.7,27,8,62,.68,
  407,40,413,111,410,193,411,259,401,309,397,353,394,392),
 (1964.8,1968.8,1974.8,18,7,-27,.71,
  435,32,442,102,454,166,457,226,454,266,448,304,438,351),
 (1965.3,1969.9,1975.8,15,6,46,.82,
  427,50,443,101,455,182,464,249,464,287,465,330,472,377),
 (1963.9,1968.1,1976.2,21,8,51,.62,
  447,44,477,108,515,180,537,229,542,273,555,312,557,361),
 (1963.4,1968.2,1974.8,16,6,30,.66,
  440,10,472,40,489,79,511,110,519,148,533,174,544,210),
 (1961.4,1965.9,1970.7,11,9,42,.65,
  382,5,384,27,375,86,369,135,364,171,359,201,352,228),
 (1966.1,1971.8,1976.8,22,9,-30,.69,
  376,40,355,111,343,203,316,281,309,321,295,362,284,402)]

@lru_cache(1)
def knot_seeds():
    g=rng(971)
    pts=[]
    paths=[]
    for i,(start,peak,end,r,h,theta,temp,*centres) in enumerate(_KNOTS):
        paths.append(centres)
        rad=np.radians(theta)
        for j in range(round(r*h*.41)):
            z=g.uniform(-1.,1.)
            # Uneven distribution leaves gaps between little hot clusters.
            along=g.normal(0.,.875)
            across=g.normal(0.,.856)+.11*along*along
            u=along*r*np.cos(rad)-across*h*np.sin(rad)
            v=along*r*np.sin(rad)+across*h*np.cos(rad)
            edge=g.uniform(2.1,8.4)*(.96-.174*abs(along))
            phase=g.uniform(0.,2.*np.pi)
            hue=g.uniform(.36,1.21)*temp
            pts.append((i,start+z*.75,peak,end+z*.78,u,v,edge,phase,hue,temp))
    knots=[[t,*xy.ravel()] for t,xy in zip([1960,1962,1965,1968,1971,1974,1978],
          np.float32(paths).reshape(len(_KNOTS),-1,2).swapaxes(0,1))]
    # Put the hotter part of a knot on its own foreground plane.
    return np.float32(sorted(pts,key=lambda p:p[8])).T,knots

def highlights(im,t,s):
    if t<1959.1 or t>=1977.8:return
    attr,controls=knot_seeds()
    ident,birth,peak,end,u,v,w,phase,hue,temp=attr
    loc=kf(t,controls).reshape(-1,2)[ident.astype(int)]
    age=t-birth
    focus=(1.-smooth(t,1969.5,1975.6))
    shoot=fade(age,-.4,1.1)*(1.-fade(t-end,-1.6,.51))
    pulse=.665+.335*np.exp(-.5*((t-peak)/2.34)**2)
    spread=(.661+fade(age,1.,7.)*.156)
    x=loc[:,0]+u*spread+np.cos(phase+age*.622)*2.1
    y=loc[:,1]+v*spread+np.sin(phase+age*.744)*1.8
    alpha=shoot*pulse*(.794+.246*np.sin(phase*1.3+t*.813))
    alpha*=line(t,1959.,.63,1962.,.816,1966.,.892,1971.,.864,1976.,.62)
    alpha*=np.where(ident<=1.,1.3,np.where(ident==2.,1.035,.85))
    alpha*=np.where(ident==4.,.63,1.)
    lift=fade(t,1965.7,1968.)*(1.-fade(t,1972.7,1974.9))
    alpha*=np.where((ident==0.)|(ident==1.),1.,1.-.367*lift)
    alpha*=1.-lift*.971*spot(x,y,348.,213.+7.*(t-1968.),44.,8.)
    alpha*=1.-.27*fade(1.-temp,.23,.44)
    tint0=np.clip(hue,0.,1.)
    c=np.stack((219.+45.*tint0,37.+189.*tint0,5.+45.*tint0*tint0),axis=1)
    fg=frame(s,0,channels=4)
    draw_chips(fg,x,y,w*(.886+.143*np.cos(phase+age*1.243)),c,alpha,s)
    layer_over(im,fg,.981)
    rgb0=fg[:,:,:3]
    im[:]=screen(im,mul(soft(rgb0,s,2.37),(.869,.78,.619)))
    im[:]=screen(im,mul(soft(rgb0,s,6.1),.203+.079*focus))
    # Warm haze takes some of the blue out of the moon. It remains highly
    # localized; the darker sky uses the first layer of illumination alone.
    clear=soft(fg[:,:,3],s,13.2)
    glint=line(t,1959.,.22,1962.,.74,1966.,.95,1969.,1.,1972.,.94,1976.,.1)
    factor=np.float32([.012,.403,.873])*glint
    dim=cv.transform(clear,factor[:,None])
    im[:]=cv.subtract(im,cv.multiply(dim,im,scale=1./255.))
    # A few concentrated white-gold flares appear on top of these streaks.
    blaze=frame(s,0,channels=4)
    f=fade(hue,.44,1.1)*alpha
    f*=np.where(ident<2.,1.4,.89)*line(t,1959.,0.,1962.,.68,1966.,1.12,1970.,.825,1974.,.536,1977.,0.)
    f*=.347+.706*np.exp(-(u*u+v*v)*.008)
    pale=np.float32([255.,209.,67.])+color(np.sin(phase),(0.,38.,39.))
    draw_chips(blaze,x,y,w*.92+1.2,pale,f,s)
    gold=blaze[:,:,:3]
    im[:]=screen(im,gold)
    im[:]=screen(im,mul(soft(gold,s,3.3),1.041))

# Occasional red sparks in front of the moon stay distinct through the glare.
# Marker x,y at 1968, velocity, edge, variation in hue, and last visible time.
_RUBIES=[
    (366.,41.,.2,12.,10.,.2,1973.2),(337.,58.,-6.4,16.,13.,.7,1971.1),
    (367.,63.,.1,12.35,12.,.68,1971.1),(413.,62.,-2.9,13.8,11.3,.4,1973.8),
    (355.,88.,.5,10.6,10.,.5,1970.3),(392.,85.,-3.3,13.5,11.,.44,1972.9),
    (376.,89.,-.7,12.,6.,.92,1971.1),(325.,103.,-2.,13.,8.,.26,1970.9),
    (405.,101.,-2.2,14.8,9.5,.13,1971.7),(378.,109.,-8.,12.,11.,.38,1971.2),
    (368.,121.,-4.1,7.,11.,.58,1971.4),(406.,121.,-2.7,15.6,10.,.74,1971.3),
    (383.,136.,-5.8,10.6,7.,.72,1971.3),(344.,143.,-6.4,9.2,12.,.56,1972.5),
    (356.,152.,-5.8,11.6,8.,.2,1970.2),(422.,148.,-.8,15.,9.,.4,1973.5),
    (382.,166.,-3.,13.,9.,.88,1970.8),(460.,171.,-3.2,12.,7.,.53,1973.2),
    (430.,56.,.1,13.4,7.,.43,1975.3),(444.,70.,4.,12.,9.,.64,1973.2),
    (339.,55.,.5,12.,8.,.37,1974.9),(398.,42.,-1.5,12.,9.,.41,1973.1)]

def rubies(im,t,s):
    if not 1960.<t<1976.:return
    x0,y0,dx,dy,w,hue,end=np.float32(_RUBIES).T
    a=t-1968.
    dt=a*(1.-a*.013)
    x=x0+dx*dt+np.cos(a*.73+dx)*.72
    y=y0+dy*dt+np.sin(a*.58+dx)*1.11
    d=w*(1.-.193*fade(a,0.,6.))
    alpha=fade(t,1960.,1965.5)*(1.-fade(t-end,-.48,.61))
    alpha*=.784+.164*np.cos(dx*1.83+t*.78)
    c=np.float32([223.,31.,4.])+color(hue,(19.,46.,19.))
    fg=frame(s,0,channels=4)
    draw_chips(fg,x,y,d,c,alpha,s)
    draw_chips(fg,x+.234*d,y+.279*d,d*.33,c+np.float32([30.,39.,24.]),alpha*.949,s)
    layer_over(im,fg)
    # The dimmer shell is moving fast enough to leave a broken red
    # fringe on alternate sides of the little square faces.
    x1=x+d*.39*np.cos(dx*1.617+t*.26)
    y1=y+d*.44*np.sin(dx*1.41+t*.19)
    dots=frame(s,0,channels=4)
    draw_chips(dots,x1,y1,d*.38,c+np.float32([11.,-12.,2.]),alpha*.67,s)
    layer_over(im,dots)
    # Reduced blue through the exposed parts of the blast.
    from scenes.rush_summit import moon_pose
    cx,cy,side=moon_pose(t)
    u,v=coords()
    wash=spot(u,v,cx+side*.668,cy+side*.72,.507*side,.493*side)
    wash+=.279*spot(u,v,cx+side*.1,cy+side*.44,.417*side,.523*side)
    fog=line(t,1960.,0.,1962.,.53,1964.,.33,1966.,.79,1968.,.97,1970.,.89,1974.,.41,1976.,0.)
    mask=byte(wash*fog*255.)
    dim=cv.transform(grow(mask,s),np.float32([[.017],[.046],[.089]]))
    im[:]=cv.subtract(im,cv.multiply(dim,im,scale=1./255.))

# Large warm arcs outlive the burst. A centerline on the 1977 plane and
# four displacement controls let their ends turn inward at different rates.
# Each row stores first/last light, relative density, colour and bead size,
# offsets at 1974, 1980, 1983, followed by the points along the arc.
_BOWS=[
 (1970.1,1982.7,1.12,1,14., 24,-14, -7,15, -20,25,
     [(615,365),(600,343),(591,324),(565,322),(551,304)]),
 (1970.8,1985.8,.76,2,13., -14,-28, -5,17, -1,32,
     [(485,261),(500,275),(512,296),(527,309)]),
 (1970.6,1985.1,1.16,0,13., -17,-33, -9,18, -19,26,
     [(524,342),(536,345),(551,362),(562,374),(571,387)]),
 (1971.,1986.1,1.,1,14., -7,-18, -10,4, -15,7,
     [(509,413),(528,427),(551,411),(563,421),(571,445)]),
 (1971.3,1986.9,.712,2,15., -11,-22, -13,11, -20,13,
     [(550,439),(566,439),(577,453)]),
 (1971.9,1982.2,.897,1,15., 14,-23, -16,6, -27,8,
     [(590,403),(613,399),(629,408),(646,405),(658,400)]),
 (1970.7,1985.3,.88,0,15., -9,-40, -15,-6, -31,-1,
     [(666,427),(685,462),(694,460),(700,474),(709,494)]),
 (1970.3,1982.7,.884,0,15., -11,-31, -11,8, -23,13,
     [(388,447),(406,432),(425,452),(448,442),(456,464),(476,465)]),
 (1970.1,1985.8,1.3,1,14., -4,-20, -7,19, -12,26,
     [(388,513),(412,514),(427,502),(451,512),(463,532)]),
 (1970.6,1983.3,1.2,2,14., 5,-26, -3,6, -6,12,
     [(417,372),(425,397),(431,419),(435,424)]),
 (1970.5,1984.7,1.4,0,12., 7,-16, -2,13, -7,18,
     [(376,412),(379,434),(382,449),(381,470),(378,486)]),
 (1970.4,1982.8,.67,2,12., 6,-24, -8,15, -10,18,
     [(363,484),(364,515),(359,548),(364,568),(360,601)]),
 (1970.6,1985.8,1.08,0,12., 7,-21, -4,8, -8,14,
     [(348,340),(328,338),(315,327),(307,350),(299,390),(294,428),(290,444)]),
 (1971.1,1982.3,.78,2,14., 6,-22, -3,8, -6,19,
     [(351,394),(338,415),(328,430)]),
 (1970.2,1985.2,.896,1,14., 10,-21, -4,8, -8,11,
     [(378,308),(365,334),(347,310),(336,313),(315,305)]),
 (1970.9,1984.2,.759,1,14., 8,-11, -3,7, -8,10,
     [(337,504),(337,516)]),
 (1971.3,1988.4,.936,2,12., 13,-16, -6,5, -13,11,
     [(278,448),(267,471),(249,493),(249,512),(235,542),(236,570),(239,602)]),
 (1971.8,1983.2,1.02,1,13., 9,-27, 4,19, 7,25,
     [(128,387),(152,361),(170,355),(193,335),(213,335)]),
 (1971.9,1984.4,1.24,1,12., 10,-17, 8,16, 15,31,
     [(201,307),(167,295),(148,320),(122,299),(96,306)]),
 (1972.2,1982.,1.11,1,13., 18,-24, 7,21, 21,38,
     [(147,211),(168,212),(191,201),(209,225),(212,199),(236,207)]),
 (1970.6,1984.8,1.01,0,11., 32,-33, 1,13, -5,24,
     [(34,144),(54,135),(87,135),(124,137),(146,139)]),
 (1970.9,1985.3,1.18,1,13., 12,-26, -11,17, -12,27,
     [(167,83),(192,77),(215,113)]),
 (1970.,1983.2,.841,1,11., 8,-21, -12,19, -23,30,
     [(628,139),(644,151),(662,149),(676,136),(697,147)]),
 (1970.3,1984.,1.38,1,14., 9,-22, -3,16, -6,25,
     [(455,144),(491,166),(513,145),(552,154),(588,156)]),
 (1970.4,1984.7,.975,1,13., 4,-20, -10,16, -19,24,
     [(474,91),(507,99),(530,112)])]
@lru_cache(1)
def bow_seeds():
    g=rng(974)
    controls=[]
    seeds=[]
    for i,(birth,end,density,hue,d,x1,y1,x2,y2,x3,y3,spine) in enumerate(_BOWS):
        controls.append([[x1*1.91,y1*1.99],[x1,y1],[0.,0.],[x2,y2],[x3,y3],[x3*1.3,y3*1.5]])
        pts0=np.float32(spine)
        offsets=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(pts0,axis=0),axis=1))]
        n=max(2,round(density*offsets[-1]/13.1))
        order=np.sort(g.uniform(0.,offsets[-1],n-1))
        order=np.r_[0.,order,offsets[-1]]
        for j,z in enumerate(order):
            u=np.interp(z,offsets,pts0[:,0])+g.normal()*2.3
            v=np.interp(z,offsets,pts0[:,1])+g.normal()*2.3
            w=d*g.uniform(.46,1.016)
            if j==1:w=d*1.013
            c=np.float32([(245.,102.,21.),(231.,77.,13.),(228.,41.,6.)][hue])
            c*=g.uniform(.79,1.09)
            seeds.append([i,birth+g.uniform(-1.,1.5),end+g.uniform(-1.67,1.),u,v,w,
                      *c,g.uniform(.021,6.24),g.normal()*.44,g.normal()*.45])
    rows=[[t,*xy.ravel()] for t,xy in zip([1970.,1974.,1977.,1980.,1983.,1988.],
           np.float32(controls).swapaxes(0,1))]
    return np.float32(seeds).T,rows
def bows(im,t,s):
    if not 1969.75<=t<1989.5:return
    p,controls=bow_seeds()
    i,birth,end,u,v,w,r,g,b,phase,dx,dy=p
    shift=kf(t,controls).reshape(-1,2)[i.astype(int)]
    x=u+shift[:,0]+dx*(t-1977.)+np.sin(t*.56+phase)
    y=v+shift[:,1]+dy*(t-1977.)+np.cos(t*.43+phase)
    fadeout=1.-fade(t-end,-1.82,.61)
    f=fade(t-birth,-.41,1.32)*fadeout
    flicker=np.sin(phase*1.867+t*.97)
    f*=line(t,1970.,0.,1972.,.25,1973.,.489,1976.,.79,1979.,.837,1983.,.77,1988.,.837)
    f*=.919+.121*flicker
    d=w*(.905-.152*fade(t,1977.,1984.)+.113*flicker)*(.78+.22*fadeout)
    pulse=fade(t,1971.,1975.)*(1.-fade(t,1981.,1987.))
    f*=1.+pulse*.486
    d*=1.-pulse*.168
    c=np.stack((r,g,b),axis=1)
    c*=1.+pulse*np.float32([.128,-.09,-.173])
    fg=frame(s,0,channels=4)
    draw_chips(fg,x,y,d,c,f,s)
    draw_chips(fg,x+d*.37*np.cos(phase),y+d*.39*np.sin(phase),d*.41,
               c+np.float32([33.,21.,10.]),f*.893,s)
    layer_over(im,fg)
    im[:]=screen(im,mul(soft(fg[:,:,:3],s,3.73),.31+.212*pulse))
    # Broken yellow tips on a few receding clumps.
    hot=fade(np.sin(phase*1.82+t*.32),.37,.97)
    tip=frame(s,0,channels=4)
    for k in (0.,1.):
        edge=d*(.19+.204*k)+1.1
        vx=x+(.18+.28*k)*d*np.cos(phase*3.8+k)
        vy=y+(.35+.23*k)*d*np.sin(phase*1.8+k)
        draw_chips(tip,vx,vy,edge,c+np.float32([27.,93.,20.]),hot*pulse*f*.92,s)
    im[:]=screen(im,mul(soft(tip[:,:,:3],s,.77),1.02))
    im[:]=screen(im,mul(soft(tip[:,:,:3],s,2.93),.86))

# Slowly drifting white and yellow centers behind the expanding dust.
# First light, peak, extinction, white fraction, radius, and centers
# at 1973, 1977, 1981 and 1985. A fine trail survives each small flash.
_FLEURS=[
 (1971.2,1974.6,1979.1,.76,8.,  453,287,440,323,432,344,421,363),
 (1972.9,1975.2,1979.4,.89,8.,  395,332,398,362,397,382,394,396),
 (1973.2,1977.4,1983.7,.35,10., 269,318,285,358,285,367,290,378),
 (1972.6,1975.2,1982.4,.55,10., 384,274,377,304,367,323,363,346),
 (1972.7,1978.1,1985.4,.46,12., 207,255,222,303,237,320,246,350),
 (1974.9,1978.2,1984.2,.23,8.,  133,184,143,219,147,244,158,275),
 (1975.1,1979.1,1983.2,.66,9.,  122,328,132,343,138,358,146,369),
 (1975.4,1978.5,1985.9,.55,11., 395,223,397,265,398,281,375,293),
 (1975.9,1981.4,1987.3,.66,10., 444,136,437,182,432,209,432,231),
 (1976.4,1980.6,1987.3,.82,9.,  404,166,408,230,409,255,423,277),
 (1975.5,1980.9,1986.9,.25,9.,  350,207,380,232,371,263,367,311),
 (1976.3,1982.3,1987.8,.51,8.,  325,248,335,262,339,289,329,308),
 (1976.1,1981.4,1988.7,.81,8.,  270,218,273,253,281,299,291,336),
 (1974.7,1978.1,1983.4,.47,8.,  300,55,299,88,297,112,292,144),
 (1976.3,1979.2,1983.6,.35,9.,  490,297,568,365,532,379,512,389),
 (1977.5,1981.2,1985.7,.58,8.,  485,257,461,284,459,309,451,315),
 (1977.6,1981.7,1986.4,.82,9.,  462,111,459,170,473,197,488,239),
 (1977.3,1980.4,1984.8,.31,10., 561,199,539,219,529,232,513,247),
 (1978.2,1982.3,1988.9,.83,7.,  450,202,445,230,442,256,440,270),
 (1978.9,1984.2,1989.8,.59,8.,  312,168,319,181,333,213,328,259),
 (1979.5,1982.5,1986.2,.68,7.,  347,289,360,309,367,325,358,341),
 (1979.7,1984.4,1988.6,.55,9.,  596,66,537,91,518,129,494,164),
 (1980.3,1983.9,1987.8,.76,7.,  687,125,645,150,609,183,573,224),
 (1980.4,1984.1,1988.8,.61,8.,  451,245,430,285,395,303,388,343),
 (1980.5,1983.1,1987.1,.84,8.,  34,184,11,198,1,209,23,235),
 (1981.1,1984.8,1988.5,.81,7.,  85,243,94,263,109,303,129,337)]
@lru_cache(1)
def stamen_seeds():
    coords0=[]
    seeds=[]
    g=rng(985)
    for i,(birth,peak,end,hue,r,*p) in enumerate(_FLEURS):
        coords0.append(p)
        n=round(r*5.4)
        for j in range(n):
            phi=g.uniform(0.,2.*np.pi)
            z=g.uniform(.34,1.29)
            x=math.cos(phi)*z
            y=math.sin(phi)*z*g.uniform(.793,1.281)
            size0=g.uniform(2.82,5.74)
            warmth=np.clip(hue+g.normal()*.23,0.,1.)
            seeds.append([i,birth+g.uniform(-.45,.42),peak,end+g.uniform(-.5,.81),x*r,y*r,size0,
                 warmth,g.uniform(0.,2.*np.pi),float(j<round(n*.47)),g.uniform(.62,1.32)])
    rows=[[t,*xy.ravel()] for t,xy in zip([1973.,1977.,1981.,1985.],
        np.float32(coords0).reshape(len(_FLEURS),-1,2).swapaxes(0,1))]
    return np.float32(seeds).T,rows

def petal_light(im,t,s):
    if not 1970.8<t<1990.5:return
    seeds,controls=stamen_seeds()
    i,birth,peak,end,dx,dy,w,hue,phase,close,energy=seeds
    dt=np.clip(t,1973.,1985.)
    p=kf(dt,controls).reshape(-1,2)[i.astype(int)]
    drift=t-dt
    age=t-birth
    agepos=np.maximum(age,0.)
    travel=close*(.436+.057*agepos)+(1.-close)*(.56+agepos*.917)
    x=p[:,0]+travel*dx+.79*np.sin(age*.82+phase)
    y=p[:,1]+travel*dy+drift*6.7+.042*agepos*agepos+.77*np.cos(age*.43+phase)
    twinkle=.866+.184*np.sin(1.25*age+phase)
    opacity=fade(age,-.31,1.32)*(1.-fade(t-end,-1.94,.67))
    opacity*=.691+.309*np.exp(-.5*((t-peak)/1.75)**2)
    opacity*=twinkle*energy
    opacity*=line(t,1971.,.2,1974.,.676,1977.,.913,1981.,.996,1985.,1.091,1989.,.771)
    opacity*=np.where((i==5.)|(i==6.)|(i==13.),.621,1.)
    opacity*=1.-.209*fade(t,1978.,1981.)*(1.-fade(t,1983.,1986.))
    opacity*=1.+.18*fade(t,1980.,1983.)*(1.-fade(t,1986.,1989.))
    d=w*(.932+.157*np.sin(phase*1.4+age))*(1.-.142*fade(age,6.,11.))
    pigment=np.float32([253.,168.,5.])+color(hue,(2.,87.,193.))
    fg=frame(s,0,channels=4)
    draw_chips(fg,x,y,d,pigment,opacity,s)
    stars=fg[:,:,:3]
    layer_over(im,fg,.411)
    im[:]=screen(im,mul(stars,.914))
    im[:]=screen(im,mul(soft(stars,s,2.74),(1.113,1.172,.879)))
    im[:]=screen(im,mul(soft(stars,s,7.8),.368))
    # At a few knots the bright grains still cast yellow over the square
    # moon, even where both planes are otherwise nearly white.
    f=fade(age,-.15,1.1)*(1.-fade(t-end,-2.38,.6))
    f*=.91+.06*np.sin(phase+age)
    keep=np.where(i<9.,.952,.681)
    keep=np.where((i==8.)|(i==9.)|(i==18.),1.05,keep)
    f*=close*keep*line(t,1971.,0.,1974.,.461,1977.,.886,1981.,1.,1984.,.919,1987.,.624,1989.,0.)
    f*=np.where((i==5.)|(i==6.)|(i==13.),.649,1.02)
    gold=frame(s,0,channels=4)
    cc=np.float32([253.,175.,12.])+color(hue,(2.,74.,127.))
    draw_chips(gold,x,y,d*1.38,cc,f,s)
    layer_over(im,gold,.815)
    im[:]=screen(im,mul(soft(gold[:,:,:3],s,3.21),(.947,1.174,.947)))
