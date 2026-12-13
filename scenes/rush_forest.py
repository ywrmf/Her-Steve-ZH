"""Bioluminescent grove. Sparse square lamps mark the pan and ensuing tilt.

Geometry is authored in a local forest plane at frame 1935. Trunk, hanging
lights, back grass, helmets and foreground foliage are at separate depths.
"""
from scenes.rush_paint import *
from scenes import rush_grove_cast as actors

# Left corner and width of the orange crown, square lamp centre, and slim lamp.
_LIGHTS=[
 [1924,-203,85,171,-391,6,-422,147],
 [1925,-91,88,169,-279,9,-309,150],
 [1926,58,90,162,-132,11,-165,154],
 [1927,136,94,162,-35,14,-69,158],
 [1928,204,98,162,33,27,2,167],
 [1929,262,104,162,93,37,61,175],
 [1930,313,112,160,145,44,113,182],
 [1931,356,121,159,188,52,156,191],
 [1932,392,132,159,225,63,194,201],
 [1933,424,144,157,258,76,227,212],
 [1934,452,156,154,287,89,255,224],
 [1935,475,172,154,311,104,281,240],
 [1936,495,188,153,333,121,303,254],
 [1937,512,204,152,352,140,322,271],
 [1938,528,224,149,369,159,340,290],
 [1939,540,246,148,384,182,355,310],
 [1940,552,268,147,398,206,369,332],
 [1941,566,294,142,413,233,385,357],
 [1942,576,322,140,426,261,398,383],
 [1943,584,352,137,438,293,410,413],
 [1944,589,386,134,446,328,420,445],
 [1945,593,422,131,454,365,428,480],
 [1946,595,464,125,460,407,434,518],
 [1947,594,508,124,463,453,438,560],
 [1948,592,556,119,464,503,441,608],
 [1949,588,610,112,465,559,442,658],
 [1950,581,666,108,463,618,442,713],
 [1951,574,730,103,462,679,441,770],
 [1952,565,799,98,460,747,440,836],
 [1953,554,872,95,458,818,438,905],
 [1954,537,949,90,455,892,434,981]]
def lights(t):return kf(t,_LIGHTS)
def forest_map(t):
    px,py,w,sx,sy,tx,ty=lights(t)
    k=w/154.
    return (px-475.*k,py-172.*k,k)

def canopies(im,t,s):
    px,py,w,sx,sy,tx,ty=lights(t)
    x,y=coords()
    dx,dy,k=forest_map(t)
    u=(x-dx)/k
    v=(y-dy)/k
    # Cool mist and several trunks, each cut in uneven steps.
    dark=spot(u,v,168.,-29.,211.,162.)
    sky=spot(u,v,312.,259.,395.,361.)
    lightsource=spot(u,v,526.,236.,211.,183.)
    low=spot(u,v,327.,412.,258.,148.)
    blue=spot(u,v,450.,406.,173.,157.)
    gate=spot(u,v,670.,332.,149.,139.)
    color0=(4.,22.,30.)+color(sky,(2.,35.,33.))
    color0+=color(low,(20.,16.,23.))
    color0+=color(lightsource,(1.,8.,0.))
    color0+=color(blue,(26.,3.,7.))
    color0+=color(gate,(16.,-7.,2.))
    color0+=color(spot(u,v,769.,280.,111.,147.),(46.,-15.,-4.))
    hit=smooth(t,1926.,1935.)
    color0+=color(spot(u,v,247.,308.,385.,181.)*(1.-hit),(-13.,10.,2.))
    color0+=color(spot(u,v,419.,183.,166.,207.)*(1.-hit),(-12.,9.,4.))
    # One large dark branch cuts diagonally across the far wall.
    lattice=hashgrid(u,v,24.,23.,seed=842)*1.88
    lattice+=hashgrid(u,v,49.,56.,seed=843)*1.48
    lattice+=hashgrid(u,v,12.,12.,seed=844)*.986
    lattice+=hashgrid(u,v,64.,162.,seed=845)*.83
    color0+=color(lattice,(.84,1.37,1.48))
    q=np.floor((v+9.)/23.)
    step=491.-np.clip(q-1.,0.,9.)*11.
    slope=((u>step)&(u<step+39.))&(v<243.)
    color0-=color(slope,(3.,14.,11.))
    color0-=color((v<110.)&(v>81.)&(u>492.),(3.,14.,15.))
    color0-=color((u>557.)&(v<431.)&(v>156.),(6.,8.,9.))
    color0-=color((u>554.)&(v<171.)&(v>152.),(3.,5.,12.))
    color0-=color((u>389.)&(u<415.)&(v>189.)&(v<356.),(6.,13.,6.))
    color0-=color((u>314.)&(u<328.)&(v>218.)&(v<315.),(6.,12.,9.))
    color0-=color((u>318.)&(u<425.)&(v>303.)&(v<325.),(5.,11.,8.))
    color0+=color((u>328.)&(u<393.)&(v>194.)&(v<312.),(8.,6.,5.))
    color0-=color((u>433.)&(u<467.)&(v>4.)&(v<56.),(7.,16.,9.))
    # Silhouettes along the left wall become visible during the upward tilt.
    for x0,x1,y0,h,d in [(-335,-306,170.,291.,.8),(-266,-214,57.,478.,.71),
                         (-129,-88,158.,402.,.912),(-61,-42,108.,414.,1.),
                         (26,67,192.,329.,.484),(186,214,248.,201.,.76)]:
        mask=(u>x0)&(u<x1)&(v>y0)&(v<y0+h)
        color0-=color(mask*d,(3.,19.,14.))
    # Violet bark, squared ash boughs, and luminous mineral inclusions.
    trunk_defs=[(-204.,-167.,363.,570.,0),(-62.,-26.,368.,555.,0),
                (60.,125.,369.,509.,1),(211.,231.,354.,433.,0),
                (282.,315.,345.,454.,1),(405.,468.,349.,440.,1),
                (595.,663.,332.,459.,1),(745.,830.,189.,444.,1)]
    for i,(a,b,c,d,fleck) in enumerate(trunk_defs):
        if a*k+dx>724 or b*k+dx< -4:continue
        m=(u>=a)&(u<b)&(v>=c)&(v<d)
        narrow=(u-a)/(b-a)
        tall=(v-c)/(d-c)
        st=[42.,28.,36.]+color(spot(u,v,a+8.,c+30.,48.,96.),(27.,6.,6.))
        st+=color(spot(u,v,393.,393.,137.,77.)*hit,(8.,15.,19.))
        st-=color(fade(narrow,.55,.84)+np.zeros_like(v),(14.,5.,6.))
        st+=color(lattice,(1.47,.58,.64))
        if fleck:
            iv=np.floor((v-c)/6.)
            col=np.floor((u-a)/5.)
            run=((col-iv//2)%6.)
            n=hashgrid(u,v,15.,9.,seed=849+i,mode='uniform')
            lines=(run<1.)&(n<.53)
            st+=color(lines*(.21+.71*hit),(13.,44.,49.))
            st+=color(((col+iv)%10==1.)*(n>.49),(13.,18.,23.))
        if i in (2,4,5,7):
            lit=(narrow>.09)&(narrow<.38)&(tall>.88)&(tall<.925)
            st+=color(lit*hit,(80.,59.,14.))
        color0=np.where(m[...,None],st,color0)
    # Backlight catches transparent leaves in front of empty openings.
    outer=1.-.206*((x-362.)/386.)**2
    outer-=.092*fade(-u,112.,320.)
    color0*=outer[...,None]
    color0+=color(spot(u,v,30.,363.,313.,126.),(0.,4.,2.))
    color0+=color(spot(u,v,336.,221.,304.,199.),(-15.,3.,2.))
    color0-=color(spot(u,v,539.,233.,166.,169.),(19.,4.,4.))
    color0-=color(spot(u,v,412.,206.,324.,226.)*(1.-smooth(t,1928.,1932.)),(2.,18.,16.))
    color0+=color(spot(u,v,58.,245.,177.,182.)*smooth(t,1930.,1935.),(3.,5.,6.))
    color0-=color(spot(u,v,112.,133.,92.,208.),(2.,15.,13.))
    # A stepped canopy against the very dark mountain range, softly out of focus.
    crowns=np.interp(u,[-600.,-221.,-149.,-92.,-31.,27.,75.,132.,186.,212.,
                    272.,322.,363.,393.,462.,517.,603.,686.,793.,1054.],
                   [-69.,-59.,-39.,0.,-14.,18.,62.,187.,143.,117.,
                    59.,4.,-26.,27.,-21.,-51.,-109.,-65.,-38.,-49.])
    crowns+=hashgrid(u,0.,34.,seed=863)*14.
    alpha=fade(v-crowns,-91.,94.)
    cavity=(u>433.)&(u<466.)&(v>0.)&(v<47.)
    alpha*=1.-cavity*.77
    alpha*=1.-smooth(t,1951.5,1954.)
    glimmer=spot(x,y,sx,sy,52.,47.)*line(t,1926,.65,1931,.96,1937,1.,1945,.93,1951,.67)
    color0+=color(glimmer,(30.,17.,2.))
    im[:]=over(im,grow(byte(color0),s),grow(byte(alpha*255.),s))

def glowing_tree(im,t,s):
    px,py,w,sx,sy,tx,ty=lights(t)
    x,y=coords()
    dx,dy,k=forest_map(t)
    if py<721:
        # Stacked gold squares clothe the rim of the asymmetric crown.
        u=(x-px)/k
        v=(y-py)/k
        n=hashgrid(u,v,8.,7.,seed=869)
        n+=.46*hashgrid(u,v,4.,4.,seed=870)
        taper=fade(v,27.,84.)
        top=(u>=.5)&(u<154.)&(v>=13.)&(v<44.)
        top|=(u>=39.)&(u<109.)&(v>=0.)&(v<19.)
        top|=(u>=68.)&(u<141.)&(v>=41.)&(v<47.)
        glow=spot(u,v,64.,24.,86.,44.)
        fall=spot(u,v,8.,25.,47.,35.)
        gold=[197.,98.,12.]+color(glow,(27.,47.,13.))
        gold+=color(fall,(15.,41.,24.))
        gold+=color(n,(11.,19.,8.))
        for a,b,ww,hh,z in [(22.,28.,16.,12.,.72),(45.,4.,14.,9.,.91),(103.,24.,11.,10.,.81),
                             (63.,14.,23.,17.,.7),(72.,7.,18.,6.,1.03),(120.,32.,20.,9.,.67)]:
            gold+=color((u>a)&(u<a+ww)&(v>b)&(v<b+hh),(18.*z,34.*z,19.*z))
        # Stem, progressively cooler and more translucent toward its base.
        stem=(v>=27.)&(u>=37.)&(u<102.)&(v<278.)
        stem|=(v>=33.)&(v<89.)&(u>=33.)&(u<40.)
        stem|=(v>=171.)&(v<272.)&(u>=26.)&(u<45.)
        growth=spot(u,v,65.,47.,33.,80.)
        core=[35.,38.,49.]+color(growth,(117.,1.,0.))
        core+=color(spot(u,v,57.,36.,55.,30.),(23.,2.,-6.))
        core+=color(hashgrid(u,v,15.,23.,seed=860),(10.,3.,4.))
        core-=color(fade(v,73.,134.)+np.zeros_like(u),(18.,0.,0.))
        core-=color((u>88.)&(v>54.),(17.,4.,5.))
        core+=color((v>50.)&(v<84.)&(u>=48.)&(u<74.),(17.,0.,0.))
        core+=color(spot(u,v,58.,210.,32.,106.)*smooth(t,1930.,1936.),(1.,20.,31.))
        darkness=.88+.14*smooth(t,1926.,1932.)
        phase=line(t,1925,.868,1927,.912,1929,.954,1932,.97,1935,1.,1939,.985,1944,.93,1950,.86)
        shape=np.where(stem[...,None],core*darkness,gold*phase)
        opacity=np.maximum(top*1.,stem*(1.-.47*fade(v,104.,270.)*smooth(t,1929.,1935.)))
        im[:]=over(im,grow(byte(shape),s),grow(byte(opacity*255.),s))
        if t<1932:
            trail=line(t,1925,.87,1927,1.,1929,.89,1931,.468,1932,0.)
            blend=spot(u,v,-15.,22.,44.,18.)
            im[:]=screen(im,grow(byte(color(blend*trail,(46.,34.,5.))),s))
        halo=spot(u,v,63.,19.,74.,24.)*phase
        halo+=.51*spot(u,v,56.,44.,44.,41.)
        im[:]=screen(im,grow(byte(color(halo,(27.,14.,1.))),s))
    # A hanging square lamp and a sliver of a second light.
    if tx> -100 and sy<742:
        light_scale=line(t,1925,.74,1929,.72,1931,.921,1933,1.,1939,1.,1945,.93,1951,.677,1952,.38)
        for lx,ly,ww,hh,c,amt,offset in [
                (sx,sy,30.,28.,(174,113,40),.73,0.),
                (tx,ty,13.,31.,(207,148,38),1.,1.)]:
            ww*=k;hh*=k
            a=rgb(np.array(c)*light_scale)
            box(im,lx-ww*.5,ly-hh*.5,lx+ww*.5,ly+hh*.5,a,s)
            box(im,lx-ww*.37,ly-hh*.19,lx+ww*.31,ly+hh*.45,rgb(np.array(a)+[3,13,6]),s)
            box(im,lx-ww*.04,ly-hh*.49,lx+ww*.42,ly-hh*.23,rgb(np.array(a)-[24,32,7]),s)
            aura=(spot(x,y,lx,ly,ww*.65,hh*.73)+spot(x,y,lx,ly,41.,59.)*.24)*light_scale
            im[:]=screen(im,grow(byte(color(aura*amt,(52.,29.,8.))),s))

def lower_wall(im,t,s):
    # Short vertical timbers, a ridge and points of amber light beyond the ferns.
    dx,dy,k=forest_map(t)
    def P(u,v):return dx+k*u,dy+k*v
    def R(a,b,c,d,col):box(im,*P(a,b),*P(c,d),col,s)
    R(-252,494,95,529,(28,51,43))
    for i in range(8):
        u=-238.+i*34.;y=493.+[-8.,3.,-4.,-2.,5.,0.,-1.,1.][i]
        R(u,y,u+31,y+102,(25,56,51))
        R(u,y+1.,u+26.,y+4.,(55,70,49))
    R(231,460,537,482,(42,44,57))
    R(245,462,510,469,(39,68,74))
    R(364,398,450,451,(46,48,48))
    R(595,443,697,469,(45,36,44))
    for u,v in [(-61.,571.),(-14.,580.),(-83.,584.),(67.,556.),(285.,536.),(293.,544.),
                (314.,519.),(289.,440.),(492.,395.),(502.,404.),(659.,469.)]:
        R(u,v,u+4.8,v+9.,(185,111,45))
        R(u+1.,v+2.,u+4.,v+7.,(224,186,98))

def bush_head(dst,u,v,d,base,shift,g):
    # Flattened polygon top, then step toward the shaded sides.
    c=np.float32(base)
    dim=g.uniform(.82,1.14)
    def part(p,lit):
        xy=np.float32(p)*d+np.float32([u,v])
        poly(dst,xy,pix(c*lit*dim),1,aa=False)
    part([(-.63,-.26),(-.36,-.48),(.32,-.48),(.55,-.18),(.52,.36),(.15,.61),(-.48,.45)],.79)
    part([(-.52,-.32),(.13,-.45),(.36,-.18),(.17,.47),(-.42,.37)],.946)
    part([(-.53,-.33),(-.28,-.53),(.27,-.48),(.42,-.3),(.05,-.21),(-.32,-.19)],1.17)
    if shift:
        part([(.12,-.2),(.48,-.41),(.5,.10),(.24,.28)],1.07)

@lru_cache(4)
def flowers(passno):
    g=rng(866+passno)
    a=frame(1,0,(1360,468),4)
    if passno==0:
        # Distant bank of dense square blue leaves.
        for j in range(15):
            for i in range(82):
                u=i*17+g.uniform(-7.,7.)
                x=u-300.
                v=49.+j*10.+g.uniform(-22.,16.)+16.*np.sin(x/79.)
                d=g.uniform(10.,28.)
                cold=1.-smooth(x,193.,417.)
                depth=smooth(j,1.,13.)
                green=1.-smooth(x,203.,596.)
                cc=np.array([13.,71.,79.])+np.array([0.,19.,6.])*green
                cc+=np.array([5.,19.,15.])*(1.-depth)
                cc+=np.array([2.,6.,0.])*np.sin(x/81.)
                cc*=g.uniform(.72,1.28)
                cc*=1.-.41*depth
                if i%3:
                    bush_head(a,u,v,d,cc,False,g)
                else:
                    box(a,u-d*.47,v-d*.75,u+d*.51,v+d*.34,pix(cc),1)
        # Lower rows fall away into shadow.
        box(a,0,209,1360,468,pix((7,55,55)))
    if passno in (1,2):
        near=passno==2
        centers=[(-201,137,231,114),(-16,150,225,109),(95,106,107,80),
                 (229,61,123,120),(306,67,77,88),(492,53,122,133),
                 (635,76,188,153),(783,97,169,132),(921,154,189,164)]
        if near:
            centers=[(3,205,178,88),(136,221,182,96),(274,232,135,109),(355,196,74,105),
                 (423,213,100,91),(502,169,113,92),(562,134,123,98),(658,213,109,105),
                 (764,216,154,98),(862,195,196,92),(989,186,120,103)]
        q=[]
        for x0,y0,width,count in centers:
            for j in range(count):
                x=x0+g.normal()*width*.43
                dist=smooth(abs(x-x0),width*.13,width*.85)
                y=y0+g.uniform(-23.,164.)+dist*42.
                if near:
                    y+=g.uniform(-9.,14.)
                    if 289<x<380 and y<185.:y+=36.
                    if 630<x<720 and y<171.:y+=45.
                d=g.uniform(12.,33.)*(1.23 if near else 1.)
                q.append((y,x,d))
        for y,x,d in sorted(q):
            u=x+300.;v=y
            if not -41.<u<1401.:continue
            cc=np.array([10.,79.,83.])
            cc+=np.array([2.,19.,6.])*(1.-smooth(x,216.,438.))
            cc+=np.array([2.,9.,14.])*np.exp(-((x-393.)/220.)**2)
            gain=g.uniform(.57,1.31)*(1.-smooth(y,155.,368.)*.56)
            if near:gain*=g.uniform(.71,1.18)
            if x<158:gain*=.718
            cc*=gain
            path(a,[(u,v),(u+g.uniform(-16.,17.),v+g.uniform(24.,61.))],pix(cc*.567),max(3.,d*.236),1)
            bush_head(a,u,v,d,cc,near,g)
    return a

def brush(im,t,s,layer):
    if t>1947.5:return
    dx,dy,k=forest_map(t)
    offset=line(t,1925,-84.,1926,-69.,1927,-57.,1931,-22.,1935,0.,1939,12.,1945,24.)
    k*=1.+line(t,1925,.095,1931,.06,1935,0.,1945,-.03)
    drift=offset*(.66+.24*layer)
    px=dx-300.*k+drift
    py=dy+388.*k
    if layer==2:py-=line(t,1925,11.,1935,0.,1940,10.,1946,11.)
    amt=[.983,.735,.067][layer]
    leaf=flowers(layer)

    if layer==2:
        amt*=line(t,1925,.83,1928,.88,1932,.973,1937,1.,1940,.955,1945,.816)
    if layer==0:
        px-=line(t,1925,-29.,1935,0.,1943,29.)
    stamp(im,leaf,px*s,py*s,1360.*k*s,468.*k*s,amt)

def haze(im,t,s):
    if not 1924<=t<1946:return
    x,y=coords()
    dx,dy,k=forest_map(t)
    early=1.-smooth(t,1928.,1936.)
    v=(y-dy-413.*k)
    f=fade(v,32.,248.)*early
    # Veil of soft woodland shadow crossing the extreme foreground.
    xmid=dx+14.*k
    g=spot(x,y,xmid,dy+605.*k,219.,148.)
    g+=.58*spot(x,y,xmid-145.,dy+573.*k,91.,96.)
    g+=.27*spot(x,y,xmid+73.,dy+661.*k,92.,126.)
    a1=line(t,1925,.68,1929,.7,1931,.578,1933,.32,1935,.32,1937,.175,1939,.045,1942,.019,1945,0.)
    alpha=np.minimum(.936,.88*f+g*a1)
    alpha*=1.-.72*spot(x,y,dx+349.*k,dy+534.*k,111.,155.)*smooth(t,1930.,1933.)
    green=spot(x,y,xmid+223.,dy+401.*k,352.,263.)
    body=[5.,39.,40.]+color(green,(6.,26.,18.))
    body+=color(spot(x,y,dx+223.*k,dy+573.*k,163.,102.),(4.,9.,7.))
    body+=color(hashgrid(x-dx,y-dy,34.,38.,seed=867),(1.5,4.,3.2))
    # Unlike the hero's sharp helmet, these extreme near leaves are defocused.
    body=blur(np.float32(body),8.)
    im[:]=over(im,grow(byte(body),s),grow(byte(alpha*255.),s))
    if t<1934:
        mist=spot(x,y,dx+190.*k,dy+537.*k,271.,163.)*early
        im[:]=screen(im,grow(byte(color(mist,(2.,19.,17.))),s))

def forest(im,t,s):
    canopies(im,t,s)
    glowing_tree(im,t,s)
    lower_wall(im,t,s)
    brush(im,t,s,0)
    brush(im,t,s,1)
    dx,dy,k=forest_map(t)
    stamp(im,scattered_lights(),(dx-300.*k)*s,(dy+386.*k)*s,1360.*k*s,408.*k*s,line(t,1925,.48,1928,.562,1932,.505,1935,.47,1939,.38,1945,.31))
    glimmer(im,t,s)
    # Faint separation between the cool rear flats and the moving front grasses.
    x,y=coords(180,180)
    shiftx=dx+183.*k
    ty=dy+453.*k
    early=1.-smooth(t,1930.,1934.)
    shade=spot(x,y,shiftx,ty,191.,58.)
    shade+=spot(x,y,dx+424.*k,dy+465.*k,186.,84.)*.64
    shade+=spot(x,y,dx-146.*k,dy+506.*k,99.,98.)*.83
    removed=color(shade,(2.,15.,8.))
    removed+=color(spot(x,y,dx+456.*k,dy+422.*k,219.,101.)*early,(5.,8.,16.))
    im[:]=cv.subtract(im,grow(byte(removed),s))
    if t<=1944:
        im[:]=soft(im,s,line(t,1925,2.5,1928,1.9,1931,1.36,1935,1.03,1939,1.24,1944,1.62))
    actors.rose(im,t,s)
    actors.trailing(im,t,s)
    actors.second(im,t,s)
    actors.near(im,t,s)
    front_bank(im,t,s)
    haze(im,t,s)
    if 1927<=t<1944:
        # Variable focus as the viewing direction turns upward, leaving
        # the bright square tips high in frame and soft stalks below.
        x,y=coords(180,180)
        q=spot(x,y,dx+187.*k,dy+464.*k,135.,71.)
        shade=smooth(t,1931.,1934.)*(1.-smooth(t,1935.,1938.))
        im[:]=cv.subtract(im,grow(byte(color(q*shade,(2.,18.,12.))),s))
        near=fade(y,dy+471.*k,dy+681.*k)
        left=spot(x,y,dx+43.*k,dy+602.*k,153.,129.)
        low=near*line(t,1927,.941,1931,.821,1934,.583,1936,.492,1941,.419,1944,.24)
        low=np.minimum(.934,low+left*.43)
        im[:]=over(im,soft(im,s,8.2),grow(byte(low*255.),s))
        lift=(1.-smooth(t,1932.,1935.))*spot(x,y,dx+691.*k,dy+662.*k,165.,191.)
        im[:]=screen(im,grow(byte(color(lift,(6.,12.,17.))),s))
    if 1925<t<1949:
        x,y=coords()
        # Low-frequency colored haze and a trace of shifting block grain.
        sub=spot(x,y,dx+342.*k,dy+501.*k,222.,163.)
        shift=hashgrid(x-dx,y-dy,11.,12.,seed=889)+hashgrid(x-dx,y-dy,19.,22.,seed=890)*.537
        amount=fade(y,dy+172.*k,dy+538.*k)
        noise=color(shift*amount*.962,(3.96,3.62,4.46))
        im[:]=cv.add(im,grow(np.int16(np.rint(noise)),s),dtype=cv.CV_8U)
        near=spot(x,y,dx+349.*k,dy+508.*k,130.,161.)
        near*=line(t,1927,.12,1931,.25,1933,.493,1935,.436,1937,.287,1939,.156,1943,.09)
        im[:]=screen(im,grow(byte(color(near,(15.,10.,13.))),s))
        dark=spot(x,y,dx+490.*k,dy+564.*k,194.,126.)*smooth(t,1934.,1940.)
        im[:]=cv.subtract(im,grow(byte(color(dark,(1.,8.,6.))),s))
        glowim=soft(im,s,7.)
        im[:]=over(im,glowim,line(t,1928,.051,1930,.118,1933,.096,1935,.129,1939,.085,1947,.091))

@lru_cache(1)
def front_sprigs():
    # Independent foreground plants leave irregular gaps over the cast. The
    # bases are deep blue; pale square tips catch the green light from the left.
    g=rng(875)
    a=frame(1,0,(1360,478),4)
    sprigs=[]
    for x0,y0,spread,count in [(-26,236,165,25),(95,239,90,20),(209,232,93,25),
                         (287,223,45,21),(326,283,30,15),(386,270,23,12),
                         (436,251,21,18),(473,226,50,44),(548,198,52,39),
                         (603,152,49,37),(639,253,48,27),(718,242,64,23),
                         (842,250,121,48)]:
        for j in range(count):
            x=x0+g.normal()*spread*.69
            y=y0+g.uniform(-28.,112.)+abs(x-x0)*.315
            if 312<x<430 and y<191:continue
            if 635<x<711 and y<219:continue
            d=g.uniform(9.,29.)
            sprigs.append((y,x,d,g.uniform(.73,1.22),g.uniform(45.,135.)))
    for j,(x,y,d) in enumerate([(356,182,36),(297,209,33),(428,235,38),(502,247,39),
                     (482,211,27),(536,222,35),(558,185,26),(567,158,22),(616,137,29),
                     (566,237,34),(458,232,24),(404,249,18),(721,179,24),(735,206,24),
                     (653,243,24),(623,202,27),(636,219,20),(395,257,23)]):
        sprigs.append((y,x,d,1.21,94.))
    for y,x,d,hue,height in sorted(sprigs):
        u=x+300.;v=y
        cc=np.float32([9.,77.,84.])+np.float32([4.,22.,4.])*spot(x,y,194.,162.,289.,161.)
        cc+=np.float32([7.,11.,16.])*spot(x,y,404.,165.,113.,116.)
        cc*=hue*(1.-smooth(y,202.,343.)*.48)
        dx=g.uniform(-28.,34.)
        path(a,[(u,v),(u+dx*.62,v+height*.36),(u+dx,v+height)],
             pix(cc*.542),max(3.3,d*.234),1)
        if d>16:
            px,py=u+dx*.63,v+height*.39
            for sign in (-1,1):
                if g.uniform()<.33:continue
                size0=d*g.uniform(.25,.62)
                poly(a,[(px-2.,py),(px+size0*sign,py-size0*.89),
                        (px+size0*sign,py+size0*.1),(px+3.,py+size0)],pix(cc*.761))
        bush_head(a,u,v,d,cc,True,g)
        if d>21. and g.uniform()<.84:
            box(a,u-d*.39,v-d*.29,u-d*.14,v-d*.038,pix(cc*[1.03,1.21,1.16]))
    # A handful of larger heads sit in front of the lower block bodies.
    for x,y,d,base in [(356,177,33,(12,113,95)),(413,235,31,(9,114,100)),(496,205,33,(7,87,91)),
                         (556,161,25,(9,94,92)),(296,216,26,(11,82,81)),(648,173,25,(13,83,78))]:
        u=x+300.
        path(a,[(u,y),(u-12,y+45),(u-23,y+119)],pix((5,46,53)),8)
        bush_head(a,u,y,d,np.float32(base),True,g)
    return a

@lru_cache(1)
def scattered_lights():
    g=rng(881)
    a=frame(1,0,(1360,408),4)
    for cx,cy,cols in [(143.,96.,(8,124,89)),(218.,73.,(17,139,107)),
                       (324.,67.,(27,113,116)),(558.,87.,(15,114,106)),
                       (708.,117.,(20,97,111)),(71.,171.,(12,109,76))]:
        for j in range(55):
            x=300.+cx+g.normal()*45.
            y=cy+g.normal()*37.
            if y<33:continue
            w=g.uniform(7.,22.)
            c=np.float32(cols)*g.uniform(.64,1.31)
            box(a,x-w*.5,y-w*.5,x+w*.5,y+w*.5,pix(c))
            if j%5==0:
                box(a,x-w*.53,y-w*.5,x-w*.24,y+w*.11,pix(c*1.11))
    return a

def front_bank(im,t,s):
    if t>1948:return
    x,y=coords()
    dx,dy,k=forest_map(t)
    off=line(t,1925,-117.,1928,-94.,1931,-55.,1935,0.,1938,18.,1942,39.,1946,53.)
    x0=dx-300.*k+off
    y0=dy+388.*k+line(t,1925,41.,1931,26.,1935,5.,1938,7.,1942,6.,1946,4.)
    # Only a trace of the darkest bank crosses the legs.
    brush(im,t,s,2)
    stamp(im,front_sprigs(),x0*s,y0*s,1360.*k*s,478.*k*s,.934)
    left=spot(x,y,dx+175.*k,dy+467.*k,86.,63.)
    im[:]=screen(im,grow(byte(color(left*(1.-smooth(t,1934.,1938.)),(1.,12.,4.))),s))

def glimmer(im,t,s):
    if t>=1946:return
    dx,dy,k=forest_map(t)
    x,y=coords()
    early=1.-smooth(t,1930.,1935.)
    sparkle=spot(x,y,dx+185.*k,dy+457.*k,48.,68.)
    sparkle+=.81*spot(x,y,dx+248.*k,dy+498.*k,97.,82.)
    highlight=spot(x,y,dx+337.*k,dy+457.*k,36.,77.)
    im[:]=screen(im,grow(byte(color(sparkle,(2.,8.,3.))+color(highlight,(2.,12.,16.))),s))
    # Fresh blue-green leaves catch the torch. Larger stepped plates cross
    # the small dark foliage behind them as the camera clears the wall.
    early=1.-smooth(t,1931.,1936.)
    if early>.01:
        g=rng(1274)
        chips=frame(s,0,channels=4)
        for cx,cy,num,r in [(224.,491.,15,36.),(339.,462.,17,52.),
                             (435.,484.,18,43.),(505.,457.,17,52.),
                             (457.,555.,9,44.),(617.,545.,17,41.)]:
            for j in range(num):
                u=cx+g.normal()*r
                v=cy+g.normal()*r*.66
                h=g.uniform(15.,38.)*k
                w=g.uniform(.66,1.46)*h
                xpos=dx+u*k+line(t,1926,-21.,1931,0.,1935,11.)
                ypos=dy+v*k
                level=g.uniform(.6,1.35)*(1.-smooth(v,513,600)*.22)
                c=np.float32([3.,103.,84.])*level
                box(chips,xpos-w*.5,ypos-h*.5,xpos+w*.5,ypos+h*.5,pix(c),s)
                if j%3==0:
                    box(chips,xpos-w*.56,ypos-h*.32,xpos-w*.24,ypos+h*.06,
                        pix(c*[2.,1.25,1.14]),s)
        layer_over(im,chips,early*.694)
        # A closer bank at the bottom is heavily out of focus.
        u=x-dx-412.*k
        v=y-dy-559.*k
        halo=spot(u,v,13.,-80.,175.,99.)
        halo-=.742*spot(u,v,-114.,134.,123.,56.)
        light=hashgrid(u,v,52.,39.,seed=1221)
        veil=blur(np.float32(light),5.)*fade(y,445.,666.)
        p=color(halo,(-6.,6.,-2.))+color(veil,(1.,10.,8.))
        im[:]=cv.add(im,grow(np.int16(np.rint(p*early)),s),dtype=cv.CV_8U)
    # As the rose figure resolves the older clump of leaves dissolves.
    if t<1932:
        h=1.-smooth(t,1927.5,1931.5)
        u=dx+600.*k
        v=dy+378.*k
        fg=frame(s,0,channels=4)
        for ox,oy,ww,hh,C in [(-55,63,154,38,(5,47,58)),(-38,21,133,44,(7,72,71)),
                      (-19,4,104,26,(6,76,70)),(6,-16,69,39,(14,95,80)),
                      (35,-29,43,36,(4,99,84)),(39,-20,24,18,(19,112,98)),
                      (-39,58,133,11,(8,81,83)),(-53,88,31,61,(40,36,39)),
                      (59,88,34,61,(41,29,33)),(66,105,34,32,(52,33,39))]:
            box(fg,u+ox*k,v+oy*k,u+(ox+ww)*k,v+(oy+hh)*k,pix(C),s)
        layer_over(im,fg,h*.989)
    if t>=1930:
        # Sparse glints on the timber and stony outcrop.
        sparks=frame(s)
        for a,b,d,c in [(292,446,4.,(164,122,77)),(256,460,3.,(82,126,123)),
                     (266,463,4.,(47,127,143)),(300,545,4.,(244,198,93)),
                     (312,556,3.,(184,78,26)),(42,531,3.,(180,111,54)),
                     (-11,548,3.,(109,144,86)),(-51,566,5.,(140,145,104)),
                     (502,405,3.,(198,125,73)),(329,454,4.,(42,139,151))]:
            box(sparks,dx+(a-d)*k,dy+(b-d)*k,dx+(a+d)*k,dy+(b+d)*k,c,s)
        intensity=line(t,1930,.42,1933,.762,1937,.951,1941,.944,1945,.61)
        im[:]=screen(im,mul(sparks,intensity))
        im[:]=screen(im,mul(soft(sparks,s,5.7),intensity*.82))
