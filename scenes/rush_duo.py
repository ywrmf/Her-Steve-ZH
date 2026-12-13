"""Two front-facing walkers in the square sun.

Each block has an independent projected basis, including a receding side.
The head dimensions, face texture, arms, body and reflected light can be
adjusted independently. Nose and sleeve offsets are in head-width units.
"""
from scenes.rush_paint import *

# Left and right head: upper-left corner, top axis, descending axis.
_HEADS=[
[1981,223,784,111,4,-3,115,377,724,107,0,-1,107],
[1982,226,731,108,4,-3,112,374,665,104,0,-1,104],
[1983,228,682,106,4,-3,110,371,627,102,0,-1,104],
[1984,230,647,104,3,-3,108,371,594,100,0,-1,102],
[1985,232,607,102,4,-3,106,370,561,98,0,-1,99],
[1986,234,567,100,4,-3,104,370,524,95,0,-1,97],
[1987,236,540,97,4,-3,102,369,501,94,0,-1,95],
[1988,238,514,95,4,-3,100,369,481,92,0,-1,93],
[1989,239,495,94,2,-3,99,369,463,91,0,-1,92],
[1990,240,474,94,2,-3,98,369,447,90,0,-1,91],
[1991,240,456,94,2,-3,99,369,432,89,0,-1,91],
[1992,241,439,93,3,-3,98,369,421,89,0,-1,91],
[1993,241,426,93,3,-3,98,369,410,89,0,-1,91],
[1994,241,416,93,3,-3,98,369,402,89,0,-1,91],
[1995,241,405,93,3,-3,98,369,394,90,0,-1,92],
[1996,240,392,94,3,-3,99,369,386,91,0,-1,93],
[1997,238,385,96,3,-3,101,369,382,93,0,-1,95],
[1998,237,381,97,3,-3,104,369,379,95,0,-1,96],
[1999,233,375,100,4,-3,106,369,377,97,0,-1,98],
[2000,229,372,103,4,-3,108,369,375,99,0,-1,101],
[2001,225,369,106,4,-3,111,370,377,101,0,-1,103],
[2002,220,369,110,4,-4,114,371,378,105,1,-1,106],
[2003,214,368,114,6,-5,120,371,382,110,2,-2,112],
[2004,206,370,122,7,-9,130,371,387,116,3,-4,118],
[2005,195,374,130,10,-10,139,371,394,124,5,-5,127],
[2006,177,385,141,12,-12,149,371,411,135,8,-9,138],
[2007,158,393,155,18,-16,162,370,426,149,12,-12,151],
[2008,133,408,172,24,-22,180,368,450,165,17,-17,168],
[2009,101,431,193,34,-31,202,363,486,190,23,-24,191],
[2010,45,469,228,45,-45,238,355,542,219,32,-34,225],
[2011,-32,543,269,50,-48,280,339,633,268,45,-45,275],
[2012,-169,673,343,72,-75,359,322,768,332,69,-70,340],
[2013,-398,856,463,102,-103,484,279,1001,435,99,-98,448]]

def exposure(t):
    return line(t,1981,.731,1983,.842,1985,.904,1988,.975,1990,.979,1993,.949,
            1995,.982,1997,1.022,1998,.961,2001,.924,2003,.953,
            2004,.913,2006,.929,2007,.951,2008,.906,2009,.884,2010,.932,2011,.944,2012,.91)

class Plane:
    def __init__(self,dst,s,org,u,v,taper=(0.,0.)):
        self.dst=dst
        self.s=s
        self.o=np.float32(org);self.u=np.float32(u);self.v=np.float32(v)
        self.taper=np.float32(taper)
    def xy(self,x,y):
        return self.o+x*self.u+y*self.v+x*y*self.taper
    def fill(self,c,left=0.,top=0.,right=1.,bottom=1.):
        self.polygon(c,[(left,top),(right,top),(right,bottom),(left,bottom)])
    def polygon(self,c,points):
        xy=np.float32(points)
        x=xy[:,0,None];y=xy[:,1,None]
        poly(self.dst,self.xy(x,y),pix(c),self.s)

@lru_cache(2)
def portrait(right):
    # A hand-built square portrait with projected light and stepped hair.
    # The same independent design is reused during the entire camera move.
    scale=224
    x,y=coords(scale,scale)
    x=x/720.;y=y/720.
    def add_rect(a,b,c,d):return (x>=a)&(x<c)&(y>=b)&(y<d)
    if right:
        light=spot(x,y,.49,.54,.36,.33)
        c=np.float32([217.,97.,57.])+color(light,(-47.,-21.,-10.))
        hair_light=spot(x,y,.55,.39,.42,.25)
        locks=np.float32([234.,83.,24.])+color(hair_light,(-55.,-31.,-12.))
        locks+=color(spot(x,y,.465,.006,.531,.04),(9.,5.,5.))
        fringe=(y<.248)|((x<.486)&(y<.361))|((x<.36)&(y<.489))
        fringe|=((x>=.728)&(y<.348))|((x>=.85)&(y<.48))
        c=np.where(fringe[...,None],locks,c)
        c+=color(spot(x,y,.103,.702,.096,.24),(7.,2.,1.))
        c+=color(add_rect(.492,.249,.73,.35),(3.,-10.,-6.))
        # Eyes sit slightly higher in her face than in the side-view shot.
        for a,b in [(.125,.244),(.729,.85)]:
            c+=color(add_rect(a,.487,b,.614),(9.,18.,19.))
        for a,b in [(.241,.361),(.612,.734)]:
            c=np.where(add_rect(a,.483,b,.615)[...,None],np.float32([79.,36.,8.]),c)
        c+=color(add_rect(.365,.729,.611,.855),(-10.,-13.,-7.))
        c+=color(add_rect(.492,.758,.61,.848),(-2.,-4.,1.))
        c-=color(fade(y,.834,1.)+np.zeros_like(x),(28.,15.,12.))
        c-=color(add_rect(0.,.964,1.,1.),(11.,8.,5.))
    else:
        rim=spot(x,y,1.,.54,.151,.34)
        c=np.float32([151.,46.,20.])+color(rim,(41.,18.,13.))
        c+=color(spot(x,y,.43,.369,.117,.173),(7.,4.,4.))
        c-=color(fade(y,.6,.959)+np.zeros_like(x),(41.,12.,7.))
        hair=(y<.206)|((x<.129)&(y<.326))|((x>.876)&(y<.326))
        m=np.float32([76.,18.,3.])+color(spot(x,y,.735,.01,.541,.11),(35.,22.,7.))
        m+=color(spot(x,y,.997,.175,.099,.19),(38.,14.,3.))
        c=np.where(hair[...,None],m,c)
        for a,b in [(.121,.245),(.746,.863)]:
            c+=color(add_rect(a,.428,b,.541),(45.,54.,53.))
        for a,b in [(.241,.362),(.617,.746)]:
            c=np.where(add_rect(a,.424,b,.547)[...,None],np.float32([81.,21.,25.]),c)
        c=np.where(add_rect(.37,.545,.623,.66)[...,None],np.float32([91.,22.,5.]),c)
        chin=add_rect(.251,.658,.744,1.)|(y>.89)
        dark=np.float32([55.,13.,0.])+color(rim,(40.,10.,3.))
        dark+=color(spot(x,y,.193,.737,.126,.15),(12.,5.,0.))
        c=np.where(chin[...,None],dark,c)
        c=np.where(add_rect(.37,.659,.619,.779)[...,None],np.float32([99.,28.,9.]),c)
    cells=hashgrid(x,y,.111,.111,seed=1022 if right else 1021)
    # Break up the broad faces with a few low-contrast, object-space
    # patches. A soft band below the hair casts a traveling shadow.
    salt=hashgrid(x,y,.068,.077,seed=911 if right else 912)
    c+=color(cells,(4.32,2.06,1.32))+color(salt,(1.8,1.45,1.07))
    if right:
        c+=color(spot(x,y,.88,.51,.11,.36),(5.,3.,2.))
        c-=color(spot(x,y,.52,.315,.43,.18),(11.,11.,14.))
        c-=color(spot(x,y,.54,.772,.43,.172),(9.,6.,10.))
        c-=color(spot(x,y,.397,.854,.13,.091),(6.,5.,3.))
        c+=color(spot(x,y,.313,.543,.073,.08),(12.,4.,-1.))
        c+=color(spot(x,y,.245,.036,.25,.079),(4.,6.,1.))
        c+=color(spot(x,y,.58,.45,.094,.13),(7.,7.,4.))
        c-=color(spot(x,y,.063,.471,.108,.419),(5.,2.,6.))
    else:
        c-=color(spot(x,y,.563,.537,.352,.265),(4.,4.,4.))
        c-=color(spot(x,y,.91,.727,.087,.112),(6.,7.,8.))
        c+=color(spot(x,y,.495,.302,.121,.094),(3.,3.,3.))
        c+=color(spot(x,y,.199,.505,.157,.195),(5.,2.,-1.))
        c-=color(spot(x,y,.586,.647,.178,.178),(6.,3.,2.))
        c+=color(add_rect(.79,.433,.872,.539),(5.,3.,4.))
    return np.dstack((byte(c),np.full((scale,scale),255,np.uint8)))

def paint_head(dst,t,s,plane,right):
    q=np.float32([plane.xy(0.,0.),plane.xy(1.,0.),plane.xy(1.,1.),plane.xy(0.,1.)])
    if q[:,1].min()>=721:return
    # Only the small projected rectangle is allocated.
    lo=np.maximum(np.floor(np.min(q,axis=0)*s)-2,0).astype(int)
    hi=np.minimum(np.ceil(np.max(q,axis=0)*s)+2,720*s).astype(int)
    w,h=hi-lo
    if min(w,h)<1:return
    x,y=lo
    a=warp(portrait(right),q*s-lo,1,(w,h))
    crop=dst[y:y+h,x:x+w]
    if dst.shape[2]==4:
        # Keep the full premultiplied layer for the fast final push.
        crop[:]=cv.add(cv.multiply(crop,cv.merge([cv.bitwise_not(a[:,:,3])]*4),scale=1./255.),a)
    else:layer_over(crop,a)

def faces(dst,t,s):
    p,u,v,q,a,b=np.float32(kf(t,_HEADS)).reshape(6,2)
    male=Plane(dst,s,p,u*1.008,v-.009*u,.045*u)
    female=Plane(dst,s,q,a*1.005,b,.012*a)
    return male,female

# Level of the warm ledge at left, its length and slope, and the distant floor.
_LEDGE=[
 [1982,718,193,.016,780],[1983,695,197,.018,755],
 [1984,680,201,.016,739],[1985,666,203,.016,723],
 [1986,649,206,.019,705],[1987,639,209,.018,693],
 [1988,630,211,.018,684],[1989,624,212,.02,676],
 [1990,617,213,.021,669],[1991,612,214,.022,662],
 [1992,607,214,.023,658],[1993,604,214,.024,655],
 [1994,602,214,.025,653],[1995,602,213,.026,653],
 [1996,603,211,.024,655],[1997,605,209,.025,657],
 [1998,608,206,.027,661],[1999,614,203,.025,668],
 [2000,619,199,.027,675],[2001,627,193,.031,686],
 [2002,637,185,.038,699],[2003,648,175,.045,716],
 [2004,662,160,.058,738],[2005,679,142,.073,760],
 [2006,705,116,.096,794],[2007,734,84,.121,835]]
def ground(im,t,s):
    if not 1981.5<t<2007.:return
    y0,w,m,h=kf(t,_LEDGE)
    e=exposure(t)
    step=frame(s,0,channels=4)
    def plank(x,y,d,h,c):
        poly(step,[(x,y),(x+d,y+d*m),(x+d-3.,y+d*m+h),(x-3.,y+h)],pix(np.float32(c)*e),s)
    plank(-31.,y0-31.*m,w+31.,113.,(128,32,2))
    plank(-31.,y0-31.*m,88.,113.,(119,27,0))
    plank(56.,y0+56.*m,w-56.,105.,(128,30,1))
    plank(w-27.,y0+(w-27.)*m,27.,106.,(134,34,2))
    # The underlit strip across the bottom forms the moving horizon.
    for j in range(10):
        f=(j+.5)/10.
        rise=.071*max(0.,t-2000.)**2
        o=h+j*11.5
        C=np.float32([84.,25.,10.])-np.float32([42.,6.,-1.])*f
        poly(step,[(-8,o-rise),(729,o+rise),(729,o+rise+13.),(-8,o-rise+13.)],pix(C*e),s)
    if h<725.:
        x0=w-48.
        for l in [-2.,-1.,0.,1.,2.,3.,4.,5.,6.]:
            x=x0+l*79.
            poly(step,[(x,h+8.),(x+1.,h+8.),(x+3.,728.),(x-2.,728.)],pix((64,24,12)),s)
        # A tiny dried plant silhouette catches the last sliver of sun.
        for offsets in [
            [(0,75),(-1,41),(-5,31),(-8,18),(-9,5)],
            [(-2,43),(8,27),(10,13),(8,6)],
            [(-3,47),(-12,34),(-20,31)],
            [(0,42),(10,32),(16,27)],
            [(-5,27),(-14,22)],[(5,29),(7,20)]]:
            path(step,np.float32(offsets)+[x0,h-3.],pix((48.,11.,3.)),4.1,s)
        box(step,x0-8,h+22.,x0+8,h+26.,pix((56.,13.,1.)),s)
    layer_over(im,step)

def basis(plane,right):
    # Let the head tilt about its own joint. The shoulder keeps the slightly
    # flatter pitch of the horizon.
    u=plane.u
    v=np.float32([-u[1],u[0]])
    if right:
        return plane.xy(.004,.988),u*.991,v
    p=plane.xy(.047,.978)
    a=np.float32([u[0]+.024*u[1],u[1]-.024*u[0]])
    return p,a*1.012,np.float32([-a[1],a[0]])

@lru_cache(2)
def weave(right):
    x,y=coords(112,132)
    x=x/720.;y=y/720.
    grain=hashgrid(x,y,.11,.088,seed=852 if right else 854)
    grain+=.63*hashgrid(x,y,.061,.045,seed=821 if right else 829)
    grain+=.51*hashgrid(x,y,.15,.21,seed=903 if right else 943)
    grain=blur(grain,1.12)
    if right:
        grain+=spot(x,y,.018,.24,.191,.36)*1.2
        grain-=spot(x,y,.546,.618,.263,.22)*1.2
        grain+=spot(x,y,.804,.467,.14,.264)*1.25
        grain-=spot(x,y,.821,.188,.21,.065)*.71
        view=color(grain,(3.88,2.82,1.41))+np.float32([1.7,-1.94,-4.37])
    else:
        grain+=spot(x,y,.83,.17,.17,.18)*1.05
        grain-=spot(x,y,.47,.74,.22,.31)*.97
        grain+=spot(x,y,.079,.54,.102,.411)*1.4
        grain-=spot(x,y,.416,.211,.192,.061)*1.4
        view=color(grain,(2.55,2.74,1.32))+np.float32([2.1,2.64,-1.16])
    return np.float32(view)

def weather(plane,right):
    vertices=np.float32([plane.xy(0.,0.),plane.xy(1.,0.),plane.xy(1.,1.),plane.xy(0.,1.)])*plane.s
    lo=np.maximum(np.floor(vertices.min(axis=0))-2,0).astype(int)
    hi=np.minimum(np.ceil(vertices.max(axis=0))+2,720*plane.s).astype(int)
    w,h=hi-lo
    if min(w,h)<1:return
    x,y=lo
    difference=warp(weave(right),vertices-lo,1,(w,h))
    region=plane.dst[y:y+h,x:x+w,:3]
    region[:]=byte(region+difference)

def left_clothes(dst,t,s,face):
    p,u,v=basis(face,False)
    if p[1]>735:return
    pants=Plane(dst,s,p+1.176*v-.007*u,u*1.018,1.628*v-.079*u,.143*u)
    pants.fill((33.,16.,36.))
    pants.fill((45.,18.,36.),0.,0.,.38,.33)
    pants.fill((33.,17.,38.),0.,.34,.46,.95)
    pants.fill((37.,16.,30.),.536,.146,.97,.6)
    pants.fill((30.,15.,32.),.078,.404,.41,.86)
    pants.fill((23.,12.,30.),.238,.2,.45,.69)
    pants.fill((18.,10.,21.),.489,.322,.533,.959)
    pants.fill((13.,11.,17.),.481,.58,.541,.981)
    pants.fill((16.,12.,24.),.538,.475,.77,.97)
    top=Plane(dst,s,p,u,v*1.312,.021*u)
    top.fill((24,38,28))
    top.fill((26,42,32),.149,.03,.912,.947)
    top.fill((21,35,28),.45,.13,.578,.963)
    top.fill((20,36,28),.2,.53,.31,.889)
    top.fill((34,46,31),.07,0.,.22,.68)
    top.fill((29,44,32),.732,.21,.893,.96)
    top.fill((82,21,5),.243,0.,.752,.11)
    top.fill((88,24,8),.364,.096,.618,.219)
    top.fill((72,19,5),.257,.023,.694,.11)
    top.fill((42,17,34),0.,.958,.62,1.015)
    top.fill((32,14,30),.651,.992,.777,1.035)
    top.fill((26,40,30),.788,.971,.993,1.107)
    top.fill((99,31,12),.401,.121,.622,.21)
    top.fill((31,46,35),.084,.186,.173,.472)
    top.fill((27,43,30),.423,.374,.555,.83)
    top.fill((32,48,32),.391,.313,.487,.448)
    top.fill((29,45,26),.69,.429,.84,.68)
    top.fill((34,49,27),.778,.366,.876,.461)
    top.fill((26,43,28),.582,.682,.687,.93)
    top.fill((38,49,31),.179,.31,.26,.401)
    pants.fill((20,10,22),.498,.237,.611,.683)
    weather(top,False)

def right_clothes(dst,t,s,face):
    p,u,v=basis(face,True)
    if p[1]>749:return
    legs=Plane(dst,s,p+v*1.355,u*.996,1.55*v-.034*u,.096*u)
    legs.fill((50,21,12))
    legs.fill((61,24,11),.0,0.,.475,.561)
    legs.fill((53,19,10),.12,0.,.257,.661)
    legs.fill((58,24,13),.527,.0,.935,.626)
    legs.fill((41,18,12),.474,.21,.534,.68)
    legs.fill((39,24,15),.014,.554,.992,.982)
    legs.fill((31,22,15),.45,.587,.544,.999)
    legs.fill((49,33,20),.748,.613,.914,.918)
    # Left and right sleeves are foreshortened along different axes.
    a=Plane(dst,s,p+.872*u+.042*v,.446*u+.009*v,.196*u+1.369*v,.011*u)
    # Where the upper arm overlaps the coat, the narrow dark crease is
    # interrupted by warm reflected light.
    a.fill((92,41,23))
    a.fill((89,32,16),.02,.026,.81,.754)
    a.fill((118,51,32),.171,.304,.979,.968)
    a.fill((114,45,24),.0,.292,.219,.929)
    a.fill((105,60,26),0.,0.,1.,.291)
    a.fill((131,56,30),.531,.417,.896,.825)
    a.fill((86,32,15),.052,.407,.204,.865)
    a.fill((89,35,15),0.,.27,1.,.36)
    a.fill((119,70,39),.58,.05,.94,.275)
    a.fill((103,50,35),0.,.949,.91,1.)
    body=Plane(dst,s,p,u,1.447*v,.015*u)
    body.fill((75,53,25))
    body.fill((83,61,31),.05,.18,.25,.833)
    body.fill((73,51,26),.219,.24,.376,.814)
    body.fill((84,60,26),.36,.32,.52,.831)
    body.fill((80,54,22),.5,.257,.718,.806)
    body.fill((77,51,20),.736,.273,.982,.812)
    body.fill((68,49,27),0.,.753,1.,1.)
    body.fill((27,11,2),0.,.801,1.,.878)
    body.fill((21,12,3),.504,.802,.994,.88)
    body.fill((57,22,10),.103,.975,.869,1.046)
    body.fill((84,30,14),.045,-.01,.99,.21)
    body.fill((167,72,43),.235,.036,.637,.223)
    body.fill((157,66,43),.357,.161,.744,.286)
    body.fill((152,63,41),.483,.059,.746,.139)
    # A stepped orange lock runs diagonally across the collar.
    body.fill((155,46,12),.566,-.015,1.078,.157)
    body.fill((167,52,11),.727,.087,1.083,.242)
    body.fill((151,44,8),.64,.163,.92,.334)
    body.fill((161,47,9),.605,.21,.765,.426)
    body.fill((141,40,14),.75,.218,.853,.3)
    body.fill((164,54,16),.79,.243,.871,.352)
    body.fill((157,52,11),.682,.293,.786,.384)
    body.fill((65,39,16),.171,.124,.25,.218)
    body.fill((79,56,26),.325,.473,.46,.697)
    body.fill((69,51,23),.274,.538,.352,.706)
    body.fill((89,56,26),.807,.404,.924,.467)
    body.fill((78,53,19),.753,.488,.867,.7)
    body.fill((51,26,9),.0,.838,.434,.858)
    body.fill((43,20,7),.704,.825,.967,.85)
    weather(body,True)
    gap=line(t,1992,-.014,1997,.006,2002,.024,2006,.032,2008,.053)
    arm=Plane(dst,s,p-.321*u-.008*v,.371*u+.031*v,(-.15+gap)*u+1.463*v,.019*u)
    arm.fill((87,39,19))
    arm.fill((139,62,40),0.,.275,.966,.996)
    arm.fill((149,69,42),.101,.408,.798,.954)
    arm.fill((134,58,36),.768,.439,.964,.943)
    arm.fill((117,47,24),.014,.965,.978,1.)
    arm.fill((114,72,37),0.,.006,1.022,.274)
    arm.fill((102,63,29),.561,.011,1.,.226)
    arm.fill((86,32,11),-.026,.245,1.014,.337)
    arm.fill((91,36,15),.003,.26,.848,.318)
    arm.fill((156,73,45),.32,.32,.774,.782)
    arm.fill((146,62,42),.661,.441,.885,.77)
    arm.fill((131,51,30),.07,.281,.269,.394)
    arm.fill((110,68,33),.627,.061,.959,.198)

def teal(dst,t,s,face):
    """Stepped dark shape in the downstage hand, with a green rim light."""
    p,u,v=basis(face,True)
    if p[1]>674.:return
    def draw(c,points):
        xy=np.float32(points)
        x=(xy[:,0,None]-368.4)/92.15
        y=(xy[:,1,None]-475.9)/93.
        # The dark green edge swings out before the rest of the arm.
        lead=line(t,1988,10.,1993,9.,1996,7.2,1998,5.6,2001,3.,2005,0.)
        x=x+lead*fade(y,1.09,1.52)*(1.-fade(y,1.67,2.27))/92.
        poly(dst,p+x*u+y*v,pix(c),s)
    # A sliver of the knuckles remains visible below the sleeve.
    draw((107,42,18),[(463,580),(469,603),(476,613),(491,613),(497,600)])
    draw((40,17,7),[(484,545),(486,540),(498,538),(503,556),(501,559),
          (503,572),(502,575),(505,591),(504,607),(507,620),(506,623),
          (510,649),(505,652),(496,653),(493,640),(494,635),(490,628),
          (488,616),(487,613),(485,590),(486,581),(483,574),(483,562),
          (485,558),(483,553)])
    draw((30,15,5),[(485,575),(502,571),(502,578),(492,594),(495,614),(505,639),
          (505,650),(496,651),(488,614)])
    draw((56,26,12),[(487,544),(491,542),(495,554),(492,566),(487,562)])
    outer=[(489,585),(504,584)]
    for i in range(12):
        x=508+i*5.65
        y=590+i*6.65
        outer.extend([(x,y),(x+1.,y+6.6)])
    outer.extend([(577,687),(554,697),(550,687),(546,687),(546,682),
                  (542,681),(541,673),(536,672),(535,666),(528,665),(528,658),
                  (522,658),(521,652),(516,652),(514,644),(509,644),(507,638),
                  (502,637),(502,629),(497,629),(495,623),(491,615),(489,603)])
    draw((22,23,8),outer)
    draw((37,37,19),[(490,586),(501,585),(509,601),(547,643),(559,670),
                       (537,652),(523,634),(514,615)])
    draw((20,32,20),[(490,594),(495,589),(542,651),(572,672),(576,687),
                       (557,695),(533,662),(509,636),(495,617)])
    draw((31,45,40),[(493,591),(499,597),(517,622),(520,624),(546,657),
                       (540,660),(524,643),(508,625),(499,616)])
    draw((17,24,15),[(546,647),(562,658),(574,672),(577,687),(557,695),(553,679)])
    draw((28,37,26),[(525,618),(543,635),(550,650),(542,647),(530,636)])

def front_focus(dst,fg,t,s,props=False):
    e=exposure(t)
    # Warm up the figures near their lit contours. At the end of the push,
    # the heads are moving downward faster than the tip in front of them.
    a=fg[:,:,3]
    rim=cv.subtract(a,soft(a,s,5.9))
    cell=cv.add(mul(fg[:,:,:3],e),tint(rim,(31.,15.,10.)))
    fg[:,:,:3]=cv.add(cell,tint(a,(3.,2.,1.)))
    if t>=2008:
        # Scattered warm material above the left brow remains brighter
        # during the roll than it is at the center of the shot.
        x,y=coords(180,180)
        warmth=spot(x,y,43.,415.,115.,84.)*smooth(t,2007.,2010.)*(1.-smooth(t,2011.,2013.))
        fg[:,:,:3]=cv.add(fg[:,:,:3],tint(cv.multiply(grow(byte(warmth*255.),s),a,scale=1/255.),(16.,5.,1.)))
    b=line(t,1981,2.02,1986,1.76,1988,1.55,1991,1.27,1996,1.042,2000,1.06,2005,1.34,
           2007,1.41,2008,1.57,2009,1.93,2010,2.51,2011,2.95,2012,3.87,2013,4.42)
    if props:
        b*=.682
        travel=line(t,2007,0.,2008,5.1,2009,8.4,2010,10.4,2011,14.,2012,28.,2012.5,49.,2013,73.)
    else:
        travel=line(t,1981,9.5,1983,10.8,1984,9.3,1985,8.1,1986,6.2,1988,3.6,1991,1.,1994,0.,2005,0.,2007,3.7,2008,7.5,2009,13.,2010,20.,2011,28.9,2012,53.,2013,91.)
    if travel>.98:
        if props and t>=2008:
            # At the left edge the red strip is already traveling down,
            # while its right corner moves nearly along its own outer edge.
            # Those two parts have different apparent shutter directions.
            dx=line(t,2008.,-2.,2010.,-5.5,2011.,-8.5,2012.,-16.,2012.5,-27.)
            rolled=motion_blur(fg,dx*s,travel*s,7)
            soft_edge=motion_blur(fg,0.,travel*s)
            opposite=motion_blur(fg,-.82*dx*s,travel*s,7)
            soft_edge=over(soft_edge,opposite,line(t,2008.,.15,2010.,.29,2011.,.32,2012.,.57))
            x0,y0=coords(180,180)
            b0,d0=warm_basis(t)([(315,298),(307,332)])
            slope=(d0[0]-b0[0])/max(1.,d0[1]-b0[1])
            edge=x0-(b0[0]+slope*(y0-b0[1]))
            q=fade(edge,-49.,-4.)*fade(y0-b0[1],-21.,5.)*line(t,2008.,.38,2010.,.39,2011.,.47,2012.,1.)
            mixed=cv.merge([grow(byte(255.*q),s)]*4)
            fg=over(soft_edge,over(rolled,fg,.571),mixed)
            b*=line(t,2008,1.,2010,.942,2011,.82,2012,.683,2013,.781)
        elif t>=2008.:
            # A short trail remains ahead of the two falling brows.
            extension=line(t,2008.,3.5,2009.,6.7,2010.,10.4,2011.,20.,2012.,38.)
            a0=motion_blur(fg,0.,travel*s)
            ahead=shift(a0,.085*s*extension,-.62*s*extension,cv.BORDER_REPLICATE)
            fg=over(a0,ahead,line(t,2008.,.07,2010.,.093,2011.,.041,2012.,.059))
        else:
            fg=motion_blur(fg,0.,travel*s)
    layer_over(dst,soft(fg,s,b))

def players(im,t,s):
    if not 1981.<=t<2013.:return
    ground(im,t,s)
    fg=frame(s,0,channels=4)
    left,right=faces(fg,t,s)
    left_clothes(fg,t,s,left)
    paint_head(fg,t,s,left,False)
    separate=t>=2007.5
    if not separate:reach(fg,t,s,left)
    right_clothes(fg,t,s,right)
    teal(fg,t,s,right)
    paint_head(fg,t,s,right,True)
    front_focus(im,fg,t,s)
    if separate:
        fg=frame(s,0,channels=4)
        reach(fg,t,s,left)
        front_focus(im,fg,t,s,True)

# Orange stepped stage piece. Three tracked landmarks determine a local
# affine projection. At the end, the far edge survives after its owner exits.
_AMBER=[
 [1980,53,744,79,724,60,932],
 [1981,80,694,109,675,66,878],
 [1982,104,647,134,630,70,821],
 [1983,124,603,155,589,71,768],
 [1984,144,562,175,548,75,716],
 [1985,164,519,194,508,83,665],
 [1986,184,477,217,466,91,612],
 [1987,199,447,232,439,99,573],
 [1988,213,425,245,416,104,539],
 [1989,224,399,257,394,112,512],
 [1990,234,381,266,377,119,487],
 [1991,244,364,276,361,125,463],
 [1992,252,347,284,347,130,443],
 [1993,259,334,293,335,135,426],
 [1994,265,322,298,325,138,410],
 [1995,270,312,303,316,140,396],
 [1996,277,300,311,304,142,379],
 [1997,281,293,315,298,142,370],
 [1998,284,286,318,291,141,364],
 [1999,285,280,321,285,138,358],
 [2000,286,275,323,281,134,353],
 [2001,287,269,324,277,128,349],
 [2002,286,265,325,273,121,345],
 [2003,284,262,325,271,111,343],
 [2004,282,260,324,270,99,343],
 [2005,278,257,323,270,83,344],
 [2006,271,257,321,272,52,347],
 [2007,262,255,318,273,21,352],
 [2008,252,257,313,279,-21,359],
 [2009,236,264,304,289,-74,373],
 [2010,213,278,292,308,-147,404],
 [2011,172,304,269,345,-254,463],
 [2012,98,357,223,421,-426,556],
 [2012.5,45,410,181,481,-566,634],
 [2013,-16,472,127,562,-719,761]]

def warm_basis(t):
    a,b,h=kf(t,_AMBER).reshape(3,2)
    m=np.linalg.inv(np.float32([[34.,5.],[-139.,77.]]))@np.stack([b-a,h-a])
    if t>2007.5:
        # The roll foreshortens the narrow orange strip. Its visible outside
        # corner defines the last basis once the former landmark is offscreen.
        d=kf(t,[[2007,300.,327.],[2008,289.,336.],[2009,278.,356.],
                [2010,256.,381.],[2011,222.,435.],[2012,150.,534.],
                [2012.5,91.,618.],[2013,15.,740.]])
        m2=np.linalg.inv(np.float32([[34.,5.],[26.,39.]]))@np.stack([b-a,d-a])
        m=lerp(m,m2,smooth(t,2007.5,2011.))
        m[0,1]-=line(t,2008.,0.,2010.,.03,2011.,.15,2012.,.28,2013.,.013)
        m[1,1]+=line(t,2008.,0.,2010.,.018,2011.,.08,2012.,.187,2013.,0.)
        a[1]+=line(t,2008.,0.,2010.,1.,2011.,1.3,2012.,4.2,2013.,0.)
        # Foreshortening changes primarily along the front bevel in the roll.
        m[0,1]+=line(t,2010.,0.,2011.,.008,2012.,.23,2013.,0.)
        m[1,1]+=line(t,2010.,0.,2011.,.0,2012.,.002,2013.,0.)
    return lambda pts:np.float32((np.float32(pts)-[281.,293.])@m+a)

@lru_cache(1)
def warm_panel():
    # Original sprite art is drawn locally in the orientation of frame 1997.
    # Beam colour changes along its length and across the narrow bevel.
    a=frame(2,0,(234,223),4)
    x=np.arange(a.shape[1],dtype='f')[None,:]*.5+93.25
    y=np.arange(a.shape[0],dtype='f')[:,None]*.5+277.25
    p=((x-188.)*.49+(405.-y)*.52)/113.
    d=x+y-600.
    body=rampmap(p,[(-.25,35,12,5),(.0,52,29,16),(.22,89,44,19),
        (.53,147,50,14),(.78,194,57,8),(1.,227,69,11),(1.22,245,89,24)])
    body+=color(hashgrid(x-.22*y,y,11.,12.,seed=1043),(6.1,3.5,2.3))
    body+=color(spot(p,d,.97,-15.,.22,8.),(11.,10.,6.))
    body+=color(spot(p,d,.182,7.5,.16,12.),(10.,18.,11.))
    body+=color(fade(d,-9.,24.),(10.,4.,-.8))
    body-=color(fade(d,13.,27.),(23.,10.,5.))
    # Discrete one-cell changes of width are preserved through the zoom.
    upper=[(281.,293.),(279.,305.),(268.,305.),(266.,317.),(255.,317.),
           (253.,328.),(242.,328.),(240.,341.),(229.,341.),(228.,352.),
           (217.,352.),(215.,364.),(204.,364.),(203.,376.),(192.,376.),
           (190.,388.),(180.,388.),(176.,404.)]
    lower=[(197.,427.),(209.,426.),(211.,414.),(224.,414.),(226.,402.),
           (237.,402.),(239.,390.),(250.,390.),(252.,378.),(262.,378.),
           (264.,366.),(274.,366.),(277.,354.),(286.,354.),(289.,344.),
           (296.,344.),(298.,332.),(307.,332.),(315.,298.),(309.,293.)]
    def vec(seq):return np.float32(seq)-[93.,277.]
    poly(a,vec(upper+lower),(255,255,255,255),2)
    a[:,:,:3]=cv.multiply(byte(body),alpha3(a[:,:,3]),scale=1./255.)
    def face(c,seq):poly(a,vec(seq),pix(c),2)
    face((52,20,6),[(142,370),(167,369),(176,377),(176,380),(185,385),(185,394),
        (197,396),(203,407),(211,409),(212,414),(221,416),(231,427),(228,451),
        (208,455),(198,448),(188,450),(164,431),(151,423),(153,407),(142,398)])
    face((80,26,7),[(142,371),(166,370),(175,378),(165,395),(149,397),(141,394)])
    face((125,36,7),[(143,371),(165,370),(161,382),(143,387)])
    face((35,15,6),[(160,416),(182,389),(190,396),(186,414),(202,416),(209,443),
        (198,447),(178,445)])
    face((48,23,10),[(199,415),(210,410),(229,426),(226,450),(210,449),
        (204,441),(211,433)])
    face((37,18,8),[(149,409),(178,405),(172,423),(162,427),(148,422)])
    face((28,12,4),[(175,419),(187,412),(194,428),(189,435),(175,433)])
    return a

def sprite(dst,src,vertices,s):
    xy=np.float32(vertices)*s
    lo=np.maximum(np.floor(xy.min(axis=0))-2,0).astype(int)
    hi=np.minimum(np.ceil(xy.max(axis=0))+2,720*s).astype(int)
    w,h=hi-lo
    if min(w,h)<1:return
    x,y=lo
    layer=warp(src,xy-lo,1,(w,h))
    patch=dst[y:y+h,x:x+w]
    coverage=cv.bitwise_not(layer[:,:,3])
    patch[:]=cv.add(cv.multiply(patch,cv.merge([coverage]*4),scale=1./255.),layer)

def reach(dst,t,s,face):
    M=warm_basis(t)
    # Deep shadow behind the arm. The near and far edges have independent
    # end points so that the sleeve is still joined during the large pivot.
    if 1984.<=t<2010.5:
        # The wrist rolls forward at either end of the lift. At the peak,
        # more of the underlit shadow is visible below the elbow.
        dx,dy=kf(t,[[1984,5.,-5.],[1991,5.,2.],[1994,2.,-5.],[1997,0.,1.],
                [2000,-1.,2.],[2003,1.,-3.],[2005,2.,-7.],[2007,4.,-9.],
                [2008,3.,-8.],[2009,-2.,-4.],[2010,1.,2.]])
        def wrist(points):return M(np.float32(points)+[dx,dy])
        poly(dst,wrist([(109,453),(120,442),(149,410),(182,463),(156,484),
                        (114,496),(108,491)]),pix((53,20,7)),s)
        poly(dst,wrist([(113,467),(133,438),(161,462),(144,482),(116,494)]),pix((74,27,5)),s)
        p,u,v=basis(face,False)
        h0,h1=wrist([(143.,412.),(107.,451.)])
        q0=p+.024*u+.071*v
        q1=p-.034*u+.653*v
        arm=Plane(dst,s,h0,q0-h0,h1-h0,q1-q0-(h1-h0))
        arm.fill((98,30,11))
        arm.fill((101,31,12),.03,.07,.768,.41)
        arm.fill((104,32,11),.09,.52,.78,.962)
        arm.fill((100,31,12),.1,.77,.762,.94)
        arm.fill((131,40,11),0.,.0,.075,.972)
        arm.fill((144,45,11),0.,.0,.048,.529)
        arm.fill((94,28,10),.22,.0,.892,.24)
        arm.fill((73,30,8),.737,.04,.845,.968)
        arm.fill((42,34,17),.782,.014,1.,1.)
        arm.fill((37,31,17),.798,.083,.956,.72)
        arm.fill((37,35,20),.898,.622,1.,.962)
        arm.fill((49,35,21),.778,.901,.966,1.)
    # Keep the inner bevel just above the other character's hair as both
    # rotate past the camera. The red end is the pivot.
    o=np.float32([(93.,277.),(327.,277.),(327.,500.),(93.,500.)])
    w=line(t,1981.,.01,1990.,.012,1997.,0.,2002.,.018,2005.,.056,2007.,.079,
            2009.,.087,2010.,.013,2011.,0.)
    o[:,1]-=w*(o[:,1]-293.)
    sprite(dst,warm_panel(),M(o),s)
