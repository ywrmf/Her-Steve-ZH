"""The glass street at the end of the run.

The world coordinates of the distant buildings are based on the front view at
the first instant that the old birches have cleared the avenue. The stone
terrace, two sets of trees and the old lawn have independent camera transforms.
"""
from .run_land import *

@lru_cache(1)
def architecture():
    p=Plate(105,'90afcf');x,y=p.coords();R=rng(2780)
    sky=swatch(y,-55,'5087b3',78,'669cc9',196,'95c2e3',276,'c3deef',372,'a7caef')
    sky=sky+p.noise(49,591)[:,:,None]*2.8
    sky+=fade(x,332,349)[:,:,None]*fade(y,210,63)[:,:,None]*np.float32([17,15,13])
    p.paint(sky)
    # Blue-grey midday banks of cloud, with a loose scattering of small flecks.
    patches=[(107,11,79,27),(184,8,64,37),(232,1,52,28),
             (311,185,16,4),(376,162,21,7),(328,259,51,8),
             (373,268,33,8),(397,258,16,6),(282,262,30,12)]
    for a,b,w,h in patches:
        ink=['d2d6d8','cfd4d8','c7d2dc','d7d9e0'] if b<78 else ['c7d8e2','d5e3ed','c8dced']
        if 110<b<211:ink=['9cbdd6','a5c5d9','acccde']
        clump(p,R,ink,a,b,w,h,133,h*.26,.73,slant=R.uniform(-5,4))
    # The brown apartment block on the left has two receding facades.
    p.polygon('444557',-89,-108,32,-58,126,47,132,382,-100,395)
    p.polygon('535562',53,-41,126,47,132,373,53,364)
    for j in range(-4,16):
        y0=2+j*20.6
        for i in range(-4,11):
            m=i*15.1+7
            def proj(h,v):
                xx=h if h<53 else 53+(h-53)*.70
                return float(xx),v+(h-53)*(.105 if h<53 else .89)*max(.058,(392-v)/390)
            a,b,c,d=proj(m,y0),proj(m+10.9,y0),proj(m+10.9,y0+13),proj(m,y0+13)
            if a[0]>120:continue
            col=vec('262b42' if m<53 else '373b50')*R.uniform(.81,1.13)
            p.polygon(col,*a,*b,*c,*d)
            if i in (3,7):
                p.line('61606c',1.6,*a,*d)
        p.line('646472',1.12,-58,y0+13,53,y0+15,126,y0+17+(392-y0)*.23)
    p.rectangle('1a2a40',-92,329,122,392)
    for a in range(-88,132,19):
        p.rectangle('475570',a,335,a+4,390)
        p.line('40526a',1.5,a,346,a+17,350)
    p.line('6f8397',5.6,-80,309,125,336)
    p.line('59627a',2.6,-53,322,114,345)
    for i in range(-1,3):
        a=i*47+2
        p.polygon('4d5f48',a,335+1.4*i,a+12,337+1.4*i,a+10,351+1.3*i,a+1,353+1.2*i)
    # Fine pine silhouettes and a small distant rooftop visible through the gate.
    p.rectangle('546e8f',257,273,301,354)
    p.polygon('49678b',257,273,303,251,301,274)
    p.rectangle('557697',270,286,304,292)
    p.rectangle('7892ad',267,299,307,310)
    for a,h,w in [(279,114,13),(307,68,10),(325,82,9),(348,102,10),
                  (359,67,11),(377,84,10),(393,101,11),(404,128,11),(415,68,10)]:
        b=374-h
        p.rectangle('435e75',a-2,b,a+2,378)
        for j in range(h//7):
            i=b+10+7*j
            r=(.27+.79*(i-b)/h)*w
            p.polygon('3d596d',a,b+7*j,a-r,i+9,a+r,i+9)
            for k in range(6):
                u=R.uniform(-1,1)*r
                p.rectangle(R.choice(['3b556e','4a697e','39586c']),a+u-2,i+1,a+u+3,i+R.uniform(3,9))
    # Steel uprights. Widths are in screen space at the neutral projection.
    p.rectangle('263855',416,-99,781,387)
    for a in range(420,790,17):
        p.rectangle('375061',a,-96,a+2,383)
    for a in range(-68,390,34):p.rectangle('425773',416,a,783,a+2)
    for a,w in [(415,7),(434,14),(477,8),(525,7),(573,6),(641,8),(699,9)]:
        p.rectangle('d2ddea',a,-100,a+w,385)
        p.rectangle('afc1d6',a+w-2,-100,a+w,385)
    for a,w in [(485,20),(532,17),(579,30),(649,16),(708,19)]:
        p.rectangle('a7b9c8',a,-96,a+w,383)
        p.rectangle('849cb9',a+w-4,-97,a+w,383)
    p.rectangle('5b7191',422,-96,434,385)
    p.rectangle('3b526a',449,-96,477,385)
    p.rectangle('293c5b',450,-96,458,385)
    p.rectangle('8398ba',515,-96,516.5,385)
    for j in range(-2,9):
        yy=45*j+6
        p.rectangle('3b5876',506,yy,525,yy+21)
        p.rectangle('748bab',508,yy+21,524,yy+24)
        p.rectangle('243e68',509,yy+25,514,yy+43)
        p.rectangle('91a7bf',515,yy+23,518,yy+39)
    for a in range(-74,390,34):
        p.line('65768b',2.12,458,a+21,477,a)
        p.line('3e516c',2,505,a+22,525,a+22)
    # Low pink band in the planted area beyond the railing.
    p.rectangle('73837f',182,355,409,380)
    for a in range(186,434,5):
        b=R.uniform(347,359)
        p.rectangle(R.choice(['e1b9d6','c697c2','dcadca']),a,b+8,a+6,366)
    p.rectangle('324359',-56,372,784,389)
    for a in range(0,750,12):
        p.rectangle('263b52',a,333,a+2.35,381)
    for a in range(3,753,84):
        p.rectangle('2e4357',a,331,a+4.8,386)
    p.rectangle('3c586f',13,334,739,340)
    p.rectangle('546b7c',15,333,738,335)
    p.rectangle('2b445f',-16,381,765,392)
    p.line('8192a6',3.2,-50,387,418,388,752,392)
    # The white wall and ground are discontinuous at the edge of the park.
    p.polygon('c4c9d3',-92,407,126,393,376,392,741,396,798,566,-99,554)
    p.polygon('b3c1d2',-88,405,107,390,163,393,46,419,-90,438)
    p.polygon('d8d9df',158,405,288,395,365,401,333,445,175,445)
    p.polygon('dddee6',526,407,619,408,692,431,589,427)
    p.polygon('f7f6f5',318,403,375,403,348,411,310,411)
    p.polygon('eeedf2',443,398,517,399,543,412,479,410)
    p.line('dee2e8',3.1,-64,442,232,441,677,445)
    return p.texture(1.47,.45,.011,345,.69)

def view_architecture(t,s):
    # The far glass drifts to the right, then starts to turn left on the white flash.
    dx,k,dy,roll=kf(t,[
      [2352,1.1,.963,0.,.0038],[2356,-2.3,.978,0.,.0052],
      [2358,-1.3,.982,0.,.0068],[2362,-1.5,.997,0.,.0077],
      [2364,.0,1.,.0,.006],[2368,6.4,1.021,.3,-.0031],
      [2372,9.4,1.044,.21,-.0074],[2375,10.7,1.056,.15,-.011],
      [2377,10.4,1.065,.0,-.011],[2380,6.7,1.081,.0,-.011],
      [2384,1.3,1.094,.0,-.009],[2389,-4.,1.116,-.2,-.003]])
    # Keep the eye line fixed as the composition tilts.
    b=architecture().view(camera(k,dx,dy,0,(451,387),roll),s)
    x,y=np.ogrid[1:720:2,1:720:2][::-1]
    if t<2364:
        # Cool reflected sky and the ghost of the highland skyline.
        slot=fade(x,385,422)*fade(x,525,468)*fade(y,236,105)
        reflected=grade(b,(.42,.39,.38),(78,121,143))
        b=over(b,reflected,size(mask8(slot),720*s))
        white=rolloff(x,y,174,14,103,58)*.25+rolloff(x,y,336,253,73,27)*.68
        b=cv.add(b,tint(size(mask8(white),720*s),(12,10,9)))
        flare=rolloff(x,y,453+dx,148,48,77)*.91
        trim=fade(x,407,429)*fade(x,496,474)*fade(y,231,180)
        b=cv.add(b,tint(size(mask8(flare*.73+trim*.43),720*s),(29,27,21)))
        warm=fade(x,153,103)*fade(y,361,269)
        b=cv.add(b,tint(size(mask8(warm),720*s),(8,12,14)))
        morning=rolloff(x,y,257,104,190,192)*ramp(t,2359,2352)
        b=cv.add(b,tint(size(mask8(morning),720*s),(5,15,11)))
    elif t<2377:
        scale=fade(y,273,114)*fade(x,434,381)*fade(x,184,234)
        early=grade(b,(.83,.74,.65),(37,30,42))
        late=grade(b,(.83,.83,.86),(68,66,57))
        b=over(b,over(early,late,.98 if t>=2373 else .06),size(mask8(scale),720*s))
    return b

def shoots(p,R,a,b,w,h,tones,count,lean=-.24):
    # Each dark needle keeps a bright edge when the sky moves behind it.
    colors=[vec(tone) for tone in tones]
    for j in range(count):
        d=R.uniform(-1,1)
        x=a+d*w
        y=b+R.normal(0,4)-d*7
        k=h*R.uniform(.4,1.05)*max(.47,1.-.33*d*d)
        x1=x+k*(lean+.16*d+R.uniform(-.13,.14))
        width=R.uniform(.8,2.6)
        c=colors[R.integers(0,len(tones))]
        p.polygon(c,x-width,y,x1,y-k,x+width,y+1)
        if R.random()<.43:p.line(c*1.37,.75,x+width,y,x1,y-k)

def mosaic(p,R,c,x,y,d,slant):
    # Staggered diamond-shaped leaf clusters.
    q=d*.70
    dx=q*math.cos(slant);dy=q*math.sin(slant)
    p.polygon(c,x-dx+dy,y-dy-dx,x+dx+dy,y+dy-dx,
             x+dx-dy,y+dy+dx,x-dx-dy,y-dy+dx)
    if R.random()<.45:
        p.line(c*1.5,1.22,x-dx+dy,y-dy-dx,x+dx+dy,y+dy-dx)

@lru_cache(1)
def old_left_crown():
    p=Plate(108);R=rng(815)
    colors=('081c24','0c2325','172a32','2a4557','0c182e')
    p.polygon('0f2729',118,326,111,228,122,168,152,141,190,141,197,288,172,318)
    p.polygon('112729',157,149,168,107,206,82,234,81,251,132,241,155)
    p.polygon('163437',200,175,231,115,267,156,268,176)
    for a,b,w,h in [(142,201,21,51),(193,146,24,53),(217,117,28,59),(242,156,18,36),(254,164,12,34)]:
        shoots(p,R,a,b,w,h,colors,83,-.23)
    # Five groups leave small holes at the border and beneath the crown.
    for a,b,w,h,n in [(211,110,26,27,83),(241,145,24,22,102),(240,169,34,6,37),
                      (146,201,29,46,136),(140,263,26,40,118),(147,306,18,43,68)]:
        clump(p,R,colors,a,b,w,h,n,3.75,.9)
    # The canopy on the sun-facing side is thin enough to see through.
    for j in range(510):
        x=R.uniform(199,276);y=R.uniform(182,362)
        if x>225+42*math.sqrt(max(0,1-((y-290)/89)**2)):continue
        k=smooth(y,196,248)*smooth(y,365,315)*smooth(x,192,258)
        c=vec('19322d')*R.uniform(.47,1.16)
        c+=k*R.uniform(.33,1.35)*np.float32([88,125,20])
        mosaic(p,R,c,x,y,R.uniform(3,7),-.47)
    for j in range(54):
        a=R.normal(273,5)
        b=R.normal(203-(a-273)*.74,6)
        d=R.uniform(1.1,3.1)
        c=vec('203e52')*R.uniform(.61,1.4)
        p.rectangle(c,a-d,b-d,a+d,b+d)
    # Sparse sprays reaching into the bright gap between office and birch.
    pale=('284451','6e996c','3c6465','173c38','1b2a30')
    shoots(p,R,259,159,15,47,pale,29,.14)
    shoots(p,R,158,134,22,51,colors,27,-.34)
    clump(p,R,pale,255,161,23,12,64,2.18,.91,slant=5.4)
    # The distant trunk under the older white one.
    p.rectangle('284657',135,332,211,378)
    p.rectangle('17311f',142,369,214,390)
    x,y=p.coords()
    n=p.noise(3.4,708)*.62+p.noise(7.4,712)*.35
    edge=fade(x,159,108)+fade(y,170,112)*.42+fade(x,217,246)*.51
    a=1.-fade(n+edge*.74,1.68,2.21)
    p.im=np.uint8(p.im*a[:,:,None])
    return p.texture(1.52,.86,.138,155,.64)

@lru_cache(1)
def old_right_crown():
    p=Plate(120);R=rng(717)
    p.polygon('0b1721',529,204,534,158,589,117,625,95,761,69,813,188,818,372,525,376)
    p.polygon('0c1a18',504,254,522,197,555,149,579,167,586,265,553,363,521,368)
    p.polygon('0c181f',568,126,578,83,616,81,678,133,662,183)
    shoots(p,R,612,126,38,67,('0b2132','061925','0a1722'),87,-.24)
    shoots(p,R,594,130,39,48,('061521','102435','081914','15351f'),172,-.15)
    shoots(p,R,546,194,24,51,('051321','163d28','091b27','0d211f'),126,-.29)
    shoots(p,R,516,237,12,38,('142638','244531','0f302a'),61,-.25)
    for j in range(83):
        a=R.normal(516,5);b=R.uniform(69,133)
        d=R.uniform(.84,3.4)
        p.rectangle('0c2830',a-d,b-d,a+d,b+d)
    for j in range(1450):
        x=R.uniform(504,797);y=R.uniform(51,376)
        if y<110 and x<632:continue
        if y<70 and x<710:continue
        if x<543 and y<155:continue
        if x<534 and y<185:continue
        if x<518 and not 204<y<284:continue
        strength=.68*math.exp(-((x-524)/24)**2-((y-208)/69)**2)
        strength+=.31*math.exp(-((x-531)/36)**2-((y-304)/60)**2)
        warm=np.float32([63,118,39])*strength*R.uniform(.11,1.26)
        c=vec('10212a')*R.uniform(.29,.85)+warm
        d=R.uniform(1.2,6.2)
        mosaic(p,R,c,x,y,d,R.uniform(-.84,-.26))
    # Broken, slanted rows of near leaves.
    for j in range(-7,9):
        for k in range(-7,8):
            x=624+j*22+k*10+R.uniform(-6,5)
            y=245+k*19-j*11+R.uniform(-5,5)
            if y>365 or (x<546 and y<220) or (x<561 and y>269):continue
            if ((x-624)/84)**2+((y-259)/149)**2>1.2:continue
            d=R.uniform(10,17)
            c=vec('0c241a')*R.uniform(.4,1.48)+np.float32([2,5,9])
            mosaic(p,R,c,x,y,d,R.uniform(-.77,-.28))
            for h in range(5):
                mosaic(p,R,c*R.uniform(.49,1.56),x+R.normal(0,4),y+R.normal(0,4),R.uniform(1,4),-.55)
    x,y=p.coords()
    n=p.noise(3.7,194)*.54+p.noise(8.,297)*.32
    edge=fade(x,615,504)*1.04+fade(y,178,75)*.42
    cut=rolloff(x,y,542,308,13,43)*.85
    a=1.-fade(n+edge+cut,1.81,2.14)
    p.im=np.uint8(p.im*a[:,:,None])
    return p.texture(1.72,1.06,.12,923,.69)

def bark_mark(p,R,x,y,w,turn):
    c=vec('081733')*R.uniform(.65,1.34)
    if turn<0:
        p.polygon(c,x-w*.47,y+1,x-w*.12,y-2.6,x+w*.26,y-2,
                  x+w*.51,y+3,x+w*.07,y+.73,x-w*.4,y+3.)
    else:
        p.polygon(c,x-w*.5,y-2.6,x-w*.17,y-1.9,x+w*.53,y+.7,
                  x+w*.31,y+2.9,x-w*.35,y+1.6)
    p.line(c*.86,1.2,x-w*.34,y,x+w*.26,y-.68)

@lru_cache(2)
def birch_memory(right):
    """Facets of the two old trunks. Light from the new shot breaks through."""
    p=Plate(94);R=rng(839+right)
    x,y=p.coords()
    n=p.noise(3,513)*.27+p.noise(11,515)*.54+p.noise(23,516)*.21
    if not right:
        # West trunk. Its right-facing surface catches almost white light.
        c=swatch(y,101,'20356c',143,'3a5194',288,'5781b5',386,'618fba',444,'43639a',508,'32497e')
        c=c+n[:,:,None]*9.7+np.float32([1,6,11])*rolloff(x,y,188,320,28,179)[:,:,None]
        mask=fade(x,149,150)*fade(x,231,230)*fade(y,114,116)*fade(y,508,505)
        p.paint(c,mask)
        p.rectangle('30457a',148,116,153,365)
        p.rectangle('43679d',215,118,231,238)
        p.rectangle('6584ba',215,225,232,497)
        for j in range(14):
            base=131+j*28.66
            if j%2:
                bark_mark(p,R,211,base,R.uniform(12,19),-1)
                bark_mark(p,R,150,base-2,R.uniform(6,12),1)
            else:
                bark_mark(p,R,180,base,R.uniform(15,21),1)
                bark_mark(p,R,216,base+4,R.uniform(13,21),-1)
        p.polygon('dce5e4',221,218,231,237,232,503,219,504,217,284)
        p.polygon('e4edd9',225,255,232,271,230,456,219,468,221,333)
        p.rectangle('a2b6ce',221,234,227,258)
        p.rectangle('adbcc6',220,483,231,510)
        for j in range(5):
            a=225+R.uniform(-3,3)
            b=272+55*j
            p.rectangle('3f4d51',a,b-2,a+4,b+1)
        p.rectangle('496da2',151,466,211,472)
        p.polygon('273c5b',153,497,174,500,202,497,210,505,159,507)
        xwall=fade(x,215,221)
    else:
        c=swatch(y,342,'2c4374',382,'425885',409,'5779a5',443,'576e9b',491,'486092',527,'365781')
        c=c+n[:,:,None]*10.3
        a=fade(x,553,554)*fade(x,660,658)*fade(y,374,376)*fade(y,517,513)
        p.paint(c,a)
        for j in range(9):
            bark_mark(p,R,561+23*j,R.uniform(379,393),R.uniform(6,14),1)
        p.polygon('253756',554,494,559,502,582,507,590,514,559,513)
        p.polygon('23344f',605,513,613,505,633,505,648,498,656,498,657,514)
        p.rectangle('243353',551,420,564,445)
        xwall=0.
    # The old horizontal white strip remains partly transparent across
    # the trunks. Its edges and the flecks of reflected blue stay separate.
    ragged=fade(n+p.noise(4,293)*.51,-.17,.4)
    passage=fade(y,381,389)*fade(y,444,438)
    alpha=1-passage*(.32+.63*ragged)*(1-xwall)
    alpha*=1.-.26*fade(y,464,481)*fade(y,503,478)
    if right:
        alpha=1.-passage*(.34+.59*ragged)
        alpha=alpha*(1.-.42*fade(x,578,626)*fade(y,393,408)*fade(y,451,436))
    p.im=np.uint8(p.im*alpha[:,:,None])
    return p.texture(1.71,.83,.039,185+right,.77)

@lru_cache(1)
def old_hedge():
    p=Plate(112);R=rng(821)
    # A second stripe of stone passes across the old lawn.
    p.polygon('314862',-84,444,239,444,291,456,73,463,-84,475)
    p.rectangle('293953',237,440,824,459)
    p.rectangle('12322a',-84,457,776,504)
    p.polygon('203a31',-64,458,152,452,153,496,80,501,-49,507)
    p.polygon('729546',0,456,132,456,128,464,4,471)
    p.polygon('9aab56',40,455,102,455,115,460,43,459)
    p.polygon('36565b',436,438,487,439,483,490,445,495)
    p.polygon('79a658',453,438,500,437,492,488,463,488)
    p.polygon('9cad5e',410,441,454,442,448,487,424,495)
    p.polygon('42587a',491,437,741,437,811,461,632,468,556,486,496,479)
    p.rectangle('34547b',627,444,799,472)
    p.polygon('b7c5cc',-64,469,137,468,145,482,-85,482)
    p.polygon('bcc6d3',80,470,180,469,163,482,80,483)
    p.polygon('c1cbd7',382,464,533,464,579,478,384,478)
    p.polygon('7f99b7',520,463,555,463,590,477,564,477)
    p.polygon('718f43',96,497,162,481,173,485,138,499,74,505)
    p.polygon('213731',611,468,786,451,827,534,689,515,644,504)
    for a,b,span in [(62,451,36),(465,472,25),(703,441,24)]:
        shoots(p,R,a,b,span,16,('233f2d','40513c','425e3c','556c45'),26,.01)
    # Low bench and barrier in front of the old stone block.
    for a,b in [(13,392),(52,387),(74,384)]:
        p.polygon('88553c',a,b+13,a+7,b-14,a+13,b-13,a+5,b+15)
        p.polygon('bf8361',a,b+11,a+4,b+12,a+8,b-11,a+5,b-12)
    p.line('ad724b',5.4,2,399,73,389)
    p.line('88604e',4.3,4,409,69,399)
    return p.texture(1.6,.55,.053,429,.72)

def old_canopy(b,t,s):
    u=t-2357.
    west=camera(1+.018*u,-3.34*u,-1.68*u,0,(190,207),.00042*u)
    east=camera(1+.014*u,4.45*u,-1.31*u,0,(620,243),-.00092*u)
    b=under(b,old_left_crown().view(west,s))
    b=under(b,old_right_crown().view(east,s))
    x,y=np.ogrid[1:720:2,1:720:2][::-1]
    # The cloud behind the cut-out of the west tree glows blue.
    glass=rolloff(x,y,263-3.65*u,209-2.1*u,38,42)*.56
    b=over(b,grade(b,(.55,.51,.54),(49,76,85)),size(mask8(glass),720*s))
    m=camera(1+.017*u,-3.16*u,-1.44*u,0,(192,327),.00054*u)
    q=camera(1+.032*u,5.1*u,.72*u,0,(605,411),.00038*u,.995-.026*u)
    b=under(b,birch_memory(False).view(m,s))
    b=under(b,birch_memory(True).view(q,s))
    rail=camera(1+.007*u,-u*1.24,.09*u,0,(342,419),.00048*u)
    # Only the light cap crosses the lower part of the right trunk.
    strip=old_hedge().view(rail,s)
    stripe=fade(x,472,518)*fade(x,595,548)*fade(y,462,464)*fade(y,481,478)
    b=under(b,strip,size(mask8(stripe),720*s))
    # Thin vertical window of light on the eastern face of the birch.
    inner=224-2.56*u
    white=rolloff(x,y,inner,354,6.6,147)*.97+rolloff(x,y,inner-1,449,6.3,38)*.27
    yellow=rolloff(x,y,inner+28,274-2*u,21,61)*.58
    turquoise=rolloff(x,y,180-3.34*u,379,45,66)*.36
    rim=rolloff(x,y,527+3.5*u,210,28,68)
    b=cv.add(b,tint(size(mask8(white),720*s),(126,119,86)))
    b=cv.add(b,tint(size(mask8(yellow),720*s),(69,111,34)))
    b=cv.add(b,tint(size(mask8(turquoise),720*s),(45,75,81)))
    b=cv.add(b,tint(size(mask8(rim),720*s),(12,26,5)))
    return b

@lru_cache(2)
def tiles(old):
    """Perspective slab layout and the fine raised lip along each joint."""
    p=Plate((295,248),'939497');R=rng(73+old);x,y=p.coords()
    q=p.noise(13,406)*3.16+p.noise(3,407)*2.83+p.noise(42,408)*3.76
    base=swatch(y,492,'6e7079',553,'b5b6b8',644,'b4b5b7',740,'96979d',909,'8b9094')
    p.paint(base+q[:,:,None])
    # A projected grid. The joints lie on one plane throughout the push.
    rows=([471,479,490,502,516,533,551,572,597,628,667,715,778,858,967] if old else
          [464,471,480,489,500,511,524,539,556,576,599,626,660,702,755,824,913])
    for j,(top,bot) in enumerate(zip(rows,rows[1:])):
        rw=bot-top
        xa=360+(top-366)*(.188 if j%2 else -.053)
        dx=(top-366)*.404
        for i in range(-14,15):
            x0=xa+dx*i; x1=x0+dx
            y0=top;y1=bot
            a=358+(x0-358)*(bot-366)/(top-366)
            b=358+(x1-358)*(bot-366)/(top-366)
            if b<-266 or a>992:continue
            lum=R.uniform(.87,1.07)
            c=vec('abacb1')*lum
            p.polygon(c,x0,y0,x1,y0,b,y1,a,y1)
            dark=c*(R.uniform(.55,.81) if old else R.uniform(.37,.61))
            thickness=max(.7,rw*(.047 if old else .072))
            p.line(dark,thickness,x0,y0,a,y1,b,y1)
            p.line(c*(1.10 if old else 1.21),thickness,x0+2.1,y0+1,a+2.5,y1-2.3,b-1,y1-2.3)
            if R.random()<.53:
                # Narrow shadow under a chipped corner.
                l=R.uniform(.24,.85);px=x0*(1-l)+a*l;py=y0*(1-l)+y1*l
                p.line(c*R.uniform(.49,.64),thickness*.82,px,py,px+1,py-2,px+4,py+3)
    # Per-block variation stays in world space.
    p.im=p.im.astype('f')+q[:,:,None]
    p.im=np.uint8(np.clip(p.im,0,255))
    return p.texture(1.76,.79,.023,216,.71)

def old_floor(t,s,b):
    u=t-2357.
    p=camera(1.,0.,0.,u*.000129,(358,374),u*.00152)
    x,y=np.ogrid[1:720:2,1:720:2][::-1]
    field=tiles(True).view(p,s)
    base=rolloff(x,y,42,707,249,190)*.44+rolloff(x,y,730,670,169,190)*.71
    edge=fade(x,84,0)*fade(y,627,492)*.46+fade(x,614,712)*fade(y,586,521)*.68
    field=over(field,grade(field,(.46,.51,.64),(18,19,21)),size(mask8(base+edge),720*s))
    # The beam advances into the plaza as the old shadow is carried forward.
    # At the left edge the sun lights the previous lawn, then blue light
    # reflected by the glass crosses the feet.
    axis=x+1.52*(y-504)
    a=fade(axis,143-4*u,198-3.8*u)*fade(axis,377+6*u,244+2*u)
    a*=fade(y,668+6*u,561)
    green=grade(field,(.30,.30,.36),(89,154,56))
    field=over(field,green,size(mask8(a*.88),720*s))
    aqua=rolloff(x+.74*(y-608),y,207-5.5*u,586+7.45*u,76+5*u,62+6*u)
    teal=rolloff(x+.8*(y-552),y,335+3*u,534+5.25*u,50+7*u,54+2*u)
    field=over(field,grade(field,(.41,.51,.54),(6,46,92)),size(mask8(aqua),720*s))
    field=over(field,grade(field,(.26,.49,.48),(6,83,40)),size(mask8(teal*.93),720*s))
    gleam=rolloff(x,y,68-8*u,611+3*u,118,75)*.72
    field=cv.add(field,tint(size(mask8(gleam),720*s),(5,29,21)))
    field=cv.add(field,tint(size(mask8(rolloff(x,y,328,615,260,190)),720*s),(6,7,8)))
    # The near and far edges of the stone island cast different shadows.
    shadow=fade(y,542+u*1.1,508)*fade(x+2.1*(y-517),241,155)*.42
    shadow+=fade(y,519+(x-635)*.57,508+(x-635)*.57)*fade(x,562+u*3,655+u*3)*.75
    field=over(field,grade(field,(.23,.28,.35),(1,3,9)),size(mask8(shadow),720*s))
    road=fade(y,492,507)+x*0
    return over(b,field,size(mask8(road),720*s))

def canopy_face(p,R,corners,cols,rows,light,density=.7,scatter=.12,dim=.75):
    """A lattice of leaf clusters on one projected side of a block of foliage."""
    a,b,c,d=np.float32(corners)
    da=(b-a)/cols
    db=(d-a)/rows
    for col in range(cols):
        for row in range(rows):
            if R.random()>density:continue
            u=(col+.5+R.normal(0,scatter))/cols
            v=(row+.5+R.normal(0,scatter))/rows
            pos=(1-u)*(1-v)*a+u*(1-v)*b+u*v*c+(1-u)*v*d
            e=da*R.uniform(.33,.76)
            f=db*R.uniform(.36,.72)
            tone=light(pos[0],pos[1])*R.uniform(dim,1.21)
            p.polygon(tone,*(pos-e+f),*(pos-e-f),*(pos+e-f),*(pos+e+f))
            if R.random()<.66:
                p.polygon(tone*1.33,*(pos-e-f),*(pos+.5*e-f),
                          *(pos+.7*e-.45*f),*(pos-.5*e-.2*f))
            if R.random()<.41:
                p.polygon(tone*.52,*(pos+e+f),*(pos+e-f),*(pos+.52*e),*(pos-.25*e+.82*f))

def chip_light(x,y,cx,cy,w,h):
    return math.exp(-((x-cx)/w)**2-((y-cy)/h)**2)

@lru_cache(2)
def road_crown(right):
    """Two interlocking tiers with holes between the sprays and the lower veil."""
    p=Plate(145)
    R=rng(789+right)
    def outer(x,y):
        if right:
            a=chip_light(x,y,536,187,65,73)+chip_light(x,y,535,327,31,102)*.57
            return np.float32([6.,17.,17.])+np.float32([18,47,27])*a
        a=chip_light(x,y,298,263,52,138)*.86+chip_light(x,y,98,308,49,164)*.81
        return np.float32([7,20,16])+np.float32([13,60,26])*a
    def inner(x,y):
        return outer(x,y)*.52+np.float32([1.6,3.7,4.4])*(1. if right else .74)
    def tips(x,y):
        return outer(x,y)*.48+np.float32([3,9,17])
    def fringe(x,y):
        return outer(x,y)*.37+np.float32([19,44,29])+np.float32([8,15,3])*smooth(y,392,437)
    needles=('03121d','071e25','0b242d','173a41','0c2432','16282c','092325')
    if not right:
        # An asymmetric silhouette. The highest spray leans away from the sun.
        p.polygon('071510',127,195,140,145,181,99,208,71,229,86,233,139,
                  262,155,276,212,271,249,251,274,248,374,156,376,151,269,122,250)
        p.polygon('040e0e',114,173,187,133,240,143,272,177,270,247,233,288,142,272,114,238)
        canopy_face(p,R,[(142,87),(230,54),(231,139),(132,175)],16,14,tips,.72)
        canopy_face(p,R,[(140,122),(218,94),(223,184),(139,212)],14,18,inner,.69)
        canopy_face(p,R,[(199,138),(240,104),(288,132),(247,179)],10,13,tips,.66)
        shoots(p,R,202,104,46,67,needles,154,-.29)
        shoots(p,R,159,115,17,42,needles,53,-.32)
        shoots(p,R,243,174,39,66,needles,183,-.05)
        shoots(p,R,101,197,25,51,needles,99,-.32)
        canopy_face(p,R,[(64,171),(137,143),(160,197),(69,237)],14,13,outer,.59)
        canopy_face(p,R,[(99,228),(162,231),(163,370),(99,370)],13,22,outer,.74)
        canopy_face(p,R,[(238,235),(299,224),(301,369),(245,370)],12,23,outer,.63)
        canopy_face(p,R,[(159,254),(247,250),(243,383),(158,381)],17,24,inner,.91)
        canopy_face(p,R,[(138,133),(204,122),(218,260),(126,263)],16,20,inner,.85)
        canopy_face(p,R,[(190,155),(266,133),(272,238),(191,266)],15,19,inner,.78)
        canopy_face(p,R,[(268,130),(293,146),(301,241),(266,247)],6,20,outer,.72)
        canopy_face(p,R,[(160,372),(241,369),(239,438),(163,438)],14,12,fringe,.61)
        # Near facets are larger. The dark body of the tree has a few
        # unlit voids but is much denser than its side leaves.
        for row in range(-6,6):
            for col in range(-5,6):
                xx=198+col*20-row*11+R.normal(0,3)
                yy=229+row*21+col*10+R.normal(0,3)
                if ((xx-195)/96)**2+((yy-229)/110)**2>1.01:continue
                color=inner(xx,yy)*R.uniform(.48,1.64)
                mosaic(p,R,color,xx,yy,R.uniform(9,19),.56)
                for _ in range(5):
                    mosaic(p,R,color*R.uniform(.32,1.26),xx+R.normal(0,4),yy+R.normal(0,4),R.uniform(2,6),.57)
    else:
        p.polygon('041012',550,221,562,146,596,86,666,49,728,81,
                  770,166,786,366,598,381,566,369,566,252,534,251)
        p.polygon('020d0b',582,212,672,98,722,132,774,272,714,378,593,365)
        canopy_face(p,R,[(554,112),(632,34),(707,55),(607,160)],19,13,tips,.68)
        canopy_face(p,R,[(581,128),(662,48),(726,63),(638,149)],21,14,tips,.63)
        canopy_face(p,R,[(528,154),(584,86),(600,171),(544,240)],15,23,outer,.73)
        canopy_face(p,R,[(516,199),(552,167),(560,246),(518,261)],8,14,outer,.61)
        canopy_face(p,R,[(503,211),(539,192),(541,251),(506,260)],7,12,outer,.76)
        canopy_face(p,R,[(520,247),(574,241),(573,369),(520,367)],11,22,outer,.64)
        canopy_face(p,R,[(557,263),(583,238),(587,369),(559,368)],7,22,inner,.72)
        canopy_face(p,R,[(581,193),(742,155),(729,379),(580,371)],26,35,inner,.86)
        canopy_face(p,R,[(574,369),(672,364),(669,430),(577,429)],17,12,fringe,.63)
        shoots(p,R,565,145,26,62,needles,95,-.28)
        shoots(p,R,619,120,41,65,needles,131,-.23)
        shoots(p,R,535,210,19,41,needles,68,-.25)
        for row in range(-8,10):
            for col in range(-6,6):
                xx=584+col*14.8+row*6.6+R.normal(0,3.8)
                yy=201+row*14-col*8+R.normal(0,3.1)
                if ((xx-607)/95)**2+((yy-201)/136)**2>1.08:continue
                color=inner(xx,yy)*R.uniform(.62,1.35)
                if yy<258-(xx-530)*.64 and xx<628:
                    level=chip_light(xx,yy,556,177,55,81)
                    color+=np.float32([28,64,20])*level*R.uniform(.15,1.35)
                mosaic(p,R,color,xx,yy,R.uniform(7,13),R.uniform(-1.04,-.29))
                for _ in range(4):
                    mosaic(p,R,color*R.uniform(.18,1.68),xx+R.normal(0,4),yy+R.normal(0,5),R.uniform(1,5),R.uniform(-1.1,-.23))
    if not right:
        # Front sprays of long dark leaves crossing the two upper blocks.
        shoots(p,R,240,164,36,64,needles,129,-.04)
        shoots(p,R,102,182,27,51,needles,76,-.29)
        shoots(p,R,175,92,22,45,needles,62,-.29)
    else:
        shoots(p,R,549,190,24,38,needles,73,-.26)
        for j in range(144):
            xx=R.uniform(537,604);yy=R.uniform(93,246)
            if yy>236-(xx-536)*.59:continue
            d=R.uniform(1.1,4.9)
            c=vec('54944d')*R.uniform(.24,.73)
            p.oval(c,xx,yy,d,d*.53,-48)
    # The light passes between groups of near leaves. Only the shadow planes
    # have an opaque center, the hanging sprays are genuinely perforated.
    x,y=p.coords()
    n=p.noise(3,882+right)*.53+p.noise(6.4,901+right)*.62+p.noise(15,978+right)*.28
    if right:
        edge=fade(x,626,518)*.45+fade(y,247,110)*.34
        edge+=rolloff(x,y,571,303,21,71)*1.02+fade(y,334,403)*.91
        edge+=rolloff(x,y,552,126,25,106)*.58
    else:
        edge=fade(abs(x-204),32,116)*.52+fade(y,199,73)*.49+fade(y,302,396)*.77
        edge+=rolloff(x,y,110,236,28,109)*.49+rolloff(x,y,268,337,22,76)*.75
        edge+=rolloff(x,y,199,424,69,54)*.39
        edge+=rolloff(x,y,103,166,58,139)*.25+rolloff(x,y,190,220,49,83)*.06
        # Distinct outward spray tips along the upper left of the crown.
        shoots(p,R,169,94,36,51,needles,37,-.47)
        body=1.-.34*rolloff(x,y,203,207,108,121)
        p.im[:,:,:3]=np.uint8(p.im[:,:,:3]*body[:,:,None])
    cut=fade(n+edge,1.82,2.22)
    p.im=np.uint8(p.im*(1.-cut[:,:,None]))
    return p.texture(1.38,.91,.114,294+right,.54)

@lru_cache(1)
def stumps():
    p=Plate(191)
    for cx in (204,625):
        p.rectangle('09131e',cx-9,383,cx+10,555)
        p.rectangle('13202b',cx-8,388,cx-3,556)
        p.rectangle('0b1217',cx-3,395,cx+10,552)
        p.rectangle('1c2625',cx+8,392,cx+10,550)
    return p.texture(1.42,.47,.045,540,.67)

def street_trees(b,t,s):
    u=t-2364
    # Trunk and crown have independent parallax. The two far faces of
    # each tree have smaller magnifications than the front clusters.
    k=1/(1.-u*.016)
    z=1/(1.-u*.01529)
    x0,y0,r=kf(t,[[2364,0.,0.,0.],[2368,1.,-.2,.012],[2373,.9,-2.,.032],
                 [2377,-1.,-2.3,.045],[2381,-4.,-4.8,.051],[2386,-8.8,-7.2,.054]])
    P=camera(z,x0,y0,0,(357,384),r)
    trunks=stumps().view(P,s)
    ty=line(t,2364,483,2369,482,2373,484,2377,490,2383,502,2388,513)
    slant=line(t,2364,.002,2369,.009,2374,.026,2377,.041,2382,.046,2388,.042)
    trunks[round(ty*s):,:360*s]=0
    trunks[round((ty+512*slant)*s):,360*s:]=0
    b=under(b,trunks)
    west=camera(k,x0,y0,0,(360,377),r)
    east=camera(k,x0-1,y0-.25*u,0,(360,391),r*.73)
    b=under(b,road_crown(False).view(west,s))
    b=under(b,road_crown(True).view(east,s))
    x,y=np.ogrid[1:720:2,1:720:2][::-1]
    # Sky at the side of the wall, seen through the gaps in the greenery.
    opening=rolloff(x,y,29,180,65,240)*.71
    backing=rolloff(x,y,534+1.68*u,310,32,74)*.68
    b=cv.add(b,tint(size(mask8(backing),720*s),(6,29,12)))
    if t<2377:
        b=cv.add(b,tint(size(mask8(opening),720*s),(9,16,17)))
        washed=rolloff(x,y,567+2.03*u,163-2*u,42,85)*line(t,2364,.58,2370,.21,2376,.13)
        b=over(b,grade(b,(.56,.56,.67),(0,0,1)),size(mask8(washed),720*s))
    else:
        # Directional light through the lower sprays. Bright holes stay white.
        hot=grade(b,(1.34,1.34,1.31),(5,6,4))
        b=over(b,hot,size(mask8(opening),720*s))
        glint=rolloff(x,y,574,102,54,114)*.47
        b=cv.add(b,tint(size(mask8(glint),720*s),(27,10,35)))
        tip=rolloff(x,y,553+.81*u,247,27,136)*.58
        b=cv.add(b,tint(size(mask8(tip),720*s),(7,24,8)))
        westedge=rolloff(x,y,39,296,42,111)*.50+rolloff(x,y,234,323,39,77)*.42
        b=over(b,grade(b,(1.14,1.17,1.24),(4,4,8)),size(mask8(westedge),720*s))
    return b

def street_floor(t,s,b):
    """A moving tile grid seen through separate sunlit and shaded regions."""
    # The camera advances more quickly here than the far planter.
    u=t-2370.
    slope=line(t,2364,-.000794,2366,-.000531,2370,0.,2373,.000406,2376,.000792,
               2379,.00116,2384,.0017,2388,.0023)
    field=tiles(False).view(camera(1,0.,0.,slope,(357,365),u*.0031),s)
    x,y=np.ogrid[1:720:2,1:720:2][::-1]
    # A shadow cast across the courtyard by the building to the left.
    cast_edge=line(t,2364,313,2366,337,2369,358,2372,374,2376,401,2377,426,2384,449,2388,477)
    axis=x-(y-610)*.53
    shadow=fade(axis,cast_edge+12,cast_edge-8)
    base=grade(field,(.97,.97,.96),(12,14,14))
    dark=grade(field,(.58,.70,.82),(-48,-47,-28))
    base=over(base,grade(base,.77,(8,7,7)),size(mask8(rolloff(x,y,716,713,131,125)),720*s))
    if 2372<t<2377:
        base=grade(base,1.093)
    if t>=2377:
        dark=grade(field,(.50,.64,.81),(-40,-41,-43))
    level=rolloff(x,y,151,723,225,121)*.89+rolloff(x,y,318,685,151,146)*.45
    dark=cv.add(dark,tint(size(mask8(level),720*s),(8,14,22)))
    # Glass reflection in the first few frames after the birches disappear.
    streak=rolloff(x-.24*(y-628),y,59,689,99,78)*ramp(t,2367.5,2363.5)
    dark=cv.add(dark,tint(size(mask8(streak),720*s),(75,70,49)))
    west=fade(x+(y-556)*.82,line(t,2364,88,2369,43,2371,4,2375,-80),-8)
    if t<2370:dark=over(dark,base,size(mask8(west*.65),720*s))
    field=over(base,dark,size(mask8(shadow),720*s))
    lowedge=line(t,2364,544,2369,556,2373,575,2377,593,2380,610,2383,630,2388,661)
    contact=fade(y-.019*(x-163),lowedge+18,lowedge-4)
    field=over(field,grade(field,(.59,.64,.77)),size(mask8(contact),720*s))
    if t<2377:
        contact=rolloff(x,y,172,lowedge+7,311,16)
        field=over(field,grade(field,.74),size(mask8(contact),720*s))
    else:
        # Sunlight sliding across the front edge and through the two bodies.
        gleam=rolloff(x-.44*(y-634),y,349+1.8*u,653,42,81)
        field=cv.add(field,tint(size(mask8(gleam),720*s),(33,29,17)))
    return over(b,field,size(mask8(fade(y,505,535)+x*0),720*s))
