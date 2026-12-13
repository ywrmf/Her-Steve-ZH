"""Brushwork for the sunset canvas. Coordinates are in 720 x 720 painting space.

The whole scene is redrawn by hand in separate planes. Painting functions are
side-effect free and take no external files other than the bundled flower atlas.
"""
from .meadow_brush import *
from . import meadow_detail as detail
from . import meadow_poppy as cups

def sky(s=2):
    """Layered sunset without flowers, lettering or a figure."""
    w,h=720,248
    a=gradient([(y,*hue(col)) for y,col in [
        (0,'14354a'),(60,'085261'),(109,'0b696b'),(158,'476860'),
        (183,'685850'),(209,'855041'),(221,'cf7529'),
        (230,'3c6070'),(248,'b96220')]],s,(w,h))
    # Backlight in the central green sky
    for x,y,rx,ry,c,o in [
        (336,161,168,69,'568f68',.47),(348,191,113,65,'a38a43',.7),
        (245,106,80,58,'657552',.62),(300,104,70,74,'146a69',.72),
        (67,129,123,115,'144757',.84),(603,88,144,94,'164858',.69),
        (104,181,110,70,'2b5859',.8),(650,191,100,71,'234558',.9),
        (572,196,145,35,'70544c',.58),(323,210,156,16,'cc6926',.9),
        (339,220,160,7,'e37317',.48)]:
        glow(a,s,x,y,rx,ry,c,o)
    detail.cool_sky(a,s)
    # Fragmentary sky marks
    g=rng(4002)
    for _ in range(250):
        x=g.uniform(8,715);y=g.uniform(50,205);r=g.uniform(1.7,8.)
        if 132<x<555 and y<165 and g.random()<.7:continue
        glow(a,s,x,y,r,r*g.uniform(.4,1.1),g.choice(['d86823','aa3926','4b6351','7b5d4d','a78538','836648']),g.uniform(.07,.24))
    def cloud(x,y,rx,ry,co,light=None,amount=.78):
        glow(a,s,x,y,rx,ry,co,1,.39)
        if light is None:return
        glow(a,s,x-rx*.29,y-ry*.21,rx*.77,ry*.84,light,amount,.92)
        # Cloud puffs have a distinct stroke on the warm left edge.
        for j in range(int((rx+ry)*.34)):
            ang=g.uniform(-2.55,1.12)
            power=g.uniform(.07,.97)
            xx=x-rx*power*math.cos(ang)
            yy=y+ry*power*math.sin(ang)
            r=g.uniform(.11,.34)
            c=mix(hue(co),hue(light),g.uniform(.25,1)) if j%6>0 else grade(light,g.uniform(5,23))
            glow(a,s,xx,yy,max(1,rx*r),max(1,ry*r*g.uniform(.4,1.)),c,g.uniform(.19,.45))
    for args in [
        (117,190,62,17,'76544a','a1532e'),(95,182,24,10,'8c4c38','b05c3c'),
        (73,195,29,14,'614b46','775849'),(138,175,25,13,'87554a','945146'),
        (174,166,28,28,'a85931','d45714'),(155,136,18,17,'ba5725','e8791f'),
        (178,162,23,18,'c6510e','ed7409'),(204,181,32,21,'a65132','b45a27'),
        (228,157,39,30,'ce5b0c','ef7c0b'),(300,135,38,23,'536e60','797344',.4),
        (276,100,31,22,'316c5c','567357',.6),(278,143,28,29,'b76022','dd6a17'),
        (290,131,22,19,'ac5d2e','dc7118'),(255,143,25,22,'dd5c0b','ee7106'),
        (238,101,33,29,'d45c0d','ed7a0e'),(225,94,24,23,'ed750a','fc9b1c'),
        (199,106,20,19,'ed8007','ffa825'),(193,123,15,17,'e97008','ff9d0f'),
        (219,127,27,27,'ef7c08','ffa013'),(238,144,28,22,'e87006','fc9414'),
        (218,157,26,25,'e97207','fe930d'),(228,174,15,18,'d7600c','f07305'),
        (283,187,15,19,'d4610a','fa8205'),(302,183,21,17,'d4680e','f79b18'),
        (324,198,19,14,'d9690f','f4820e'),(357,187,18,17,'dc720a','fb9817'),
        (384,189,20,13,'ce5c0c','f07c09'),
        (241,199,39,11,'815949','965a40'),(247,183,14,17,'795452','925b49'),
        (260,198,18,10,'7f574d','775458'),(290,202,14,8,'855642','765251'),
        # eastern cloud
        (596,183,15,21,'884437','b25932'),(573,164,20,15,'50584f','a75c2c',.46),
        (554,187,15,18,'8c4739','ad4623'),(565,181,13,20,'48594d','635a4a'),
        (495,153,45,46,'4b5059','814431'),(519,130,24,22,'5f4d53','924435'),
        (520,179,21,16,'454950','645047'),(486,117,29,29,'854135','a4422a'),
        (487,103,20,17,'6a4a45','85403b'),(465,115,23,22,'b8411b','e75908'),
        (454,113,14,16,'d04a0c','ef650c'),(474,133,20,21,'b13716','ec5102'),
        (498,137,11,14,'983c23','d44015'),(458,151,22,19,'c8430e','f4600b'),
        (491,189,12,12,'913b2a','c84c15'),(413,153,30,25,'da6910','fe940a'),
        (399,163,18,17,'df690d','f69717'),(413,178,19,16,'d4540f','f57808'),
        (438,170,19,18,'b14f20','dc5614'),(418,196,18,11,'b85723','d05619'),
        (464,180,27,20,'6f5352','825143'),(445,183,11,15,'8f4633','895044'),
        (465,200,23,10,'614e4c','8b4638'),(395,203,19,8,'935037','9b5b2b'),
    ]:cloud(*args)
    # Pencil marks across the horizon, and the line of distant hills
    for i in range(430):
        x=g.uniform(0,720)
        y=g.uniform(202,246)-.00012*(x-330)**2
        if y<200 and g.random()<.86:continue
        r=g.uniform(1,27)
        col=grade(a[int(y*s),int(x*s)],g.normal(1,6),g.normal(0,[19,9,10]))
        daub(a,s,x,y,r,g.uniform(.25,1.3),g.uniform(-2,2)-.015*(x-330),col)
    for y,c,r in [(222,'c87334',2),(225,'d58531',1.4),(230,'51666b',2),(233,'687360',1)]:
        p=[(x,y+math.sin(x/47.)*1.3-.00016*(x-345)**2) for x in range(118,505,7)]
        path(a,p,hue(c),r,s)
    for p,c in [
        ('M432 228 Q440 209 457 222 Q464 212 478 218 Q498 196 513 218 L528 212 L537 201 L558 216 L574 206 L591 218 L611 211 L628 200 L644 211 L659 194 L673 214 L702 212 L720 199 V226 Z','2b4945'),
        ('M548 214 L557 219 L569 211 L578 222 L576 226 L527 226 L536 204 Z','183e51'),
        ('M0 176 L21 201 L44 191 L53 205 L64 193 L98 215 L125 204 L148 214 L159 207 L177 218 L190 211 L215 224 L0 222 Z','314849')
    ]:inkpath(a,p,hue(c),s)
    for x in [445,462,487,503,525,544,570,610,641,654]:
        for j in range(16):
            y=g.uniform(206,228)
            if x<512 and y<216:continue
            daub(a,s,x+g.normal(0,5),y,g.uniform(.3,1.8),g.uniform(.4,2),g.uniform(-15,15),g.choice(['1c414d','3c5549','47544c','394a43']))
    detail.cloud_edges(a,s)
    a=filbert(a,s,8302,9900,w,h,.53)
    a=sfumato(a,s,1022,[(5.3,.82),(2,.41),(.85,.26)])
    # Keep the fine strips of light at the skyline crisp and long.
    b=a.copy()
    for x0,x1,y0,slope,c,r,o in [
        (148,292,212,.08,"a45632",1.5,.75),
        (213,380,220,.03,"dd7131",1.5,.70),
        (161,395,224,.012,"cf7928",2,.80),
        (258,459,223,-.023,"d66723",1.6,.55),
        (247,437,225,-.008,"dc8a2f",1.5,.73),
        (101,476,227,-.002,"5a6263",1.35,.83),
        (120,449,230,.004,"365d67",1.7,.88),
        (247,490,232,-.008,"375967",1.5,.77),
        (169,460,234,.001,"a46b35",1.7,.64),
        (202,431,238,.002,"d46921",1.8,.80),
        (44,614,244,-.007,"bb6020",3,.65)]:
        p=[(x,y0+slope*(x-324)-.0002*(x-330)**2+math.sin(x/48.)*.7+g.uniform(-.35,.35))
           for x in range(x0,x1,8)]
        path(b,p,hue(c),r,s)
    a=over(a,b,.72)
    return detail.sunset(a,s)

# Heads in the unfocused border of the distant field. (x,y,radius,pigment)
BACK_BLOOMS=[
    (28,319,16,'be530d'),(56,298,8,'9c2637'),(69,327,14,'a31936'),(72,344,13,'b71939'),
    (86,283,10,'8c243e'),(48,359,22,'c63106'),(23,373,14,'ba2405'),(22,404,12,'b32b0c'),
    (80,397,14,'ad2208'),(86,430,13,'b2240e'),(26,467,10,'a12c39'),(35,510,9,'a92213'),
    (20,531,13,'af210b'),(40,562,16,'ac220a'),(62,272,9,'75344d'),
    (132,353,10,'862343'),(104,312,10,'c05b15'),(150,418,12,'b2270e'),
    (238,306,10,'d24302'),(257,324,12,'c43009'),(260,344,13,'bf2b06'),
    (242,369,18,'bd5108'),(254,411,26,'ad1c07'),(215,387,14,'b23909'),
    (276,356,11,'b51b30'),(254,346,15,'b72609'),(278,422,19,'a9240e'),
    (270,445,17,'c24a0a'),(287,391,12,'b1240b'),(305,431,11,'bd370f'),
    (460,313,14,'c73a03'),(475,335,14,'b82904'),(490,356,12,'c84305'),
    (448,395,19,'b71708'),(472,406,17,'a41633'),(466,430,24,'b94a09'),
    (526,324,18,'b92703'),(515,397,18,'b61808'),(554,365,21,'bb2008'),
    (599,401,14,'bc3f05'),(657,371,13,'b83106'),(683,357,11,'a21736'),
    (654,426,25,'b5230a'),(689,422,12,'ae1330'),(708,491,14,'ad1e0d'),
    (661,465,9,'b32604'),(458,518,10,'c02a03'),(240,584,10,'ab2910'),
    (491,586,10,'b3290b'),(143,669,17,'a71c39'),(363,693,10,'b42b09')]

def stem(dst,s,g,x,y,end,k):
    """A flowing painted stem and stems of smaller buds."""
    t=np.linspace(0,1,15)[:,None]
    L=end-y
    lean=g.uniform(-.23,.18)*L
    arc=g.uniform(-.08,.08)*L
    p=np.hstack((x+t*lean+np.sin(t*3.14)*arc,y+t*L))
    path(dst,p,hue("163f36"),3.9*k,s)
    path(dst,p-1.2*k,hue("47502a"),1.9*k,s)
    path(dst,p,hue("737138"),.68*k,s)
    for j in range(4):
        X,Y=p[g.integers(4,len(p))]
        grass(dst,s,g,X,Y,k*g.uniform(10,37),k*g.uniform(10,35)*[-1,1][j%2],
              "1c403b",g.choice(["425322","395632","4c5828","2a4f38"]),"686832",k*g.uniform(.7,1.9))

def field(s=2):
    """Lowland, rows of orange flowers, swirls of foliage and fine stems."""
    g=rng(2352)
    colors=[(0,'36555c'),(230,'995b34'),(244,'965d3b'),(270,'99502a'),(286,'325655'),
            (312,'24534d'),(354,'204945'),(426,'164345'),(525,'153d46'),(603,'133947'),(720,'123946')]
    a=gradient([(y,*hue(c)) for y,c in colors],s)
    for x,y,rx,ry,c,d in [
        (36,347,167,155,'1c4053',1.),(661,303,112,144,'1a4251',1.),
        (102,235,108,98,'183a4e',.8),(600,273,113,96,'293e4c',.6),
        (477,266,127,28,'ba471a',.83),(267,259,96,17,'b3551e',.72),
        (346,281,76,15,'235f70',.54),(295,322,94,27,'0e5d62',.66),
        (315,487,56,164,'0c4754',.75),(201,597,66,115,'2a483a',.7),
        (412,496,108,128,'20443e',.53),(539,598,150,168,'344b30',.57),
        (675,584,87,165,'263b46',.76),(69,605,97,124,'113b49',.55)]:
        glow(a,s,x,y,rx,ry,c,d)
    # Horizontal brush marks reaching the vanishing line.
    for _ in range(960):
        x=g.uniform(0,720); y=g.uniform(230,304)-.00015*(x-340)**2
        r=g.uniform(1.1,16.3)
        main=g.choice(["b36730","be4914","564e44","a5602a","84462b","295362","395c61"])
        daub(a,s,x,y,r,g.uniform(.3,1.75),-.019*(x-350)+g.normal(0,2),main)
    # Dense, cool little shards of leaf in the lower half.
    for _ in range(5600):
        x=g.uniform(-10,730); y=g.uniform(290,740)
        k=min(1,(y-260)/175)
        c=g.choice(["17404a","165355","194c43","103341","19404d","454b27","425127","235444","1b494d","685a25"])
        daub(a,s,x,y,g.uniform(.36,2.7)*k,g.uniform(1.3,7.2)*k,g.uniform(-70,70),grade(c,g.uniform(-12,12)))
    for i in range(365):
        x=g.uniform(-40,760); y=g.uniform(335,745)
        k=min(1,(y-264)/225)*g.uniform(.3,1)
        grass(a,s,g,x,y,k*g.uniform(13,52),k*g.uniform(-36,36),
              g.choice(["113b3a","123746","163d35"]),"3e512b",g.choice(["555e29","76612a","4a692e"]),g.uniform(.5,2))
    # Receding curved rows of tiny blotches and flecked flower heads.
    for row,base in enumerate([253,259,267,276,284,296,308,319,332,345,361,373,391,416,441,465,487,523,578,630,692]):
        x=g.uniform(-27,-3)
        while x<735:
            width=min(15.,2.45+(base-243)*.078)
            r=width*g.uniform(.39,1.19)*(.84 if 285<base<359 else .95)
            y=base+g.uniform(-.67,.67)*width-.00009*(x-330)**2
            if base<380:
                c=g.choice(["bd2b07","ba2306","c93303","cf3301","d94704","c95312",
                            "dd5d06","b44807","d76d0e","a72728","0a5f77","135977"])
            else:
                c=g.choice(["a5370d","b31d17","9f1f12","175273","174a6a","0d4e64","4f502c","744523","8c481d"])
            if x<120 or x>585:
                c=g.choice(["1e3e56","74304a","1c425a","2e3a58","2b405a","702e44","783820","114864"])
            if g.random()>(.16 if base<303 else .21 if base<383 else .57):
                if row>6:calyx(a,s,x,y,r*1.17,c,g,n=7,density=.55)
                else:
                    for _ in range(5):
                        daub(a,s,x+g.normal(0,r*.7),y+g.normal(0,r*.27),r*g.uniform(.61,1.5),r*g.uniform(.15,.37),g.uniform(-10,10),grade(c,g.normal(0,8)))
            x+=width*g.uniform(.85,2.18)
    for x,y,r,col in BACK_BLOOMS:
        if r>15:stem(a,s,g,x,y,y+g.uniform(90,116),r/23)
        calyx(a,s,x,y,r,col,g,10,g.uniform(.6,.96))
    for x,y,r in [(168,460,42),(512,511,62),(408,591,62),(625,527,49),(221,529,32),
                    (182,586,40),(252,635,29),(488,652,27),(117,629,16),(217,681,12),
                    (331,663,26),(576,610,34),(291,495,21),(384,507,21),(301,589,14),
                    (606,454,27),(134,660,17),(354,543,16),(560,420,24)]:
        stem(a,s,g,x,y,755,min(1.3,r/38.))
    detail.distant_rows(a,s)
    detail.foliage(a,s)
    # A poppy directly under the palm is briefly visible as the hand swings.
    calyx(a,s,g=g,x=421,y=478,r=19,c='aa1b08',n=9,ratio=.92)
    for x,y,r,c in [(245,359,14,'bc480e'),(270,336,10,'a62615'),(286,356,12,'15567e'),
                     (447,362,10,'af1c07'),(458,410,11,'ba2302'),(466,431,16,'b9500a')]:
        calyx(a,s,x,y,r,c,g,n=8)
    a=tooth(a,s,780,[(7,3.1),(2,4),(.7,8)])
    a=sfumato(a,s,301,[(5,.7),(2,.58),(.9,.35)])
    # The curved edge is independent of the sky and takes a nearer zoom.
    y,x=np.mgrid[:720*s,:720*s].astype('f')/s
    a[y<239.1-.000156*(x-333)**2+.78*np.sin(x*.036)]=0
    return transparent(a)

def bluebells(s=2):
    g=rng(4872)
    a=frame(s)
    # Each spire has a long independent flower-bearing stem. The last value
    # is the depth at which the stem disappears into surrounding foliage.
    for args in [
        (48,212,56,293,8,2,'484650','293760',354),
        (91,153,86,303,11,4,'304559','114781',367),
        (120,194,122,274,7,0,'37345e','173668',330),
        (189,208,192,342,9,2,'254459','104783',409),
        (232,247,232,327,7,1,'293b56','0f467c',394),
        (153,127,146,341,15,-3,'2d154d','132c72',446),
        (126,239,126,331,8,-1,'182b63','0d5093',427),
        (173,289,180,402,11,3,'241d54','0d3b74',451),
        (108,321,111,435,10,-4,'242459','0c396b',475),
        (57,391,68,458,9,-5,'144778','0b4969',527),
        (95,436,92,561,13,-3,'212959','0f3c6f',627),
        (71,464,79,572,11,-6,'113e6f','134774',637),
        (54,489,64,562,7,1,'17497c','174560',610),
        (669,245,663,315,9,-3,'28394a','2c3d60',439),
        (649,252,647,328,8,-2,'244655','13578a',433),
        (619,174,611,377,13,8,'27385e','112d6b',457),
        (580,228,600,371,11,3,'243560','0b4385',448),
        (547,263,542,348,7,2,'214563','13447a',410),
        (567,278,564,362,8,3,'1f4768','10437c',434),
        (496,292,490,362,7,1,'09476c','0b4771',404),
        (610,279,594,404,12,-15,'123074','183571',454),
        (634,293,629,390,11,6,'1a3978','11316d',442),
        (686,327,686,426,8,-8,'78243d','442e57',451),
    ]:
        detail.raceme(a,s,g,*args)
    detail.sprays(a,s)
    detail.cobalt(a,s)
    a=sfumato(a,s,43,[(3.3,.68),(1.2,.53)])
    im=transparent(a)
    im[:,:,:3]=np.minimum(tooth(a,s,421,[(2,3.6),(.9,6)]),im[:,:,3:])
    return im

@lru_cache(1)
def flower_atlas():
    """Nine new painted heads, approximately 418 x 418 per cell."""
    return readpic('meadow/flowers.png',True)

def bloom(dst,s,g,slot,x,y,w,h,tilt=0,exposure=(1.,1.,1.),center=None,flip=False):
    """Collage a painted head, then draw its stamens at the desired scale."""
    im=flower_atlas()
    ix,iy=slot%3*418,slot//3*418
    src=im[iy:iy+418,ix:ix+418]
    if flip:src=cv.flip(src,1)
    # Rotate and resize straight from the atlas. Centers vary from cell to cell.
    u,v=[(210,206),(206,203),(208,205),(210,201),(200,195),
         (208,202),(208,203),(202,201),(211,198)][slot]
    if flip:u=418-u
    X,Y=round(x*s),round(y*s)
    k=math.radians(tilt)
    ux,uy=w*s/(380 if slot==4 else 418),h*s/(349 if slot==4 else 394)
    r=int(math.hypot(w,h)*s*.55)+4
    M=np.array([[ux*math.cos(k),-uy*math.sin(k)],[ux*math.sin(k),uy*math.cos(k)]])
    M=np.c_[M,(r+np.array([x*s-X,y*s-Y])-M@np.array([u,v]))]
    cell=cv.warpAffine(src,M,(2*r,2*r),flags=cv.INTER_LINEAR)
    color=mul(cell[:,:,:3],exposure)
    alpha=cell[:,:,3]
    # Clip a few flecks near atlas cell edges.
    yy,xx=np.mgrid[-r:r,-r:r].astype('f')
    normx=(xx*math.cos(k)+yy*math.sin(k))/(w*s)
    normy=(-xx*math.sin(k)+yy*math.cos(k))/(h*s)
    alpha[(normx**2+normy**2)>.284]=0
    if slot in (0,1):
        color,alpha=detail.papaver(color,alpha,normx,normy,s,x*11+y)
    else:
        # A second ring breaks up the edges of the round calendula.
        if slot in (2,3,4,6) and w>45:
            matrix=cv.getRotationMatrix2D((r,r),-17+slot*.8,.94)
            beside=cv.warpAffine(color,matrix,(2*r,2*r))
            extra=cv.warpAffine(alpha,matrix,(2*r,2*r))
            fraction=np.minimum(extra*.53,255-alpha*.55).astype('B')
            color=over(color,beside,fraction)
            alpha=cv.max(alpha,mul(extra,.78))
        transform=np.float32([[.82,0,0,24],[0,.8,0,7],[0,0,.78,4]])
        color=cv.transform(color,transform)
    color=detail.veinwork(color,alpha,s,r,w,h,slot,53*x+y)
    if center:
        cx,cy,cw,ch,style=center
        px=(x*s-X+r)/s+cx;py=(y*s-Y+r)/s+cy
        if style in ['night','rose']:
            cc='1a2139' if style=='night' else '572332'
            rim='421626' if style=='night' else '81302a'
            pod='504521' if style=='night' else '7a4723'
            glow(color,s,px,py-1,cw*1.4,ch*1.54,rim,.71,.89)
            glow(color,s,px,py,cw*1.07,ch*1.18,cc,.97,.48)
            for j in range(int(4.61*cw)):
                t=g.uniform(0,math.tau)
                q=g.uniform(.49,1.07)
                z=g.choice(['172039','30214b','30304a','393147','17354c','39203f','3a414c','162131']) if style=='night' else g.choice(['541a2a','5e2336','6e2733'])
                daub(color,s,px+cw*q*math.cos(t),py+ch*q*math.sin(t),g.uniform(.46,2.),g.uniform(.49,2.26),math.degrees(t),z)
        else:
            pod='435034' if style=='fern' else '794512'
            glow(color,s,px,py,cw*1.16,ch*1.22,'bc6512',.96,.44)
            for j in range(int(4.2*cw)):
                t=g.uniform(0,math.tau)
                q=g.uniform(.52,1.04)
                z=g.choice(['c8650b','de8013','db7e10','e79a1f','a4480b'])
                daub(color,s,px+cw*q*math.cos(t),py+ch*q*math.sin(t),g.uniform(.45,1.25),g.uniform(.54,1.2),math.degrees(t),z)
        z=.40 if style in ['night','rose'] else .48
        glow(color,s,px,py,cw*z*1.19,ch*z*1.16,pod,.99,.52)
        for j in range(int(cw*1.7)):
            t=g.uniform(0,math.tau)
            q=g.uniform(.1,1.2)*z
            daub(color,s,px+cw*q*math.cos(t),py+ch*q*math.sin(t),.73,.84,0,grade(pod,g.uniform(-19,36)))
        if style in ('night','rose'):
            # Fine stamens break the edge of the dark center.
            for j in range(int(cw*2.67)):
                t=g.uniform(0,math.tau)
                q=g.uniform(.47,1.11)
                a1=np.array((px,py))+np.array((math.cos(t)*cw,math.sin(t)*ch))*q
                a2=a1-np.array([math.cos(t),math.sin(t)])*g.uniform(1.2,4)
                path(color,[a1,a2],hue(g.choice(['1f2c34','2c2244','24253a'])),.45,s)
                daub(color,s,*a1,g.uniform(.42,1.32),g.uniform(.42,1.29),math.degrees(t),
                     g.choice(['91482a','644c40','41475f','637488','1b2741','3f3344']))
            for j in range(10):
                t=j*math.tau/10
                path(color,[(px,py),(px+.36*cw*math.cos(t),py+.37*ch*math.sin(t))],
                     hue(g.choice(['726523','4e4d25','2c331c'])),.46,s)
    if slot in (0,1):color=detail.scarlet_rim(color,normx,normy,s,x*11+y)
    # Premultiplied alpha over with clipping.
    x0,y0=max(X-r,0),max(Y-r,0);x1,y1=min(dst.shape[1],X+r),min(dst.shape[0],Y+r)
    if x0>=x1 or y0>=y1:return
    fr=cv.merge((*cv.split(cv.multiply(color,alpha3(alpha),scale=1/255.)),alpha))
    sl=np.s_[y0-Y+r:y1-Y+r,x0-X+r:x1-X+r]
    tr=dst[y0:y1,x0:x1]
    tr[:]=cv.add(fr[sl],cv.multiply(tr,cv.merge([255-alpha[sl]]*4),scale=1./255))

# Each key describes a separate flower. The first scarlet bloom behind the word
# is intentionally painted before the text; the central buds go over the body.
HEADS=[
    (0,164,465,101,86,5,(1.12,.92,1.08),(1,2,18,10.5,'night'),True),
    (6,248,466,52,33,5,(1.10,1.47,1.43),None,True),
    (7,286,451,35,26,7,(.94,.90,1.),None,False),
    (3,558,421,60,37,8,(1.,1.,1.),None,True),
    (4,650,426,56,42,3,(.95,.74,.8),None,True),
    (6,612,458,66,42,8,(1.06,1.18,1.21),None,False),
    (7,662,474,36,26,14,(.96,.91,1),None,False),
    (3,227,529,81,65,7,(1.0,.94,1.),(1,0,13,10,'fern'),False),
    (2,168,587,97,73,8,(1.01,.98,1.),(2,-5,17,13,'amber'),True),
    (2,255,635,77,58,-10,(.96,.66,.77),(2,-3,14,10,'fern'),False),
    (6,332,661,66,55,4,(1.08,1.2,1.6),None,True),
    (6,145,667,37,37,14,(1.08,1.19,1.33),None,False),
    (3,491,657,78,59,-3,(.98,.79,.95),(1,-3,13,11,'fern'),False),
    (4,576,609,92,74,6,(.96,.55,.92),(0,3,12,10,'rose'),True),
    (2,633,533,102,82,-1,(.951,.57,.73),(1,-4,15,12,'fern'),False),
    (0,511,508,140,125,-5,(1.17,.76,.69),(0,0,24,19.,'night'),True),
    (1,409,597,126,105,-3,(1.03,.69,.6),(-2,2,22.3,16.5,'night'),False),
]

BUDS=[
    (4,291,505,57,43,13,(1.,.91,.89),None,False),
    (4,353,482,44,26,12,(1.,.89,.76),None,False),
    (7,343,517,20,13,0,(.93,.93,1.),None,False),
    (7,383,511,49,34,13,(.99,.87,1.),None,True),
    (3,356,540,41,25,-8,(.94,.99,1.),None,False),
    (6,427,527,30,24,7,(1.11,1.22,1.72),None,False),
]

def pale_daisy(dst,s,g,x,y,r):
    for i in range(11):
        t=(i+g.uniform(-.15,.15))*2*math.pi/11
        col=g.choice(["c8b584","dfba78","c6ac81","e8d7ae","c6b08c","d3ba95"])
        daub(dst,s,x+.61*r*math.cos(t),y+.51*r*math.sin(t),.44*r,.108*r,math.degrees(t),col)
    daub(dst,s,x,y,r*.34,r*.31,0,"a44412")
    daub(dst,s,x-r*.08,y-r*.09,r*.23,r*.2,0,"d6741d")

def front(s=2):
    """Scarlet poppies and calendula in front of the blue layer."""
    g=rng(3489)
    a=frame(s)
    for x,y,r in [(112,628,16),(217,677,16),(287,695,13)]:pale_daisy(a,s,g,x,y,r)
    detail.blue_mums(a,s,g)
    a=transparent(a)
    for head in HEADS:
        name={164:'west',511:'east',409:'middle'}.get(head[1])
        if name:cups.poppy(a,s,name)
        else:bloom(a,s,g,*head)
    return sfumato(a,s,149,[(4.,.46),(2.6,.61),(1.,.47)])

def buds(s=2):
    """Small separate flower heads that hide the belt and legs as focus returns."""
    g=rng(682)
    a=frame(s)
    detail.belt_meadow(a,s,g)
    for x,y,c in [(377,493,"8f400f"),(320,527,"995018"),(366,527,"175351"),(390,542,"8d510c"),(407,507,"7e2d04"),(377,541,"ab5412")]:
        calyx(a,s,x,y,4,c,g,n=6)
    a=transparent(a)
    for head in BUDS:bloom(a,s,g,*head)
    return sfumato(a,s,423,[(2.6,.51),(.8,.39)])

# Acorn copper-gilt ornament. The two sides are related by reflection.
# Cubic spine, pressure (diameter in pixels), and the lacquer tone.
RIDGES=[
    # border rules under the foliage
    ('M2.4 721 L2.4 27 Q2 3 34 2 L277 2',[4, 4, 4, 3],"edge"),
    ('M3 718 C120 719 230 717 358 722',[2.8, 1.5, 1.3],"aged"),
    # split fan and twin rolls at the upper keystone
    ('M362.04 47.66 Q354.52 37.17 355.68 21.51 Q356.12 6.97 343.61 -4.14 Q353.1 -1.95 362.24 15.87',[1.18, 2.22, 4.46, 6.2, 1.71],"rust"),
    ('M344.4 43.36 Q357.59 41.43 359.8 34.11 L362.43 -1.48',[1.22, 2.51, 3.63, 5.07],"amber"),
    ('M361.06 49.24 C367.6 27.13 352.29 21.44 350.06 9.35',[2.86, 3.74, 1.12, 0.34],"amber"),
    ('M330.22 31.67 C320.23 35.03 334.81 41.15 342.19 27.58 C346.62 9.71 327.59 -1.97 309.53 4.17 C287.74 11.87 286.29 45.54 247.51 14.72',[10.38, 13.2, 10.1, 8.26, 7.65, 6.99, 2.29],"red"),
    ('M323.56 35.4 Q331.24 31.08 331.77 29.58',[6.12, 6.67, 8.0],"red"),
    ('M252.31 16.71 Q267.59 30.21 270.71 13.64 Q273.7 18.4 265.34 20.57',[1.44, 6.12, 7.55, 6.12],"rust"),
    ('M284.09 4.47 Q288.86 8.62 299.89 3.82',[5.52, 7.65, 1.53],"rust"),
    ('M323 22 Q314 9 296 23 C286 32 282 39 266 34',[5.6, 4, 4, 2, 1],"leaf"),
    ('M269 34 Q279 41 294 40 Q304 41 302 33',[1, 4, 6, 5, 4],"leaf"),
    ('M246 21 Q251 26 257 36',[4.6, 3, 0.8],"leaf"),
    # horizontal crown
    ('M64.92 4.15 C110.14 4.02 127.12 59.18 174.63 27.92 C194.1 15.74 207.49 -0.37 232.5 10.13 C250.45 16.52 244.1 41.72 230.15 36.08 Q225.2 33.65 229.06 29.84',[9.39, 7.65, 8.41, 7.94, 8.8, 7.24, 11.01, 6.74],"red"),
    ('M179.43 24.17 Q207.48 7.77 212.44 23.55',[1.84, 5.97, 9.35],"rust"),
    ('M135.23 38.09 C156.29 37.78 179.99 18 161.38 12.49',[2.74, 6.63, 7.4, 9.28],"red"),
    ('M94.81 12.43 Q116.52 36.33 137.78 26.12 Q149.28 20.69 137.98 12.06',[2.45, 6.99, 4.59, 5.01, 6.87],"amber"),
    ('M131.32 30.2 Q149.84 34.48 157.2 24.23',[1.53, 2.35, 3.06],"rust"),
    ('M102 10 Q111 9 121 12',[1.6, 4, 1],"leaf"),
    ('M122 31 Q113 47 121 64',[1.6, 4, 1.2],"leaf"),
    ('M147 48 Q155 40 174 44 Q189 44 194 37',[1.1, 3, 2, 1],"leaf"),
    ('M163 48 C173 43 174 56 191 65 Q208 78 217 62',[1, 2, 4, 3.6, 1],"leaf"),
    ('M209.02 66.07 C222.75 57.35 203.12 44.53 200.65 56.41',[5.31, 9.34, 6.42, 6.25],"rust"),
    ('M222 43 Q224 55 242 53',[1.2, 3, 1],"leaf"),
    # top outer corner and overlapping acanthus forms
    ('M-1.09 79.65 Q-0.42 29.53 29.92 9.01 C48.59 -4.02 79.52 -4.08 83.99 23.44 C89.07 53.03 47.56 55.44 51.95 27.23 Q54.45 17.61 59.91 22.97',[5.5, 10.0, 9.0, 6.74, 12.28, 9.6, 4.2, 9.97],"red"),
    ('M52.33 2.81 C85.02 -4.75 91.16 35.19 78.98 36.9',[3.84, 7.79, 10.06, 12.0, 4.59],"rust"),
    ('M53.38 1.93 Q69.55 3.6 72.29 21.1',[4.59, 8.13, 4.59],"amber"),
    ('M-2.46 30.96 Q3.44 18.21 11.92 1.32',[0.9, 5.44, 11.17],"red"),
    ('M17.65 15.28 Q39.4 9.72 36.48 25.23',[1.53, 12.0, 9.71],"red"),
    ('M3.67 56.37 C4.54 38.67 25.29 30.85 28.28 42.09 Q25.42 36.69 25.54 43.67',[4.59, 10.55, 11.94, 12.6, 9.87],"red"),
    ('M22.88 31.47 Q13.98 20.91 18.11 15.26',[0.28, 6.12, 9.0],"rust"),
    ('M76.97 2.2 C103.17 10.58 120.12 47.07 100.19 63.2 C84.74 72.99 65.9 59.77 81.22 53.97',[1.53, 6.12, 5.88, 6.45, 9.2, 7.73],"rust"),
    ('M32 45 Q54 55 71 59',[1.5, 4, 1],"leaf"),
    ('M97 39 Q94 49 102 54',[1.5, 4, 1],"leaf"),
    ('M67 65 Q75 95 52 101',[1, 4, 1],"leaf"),
    # fine red vine and triplets
    ('M12.88 159.42 C10.68 118.63 31.12 99.36 58.96 100.64 C82.23 94.12 93.73 110.12 120.66 103.21 Q126.52 98.91 142 73.56 Q160.64 44.86 173.79 58.22 C177.59 64.19 172.62 69.78 170.16 67.8',[6.12, 4.36, 3.53, 9.5, 6.73, 6.96, 6.57, 5.71, 7.47],"rust"),
    ('M116.16 104.18 Q122.16 100.78 127.46 109.07',[1.53, 5.66, 1.63],"amber"),
    ('M97.55 105.71 Q109.15 105.45 107.99 115.01',[3.45, 6.72, 8.32],"rust"),
    ('M90.07 103.13 Q114.48 98.31 109.75 84.06 Q109.42 79.78 105.55 83.31',[3.67, 8.32, 10.5, 7.31],"red"),
    ('M74.32 94.31 Q93.99 93.25 87.96 83.36',[1.72, 6.49, 6.97],"rust"),
    ('M131.43 90.93 Q153.66 79.66 164.24 84.16',[3.52, 7.58, 5.05],"rust"),
    ('M143.31 80.66 Q140.12 72.53 138.46 64.26',[2.48, 7.4, 9.89],"red"),
    ('M136.77 87.39 Q131.45 77.18 126.13 75.17',[1.53, 6.73, 5.14],"rust"),
    # lower inner spiral and reflected loop
    ('M9.34 158.63 C-2.17 119.75 5.31 68.38 29.44 60.73 C39.97 58.07 51.42 65.25 43.69 74.02 Q40.23 70.39 33.78 67.13',[6.11, 8.12, 10.49, 11.8, 14.0, 4.67],"red"),
    ('M6.8 110.7 Q15.05 77.41 29.94 88.26',[3.06, 8.99, 10.93],"red"),
    ('M39.14 102.72 C59.55 92.7 80 107.66 78.41 129.89 Q72.44 137.64 65.86 132.1',[0.84, 4.9, 10.6, 9.73, 6.41],"red"),
    ('M12.19 146.13 Q25.1 104.51 48.59 117.07 C61.04 123.58 49.23 142.22 44.45 132.24',[4.59, 5.16, 8.57, 6.0, 6.09, 10.9],"red"),
    ('M23.8 183.79 C21.14 159.43 31.54 146.73 39.84 154.7 Q43.56 155.91 45.08 159.34',[1.4, 4.92, 6.56, 8.21, 10.0],"rust"),
    ('M21 142 Q34 127 36 139',[2, 4, 2],"leaf"),
    # return scroll along the vertical
    ('M-0.93 158.86 C22.59 171.97 36.01 204.25 24.83 243.18 C20.64 257.81 6.49 263.39 -1.81 291.31',[15.6, 8.97, 9.02, 5.8, 4.9],"rust"),
    ('M0.97 156.98 Q2.46 177.76 20.79 180.12',[3.21, 9.0, 4.4],"amber"),
    ('M1.85 191.18 Q24.18 188.29 29.54 223.63',[11.0, 10.27, 4.71],"red"),
    ('M2.97 214.48 Q10.54 199.42 21.8 223.21 Q24.99 244.6 6.86 262.78',[9.0, 8.54, 3.54, 4.78, 1.12],"rust"),
    ('M-0.01 235.5 Q11.86 235.51 5.85 260.18',[10.6, 8.92, 2.14],"red"),
    ('M4.75 270.55 Q18.28 261.9 31.82 264.41',[3.06, 6.11, 3.4],"amber"),
    ('M-1 287.95 C14.04 265.48 37.02 274.5 31.2 290.96 Q28.42 294.15 22.87 293.48',[3.06, 4.53, 6.02, 7.59, 4.84],"amber"),
    ('M-0.25 322.07 Q3.42 294.65 14.73 292.45',[3.06, 6.12, 2.45],"amber"),
    # rising leaf and return flourish
    ('M18.36 544.85 C5.62 551.18 7.59 567.69 18.81 575.13',[3.67, 7.86, 5.32, 1.36],"red"),
    ('M4.39 717.73 Q22.62 722.59 50.59 682.68 C80 654 95.87 626 62.85 594.59 Q26.32 566.56 41.04 554.74',[2.24, 11.0, 9.0, 3.45, 8.54, 6.45, 7.84],"rust"),
    ('M18.65 719.17 Q45.61 681.72 73 661.81',[3.64, 10.5, 1.87],"amber"),
    ('M21.9 713.3 Q38.9 683.54 41.93 675.48',[1.74, 6.99, 4.06],"rust"),
    ('M3.75 718.2 Q5.89 706.36 18.6 715.31',[4.82, 7.49, 6.87],"amber"),
    ('M23.99 710.73 Q35.46 672.36 17.16 676.28',[1.23, 5.74, 7.95, 11.0],"red"),
    ('M24.16 702.55 Q23.42 688.76 16.9 692.53',[3.36, 7.14, 7.76],"red"),
    ('M52.38 684.42 Q60 634 38.88 633.41',[3.06, 6.39, 12.0, 10.71],"rust"),
    ('M63.95 595.44 C36.99 580.64 10.33 595.63 20.63 619.53 Q23.74 628.03 33.33 624.91',[4.09, 7.76, 7.53, 9.2, 2.82],"rust"),
    ('M58.77 595.41 Q37.14 586.65 34.18 601.13',[6.03, 9.44, 5.47],"red"),
    ('M82.32 628.53 Q71.13 599.58 53.43 611.21',[2.36, 7.91, 9.89],"red"),
    ('M82.25 642.6 Q84.87 624.4 82.86 601.01',[1.53, 2.02, 0.78],"rust"),
    ('M72.94 603.27 Q63.5 586.73 70.64 581.77',[1.06, 7.58, 10.64],"rust"),
    ('M43.5 576.93 Q46.24 569.09 48.17 564.76',[2.22, 2.02, 0.95],"rust"),
    ('M54 665 Q69 648 64 633',[1, 3, 3],"leaf"),
    ('M16 637.17 Q18.83 646.48 28.47 650.86 Q29.47 653.7 41.3 659.77 L27.55 660.39 Q21.96 660.25 15.23 657.64 Q29.24 651.04 34.81 646.46',[4.59, 7.65, 5.4, 4.66, 3.54, 6.06, 6.49, 9.35, 4.34],"red"),
    # along the lower horizontal edge
    ('M28.82 701.15 C63.11 668.79 95.69 657 111.7 684.03 C123.83 706.35 92.61 720.94 87.59 705.49 Q86.41 697.06 93.39 698.61',[5.16, 8.42, 7.18, 8.22, 9.32, 9.86, 7.69],"red"),
    ('M55.64 684.72 Q79.85 665.07 88.24 683.89',[2.55, 5.22, 8.85],"red"),
    ('M25.7 717.69 Q63.43 681.74 71.8 702.07',[4.39, 7.1, 10.28],"red"),
    ('M87.31 709.05 C126.71 733.73 143.66 687.23 177.18 692.38 Q188.93 693.38 211.03 712.5 Q229.07 715.77 259.56 718.24',[3.43, 4.49, 8.54, 3.05, 3.43, 1.35],"amber"),
    ('M150.93 699.48 Q143.59 708.58 149.49 714',[3.06, 7.32, 7.87],"rust"),
    ('M207.02 711.84 Q178.25 687.7 167.42 705.69 Q161.41 710.14 170.14 712.27',[1.12, 5.69, 10.95, 9.55, 7.65],"red"),
    ('M225.47 716.75 Q210.82 708.23 213.37 698.99',[3.06, 8.8, 7.06],"rust"),
    ('M254.87 717.71 Q220.46 708.1 235.75 697.81',[1.14, 7.08, 7.74],"red"),
    ('M335.34 723.28 C365.05 716.07 358.12 700.94 343.29 703.43 Q337.33 706.59 344.32 711.56',[1.67, 4.96, 8.49, 12.2, 3.49],"amber"),
    ('M362.51 719.73 Q358.28 691.17 363.14 685.94',[6.63, 4.58, 3.27],"rust"),
    ('M361.31 702.11 Q355.78 684.91 353.15 690.65',[0.7, 4.44, 2.8],"rust"),
]

def _verso(xy):
    """Small perspective difference between the engraved right and left panels."""
    u,v=xy.T
    a=np.clip(1-u/322.,0.,1.)
    b=np.clip(1-u/154.,0.,1.)
    top=np.clip(1.-(v-241.)/290.,0.,1.)
    dx_up=(np.interp(v,[0,58,98,148,204,310],[2.7,2.5,3.5,5.6,5.4,5.7])
           +np.interp(u,[0,69,118,178,264,330,365],[.5,.2,-.5,-2.3,-3.,-3.,-2.9]))
    dy_up=a*np.interp(v,[0,70,128,196,270,350],[4.9,4.8,4.2,1.8,.1,0])
    dx_lo=np.interp(u,[0,46,82,111,169,210,298,365],[1.7,.1,-2.6,-1.8,-2.4,-2.5,-2.2,0])
    dy_lo=np.interp(u,[0,42,91,152,198,285,365],[-9.1,-7.5,-6.3,-4.4,-3.1,-1.6,0.])
    dy_lo+=b*np.interp(v,[495,580,610,653,720],[5,2.9,1.6,.36,-.4])
    return np.column_stack([724-u-(top*dx_up+(1-top)*dx_lo),v+top*dy_up+(1-top)*dy_lo])

def scrolls(s=2):
    """Dark shadow under a warm engraved edge. Hand-built Bezier ribbons."""
    a=frame(s)
    palette={'edge':('693709','9b4612'),'rust':('7e230b','bf3606'),'aged':('463a29','644030'),
             'red':('792509','bf2404'),'amber':('842e05','bc5007'),
             'leaf':('314629','415927')}
    for reflect in [False,True]:
        for txt,pressure,pigment in RIDGES:
            xy=contours(txt)[0].copy()
            if reflect:
                if pigment in ('edge','aged'):
                    xy[:,0]=720.-xy[:,0]
                else:xy=_verso(xy)
            step=np.linalg.norm(np.diff(xy,axis=0),axis=1)
            u=np.r_[0,np.cumsum(step)]
            u/=u[-1]
            p=np.interp(u,np.linspace(0.,1.,len(pressure)),pressure)
            v=np.gradient(xy,axis=0)
            v=v[:,::-1]*np.array([-1,1])
            v/=np.maximum(np.linalg.norm(v,axis=1)[:,None],.0001)
            v*=p[:,None]*.5
            shadow,lit=map(hue,palette[pigment])
            for d,bi,co in [(1.07,-.04,shadow),(.72,.12,lit),(.18,.61,grade(lit,13,(0,6,1)))]:
                sides=(xy+(bi+d)*v,xy+(bi-d)*v)
                poly(a,np.vstack((sides[0],sides[1][::-1])),co,s)
            if min(pressure[0],pressure[-1])>=1.5:
                disk(a,*xy[0],pressure[0]*.42,lit,s)
            disk(a,*xy[-1],pressure[-1]*.48,lit,s)
    # A slim interrupted gilded rule catches the light over the red curls.
    for x0,x1 in [(35,282),(439,679)]:
        path(a,[(x0,2),(x1,2)],hue('b55f15'),2.8,s)
        path(a,[(x0,4),(x1,4)],hue('82430c'),1.4,s)
    a=sfumato(a,s,2635,[(6.5,.36),(2.3,.27),(1.3,.16)])
    b=transparent(a)
    b[:,:,:3]=np.minimum(tooth(a,s,932,[(10,6.),(4,4.),(.7,6.)]),b[:,:,3:])
    # Soft ink drop shadow on the turquoise canvas.
    dark=shift(blur(cv.dilate(b[:,:,3],cv.getStructuringElement(cv.MORPH_ELLIPSE,(7,7))),1.55*s),.7*s,2.4*s)
    b[:,:,3]=cv.max(b[:,:,3],mul(dark,.044))
    # The edges reflect some of the warm underpainting.
    rim=cv.subtract(blur(b[:,:,3],1.64*s),b[:,:,3])
    b[:,:,:3]=cv.add(b[:,:,:3],tint(rim,(52,25,7)))
    b[:,:,3]=cv.add(b[:,:,3],mul(rim,.226))
    return b
