"""A wall of coloured light and the widening pool on the floor.
All lengths are given in coordinates of the original square composition.
"""
from gfx import *
from scenes import portrait,botany as bt,autumn,burn_fade

# Light scattered outside the wall is narrower than the ramp across the floor.
# frame, virtual origin, slope to left and right, reach, softness, exponents
SPILL = [
 (1348,599,.56,1.7,335,28,2.62,1.16),
 (1364,586,.59,1.64,320,26,2.57,1.24),
 (1370,582,.69,1.71,248,24,1.75,1.07),
 (1376,580,.70,1.66,235,23,1.62,.98),
 (1380,578,.71,1.63,228,20,1.54,.87),
 (1386,573,.72,1.55,224,19,1.48,.88),
 (1398,564,.735,1.45,230,19,1.62,.97),
 (1410,557,.745,1.38,226,20,1.59,.98),
 (1426,549,.77,1.31,219,20,1.56,.96),
 (1438,543,.78,1.25,215,19,1.53,.97),
 (1445,538,.79,1.22,215,20,1.52,1.02),
 (1452,531,.87,1.25,221,22,1.54,1.07),
 (1457,530,.95,1.32,238,20,1.66,1.01),
 (1461,524,1.03,1.4,269,21,1.89,1.12),
 (1465,521,1.13,1.47,299,21,2.05,1.07),
 (1469,517,1.20,1.53,342,22,2.46,1.04),
 (1474,508,.87,1.15,381,23,2.91,1.10)]
def corners(t):
    a,b,c,d,e,f,g=at(t,'burn/door')
    return np.array([[a,b],[c,d],[f,g-1],[e,g+1]])
def light(t):
    return at(t,'burn/light',True)
def room(t,s):
    col=light(t)
    if t>=1478:return frame(s,rgb(col))
    (a,b),(c,d),(r,j),(l,k)=corners(t)
    # Half-resolution screen-space irradiance. The actual wall edge is rendered at full resolution.
    q=360
    v=(np.arange(q,dtype='f')+.5)*(720/q)
    x=v[None,:];y=v[:,None]
    right=c+(r-c)*((y-d)/(j-d))
    left=a+(l-a)*((y-b)/(k-b))
    upper=b+(d-b)*(x-a)/(c-a)
    P=(np.maximum(np.maximum(left-x,x-right),0)).astype('f')
    T=np.maximum(upper-y,0).astype('f')
    radius,brightness=kf(t,[
        (1369,.025,0),(1372,.047,.49),(1374,.112,.76),(1376,.198,.89),
        (1378,.326,1.05),(1382,.67,1.10),(1387,.99,1.079),(1394,1.085,1.008),
        (1402,1.085,1.0),(1416,1.,.973),(1443,.96,.945),(1452,1.02,.95),
        (1460,1.19,1.),(1470,1.38,1.053),(1477,1.51,1.062)])
    if t>1369:
        D=np.hypot(P,T)/np.float32(radius)
        # Three components of the bloom: hot rim, soft edge and ambient veil.
        glow=(.22*np.exp(-D/4.4)+.147*np.exp(-D/18)+.267*np.exp(-D/80.))*np.float32(brightness)
        glow*=np.clip(1.025-.0034*np.minimum(P,T),.54,1.)
        side_fade=np.float32(line(t,1370,1.,1377,1.14,1383,.94,1390,.91,1406,.89,1429,.954,1444,.947,1469,.92))
        glow*=np.where(P>1.,side_fade,1.).astype('f')
        glow*=np.clip(1.-.0012*T,.73,1.)
        dusk=smooth(t,1444,1468)
        glow*=(np.clip((y+18)/127.,0.,1.)*(1.-dusk)+dusk)
        glow+=np.exp(-.5*((x-354.)/224.)**4-.5*((y-110.)/112.)**2)*np.float32(.045*dusk)
    else:glow=0.
    yy,left_slope,right_slope,width,fall,gamma,power=kf(t,SPILL)
    z=y-np.float32(yy)
    spill=(np.maximum(l-x,x-r)-z*np.where(x<350,left_slope,right_slope)).astype('f')
    w=np.clip(1-spill/width,0.,1.)**np.float32(gamma)
    f=(1./(1.+np.exp(-(z+23)*np.float32(1.70/fall))))**np.float32(power)
    amount=np.minimum(1.,w*f+glow*np.clip(-z/43,0.,1.1))
    # Light is occluded by the wall above its foot.
    amount=np.maximum(amount,np.clip((y-(j+k)*.5+22.)/6+1.,0.,1.)*(P<2.))
    exposure=size(np.uint8(np.clip(amount*255.+.5,0,255)),720*s)
    return tint(exposure,col)

# Relative RGB changes on the receding picture: sky, upper foliage, dark wood and the shirt.
EXPOSURE=[
 (1348,146,97,46, 168,52,35, 27,5,5, 34,132,118),
 (1352,147,97,45, 174,52,38, 30,11,11, 38,138,120),
 (1355,148,98,47, 177,54,41, 33,15,13, 40,140,122),
 (1359,160,108,53, 177,56,42, 34,19,17, 45,149,130),
 (1362,181,129,66, 182,60,43, 36,22,17, 48,169,144),
 (1364,197,144,77, 187,64,45, 38,23,18, 55,187,154),
 (1366,211,158,84, 191,71,49, 42,26,21, 64,204,171),
 (1368,223,174,99, 198,79,56, 50,31,24, 70,214,175),
 (1370,218,180,110, 203,91,62, 59,38,27, 78,223,179),
 (1372,213,192,129, 203,108,78, 72,48,33, 89,231,184),
 (1374,207,203,145, 201,124,92, 84,56,37, 100,239,185),
 (1376,199,212,155, 194,148,110, 104,76,54, 108,237,182),
 (1378,189,220,164, 185,170,125, 121,93,66, 114,236,176),
 (1380,180,227,168, 178,191,140, 134,132,93, 122,234,172),
 (1382,170,232,172, 168,212,154, 147,173,120, 127,232,165),
 (1384,157,226,162, 157,216,153, 146,191,131, 129,225,158),
 (1386,158,238,165, 157,233,162, 149,214,145, 137,234,160),
 (1390,141,236,151, 140,234,149, 136,219,138, 130,230,143),
 (1394,116,220,128, 115,216,125, 112,206,116, 111,212,122),
 (1398,110,232,124, 107,228,119, 103,216,112, 105,225,121),
 (1404,94,230,112, 92,225,108, 90,218,102, 90,222,110),
 (1408,97,208,95, 97,208,95, 88,208,93, 97,208,95),
 (1413,109,189,82, 109,189,82, 109,189,82, 109,189,82)]
BASE=np.array([[146,97,45],[168,52,35],[27,5,5]],float)
@lru_cache(1)
def tree_base():
    """Draw at the same 800-unit scale as the previous shot, before projection."""
    im=frame(1,(146,97,45),(800,800))
    H=np.eye(3)
    autumn.rear(im,1350,1,H)
    H2=np.array([[1.,0.,-25.5],[0.,1.,10.],[0.,0.,1.]])
    bt.draw_layer(im,portrait.fall_bark(),H2,1,brightness=[.8,.61,.55],bounds=(-127,0,800,960))
    autumn.overlay(im,1350,1,H)
    poly(im,[[383,692],[522,699],[524,738],[377,740]],(187,43,32))
    return im
def adjust(im,base,target,strength):
    # Affine colour adaptation anchored at the three materials, preserving their contrast.
    A=base[:-1]-base[-1]
    B=target[:-1]-target[-1]
    M=np.eye(3)*strength
    M+=(B-A@M).T@np.linalg.pinv(A).T
    offset=target[-1]-M@base[-1]
    return cv.transform(im,np.c_[M,offset].astype('f'))
def picture(t,s,im):
    # On the handoff use the exact matrix and slats from the preceding picture.
    if t<=1349.:
        return portrait.picture(t,s,im)
    target=kf(t,EXPOSURE).reshape(4,3)
    if t>1383:
        amount=smooth(t,1383,1396)
        v=light(t)+kf(t,[(1383,23,38,24),(1389,10,10,9),(1394,1,1,0),
                               (1398,-1,-1,-2),(1403,-1,-2,-1),(1413,0,0,0)])
        target+=amount*(v-target[0])
    target+=kf(t,[(1374,0,0,0),(1378,0,0,0),(1379,2,5,4),(1382,0,0,0),(1384,0,0,0),
              (1385,1,5,2),(1388,0,1,0),(1391,2,4,3),(1394,0,0,0),(1397,1,1,1),
              (1406,1,1,1),(1412,0,0,0)])
    sky,leaf,wood,shirt=target
    wall=corners(t)
    color=rgb(sky)
    if t<1413:
        # Defocus the larger title more strongly than the thin gilded rim.
        defocus=line(t,1349,.32,1354,1.57,1359,2.36,1368,2.4,1372,2.72,1378,3.2,1384,3.46,1393,4.1)
        f=adjust(tree_base(),BASE,target[:3],line(t,1354,1.,1369,.93,1376,.68,1384,.15,1398,.04,1413,0.))
        f=burn_fade.letters(f,t,sky)
        canopy=blur(f,defocus*2.15)
        tight=burn_fade.seated(t,canopy,target)
        tight=blur(tight,line(t,1349,.0,1354,.56,1359,1.76,1367,2.67,1376,3.55,1384,3.94)*1.75)
        # Soft ambient shadow from the figure about to enter at right.
        fade=smooth(t,1371,1354)
        if fade>0:
            y,x=np.ogrid[0:800:200j,0:800:200j]
            field=np.clip(np.exp(-((x-869)/319)**2-((y-666)/343)**2)*fade*.64,0,1)
            tight=cv.multiply(tight,alpha3(size(np.uint8((1.-field)*255),800)),scale=1./255)
        art=wall+np.float64([[2.8,3.1],[-3.5,2.9],[-3.1,-2.9],[3.1,-3.]])
        plate=warp(tight,art,s,edge=cv.BORDER_REPLICATE)
        if t>1382:
            amount=smooth(t,1382,1395)*smooth(t,1413,1404)
            # The light wash eats away the lower portion of the postcard first.
            lum=frame(s,rgb(sky))
            v=np.linspace(0,1,720*s,dtype='f')
            weight=np.uint8(np.clip((v-.52)*2.4,0,.88)*amount*255)[:,None]
            plate=over(plate,lum,np.repeat(weight,720*s,axis=1))
    else:
        plate=frame(s,rgb(light(t)))
    mask=frame(s,0,channels=1)
    poly(mask,wall+np.float64([[1,1],[-1,1],[-1,-1],[1,-1]])*(.52/s),255,s)
    edgecol=kf(t,[(1354,205,191,164),(1360,214,197,177),(1366,238,226,204),(1370,237,232,206),
                  (1375,213,244,206),(1380,189,241,195),(1384,175,240,182),(1392,153,240,167)])
    if t<1396:
        # The frame turns into the rim of the light source.
        pad=line(t,1354,5.9,1364,5.7,1371,6.,1377,6.4,1384,7.2,1396,6.)
        edge=frame(s,0,channels=1)
        v=pad*2.2
        poly(edge,bt.coords([[v,v],[800-v,v],[800-v,800-v],[v,800-v]],bt.matrix(wall)),255,s)
        plate=over(plate,frame(s,rgb(edgecol)),mul(255-blur(edge,s*line(t,1354,.2,1360,1.2,1367,2.8,1378,3.4)),line(t,1354,1.,1373,1.,1380,.7,1385,.29,1396,0.)))
    inside=blur(mask,line(t,1354,.01,1370,.38,1378,1.1,1390,1.68,1440,1.82,1450,2.15,1472,2.4,1477,3.8)*s)
    final=over(im,plate,inside)
    if t<1358:
        final=over(portrait.picture(t,s,im),final,smooth(t,1349,1358))
    return final
