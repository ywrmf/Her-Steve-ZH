"""The canopy around 'found', and the successive layers left over the cabin.

The key view is at 2259. A camera dolly goes through four depths of branches,
a floor carrying projected light and two banks of ferns.
"""
from .run_land import *

# n, dolly, truck, vertical, bank
_MOVE=[
    [2245,-.70,-5,21,-.002],[2249,-.531,-5,17,-.003],[2251,-.406,-4,11,-.004],
    [2252,-.355,-6,9,-.003],[2253,-.301,-9,6,-.003],[2254,-.25,-5,4,-.001],
    [2255,-.195,-4,0,0],[2256,-.143,11,0,-.005],[2257,-.09,-6.3,2.7,-.004],
    [2258,-.036,-1.,.4,-.002],[2259,0,0,0,0],[2260,.039,.15,-.4,.0006],
    [2261,.093,.15,-.6,.002],[2262,.133,.31,-.5,.003],[2263,.154,.8,-.63,.002],
    [2264,.171,.5,-.75,.002],[2265,.202,.3,-.82,.003],[2266,.242,-.28,-1.3,.0035],
    [2267,.27,-.62,-1.9,.004],[2270,.347,-1.73,-2.8,.005],[2273,.43,-1.8,-2.7,.005],
    [2276,.50,-2.,-3.,.005],[2279,.551,-2,-3,.005],[2286,.635,-2,-3,.005]]

def drive(t):
    z=math.floor(t) if math.ceil(t) in (2253,2256,2257) else t
    return kf(z,_MOVE)

def _drive(D,scale,ground=False):
    z,x,y,theta=D
    if ground:
        # The path goes behind the bushes. Horizontal patches lower down
        # the picture grow and pass the heels more quickly than the horizon.
        return camera(1,x,y,z*scale/228.,(350,439),theta)
    return camera(1/(1-z*scale),x,y,0,(350,440),theta)

@lru_cache(1)
def backlight():
    p=Plate(175,'132324')
    x,y=p.coords()
    d=np.sqrt(np.square((x-367.)/178)+np.square(np.maximum(0.,441-y)/173))
    n=p.noise(49,80)*.66+p.noise(13,87)*.44+p.noise(4,82)*.26
    a=d+.047*n
    im=swatch(a,0,'e6ec9e',.41,'dddc8c',.65,'9ba460',.79,'647856',.99,'364f47',
               1.19,'1b2d24',1.55,'0d1715')
    # Distant sun breaking through two openings in the tree cover.
    im+=rolloff(x,y,364,329,66,29)[:,:,None]*np.float32([131,131,149])
    im+=rolloff(x,y,391,359,84,57)[:,:,None]*np.float32([42,39,41])
    im+=n[:,:,None]*np.float32([4,5,4])
    p.paint(im)
    R=rng(968)
    for side in [-1,1]:
        for i in range(6):
            dx=side*(79+17*i+R.uniform(-7,6))
            l=R.uniform(3,12)
            c='819a6e' if side<0 else 'ebd977'
            if i>=3:c='445940' if side<0 else 'c1ab5e'
            p.branch(c,352+dx,514,l*1.2,355+dx,401,l,356+dx*.91,362,l*.72,
                     361+dx*.74,337,l*.55,362+dx*.48,308,1)
    halo=rolloff(x,y,351,382,126,106)*.82+rolloff(x,y,362,324,78,34)*.24
    p.paint(im,limit(halo))
    return p.texture(3.5,2.1,.018,65)

def _crown(p,depth,r0,limit_y,apex,xx,yy,seed):
    x,y=p.coords()
    n0=p.noise(38,seed+5)
    n1=p.noise(14,seed+14)
    n2=p.noise(5,seed+18)
    q=(x-354.)/xx
    ceiling=apex+np.square(q)*yy+r0*(n0*.62+n1*.44+n2*.38)
    if depth==0:
        # Break up the rim of light in the innermost foliage.
        ceiling+=21*rolloff(x,y,415,281,37,52)
    a=fade(y-ceiling,2,-6)*fade(y-limit_y,12,-15)
    ridges=p.noise(26,seed+4)*.48+p.noise(11,seed+2)*.4+p.noise(5,seed+1)*.23
    rim=limit(1-(ceiling-y)/119.)*fade(limit_y-y,0,105)
    bright=(.518-.118*depth)+ridges*.188+rim*.065
    bright-=np.abs(x-361)/1138
    light=p.noise(24,seed+73)*.58+n1*.18+n2*.44
    fleck=fade(light,.75,1.18)*rng(seed).uniform(.4,1,light.shape).astype('f')
    f=limit(bright+fleck*.43)
    im=swatch(f,0,'091215',.25,'14211c',.41,'1d3a21',.53,'3b5d27',.65,'4b7936',
              .72,'83a043',.79,'b8c943',.87,'e4e45c',1,'fbf98c')
    if depth==0:
        m=rolloff(x,y,362,276,120,65)[:,:,None]
        im+=m*np.float32([34,36,25])
    p.paint(im,a)
    return p

def _leaf(rng_,p,x,y,r,hot=True):
    clump(p,rng_,('1d3820','284923','395c2c','416830'),x,y,r,.47*r,21,.28*r,1.1,
          .13*r)
    if hot:
        clump(p,rng_,('7c9526','bcc53e','c4c345','dedf64'),x+.19*r,y+.47*r,
              r*.61,r*.25,8,r*.122,1.14,.18*r)

@lru_cache(1)
def rear():
    p=Plate(164)
    _crown(p,0,8.,387.,264.,163.,92.,172)
    # Slender trees behind the main arch.
    p.branch('3f5b50',209,505,20,211,413,17,223,354,14,237,319,9,255,301,4,293,282,3)
    p.branch('253e36',194,496,13,192,409,10,197,359,10,224,293,6,289,244,3)
    p.branch('537463',245,495,16,243,435,20,252,368,12,277,332,4,297,307,2)
    p.branch('4c6c55',218,514,5,219,407,9,228,355,7,263,292,3)
    p.branch('5e835b',242,492,8,243,408,9,258,346,5,287,305,2)
    p.branch('375048',197,408,8,225,362,9,248,326,4,294,301,2)
    p.branch('f9df71',499,503,12,497,426,11,489,386,9,478,363,3)
    p.branch('a39850',509,496,10,505,447,9,494,401,6)
    p.branch('f2db70',520,503,12,525,443,15,518,415,7,519,387,9,492,351,5)
    p.branch('655d39',534,496,14,535,444,11,538,418,8,517,373,8,479,328,4)
    p.branch('f8ce61',543,496,15,544,441,13,547,396,7,523,347,7,493,321,3)
    p.branch('52533b',554,509,14,552,454,13,560,407,14,545,373,7)
    p.branch('9e8441',566,503,14,564,427,12,560,394,5)
    p.branch('386133',514,410,14,482,365,8,473,344,4)
    R=rng(113)
    for x,y,r in [(245,277,14),(274,304,9),(385,238,18),(406,254,18),(445,285,14),
                  (471,319,13),(182,394,21),(192,419,7),(511,380,12)]:
        _leaf(R,p,x,y,r)
    return p.texture(3.7,2.7,.065,111,.52)

@lru_cache(1)
def arch():
    p=Plate(180)
    _crown(p,1,16,345,195,188,92,281)
    # The boughs overlap each other rather than forming a solid silhouette.
    p.branch('151f20',157,516,68,151,416,61,157,326,54,180,267,31,192,240,24,
             229,205,20,274,188,14,346,186,7,379,174,2)
    p.branch('1d2929',179,480,31,167,419,38,169,342,30,190,290,17,209,257,11,
             238,226,9,267,212,3)
    p.branch('1e3127',185,369,16,193,319,13,215,292,12,241,270,6,278,263,5,
             314,234,3)
    p.branch('0b181a',178,376,13,192,313,12,225,272,8,250,267,9,283,256,6,312,237,1)
    p.branch('142426',195,353,11,186,305,10,185,267,8,152,197,2)
    p.branch('0a1618',576,510,52,572,383,49,550,325,44,523,280,37,482,220,27,
             448,194,24,398,170,13,366,160,6,319,164,3)
    p.branch('1c272c',553,488,29,556,408,30,536,327,27,496,257,17,471,225,9,
             430,186,7)
    p.branch('1b292b',566,432,20,576,340,21,591,235,14,593,162,4)
    p.branch('101c1e',551,342,17,514,315,13,489,297,10,451,260,4)
    p.branch('162228',534,308,19,520,277,13,552,236,10,574,212,3)
    p.branch('203332',498,270,12,495,237,10,471,189,5,444,172,3)
    p.branch('0e1519',524,268,11,541,233,9,572,212,5)
    p.branch('151c19',202,247,13,262,210,13,312,201,11,356,204,6,398,193,2)
    p.branch('0c1215',268,231,6,296,207,5,325,201,3)
    p.branch('101a18',360,203,4,375,180,3)
    p.branch('111c1d',150,460,38,149,370,34,174,307,23,195,254,19,249,214,13,278,202,7,301,180,3)
    p.branch('162125',535,459,13,543,369,11,494,305,9,452,262,5)
    p.branch('293531',538,463,8,545,400,8,542,370,5,500,320,5)
    p.branch('5f5d38',547,475,12,547,451,14,549,424,6,548,399,2)
    p.branch('edc65d',540,478,8,543,453,5,544,396,4,534,371,2)
    p.branch('172428',555,365,12,520,297,15,489,273,6,455,254,4)
    R=rng(914)
    for x,y,r in [(188,254,9),(203,235,15),(196,270,15),(218,263,14),(239,244,12),
                  (257,258,12),(268,197,12),(289,198,6),(312,191,7),(337,185,7),
                  (387,200,12),(390,215,13),(428,226,18),(466,245,16),(483,206,12),
                  (519,223,11),(546,260,12),(505,264,14),(598,283,27),(142,203,25)]:
        _leaf(R,p,x,y,r,R.uniform()>.34)
    return p.texture(3.9,2.85,.074,711,.38)

@lru_cache(1)
def front():
    p=Plate(202)
    _crown(p,2,22.,250.,94.,195,92.,806)
    p.branch('101416',12,531,89,-9,337,122,-16,195,153,5,-50,162)
    p.branch('191e24',17,434,42,56,261,78,81,112,56,72,51,31,55,-27,24)
    p.branch('0f1115',-15,397,57,-2,248,94,27,77,122,19,-80,110)
    p.branch('232322',23,361,28,34,311,24,47,224,19,64,141,13,75,114,7)
    p.branch('6c632e',21,349,7,28,286,8,48,220,7,62,163,4)
    p.branch('e0c755',38,263,9,48,231,12,64,194,10,64,176,6)
    p.branch('161b1e',21,194,14,54,222,11,77,238,7)
    p.branch('14171a',70,541,92,76,382,87,108,213,103,126,153,77,185,91,59,
             205,34,50,258,-35,21)
    p.branch('12191c',123,470,41,134,366,45,157,263,42,181,220,40,
             218,153,28,251,123,20,284,105,17,332,100,9,361,85,5)
    p.branch('101618',64,466,15,67,363,18,74,275,16,105,194,11,129,157,8)
    p.branch('11191d',132,180,52,197,138,44,228,118,29,289,85,20,327,67,13,
             367,73,11,418,86,9,452,89,8,498,60,4)
    p.branch('0c1114',204,153,26,251,142,24,311,163,21,358,156,17,410,173,8,439,187,4)
    p.branch('0d1618',264,142,8,340,157,12,388,161,10,432,179,5)
    p.branch('10201a',266,132,7,317,137,11,344,125,4)
    p.branch('0b1413',127,175,33,138,139,27,154,85,20,149,28,15,153,-67,9)
    p.branch('111618',47,458,20,34,387,17,58,269,16,82,233,10)
    p.branch('1a2324',101,476,11,110,382,10,137,280,9,164,216,7,202,176,5)
    p.branch('1a2120',77,468,18,80,347,15,112,225,12,112,181,2)
    p.branch('0e1215',46,469,31,57,377,24,63,306,24,106,185,19,127,148,7)
    p.branch('232a28',113,453,9,117,341,9,127,295,4)
    p.branch('11191d',156,244,22,189,207,20,245,187,12,289,173,3)
    p.branch('0c1317',593,508,38,604,387,56,579,287,49,581,210,44,581,117,31)
    p.branch('433820',614,484,14,616,427,13,610,369,5)
    p.branch('b8833c',604,495,15,611,423,15,605,383,7)
    p.branch('df9f42',603,486,6,614,417,7,607,402,4)
    p.branch('131a19',663,507,104,651,386,96,617,291,76,601,238,63,567,174,50,
             537,111,32,499,42,20,479,-28,12)
    p.branch('1f1d18',746,503,108,733,390,111,704,301,119,621,138,146,555,4,90,480,-101,49)
    p.branch('111618',820,512,193,787,354,145,712,214,118,631,69,102,586,-80,70)
    p.branch('191c20',710,154,94,609,2,75,501,-72,44)
    # Orange sliver of backlight down the near trunk.
    p.branch('80562c',701,501,12,706,442,19,691,393,24,647,313,19,630,262,12,
             612,218,12,576,149,10,553,98,5,490,-14,4)
    p.branch('e7a43a',701,506,8,706,447,13,683,391,16,661,347,14,645,316,11,
             633,280,9,627,257,5)
    p.branch('b98638',606,210,6,582,169,7,564,116,5,557,98,3)
    p.branch('eed168',595,197,4,578,166,5,566,135,3)
    p.branch('161d1d',656,289,21,681,249,15,712,201,8,730,123,5)
    R=rng(221)
    for x,y,r in [(107,69,24),(118,57,27),(155,53,20),(180,46,15),(253,103,17),
                   (282,132,25),(310,102,26),(351,90,29),(389,108,19),(367,145,22),
                   (420,160,24),(448,174,20),(465,176,22),(508,141,24),(470,109,27),
                   (548,203,22),(573,190,21),(553,227,22),(525,97,14),(494,7,32)]:
        _leaf(R,p,x,y,r,R.uniform()>.18)
    # The conspicuous fork of yellow leaves between the two trunks.
    p.line('dbd448',7,569,207,648,237,689,264)
    colors=('a8b839','899e2f','dbd936','f3e83b','edd944','6a8b26')
    for x,y,r in [(595,207,15),(621,214,19),(645,224,24),(683,214,18),(698,190,12),
                  (675,238,28),(696,261,28),(716,248,26),(627,282,14)]:
        clump(p,R,colors,x,y,r,r*.91,28,r*.29,.86,.3*r)
    p.branch('e2d92c',582,207,6,615,214,9,647,228,17,671,246,8,688,258,5)
    p.circle('667f25',708,228,14)
    clump(p,R,('69802c','34482a','4a6d22','6a9129'),703,235,22,36,38,7,1)
    p.branch('eeea43',665,225,17,689,195,11,696,182,4)
    return p.texture(4.65,3.05,.088,147,.24)

@lru_cache(1)
def floor():
    p=Plate(220)
    x,y=p.coords()
    q=p.noise((85,13),192)*.7+p.noise((38,7),193)*.75+p.noise((12,3),194)*.54
    r=limit((y-495.)/230.)
    im=swatch(r,0,'fff5ad',.33,'f1d96c',1.,'eabf4a')
    im=im+q[:,:,None]*np.float32([9,11,8])
    im-=(np.square((x-368.)/205)*r*.3)[:,:,None]*np.float32([123,92,13])
    p.paint(im,fade(y,469,502)+0*x)
    # Thin shadows at the horizon, broad bands under the runners.
    p.polygon('a8a961',130,487,424,491,543,490,589,489,584,498,461,499,357,496,297,501,140,500)
    p.polygon('373b31',155,543,262,542,447,554,438,561,169,552)
    p.polygon('80804c',426,552,458,546,572,548,511,564)
    p.polygon('1c2325',-19,559,187,569,285,582,431,592,541,591,582,604,742,609,758,679,
              641,668,522,664,391,655,307,653,201,659,58,687,-58,675)
    p.polygon('393c3a',85,580,303,597,430,595,548,621,503,632,381,612,306,623,
              249,624,151,606)
    p.polygon('14191c',158,626,252,622,352,643,466,640,588,665,479,657,363,655,
              278,653,207,651)
    p.polygon('131819',143,620,228,627,292,633,331,644,423,659,537,678,576,682,507,681,389,661,284,653,152,648)
    p.polygon('25201a',437,655,516,666,631,679,624,687,494,675,449,664)
    p.polygon('28211d',117,661,186,670,299,700,399,728,642,811,616,829,355,752,
              241,708,153,698,29,698)
    p.polygon('231e1a',396,697,475,706,567,734,801,805,727,810,474,728)
    R=rng(526)
    for _ in range(107):
        y0=R.uniform(535,806);x0=R.uniform(160,618)
        if x0>285 and x0<420 and y0<721:continue
        w=R.uniform(4,42)
        c=R.choice(['514a31','d7b253','161515','2e241b','f7d65b'])
        p.rectangle(c,x0,y0,x0+w,y0+R.uniform(2,6))
    return p.texture(4.25,1.9,.067,930,.49)

def _bank(p,seed,upper,lower,top,shadow,scale=1.):
    """A fern bank follows a hand-defined contour. Leaf color depends on
    the crest, local branch density and patches of transmitted sunlight."""
    x,y=p.coords()
    n0=p.noise((32*scale,20*scale),seed)
    n1=p.noise((13*scale,8*scale),seed+1)
    n2=p.noise((5*scale,5*scale),seed+2)
    n=n0*.53+n1*.42+n2*.33
    edge=hline(x,upper)+n*13.*scale
    bottom=hline(x,lower)+n*7.*scale
    q=fade(y-edge,3,-2)
    inside=fade(y-bottom,3,-2)*(1-q)
    d=y-edge
    patch=limit(.53+.42*p.noise(39,seed+94)+n*.44)
    v=limit(1-d/(62*scale))+.16*n1+.15*n2
    v*=.78+.47*patch
    dark=swatch(limit(v),0,shadow,.28,'12261a',.46,'204027',.68,'315b2b',1,'487531')
    if top=='gold':
        mark=fade(.74+n*.39-d/(77.*scale),.36,.81)
        hi=swatch(limit(.39+patch*.52-d/(158*scale)+n*.25),0,'44622a',.32,'929d2b',
                  .5,'c4be2e',.74,'efe239',1.,'fbef5d')
    else:
        mark=fade(.34+n*.63-d/(100*scale),.54,.9)
        hi=swatch(limit(.23+patch*.45+n*.57),0,'335027',.4,'789b41',.62,'c1cd40',1,'eae961')
    im=dark+(hi-dark)*mark[:,:,None]
    p.paint(im,inside)
    return p

@lru_cache(1)
def hedge():
    p=Plate(191)
    R=rng(436)
    _bank(p,301,(-90,438,93,499,168,442,221,481,272,523,288,563,307,620,320,800),
          (-90,757,161,709,268,576,296,568,324,587),'lime','122720',.97)
    _bank(p,302,(-28,772,416,735,460,566,498,522,539,508,576,483,611,475,656,485,723,439,806,458),
          (388,571,464,582,513,590,594,595,771,654),'gold','152920',.92)
    _bank(p,304,(420,792,464,615,526,569,587,525,623,497,670,465,728,447),
          (405,567,522,612,590,623,700,661,835,671),'lime','102017',1.08)
    _bank(p,305,(-35,420,59,473,97,500,135,519,212,547,262,593,290,615,330,699),
          (0,683,145,651,212,629,262,604,295,616),'lime','0d1d14')
    _bank(p,306,(425,771,472,619,508,577,580,543,640,514,717,481,817,472),
          (391,487,478,608,541,624,622,650,732,671,801,699),'gold','102519',1.06)
    # Lit fronds describing the banks as the path narrows.
    for x,y,r in [(161,463,17),(189,494,23),(207,506,15),(174,502,19),(218,513,15),
                  (237,534,20),(249,542,11),(128,485,14),(136,503,17)]:
        _leaf(R,p,x,y,r)
    lit=('dde34f','bac138','e4de39','f2ee66','cdd541')
    for x,y,r in [(518,518,15),(547,506,14),(577,487,14),(598,478,12),(511,576,15),
                  (535,567,24),(574,551,27),(593,537,19),(647,509,24),(679,499,18),
                  (687,484,27),(643,537,23),(551,591,22),(721,470,25)]:
        clump(p,R,lit,x,y,r,r*.63,17,r*.211,1.11,-.44*r)
    p.branch('345829',516,550,8,553,531,12,589,508,9,620,485,3)
    p.branch('668434',529,540,7,547,529,5,560,524,2)
    p.branch('c1c73e',503,605,4,545,578,8,611,543,8,649,515,3)
    return p.texture(4.7,3.2,.071,341,.26)

@lru_cache(1)
def fern():
    p=Plate(207)
    R=rng(161)
    _bank(p,133,(-59,384,23,443,61,493,132,559,187,616,203,654,218,926),
          (-59,1090,150,994,198,685,220,696),'lime','07140f',1.42)
    _bank(p,137,(393,984,493,749,542,695,579,665,618,650,669,609,712,600,810,525),
          (0,1040,720,1010),'gold','0c180e',1.43)
    for _ in range(105):
        i=R.uniform(-84,196)
        y=591+max(0,i)*.35+R.uniform(-53,59)
        p.branch(R.choice(['0c1716','122a1b','1b2e16','223d20']),
                 i,y+R.uniform(4,64),R.uniform(2,6),i+R.uniform(-4,6),y,R.uniform(1,6))
    light=('d4d239','e6d93b','d7d642','e3da57','b9be3c')
    for x,y,r in [(16,437,8),(37,447,12),(52,488,8),(68,510,10),(76,546,8),(91,561,8),
                  (112,584,11),(138,611,10),(174,625,16),(120,555,10),(143,570,9)]:
        clump(p,R,light,x,y,r,r*.53,11,r*.34,1.04,.5*r)
    p.branch('d6cd34',69,545,3,109,583,4,144,610,6,166,620,5,184,639,5)
    p.branch('d7cf36',116,547,4,121,562,9,149,564,7,137,575,4,161,605,3)
    p.polygon('e1d038',125,560,153,560,148,568,136,576,131,569)
    for _ in range(26):
        i=R.uniform(538,765)
        y=692-(i-581)*.45+R.uniform(-30,55)
        p.branch(R.choice(['304f17','55752a','bbad26','acc532','dace36']),
                 i,y+37,8,i+R.uniform(-22,8),y,6)
    return p.texture(5.1,2.59,.086,98,.32)

def grove(t,s):
    d=drive(t)
    bg=backlight().view(_drive(d,.23),s)
    bg=under(bg,floor().view(_drive(d,1.176,True),s))
    for layer,z in [(rear,.39),(arch,.66),(front,.98),(hedge,.82),(fern,1.23)]:
        bg=under(bg,layer().view(_drive(d,z),s))
    # Light bloom around the clearing. Start dark as the last strip dissolves.
    high=np.uint8(np.clip((cv.cvtColor(bg,cv.COLOR_RGB2GRAY).astype('f')-123.)*1.85,0,255))
    light=blur(high,24*s)
    bg=cv.add(bg,tint(light,(23,23,17)))
    gain=line(t,2252,.96,2257,.97,2258,.92,2259,.947,2260,.97,2262,.998,2266,1.01,2267,.99)
    bg=grade(bg,gain)
    if t<2260:
        x,y=np.ogrid[:720:2,:720:2][::-1]
        # Remaining haze around the light as the last of the strips vanishes.
        m=rolloff(x,y,349,350,159,162)*line(t,2255,.43,2256,.39,2257,.32,
                                           2258,.13,2259,.028,2260,0.)
        bg=over(bg,frame(s,(35,42,53)),size(mask8(m),720*s))
        if t>2257:
            bg=grade(bg,1.,line(t,2257,13,2258,5,2259,2,2260,0))
    return bg

# Entrance of the new scenery. Each row drives the lower wash, then the left
# and right arcs of mist. The two sides of the avenue do not appear in unison.
_FOG=[
#  n     base_y height strength  left_y left_x right_y right_x  woods  tone
 [2244,  757, 116, .05, 723, 58, 756, 57, .00,180],
 [2245,  729, 106, .13, 665, 68, 730, 56, .00,182],
 [2246,  710, 116, .25, 625, 78, 678, 74, .00,185],
 [2247,  689, 114, .44, 569, 88, 602, 81, .00,190],
 [2248,  671, 112, .60, 538, 99, 521, 82, .00,198],
 [2249,  643, 111, .83, 486,101, 480,110, .00,208],
 [2250,  617, 103, .92, 411,108, 419,118, .00,213],
 [2251,  594, 101, .99, 373,118, 331,137, .02,217],
 [2252,  569, 102,1.00, 270,129, 217,154, .092,219],
 [2253,  541, 104,1.00, 171,145, 128,174, .265,218],
 [2254,  510, 113,1.00,  73,167,  89,201, .53,215],
 [2255,  461, 114,1.00,  39,201,  48,225, .79,214],
 [2256,  356, 142,1.00, -44,267, -58,272, .927,210],
 [2257,  235, 146,1.00, -85,285,-103,302, .953,206],
 [2258,   51, 140,1.00,-177,336,-187,342,1.00,205]]

@lru_cache(1)
def _fog_shapes():
    # A very soft wash and an uneven edge made of newly drawn foliage.
    x,y=np.ogrid[1:720:2,1:720:2][::-1]
    x=x.astype('f');y=y.astype('f')
    n=noise2d((360,360),14,844)+.76*noise2d((360,360),4,846)+.43*noise2d((360,360),2,848)
    limbL=fade(x-.21*np.maximum(275.-y,0),-31.,36.)
    rimL=x+.39*np.maximum(y-312.,0.)-n*2.3
    rimR=720.-x+.51*np.maximum(y-237.,0.)+n*2.8
    leaf=fade(y-hline(x,(0,466,51,472,108,492,166,485,245,542,376,602,489,556,547,511,616,487,685,432,720,464))-n*11,-5,6)
    return x,y,n,limbL,rimL,rimR,leaf

def mist(previous,t,s):
    if t<2244.5:return previous
    x,y,n,limbL,rimL,rimR,leaf=_fog_shapes()
    base,h,q,ly,lx,ry,rx,wood,gray=kf(t,_FOG)
    whitefloor=fade(y,base-h,base+h)
    left=fade(y,ly-110,ly+103)*fade(x,lx+55,lx-82)
    right=fade(y,ry-130,ry+106)*fade(720-x,rx+65,rx-95)
    shore=leaf*fade(t,2248,2251.6)*(.24+.76*fade(x,345,606))
    white=limit((whitefloor*.94+np.maximum(left,right)*.77+shore*.28)*q)
    if t>=2251:
        lift=fade(t,2250.9,2253.34)
        leftA=fade(y,ly-101,ly+70)*fade(rimL,lx+54,lx-21)*limbL
        rightA=fade(y,ry-124,ry+59)*fade(rimR,rx+38,rx+21)
        # The illuminated fork shows through well before the clearing.
        fork=fade(y,167,248)*fade(y,327,272)*fade(x,482,532)*fade(t,2251.2,2253.5)
        tight=fade(t,2251,2254)
        near=np.maximum(np.maximum(leftA,rightA),fork)
        white=np.maximum(white*(1-tight*.49),np.maximum(near,whitefloor)*lift)
        white=np.maximum(white,leaf*fade(t,2251.4,2254.4)*.94)
        white=limit(white+.34*fade(t,2253.7,2255)*np.maximum(left,right))
        if t>=2255:
            # By 2256 the branches cover the upper strips. A trace of 'found'
            # remains in the center, beneath the first green letter.
            cap=1.-rolloff(x,y,339,201,137,172)*line(t,2255,.76,2256,.24,2257,.06,2258,0.)
            white=np.maximum(white,cap*fade(t,2255,2256.1))
    white=np.maximum(white,fade(y,481,619)*fade(t,2246.8,2252.2)*.925)
    white=limit(white)
    tone=gray-17.+leaf*(7.+26.*fade(x,311,671))+13.*white-7.*fade(x,545,300)
    tone-=15.*fade(t,2251.,2253.7)*fade(y,445,125)
    tone-=25.*fade(t,2254.,2250.)*fade(x,443,658)
    veil=alpha3(np.uint8(np.clip(tone,0,251)))
    fog=size(veil,720*s)
    if t>=2251:
        scene=surface_blur(grove(t,s),s,1.65,.5)
        strength=wood-.104*fade(t,2252,2253)*fade(t,2256.5,2254)*fade(y,378,560)
        strength=strength-.063*fade(t,2252,2254)*fade(t,2257,2254)*fade(x,381,649)
        fog=over(fog,scene,size(mask8(limit(strength+0*x)),720*s))
    answer=over(previous,fog,size(mask8(white),720*s))
    if 2252<t<2258:
        # A short wash crossing the remaining word and both lit fern beds.
        amount=line(t,2252,0.,2253,.22,2254,.28,2255,.32,2256,.18,2257,.11,2258,0.)
        veil=rolloff(x,y,338,444,240,94)*.81+rolloff(x,y,532,566,293,121)*.98
        fadeout=fade(y,225,398)*.43+fade(y,509,641)*.21
        answer=over(answer,frame(s,(217,232,221)),size(mask8(limit(veil+fadeout)*amount),720*s))
    return answer
