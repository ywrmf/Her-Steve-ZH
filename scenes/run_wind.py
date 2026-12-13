"""The wind farm. Blades have independent projected angles and changing
exposure. Two field layers and the sky use different camera distances."""
from .run_land import *
from .run_sunset import grass,stone_clouds,sunset,leaves

@lru_cache(1)
def dusk():
    p=Plate(73,'281e5b')
    x,y=p.coords()
    base=swatch(y,-30,'192846',41,'2e4084',121,'5258b0',189,'8b7bc0',
                250,'c893bc',312,'fdb4a1',365,'fec571',426,'ffe681')
    base+=0
    im=base+(p.noise((42,17),147)*3.2+p.noise(7,180)*1.52)[:,:,None]
    im+=rolloff(x,y,342,351,232,131)[:,:,None]*np.float32([57,38,44])
    im-=np.power((x-345)/394,4)[:,:,None]*np.float32([22,28,46])
    p.paint(im)
    R=rng(94)
    for i in range(44):
        a,b=R.uniform(-24,721),R.uniform(30,378)
        p.rectangle('ae8ec8',a,b,a+R.uniform(1,8),b+R.uniform(1,4))
    # Two stepped, sunset-lit banks.
    stone_clouds(p,R,[(47,170,91,49),(81,201,102,31),(185,217,44,15),
                      (215,229,35,12),(258,232,25,7)],
                 ('cc6e74','fac06b','bc6276','fa985c'),1.31)
    p.polygon('d97870',-40,87,73,93,126,107,184,110,258,136,158,137,
              141,159,173,190,190,202,204,228,259,237,204,243,124,224,51,241,-19,257)
    stone_clouds(p,R,[(-10,123,83,51),(59,105,55,25),(97,98,24,14),
                      (130,117,26,6),(160,115,26,7),(188,121,26,5),
                      (4,199,67,30),(50,189,51,23),(112,179,29,17)],
                 ('efb54b','ffca59','e9a94a','f8cb61'),1.1)
    p.line('f8a85f',6,185,124,220,134,253,134)
    p.line('ffd769',5,249,233,276,234,330,241)
    p.line('f9c65f',3,69,236,148,239)
    stone_clouds(p,R,[(491,255,69,31),(520,263,52,32),(557,288,32,17),
                      (622,298,31,8),(441,278,32,10),(409,293,38,8)],
                 ('dd8181','efac73','ce7588','f69b61'),1.3)
    p.polygon('e48784',372,303,420,274,453,262,502,223,551,227,589,292,665,303,
              583,305,551,301,490,303,476,301)
    stone_clouds(p,R,[(412,294,32,5),(438,280,39,9),(463,264,31,14),
                      (495,237,27,17),(531,223,20,8),(488,277,37,12)],
                 ('ffce50','ffdb70','f8b74c','ffe675'))
    p.line('ffdb66',4,587,293,664,300)
    p.line('ffe587',4,291,304,411,303)
    p.line('e88b8a',5,503,303,534,304,550,297,590,303,663,305)
    for a,b in [(182,259),(207,282),(253,197),(273,188),(609,248),(610,247),
                (123,325),(91,343),(687,95),(172,344)]:
        p.circle('ffea8a',a,b,R.uniform(2.,4.2))
    # soft fill light in the bottom of the cloud
    im=p.im.astype('f')
    im+=rolloff(x,y,467,283,72,40)[:,:,None]*np.float32([16,19,16])
    p.paint(im)
    return p.texture(3.55,1.92,.021,405,.51)

# The central turbine's three blades are observed in projection. Windings
# are unwrapped for smooth intermediate frames along the circular trajectory.
_ROT=[
 [2280,49,168.5,263,105],[2281,56,172,271,112],[2282,68,181,284,119],
 [2283,75,195,293,126],[2284,83,200,303,132],[2285,96,209,313,138],
 [2286,103,214,323,145],[2287,113,224,342,150],[2288,124,233,357,155],
 [2289,130,238,364,159],[2290,142,247,378,167],[2291,153,255,391,176],
 [2292,164,264,402,186],[2293,169,268,408,192],[2294,180,278,420,202],
 [2295,190,287,430,213],[2296,195,292,436,219],[2297,204,305,445,229],
 [2298,210,314,453,234],[2299,219,325,463,243],[2300,228,341,472,249],
 [2301,232,348,478,252],[2302,240,360,489,257],[2303,245,366,494,260],
 [2304,252,374,500,270],[2306,264,394,514,278],[2308,278,409,536,291],
 [2310,303,428,550,318],[2312,314,441,562,332],[2314.5,330,455,571,345]]
_HUB=[
 [2280,475,157,702,190,222,339],[2285,473,154,696,182,216,337],
 [2291,469,150,689,174,211,333],[2292,468,149,687,170,210,333],
 [2295,464,145,680,165,207,333],[2298,462,142,679,161,205,333],
 [2303,464,139,686,153,209,334],[2304,464,137,686,153,208,333],
 [2310,469,132,696,147,214,329],[2315,477,126,705,138,224,324]]

def turbine(p,x,y,bx,by,h,angles,scale=1):
    k=scale
    near=k>.7
    p.polygon('34274f' if near else '846388',x-3*k,y,x+7*k,y,bx+8*k,by,bx-8*k,by)
    p.polygon('8b6890',x-3*k,y,x+2*k,y,bx+1*k,by,bx-8*k,by)
    p.polygon('ffd586',x-4*k,y,x-1*k,y,bx-4*k,by,bx-9*k,by)
    for a in angles:
        ax=math.radians(a);u=np.array([math.cos(ax),math.sin(ax)])
        v=np.array([-u[1],u[0]])*k
        center=np.array([x,y])
        reach=h*(.928+.08*abs(u[1]))
        tip=center+u*reach;root=center+u*12*k
        color='492c5d' if near else '875f8a'
        p.polygon(color,center-v*2,root-4*v,tip-v,tip+v,root+4*v,center+v*2)
        angle_lit=sat(.39-.52*u[1]-.34*u[0])
        c=vec('59366a')*(1-angle_lit)+vec('f7ae75')*angle_lit if near else vec('956d91')
        p.polygon(c,center-3*v,root-4.2*v,tip-1.1*v,tip+v,root+.6*v)
        if angle_lit>.6:p.line('f6c67f',1.56*k,root-3.3*v,tip-1.1*v)
    p.rectangle('cf8873' if near else 'a37992',x-7*k,y-7*k,x+13*k,y+5*k)
    p.oval('efb07a' if near else '876389',x,y,11*k,6*k)
    p.circle('ffd998' if near else '977395',x-7*k,y,3*k)

def sky_cam(t):
    x,y,b=kf(t,[[2280,4,7,.041],[2286,4,5,.037],[2292,2,2,.022],
                [2298,0,0,0],[2303,2,-1,-.008],[2304,3,-4,-.009],[2314.5,14,-6,-.009]])
    return camera(1.,x,y,0,(360,360),b)

def wind_sky(t,s,rotors=True):
    P=sky_cam(t)
    bg=dusk().view(P,s)
    if not rotors:return bg
    return rotors_over(bg,t,s)

def rotors_over(bg,t,s):
    P=sky_cam(t)
    x,y,r,h,x1,y1=kf(t,_HUB)
    a,b,c,d=kf(t,_ROT)
    p=Plate(0)
    turbine(p,x,y,x+6,437,144,[a,b,c],1)
    turbine(p,r,h,r+34,435,104,[d,d+117,d+239],.79)
    alt=216+(t-2292)*4.95
    turbine(p,x1,y1,x1+1,433,59,[alt,alt+96,alt+178],.41)
    for j,(u,v,h0) in enumerate([(146,367,25),(167,399,11),(562,358,26),(572,395,11),(617,392,15)]):
        xx,yy=through(P,[u,v])[0]
        angle=34+j*23+(t-2292)*(7.7-.77*j)
        turbine(p,xx,yy,xx+3,433,h0,[angle,angle+120,angle+240],.18 if h0>20 else .12)
    return under(bg,size(p.im,720*s))

@lru_cache(1)
def meadow():
    p=Plate((295,252))
    x,y=p.coords()
    R=rng(428)
    horizon=hline(x,(-241,402,0,420,180,427,257,425,404,414,551,404,716,406,932,399))
    edge=fade(y-horizon+p.noise(4,3)*1.62,-.3,.8)
    depth=y+x*.077
    n=p.noise((14,6),553)*.78+p.noise(4,542)*.58
    v=swatch(depth,418,'a09233',442,'586322',461,'4c591e',475,'383a1e',484,'282930',
            488,'baa02e',498,'9c882e',510,'687427',528,'525e25',548,'435620',615,'152b21',699,'0c1822')
    v+=n[:,:,None]*np.float32([17,15,8])
    v+=rolloff(x,y,303,430,183,39)[:,:,None]*np.float32([51,42,8])
    v-=(np.abs(x-358)/510)[:,:,None]*np.float32([5,12,-12])
    p.paint(v,edge)
    # Red path tapering to a narrow vanishing point.
    u=(x-362.)/(np.maximum(1,y-427)*.96+2.)
    inside=fade(np.abs(u)+n*.056,1.,.8)*fade(y,437,462)
    path=swatch(y,429,'956040',489,'c7502f',546,'b64b34',611,'853932',704,'4a2229')
    path=path+(p.noise((32,14),134)*.52+p.noise((12,5),135)*.42)[:,:,None]*np.float32([38,22,14])
    path-=limit((u*.99)**2)[:,:,None]*np.float32([79,21,-6])
    path+=rolloff(x,y,355,597,120,173)[:,:,None]*np.float32([41,24,14])
    p.paint(path,inside)
    for _ in range(175):
        y0=R.uniform(468,771);x0=361+R.uniform(-.75,.75)*(y0-436)
        w=R.uniform(2,9)*(y0-432)/129
        p.oval(R.choice(['e48b42','ab523d','541f2b','ecb347','d3653e']),x0,y0,w,.34*w)
    for _ in range(1424):
        u=R.uniform(-118,868);v=R.uniform(421,555)-.064*(u-318)
        if abs(u-362)<(v-430)*.86:continue
        if v<420-.02*(u-172):continue
        k=max(1,(v+u*.054-430)/28.)*.63
        c=R.choice(['7c812b','b6a333','ede44f','f2bd48','a9a033','df7a5f','bf6188','8f4d79'])
        if v+u*.075<484:c=R.choice(['858142','536929','baa44f','ddd35e'])
        p.oval(c,u,v,k*1.45,k)
    return p.texture(2.8,1.33,.074,67,.53)

@lru_cache(1)
def flowers():
    p=Plate((288,239));R=rng(778)
    for side in [-1,1]:
        for yy in range(489,835,9):
            for j in range(32):
                k=(yy-444.)*.187
                i=363+side*(R.uniform(.79,.99)*(yy-438)+R.uniform(-13,472))
                y=yy+R.uniform(-12,12)-.093*(i-335)
                if min(i,720-i)<-234:continue
                tall=k*R.uniform(.41,1.09)
                blooms=('dc7357','c4497e','f68b4f','a2478b','ffde58') if yy<652 and R.random()<.33 else ()
                dark,lit=('34491b','7b8127') if yy<545 else ('182b23','536111') if yy<626 else ('0e1a24','33441b')
                grass(p,R,i,y,tall,dark,lit,blooms)
    return p.texture(3.21,1.1,.072,89,.43)

def meadow_view(t,s,bg):
    u=t-2298
    du=u if u>=-5 else -5+3.34*math.tanh((u+5)/3.34)
    j=.0041*min(3.6,max(-7,u))
    tx=.46*u;ty=-.251*u
    bank=kf(t,[[2280,.039],[2292,.018],[2298,0],[2303,-.014],[2315,-.034]])[0]
    m=camera(1+j,tx,ty,du*.000107,(355,416),bank)
    f=camera(1+j,tx,ty,du*.000121,(355,416),bank)
    return under(under(bg,meadow().view(m,s,edge=cv.BORDER_REPLICATE)),flowers().view(f,s,edge=cv.BORDER_REPLICATE))

def wind_scene(t,s):
    if t>=2292:return meadow_view(t,s,wind_sky(t,s))
    x,y=np.ogrid[.5:720,.5:720][::-1]
    # The old mountain silhouettes and cabin dissolve through the wind farm.
    l=wind_sky(t,s,False)
    cabin=sunset(t,s)
    a=fade(y,246,380)*.32+rolloff(x,y,621,390,133,71)*.31+rolloff(x,y,135,341,178,53)*.21
    l=over(l,blur(cabin,6.3*s),size(mask8(limit(a)),720*s))
    b=meadow_view(t,s,rotors_over(l,t,s))
    old=fade(y,441,545)*line(t,2280,.38,2289,.26,2291,.18)
    b=over(b,cabin,size(mask8(old+0*x),720*s))
    b=leaves(b,t,s)
    shadow=rolloff(x,y,126,636,188,144)+rolloff(x,y,610,611,170,158)
    b=over(b,blur(grade(b,(.46,.67,.86),(4,3,7)),1.2*s),size(mask8(limit(shadow)),720*s))
    m=mask8(limit(.09+np.abs((x-360)/380)**2*.26+fade(y,406,590)*.24))
    b=over(b,grade(b,.32,(8,13,21)),size(m,720*s))
    return blur(b,1.61*s)
