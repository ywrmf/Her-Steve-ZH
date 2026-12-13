"""Finishing strokes on the original procedural painting."""
from .meadow_brush import *

def cool_sky(a,s):
    for x,y,r,t,c,o in [
        (271,24,196,92,'0b3949',.67),
        (350,104,102,109,'005963',.65),
        (244,103,119,71,'0a5963',.45),
        (78,98,99,53,'164957',.6),
        (612,96,113,74,'1c4d58',.68),
        (189,69,136,23,'26494d',.32),
        (334,171,80,25,'426851',.53),
    ]:glow(a,s,x,y,r,t,c,o,.94)

def cloud_edges(a,s):
    g=rng(1708)
    # Horizontal wisps, with broken warm undersides. Each trail has an
    # independent taper and a scattered edge on the canvas.
    for pts0,col,stroke,density in [
      ([(103,140),(129,149),(139,136),(151,131),(174,136)],'aa592e',4.5,.57),
      ([(62,158),(85,163),(118,178),(138,162),(145,161)],'b64e24',5.7,.49),
      ([(42,181),(53,172),(64,178),(70,194),(78,196)],'b35c2c',6.2,.62),
      ([(220,79),(253,79),(276,81),(299,92),(307,104)],'a57239',3.2,.55),
      ([(299,117),(312,118),(319,124),(339,123),(350,148)],'a96631',3.5,.38),
      ([(348,113),(366,108),(381,112),(389,116)],'91623b',3.1,.48),
      ([(280,170),(296,156),(326,164),(350,153)],'935933',4.9,.75),
      ([(305,182),(322,171),(360,165),(376,158),(392,167)],'d87425',4.8,.64),
      ([(360,140),(383,131),(404,130),(427,129),(442,137)],'ad6826',3.7,.55),
      ([(408,115),(441,108),(444,98),(456,91)],'b96c2e',3.3,.45),
      ([(443,70),(470,88),(493,93),(512,86),(525,93)],'97482e',4.3,.31),
      ([(466,114),(484,132),(507,141),(536,138),(549,121),(563,130)],'9e4025',4.5,.51),
      ([(487,146),(494,153),(493,171),(510,180),(513,195)],'604b46',9.1,.42),
      ([(471,184),(488,176),(500,177)],'c74a15',5.,.8),
      ([(437,200),(468,200),(490,192),(517,190),(539,187)],'515357',3.5,.45),
      ([(470,205),(513,197),(548,193),(560,180),(559,143),(582,124)],'a64c2b',3.1,.49),
      ([(534,131),(545,126),(552,118),(562,117),(571,108)],'8a4634',3.5,.54),
      ([(548,161),(569,143),(596,143),(606,137),(624,137)],'a14d2d',4.8,.4),
      ([(565,172),(593,151),(606,145),(619,156)],'7a5038',4.6,.48),
      ([(539,203),(560,198),(586,189),(599,166),(610,169)],'a44d33',6.1,.56),
      ([(592,197),(606,171),(617,168),(649,176),(662,193)],'9d4b34',4.1,.64),
      ([(643,190),(667,199),(698,186),(714,189)],'9d472a',6.1,.71),
    ]:
        p=np.asarray(pts0,float)
        for u,v in zip(p,p[1:]):
            length=np.linalg.norm(v-u)
            for t in np.arange(0,1.,1.95/length):
                x,y=mix(u,v,t)+g.normal(0.,.28*stroke,2)
                r=g.uniform(.46,1.54)*stroke
                glow(a,s,x,y,r,r*g.uniform(.5,1.1),grade(col,g.normal(0,13)),density*g.uniform(.25,1.),.85)
    for x,y,r,c in [(457,111,9,"e9580a"),(462,117,8,"ef6905"),(471,127,10,"bf4a19"),
                    (485,140,12,"9e3a1d"),(499,137,9,"b74620"),(485,168,11,"b14317")]:
        glow(a,s,x,y,r*1.26,r,c,.67,.93)
    for x,y,w,h,c,k in [
        (207,179,15,14,'85584b',.65),(222,185,15,11,'965746',.75),
        (243,182,12,13,'755660',.73),(264,196,21,10,'735866',.51),
        (278,197,8,13,'76545a',.57),(448,111,13,14,'ec710e',.75),
        (466,106,15,10,'ec6604',.56),(480,124,11,19,'ce4214',.62),
        (464,146,17,13,'de530a',.7),(492,144,10,12,'ad3e1b',.64)]:
        glow(a,s,x,y,w,h,c,k,.9)
    # A few flecks of sunset in the negative space.
    for x,y,r,c in [
      (104,135,4,'cc5e1b'),(117,143,5,'ac5a2d'),(77,164,6,'a65d24'),
      (229,64,2,'8d5234'),(292,71,1.4,'be661f'),(314,75,1.6,'91593a'),
      (353,111,5,'b76c2c'),(371,110,4,'a8502f'),(364,137,5,'c0691b'),
      (420,100,3,'935039'),(436,76,4,'935036'),(452,86,5,'a25a41'),
      (537,139,4,'b75324'),(552,158,4,'d45c1e'),(564,143,6,'ad4f22'),
      (579,135,4,'a54e2e'),(595,150,5,'a35332'),(619,152,4,'955437'),
      (539,171,4,'bb4b1e'),(560,188,6,'a15231'),(658,151,4,'975333'),
    ]:glow(a,s,x,y,r*1.2,r,c,.54)
    # Glazes in the light and a darker blue-green hillside.
    for x,y,w,h,c,k in [
        (233,149,18,21,'ffa622',.48),(249,183,16,19,'725563',.93),
        (332,182,9,8,'ffc043',.71),(326,180,13,7,'eb9120',.7),
        (423,142,11,10,'fda11e',.41),(463,118,12,21,'ff6d02',.49),
        (508,174,22,18,'495357',.31),(511,125,12,14,'964836',.68),
        (535,145,10,17,'4a4951',.57),(495,218,24,12,'203c38',.5),
        (550,221,16,14,'103957',.65),(575,220,16,9,'14434e',.59),
        (483,227,54,8,'1e5144',.51)]:
        glow(a,s,x,y,w,h,c,k,.81)
    for j in range(130):
        x=g.uniform(442,594)
        y=np.interp(x,[442,458,472,496,513,538,552,572,593],[221,211,217,205,218,200,216,210,219])
        y+=g.uniform(-2.5,5.)
        daub(a,s,x,y,g.uniform(.62,2.),g.uniform(.52,3.),-16.,
             g.choice(['173e42','2e4940','294135','183f4b','235054']))

def sunset(a,s):
    """Warm and cool threads follow the curved edge of the low landscape."""
    g=rng(1693)
    lit=a.copy()
    def ridge(x):return -.000396*(x-308.)**2
    for x0,x1,y0,w,col,strength in [
      (211,417,215.3,3.7,'ac5d31',.45),
      (171,432,220.1,3.3,'cc7123',.65),
      (232,392,223.0,3.7,'d96616',.86),
      (185,456,226.4,2.1,'ca7a34',.92),
      (191,438,228.9,1.6,'b18451',.82),
      (176,421,231.6,2.5,'526f75',.92),
      (196,445,232.9,2.35,'24617d',.85),
      (240,392,235.3,1.7,'506c6b',.76),
      (163,449,237.4,3.0,'9e602e',.94),
      (158,460,240.6,2.5,'b2672b',.94),
      (214,440,242.6,2.1,'a95629',.91),
    ]:
        p=[(x,y0+ridge(x)+.44*math.sin(x/38)+g.uniform(-.19,.19))for x in range(x0,x1,5)]
        layer=lit.copy()
        path(layer,p,hue(col),w,s)
        lit=over(lit,layer,strength)
    a=over(a,lit,.82)
    glow(a,s,333,222,53,4.5,'dc6711',.64,.73)
    glow(a,s,261,222,43,4.6,'d8691a',.58,.7)
    for x0,x1,y0,lift in [(463,517,234,0.),(502,575,230,.4),(522,618,222,.6)]:
        q=[(x,y0-.14*(x-x0)+lift*math.sin(x/12.)+g.uniform(-.56,.56)) for x in range(x0,x1,4)]
        path(a,q,hue('935028'),1.36,s)
    glow(a,s,303,234,59,3.2,'89a47d',.37,.93)
    glow(a,s,415,229,35,5.6,'155c83',.59,.8)
    for x,y,w,h,c,k in [
       (259,213,53,7.5,'965734',.77),(343,211,76,8,'985531',.69),
       (376,215,42,5.5,'ad5834',.82),(326,227,29,5,'e06912',.74),
       (207,215,24,3.8,'e17616',.8),(276,226,42,3.5,'ce7118',.67),
       (399,224,29,5.7,'32728a',.52),(431,230,26,4,'174b67',.69),
       (466,220,12,7,'2c5147',.58),(501,215,25,6,'425549',.48)]:
        glow(a,s,x,y,w,h,c,k,.8)
    # Tiny linear brushstrokes pick up streaks of gold at the horizon.
    for j in range(145):
        x=g.uniform(175,492);y=g.uniform(211,242)+ridge(x)*.65
        tone=grade(a[round(y*s),round(x*s)],g.normal(0,9),g.normal(0,[19,10,11]))
        daub(a,s,x,y,g.uniform(1.6,14),g.uniform(.31,.92),-.031*(x-315)+g.normal(0,1.4),tone)
    a=sfumato(a,s,881,[(4.4,.22),(1.3,.16)])
    return tooth(a,s,532,[(12,.72),(4,1.31),(1.8,3.1),(.8,4.6)])

def distant_rows(a,s):
    g=rng(1980)
    # Long shallow fields of red and blue converge on a band of light.
    for x0,x1,y,w,slope,c in [
        (173,392,241,4.5,.021,'a06438'),(301,429,241,2.4,-.005,'b65a27'),
        (401,554,239,4.4,-.031,'a04d23'),(200,373,247,3.6,.021,'99643b'),
        (232,357,254,2.7,.019,'b45223'),(272,418,261,3.2,-.011,'786148'),
        (317,399,265,2.8,-.009,'5e625a'),(418,517,249,4.3,-.049,'205d79'),
        (495,575,242,3.8,-.057,'665343'),(510,606,248,2.,-.072,'1e5870'),
        (428,591,270,4.4,-.021,'c33e0a'),(250,319,267,2.3,.122,'225c63')]:
        p=[(x,y+slope*(x-x0)+g.uniform(-.72,.72)) for x in range(x0,x1,5)]
        path(a,p,hue(c),w,s)
    for j in range(1200):
        x=g.uniform(195,610)
        y=g.uniform(241,337)-.00012*(x-333)**2
        r=(1.05+(y-240)*.021)*g.uniform(.5,1.35)
        core=grade(a[int(y*s),int(x*s)],g.normal(0,12))
        if g.random()<.23 and y>254:
            core=g.choice(['b92805','dc4006','d74906','b3440b','d6590f','185878','4e6a47'])
        for k in range(3):
            daub(a,s,x+g.uniform(-r*1.34,r*1.34),y+g.uniform(-r*.5,r*.5),r*g.uniform(.46,1.18),r*g.uniform(.19,.57),g.uniform(-15,15),grade(core,g.normal(1,13)))
    glow(a,s,321,255,96,11,'c4541c',.19,.97)
    terrace(a,s)
    # A second, finer pattern of grass and flower heads behind the figure.
    for j in range(589):
        x=g.uniform(117,604);y=g.uniform(268,447)
        r=g.uniform(.52,1.7)
        tone=g.choice(['196052','296756','8b5b22','6d6c27','214c42','4f6a25','335f4e'])
        daub(a,s,x,y,r*.55,r*2.2,g.uniform(-46,46),tone)
        if g.random()<.7:
            daub(a,s,x,y-2*r,r*1.5,r*.76,g.uniform(-27,27),g.choice(['de4708','be2a0b','dd6318','a4282c','265c75']))

def floret(a,s,g,x,y,r,bloom,heart,lit):
    """One small six- to nine-petalled flower with a dark base."""
    daub(a,s,x,y,r*.97,r*g.uniform(.73,1.),g.uniform(-20,20),grade(bloom,-9))
    petals=g.integers(5,9)
    turn=g.uniform(.0,1.3)
    for m in range(petals):
        theta=m*math.tau/petals+turn+g.uniform(-.27,.27)
        xx=x+math.cos(theta)*r*g.uniform(.47,.76)
        yy=y+math.sin(theta)*r*g.uniform(.37,.7)
        light=g.uniform(-10,3)-8*math.sin(theta)-6*math.cos(theta)
        c=grade(bloom,light,[-1,5,8])
        daub(a,s,xx,yy,r*g.uniform(.30,.61),r*g.uniform(.23,.49),math.degrees(theta),c)
        if r>6 and g.random()<.6:
            daub(a,s,xx+g.normal(0,.6),yy+g.normal(0,.6),r*g.uniform(.11,.32),
                 g.uniform(.32,.9),math.degrees(theta),grade(c,g.uniform(11,34)))
    daub(a,s,x,y,r*.33,r*.27,0,heart)
    if r>3.2:
        daub(a,s,x-r*.1,y-r*.12,g.uniform(.43,1.28),g.uniform(.47,1.19),0,lit)
        if r>7:
            for _ in range(3):
                daub(a,s,x+g.normal(0,r*.16),y+g.normal(0,r*.16),g.uniform(.38,.87),
                     g.uniform(.34,.77),g.uniform(-7,36),grade(lit,g.uniform(-17,12)))

def raceme(a,s,g,x0,y0,x1,y1,w,d,tip,base,end):
    """A dark herbaceous stem branches under a spray of opposite buds."""
    dx=g.uniform(-.20,.15)*(end-y1)
    def stem_x(y):
        t=min(1.,(y-y0)/(y1-y0))
        return (1-t)*x0+t*x1+d*math.sin(math.pi*t)+dx*max(0.,(y-y1)/(end-y1))
    p=np.asarray([[stem_x(y),y] for y in np.linspace(y0,end,31)])
    path(a,p,hue("152f32"),3.2,s)
    path(a,p+[.46,0],hue("354920"),2.2,s)
    path(a,p+[-.57,0],hue("817036"),.92,s)
    # Alternating shoots leave slivers of the green stem visible.
    rows=max(8,round((y1-y0)/9.1))
    for j in range(rows):
        f=j/max(1,rows-1)
        cy=y0+(y1-y0)*(f**1.23)
        cx=stem_x(cy)
        k=.2+.80*f**.8
        if j>1:
            for side in [-1,1]:
                if g.random()<.21:continue
                reach=k*g.uniform(.51,2.22)*w
                yy=cy-g.uniform(.1,.67)*w
                xx=cx+side*reach
                path(a,[(cx,cy+g.uniform(4,16)),(xx,yy)],hue("253f2b"),1.28,s)
                if g.random()<.65:
                    path(a,[(cx+.7,cy+6),(xx,yy)],hue("6c6c30"),.76,s)
                if g.random()<.36:
                    grass(a,s,g,xx,yy+5,g.uniform(4,17),g.uniform(3,16)*side,
                          '163335','34502b','827135',g.uniform(.35,.83))
        count=2 if j==0 else int(g.integers(2,5))
        for i in range(count):
            if f>.66 and g.random()<.20:continue
            if f>.93 and i==1 and w>10:continue
            r=w*k*g.uniform(.49,.89)
            side=1 if (j+i)%2 else -1
            x=cx+w*k*g.uniform(.12,1.82)*side
            y=cy+r*g.uniform(-.73,.64)
            if i==2:
                x=cx+g.normal(0,.5)*r
                y=cy-r*.25
            color=grade(mix(hue(tip),hue(base),f**.8),g.normal(0,7),g.normal(0,[6,5,8]))
            heart=g.choice(['382557','192446','2e3752','4f374b','834623','94482b'])
            lit=g.choice(['c07f50','bd8261','8588a6','996c5b','c68b54'])
            floret(a,s,g,x,y,r,color,heart,lit)
    for j in range(10):
        yy=g.uniform(y1-.12*(y1-y0),end)
        xx=stem_x(yy)
        lean=g.uniform(6,29)*[-1,1][j%2]
        length=g.uniform(13,53)
        grass(a,s,g,xx,yy,length,lean,'1a382a','3e5225','866d23',g.uniform(.3,.55))
    # Short flicks of gold and warm red glint among the blue petals.
    for j in range(37):
        yy=g.uniform(y0,y1)
        r=(.25+.75*(yy-y0)/(y1-y0))*w
        xx=stem_x(yy)+g.uniform(-2.07,2.07)*r
        daub(a,s,xx,yy,g.uniform(.46,1.85),g.uniform(.35,1.57),g.uniform(-37,13),
             g.choice(['715966','847047','55494c','213766','313f74','282f47','af691f']))

def sprays(a,s):
    g=rng(1715)
    # Tall, slim stems are visible again where two flower heads part.
    for x,y,l,lean in [
        (147,420,148,-8),(148,416,116,-10),(149,413,71,11),
        (110,388,89,5),(118,352,44,-7),(92,567,138,-19),
        (87,556,119,-7),(617,438,137,5),(615,428,80,-14),
        (615,405,62,13),(639,383,76,8),(665,353,44,-14)]:
        grass(a,s,g,x,y,l,lean,'112f27','30462a','95752b',g.uniform(.12,.24))
        for j in range(3):
            grass(a,s,g,x+g.normal(0,3),y-g.uniform(0,l*.5),g.uniform(11,28),
                  g.uniform(-16,19),'182e2a','445720','867128',g.uniform(.28,.69))
    for x,y,r,c in [
        (82,282,8,'7b253b'),(76,298,9,'891d40'),(63,307,6,'86243a'),
        (73,315,10,'972342'),(75,328,13,'9b1937'),(71,343,11,'ae1d30'),
        (88,346,8,'7d273d'),(84,375,8,'9e261d'),(97,404,8,'133a76'),
        (129,376,10,'1a306f'),(187,385,13,'132965'),(100,527,9,'0c4688'),
        (45,421,7,'144b73'),(55,451,9,'1b426b'),(35,471,8,'9c221c'),
        (38,501,8,'a71b34'),(30,527,13,'ae200e'),(44,503,8,'a92235'),
        (672,331,6,'a1262b'),(688,363,7,'782445'),(676,393,11,'452f52'),
        (664,368,8,'832b38'),(683,375,8,'75405f'),(682,405,10,'63395d'),
        (668,421,7,'a3202a'),(710,392,9,'7b2443'),(698,425,10,'9b253c'),
        (566,379,10,'154775'),(584,399,12,'10386c'),(608,319,12,'182e6e')]:
        hi='975338' if hue(c)[0]>80 else '9b6b66'
        floret(a,s,g,x,y,r,hue(c),grade(c,-13),hi)
        for i in range(8):
            daub(a,s,x+g.uniform(-r,r),y+g.uniform(-r,r),
                 g.uniform(.55,1.27),g.uniform(.39,1.5),g.uniform(-42,42),grade(c,g.uniform(-8,43)))

def foliage(a,s):
    """Dark leaf structure below the four largest blooms."""
    g=rng(1731)
    for x,y,r in [
        (116,463,42),(155,577,60),(208,595,33),(151,680,79),(238,669,73),
        (287,538,56),(283,638,47),(360,601,55),(427,649,73),(517,602,71),
        (584,565,85),(633,660,55),(675,562,47),(83,575,52),(303,485,42)]:
        for j in range(26):
            xx=x+g.normal(0,.58*r)
            yy=y+g.normal(0,.72*r)
            grass(a,s,g,xx,yy,g.uniform(14,57),g.uniform(-23,26),
                  g.choice(['173338','143a32','163a41']),g.choice(['454e21','385126','3d5325','255333']),
                  g.choice(['886928','59682e','837732','64712f']),g.uniform(.35,1.13))
    for x,y,r in [(249,572,8),(267,599,6),(312,607,7),(345,551,7),(456,575,9),
                  (498,610,7),(532,608,9),(561,529,8),(571,571,7),(497,642,6),
                  (305,566,8),(271,531,5),(574,470,7),(219,640,6),(232,619,6)]:
        floret(a,s,g,x,y,r,g.choice(['135175','143763','184464']),'153248','b4632b')
    for j in range(1450):
        x=g.uniform(57,694);y=g.uniform(440,720)
        c=g.choice(['18474c','11404b','2d4d33','204236','465626','17616a','b05c22','806726'])
        daub(a,s,x,y,g.uniform(.45,1.6),g.uniform(.71,4.1),g.uniform(-88,87),grade(c,g.normal(0,14)))

def papaver(color,alpha,normx,normy,s,seed):
    """Paint curled front petals. An open cup with overlapping lower lobes
    surrounds the blue-black center. Every head has its own phase and veins.
    """
    g=rng(seed)
    phase=g.uniform(-.8,.8)
    u=2*normx;v=2*normy
    radius=np.sqrt(u*u+v*v)
    turn=np.arctan2(v,u)
    ripple=np.cos(11*turn+phase+np.sin(turn*3)*.41)
    ripple-=.25*np.cos(19*turn+phase*.7)
    edge=.965+.059*ripple+.024*np.sin(turn*5+phase)
    w,h=alpha.shape[1],alpha.shape[0]
    grit=noise2d((w,h),.72*s,seed)*.64+noise2d((w,h),1.9*s,seed+1)*.36
    bend=noise2d((w,h),4.6*s,seed+2)
    outer=np.clip(.5+(edge-radius+.011*grit+.008*bend)*53.,0.,1.)
    lobe=np.cos(11*turn+.22*phase+radius*.49)
    veins=np.sin(turn*37.+radius*2.18+phase+grit*.5)
    warm=15.*veins+16.2*lobe+9.4*bend+12.4*grit
    red=158.+warm-5.*v+12.*radius
    green=19.+warm*.23-2.1*v
    blue=6.8+4.*grit
    # A dark fold below the curved rim and warm light on the edge facing us.
    rim=.448-.94*u**2-1.27*u**4+.032*np.cos(13*u+phase)+.012*bend
    lip=.161-.52*u**2-1.27*u**4+.024*np.sin(18*u+phase)+.018*bend
    band=v-rim
    shadow=np.exp(-((band-.036)/.081)**2)*np.clip(1.61-1.73*np.abs(u),0.,1.)
    deep=np.exp(-np.square((v-lip+.05)/.17))*np.clip(.85-u*u,0.,1.)
    red-=shadow*63.+deep*23.
    green-=shadow*9.+deep*6.
    front=(band<0)&(v>lip)&(np.abs(u)<.76)
    shine=np.exp(-((v-lip)/.064)**2)
    red[front]=176.+.74*warm[front]+25.*shine[front]
    green[front]=18.+.27*warm[front]+11.*shine[front]
    blue[front]=4.8+3.8*grit[front]
    pigment=np.uint8(np.clip(np.dstack((red,green,blue)),0,255))
    # Let the rough impasto strokes from the painted atlas show through.
    original=cv.transform(color,np.float32([[.78,0,0,25],[0,.68,0,5],[0,0,.56,3]]))
    pigment=over(pigment,original,np.uint8(np.minimum(alpha*.31,(1.-front)*64+16)))
    alpha=cv.addWeighted(alpha,.29,np.uint8(outer*255),.71,0)
    return pigment,alpha

def veinwork(color,alpha,s,r,w,h,slot,seed):
    """Short dry-brush strokes, bright filament ends and folded petal rims."""
    g=rng(seed)
    n=int((w+h)*1.14)
    layer=color.copy()
    for i in range(n):
        theta=g.uniform(0,math.tau)
        dist=g.uniform(.21,.99)
        x=r/s+math.cos(theta)*w*dist*.5
        y=r/s+math.sin(theta)*h*dist*.5
        if alpha[int(y*s),int(x*s)]<165:continue
        c=color[int(y*s),int(x*s)]
        if slot in (0,1):
            contrast=g.uniform(-33,34)
            c=grade(c,0,[contrast,contrast*.39,contrast*.19])
            rx=g.uniform(.77,4.1)
        else:
            contrast=g.uniform(-42,53)
            c=grade(c,0,[contrast,contrast*.7,contrast*.3])
            rx=g.uniform(.52,2.35)
        daub(layer,s,x,y,rx,g.uniform(.28,1.16),math.degrees(theta)+g.normal(0,12),c)
    return over(color,layer,.78)

def blue_mums(a,s,g):
    """Two cornflowers in the gap next to the central orange buds."""
    for x,y,tint,rad in [(302,560,'2d3063',24),(298,592,'0a437e',23),(436,506,'104a60',22)]:
        calyx(a,s,x,y,rad*.82,tint,g,10,.87,1.)
        for j in range(24):
            t=g.uniform(0,math.tau)
            r=g.uniform(rad*.41,rad*.87)
            q=hue(tint)
            floret(a,s,g,x+r*math.cos(t),y+r*.86*math.sin(t),g.uniform(2.1,6.7),
                    grade(q,g.uniform(-16,9)),grade(q,-8),grade(q,35))
        if y==560:
            for j in range(55):
                t=g.uniform(0,math.tau)
                r=g.uniform(1.1,18)
                daub(a,s,x+r*math.cos(t),y+r*.81*math.sin(t),g.uniform(.65,2.33),g.uniform(.52,1.65),
                     math.degrees(t),g.choice(['6c546b','514a65','64417a','a77c7c','92534d']))
        else:
            daub(a,s,x,y,5.,4.,-3,'67372b')
            daub(a,s,x,y,3.,2.,-3,'b14b10')
    for j in range(60):
        x=g.uniform(268,315);y=g.uniform(545,615)
        if abs(x-294)<9:continue
        daub(a,s,x,y,g.uniform(.45,.94),g.uniform(.71,2.31),g.uniform(-45,45),
             g.choice(['6b631d','414f31','36552b','1c4353','20435d']))

def belt_meadow(a,s,g):
    """Golden pollen, stems and blue specks around the boots."""
    for j in range(47):
        x=g.uniform(326,407);y=g.uniform(507,540)
        c=g.choice(['3d4827','344424','134454','16373c','153a43'])
        path(a,[(x,y),(x+g.uniform(-9,8),y-g.uniform(8,21))],hue(c),g.uniform(.5,1.38),s)
    for j in range(221):
        x=g.uniform(317,427)
        y=g.uniform(485 if 344<x<395 else 502,544)
        c=g.choice(['1f4350','123341','10354a','414a22','334125','48391d','725323',
                    '2c4c28','a45c18','13647d','1c4c5b'])
        daub(a,s,x,y,g.uniform(.55,2.08),g.uniform(.5,1.91),g.uniform(-62,44),c)
    for x,y in [(309,516),(326,523),(335,495),(389,521),(399,500),(413,506),(423,523)]:
        floret(a,s,g,x,y,g.uniform(2.7,5.5),'175271','0f3545','c97627')

def scarlet_rim(color,normx,normy,s,seed):
    u,v=normx*2,normy*2
    h,w=color.shape[:2]
    phase=(seed%37)*.07-.9
    grain=noise2d((w,h),s*1.08,seed+61)*.72+noise2d((w,h),s*3.21,seed+72)*.45
    rim=.412-.59*u**2-1.32*u**4+.029*np.cos(18*u+phase)+.012*grain
    lip=.176-.81*u**2-1.67*u**4+.021*np.sin(15*u+phase)+.022*grain
    intensity=14*grain+11.*np.cos(17*u+phase-v)+7.*np.sin(34*u+phase+v)
    # Highlight in front of the stamens, shadow immediately below.
    shine=np.exp(-((v-lip)/.046)**2)*27.
    red=184.+.78*intensity+shine-27.*(v-lip)
    green=17.+.27*intensity+shine*.45
    blue=6.+3.8*grain
    plate=np.uint8(np.clip(np.dstack((red,green,blue)),0.,255.))
    m=np.clip(1-(np.abs(u)-.57)/.21,0,1)
    alpha=m*np.clip((v-lip)*21+.5,0,1)*np.clip((rim-v)*25+.5,0,1)
    color=over(color,plate,alpha*.93)
    shadow=np.exp(-np.square((v-rim-.035)/.049))*m
    color=over(color,np.full_like(color,(87,4,3)),shadow*.81)
    # Long uneven highlights on the upper petals, and short curved creases.
    light=np.zeros_like(v)
    for x,y,dx,dy,tilt in [
      (-.66,-.43,.04,.19,.48),(-.58,-.51,.06,.16,.25),(-.33,-.68,.034,.16,.42),
      (-.23,-.71,.048,.19,.28),(.01,-.78,.055,.11,.02),(.27,-.60,.04,.22,-.38),
      (.59,-.47,.04,.21,-.45),(.73,-.14,.04,.21,-.71),(-.65,.31,.043,.11,-.95),
      (-.38,.62,.036,.13,-.45),(.34,.62,.05,.18,.66)]:
        light+=np.exp(-np.square((u-x-tilt*(v-y)+.018*grain)/dx)-np.square((v-y)/dy))
    lit=np.uint8(np.clip(color.astype('f')+light[:,:,None]*[43.,18.,5.],0,255))
    return lit

def cobalt(a,s):
    """Short, dense blue flowers obscure part of the taller stalks."""
    g=rng(1757)
    for x,y,rx,ry,r,c,d in [
        (89,213,10,46,5,'0e3a72',23),(87,263,13,24,7,'0e4984',17),
        (147,228,12,31,8,'132169',17),(143,288,20,38,9,'103c78',20),
        (124,313,9,25,7,'0e4981',11),(177,331,10,32,8,'12317a',20),
        (177,381,12,21,9,'102e6a',10),(108,363,13,30,8,'112d6b',17),
        (94,404,17,19,8,'0c4389',12),(65,427,11,20,8,'0b4679',10),
        (85,489,18,30,9,'12306c',17),(91,526,24,26,10,'0c407b',21),
        (78,557,22,12,8,'0e3972',11),(52,486,10,21,7,'114779',8),
        (591,333,22,38,9,'102d78',28),(578,387,9,13,9,'093b78',8),
        (626,304,11,41,10,'0e397c',20),(636,354,9,24,10,'10306c',17),
        (653,286,13,16,7,'0d4482',12),(618,240,9,27,6,'12336d',11)]:
        for j in range(d):
            theta=g.uniform(0,math.tau)
            f=g.uniform(.15,1.24)
            xx=x+math.cos(theta)*rx*f
            yy=y+math.sin(theta)*ry*f
            q=g.uniform(.54,1.15)*r
            shade=grade(c,g.normal(0,6),[0,0,g.normal(0,7)])
            floret(a,s,g,xx,yy,q,shade,
                   g.choice(['233b5b','27305a','263353','562f3e','8b421f']),
                   g.choice(['af6c4d','756772','34698d','8a7c90']))

def terrace(a,s):
    """Loose hairline washes between the far rows of poppies."""
    g=rng(1722)
    plane=a.copy()
    for x0,x1,y0,y1,wide,c in [
        (169,341,234,248,3.7,'a96630'),(235,366,241,244,1.8,'bf7031'),
        (249,390,246,248,2.1,'945e3e'),(259,393,249,251,1.6,'b76425'),
        (290,402,254,251,3.2,'c95916'),(371,469,253,245,2.4,'ae4a20'),
        (389,473,251,245,1.1,'735845'),(433,522,247,239,3.6,'255f79'),
        (495,586,237,223,2.2,'8a522c'),(192,317,246,262,4.3,'bb3810'),
        (199,321,249,269,4.4,'dd3706'),(298,360,265,267,3.5,'bf440d'),
        (243,324,253,258,2.2,'325661'),(255,343,255,263,2.1,'4a554d'),
        (278,363,268,278,3.5,'c5380e'),(286,342,273,280,2.2,'aa371d'),
        (348,389,261,258,3.6,'ba4b16'),(346,396,269,265,3.2,'3b5962'),
        (345,411,272,269,2.1,'1d5169'),(406,482,269,259,2.9,'d24a10'),
        (410,529,275,251,5.5,'c53c09'),(431,570,283,257,4.3,'be2b06'),
        (436,572,289,261,2.6,'b02404'),(427,511,291,273,2.4,'1f514e'),
        (431,526,296,276,2.,'b6310a')]:
        p=[]
        for x in range(x0,x1,3):
            y=y0+(y1-y0)*(x-x0)/(x1-x0)+math.sin(x/16.)*.77+g.normal(0,.55)
            p.append((x,y))
        path(plane,p,hue(c),wide,s)
        for x,y in p:
            if g.random()<.21:continue
            daub(plane,s,x+g.uniform(-3,3),y+g.uniform(-wide,wide),
                 g.uniform(.29,4.15),g.uniform(.31,1.37),g.uniform(-17,17),
                 grade(c,g.normal(0,12),g.normal(0,[11,7,6])))
    a[:]=over(a,plane,.76)
    # Discrete small red, gilt, turquoise and rust-colored flowers. Their
    # changing scale is most visible at the sides of the actor's head.
    for x,y,w,h,count,palette in [
        (268,280,42,12,86,['d44705','ca2f06','b9311d','426553','186179','a75910']),
        (465,274,55,16,109,['bc2905','d24a07','cc300c','1e564e','c42809']),
        (250,312,53,28,104,['b7240e','c8480c','0e5e70','18516a','bd2312','aa4428']),
        (471,308,49,27,84,['c22804','bd2004','0c5471','5d5b27','8b3424']),
        (266,355,40,38,99,['c85408','b72006','0c5271','16566a','37613b']),
        (471,355,44,35,101,['bc2106','bb3311','1e5534','2a4c48','d45806'])]:
        for j in range(count):
            ox=x+g.uniform(-w,w);oy=y+g.uniform(-h,h)
            r=g.uniform(.51,1.17)*(.031*(oy-250)+1.25)
            pigment=g.choice(palette)
            for _ in range(5):
                daub(a,s,ox+g.normal(0,r*.48),oy+g.normal(0,r*.38),
                     r*g.uniform(.42,.87),r*g.uniform(.29,.64),g.uniform(-10,10),
                     grade(pigment,g.normal(0,13)))
