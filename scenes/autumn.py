"""Procedural voxel foliage in the frame. Camera, rear and front leaves move independently."""
from curves import *
from scenes import botany as bt
# Pointed sprays. Branches read as fans of distinct red leaves at the outer edge.
FANS=[
 (85,181,5,98,68),(83,169,109,43,64),(95,107,215,85,57),(134,109,169,182,52),
 (61,211,14,287,56),(80,230,171,302,62),(112,237,220,264,55),(151,256,266,353,58),
 (284,212,233,145,49),(271,143,262,13,42),(287,208,360,102,53),(302,146,457,36,56),
 (357,109,380,228,58),(388,111,470,218,48),(421,191,555,130,46),
 (465,211,545,259,45),(513,191,531,119,49),(558,181,692,224,46),(598,191,717,159,48),
 (122,401,22,337,48),(119,432,19,451,60),(118,435,208,475,53),(171,459,249,500,51),
 (109,503,14,550,43),(94,551,232,557,48),(101,569,36,642,46),(153,590,183,667,48),
 (235,456,205,572,44),(306,364,287,255,41),(330,334,445,276,49),(484,339,607,269,42),
 (454,352,429,419,44),(478,333,579,381,47),(550,345,679,315,47),(600,359,742,368,38),
 (609,431,765,457,53),(624,456,717,524,54),(555,476,529,391,50),
 (532,504,453,425,46),(428,484,387,406,39),(446,516,492,582,51),(375,526,438,589,35),
 (551,556,684,598,48),(631,554,584,626,44),(346,470,434,590,37),
 (289,310,200,214,43),(188,316,111,230,37),(467,197,501,246,36),
 (385,328,412,293,48),(301,185,260,241,39),(662,472,749,517,38),(621,338,669,292,41),
 (599,567,639,623,37),(265,385,191,362,38),(89,374,76,467,45),(245,287,230,354,38)]
LEAF=np.float32([[-.03,.65],[-.29,.32],[-.68,.32],[-.48,.02],[-.83,-.20],[-.68,-.52],[-.31,-.31],[-.32,-.66],[-.16,-.57],[0,-1.],
 [.16,-.57],[.31,-.65],[.30,-.29],[.69,-.53],[.84,-.18],[.47,.0],[.64,.3],[.23,.34],[0,.65]])
@lru_cache(2)
def crown(front):
    ran=rng(197+int(front))
    scale=3
    side=math.ceil(800/scale)
    canvas=frame(1,0,(side,side),4)
    def fanleaf(xy,length,width,angle,color,opacity):
        mat=np.array([[math.cos(angle),math.sin(angle)],[-math.sin(angle),math.cos(angle)]])
        pts=LEAF*[width,length]@mat+xy
        poly(canvas,pts/scale,(*rgb(color),round(opacity)),1,False)
    # The canopy contains broad maple silhouettes and tiny square flicks from the voxel tree.
    for j,(ox,oy,tx,ty,r) in enumerate(FANS):
        length=math.hypot(tx-ox,ty-oy)
        phi=math.atan2(ty-oy,tx-ox)
        main=ran.uniform(-8.,8.)
        for k in range(max(3,round(length*r/(526 if front else 578)))):
            angle=ran.normal(phi,.35)
            mode=(-1,1,0)[k%3]
            a=ran.uniform(.02,.92)
            b=mode*ran.uniform(.19,.64)*r*(1.-a*.33)
            loc=np.array([mix(ox,tx,a)-b*math.sin(phi),mix(oy,ty,a)+b*math.cos(phi)])
            size0=ran.uniform(.60,.91)*r*(1.-.14*a)
            orient=angle+math.pi*.5+mode*ran.uniform(.55,1.46)
            f=ran.normal(0,1.)
            col=np.array([195.,40.,35.])+[19*a+main,12*a+main*.31,8*a+main*.25]
            if front:col+=[1.,1.,2.]
            col+=f*np.array([14.,8.,4.])
            fanleaf(loc,size0,size0*ran.uniform(.56,.89),orient,col,ran.uniform(221,255))
            if k%3==0:
                a=ran.uniform(.17,.88)
                b=mode*ran.uniform(.23,.53)*r
                loc=np.array([mix(ox,tx,a)-b*math.sin(phi),mix(oy,ty,a)+b*math.cos(phi)])
                fanleaf(loc,size0*.97,size0*.84,orient-.55,col*[.95,.85,.9],ran.uniform(179,243))
    # Individually posed lower sprays hanging from the large branches.
    for px,py,theta,scale0 in [(97,471,145,37),(180,485,135,38),(213,511,154,37),
            (227,499,184,32),(143,485,214,36),(208,526,192,26),(183,517,209,32),
            (136,128,241,44),(128,102,191,45),(125,148,201,38),(113,83,145,39),
            (49,124,297,38),(24,165,253,39),(164,149,113,43),
            (284,217,217,30),(455,143,117,37),(256,56,211,39),(527,190,110,39),(431,202,177,40),
            (496,217,83,43),(527,213,119,39),(702,186,88,43),(636,184,27,38),
            (501,449,141,36),(552,465,106,36),(464,489,137,26),(433,507,150,36),
            (468,563,129,40),(432,591,145,38),(388,530,115,35),(454,590,145,38),
            (416,642,209,38),(536,664,101,38),(554,682,115,42),(626,596,148,47),
            (664,596,126,43),(590,583,177,39),(562,550,151,42),(742,463,116,45),
            (717,495,132,40),(686,422,146,39),(697,334,79,46),(731,358,126,38),(272,43,2,34),(260,68,75,33),(268,99,90,32),
           (93,104,309,39),(82,85,331,41),(255,167,248,35),(296,197,210,42),
           (35,503,256,29),(202,489,154,33),(378,303,148,46),(355,374,216,38),
           (383,434,131,32),(386,454,132,40),(570,574,170,39),(454,373,126,36)]:
        for j in range(3):
            center=np.array([px,py])+ran.uniform(-12,12,2)
            angle=math.radians(theta+ran.uniform(-32,32))
            col=np.array([203,51,37])+ran.normal(0,1)*np.array([15,6,3])
            fanleaf(center,scale0,scale0*ran.uniform(.66,.9),angle,col,228)
    high=noise2d((side,side),1.3,311+int(front))
    fine=noise2d((side,side),3.9,927+int(front))
    shadow=noise2d((side,side),7.,1191)
    shade=(high*8.3+fine*7.6+shadow*6.3)[:,:,None]
    base=canvas[:,:,:3].astype('f')+shade*[1.1,.72,.64]
    al=canvas[:,:,3].astype('f')
    al*=np.clip(1.077+.245*high+.21*fine+.076*shadow,.34,1.)
    al=np.uint8(al)
    y,x=np.ogrid[0:800:complex(0,side),0:800:complex(0,side)]
    spaces=np.ones_like(al,'f')
    for cx,cy,w,h,power in [[275,446,100,119,.87],[157,186,47,57,.76],[374,364,75,48,.8],
        [473,279,54,70,.65],[450,471,97,62,.67],[625,400,130,44,.63],
        [137,539,88,22,.67],[304,615,84,51,.9],[522,594,49,57,.54],[667,5,213,95,.91]]:
        spaces*=1.-power*np.exp(-1.6*(((x-cx)/w)**2+((y-cy)/h)**2))
    spaces*=np.clip((y-10)/42,0.,1.)*np.clip((684-y)/40,0.,1.)
    spaces*=np.clip((780-x)/26.,0.,1.)
    for cx,cy,w,h,power in [[42,47,70,118,.98],[87,57,80,46,.85],[212,181,52,60,.78],
            [322,38,89,50,.81],[21,455,72,40,.72],[72,586,64,28,.74],
            [162,501,65,56,.15],[241,546,52,82,.41],
            [601,64,81,102,.89],[574,154,33,59,.64],[666,269,65,31,.79],
            [732,527,62,66,.95],[639,550,44,28,.89],[595,645,123,47,.65]]:
        spaces*=1.-power*np.exp(-1.25*(((x-cx)/w)**2+((y-cy)/h)**2))
    if front:
        spaces*=1.-.71*np.exp(-1.7*(((x-269)/69)**2+((y-247)/92)**2))
        spaces*=1.-.59*np.exp(-1.7*(((x-337)/148)**2+((y-439)/110)**2))
    al=np.uint8(np.clip(al*spaces,0,255))
    # A wash in the front layer catches light across the red branches.
    if front:
        glow=np.exp(-.6*(((x-330.)/263.)**2+((y-180.)/169.)**2))
        rim=np.exp(-.79*(((x-635.)/89.)**2+((y-462.)/110.)**2))
        base+=np.array([8.,2.,4.])*(glow+.85*rim)[:,:,None]
    film=cv.merge((*cv.split(cv.multiply(np.uint8(base.clip(0,255)),alpha3(al),scale=1./255)),al))
    return blur(size(film,800,800,cv.INTER_NEAREST),1.67)
@lru_cache(1)
def lonely():
    import zh
    a=frame(1,0,(800,800),1)
    zh.center(a,'孤独',394,396,522,226)
    return a
def rear(im,t,s,H):
    if t<1297:return
    f=line(t,1297,0,1301,.02,1306,.05,1311,.13,1317,.321,1324,.557,1333,.881,1340,.941)
    bt.draw_layer(im,crown(False),H,s,offset=(0,0),strength=f,bounds=(0,0,790,705))
@lru_cache(None)
def plumes():
    front=crown(True)
    broad=blur(front,12)
    return cv.addWeighted(front,.91,broad,.09,0.)
def overlay(im,t,s,H):
    if t<1297:return
    # Some of the red foliage remains visible through the heavy black letters
    v=line(t,1323,0.,1325,.032,1329,.23,1333,.46,1338,.75,1344,.939,1356,.957,1369,.978)
    g=line(t,1297,0.,1303,.012,1308,.04,1312,.115,1318,.247,1324,.441,1330,.659,1338,.787,1348,.801)
    if v>0.:
        a=lonely()
        zero=np.zeros_like(a)
        letter=cv.merge((zero,zero,zero,a))
        bt.draw_layer(im,letter,H,s,offset=(0,0),strength=v,bounds=(30,270,757,530))
    if g>0.:
        z=plumes()
        if v>.01:
            z=z.copy()
            a=lonely()
            # Keep the counters sharp and let sparse red leaves float across Lonely.
            q=mul(a,.12*v)
            z=cv.multiply(z,cv.merge((255-q,)*4),scale=1./255)
            # Sun strikes the two outside letter stems far more strongly than the center.
            if t>1328:
                col=smooth(t,1328,1346)
                x=np.arange(800)
                hot=np.interp(x,[0,92,141,192,322,388,461,505,595,710,765],[.97,.94,.79,.15,.01,.12,.43,.32,.87,.89,.8])
                v0=np.uint8(a*hot[None,:]*(col*.96))
                z[:,:,0]=over(z[:,:,0],np.full_like(v0,173),v0)
                z[:,:,3]=cv.max(z[:,:,3],v0)
            z[:,:,1]=cv.multiply(z[:,:,1],255-mul(a,v*.93),scale=1./255)
            z[:,:,2]=cv.multiply(z[:,:,2],255-mul(a,v*.948),scale=1./255)
        bt.draw_layer(im,z,H,s,offset=(0,0),strength=g,bounds=(0,0,790,705))
