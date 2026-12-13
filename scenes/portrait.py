"""The framed memory. Local planar scene with separately animated perspective, tree,
seated couple, lettering, airborne flowers and the dissolve into the doorway.
"""
from gfx import *
from scenes import grove,botany as bt,bitmap,bench,loveletter,blossom,headline,petals,autumn
def corners(t):return at(t,'frame').reshape(4,2)
def frame_H(t):return bt.matrix(corners(t))
def canopy_H(t):
    turn=smooth(t,1265,1285)
    base=bt.stage(t,'F')
    fixed=corners(t)
    # Perspective of the tree is slightly offset from the frame as the shot pulls back
    delta=kf(t,[[1266,0,0],[1285,.5,0],[1295,-.4,.5],[1308,-4.,1.],[1325,-8,2.6],[1350,-12.,4.8]])
    return bt.matrix(mix(base,fixed+delta,turn))
SKY=[
 [1240,62,89,58],[1247,64,92,61],[1257,63,91,59],[1266,61,90,58],[1275,63,93,61],[1283,62,90,58],
 [1290,63,92,60],[1294,71,95,64],[1298,75,96,66],[1301,91,102,72],[1304,108,109,76],
 [1307,112,106,72],[1310,121,105,77],[1314,134,104,79],[1317,144,102,77],[1318,145,101,75],[1322,158,104,75],
 [1326,164,106,73],[1330,174,108,69],[1334,182,110,68],[1338,176,109,63],[1342,165,105,55],
 [1346,154,99,50],[1350,146,97,45],[1355,146,97,45],[1360,164,118,59],[1366,210,156,82],
 [1370,217,179,109],[1374,205,203,145],[1379,177,223,172],[1383,165,230,166],[1387,149,228,146],
 [1395,109,226,115],[1405,104,226,113]]
VOID=[
 [1240,62,89,58],[1247,64,92,61],[1257,63,91,59],[1266,62,89,58],[1276,64,92,61],
 [1286,62,89,58],[1290,65,88,60],[1294,65,83,59],[1298,64,74,54],[1302,61,67,48],
 [1306,54,54,39],[1310,43,37,29],[1314,30,23,18],[1318,16,10,8],[1322,4,2,3],[1325,0,0,0]]
def edge(im,t,s,H):
    power=line(t,1250,0,1254,.036,1257,.079,1261,.166,1266,.32,1270,.49,1274,.65,1278,.79,1286,.949,1292,1.,1368,1.,1388,0.)
    if power<.001:return
    c=rgb(kf(t,[[1250,198,194,166],[1295,196,191,167],[1319,206,188,164],[1334,214,193,164],
        [1356,206,189,149],[1366,230,211,169],[1375,213,236,197],[1383,163,228,168]]))
    pad=line(t,1250,4.2,1295,4.13,1348,3.65,1367,3.8)
    def ring(v):
        return pts(bt.coords([[-v,-v],[800+v,-v],[800+v,800+v],[-v,800+v]],H),s)
    m=frame(s,0,channels=1)
    cv.fillPoly(m,[ring(pad),ring(-pad)],255,cv.LINE_AA,shift=6)
    im[:]=over(im,frame(s,c),mul(m,power))
def bark():
    from scenes.oldtree import shaped
    return shaped(False)
def fall_bark():
    from scenes.oldtree import shaped
    return shaped(True)
def picture(t,s,backdrop=None):
    bg=rgb(kf(t,VOID))
    sky=rgb(kf(t,SKY))
    base=frame(s,bg) if backdrop is None else backdrop.copy()
    im=frame(s,sky)
    H=frame_H(t);Tree=canopy_H(t)
    if t<1264:
        bitmap.under(im,t,s)
        for k in 'DE':
            bt.tree(im,t,s,k)
    # Main character of the postcard: bark behind the words, blossoms over their stems.
    blossom.flowers(im,t,s,'F',Tree,.84*ramp(t,1316,1298),True)
    light=mix([.757,.774,.74],[.8,.61,.55],smooth(t,1295,1326))
    autumn.rear(im,t,s,H)
    if t<=1303:limb=bark()
    elif t>=1317:limb=fall_bark()
    else:limb=over(bark(),fall_bark(),smooth(t,1303,1317))
    bt.draw_layer(im,limb,Tree,s,brightness=light,bounds=(-127,0,800,960))
    if t<1330:
        bt.draw_layer(im,loveletter.design(t),H,s,offset=(0,0),bounds=(85,56,711,620))
    flower_opacity=line(t,1240,1.,1296,1.,1303,.905,1308,.695,1314,.30,1319,.046,1324,.020,1327,0)
    if flower_opacity:
        blossom.flowers(im,t,s,'F',Tree,flower_opacity)
    autumn.overlay(im,t,s,H)
    if t>1301:
        amt=smooth(t,1301,1322)
        cols=im.copy()
        p=bt.coords([[383,692],[522,699],[524,738],[377,740]],H)
        poly(cols,p,(210,61,42),s)
        p=bt.coords([[442,707],[498,709],[503,721],[441,722]],H)
        poly(cols,p,(200,83,57),s)
        im=over(im,cols,amt*.84)
    bench.paint(im,t,s,H)
    if t<1264:
        base=over(im,base,smooth(t,1248,1265))
    if t>1330:
        # Falling light from the lower-right edge as the camera recedes
        y,x=np.ogrid[0:720:360j,0:720:360j]
        w=smooth(t,1330,1355)
        field=np.clip(np.exp(-((x-550.)/157.)**2-((y-533.)/172.)**2)*w*.445,0,1)
        im=cv.multiply(im,alpha3(size(np.uint8((1.-field)*255),720*s)),scale=1./255)
    headline.headings(base,t,s,H)
    mask=frame(s,0,channels=1)
    poly(mask,corners(t),255,s)
    im=over(base,im,mask)
    edge(im,t,s,H)
    return im
def render(t,s=1):
    im=picture(t,s)
    petals.scatter(im,t,s)
    im=grove.finish(im,t,s)
    return im
