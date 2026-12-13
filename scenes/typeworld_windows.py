"""Project six slices through the same row of broken, luminous hearts.

Coordinates inside a slice are 720 by 126. The camera track gives its top
and bottom intercepts at each edge of the screen. The horizontal drift
inside the scene has its own parallax. The wipes have independent speed.
"""
from gfx import *
from scenes.typeworld_gallery import soften

# Position of one white heart, horizontal pitch on the plane. All the hearts
# are placed relative to that one with small corrections for perspective.
_HEARTS={
    'G':[(2104,278,126),(2105,253,140),(2106,231,154),(2107,214,168),
         (2108,201,182),(2109,195,190),(2110,189,205),(2111,191,219),
         (2112,201,232),(2113,214,244),(2114,235,256),(2115,262,269),
         (2116,290,280),(2117,322,290),(2118,361,299),(2119,381,302),
         (2120,429,310),(2121,476,318),(2122,514,325),(2123,559,330),
         (2124,605,336),(2125,652,341),(2126,704,346),(2127,755,350),
         (2128,805,355),(2129,832,359),(2130,891,365),(2131,949,369),
         (2133,1070,373),(2135,1202,379),(2137,1344,380),(2139,1450,381),
         (2142,1688,381),(2146,2017,380)],
    'B':[(2106,342,72),(2107,331,78),(2108,316,82),(2109,310,87),
         (2110,302,92),(2111,294,98),(2112,289,103),(2114,290,113),
         (2116,302,126),(2118,319,136),(2119,326,141),(2120,339,145),
         (2122,373,151),(2124,422,157),(2126,469,162),(2128,528,164),
         (2129,542,165),(2131,599,167),(2133,660,170),(2135,722,174),
         (2137,791,176),(2139,842,177),(2142,956,178),(2146,1114,180)],
    'R':[(2113,49,176),(2114,48,184),(2115,46,195),(2116,52,204),
         (2117,61,210),(2119,76,220),(2121,95,229)],
    'F':[(2120,349,190),(2121,375,194),(2122,398,198),(2123,423,201),
         (2124,451,204),(2125,481,208),(2126,516,211),(2127,551,215),
         (2128,592,219),(2129,615,222),(2130,651,225),(2132,730,228),
         (2134,816,232),(2136,903,234),(2138,991,236),(2139,1013,237),
         (2142,1156,238),(2145,1314,238)],
    'D':[(2116,522,148),(2117,548,154),(2118,573,158),(2119,590,161),
         (2120,616,164),(2122,672,169),(2124,737,173),(2126,804,175),
         (2128,881,179),(2129,900,181),(2132,1038,182),(2135,1180,183)],
    'T':[(2117,497,262),(2119,535,277),(2123,681,292),(2126,834,320),
         (2129,1035,338),(2133,1255,358),(2136,1445,368),(2139,1615,378),
         (2143,1913,380)]
}
# Lit backdrop at the centre, coloured heart, white heart, opacity of the
# bright pass, grain and local light around each broken shape.
_LIGHT={
    'G':[(2104,'29392a','8fe438','dee8d3',1.,4.,.47),
         (2108,'1f2e1a','86f029','d5e3ce',1.,3.8,.51),
         (2113,'1c2f19','88f223','dadfdb',1.,4.9,.46),
         (2114,'215312','81f42b','e2e7dd',1.,5.1,.39),
         (2116,'205410','79e529','cdd5bd',1.,6.2,.38),
         (2119,'255510','71cf28','d2dcc4',1.,6.6,.36),
         (2120,'233522','4b9d2f','c8cecf',.99,7.,.25),
         (2122,'384335','579758','c0c6c3',.98,7.1,.23),
         (2125,'5c6960','a8ce94','c8caca',.93,8.,.18),
         (2128,'697166','c0c5b0','cdd2c7',.82,8.8,.17),
         (2129,'6a7069','b8bdac','cfd1c9',.80,9.,.17),
         (2131,'59635c','acac97','bbc0b5',.60,8.1,.16),
         (2134,'4b524a','b8b7ad','cacac3',.34,7.7,.12),
         (2137,'505752','c5c3ab','ccd1bb',.23,8.,.11),
         (2140,'595f57','ced4be','c5c8bf',.21,8.4,.12),
         (2142,'646761','b4c8be','cbcbc8',.18,9.2,.13),
         (2145,'85857e','cac9bb','cac9bb',.09,7.,.11)],
    'B':[(2106,'575766','9ed4ff','ffffff',1.,3.5,.65),
         (2109,'555465','96ceff','ffffff',1.,3.9,.62),
         (2111,'4b4c5d','96cfff','ffffff',1.,3.9,.60),
         (2112,'4d5262','8bc6ff','ffffff',1.,4.3,.63),
         (2116,'4a4d60','8cc8ff','ffffff',1.,3.9,.63),
         (2117,'584340','89ade5','ffebe7',1.,4.2,.52),
         (2121,'58413c','8eb5e9','f2e3df',.99,4.6,.36),
         (2122,'484858','839ac2','dad4d6',.89,4.5,.30),
         (2125,'6c687a','9ca5cb','e6dfec',.85,5.,.27),
         (2128,'8b8c9b','b1b9cb','d6d2d8',.80,5.7,.22),
         (2131,'8a8994','c2bdce','d1ced6',.71,6.2,.20),
         (2134,'787681','d0c0c3','cfc6cd',.57,6.6,.18),
         (2137,'626569','dadce0','dcdbdd',.40,5.3,.16),
         (2140,'5d6267','d9dddb','d6d7dc',.37,4.9,.17),
         (2143,'707076','cfcace','cacacd',.31,4.9,.15),
         (2148,'727273','cfcace','cacacd',.20,4.9,.15),
         (2152,'666667','cfcace','cacacd',.14,4.9,.15)],
    'R':[(2113,'30242b','f26467','fff5f4',1.,3.5,.47),
         (2114,'292622','f1746d','ffe7e3',1.,3.3,.47),
         (2116,'211e1a','dc6663','e9d7d3',1.,3.3,.42),
         (2119,'1d1b19','bb5a5e','ddccc7',1.,3.3,.34),
         (2121,'161616','b25255','d8c4c1',.83,3.3,.27)],
    'D':[(2116,'615259','ad92a6','d8c7ce',.83,7.7,.19),
         (2119,'64565c','9994a2','d3c6c8',.83,7.5,.22),
         (2121,'615257','978597','aca8ae',.68,7.7,.18),
         (2123,'4a464a','958696','a8a4af',.56,7.1,.17),
         (2126,'423d42','93838d','989295',.48,6.8,.12),
         (2128,'40354a','b1a0a8','aba0a7',.34,6.4,.10),
         (2132,'41373e','847788','a79baf',.19,5.1,.09),
         (2135,'383338','8b7784','b3a4a7',.13,5.2,.08)],
    'F':[(2120,'5a192c','e654a6','f7e7e9',.89,5.2,.39),
         (2121,'501729','ce4696','e3d5e1',.87,5.3,.37),
         (2122,'3d302f','b46580','dcd8d6',.86,5.7,.29),
         (2124,'514849','b4758a','d7cfcf',.78,6.,.28),
         (2126,'6a5d60','c792a9','e1d3d3',.74,7.1,.24),
         (2128,'786b6f','d8b5bd','e8dddf',.69,7.7,.22),
         (2130,'857a7c','e8bebf','ebdfe1',.64,8.6,.21),
         (2132,'7c7779','cfb5b7','ebdfdf',.57,8.7,.19),
         (2134,'777072','ccc8c3','e8d8d5',.50,8.3,.18),
         (2136,'675d60','cac2be','dac9c7',.46,7.9,.17),
         (2137,'716866','c7b8b5','e7ddcc',.46,7.4,.18),
         (2140,'786c6b','e9d9de','edddd4',.43,7.6,.16),
         (2143,'867a78','e3d1d6','f0e4dd',.36,7.7,.16),
         (2146,'989696','d8cecf','e6dcd9',.30,8.1,.16),
         (2150,'909090','ddcccc','e6dcd9',.21,7.8,.12),
         (2152,'838383','ddcccc','e6dcd9',.21,6.2,.12)],
    'T':[(2117,'494d49','777a75','b8bdb9',.85,5.,.16),
         (2120,'555954','909d9c','c3c9c5',.78,5.7,.17),
         (2123,'616763','9ca3a2','d4d4ce',.73,6.,.16),
         (2126,'676c68','aab1ad','d1cfc9',.67,6.,.17),
         (2129,'626862','a7afa6','c3c7c1',.54,6.3,.16),
         (2131,'555b58','aab1a9','c2c6bf',.39,6.7,.18),
         (2134,'5c6559','a5b5a5','c6d1c6',.32,7.,.21),
         (2136,'666e60','bbc8a9','c4cdc0',.31,7.5,.23),
         (2138,'7b7d76','d4e1d0','f0f3e1',.28,8.,.25),
         (2140,'82807e','dde0ca','f4f5f3',.25,8.3,.25),
         (2144,'9d9d99','dfdfde','fcfcfd',.18,7.4,.26)]
}
# The front of each wipe, and the black point behind it. Slight bow in
# the edge and depth-dependent blur keep the cards from looking coplanar.
_WIPE={
    'G':[(2136,-21,'0e150c'),(2137,60,'0e140a'),(2138,140,'0b1108'),
         (2139,180,'0a1008'),(2140,262,'090d06'),(2141,343,'070c06'),
         (2142,430,'030602'),(2143,512,'020300'),(2144,598,'020200'),
         (2145,690,'010100'),(2146,774,'010101')],
    'T':[(2132,-17,'272922'),(2133,49,'252922'),(2134,112,'22251e'),
         (2135,177,'20221c'),(2136,241,'20221b'),(2137,314,'20221d'),
         (2138,383,'20221e'),(2139,417,'222420'),(2140,489,'20221e'),
         (2141,564,'1e1f1b'),(2142,637,'1b1b1b'),(2143,711,'1b1b1b'),
         (2144,782,'1b1b1b'),(2147,870,'111010'),(2152,930,'040404'),
         (2155,996,'010101')],
    'B':[(2132,-22,'28292d'),(2133,10,'28292d'),(2134,37,'27282c'),
         (2135,69,'25262a'),(2136,101,'24252b'),(2137,136,'28292e'),
         (2138,168,'292d30'),(2139,186,'272b2e'),(2140,221,'282b30'),
         (2141,254,'292b30'),(2142,294,'25272a'),(2143,337,'232326'),
         (2144,382,'212123'),(2145,433,'1c1b1d'),(2146,452,'171719'),
         (2147,477,'121212'),(2148,528,'101011'),(2149,547,'0b0b0b'),
         (2150,595,'080808'),(2151,633,'050505'),(2152,677,'040404'),
         (2153,727,'010101')],
    'D':[(2122,-15,'101010'),(2123,14,'101010'),(2124,44,'0e0d0d'),
         (2125,76,'0f0e0e'),(2126,109,'0d0b0c'),(2127,145,'0c090a'),
         (2128,183,'0b050d'),(2129,201,'0d050e'),(2130,239,'0c060e'),
         (2131,287,'0b050c'),(2132,326,'080809'),(2133,371,'060607'),
         (2134,417,'050505')],
    'F':[(2135,-2,'221e20'),(2136,45,'221e20'),(2137,91,'221e20'),
         (2138,133,'22181f'),(2139,159,'231821'),(2140,205,'231821'),
         (2141,251,'221922'),(2142,301,'1d161d'),(2143,349,'1b1717'),
         (2144,400,'191718'),(2145,423,'131213'),(2146,507,'0d0d0d'),
         (2147,558,'090909'),(2148,614,'060606'),(2149,640,'040404'),
         (2150,695,'030303'),(2151,744,'020202'),(2154,867,'010101')]
}

# Two broken halves. The teeth of the split are deliberately offset.
_LEFT=[(0,20),(0,11),(2,11),(2,6),(6,6),(6,3),(10,3),(10,1),(17,1),
       (17,3),(20,3),(20,6),(24,6),(24,11),(22,11),(22,15),(19,15),
       (19,20),(23,20),(23,23),(21,23),(21,27),(19,27),(19,29),(17,29),
       (17,34),(20,34),(20,38),(15,38),(15,35),(12,35),(12,32),(9,32),
       (9,29),(6,29),(6,26),(3,26),(3,22),(1,22)]
_RIGHT=[(47,20),(47,11),(45,11),(45,6),(42,6),(42,3),(38,3),(38,1),
        (32,1),(32,3),(29,3),(29,6),(26,6),(26,11),(24,11),(24,15),
        (23,15),(23,18),(27,18),(27,22),(25,22),(25,26),(23,26),
        (23,28),(21,28),(21,33),(23,33),(23,38),(26,38),(26,35),(30,35),
        (30,32),(33,32),(33,29),(36,29),(36,26),(39,26),(39,23),(43,23),
        (43,20)]
# horizontal distance, vertical level, breadth, height, roll of each part,
# extra opening of the two halves, depth and whether white-hot
_PLACES=[
    (-3.73,66,.72,36, 12, 11,3,.55,False),
    (-3.05,92,.69,38, 14, 15,2,.76,True),
    (-2.21,44,.76,36, 13,  9,2,.68,False),
    (-1.27,96,.72,38, 10, 13,2,.94,True),
    (-.702,40,.69,38, 34, 33,5,.77,False),
    (0,55,.71,38,  9, 12,2,1.,True),
    (.286,102,.713,39,  7, 11,2,.99,True),
    (1.,64,.677,36,-10,-12,1,.99,False),
    (2.07,75,.653,37, 38, 25,4,.86,False),
    (3.12,64,.665,36, -9, -5,2,.91,False),
    (4.69,30,.72,42, -7,-13,1,.97,True),
    (5.70,99,.66,35, 20, 21,2,.79,True)
]

@lru_cache(64)
def lobe(j,deg,gap):
    a=np.deg2rad(deg)
    cs,sn=np.cos(a),np.sin(a)
    part=np.float32(_LEFT if j==0 else _RIGHT)
    m=np.float32([[cs,sn],[-sn,cs]])
    return ((part-[23,20])@m+[gap*(j-.5),0])/[49.,38.]

def broken(x,p,key,t):
    whites=np.zeros((126,720),'u1')
    red=np.zeros_like(whites)
    for pos,y,w,h,a,b,gap,power,hot in _PLACES:
        u=x+p*pos
        if u<-p*.5 or u>720+p*.5:continue
        if key=='G':
            u+=line(t,2104,1.,2116,0.)*pos*1.6
            if pos==0:y+=1.8
            if pos>1.5:u+=line(t,2105,6.,2108,4.,2114,1.)
            if pos==.286:y+=1.;u-=line(t,2109,1.,2114,6.,2117,11.,2120,7.)
            if pos==-.702:y+=1.5; u-=line(t,2116,0.,2119,4.,2122,12.)
            if pos==-1.27:
                u+=line(t,2118,0.,2120,13.,2123,21.,2125,32.,2127,58.,2129,79.,2134,95.)
                y+=line(t,2117,0.,2119,5.,2121,1.,2128,7.)
            if pos==-2.21:u+=line(t,2121,42.,2124,117.,2129,142.,2134,159.)
            if pos==-.702:u+=line(t,2120,0.,2124,9.,2129,24.)
            if 2120<=t<=2123:y+=line(t,2120,2.,2122,4.,2123,2.)
            power*=1.-.12*ramp(t,2121,2127)*abs(pos)*.2
        if key=='F':
            y+=line(t,2120,6.,2121,3.,2122,1.,2124,0.)
            if pos==-.702:u+=9.
        if key=='B':
            if pos==.286:u+=line(t,2106,-1.,2111,3.,2114,-1.,2117,5.,2120,6.)
            if pos==-.702:u-=5.
            if pos==-3.05:continue
            if pos==-2.21:u+=line(t,2114,6.,2120,41.,2129,74.)
            if pos==-1.27:u+=line(t,2116,0.,2120,14.,2129,42.,2134,48.)
        if key=='D':
            if pos==0:u-=3.
        if key=='T':
            u-=line(t,2119,19.,2122,8.,2126,0.,2130,22.,2133,35.)
        if key=='R':y+=6.;h*=.94
        if key=='D':
            y+=5.6
            if pos<-1.56:y+=20.
        if key=='T':y+=19.;u+=line(t,2119,-17.,2123,12.,2127,58.,2132,81.,2137,124.)
        if key in ('G','R','B','D','F'):
            gap+=2 if pos in (1.,0,.286) else 1
        if pos==-.702:gap-=2
        h*=.922
        w*=.976
        canvas=whites if hot else red
        for j,r in enumerate((a,b)):
            # The leading and trailing halves separate differently.
            part=lobe(j,r,gap)
            drop={-.702:12.,.286:8.,-1.27:9.,0:5.,1.:-5.,2.07:8.,3.12:-5.,-2.21:6.}.get(pos,3.)
            drop*=.92 if key!='R' else .61
            if key=='G' and pos==-.702:
                drop+=line(t,2118,0.,2125,5.,2129,9.)
            ypart=y+(j-.5)*drop
            poly(canvas,[u,ypart]+part*[p*w,h*(1. if j==0 else .945)],round(power*255))
    return whites,red

@lru_cache(6)
def lightkeys(key):
    return [[n,*bytes.fromhex(bg+c+d),power,nois,rad] for n,bg,c,d,power,nois,rad in _LIGHT[key]]

@lru_cache(5)
def wipekeys(key):
    return [[n,x,*bytes.fromhex(bg)] for n,x,bg in _WIPE[key]]

@lru_cache(4)
def texture(seed):
    # Three scales of broken-up stucco, occasional rectangular splinters
    # and horizontal smearing on the grazing planes.
    a=noise2d((1080,126),(7,4),seed)*.75+noise2d((1080,126),(26,9),seed+1)*.88
    a+=noise2d((1080,126),(13,2),seed+2)*.61
    a+=noise2d((1080,126),(2,1),seed+3)*.40
    r=rng(seed)
    for j in range(256):
        x=int(r.integers(1080)); y=int(r.integers(126))
        z=int(r.integers(6,40)); k=int(r.integers(1,7))
        a[y:y+k,x:x+z]+=r.uniform(-1.75,1.75)
    return a

def wall(x,p,key,t):
    scale=np.clip(p/247.,.4,1.45)
    drift=13.7*ramp(t,2104,2114)+2.7*ramp(t,2115,2131)
    mat=np.float32([[scale,0.,(x+drift)%round(1080*scale)],[0.,1.,0.]])
    z=cv.warpAffine(texture((ord(key)%4)*837),mat,(720,126),borderMode=cv.BORDER_WRAP)
    return z

def slits(key,t):
    # A lit gap at one end of a strip becomes a dark gap at the other.
    if key=='G':
        if t<2109:return [(17,45,(-3,-23,13))]
        if t<2114:return [(18,38,(-2,46,-21)),(106,129,(-23,6,63))]
        if t<2120:return [(0,41,(19,-18,-21))]
        if t<2125:return [(39,61,(-12,-3,14))]
        if t<2130:return [(53,65,(-9,-3,8)),(67,71,(-4,6,-5))]
        if t<2135:return [(18,50,(-8,-23,10))]
        if t<2141:return [(26,85,(6,-6,-24))]
        if t<2143:return [(0,32,(13,8,-13))]
    if key=='B':
        if t<2112:return [(15,44,(8,-1,-24))]
        if t<2117:return [(20,37,(-15,9,75)),(105,130,(74,-30,11))]
        if t<2122:return [(0,15,(39,-31,1)),(94,126,(-18,-3,19))]
        if t<2128:return [(40,65,(18,-7,11))]
        if 2133<=t<2138:return [(0,45,(19,-4,-13))]
        if 2138<=t<2143:return [(24,61,(-11,12,11))]
    if key=='F':
        if t<2122:return [(5,51,(1,-11,29))]
        if t<2128:return [(30,65,(1,9,-14))]
        if 2132<=t<2137:return [(0,35,(-19,12,-12)),(35,56,(1,-4,9))]
        if 2137<=t<2143:return [(0,62,(-14,-32,14))]
    if key=='R':
        if t<2114:return [(0,21,(1,5,-1)),(21,54,(-5,-4,8))]
        return [(18,53,(-9,5,3))]
    if key=='D':
        if t<2118:return [(0,50,(4,-4,1))]
        if 2122<=t<2128:return [(0,48,(-4,9,-5))]
        if 2128<=t<2134:return [(0,17,(11,5,2))]
    if key=='T':
        if t<2128:return [(34,57,(0,3,5))]
        if t<2133:return [(17,48,(6,-5,12))]
        if t<2138:return [(28,85,(5,-3,-13))]
    return []

_X=np.arange(720,dtype='f')[None,:]+.5
_Y=np.arange(126,dtype='f')[:,None]+.5
_VIGNETTE=1.-.32*((_X-360.)/360.)**2
_EDGE=(1.-.14*((_Y-63.)/63.)**2)
_V=_VIGNETTE*_EDGE

def panel(t,key):
    x,p=kf(t,_HEARTS[key])
    profile=np.float32(kf(t,lightkeys(key)))
    bg,c,d=profile[:9].reshape(3,3)
    power,bump,bloom=profile[9:]
    wipe=None
    if key in _WIPE and t>=_WIPE[key][0][0]:
        w,*opacity=kf(t,wipekeys(key))
        gray=np.float32(opacity)
        if w>767 and max(opacity)<2.:return np.zeros((126,720,3),np.uint8)
        delta=_X-w+9.*((_Y-76.)/68.)**2
        wipe=np.clip(.5+delta*.10,0.,1.)
    if wipe is None or w<750:
        hot,red=broken(x,p,key,t)
        # A soft veil of indirect light beyond the sharp, angular cores.
        m=np.float32(hot)/255.
        n=np.float32(red)/255.
        sx=1.14+.006*p; sy=1.21
        if key in ('T','D'):sy=2.03
        if key=='G' and t<2113:sy=2.2
        if key in ('F','B'):sx*=.88
        if key in ('B','F','D'):sx*=1.6;sy*=1.5
        if key in ('D','T'):sx*=1.58;sy*=1.37
        if t>=2123:
            sx*=line(t,2123,1.,2128,1.93,2133,2.51,2142,2.86)
            sy*=line(t,2126,1.,2133,1.38,2142,1.89)
        m=soften(m,sx,sy);n=soften(n,sx,sy)
        indirect=soften(m+.58*n,sx*5.28,sy*4.91)
        power*=.97
        lit=line(t,2117,.777,2119,.75,2120,.77,2123,.852,2126,.90,2130,.942,2136,.98)
        if key in ('B','R','D'):lit=.85
        if key=='T':lit=1.
        M=m*power*lit
        N=n*power*line(t,2106,.914,2113,.918,2116,.88,2120,.86,2124,.925,2132,.89)
        if key=='G' and t<2120:d=np.float32(d)*[.925,1.,.914]
        
        light=bg+(d-bg)*M[:,:,None]+(c-bg)*N[:,:,None]
        halo=c-bg if key!='D' else d-bg
        light+=halo*(bloom*indirect*power*.8)[:,:,None]
        spec=soften(m,sx*7.1,sy*6.)
        rim=spec*(1.-m*.74)
        spill={'G':(23,54,15),'B':(18,25,63),'D':(18,14,14),'F':(43,23,25),
               'T':(18,27,15),'R':(67,24,24)}[key]
        light+=rim[:,:,None]*np.float32(spill)*power*line(t,2114,1.,2122,1.11,2128,1.42,2135,1.6)
        if key=='G' and t>=2133:light-=np.array([1.,1.,-4.],dtype='f')
        if key=='T' and t>=2127:light-=np.array([1.,0.,-2.],dtype='f')
        if key=='G' and 2114<=t<2120:
            light[:,:,1]+=noise2d((720,126),(13,6),847)*4.3
            light[:,:,0]-=indirect*4
        # On the backlit section of the turn the window flares at its edge.
        if key=='T' and t>2135:
            front=w+72.
            light+=np.exp(-(((_X-front)/144.)**2+((_Y-83.)/65.)**2))[:,:,None]*line(t,2135,0.,2138,47.,2141,54.,2144,17.)
        if key=='F' and t>2135:
            front=w+61.
            light+=np.exp(-(((_X-front)/163.)**2))[:,:,None]*line(t,2135,0.,2138,23.,2143,33.,2147,48.,2151,24.)
        if key=='G' and t>2137:
            light+=np.exp(-(((_X-w-46.)/136.)**2+((_Y-32.)/70.)**2))[:,:,None]*line(t,2137,0.,2142,31.,2146,47.)
        z=wall(x,p,key,t)
        light+=(z*(1.-.47*np.maximum(M,N)))[:,:,None]*(bump*.53)
        for y0,y1,col in slits(key,t):
            influence=.9-.65*np.maximum(M,N)
            light[y0:y1]+=np.float32(col)*influence[y0:y1,:,None]
        if key=='G' and t>=2123 and t<2130:
            light[67:71]+=np.float32((0.,7.,-3.))
        if key=='G' and t<2109:
            light[:12]*=np.linspace(.7,.95,12)[:,None,None]
        if key=='G' and 2114<=t<2120:
            light[:28]*=np.linspace(.48,1.,28)[:,None,None]
        # Spill picks up the hue of the broken hearts.
        light+=(c-bg)*N[:,:,None]*.026
        edge=.96 if key in ('B','D') else .91
        light*=(_V*edge+(1.-edge))[:,:,None]
        if wipe is not None:
            light=gray*(_V*(1.-wipe))[:,:,None]+light*wipe[:,:,None]
    else:
        light=gray*_V[:,:,None]
    if key in ('G','T','F','B'):
        # Diffuse stray highlights into the moving emulsion.
        far=soften(light,5.,2.4)
        light=over(light,far,.3 if t<2125 else .405)
    return np.uint8(np.clip(light+.5,0,255))

def window(im,t,key,s):
    poles=at(t,'typeworld/window'+key)
    # F covers the gap above G briefly. Its lower edge softens as they part.
    if key=='F' and t<2124:
        poles[:2]=kf(t,[(2120,51.,47.),(2121,61.,58.),(2122,70.,70.),(2123,77.,76.),(2124,82.,82.)])
        poles[2:]=kf(t,[(2120,132.,132.),(2121,149.,149.),(2122,167.,167.),(2123,183.,183.),(2124,196.,196.)])
    if key=='G' and 2120<=t<2124:
        poles[:2]=kf(t,[(2120,131.,131.),(2121,148.,148.),(2122,166.,166.),(2123,182.,182.),(2124,205.,205.)])
    if key=='F' and 2124<=t<2125:
        poles[:2]-=line(t,2124,11.,2125,2.)
    if key=='F' and 2125<=t<2136:
        poles[:2]=np.minimum(poles[:2],at(t,'typeworld/windowT')[2:]-4.)
    b=line(t,2104,2.71,2108,2.27,2114,2.54,2118,2.71,2124,1.91,2128,1.59,2134,1.95,2140,2.26,2149,2.31)
    if key=='B':b*=.52
    if key=='D':b*=.87
    if key=='G' and t<2124:b*=.81
    if key=='G' and t>=2144:b*=1.23
    if key in ('T','R'):b*=1.36
    if t>2137 and key in ('G','B'):b=1.91
    y=max(0,int(np.floor(poles[:2].min()-3*b-1)))
    r=min(720,int(np.ceil(poles[2:].max()+3*b+1)))
    if y>=r:return
    a,c,d,e=poles-y
    q=np.array([[0,a],[720,c],[720,e],[0,d]])
    canvas=panel(t,key)
    mask=np.empty(canvas.shape[:2],'u1');mask.fill(255)
    local=np.dstack((canvas,mask))
    h=r-y
    img=warp(local,q,s,(720,h))
    img=blur(img,b*s)
    layer=im[y*s:r*s]
    layer[:]=cv.add(img[:,:,:3],cv.multiply(layer,alpha3(255-img[:,:,3]),scale=1./255))
    # Warm, low-power reflected light on the opposite wall.
    if key=='G' and t<2121:
        layer[:]=cv.add(layer,mul(blur(img[:,:,:3],s*6.2),.041))

def windows(im,t,s):
    for key,start,end in [('R',2113,2121),('D',2116,2135),('B',2106,2153),
                          ('G',2104,2154),('F',2120,2153),('T',2117,2155)]:
        if start<=t<end:window(im,t,key,s)
    return im
