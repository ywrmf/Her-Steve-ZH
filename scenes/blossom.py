"""Four-petal pixel dogwood blossoms and small unfolding leaves.
All positions are in the tree's local coordinates.
"""
from gfx import *
# x, y, radius, orientation, tint (0 ivory, 1 blush, 2 half-open, 3 bud)
BLOOM=[
 (114, 84, 38, -33, 0),(276, 68, 38, -1, 0),(440, 89, 39, 16, 0),(339, 143, 40, 13, 0),
 (81, 228, 40, 10, 0),(176, 255, 40, -15, 0),(353, 258, 38, -9, 0),(460, 209, 40, 29, 0),
 (657, 200, 32, -37, 0),(574, 281, 40, -2, 0),(688, 311, 33, -46, 0),(331, 338, 40, -31, 0),
 (477, 375, 40, -1, 0),(66, 411, 43, -35, 0),(115, 376, 30, -28, 2),(421, 449, 38, 64, 0),
 (106, 484, 42, 21, 0),(148, 466, 25, 12, 2),(207, 570, 42, 16, 0),(648, 484, 39, -15, 0),
 (729, 491, 41, 19, 0),(589, 546, 38, -16, 0),(681, 603, 38, -12, 0),(435, 625, 35, -66, 1),
 (63, 571, 37, -25, 0),(1, 553, 32, 23, 2),(162, 664, 40, 35, 0),(135, 622, 30, -14, 2),
 (187, 613, 32, 14, 2),(100, 689, 30, 0, 2),(168, 714, 27, 5, 2),(87, 741, 37, 18, 0),
 (61, 76, 12, -16, 3),(18, 147, 11, 12, 3),(378, 81, 12, -2, 3),(404, 146, 10, -20, 3),
 (525, 141, 12, 12, 3),(44, 310, 13, -19, 3),(14, 340, 10, 21, 3),(417, 275, 12, 24, 3),
 (454, 293, 12, 26, 3),(612, 252, 8, -16, 3),(613, 375, 12, -9, 3),(552, 419, 13, 28, 3),
 (514, 479, 14, 6, 3),(683, 434, 9, 16, 3),(223, 464, 17, -21, 3),(390, 679, 14, 0, 3),
 (508, 615, 14, -23, 3),(527, 660, 13, 10, 3),(498, 681, 10, 11, 3),(496, 727, 11, 4, 3),
 (58, 680, 13, 14, 3),(37, 638, 11, -27, 3),(96, 723, 8, 14, 3),(76, 778, 12, 8, 3),
]
# Soft pop-in, followed by a one-frame growth overshoot
START={
 0:1218,1:1215.5,2:1218,3:1212,4:1211,5:1209,6:1209,7:1221,8:1221,9:1215,10:1220,
 11:1204,12:1207,13:1205.5,15:1200,16:1202,18:1196,19:1210,20:1214,21:1208,22:1213,
 23:1200,24:1203,26:1198,31:1203,32:1218,33:1216,34:1216,35:1216,36:1228,37:1210,
 39:1209,40:1209,41:1217,42:1216,43:1208,44:1204,45:1222,46:1202,47:1196,48:1207,
 49:1203,50:1210,51:1214,52:1203,53:1211,54:1205}
BORDER=70
WIDTH=800+BORDER*2
PETALS={
    0:(0.72,1.48,-29.53,37.35,36.33,1.1,-5.65,-6.33,7.33),
    1:(-0.03,-0.4,-1.38,38.86,35.92,1.04,6.74,6.71,2.91),
    2:(-0.15,0.56,17.63,39.59,36.86,0.95,-4.39,2.17,2.49),
    3:(0.04,-0.77,12.91,37.29,39.92,0.96,3.33,-0.33,0.33),
    4:(1.2,-1.89,12.54,40.51,41.31,0.98,0.93,1.42,-6.9),
    5:(0.2,0.12,-14.23,41.5,38.58,0.9,2.89,2.18,0.98),
    6:(0.06,-0.86,-6.61,38.49,37.91,0.96,0.74,0.36,-2.69),
    7:(-0.51,-0.49,29.85,39.69,39.27,0.93,2.83,-3.1,-2.19),
    8:(0.48,1.36,-36.57,31.88,33.19,0.96,4.86,-2.29,4.64),
    9:(0.24,0.18,1.52,35.01,41.53,0.96,5.33,-0.71,2.37),
    10:(0.34,0.83,-47.47,32.44,32.46,0.96,1.64,10.11,-7.02),
    11:(-0.42,-0.34,-31.76,38.9,40.1,0.95,5.5,-1.87,2.52),
    12:(0.03,-0.07,1.23,37.49,41.07,0.97,3.49,3.49,-2.92),
    13:(1.26,-4.09,-35.49,44.58,39.58,0.95,7.94,7.68,-4.11),
    15:(-0.2,0.14,71.16,36.61,41.05,0.96,-4.27,-1.32,-4.51),
    16:(2.06,-0.79,25.65,45.17,40.79,1.04,-2.83,0.38,-5.68),
    18:(-0.64,2.22,21.24,40.75,46.03,0.93,-10.67,0.56,-3.7),
    19:(-1.79,-0.17,-12.48,34.29,41.66,0.97,9.99,-11.25,-0.1),
    20:(0.7,-2.56,17.5,35.48,42.75,0.97,0.59,6.33,-2.83),
    21:(-1.39,-0.04,-16.25,35.99,39.58,0.97,4.15,-9.63,1.3),
    22:(-0.95,-2.02,-13.31,35.88,39.32,0.96,6.93,-5.46,2.89),
    23:(-1.15,0.31,-64.17,34.07,35.02,0.95,2.83,-6.45,-2.13),
    24:(-2.66,-0.87,-21.96,34.94,38.41,0.96,8.5,-8.04,-6.63),
    26:(-1.59,-1.85,38.3,40.54,40.96,0.95,2.72,-8.42,-2.89),
    31:(0.51,-1.64,21.3,36.39,36.12,0.92,8.46,7.23,-11.35),
}
# A four-petal blossom made of chamfered, squared tips. Each petal has
# an independent bearing and the four lobes share a short ochre heart.
TIP=np.float32([[-4,0],[-4,-6],[-10,-6],[-10,-13],[-14,-13],[-14,-34],[-8,-34],[-8,-40],[6,-40],[6,-35],[12,-35],[12,-26],[13,-26],[13,-14],[9,-14],[9,-9],[5,-9],[5,0]])
VEIN=np.float32([[-2,0],[-2,-11],[-6,-11],[-6,-21],[-4,-21],[-4,-32],[0,-32],[0,-24],[3,-24],[3,-10],[5,-10],[5,-4],[3,-4],[3,0]])
BRIM=np.float32([[-9,-17],[-7,-17],[-7,-10],[-3,-10],[-3,-4],[0,-4],[0,-9],[6,-9],[6,-4],[3,-4],[3,0],[-7,0],[-7,-7],[-9,-7]])
BUD=np.float32([[-4,-11],[4,-11],[4,-9],[7,-9],[7,-6],[10,-6],[10,4],[8,4],[8,7],[4,7],[4,10],[-5,10],[-5,7],[-8,7],[-8,2],[-10,2],[-10,-5],[-7,-5],[-7,-8],[-4,-8]])
def axes(theta):
    x,y=math.cos(theta),math.sin(theta)
    return np.array([[x,y],[-y,x]])

def lobe_matrices(param):
    # horizontal, vertical extent and depth foreshortening
    dx,dy,theta,rw,rh,stretch,delta1,delta2,delta3=param
    orientation=math.radians(theta)
    for j,bias in enumerate((0,delta1,delta2,delta3)):
        yield np.array([[stretch,0],[0,1.]])@axes(orientation+j*math.pi*.5+math.radians(bias))@np.diag([rw/40.,rh/40.])

def petal_color(idx,k):
    col=np.array([212.,205.,180.])
    if idx in (0,20,22,24,26,31) and k==1:col=[213.,191.,174.]
    if idx==23:col=[[216.,198.,175.],[220.,177.,163.],[217.,172.,158.],[213.,196.,182.]][k]
    if idx==24 and k==3:col=[206,188,167]
    return np.array(col)*[[1.008,1.,1.], [.985,.982,.978],[1.012,1.004,.997],[.991,.989,.996]][k]

@lru_cache(200)
def motif(i,kind='flower'):
    _,_,r,tilt,tone=BLOOM[i]
    ran=rng(2307+i)
    img=frame(1,0,(108,108),4);cen=np.array([54.,54.])
    def stroke(outline,M,color):
        poly(img,outline@M+cen,(*rgb(color),255),1,False)
    if tone==3:
        mat=axes(math.radians(tilt))*(r/11.)
        c=np.array([210.,200.,175.])*ran.uniform(.94,1.02)
        stroke(BUD,mat,c)
        stroke(np.float32([[-7,0],[-2,0],[-2,5],[3,5],[3,9],[-4,9],[-4,6],[-7,6]]),mat,c*.87)
    else:
        val=PETALS.get(i,(0,0,tilt,r,r,1.,0,0,0))
        cen+=val[:2]
        for k,M in enumerate(lobe_matrices(val)):
            c=petal_color(i,k)*ran.uniform(.976,1.027)
            stroke(TIP,M,c)
            stroke(VEIN,M,c*[.93,.914,.917])
            stroke(BRIM,M,c*[.898,.89,.89])
        M=axes(math.radians(tilt+8.))*(r/40.)
        stroke(BUD,M*.84,[191,165,103] if tone==0 else [197,124,117])
        stroke(np.float32([[-5,-4],[2,-4],[2,4],[-5,4]]),M,[201,171,97] if tone==0 else [198,118,108])
    return img
@lru_cache(None)
def foliage():
    leaves=[]
    ran=rng(1795)
    # Foliage sprouts below the flowers, attached to the closest twig
    for i,born in START.items():
        x,y,r,ang,tone=BLOOM[i]
        nun=int(ran.integers(1,4))if tone<3 else 1
        for k in range(nun):
            phase=ran.uniform(0,math.tau)
            dist=ran.uniform(.69,1.28)*r
            cx=x+math.cos(phase)*dist
            cy=y+math.sin(phase)*dist
            bright=ran.uniform(.73,1.15)
            w=ran.uniform(9,16)
            l=ran.uniform(17,31)
            a=phase+ran.normal(0,.64)
            pts=np.float32([[0,-.08],[.27,-.41],[.63,-.48],[.89,-.32],[1,0],[.67,.41],[.39,.5],[0,.08]])*[l,w]
            pts=pts@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])
            pts+=np.array([cx+BORDER,cy+BORDER])
            shade=rgb(np.array([91,119,54])*bright)
            leaves.append((born+ran.uniform(-4.,3.),np.rint(pts/4).astype(np.int32),shade))
    return leaves
# A few clusters share a branch but sit at different depths. Adjust the
# apparent parallax through the orbit and the dolly away from the frame.
DRIFT={
 8:(1,5,-2,-5),9:(3,6,-3,-9),10:(3,8,-2,-14),12:(-1,5,0,-7),
 13:(6,-4,-3,6),16:(4,-3,-2,1),18:(-2,2,1,-6),19:(-2,-5,1,3),
 20:(0,-5,2,6),21:(0,-3,1,1),22:(3,-4,0,3),23:(-3,2,0,0),
 24:(-4,0,-3,3),26:(-2,1,1,-5),31:(0,0,4,-5),42:(1,5,0,-4),
 43:(-4,-3,1,2),44:(-3,-2,1,2),45:(-2,-5,2,4)}
FAR={
   'D':{0:(7,4),1:(3,0),2:(2,2),3:(2,0),5:(-2,2),6:(2,0),7:(0,0),8:(-13,-2),9:(-2,1),10:(-12,-12),11:(1,0),12:(2,-2),13:(-6,-3),19:(-6,-9),20:(-19,-19),21:(-5,-3),22:(-11,-20),36:(2,-1),42:(-5,-2)},
   'E':{0:(4,2),1:(-3,3),2:(-6,-4),3:(-3,-2),4:(3,-6),5:(-2,-5),6:(0,-3),11:(0,-3),12:(6,5),13:(-2,-10),15:(2,4),16:(-3,-2),18:(-3,5),23:(5,11)}}
def parallax(i,time,key):
    if key!='F':return FAR[key].get(i,(0,0))
    dx,dy,a,b=DRIFT.get(i,(0,0,0,0))
    w=ramp(time,1240,1211)
    v=smooth(time,1240,1288)
    return (int(round(w*dx+v*a)),int(round(w*dy+v*b)))
@lru_cache(16)
def sheet(time,back=False,key='F'):
    img=frame(1,0,(WIDTH,WIDTH),4)
    if back:
        a=frame(1,0,(WIDTH//4,WIDTH//4),4)
        for b,pts,shade in foliage():
            if b<=time:
                cv.fillPoly(a,[pts],(*shade,255))
                cv.line(a,tuple(pts[0]),tuple(pts[4]),(*rgb(np.array(shade)*.92),255),1)
        return size(a,WIDTH,WIDTH,cv.INTER_NEAREST)
    for i,born in START.items():
        dt=time-born
        if dt<-.96:continue
        x,y,r,ang,tone=BLOOM[i]
        scale=line(dt,-1,0,-.5,.36,0,.69,1.,1.,2.,1.03,3.,1.)
        if scale<.1:continue
        bloom=motif(i)
        if scale!=1.:bloom=size(bloom,round(108*scale),None,cv.INTER_NEAREST)
        h=bloom.shape[1]//2
        dx,dy=parallax(i,time,key)
        x+=BORDER+dx;y+=BORDER+dy
        # Motifs are premultiplied for the projection stage
        zone=img[y-h:y-h+bloom.shape[0],x-h:x-h+bloom.shape[1]]
        if zone.shape!=bloom.shape:continue
        zone[:]=cv.add(bloom,cv.multiply(zone,cv.merge([255-bloom[:,:,3]]*4),scale=1./255))
    return blur(img,.44)
def growth(t,key):
    return min(1234,round(2*(t+{'D':22,'E':13,'F':0}.get(key,0)))/2)
def flowers(im,t,s,key,H,amount,back=False,mode='normal',light=1.):
    from scenes.botany import draw_layer
    time=growth(t,key)
    if not back and key=='F':time=min(1290,round(t*2)*.5)
    if key not in 'DEF' or time<1192:return
    src=sheet(time,back,key)
    if key!='F':
        src=blur(src,1.1 if key=='D' else .85)
    if not back:
        bright=line(t,1178,.98,1200,1.,1217,.994,1241,.988,1250,.982,1266,.955,1285,.963,1305,.97)
        if key!='F':bright*=.991
        light=np.array(light)*np.array([bright,bright*1.008,bright*1.009])
    draw_layer(im,src,H,s,mode,light,offset=(BORDER,BORDER),strength=amount,bounds=(-60,-60,860,860))
