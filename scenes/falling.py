"""An articulated mid-air pose and the pale figure at the other side of the fall."""
from gfx import *
# Camera tracking for the raised hand, including the fraction of a frame at the reversal
FREEFALL=[
 [936,560,-6],[940,548,16],[945,536,44],[949,525,70],[952,516,90],[958,499,126],[964,483,163],
 [968,477,188],[972,466,213],[976,455,238],[980,449,260],[985,442,287],[990,438,314],
 [996,433,347],[1000,430,369],[1005,427,395],[1010,421,422],[1015,415,449],[1020,407,473],
 [1024,401,491],[1028,394,506],[1032,387,522],[1036,373,536],[1040,358,548],[1044,340,561],
 [1049,319,576],[1055,291,596],[1062,253,623],[1070,202,665],[1084,104,758]]
# The unveiling is a tiled expanding circle. Work in 720 px even at 2x.
def tiles(t,s):
    d=11.32
    xx,yy=kf(t,[[937,440.,136.],[946,442.,138.4],[958,443.,142.4],[965,450.,146.]])
    r=line(t,936,0,937,8,938,15,939,23,940,29,941,36,942,42.2,943,48,944,55,945,62,
           946,68,947,74,948,82,949,88,950,96,951,101,952,107,953,115,954,122,955,126,
           956,134,957,140,958,147,959,157,960,164,962,177,964,194,967,218,971,251)
    xx-=line(t,937,2,943,1,953,0,958,1)
    offx=-2.;offy=.85
    i=np.arange(720*s)/s
    x=np.floor((i-offx)/d).astype(int)
    y=np.floor((i-offy)/d).astype(int)
    ey,ex=np.mgrid[:67,:67]
    radius=r+rng(987).normal(0,1.45,(67,67))
    sel=((ex+.5)*d-xx+offx)**2+((ey+.5)*d-yy+offy)**2 <= radius**2
    return np.uint8(sel[y[:,None],x])*255
def figure(t,s):
    dst=frame(s)
    pos=kf(t,FREEFALL)+at(t,"fall",True)
    # Projection coordinates with independent changes in the bend of elbows, hip and feet
    def shape(*data):
        return (kf(t,[[958,*np.subtract(np.reshape(data[0],(-1,2)),[499,126]).ravel()],
                      [990,*np.subtract(np.reshape(data[1],(-1,2)),[438,314]).ravel()],
                      [1032,*np.subtract(np.reshape(data[2],(-1,2)),[387,522]).ravel()]])+0.).reshape(-1,2)+pos
    # Crown, jaw, nape, neck anchor, elbow, hip, bottom of shirt, heel, toe, knee
    CT,CB,N1,N2,N3,J,K,E1,E2,E3,E4,B1,B2,H1,H2,H3,F1,F2,F3,F4,F5,F6=shape(
      [400,164,361,231,451,187,430,269,442,283,412,257,424,210,499,126,549,165,489,235,459,220,519,219,509,278,482,285,453,270,426,243,548,188,591,157,636,186,608,237,574,263,520,282],
      [326,338,280,398,382,368,354,448,354,462,334,435,351,384,438,314,480,355,415,412,394,397,457,402,464,468,425,472,378,449,357,417,507,380,541,335,582,368,530,435,483,459,469,467],
      [255,532,200,596,313,574,279,654,266,673,256,646,283,588,387,522,422,567,349,627,333,607,390,619,392,689,340,691,279,660,277,637,442,601,485,557,524,592,475,644,430,673,403,687])
    S1,S2,R1,R2,R3=shape([450,187,465,177,547,187,565,201,485,236],
                          [382,367,399,355,454,375,477,394,414,416],
                          [323,570,343,558,387,591,405,612,355,626])
    def placeface(col,*p):poly(dst,p,col,s)
    satn=line(t,960,0,964,.093,970,.30,978,.66,984,.90,987,1.)
    fade=line(t,936,.84,946,1,958,1,982,1,1000,1,1015,.98,1034,.95,1037,.94,1044,.67,1052,.44,1064,.34,1077,0)
    satn*=1.-smooth(t,1038,1057)*.81
    def sw(c,g):
        return rgb(mix([g]*3,c,satn)*fade)
    # The far arm disappears behind the near sleeve and hip.
    kick=smooth(t,985,967)
    # Foot rolls toward camera as the second arm reaches past the near one.
    swing=kf(t,[[958,48,61,66,74,77,69,110,16,152,46,112,113],
                [962,44,63,63,77,84,60,114,11,157,41,109,113],
                [968,34,61,53,75,75,62,109,13,153,45,103,114],
                [975,24,60,45,75,72,62,107,18,150,51,101,118],
                [982,20,54,39,68,67,63,102,19,145,51,96,118]])
    R1,R2,F1,F2,F3,F4=mix(np.array([R1,R2,F1,F2,F3,F4]),pos+swing.reshape(-1,2),kick)
    B1+=np.array([4,6])*kick
    B2+=np.array([8,1])*kick
    mid=R1+[-11,13]
    near=mix(R3,R1,.25)
    placeface(sw([112,48,23],70),near,mid,R1,R2,B1,R3)
    placeface(sw([125,54,26],74),R1,R2,mix(R2,R3,.59),mid)
    # Hair over the stepped side of the cheek, angled ear and neck.
    lower=shape([363,238,415,271,448,277],[283,408,331,447,363,451],[201,621,250,661,276,660])
    L0,L1,L2=lower
    placeface(sw([58,29,10],38),CT,CB,L0,L1,N3,L2,N1)
    placeface(sw([42,22,10],33),CB,L0,L1,N3,L2,L2+[-3,-8])
    def hpt(u,v):return mix(mix(CT,N1,u),mix(CB,N2,u),v)
    def hp(c,g,*ps):placeface(sw(c,g),*[hpt(*p)for p in ps])
    hp([50,24,7],36,(0,.82),(1,.78),(1,1),(0,1))
    # Ear notch and a two-step collar highlight tucked behind the shirt.
    A,B,C,D,E,F,G,I,J0=shape(
        [414,205,426,189,431,192,436,186,454,192,432,212,421,239,413,258,421,268],
        [340,379,351,363,357,366,362,360,381,370,354,386,351,413,334,431,343,442],
        [267,580,279,562,285,566,291,560,316,574,282,588,278,619,255,641,263,650])
    placeface(sw([157,86,48],103),A,B,C,D,E,F)
    placeface(sw([174,99,58],113),A,B,C,C+[-8,11],F)
    placeface(sw([136,65,32],81),F,K+[3,18],G,I,J0, G+[6,8],K+[17,28])
    placeface(sw([156,82,43],94),G+[-7,-5],K+[2,6],G+[9,3],G+[-3,6])
    placeface(sw([158,87,47],108),G,G+[5,5],J0+[0,-4],J0+[1,3],I)
    placeface(sw([168,104,66],98),N3+[-11,-9],N3+[-4,-6],N3+[0,0],N3+[-6,-3])
    # Bent trouser, shadow along far leg, thin separation underneath and shoe side.
    placeface(sw([14,31,80],49),B1,F1,F2,F3,F4,F5,F6,B2)
    placeface(sw([13,53,101],62),B2,F6,F5,F4,F3,F3- [10,0],F4+[-8,-12],F5+[-2,-9])
    shoeL=mix(F2,F1,.35);shoeR=mix(F3,F4,.29)
    turn=shape([581,237,568,252],[511,428,485,449],[456,641,424,662])
    coast=F4+[-5,-11]
    placeface(sw([28,46,115],60),B1,F1,F2,F3,shoeR,coast,F5-[0,11],B2)
    placeface(sw([28,42,118],57),B1,F1,shoeL,mix(shoeL,shoeR,.70),*turn,B2)
    placeface(sw([18,27,39],28),F2,F3,shoeR,shoeL)
    placeface(sw([36,46,54],43),mix(F2,F3,.73),F3,shoeR,mix(shoeL,shoeR,.75))
    placeface(sw([15,55,113],60),shoeR,coast,F5-[0,11],turn[0],shoeR-[12,9])
    placeface(sw([10,42,85],47),coast,coast+[1,3],F5+[2,-6],B2,B2+[-3,-8],F5- [3,10])
    # The dark inner sleeve, shoulder and stepped light-catching hem.
    seam0,seam1,seam2,seam3,seam4,flap0,flap1=shape(
       [427,237,438,256,453,271,474,268,506,231,470,277,471,267],
       [358,413,367,432,380,453,403,463,446,414,384,469,401,463],
       [291,623,281,638,282,659,312,677,376,634,289,682,312,677])
    flap0+=np.array([3,-2])*kick
    flap1+=np.array([3,4])*kick
    seam3+=np.array([5,3])*kick
    seam4[0]+=12*kick
    placeface(sw([14,99,123],89),S1,B1,B2,H1,seam3,flap0,H2,H3,K)
    placeface(sw([15,108,131],98),H3,mix(H3,B2,.55)+[1,-6],B1+[0,14],B2,H1,seam3,flap0,H2)
    placeface(sw([16,103,126],92),H2,flap0,flap1,H3+[22,10],H3)
    tip=shape([538,259],[482,449],[411,675])[0]
    tip+=np.array([3,0])*kick
    placeface(sw([7,80,120],86),B2,B2+[15,-3],B2+[15,-12],tip,B2+[13,-21],B2-[3,23])
    placeface(sw([8,99,130],93),B2-[6,13],tip,tip-[5,5],B2- [6,20])
    if t<971:
        h=H1.copy()
        flap=mix(h,flap1+[4,4],smooth(t,971,965))
        placeface(sw([16,106,125],95),H2+[0,-6],H2+[4,2],flap,h,h+[6,-15])
    placeface(sw([7,83,104],77),K,S1,S2,E3,E3+[-6,6],H3+[6,3])
    placeface(sw([10,91,109],82),H3,E4,E3,H3+[14,19])
    placeface(sw([16,100,122],86),seam0,E3+[0,6],seam4,H3+[29,19],seam1)
    # Forward arm. The middle of the forearm rounds a corner at the elbow.
    elbow,knuckle,low,normal=shape(
        [478,158,537,152,512,219,506,186],
        [421,332,464,335,436,405,438,374],
        [372,536,414,548,370,618,377,590])
    placeface(sw([156,92,54],117),S1,S2,elbow,E1,knuckle,E2,low,E3,E4)
    placeface(sw([151,95,57],116),S1,S2,elbow,E1,mix(E1,knuckle,.81),normal,E4)
    placeface(sw([152,97,62],116),E3,E4,normal,knuckle,E2,low)
    placeface(sw([144,93,56],114),knuckle,E2,low,E3,mix(E3,normal,.37))
    placeface(sw([154,95,56],118),mix(E1,S2,.62),mix(E1,knuckle,.48),mix(E2,low,.69),E4)
    placeface(sw([149,90,52],112),E1,E1+[-6,7],mix(E1,knuckle,.5),knuckle)
    # Soft variation around the wrist and the lower edge of the shirt.
    at_wrist,at_seam=normal,B2
    x0=max(0,int(np.floor((at_wrist[0]-104)*s)));x1=min(720*s,int(np.ceil((at_wrist[0]+78)*s)))
    y0=max(0,int(np.floor((at_wrist[1]-94)*s)));y1=min(720*s,int(np.ceil((at_seam[1]+63)*s)))
    if x0<x1 and y0<y1:
        dx=np.arange(x0,x1,dtype='f')[None,:]/s
        dy=np.arange(y0,y1,dtype='f')[:,None]/s
        radial=lambda center,R:np.exp(-(((dx-center[0])/R)**2+((dy-center[1])/R)**2))
        light=1.-.045*radial(E2,26)-.084*radial(H1,23)+.083*radial(E4,20)+.061*radial(seam3-[9,32],39)
        v=dst[y0:y1,x0:x1]
        v[:]=np.clip(v*light[:,:,None],0.,255.)
    if t<971:dst=cv.bitwise_and(dst,dst,mask=tiles(t,s))
    return dst
def place_fall(im,t,s):
    if not 937<=t<1077:return
    z=figure(t,s)
    mask=cv.compare(z.max(2),2,cv.CMP_GT)
    r=s*line(t,937,.78,946,.85,966,.97,977,1.04,1004,.98,1020,1.08,1035,1.12,1057,1.48)
    # mild vignetting of the corners of the cuboids
    z=cv.addWeighted(z,.89,blur(z,5*s),.11,0)
    z=blur(z,r)
    weight=1.-smooth(t,1040,1060)*.205*smooth(t,1075,1066)
    if t>1040:
        factor=smooth(t,1040,1055)*smooth(t,1076,1064)
        z=over(z,blur(z,4.42*s),factor*.62)
        z=mul(z,1.+.039*factor)
    im[:]=cv.add(z,cv.multiply(im,alpha3(255-mul(blur(mask,r),weight)),scale=1./255))
# Pale figure. Projected lower cube corners, rear wrist and the bent arm
BLOCK=[
 [985,619,41,655,-18,865,-46,877,83,871,191,705,220,659,138,644,73],
 [995,619,105,650,45,850,13,863,163,849,252,689,283,656,199,645,131],
 [1005,615,171,649,107,810,78,852,212,826,316,681,343,654,257,641,196],
 [1015,606,233,637,168,791,144,838,278,824,374,670,406,647,320,635,260],
 [1024,586,277,619,214,766,200,806,337,798,434,645,455,627,370,615,307],
 [1032,567,310,600,253,746,245,796,381,775,472,620,490,614,406,594,341],
 [1040,540,338,575,285,720,287,770,432,746,514,588,525,593,444,568,370],
 [1046,518,361,551,306,707,316,747,466,716,542,564,550,566,470,544,390],
 [1055,480,392,516,344,685,366,722,516,674,590,519,589,541,517,503,424],
 [1067,429,450,470,399,635,434,663,584,607,648,455,640,489,574,455,481],
 [1075,390,486,435,430,586,465,623,618,559,688,402,677,443,605,413,520],
 [1080,369,516,410,460,565,496,601,648,532,712,380,698,421,629,389,542],
 [1087,333,557,388,513,546,535,568,693,502,752,344,732,395,670,350,585],
 [1095,291,604,352,553,514,591,543,746,464,794,308,773,362,711,320,634],
 [1107,234,663,287,619,456,659,489,821,398,871,252,850,301,780,271,701]]
HAND=[
 [985,604,-114,677,-111,692,-94,653,-19,603,-12,583,-56,700,-16,787,56],
 [1000,575,-26,648,-25,658,-4,629,57,577,49,553,14,670,48,768,119],
 [1015,551,69,620,72,623,89,600,172,543,150,529,111,644,145,733,218],
 [1024,534,102,602,107,606,129,579,205,521,191,513,146,621,177,715,229],
 [1032,519,132,590,146,592,165,565,238,502,221,495,176,610,213,701,252],
 [1040,499,158,567,177,570,196,539,267,480,247,475,204,587,245,673,292],
 [1055,454,209,518,236,516,250,491,317,425,293,427,251,536,314,623,369],
 [1067,414,246,479,273,473,291,446,361,379,326,392,284,490,366,578,432],
 [1080,362,291,419,324,419,341,389,408,319,367,335,326,430,423,517,494],
 [1105,240,418,300,455,303,470,265,534,195,482,214,435,298,546,390,633]]
@lru_cache(None)
def soot():
    return sum(noise2d((360,360),f,156+i)*r for i,(f,r) in enumerate(((30,6),(12,4),(5,3),(2,2))))
def pale(im,t,s):
    if not (985<=t<1113):return
    big=frame(s)
    A,B,C,D,E,F,G,H=kf(t,BLOCK).reshape(-1,2)
    P,Q,R,S,T,U,V,W=kf(t,HAND).reshape(-1,2)
    light=kf(t,[[985,161,169,181],[1008,158,166,179],[1016,157,165,177],[1026,162,170,182],[1036,165,173,185],
                [1041,156,157,163],[1045,145,143,145],[1050,138,132,130],[1060,139,132,130],[1087,139,132,129],[1105,131,121,118]])
    shade=kf(t,[[985,132,141,152],[1008,133,141,153],[1016,132,140,152],[1036,135,143,155],[1045,111,110,113],[1055,97,87,80],[1087,94,84,78]])
    def face(c,*xy):poly(big,xy,c,s)
    # base planes
    if t<1033:
        W[1]-=line(t,985,47,1005,54,1015,44,1025,20,1032,0)
        P[1]-=line(t,985,0,1004,8,1011,17,1018,5,1024,0)
        Q[1]-=line(t,985,0,1004,6,1011,8,1019,3,1024,0)
        R[1]-=line(t,985,0,1008,6,1015,7,1023,0)
        P[0]+=line(t,985,0,1006,3,1012,7,1015,1,1021,0)
    # The shoulder is a tab on the main block. The far edge recedes at a
    # different rate from the upper corner as the body turns away.
    aa=A+[1,18]
    J=mix(H,F,.13)
    if t>=1021:
        A,aa,H,J,base=kf(t,[
            [1021,593,263,594,280,622,291,626,310,656,438],
            [1024,586,277,588,295,617,307,620,328,646,455],
            [1032,567,310,568,329,596,341,597,363,620,490],
            [1036,555,324,556,343,583,355,583,378,604,508],
            [1040,542,341,543,359,570,372,570,393,588,524],
            [1045,524,360,523,379,552,392,549,414,568,546],
            [1051,500,384,499,402,526,417,522,438,538,571],
            [1054,490,396,487,413,514,429,509,451,523,583],
            [1060,466,417,462,436,487,452,482,471,492,607],
            [1064,452,431,444,449,468,465,462,484,472,626],
            [1067,437,442,430,459,455,476,447,494,456,639],
            [1071,418,461,411,477,436,494,426,511,435,660],
            [1075,401,477,394,495,419,513,410,532,412,676],
            [1080,379,499,373,516,397,535,386,555,385,702],
            [1084,361,521,351,536,375,552,364,576,363,727],
            [1087,347,536,337,551,361,568,350,589,349,743],
            [1095,307,578,298,595,322,613,312,632,304,775],
            [1107,253,644,241,661,265,683,256,700,249,845]]).reshape(-1,2)
        B+=kf(t,[[1021,2,0],[1036,2,0],[1045,5,3],[1054,8,6],[1064,3,-2],[1075,3,-1],[1087,3,0],[1107,4,0]])
        C[1]+=line(t,1021,0,1036,0,1045,4,1052,3,1067,0,1075,-4,1084,1,1098,-4)
        F=base
        G[1]+=line(t,1035,0,1046,1,1056,-1,1064,-4,1077,1,1084,4)
    L=mix(A,B,.10)
    face(light*.96,L,B,C,D,E,F,J,H,aa,A)
    face(light,B,C,D,G,J,H,aa,A)
    face(shade,G,D,E,F)
    face(light*.99,H,J,F,G,G+(H-G)*.57)
    face(light*.99,A,B,B+[41,13],H,aa)
    face(light*.88,A,H+[2,-16],H,aa)
    if t<1029:
        step=18*ramp(t,1029,1022)
        face(light*.98,B,B+[-8,12],B+[-step,14],B+[-step+4,32],A,H,H+[22,-33])
    # Square stepped cuff on the rear arm. Wrist sits underneath the bright block.
    P+=kf(t,[[995,0,0],[1008,-4,1],[1016,0,-4],[1025,2,0],[1036,0,0],[1045,3,0],[1055,0,0]])
    U+=kf(t,[[1008,0,4],[1016,0,-4],[1025,-1,0],[1036,-1,-2],[1045,2,-1],[1054,0,0]])
    R+=kf(t,[[1016,0,0],[1036,0,0],[1045,5,0],[1057,5,0],[1068,0,0]])
    Q+=kf(t,[[1008,1,0],[1016,1,-2],[1025,3,4],[1036,2,0],[1045,7,0],[1055,5,0],[1068,0,0]])
    S+=kf(t,[[1008,-4,8],[1016,2,0],[1024,0,12],[1036,-7,9],[1045,-7,10],[1053,-7,12],[1068,0,0]])
    W+=kf(t,[[1008,0,-8],[1016,0,-6],[1025,0,-3],[1036,0,-5],[1045,0,-6],[1055,0,-2],[1064,0,0]])
    c0=mix(R,W,.55); c1=c0+[9,1];c2=c1+[1,8]
    k=W-[49,-3]
    joint=B+[-1,0]
    heel=mix(joint,S,.57)-[0,4]
    # Extend under the plane of the far block to hide the seam at grazing angles.
    bridge=mix(B,C,.62)
    face(light, B+[-3,0],mix(B,joint,.54),k,W,bridge+[0,16],B+[9,19])
    face(light*.95,S,heel,joint,k,W,c2,c1,c0,R)
    face(light*.90,S,heel,joint,k,R+[0,31])
    face(light*.99,R,c0,c1,c2,W,k,mix(S,R,.49))
    face(light*.858,S+[1,-5],mix(S,R,.62),mix(k,R,.61),heel+[0,-3])
    face(light*.92,S,mix(R,S,.57),mix(R,k,.27),heel)
    face(light*.88,mix(S,R,.50),k-[13,-5],k-[2,-7],joint-[3,7],heel-[1,7])
    face(light*.86,mix(heel,k,.55),mix(heel,k,.53)-[0,24],mix(heel,k,.63)-[0,21],mix(heel,k,.62)+[3,4])
    face(light,R,c0,c1,c2,W,k+[-3,-1],mix(R,S,.37))
    path(big,[R+[0,8],c0+[0,7],c2+[-2,5],W+[-6,2]],light*.965,2.,s)
    # Foreface and side of the raised fist.
    mid=U+[42, line(t,1008,0,1016,5,1036,10,1056,14)]
    edge=Q-[11,5];ridge=Q-[11,2]
    lip=T+[line(t,1008,18,1016,18,1035,26,1047,31),line(t,1008,3,1016,3,1036,6,1051,10)]
    ear=lip+[1,line(t,1008,5,1023,8,1046,9)]
    bead=S-[0,line(t,1008,10,1016,10,1036,10,1056,11)]
    cap=bead-[0,13]
    wall=lip-[1,10]
    face(light*.89,P,Q,R,bead,ear,lip,T,U)
    face(light,P,edge,ridge,Q,R,cap,wall,mid,U)
    face(shade,U,mid,wall,lip,T)
    face(light*1.019,mid,edge,ridge,Q,R,cap,wall)
    face(shade*1.037,wall,cap,bead,ear,lip)
    face(light*.94,mix(Q,R,.50),R,S+[-1,-3],bead,cap)
    path(big,[U,mix(U,P,.85),P,edge],light*.89,1.65,s)
    path(big,[edge,ridge,Q],light*.71,1.1,s)
    path(big,[R,bead],light*.855,1.87,s)
    # Two staggered fronts of an expanding square mosaic.
    if t<1016:
        if t<1000:
            face(light,[626,63],[720,56],[720,148],[671,151])
        d=11.76
        j=min(30,int(t-985))
        top=(15,14,13,13,12,12,11,10,10,9,9,8,7,7,6,6,5,4,4,3,3,3,3,2,2,2,2,1,1,1,1)[j]
        col=(58,57,56,56,55,55,55,54,54,53,53,52,52,52,52,52,52,51,51,51,51,50,49,49,48,48,47,47,46,46,45)[j]
        first=(58,57,57,56,56,56,57,57,57,57,57,57,57,57,57,56,57,57,56,57,56,54,51,53,52,50,49,48,47,47,46)[j]
        x=np.floor((np.arange(720*s)/s+.3)/d).astype('i')
        y=x[:,None]
        dx=np.maximum(col,np.rint(first-np.maximum(y-top,0)*2.85))
        show=(x>=dx)&(y>=top)
        show[:,round(s*line(t,985,716.7,997,717.,1004,718.5,1008,720.)):]=False
        big=cv.bitwise_and(big,big,mask=np.uint8(show)*255)
    if t>1037:
        # Scattered flecks travel with the upper face of the cube.
        noise=noise2d((112,112),10,668)+noise2d((112,112),3.5,689)*.34
        # A signed film grain leaves areas outside each projected plane untouched.
        scuff=np.zeros(big.shape[:2],np.float32)
        for plane in ([A,B,G,F],[B,C,D,G],[G,D,E,F]):
            scuff+=warp(noise,plane,s)
        big=cv.add(big,alpha3(np.int16(np.rint(scuff*(1.76*smooth(t,1037,1048))))),dtype=cv.CV_8U)
    if t>=1049:
        y,x=np.mgrid[:360,:360].astype(np.float32)
        # Smoke front travels in screen space as the lettering turns.
        th=line(t,1049,156,1052,218,1054,245,1056,267,1058,280,1060,309,1062,325,
                1064,347,1067,378,1069,396,1071,419,1074,452,1076,469,1078,482,
                1080,500,1083,523,1086,548,1089,578,1092,606,1095,629,1099,663,
                1101,675,1105,710,1110,763,1113,793)
        slant=line(t,1052,.09,1057,.058,1060,.125,1064,.098,1067,.147,1073,.202,1077,.151,1081,.182,1085,.14,1091,.16,1098,.184,1105,.116)
        front=th+slant*(x*2-W[0]+54)+soot()*line(t,1053,.52,1057,.34,1064,.16,1070,.13,1078,.2,1087,.21,1099,.19)
        d=(y*2-front)
        alpha=np.clip(.55+d*line(t,1052,.044,1058,.033,1063,.048,1071,.055,1078,.064,1084,.047,1093,.054,1104,.054),0.,1.)
        low=np.clip(1.+d/135,0.,1.)
        alpha=np.maximum(alpha,low*line(t,1052,.80,1054,.67,1057,.52,1060,.485,1062,.39,1064,.28,1067,.129,1070,.043,1075,.016,1080,.009,1091,.002))
        opacity=size(np.uint8(alpha*255),720*s)
        big=cv.multiply(big,alpha3(opacity),scale=1./255)
    if t>=1049:
        # The see-through arm should cover branches only as much as the body is still visible
        bw=np.uint8(np.minimum(big[:,:,1].astype('f')*2.72,255.))
    else:bw=cv.compare(big.max(axis=2),3,cv.CMP_GT)
    # Softly varying joint occlusion and a small amount of box-filtered scatter.
    big=cv.addWeighted(big,.84,blur(big,4.8*s),.16,0)
    if t<1078:
        x0=max(0,int((U[0]-10)*s));x1=min(720*s,int((W[0]+24)*s))
        y0=max(0,int((P[1]-4)*s));y1=min(720*s,int((W[1]+39)*s))
        if x0<x1 and y0<y1:
            zone=big[y0:y1,x0:x1]
            zone[:]=cv.addWeighted(zone,.75,blur(zone,s*3.5),.25,0)
            if t>=1045:
                pin=mix(heel,k,.64)+[-3,0]
                dark=zone.copy()
                poly(dark,np.float32([pin+[-3,0],pin+[9,3],pin+[0,-10]])-[x0/s,y0/s],(48,40,37),s)
                zone[:]=over(zone,dark,smooth(t,1046,1052)*.96*smooth(t,1070,1065))

    soft=line(t,985,.91,1000,1.15,1020,1.22,1044,.93,1066,.91,1104,.95)
    r,g,b=cv.split(blur(big,s*soft))
    a=s*line(t,985,1.45,1008,.96,1021,.69,1036,.42,1055,0,1085,.39,1105,.16)
    big=cv.merge((shift(r,a),shift(g,-a*.81),b))
    im[:]=cv.add(big,cv.multiply(im,alpha3(255-blur(bw,s*soft)),scale=1/255))
