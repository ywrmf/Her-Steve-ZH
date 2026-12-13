"""Layered orbit of the six blooming trees."""
from gfx import *
from scenes import botany as bt,hug,ink,falling,bitmap
def green(t):
    return rgb(kf(t,[[1035,0,0,0],[1140,0,0,0],[1149,1,1,1],[1156,2,2,2],[1158,3,3,3],[1159,4,4,4],[1160,4,4,4],[1161,5,5,5],[1162,5,5,5],[1163,6,8,5],[1164,9,9,8],[1165,8,10,7],
        [1170,12,18,10],[1175,17,27,16],[1177,21,32,21],[1180,26,40,24],[1183,29,44,27],[1186,33,52,31],
        [1190,36,57,34],[1195,41,64,37],[1198,43,68,40],[1200,45,71,41],[1205,47,75,44],
        [1210,52,81,48],[1215,58,87,55],[1220,60,89,58],[1226,63,91,59],
        [1235,63,90,59],[1245,65,92,61],[1255,65,93,61],[1263,62,89,58],[1275,65,92,61]]))
@lru_cache(2)
def fringe(s):
    v=(np.arange(720*s,dtype='f')+.5)/(s*360)-1.
    return np.uint8(np.clip((v**4)[None,:]*.84+v[:,None]**4*.32,0.,1.)*255)
def render(t,s=1):
    im=frame(s,green(t))
    if t<1067:ink.words(t,s,im)
    bitmap.under(im,t,s)
    if 1084<=t<1176:
        light=im.copy()
    for k in 'ABCDEF':
        bt.tree(im,t,s,k)
    if 1084<=t<1176:
        # Letters seen through the thinner, out-of-focus branches at the edges
        diff=cv.subtract(light,im)
        edge=blur(diff,1.5*s)
        # The light gets through sparse branches. Thick wood completely occludes the letters.
        retain=line(t,1084,.65,1090,.5,1100,.51,1115,.42,1124,.35,1139,.23,1150,.3,1160,.35,1175,0.)
        retain=max(retain,.64*smooth(t,1176,1156))
        light=cv.addWeighted(diff,retain*.78,edge,retain*.22,0.)
        im=cv.add(im,light)
    if t<1077:falling.place_fall(im,t,s)
    if t<1113:falling.pale(im,t,s)
    if 1051<=t<1084:bitmap.letters(im,t,s,"dead")
    return finish(im,t,s)
def finish(im,t,s):
    im=blur(im,line(t,1037,.79,1080,.72,1127,.70,1175,1.03,1198,.93,1230,.72,1260,.69,1280,.62,1295,.62,1324,.89,1355,.87,1368,.82)*s)
    v=line(t,1037,0,1062,.4,1100,.8,1127,1.1,1160,1.2,1190,1.3,1227,.64,1275,1.0)
    if v>0:
        im=aberrate(im,s*v*.37,s*v*.13)
        im=cv.addWeighted(im,.93,blur(im,3.4*s),.07,0)
    if t>=1178:
        e=smooth(t,1178,1200)*line(t,1282,1.,1300,.48,1325,.07,1355,.0)
        R,G,B=cv.split(blur(im,1.33*s))
        soft=cv.merge((shift(R,s*2.8,s*.64),shift(G,-s*2.4,-s*.39),shift(B,s*.53,s*.04)))
        im=over(im,soft,mul(fringe(s),e))
        im=cv.addWeighted(im,1.-.125*e,blur(im,2.35*s),.125*e,0)
        im=grain(im,t,1.36*e+.56*smooth(t,1290,1321))
        if t>=1294:
            # Mild print softness within the receding photograph.
            veil=blur(im,1.90*s)
            im=over(im,veil,.105*smooth(t,1294,1317))
        # Slightly square grain, proportional to the brightness and border complexity.
        if 1191<t<1362:
            fac=smooth(t,1191,1210)*smooth(t,1362,1349)
            y=cv.cvtColor(im,cv.COLOR_RGB2GRAY)
            gr=cv.absdiff(blur(y,4.1*s),y)
            mag=cv.add(59,mul(gr,4.3))
            pos=round(t//4)%11
            n0=dither_source(802+pos);n1=dither_source(802+(pos+1)%11)
            field=size(cv.addWeighted(n0,1.-(t%4)/4,n1,(t%4)/4,0),720*s)
            flecks=np.int16(np.rint(field*mag*(.014*fac)))
            im=cv.add(im,alpha3(flecks),dtype=cv.CV_8U)
    return im
