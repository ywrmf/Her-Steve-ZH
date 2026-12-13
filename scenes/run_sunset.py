"""Amber sunset behind the broken up tree canopy.

Distant clouds, blue ridges, a cabin, a hedge and several strips of wheat
share a horizon, but move at individually adjustable rates. A second
projection of the canopy is selectively retained through the sky change.
"""
from .run_land import *
from .run_grove import grove

def stone_clouds(p,R,points,tones,step=1.):
    """A cluster of downward-lit horizontal cloud shelves."""
    base,halo,deep,light=tones
    for x,y,rx,ry in points:
        # Sub-cloud silhouettes, then several broken rims of light.
        p.oval(base,x,y,rx,ry)
        nc=max(5,round(rx*.38/step))
        for _ in range(nc):
            a=R.uniform(-math.pi,0)
            xx=x+.93*rx*math.cos(a)
            yy=y+ry*(.86*math.sin(a)+R.uniform(-.26,.12))
            rad=ry*R.uniform(.18,.59)
            ratio=R.uniform(.89,2.4)
            p.oval(halo,xx,yy-3*step,rad*ratio,rad)
            p.oval(base,xx,yy,rad*ratio*.99,rad*.96)
        for _ in range(nc*2):
            r=R.random();x1=x+R.uniform(-.93,.95)*rx
            y1=y+R.uniform(-.48,.92)*ry
            w=R.uniform(.13,.45)*rx
            h=step*R.uniform(.32,3.8)
            p.rectangle(deep if r<.48 else base,x1-w,y1-.5*h,x1+w,y1+.5*h)
        if light:
            clump(p,R,(base,light,light,halo),x+.42*rx,y+.34*ry,
                  rx*.66,ry*.63,int(nc*1.17),ry*.26,.40,.31*ry)

@lru_cache(1)
def sky():
    p=Plate(70,'224c85')
    x,y=p.coords()
    R=rng(6011)
    base=swatch(y,-46,'202949',41,'374c7d',137,'687eb1',218,'b599ad',277,'f9aa91',333,'ffa27a',381,'df8054')
    base=base+(p.noise(41,71)*3.1+p.noise(13,72)*1.7)[:,:,None]
    p.paint(base)
    stone_clouds(p,R,[(79,223,94,20),(113,211,32,19),(158,228,68,16),(230,248,49,13),
                      (524,278,65,13),(575,283,75,22),(649,254,73,32),(722,217,141,59)],
                 ('d38984','fea765','c87b79','ecad7f'))
    stone_clouds(p,R,[(293,178,51,13),(352,164,36,21),(374,137,33,23),(390,185,80,12),
                      (398,201,37,28),(421,224,60,17),(476,268,81,11)],
                 ('c28b94','ffba77','cb9096','f4b575'),.71)
    stone_clouds(p,R,[(98,304,40,30),(163,292,82,21),(235,284,55,16),(281,269,29,11),
                      (519,316,59,17),(594,307,61,34)],
                 ('ec9889','ffbd63','ec9583','faa879'),.81)
    p.line('fee67d',2,200,254,277,275,305,261,338,254)
    p.line('fff2b0',2,386,198,425,217,431,224,458,233,496,234)
    p.line('ffda82',2,424,249,476,257,524,278,566,295)
    g=rolloff(x,y,352,324,138,77)
    g2=rolloff(x,y,343,301,187,140)
    val=p.im.astype('f')
    val+=g[:,:,None]*np.float32([152,71,-3])
    val+=g2[:,:,None]*np.float32([14,23,-13])
    val+=rolloff(x,y,353,329,84,31)[:,:,None]*np.float32([130,95,102])
    a=np.hypot(x-357,y-325)
    val+=fade(a,42,35)[:,:,None]*np.float32([138,142,133])
    # Small shadows within the high clouds.
    val+=np.sin(y*.24+x*.06)[:,:,None]*1.7
    p.paint(val)
    return p.texture(2.5,1.5,.019,71,.67)

@lru_cache(1)
def ridges():
    p=Plate(80)
    # Two valleys of different depths meet behind the runners.
    p.polygon('627caa',-72,288,46,292,92,316,124,318,142,315,173,334,192,336,218,355,
              284,372,320,378,359,380,393,363,446,331,470,327,497,333,527,331,
              582,330,663,301,750,264,792,311,763,527,-43,518)
    p.polygon('265296',-65,251,110,312,126,328,142,316,157,326,172,326,202,350,220,361,
              247,371,276,386,309,397,369,415,461,358,498,331,549,354,579,341,
              605,328,642,304,688,275,716,279,780,226,798,488,-44,518)
    p.polygon('243f73',-31,295,112,334,168,348,204,369,230,394,271,393,347,427,
              458,398,535,364,598,335,669,317,732,307,775,327,796,514,-41,533)
    p.polygon('3977ae',-36,379,57,348,90,364,146,383,176,387,215,406,277,382,362,427,
              401,388,444,367,481,366,510,346,558,366,620,384,672,368,773,319,759,517,-33,528)
    p.polygon('538ec0',264,416,345,392,389,403,441,382,467,348,480,345,
              424,406,407,414,364,432,305,437)
    p.polygon('5885b0',422,410,452,389,479,379,504,346,491,375,465,392,457,403)
    R=rng(990)
    for _ in range(83):
        x=R.uniform(8,681); y=391+R.uniform(-19,39)
        if 261<x<394:continue
        w=R.uniform(3,30);h=R.uniform(-14,-2)
        if x<325:h=-h
        p.line(R.choice(['457fb0','5587b7','4678ac','5e93b6']),R.uniform(.8,2.4),x,y,x+w,y+h)
    # Sun-tinted edges on two ridges.
    p.branch('b3bb9c',428,402,3,440,388,4,458,382,2,465,386,2,487,374,1)
    p.branch('739dad',453,382,2,476,377,3,486,385,3,494,382,1)
    p.branch('cbcf8e',129,371,5,138,380,5,151,385,4,155,395,2)
    return p.texture(2.6,1.88,.075,712,.58)

def tuft(p,R,x,y,w,h,dark='172b2a',base='203a2e',mid='48613a',sunlit='b7af4b',rim=1,bright=1):
    """A group of stepped dark leaves with a light-catching edge."""
    p.oval(dark,x,y,w,h)
    shades=(dark,base,base,mid)
    clump(p,R,shades,x,y-h*.41,w,h*.72,22,h*.17,.95,.20*h)
    for _ in range(11):
        a=R.uniform(0,math.pi)
        i=x+math.cos(a)*w*.91
        j=y-math.sin(a)*h*.92
        r=h*R.uniform(.16,.41)
        p.oval(mid,i,j,r*1.16,r)
        p.oval(base,i-r*.13*rim,j+r*.26,r*1.12,r*.82)
        if R.random()<bright*.73:
            clump(p,R,(sunlit,sunlit,mid),i+rim*r*.38,j-r*.72,r,.51*r,5,max(.55,r*.28),.81,-rim*.29*r)

@lru_cache(1)
def hedgerow():
    p=Plate(90)
    R=rng(313)
    p.polygon('172d2e',-35,408,80,410,202,419,329,430,418,422,539,428,690,401,
              789,404,784,463,-28,459)
    shapes=[(-16,424,49,32),(32,418,33,23),(71,415,46,27),(114,421,32,19),
            (143,423,24,16),(172,426,29,13),(206,417,27,18),(224,429,26,14),
            (248,426,19,8),(305,425,18,14),(327,413,26,23),(358,415,23,28),
            (384,417,26,18),(407,423,19,14),(459,424,26,11),(502,426,16,8),
            (526,424,17,12),(671,418,43,17),(704,417,41,22),(756,402,52,33)]
    for x,y,w,h in shapes:
        tuft(p,R,x,y,w,h,'0d1f2c','153133','395944','becb6e',1 if x<358 else -1,.55)
    return p.texture(2.25,1.2,.068,818,.63)

@lru_cache(1)
def cabin():
    p=Plate(100)
    # Timber walls.
    p.polygon('221e32',528,396,670,376,688,399,688,435,527,435)
    p.polygon('7a423c',530,398,577,380,579,433,530,433)
    R=rng(420)
    for x in range(535,580,5):
        p.rectangle(R.choice(['4b3032','764039','54303a']),x,400,x+3,431)
    for x in range(580,686,5):
        p.rectangle(R.choice(['201e30','191b28','252234','242034']),x,398,x+2,430)
    # Two small lit windows and vertical corner posts.
    p.rectangle('311a25',534,404,557,431)
    p.rectangle('c66a43',536,406,551,426)
    p.rectangle('ef9557',539,406,548,424)
    p.rectangle('893c36',541,405,544,427)
    p.rectangle('e6885a',547,409,550,421)
    p.rectangle('27182b',561,402,576,431)
    p.rectangle('aa5035',565,404,575,423)
    p.rectangle('de7947',565,405,571,418)
    p.rectangle('a44831',574,395,580,435)
    p.rectangle('e57b48',576,400,578,428)
    p.rectangle('181727',613,407,632,434)
    p.rectangle('302538',615,409,626,434)
    p.rectangle('624246',618,408,620,433)
    p.rectangle('242336',645,407,669,426)
    p.rectangle('2f2633',669,407,673,432)
    p.line('4f2d38',2.,584,408,682,407)
    # Roof and the upper triangle at the front of the building.
    p.polygon('1d1c30',517,404,570,363,622,341,698,399,696,402,588,403,563,400,521,409)
    p.polygon('24223a',561,394,624,344,692,396)
    p.polygon('1c2037',577,391,624,347,680,391)
    p.polygon('211f35',596,390,623,359,659,392)
    p.polygon('8a393e',592,375,624,347,629,348,612,356)
    p.polygon('a4433f',517,400,575,363,623,342,560,399,513,406)
    p.polygon('e2643c',521,398,570,366,616,347,565,391,546,397)
    p.polygon('fa8c4b',525,398,559,378,600,357,559,388,541,398)
    for _ in range(108):
        u=R.uniform(0,1);v=R.uniform(0,1)
        a=mix((519,400),(562,394),u);b=mix((569,368),(624,342),u)
        x,y=mix(a,b,v)
        p.line(R.choice(['823537','cb4535','f5854b','db6945','ffa45f']),
               R.uniform(.7,2),x,y,x+R.uniform(1,4),y-R.uniform(1,4))
    p.line('592636',3,513,404,565,395,625,342)
    p.line('252033',4,566,396,689,395,699,399)
    p.line('4c3040',2,574,400,684,397)
    p.line('1a1727',3,624,341,698,397)
    p.line('b54a37',2,519,402,560,396,621,343)
    p.line('382035',3,526,404,528,435)
    p.line('eb9353',2,529,408,530,434)
    p.line('1b2033',5,686,400,687,434)
    p.line('41303d',2,614,404,613,435)
    return p.texture(1.8,.61,.061,110,.44)

def grass(p,R,x,y,k,base,light,flowers=(),bright=1):
    """A short fan of narrow brush strokes growing from one root."""
    a=R.uniform(-1,1)
    for phase in (-.78,-.25,.25,.82):
        u=k*(phase+R.uniform(-.22,.22)+a*.28)
        h=k*R.uniform(.66,1.28)
        w=k*.136
        c=light if R.random()<bright*.42 else base
        p.polygon(c,x-w,y,x+u*.21-w,y-h*.6,x+u,y-h,x+u*.38+w,y-h*.54,x+w,y)
        if flowers and R.random()<.17:
            p.oval(R.choice(flowers),x+u,y-h,k*.31,k*.18)
            p.rectangle(R.choice(flowers),x+u-k*.15,y-h-k*.26,x+u+k*.15,y-h-k*.12)

@lru_cache(1)
def wheat_field():
    p=Plate((270,236))
    x,y=p.coords()
    R=rng(101)
    row=y+np.sin(x*.0061)*2.9+.006*(x-300)
    n=p.noise((26,12),62)*.43+p.noise((5,9),63)*.62+p.noise((3,4),65)*.55
    back=swatch(row,432,'625e2b',436,'b3a13f',446,'958441',452,'cbb550',460,'797638',
               463,'c7af4c',474,'596238',478,'263f2e',483,'163432',487,'9d8d43',494,'697342',
               502,'344830',510,'35512b',519,'7a823d',525,'6b7c36',536,'29452b',546,'172f2d',
               561,'0a2227',571,'354b2a',588,'2a4828',603,'152c22',627,'0c2321',709,'08191d')
    glow=rolloff(x,y,335,432,256,118)
    back+=n[:,:,None]*np.float32([18,19,8])+glow[:,:,None]*np.float32([15,14,3])
    back*=1.-np.square(np.minimum(1.,np.abs(x-367)/412.))[:,:,None]*np.float32([.58,.42,.24])
    back[:,:,2]+=8
    p.paint(back,fade(y,431,435)+0*x)
    # Rows of backlit wheat increase in size and separation towards camera.
    for y0,k,cols,count in [
            (440,4,('897438','989451','d5bd54','717039'),760),
            (451,6,('c7ad47','c7b35a','f5df7e','918c34','768033'),610),
            (465,8,('405530','717839','b8ab46','d4bc5c'),440),
            (470,6,('405d38','284532','697337','918c49'),540),
            (491,10,('5f703e','adb050','daa94b','dfc672','707942'),486),
            (512,15,('3e582d','657634','213f2b','294036'),358),
            (524,12,('7e963e','c5ad58','a4a54f','788741','556a31'),405),
            (539,15,('48652d','3d632a','244428','1e412b','132f30'),341),
            (572,17,('18362c','1c4128','2b4e29','0c2b27'),240),
            (594,25,('2b4b20','214521','1a3a1b','71853e','597235'),236),
            (625,32,('193f20','32582b','0b2c23','122b24'),178),
            (676,44,('102421','152921','0a2121','21361c'),133)]:
        for _ in range(count):
            x0=R.uniform(-170,891)
            j=y0+R.normal(0,k*.32)-2.4*math.sin(x0*.006)-.006*(x0-300)
            c=vec(R.choice(cols))
            c*=1-min(1.,abs(x0-362)/408)**2*np.float32([.61,.4,.26])
            u=k*R.uniform(.12,.4)
            p.oval(c,x0,j,u,R.uniform(.19,.47)*k,int(R.uniform(-23,23)))
    # A dirt path in warm light with scattered reed shadows.
    u=(x-364.)/(np.maximum(y-432,0)*.78+4.)
    z=p.noise((36,15),85)*.54+p.noise((13,6),86)*.42+p.noise((5,3),87)*.23
    width=.92+n*.063+p.noise(27,99)*.089
    field=swatch(y,427,'f9c777',467,'d39359',509,'976a49',545,'75503c',
           566,'8b5540',604,'714544',638,'51383e',677,'392e36',732,'2c2630')
    field=field+z[:,:,None]*np.float32([45,28,14])
    field-=limit(np.square(u*.93))[:,:,None]*np.float32([36,17,-4])
    field+=.67*np.maximum(0,z+.07)[:,:,None]*rolloff(x,y,369,553,84,164)[:,:,None]*np.float32([78,66,37])
    shade=fade(np.abs(u),width-.06,width+.07)
    p.paint(field,(1.-shade)*fade(y,431,435))
    for _ in range(163):
        yy=R.uniform(443,788)
        w0=(yy-429)*.12
        xx=364+R.uniform(-4.1,4.1)*w0
        w=R.uniform(.3,1.4)*w0
        c=('e08f60','ffc56f','923f39','644041') if yy<557 else ('312830','181e28','371e2b','573538','8a5434','583b39')
        if abs(xx-364)<w0*1.52:c=('d39b69','d78a58','e5bb6b','91503a','a96143')
        p.oval(R.choice(c),xx,yy,w*.67,R.uniform(.05,.18)*w,int(R.uniform(-23,23)))
    return p.texture(2.37,1.07,.046,604,.57)

@lru_cache(1)
def fore_wheat():
    p=Plate((260,198))
    R=rng(141)
    for side in [-1,1]:
        for sy,k,qty,dark,bright in [
                (503,7,81,'344435','9da653'),(536,11,105,'1a302a','6e8b37'),
                (551,15,85,'243825','597436'),(578,19,74,'0f2c2a','345629'),
                (599,24,83,'0f3328','749243'),(619,29,59,'183a23','477232'),
                (661,37,52,'0b2b21','345222'),(695,38,55,'071e21','234724'),
                (736,51,48,'0a1e21','183321'),(790,64,56,'0a1d1f','12301c')]:
            for _ in range(qty):
                x=365+side*(R.uniform(.64,1.)*(sy-433)+R.uniform(-10,441))
                if x<-149 or x>869:continue
                y=sy+R.normal(0,k*.36)
                grass(p,R,x,y,k*R.uniform(.54,1.33),dark,bright,bright=.71)
    return p.texture(2.41,1.18,.09,931,.46)

def sunset(t,s):
    u=t-2274
    x,y=kf(t,[[2267,-4.4,.77],[2271,-2.,.27],[2273,-1.8,.26],[2274,0.,0.],
              [2275,1.6,.13],[2276,.4,-.1],[2277,1.,.05],[2279,1.33,1.29],[2292,2,0]])
    p=camera(1+u*.0014,x*.57,y*.6,0,(357,427))
    dst=sky().view(p,s)
    for layer,z in [(ridges,.0017),(hedgerow,.00206),(cabin,.00269)]:
        dst=under(dst,layer().view(camera(1+u*z,x,y,0,(357,427)),s))
    m=camera(1+u*.0034,x,y,u*.000127,(363,422))
    dst=under(dst,wheat_field().view(m,s))
    m=camera(1+u*.0039,x,y,u*.00014,(363,422))
    dst=under(dst,fore_wheat().view(m,s))
    return dst

@lru_cache(1)
def _top():
    x,y=np.ogrid[.5:720:1,.5:720:1][::-1]
    x=x.astype('f');y=y.astype('f')
    edge=hline(x,(0,467,75,447,127,394,172,322,246,306,297,245,346,202,425,247,496,297,
                  547,324,594,337,651,364,688,420,720,451))
    cap=fade(y-edge,51,-66)
    main=fade(y-edge,21,-2)
    return x,y,cap,main

@lru_cache(1)
def portal():
    """Second camera, with hand-placed limbs from the same avenue around
    the opening in the trees. Dappled lighting changes from green to orange."""
    p=Plate(110)
    x,y=p.coords()
    edge=hline(x,(-30,490,66,475,127,416,161,318,183,330,229,305,264,273,329,243,
                  373,222,425,247,481,282,542,311,571,327,621,347,659,373,713,407,745,461))
    n=p.noise(37,921)*.76+p.noise(14,922)*.65+p.noise(5,923)*.33
    v=rolloff(x,y,316,341,248,242)*.65+rolloff(x,y,326,191,237,151)*.33
    v+=n*.103+p.noise(63,812)*.074
    v+=.22*fade(y,edge-49,edge+17)
    v-=.16*fade(x,151,40)+.19*fade(x,524,700)
    im=swatch(v,0,'131b24',.15,'1d3031',.34,'264833',.48,'366940',
              .58,'47894a',.74,'64b059',.88,'97ce81',1,'e3e17e')
    hole=fade(p.noise(28,181)*.63+p.noise(10,901)*.43+n*.35,.48,1.13)
    a=fade(y-edge-n*4,24,-7)*(1.-hole*.72)
    a*=1.-rolloff(x,y,437,180,52,133)*.61
    a*=1.-rolloff(x,y,550,43,73,72)*.63
    a*=1.-rolloff(x,y,232,28,52,21)*.32
    a*=1.-rolloff(x,y,122,245,58,94)*.29
    a*=1.-fade(y,318,402)*.61
    p.paint(im,a)
    R=rng(290)
    for _ in range(48):
        xx=R.uniform(71,645);yy=R.uniform(-20,241)
        w=R.uniform(8,35)
        hues=('96865b','d19451','f1b04d') if xx>151 and xx<480 else ('898651','967c46','d2a552')
        clump(p,R,hues,xx,yy,w,w*.45,7,w*.156,.86,w*R.uniform(-.7,.71))
    for xx,yy in [(249,53),(275,113),(290,129),(303,147),(374,199),(397,212),
                  (407,231),(444,239),(472,264),(225,247),(164,279)]:
        clump(p,R,('fab562','ffcc56','fcd96d','f6bb63'),xx,yy,22,13,16,4,.92,9)
    # Left arch and supporting branches.
    p.branch('1c2a2c',-36,406,89,24,275,82,83,164,74,164,97,41,203,67,26,229,11,3)
    p.branch('162128',8,390,63,72,256,48,139,158,42,199,114,40,265,115,17,
             325,133,13,391,127,7,421,113,2)
    p.branch('19232c',121,150,18,155,115,12,210,102,16,238,86,4)
    p.branch('1d2c30',35,245,25,85,202,17,131,183,7)
    p.branch('17232a',19,247,36,39,139,27,101,51,9,187,-55,3)
    p.branch('29383c',45,272,24,55,163,16,96,97,7,153,-51,3)
    p.branch('182126',85,187,36,109,123,25,124,59,22,134,-19,10)
    p.branch('17232b',121,381,43,122,305,37,157,230,25,205,193,17,254,174,12,
             294,159,10,356,164,8,378,149,2)
    p.branch('15232d',145,309,24,142,255,18,129,197,6,136,144,4)
    p.branch('263236',153,355,18,152,298,14,168,272,9,206,253,8,272,240,7,303,206,3)
    p.branch('354139',153,312,10,176,270,9,220,263,7,269,236,4)
    p.branch('1f2e31',165,266,8,223,253,8,273,238,7,309,208,3)
    p.branch('283233',26,267,21,47,188,12,82,130,9,89,82,3)
    p.branch('17222a',61,250,17,90,218,11,135,206,5,159,187,3)
    p.branch('223337',17,334,17,31,283,9,61,220,5)
    p.branch('162328',29,401,52,72,289,31,99,234,9)
    p.branch('2b413b',109,392,27,103,336,24,118,245,13,141,215,4)
    p.branch('253237',41,377,38,64,318,30,70,263,9)
    # Right fork and a thinner diagonal in front of it.
    p.branch('17262c',682,389,72,651,315,55,636,218,52,656,104,37,661,-12,19)
    p.branch('1f3032',619,340,33,621,303,43,608,220,29,617,191,18,621,115,4)
    p.branch('16262d',594,306,21,572,256,29,561,206,28,509,171,19,
             469,121,12,421,92,10,378,89,6,352,79,2)
    p.branch('1e332f',561,206,21,582,176,20,620,140,10,649,109,3)
    p.branch('1c2d31',604,293,23,567,237,24,534,187,14,501,177,8,440,125,4)
    p.branch('203737',550,287,10,516,260,7,481,224,5,448,196,3)
    p.branch('213434',598,324,27,564,285,17,536,266,9,508,255,3)
    p.branch('14222c',722,265,38,666,136,33,638,60,17,600,2,4)
    p.branch('1d2b2d',535,169,16,513,82,9,498,61,2)
    p.branch('203239',501,197,9,463,146,7,424,130,6,401,102,2)
    # Light falling on bark in the center and aerial haze on distant wood.
    xx,yy=p.coords()
    add=rolloff(xx,yy,349,322,204,167)*.82+rolloff(xx,yy,367,146,268,111)*.33
    add+=rolloff(xx,yy,30,279,91,157)*.14
    im=p.im[:,:,:3].astype('f')
    a=(p.im[:,:,3:4]/255.).astype('f')
    im+=a*add[:,:,None]*np.float32([43,52,31])
    p.im[:,:,:3]=np.uint8(limit(im/255.)*255)
    return p.texture(3.5,2.71,.079,86,.52)

def upper(dst,t,s,cell):
    u=t-2267
    z=line(t,2267,0,2270,.066,2274,.139,2278,.239,2282,.32,2286,.412)
    P=camera(1+z,-u*.45,-u*.25,0,(352,418),-.0004*u,.997)
    portal_im=portal().view(P,1)
    off=(round(2+u*.41),round(4+u*1.2))
    rough=pixel(portal_im,cell,1,cv.INTER_LINEAR,offset=off)
    rough=over(rough,pixel(portal_im,cell,1,cv.INTER_AREA,offset=off),.35)
    rough=over(portal_im,rough,line(t,2267,.34,2270,.41,2272,.74,2275,.84,2279,.96))
    rough=blur(rough,line(t,2267,.7,2271,.87,2274,1.28,2279,2.16,2285,3.31))
    x,y,cap,main=_top()
    # The aperture opens asymmetrically as the apparent pixel size increases.
    q=1.-rolloff(x,y,458,201,87,133)*ramp(t,2268,2279)*.76
    q*=1.-rolloff(x,y,340,267,151,128)*.08
    q*=fade(y,485,397)
    q*=line(t,2267,1.,2271,.99,2277,.96,2279,.93,2280,.87,2282,.62,2284,.25,2286,0.)
    q=mask8(q)
    return under(dst,size(rough,720*s),size(q,720*s))


def leaves(dst,t,s):
    if t>=2286:return dst
    q=line(t,2267,3.7,2270,5.,2271,9.,2272,13.,2273,19.,2274,24.,2275,29.,
           2277,37.,2279,42.,2283,43.,2286,49.)
    dst=upper(dst,t,s,q)
    if t>=2280:return dst
    # The illuminated bank of grass from the last camera also persists,
    # growing coarser before it disappears into the wheat.
    x,y,cap,main=_top()
    delta=max(0.,t-2268.)
    g=grove(t,1)
    g=shift(g,-delta*4.4,-delta*5.1,cv.BORDER_REPLICATE)
    g=pixel(g,q,1,cv.INTER_LINEAR,offset=(2,4))
    gg=cv.extractChannel(g,1).astype('f')
    w=fade(y,399,432)*fade(y,518,456)+0*x
    w*=fade(x,205,65)*.78+fade(x,566,703)*.55
    v=swatch(gg,13,'17322c',70,'385335',187,'887e43',224,'ad913c')
    if t<2280:
        low=fade(y,411,503)*line(t,2267,.92,2274,1.,2275,.94,2276,.69,2277,.18,2278,.04,2279,0.)
        green=fade(gg,102,193)
        field=swatch(gg,0,'101929',35,'142726',67,'28582f',124,'72892e',
                     181,'aebb39',218,'edcf3b',255,'ffe970')
        warm=rolloff(x,y,396,666,236,122)[:,:,None]*fade(y,559,668)[:,:,None]
        field+=warm*np.float32([56,-132,8])
        cc=fade(y,452,541)[:,:,None]
        v=v*(1-cc)+field*cc
        ga=low*(.27+green*.52)
        ga*=1.-.55*rolloff(x,y,124,632,89,122)
        ga*=1.-.35*rolloff(x,y,65,537,140,51)
        ga*=1.-.43*rolloff(x,y,625,629,129,79)
        w=np.maximum(ga,w)
        stem=fade(gg,115,197)*fade(y,322,376)*fade(y,559,410)*fade(x,509,542)
        stem*=fade(t,2279,2273.8)*(1.-fade(x,675,774))
        w=np.maximum(w,stem*.52)
        v=v*(1-stem[:,:,None])+np.float32([226,62,31])*stem[:,:,None]
        glow=rolloff(x,y,326,588,142,40)*green
        v+=glow[:,:,None]*np.float32([18,3,8])
    top=np.uint8(np.clip(v,0,255))
    mask=mask8(w)
    return over(dst,size(top,720*s),size(mask,720*s))

def cabin_scene(t,s):
    return leaves(sunset(t,s),t,s)
