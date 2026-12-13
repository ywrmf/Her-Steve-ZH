"""Separate colour envelopes for the title, chair and sitter in the final
part of the picture. Wood and fabric reach full exposure on different beats.
"""
from gfx import *
from scenes import autumn,bench,botany as bt
# Outer title stems turn to cadmium before the dark center of the word.
STEMS=[
 (1349,150,3,4, 6,4,5, 88,1,1),(1355,162,3,3, 7,4,5, 98,3,4),
 (1360,173,7,6, 11,8,7, 115,5,5),(1365,188,12,7, 19,10,7, 167,17,8),
 (1370,206,27,18, 63,30,24, 189,34,21),(1374,199,39,24, 102,43,33, 204,48,32),
 (1378,178,111,71, 127,79,53, 186,120,80),(1382,165,199,144, 147,170,119, 165,190,134),
 (1386,158,231,160, 150,213,145, 158,227,157)]
@lru_cache(1)
def stem_cover():
    # Local variation of the glow where the canopy crosses the title.
    y,x=np.ogrid[:800,:800]
    p=np.interp(x,[0,102,126,177,195,291,331,359,414,520,565,634,726],
                  [0,0,.08,.66,1,1,.94,.93,.48,.33,.0,.09,.37])
    p=np.clip(p+.15*noise2d((800,800),37,322),0,1)
    return np.uint8(p*255),np.uint8((x>353)*255).repeat(800,axis=0)
@lru_cache(1)
def overlap():
    # Two moving light pools cross the large serifs before the last traces
    # of the inner n disappear. Their masks stay on the portrait plane.
    y,x=np.ogrid[:800,:800]
    def wash(a,b,w,h):
        return np.exp(-.5*(((x-a)/w)**2+((y-b)/h)**2))
    gold=np.maximum(wash(209,454,59,47),wash(442,415,49,34))
    edge=.8*wash(146,459,91,31)
    shade=wash(352,396,54,90)+.65*wash(105,337,52,97)
    return tuple(np.uint8(np.clip(q*255,0,255)) for q in (gold,edge,shade))
def letters(im,t,sky):
    left,center,right=kf(t,STEMS).reshape(3,3)
    if t>1384:
        center=mix(center,sky,smooth(t,1384,1399))
        left=mix(left,sky,smooth(t,1384,1388))
        right=mix(right,sky,smooth(t,1384,1388))
    scale,split=stem_cover()
    lamp=over(frame(1,rgb(left),(800,800)),frame(1,rgb(right),(800,800)),split)
    lamp=over(lamp,frame(1,rgb(center),(800,800)),scale)
    m1,m2,m3=overlap()
    burn=smooth(t,1354,1367)*smooth(t,1389,1376)
    ember=mix(left,right,.15)
    warm=frame(1,rgb(ember),(800,800))
    lamp=over(lamp,warm,mul(m1,burn*.8))
    cool=line(t,1353,0.,1360,.11,1365,.28,1374,.48,1379,.7,1386,.86)
    lamp=over(lamp,frame(1,rgb(sky),(800,800)),mul(m2,cool))
    v=kf(t,[(1349,0,0,0),(1358,36,2,2),(1367,25,14,9),
                (1374,17,22,18),(1378,5,47,37),(1381,1,34,27),
                (1384,1,19,13),(1390,1,5,4),(1396,0,0,0)])
    lamp=cv.subtract(lamp,tint(m3,np.maximum(v,0)))
    strength=line(t,1349,.32,1358,.75,1365,.89,1375,.98,1386,1.)
    m=mul(autumn.lonely(),strength)
    return over(im,lamp,m)
# Optical response of the seat, upper face, and trousers against the glow.
SEAT=[
 (1348,54,34,20, 57,34,22, 52,66,108),
 (1355,55,37,21, 62,42,26, 66,83,120),
 (1360,61,42,27, 70,52,32, 77,94,132),
 (1365,69,52,35, 90,76,46, 99,119,160),
 (1370,92,73,51, 126,112,68, 119,153,175),
 (1374,103,91,68, 162,151,100, 142,189,196),
 (1378,129,147,105, 169,181,120, 150,206,188),
 (1382,149,189,131, 162,205,139, 159,225,175),
 (1386,149,221,148, 156,225,148, 157,236,165),
 (1390,135,221,142, 139,229,143, 140,234,151)]
def apply_grade(img,base,value,contrast):
    return cv.transform(img,np.c_[np.diag([contrast]*3),np.array(value)-np.array(base)*contrast].astype('f'))
def seated(t,canvas,target):
    sky,leaf,wood,shirt=target
    d=frame(1,0,(800,800))
    # Chair and character each have their own transform in the original scene.
    x=line(t,1339,-8.,1375,-14.)+line(t,1349,0,1365,.25,1384,-1)
    f=line(t,1334,.958,1375,.925)
    y=line(t,1341,2,1375,3)-line(t,1349,0,1358,.15,1367,1.4,1384,3)
    H=np.array([[f,0,351*(1.-f)+x],[0,1.,y],[0,0,1.]])
    bt.draw_layer(d,bench.timber(),H,1,offset=(0,0),bounds=(196,517,640,810))
    q=np.s_[512:800,163:642]
    seat,hair,jeans=kf(t,SEAT).reshape(3,3)
    top=smooth(t,1385,1392)
    if t>1385:
        seat=mix(seat,wood,top);hair=mix(hair,mix(wood,sky,.46),top);jeans=mix(jeans,sky,top)
    strength=line(t,1354,1.,1367,1.22,1373,1.07,1379,.64,1384,.4,1391,.11,1406,.05)
    # Wood, hair and shoes stay darker than the cloth as the light peaks.
    seat-=kf(t,[(1350,0,0,0),(1367,4,7,4),(1376,1,4,16),(1384,5,28,34),
                (1390,4,21,27),(1395,4,15,15),(1401,3,8,8),(1413,0,0,0)])
    c=apply_grade(d[q],[54,34,20],seat,strength)
    m=np.uint8(np.max(d[q],axis=2)>0)*255
    backlight=smooth(t,1375,1388)
    ramp_y=np.clip((np.arange(512,800)-724)/48.,.0,1.)
    mm=np.uint8(m*(1.-(ramp_y*backlight*.80)[:,None]))
    canvas[q]=over(canvas[q],c,mm)
    d[:]=0
    bt.draw_layer(d,bench.daylit(),H,1,offset=(0,0),bounds=(196,517,640,810))
    m=np.uint8(np.max(d[q],axis=2)>0)*255
    skin=kf(t,[(1349,172,110,69),(1356,184,127,86),(1362,213,154,114),(1367,230,188,145),
               (1372,223,218,169),(1376,201,229,183),(1381,176,239,177),(1386,160,242,168)])
    skin=mix(skin,sky,smooth(t,1385,1392))
    hair-=np.array([20,19,16])*smooth(t,1349,1359)*smooth(t,1384,1371)
    hair+=kf(t,[(1349,6,9,4),(1358,11,12,9),(1364,4,2,6),(1369,-13,-15,-2),
                (1374,-24,-26,-13),(1382,-16,-36,-26),(1386,-12,-29,-22),
                (1390,-6,-24,-23),(1396,-3,-19,-19),(1404,0,-9,-8),(1413,0,0,0)])
    shirt=shirt+kf(t,[(1349,1,0,0),(1363,-2,-8,-3),(1370,6,-5,-2),
                (1377,12,-6,-7),(1383,5,-2,0),(1390,0,0,0)])
    arms=(d[q][:,:,0].astype('f')>76)&(d[q][:,:,0].astype('f')>1.08*d[q][:,:,1])
    row=np.arange(512,800)[:,None]-y
    body=apply_grade(d[q],[34,132,118],shirt,strength)
    face=apply_grade(d[q],[55,34,21],hair,strength*.84)
    hands=apply_grade(d[q],[171,112,69],skin,strength*.89)
    legs=apply_grade(d[q],[51,66,107],jeans,strength*.64)
    # Terracotta on the shoe plane below the knees, bright eye highlights.
    heel=kf(t,[(1349,19,16,5),(1358,14,7,1),(1368,31,20,3),(1376,34,23,6),
               (1381,16,14,11),(1386,4,6,3),(1394,0,0,0)])
    z=np.clip((row-752.)/21.,0.,1.).astype('f')
    legs=cv.add(legs,np.uint8(np.maximum(0,np.repeat(z[:,:,None]*heel[None,None,:],legs.shape[1],axis=1))))
    h=arms&((row<611)|(row>=649))
    face=apply_grade(face,[0,0,0],np.array([24,26,15])*smooth(t,1351,1366)*smooth(t,1383,1372),1.)
    c=np.where((row<613)[:,:,None],face,body)
    c=np.where((row>=695)[:,:,None],legs,c)
    c=np.where((h&(row<718))[:,:,None],hands,c)
    # Minor bloom extending from the cuffs towards the hairline.
    res=over(canvas[q],c.astype(np.uint8),m)
    glow=line(t,1356,0.,1365,.11,1374,.16,1382,.08,1392,.0)
    z=blur(tint(m,[255]*3),20)
    canvas[q]=cv.addWeighted(res,1.,z,glow*.068,0.)
    return canvas
