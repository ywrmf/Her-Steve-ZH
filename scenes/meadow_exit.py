"""The black wash crosses the canvas. The orange clouds turn blue inside I."""
from curves import *
from .meadow_brush import glow,daub
from .meadow_echo import echo
from .meadow_canvas import composite
from .meadow_actor import actor

@lru_cache(1)
def _paper():
    # Geometry of the spreading water in canvas coordinates, not a video matte.
    y,x=np.mgrid[:360,:360].astype('f')*2.+1.
    dx=noise2d((360,360),9.8,342)*6.8+noise2d((360,360),3.7,812)*3.2
    dy=noise2d((360,360),8.2,131)*6.4+noise2d((360,360),3.,927)*3.9
    return x,y,dx,dy

def _ramp(t):
    f=np.clip(t,0.,1.)
    return f*f*(3.-2.*f)

@lru_cache(1)
def _fissures():
    """The first black cracks grow between painted clouds and flower stems.
    They open several frames before the individual clouds start to disappear.
    """
    pores=[
        ('M229 35 Q301 20 302 76 Q291 53 271 52 L248 61 Z',
         'M291 79 Q314 80 339 88 L350 74 L376 70 L397 84 L413 92 Q381 105 383 145 L370 155 Q346 132 327 169 Q302 130 269 151 Q272 131 298 124 Q309 113 291 79 Z',
         'M409 91 L452 63 L455 97 L431 98 Z'),
        ('M0 149 L69 149 L78 121 L105 115 Q84 145 104 160 L93 184 L105 207 L58 228 L37 205 L50 185 L32 161 Z',
         'M35 218 L115 212 L98 330 L68 387 L51 350 L31 306 L54 283 L65 237 Z',
         'M67 251 L97 266 L65 452 L19 448 L4 429 L55 419 L58 366 L80 351 Z'),
        ('M589 184 Q588 137 612 145 L642 163 L653 155 L673 178 L631 198 L619 185 Z',
         'M466 260 Q501 251 519 245 Q551 232 594 210 L607 218 L559 245 L507 261 Z',
         'M641 416 L694 428 L687 439 L661 435 Z'),
    ]
    # Vary the brush pressure along the fracture.
    x,y,dx,dy=_paper()
    out=[]
    for pp in pores:
        im=maskpath((720,720),pp,.5)
        c=cv.remap(im,(x+.51*dx-1)*.5,(y+.51*dy-1)*.5,cv.INTER_LINEAR)
        out.append(blur(c,1.12).astype('f')/255)
    return out

def wash(n,s):
    """Compose the hand-timed wet edges and the last protected puddles."""
    xu,yu,dx,dy=_paper()
    a=line(n,1792,.66,1803,.76,1809,.71,1815,.61,1820,.50,1825,.27,1827,.12)
    x=xu+a*dx;y=yu+a*dy
    def ellipse(cx,cy,rx,ry,theta=0.,soft=10.):
        if min(rx,ry)<.2:return np.zeros_like(x)
        if theta!=0:
            co,si=math.cos(math.radians(theta)),math.sin(math.radians(theta))
            U,V=(x-cx)*co+(y-cy)*si,(y-cy)*co-(x-cx)*si
        else:U,V=x-cx,y-cy
        q=(U/rx)**2+(V/ry)**2
        return _ramp(.5+(1.-q)*min(rx,ry)/max(soft,2.)*.35)
    def blot(cx,cy,rx,ry,start,stop,soft=9,theta=0):
        k=ramp(n,start,stop)
        return ellipse(cx,cy,rx*k,ry*k,theta,soft)*smooth(n,start,start+2.8)
    # Each crack deepens, then erodes an area on one side.
    top,west,east=_fissures()
    bridge=top*line(n,1794,0.,1796,.055,1799,.21,1802,.56,1805,.9,1808,1.,1813,1.,1817,0.)
    # Individual dark dabs remain narrow under the two side clusters.
    west_width=np.clip((106.-xu+dx*.65)/18.,0.,1.)
    west_width=np.where(yu>227,west_width,1.)
    blotches=[
        bridge,
        west*west_width*line(n,1797,0.,1800,.04,1803,.49,1806,.91,1808,1.),
        east*line(n,1798,0.,1800,.08,1803,.52,1806,.83,1810,1.),
        blot(330,121,61,26,1802,1810,10,-6),
        blot(254,54,59,22,1809,1816,10,-9),
        blot(127,114,68,42,1806,1813,11,-21),
        blot(106,306,94,177,1805,1813,12,4),
        blot(94,168,113,28,1805,1813,10,-1),
        blot(111,427,158,33,1805,1814,11,-1),
        blot(580,168,99,58,1805,1815,12,-8),
        blot(553,244,88,31,1805,1815,9,-18),
        blot(197,282,128,50,1807,1813,8,-12),
        blot(548,394,37,47,1809,1816,15,43),
    ]
    holes=np.maximum.reduce(blotches)
    # A soft-edged advancing mantle reveals the dark underpainting.
    outer=np.maximum(np.abs((xu-366)/350.),np.abs((yu-321)/369.))
    start=1811.-np.clip((outer-.48)*6.,0,4.5)
    start-=np.clip((yu-445)*.018,0.,4.)
    start+=dx*.12
    ambient=1.-_ramp(.5+(n-start)/7.)
    rim=1.-holes
    ambient*=1.-holes*smooth(n,1809,1814)
    # Shape the three banks of luminous cloud from the edges inwards.
    def keep(table,theta=0.,soft=10.):
        X,Y,R,T=kf(n,table)
        return ellipse(X,Y,R,T,theta,soft)
    sky=[
      keep([(1792,222,128,127,102),(1805,229,120,125,96),(1808,229,116,106,92),
            (1810,230,117,86,84),(1812,235,125,73,72),(1814,244,133,53,55),
            (1816,258,145,35,35),(1818,277,163,23,23),(1820,279,172,17,20),(1822,279,178,0,0)],-16),
      keep([(1795,452,129,136,96),(1808,452,129,133,95),(1811,460,136,110,89),
            (1813,457,142,97,82),(1815,451,151,75,69),(1817,436,155,58,63),
            (1819,412,155,37,62),(1821,399,167,24,40),(1823,389,179,9,16),(1825,376,188,0,0)],-14),
      keep([(1795,345,186,246,42),(1809,342,186,235,42),(1811,352,187,216,46),
            (1813,356,186,203,48),(1816,355,190,160,47),(1819,352,192,115,48),
            (1821,350,191,92,53),(1823,353,190,62,53),(1824,354,190,47,50),
            (1825,354,189,39,44),(1826,356,195,24,22),
            (1827,358,195,16,13),(1828,358,194,0,0)],1.,10.),
      keep([(1795,458,229,76,41),(1810,458,229,73,39),(1814,453,232,54,35),
            (1817,449,232,41,32),(1819,435,231,32,27),(1821,417,229,20,23),
            (1823,407,225,9,10),(1825,401,221,0,0)],-35,12),
    ]
    skylight=np.maximum.reduce(sky)
    skylight*=1.-bridge*smooth(n,1808,1814)
    spots=[
      # Remaining strip of poppies in the distance.
      keep([(1797,371,354,236,177),(1808,370,350,232,168),(1810,370,356,205,154),
            (1812,368,363,180,136),(1814,374,378,155,123),(1816,376,394,130,105),
            (1818,371,409,119,93),(1819,369,424,105,92),(1821,377,430,90,79),
            (1822,378,435,76,68),(1823,378,435,62,61),(1825,374,442,41,43),
            (1826,375,443,23,22),(1827,371,443,14,12),(1828,370,444,0,0)],-3,17),
      # Individual blooms disappear at different times.
      keep([(1793,119,477,71,58),(1806,119,477,66,56),(1809,143,477,44,37),
            (1812,166,464,15,8),(1813,167,459,0,0)],6),
      keep([(1793,196,561,64,53),(1812,196,561,60,48),(1815,211,556,39,39),
            (1817,216,563,22,27),(1819,224,570,0,0)],-13),
      keep([(1797,538,540,96,80),(1811,537,539,93,79),(1814,499,530,67,71),
            (1817,487,510,36,43),(1819,459,505,7,13),(1820,459,508,0,0)],22),
      keep([(1800,271,532,68,77),(1817,274,532,57,61),(1820,274,533,42,36),
            (1822,288,531,18,17),(1824,300,532,0,0)],6),
      keep([(1797,373,531,113,70),(1816,374,532,96,70),(1820,376,523,76,65),
            (1822,375,532,57,55),(1823,375,537,36,44),(1824,375,539,23,29),
            (1825,376,541,15,20),(1826,375,535,0,0)],13),
      keep([(1800,338,589,62,75),(1818,333,586,68,65),(1821,334,588,52,52),
            (1823,345,583,37,36),(1825,343,586,26,24),(1826,342,587,20,16),
            (1827,342,586,14,12),(1828,341,586,0,0)],-19),
      keep([(1799,416,644,98,90),(1817,415,647,87,82),(1820,397,643,75,56),
            (1821,392,633,59,35),(1822,385,628,51,21),(1823,380,624,43,18),
            (1824,375,628,22,19),(1825,373,627,13,12),(1826,381,633,0,0)],-42),
    ]
    alive=np.maximum.reduce(spots)
    alive=np.maximum(alive,skylight)
    alpha=np.maximum(ambient,alive)
    alpha*=1.-holes*(1.-smooth(n,1808,1814))
    def full(m):
        a=np.uint8(255*np.clip(m,0.,1.))
        return size(blur(a,line(n,1793,1.2,1808,1.42,1814,1.82,1821,2.64,1827,1.75)),720*s)
    return full(alpha),full(alive),full(skylight)

def window(n,s):
    x1,y1,x2,y2,l,r,y3,y4=kf(n,[
        (1808,281.4,159.1,472.3,223.3,345.2,409.1,603.6,667.2),
        (1810,281.0,158.7,472.4,222.9,345.2,409.2,604.7,668.2),
        (1815,280.2,157.1,473.,221.9,344.7,409.4,606.8,670.7),
        (1818,279.5,156.1,473.4,221.,344.4,409.5,608.1,672.5),
        (1821,278.7,154.8,474.,220.1,344.,409.6,609.7,674.3),
        (1824,277.8,153.1,474.8,219.3,343.6,409.8,611.4,676.4),
        (1827,276.9,151.2,475.5,218.,343.1,409.9,613.4,678.4),
        (1828,276.5,150.9,475.8,217.7,343.,410.,614.,679.1)])
    import zh
    aa=3
    a=frame(aa,0,channels=1)
    zh.center(a,'我',376*aa,402*aa,(y4-y1)*.75*aa,(y4-y1)*.79*aa)
    return blur(size(a,720*s,720*s,cv.INTER_AREA),.73*s)

def darken(painting,n,s):
    gate,alive,sky=wash(n,s)
    # Reveal the dark, blue-green ground before letting it fade separately.
    weak=echo(n,s)
    # Isolated marks on the lower-left spent flower.
    if 1798<n<1811:
        x,y,dx,dy=_paper()
        m=np.exp(-((x-144+dy*.45)/31.)**2-((y-631+.56*(x-144)+dx*.31)/10.)**2)
        a=line(n,1798,0.,1803,.49,1806,.79,1810,.22,1811,0.)
        gate=cv.multiply(gate,size(np.uint8(255*(1.-m*a)),720*s),scale=1/255.)
    washed=over(weak,painting,gate)
    return washed,(alive,sky)

@lru_cache(2)
def _glass(s):
    """Reflected sunset. Cyan horizontal light appears inside the serif,
    with a pale green cast across the figure in the stem.
    """
    w=gradient([(0,252,252,252),(145,30,144,243),(164,27,140,245),
          (176,32,150,241),(189,57,164,226),(199,73,150,209),
          (206,66,136,195),(211,88,140,190),(218,149,163,165),
          (225,111,175,213),(233,140,194,221),(242,243,247,244),
          (246,251,251,251),(720,251,251,251)],s,(220,720))
    for x,y,r,t,c,o in [
        (319,157,13,13,'fbffff',.97),(339,173,17,18,'0986ff',.93),
        (438,162,67,27,'6bb5cd',.76),(410,173,63,17,'76c2cd',.61),
        (440,174,34,15,'9fb6b6',.94),(463,192,28,38,'a3b4bc',.83),
        (449,214,61,15,'d7b9ab',.85),(417,208,79,7,'a9a194',.87),
        (383,182,55,11,'45b5e2',.73),(299,190,22,17,'68aad2',.60),
        (464,213,15,12,'f4c9cb',.95),(331,218,55,4,'cca89c',.49),
        # Flower colors behind the fading face.
        (380,348,57,54,'cee4ef',.92),(367,344,21,28,'8bcbed',.87),
        (392,345,20,22,'f2dac5',.83),(396,356,30,8,'ffe9d7',.97),
        (382,360,14,7,'fff0dc',1.),(366,372,30,14,'d6eddf',.9),
        (376,411,54,75,'c9e9ef',.94),(391,389,22,19,'90daf6',.91),
        (367,401,20,17,'81c2ea',.83),(364,426,22,17,'dbf2ea',.86),
        (398,445,29,21,'f8ceb0',.94),(407,428,17,15,'ffc8ab',.72),
        (368,443,29,19,'94e7d7',.87),(397,468,25,30,'7fedf2',.8),
        (378,481,34,16,'8bc6d4',.99),(357,488,24,12,'d8e3e3',.8),
        (380,501,19,11,'dcebd9',.81)]:
        glow(w,s,x-265,y,r,t,c,o,.92)
    return blur(w,1.94*s)

def letter_I(dst,bg,heads,buds,alive,n,s):
    """The actor, inverted sky and near heads clear at separate rates."""
    alive,sky=alive
    a=window(n,s)
    x0,x1=265*s,485*s
    cut=np.s_[:,x0:x1]
    w=np.full_like(bg,251)
    pane=shift(_glass(s),-.092*s*(n-1812),-.155*s*(n-1812),cv.BORDER_REPLICATE)
    # Blend the refracted pigment back into the animated sky above it.
    src=blur(bg[cut],2.9*s)
    tint=cv.transform(src,np.float32([[.96,0,0,-23],[0,.95,0,-16],[0,0,.94,-5]]))
    q=cv.subtract(np.full_like(src,251),tint)
    h=227*s
    pane[:h]=over(pane[:h],q[:h],.245)
    pale=line(n,1811,.03,1814,.13,1817,.23,1821,.105,1826,.03)
    hue=pane[295*s:398*s]
    hue[:]=over(hue,np.full_like(hue,250),pale)
    edge=250*s
    gate=alive[cut].copy()
    gate[:edge]=sky[cut][:edge]
    w[cut]=over(w[cut],pane,gate)
    # A warm lower serif, concentrated in the left corner.
    y=np.arange(720*s,dtype='f')/s
    side=np.linspace(1,.14,x1-x0,dtype='f')
    fade=(np.clip((y-489)/146,0.,1.)*line(n,1808,115,1817,222,1824,157,1828,93))[:,None]
    w[cut]=over(w[cut],np.full_like(w[cut],(244,221,203)),np.uint8(fade*side))
    actor_a=line(n,1808,1.,1812,.96,1813,.91,1814,.75,1815,.61,1816,.45,
                 1817,.33,1818,.23,1819,.12,1820,.06,1821,.03,1823,0.)
    if actor_a>0:
        u,v,body=actor(n,s)
        # Light passes over the figure from the crown down.
        yy=(np.arange(body.shape[0],dtype='f')+v+.5)/s
        top=line(n,1808,222,1813,222,1814,225,1815,228,1816,268,1817,310,1818,354,1820,404,1822,519)
        width=line(n,1812,2,1814,13,1815,18,1816,22,1818,27)
        gate=np.clip((yy-top+width*.5)/width,0.,1.)
        gate=np.repeat(np.uint8(gate[:,None]*actor_a*255),body.shape[1],axis=1)
        body=cv.multiply(body,cv.merge([gate]*4),scale=1/255.)
        roi=w[v:v+body.shape[0],u:u+body.shape[1]]
        roi[:]=composite(roi,body)
    # The bright red poppy crosses the lower bar, and a little orange bud
    # remains on both sides of the stem even when the field has gone.
    pat=np.s_[444*s:,x0:x1]
    after=composite(w[pat],heads[pat])
    w[pat]=over(w[pat],after,alive[pat])
    out=over(dst,w,a)
    pat=np.s_[442*s:,214*s:512*s]
    after=composite(out[pat],buds[pat])
    out[pat]=over(out[pat],after,alive[pat])
    return out
