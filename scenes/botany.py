"""A grafted pixel tree with a growth time on each node.
Tree coordinates use an 800-unit square within the picture frame.
Each path is x, y, width in world space. Each branching segment has its own age.
"""
from gfx import *
from scenes import blossom
PAD=246
EXT=1230
STEP=8.2
# ground, bole, left fork, terminal branches, right fork
LIMBS=[
(0,5,[ -74,826,37, 21,807,53, 111,788,64, 217,757,71, 261,714,83, 280,625,87, 303,538,96, 322,465,99]),
(0,4,[120,807,38, 223,767,60, 333,776,66, 465,780,36, 609,784,22, 678,800,8]),
(0,5,[210,809,77, 265,754,113, 295,646,106, 314,578,97, 332,487,97, 302,422,84]),
(2,12,[273,682,37,225,625,36,126,566,32,92,506,19,74,420,16,89,373,11,112,338,6]),
(8,16,[90,508,18,51,502,11,-25,551,10,-94,541,8,-118,558,5]),
(12,17,[70,413,10,26,410,9,-33,381,8,-84,358,4]),
(11,17,[69,444,8,110,404,10,121,375,6,142,362,6]),
(7,13,[152,577,22,139,527,13,152,510,8,132,488,6,130,464,4]),
(7,14,[164,591,20,93,581,14,62,560,11,29,595,8,-18,601,6]),
(9,15,[97,579,11,50,616,9,35,653,8,-26,672,6,-71,664,3]),
(10,18,[95,588,14,89,624,10,102,649,8,94,713,7,70,748,5]),
(10,17,[98,654,9,114,683,7,118,713,7,137,738,6]),
(5,12,[258,628,34,226,623,21,154,661,16,117,688,8,93,690,8]),
(8,16,[249,623,18,269,595,11,263,570,8,283,540,7]),
(11,15,[164,651,9,161,695,8,190,743,6]),
(5,13,[252,743,40,311,741,38,396,724,15,479,703,14,554,709,11,595,722,8,635,716,6]),
(10,16,[392,728,12,396,689,10,385,672,7]),
(11,17,[480,701,13,523,688,10,527,654,8,543,644,6]),
(13,17,[477,705,12,495,732,9,495,745,6]),
(4,12,[316,506,54,242,450,35,195,443,15,178,414,10,125,400,6]),
(6,13,[258,462,23,211,472,12,207,485,11,185,495,6]),
(4,16,[319,485,80,276,410,66,211,395,47,169,357,37,105,322,36,91,295,31,97,222,26,80,187,23,87,126,21,120,73,16]),
(14,21,[87,197,20,50,182,13,19,143,10,-5,127,8,-28,128,5]),
(16,24,[52,181,10,45,137,8,55,119,8,51,92,6]),
(16,21,[85,202,14,47,203,11,5,172,10,-14,168,6]),
(14,19,[98,239,14,78,230,10,45,247,9,31,278,6,10,284,6]),
(16,24,[95,123,12,64,103,9,56,75,8,32,55,6]),
(11,19,[158,355,17,151,311,12,173,265,10,201,244,10,188,218,8]),
(12,18,[111,326,13,49,307,10,9,319,8,-26,351,7,-59,345,6]),
(14,20,[50,305,8,17,295,7,15,270,5]),
(17,24,[119,75,14,161,72,11,188,91,10,237,109,9,250,128,8,279,122,7,293,92,7,310,91,5]),
(20,25,[170,80,11,178,110,8,201,139,6,220,151,5]),
(20,26,[204,96,8,217,133,9,247,157,8,265,138,5]),
(5,18,[304,447,74,271,392,66,272,320,58,275,267,47,292,208,34,311,155,30,341,137,25]),
(9,16,[273,277,25,231,283,11,207,271,10,174,264,11,115,254,7]),
(12,20,[191,275,12,171,249,11,172,222,8,156,204,6]),
(14,20,[283,222,16,248,205,11,248,173,12,281,146,14,308,144,14]),
(15,22,[268,161,13,242,151,9,224,116,8]),
(18,25,[283,145,11,291,112,11,310,82,9,295,45,9,294,30,5]),
(20,26,[300,75,9,256,45,9,249,20,6]),
(18,25,[314,154,11,329,124,11,376,123,12,400,99,9,439,87,7]),
(17,23,[326,141,16,369,130,10,379,109,10,416,94,8,438,69,8,467,50,6]),
(17,25,[340,139,16,377,145,14,398,175,14,435,181,10,451,196,7,448,229,7,472,251,6]),
(18,26,[360,148,11,388,186,11,419,226,9,454,214,9,489,172,9,537,171,8,562,179,5]),
(22,27,[391,168,10,382,195,8,397,236,6]),
(22,28,[426,207,11,454,195,9,484,204,8,503,174,6]),
(20,26,[440,191,9,464,162,10,502,164,8,523,143,7,519,118,5]),
(21,28,[483,166,8,547,155,10,586,168,8,616,166,7,655,189,6,692,198,5]),
(23,29,[566,166,8,583,150,7,584,129,7,606,108,5]),
(22,27,[481,200,8,510,178,9,539,197,8,557,196,5]),
(23,28,[516,184,8,547,189,8,579,168,7,614,188,6,645,222,7,681,214,5]),
(13,18,[277,274,15,321,252,12,358,256,10,393,239,6]),
(15,22,[310,257,11,327,227,8,354,204,7,366,181,5]),
(11,19,[273,304,15,297,299,11,324,310,9,355,294,7]),
(14,20,[276,351,17,313,332,10,345,329,9,379,307,8,420,301,8,434,316,6]),
(10,19,[277,377,17,315,357,12,353,372,8,381,355,8]),
(7,16,[321,460,56,336,410,44,389,367,29,424,354,25,482,351,20,530,338,16,573,310,12]),
(12,20,[362,392,18,375,347,11,421,307,10,430,284,8,451,266,5]),
(16,20,[399,324,10,403,283,8,387,250,6]),
(14,21,[452,354,11,469,339,10,470,299,9,489,283,7]),
(14,21,[492,352,12,499,388,8,529,410,7,531,440,6]),
(16,24,[564,318,12,587,282,12,595,225,10,623,204,6]),
(18,25,[585,277,10,626,258,9,642,226,8,634,199,7]),
(19,26,[605,266,8,623,273,7,642,262,5]),
(16,26,[564,318,14,630,317,13,658,302,9,693,296,8,713,266,7,757,259,5]),
(19,23,[618,314,11,632,354,8,656,370,6]),
(18,25,[568,323,12,588,352,8,611,365,8,625,379,6]),
(5,15,[327,507,66,378,477,49,432,466,37,497,483,26,542,475,23,594,447,19,631,449,14,666,462,8]),
(12,21,[420,469,19,435,423,12,462,395,11,470,360,7]),
(13,20,[486,482,17,526,450,11,547,416,9,579,393,6]),
(14,22,[532,481,14,588,490,10,638,476,10,683,448,9,684,423,6]),
(15,21,[598,455,15,631,483,11,692,477,10,727,487,9,764,463,6]),
(14,21,[502,482,19,535,526,15,591,541,12,634,567,8,668,575,6]),
(17,22,[557,530,10,581,549,9,645,534,7,661,521,6]),
(18,25,[614,554,10,635,584,9,676,607,7,711,601,6]),
(9,18,[322,549,42,384,534,24,416,554,18,423,578,12,414,616,10,433,636,6]),
(11,19,[370,522,22,410,514,14,450,523,12,490,555,10,496,593,8,521,610,6]),
(14,22,[451,522,14,471,563,11,493,585,7,528,582,6])]
@lru_cache(None)
def wood():
    """Return procedural bark, occupancy and a progressive growth field on the voxel grid."""
    count=round(EXT/STEP)
    t0=np.full((count,count),80,np.float32)
    width=np.zeros_like(t0);glint=width.copy()
    dots=rng(42319)
    # Sparse bare-tree contours. The finest forks emerge as the blossom buds open.
    delayed={5,6,10,11,13,14,16,17,18,20,23,24,26,27,28,29,32,37,40,44,45,48,49,50,57,58,59,62,65,68,73,77}
    cut={22:4,25:4,31:3,34:5,35:3,39:3,41:4,42:4,43:6,47:4,51:4,52:4,54:4,60:4,61:4,64:4,66:4,69:3,70:4,71:4,74:2,75:4,76:4}
    for index,(begin,end,nums) in enumerate(LIMBS):
        off=np.array(nums,float).reshape(-1,3)
        z=np.r_[0,np.cumsum(np.linalg.norm(np.diff(off[:,:2],axis=0),axis=1))]
        startLate=0. if index in delayed else z[cut[index]-1]/z[-1] if index in cut else 2.
        if index in [3,15,19,67,72,53,55,56,76,75]:end-=3.
        if index in [21,38,61,64]:end+=1.8
        if index in [3,7,8,12,15,53,55,60,69,70,71,75]:begin-=1.5
        if index in [19,56]:begin+=2
        count1=int(z[-1]/3.3)+1
        pars=np.linspace(0,1,count1)
        xx,yy,rr=[np.interp(pars*z[-1],z,p)for p in off.T]
        for j,(x,y,w) in enumerate(zip(xx,yy,rr)):
            i=int(round((x+PAD)/STEP));k=int(round((y+PAD)/STEP))
            r=w/(2.*STEP)*(.93 if index in [0,2,19,67,33] else 1.)
            margin=int(np.ceil(r+.33))
            y1=max(k-margin,0);x1=max(i-margin,0)
            row,col=np.mgrid[y1:k+margin+1,x1:i+margin+1]
            rr=np.hypot(row-k,col-i)
            choice=(rr<=max(.35,r-.04))
            row=row[choice];col=col[choice]
            b=begin+(end-begin)*pars[j]
            if pars[j]>=startLate:
                if index in [6,13,37,40,44,45,48,65,68,73,77,5,8,9]:b=40.+pars[j]*9.
                elif index in [52,47,64,74,61,69,70,71,66]:b=40.+pars[j]*9.
                else:b=98.
            t0[row,col]=np.minimum(t0[row,col],b)
            # Edge shading per block
            glint[row,col]=np.where(width[row,col]<w,((row-k)*-.68+(col-i)*.56)/(r+.2),glint[row,col])
            width[row,col]=np.maximum(width[row,col],w)
    occupied=width>0
    c=dots.normal(0,1,(count,count))
    haze=noise2d((count,count),2.8,553)
    shade=6.2*c+4*haze+glint*6+np.clip(1-width/100,0,1)*5
    browns=np.clip((c*.55+.4*haze-.68)*2.,0,1)
    bark=(shade[...,None]+[40,37,36]+browns[...,None]*[20,10,1])
    fac=np.where(occupied,1,0)
    # Round off small corners on the branches before the final square-grid projection
    xtra=(width>0)&(width<=13)
    flicker=dots.random(t0.shape)<.27
    d=cv.dilate(np.uint8(xtra),cv.getStructuringElement(cv.MORPH_CROSS,(3,3)))>0
    z=d&flicker&(~occupied)&(dots.random(t0.shape)<.34)
    t0[z]=cv.erode(t0,cv.getStructuringElement(cv.MORPH_CROSS,(3,3)))[z]
    t0+=dots.normal(0,.27,t0.shape)
    t0[(np.indices(t0.shape)[0]*STEP-PAD>690)&(width<47)]+=6.2
    # Each pixel has a smaller inset highlight and a soft grained face
    rect=(int(EXT),int(EXT))
    bark=size(np.uint8(bark),*rect,cv.INTER_NEAREST)
    y,x=np.mgrid[:EXT,:EXT]
    grain=noise2d(rect,4,915)*1.8
    fine=grain+1.75*((y%STEP)<1.65)-1.6*((x%STEP)<1.4)
    bark=np.uint8(np.clip(bark+fine[...,None],0,255))
    return bark,size(np.float32(t0),*rect,cv.INTER_NEAREST)
if __name__=='__main__':
    pass
SQUARE=np.float32([[0,0],[800,0],[800,800],[0,800]])
def stage(t,k):
    return at(t,'grove_'+k).reshape(4,2)
def matrix(corners):
    return cv.getPerspectiveTransform(SQUARE,np.float32(corners).reshape(4,2))
def coords(uv,H):
    v=np.float32(uv).reshape(-1,1,2)
    return cv.perspectiveTransform(v,H)[:,0,:]
START={'A':1038,'B':1067,'C':1096,'D':1110,'E':1133,'F':1138}
END={'A':1165,'B':1220,'C':1211,'D':1280,'E':1269,'F':1396}
AGE={
'A':[0,1.45,4,2.65,8,4.4,12,7.25,16,9.1,21,13.,25,15.4,31,20.6,36,23.,43,31],
'B':[0,1.,5,2.65,12,5.5,19,9.6,25,13.1,30,16.2,36,21.1,45,31],
'C':[0,.3,6,2.7,14,6.5,19,9.6,25,14.,32,18.7,38,22.7,46,31],
'D':[0,.7,5,3.,12,7.,18,10.7,24,14.8,30,18.,35,21.,43,31],
'E':[0,.6,4,3.5,10,8.4,16,11.7,20,15.,24,18.,30,22.,40,31],
'F':[0,1.3,5,3.7,10,6.6,17,10.7,22,14.9,27,18.2,34,22.3,43,31]}
@lru_cache(None)
def twigs():
    # Fine wood extensions to join stalks, buds and blossoms, in local coordinates.
    twigs=[
    [58,212,51,163,60,130,88,114,114,86],[64,137,60,74],[67,192,25,168,18,142],
    [130,81,195,77,213,80,265,102,280,71],[157,83,204,114,232,136,253,151],
    [234,149,265,172,312,164,332,143],[306,149,293,123,280,119,276,66],
    [330,141,365,113,378,83],[325,150,371,147,406,146],
    [200,400,167,363,162,309,176,255],[176,259,207,284,249,291,289,300],
    [303,303,319,273,353,258],[317,419,359,382,374,343,417,275],
    [319,442,348,387,390,333,450,292],[328,418,331,332],
    [394,177,395,219,432,236,462,212],[458,206,476,195,532,182,553,185,579,195,600,183],
    [477,199,503,184,524,143],[371,155,432,177,488,176,521,155,556,169],
    [485,352,497,385,522,406,552,418],[579,308,607,290,613,253],
    [550,325,598,297,627,273,637,233,657,200],[600,315,603,346,614,373],
    [298,520,335,483,388,456,419,451],[453,467,492,454,513,479],
    [518,477,544,457,554,421],[615,456,649,461,680,436],[647,468,696,494,728,493],
    [617,462,608,520,587,546,642,575,689,606],[333,554,400,542,426,561,431,627],
    [367,523,434,522,476,554,507,612],[273,487,224,465],[81,406,43,307],[69,384,28,365,12,336],
    [118,571,81,563,52,575],[203,602,206,571],[179,617,132,610,101,598,59,575],
    [208,619,183,643,165,663],[167,666,126,694,69,682],
    [253,745,362,729,389,710,393,675],[396,716,465,704,500,683],
    [460,708,496,723],[476,703,520,688,526,657],[107,647,39,636],
    [101,666,84,738,87,779],[73,523,27,534,-28,550]]
    z=np.zeros((EXT//5,EXT//5),np.uint8)
    for i,t in enumerate(twigs):
        xy=np.int32(np.round((np.float32(t).reshape(-1,2)+PAD)/5.))
        cv.polylines(z,[xy],False,255,1)
        for a,b in zip(xy[1:-1],xy[:-2]):
            if i%3>0:cv.line(z,tuple(b+[0,1]),tuple(a+[0,1]),255,1)
    return size(z,EXT,EXT,cv.INTER_NEAREST)
@lru_cache(12)
def trunk(age=36.,full=False):
    b,v=wood()
    age=min(50.,age)
    a=cv.compare(v,age,cv.CMP_LE)
    # Stagger the bottom branch while the trunk is growing
    if age<6.:
        a[:round(PAD+790-age*59)]=0
    if age<4.:
        a[:,:round(PAD+185)]=0
        a[:,round(PAD+355):]=0
    if not full:
        short=PAD+746
        # Discard the grounded roots of the tree during the free-floating passage
        a[short:,:PAD+173]=0
        a[short:,PAD+382:]=0
        a[short+43:]=0
        a[short:,PAD+318:]=0
        if age<9.:
            a[short:,0:PAD+205]=0
        a[short+26:,PAD+209:PAD+285]=255
        a[short:,PAD+172:PAD+195]=0
    if age>39:
        # Let the narrow branches catch more of the green ambient light than the central stem.
        small=cv.erode(a,np.ones((11,11),np.uint8))
        fold=cv.dilate(small,np.ones((11,11),np.uint8))
        border=cv.subtract(a,fold)
        a=cv.max(a,twigs())
        if age>41:
            # Narrow tips, softened trunk rim
            inside=cv.erode(a,np.ones((9,9),np.uint8))
            narrow=cv.subtract(a,inside)
            a=cv.subtract(a,mul(narrow,.18))
        base=cv.add(b,cv.merge([mul(border,f)for f in (.045,.048,.036)]))
        b=base
        if not full:
            a[PAD+732:,PAD+198:PAD+315]=255
    if age>39:
        return cv.merge((*cv.split(cv.multiply(b,alpha3(a),scale=1./255)),a))
    return cv.merge((*cv.split(cv.bitwise_and(b,b,mask=a)),a))
def draw_layer(im,src,H,s,mode='normal',brightness=1.,offset=(PAD,PAD),strength=1.,bounds=None):
    mat=np.diag([s,s,1.])@H@np.array([[1,0,-offset[0]],[0,1,-offset[1]],[0,0,1.]])
    if bounds is None:bounds=[-44,0,800,869]
    l,t,r,b=bounds
    quad=coords([[l,t],[r,t],[r,b],[l,b]],H)*s
    x0,y0=np.maximum(0,np.floor(quad.min(0)-3).astype(int))
    x1,y1=np.minimum(im.shape[1::-1],np.ceil(quad.max(0)+3).astype(int))
    if x1<=x0 or y1<=y0 or strength<=0:return
    mat[:2]-=np.array([x0,y0])[:,None]*mat[2]
    render=cv.warpPerspective(src,mat,(int(x1-x0),int(y1-y0)))
    col=render[:,:,:3]
    a=render[:,:,3]
    roi=im[y0:y1,x0:x1]
    sub=mul(col,np.array(brightness)*strength if not np.isscalar(brightness) else float(brightness*strength))
    if strength!=1.:a=mul(a,strength)
    if mode=='screen':
        roi[:]=cv.add(roi,cv.multiply(sub,255-roi,scale=1/255))
    elif mode=='max':
        roi[:]=cv.max(roi,sub)
    else:
        roi[:]=cv.add(sub,cv.multiply(roi,alpha3(255-a),scale=1./255))
def tree(im,t,s,key,corners=None,flowers=True,strength=1.):
    if not START[key]<=t<END[key] or strength<=0:return
    if corners is None:corners=stage(t,key)
    # The advancing growth tips arc inwards independently from their root
    if key=='B':corners=corners+[line(t,1067,36,1073,20,1085,6,1098,0),0]
    if key=='C':corners=corners+[line(t,1096,-10,1105,-7,1114,0),0]
    if key=='D':corners=corners+[line(t,1110,15,1116,12,1131,0),0]
    if key=='F':corners=corners+[line(t,1138,42,1143,28,1153,12,1165,0),0]
    H=matrix(corners)
    if key in ['D','E']:
        g=np.array([[1.0132,.0118,-8.66],[-.0033,.965,20.35],[0,0,1.]]) if key=='D' else np.array([[.99,.0084,6.26],[.0002,.968,19.07],[0,0,1.]])
        H=H@mix(np.eye(3),g,smooth(t,1177,1185))
        if key=='E':
            H=H@mix(np.eye(3),np.array([[1,-.011,4],[-.033,.984,16.],[0,0,1.]]),smooth(t,1178,1198))
    age=round(line(t-START[key],*AGE[key])*4)*.25
    age=min(age,31.)
    if age>=30:age=36.
    if key in 'DEF' and t>=1194:
        age=round(line(t,1194,40.,1206,46.,1213,50.)*2)*.5
    ratio=smooth(t,1189,1204)
    light=mix([1.072,1.06,1.05],[.757,.774,.74],ratio)
    if key=='A':
        strength*=ramp(t,1164,1145)
    if key=='B':strength*=ramp(t,1219,1200)
    if key!='F' or t<1205:strength*=line(t,1037,1.,1080,.99,1127,.965,1169,.985,1189,1.)
    if key=='C':strength*=ramp(t,1208,1180)
    if key=='D':strength*=ramp(t,1264,1246)
    if key=='E':strength*=ramp(t,1262,1248)
    # A green wash softens the bare wood as the first buds appear.
    if t<1194:
        light*=line(t,1159,1.,1168,.965,1174,.94,1183,.935,1193,1.)
    woodstrength=strength
    if key in 'DE':woodstrength*=1.-.41*smooth(t,1176,1203)
    if flowers and key in 'DEF':blossom.flowers(im,t,s,key,H,strength*.84,True)
    if t<1194:
        from scenes import sapling
        stem=sapling.leafless(t,key)
        if t>1184:stem=over(stem,trunk(age,False),smooth(t,1184,1194))
    else:stem=trunk(age,key=='F' and t>=1243)
    if key=='F' and t>1186:
        from scenes import oldtree
        stem=over(stem,oldtree.shaped(),smooth(t,1186,1201))
    bore=sapling.sway(H,t,key) if t<1194 else H
    draw_layer(im,stem,bore,s,brightness=light,strength=woodstrength,bounds=(-127,0,800,973))
    if flowers and key in "DEF":blossom.flowers(im,t,s,key,H,strength)
