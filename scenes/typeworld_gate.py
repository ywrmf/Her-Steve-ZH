"""Nested colour panels passing the eye at the entrance of the lyric room.

The camera spins about the optical axis. Each aperture travels at its own
speed. The silhouettes, reflected figures, title cards and bands of displaced
glass are separately drawn in panel space, in 720-unit coordinates.
"""
from gfx import *
from scenes import typeworld_letters as L

# angle of the standing figure in the rotating gateway
_ROLL = [
 (2013,-76.45),(2014,-74.52),(2015,-72.33),(2016,-70.34),(2017,-68.15),
 (2018,-65.86),(2019,-63.82),(2020,-61.70),(2021,-59.50),(2022,-57.2),
 (2023,-54.9),(2024,-52.66),(2025,-50.48),(2026,-48.12),(2027,-45.8),
 (2028,-43.58),(2029,-41.15),(2030,-38.7),(2031,-36.55),(2032,-34.29),
 (2033,-32.25),(2034,-30.15),(2035,-28.32),(2036,-26.33),(2037,-24.6),
 (2038,-22.87),(2039,-21.18),(2040,-19.63),(2041,-18.31),(2042,-16.91),
 (2043,-15.9),(2044,-14.79),(2045,-13.9),(2046,-12.45)]
# centre, edge and defocus of the six inner windows, before the final pan
_WINE=[
 (2013,353,359,.15,.3),(2014,353,359,1.5,.3),(2015,354,359,6,.4),
 (2016,354,359,15,.4),(2017,352,359,33,.47),(2018,350,359,58,.65),
 (2019,346,358,100,1.6),(2020,342,357.5,163,3.3),(2021,336.5,356.5,261,5.6),
 (2022,328,355,418,10),(2023,317,354,673,19),(2024,298,351,1080,30)]
_CORAL=[
 (2017,361,359,0,.2),(2018,361,359,4,.3),(2019,361,359,11,.45),
 (2020,361,359,26,1.15),(2021,360,359,46,1.6),(2022,359,358,85,2.8),
 (2023,358,357,146,5.1),(2024,351,356,222,7.9),(2025,340,354,341,13),
 (2026,324,352,521,18),(2027,300,347,809,26),(2028,279,344,1264,32)]
_BUTTER=[
 (2024,339,358,4,.4),(2025,335,358,17,.85),(2026,333,357,42,1.3),
 (2027,326,357,83,1.7),(2028,315,356,143,2.65),(2029,301,355,237,4.9),
 (2030,287,354,386,11),(2031,261,352,622,18),(2032,227,350,998,26),
 (2033,199,346,1610,40)]
_PEACH=[
 (2027,350,358,4,.2),(2028,352,358,35,.5),(2029,358,358,44,.75),
 (2030,357,358,86,1.35),(2031,356,357,155,3),(2032,354,356,243,5.7),
 (2033,351,355,377,9.7),(2034,345,353,571,15.9),(2035,335,350,872,23.5),
 (2036,319,347,1429,29)]
_MILK=[
 (2031,354,357,0,.3),(2032,354,357,5,.45),(2033,353,357,21,.7),
 (2034,365,354,106,2.6),(2035,365,354,158,3.5),(2036,365,355,244,5.9),
 (2037,349,356,379,13.5),(2038,351,355,584,18.5),(2039,340,352,1005,27),
 (2040,333,350,1647,34)]
_NIGHT=[
 (2035,356,357,.1,.2),(2036,356,357,7.5,.3),(2037,355,357,19,.46),
 (2038,354,357,39.3,.6),(2039,353,356,68,.9),(2040,352,356,128,1.8),
 (2041,351,355,196,3.55),(2042,351,355,244,5.3),(2043,368,356,453,13.1),
 (2044,370,354,598,17.7),(2045,353,353,801,25.),(2046,344,351,1190,24)]
# Back, top, apparent width of head, optical circle. Each panel has a
# separate copy of the two walkers and a different camera-to-actor distance.
_SUN_CAST=[
 (2013,355,252,44,3.2),(2014,354,244,48,3.7),(2015,353,233,52,4.1),
 (2016,352,223,57.5,4.5),(2017,351,210,62.6,4.7),(2018,348,193,69.2,5),
 (2019,345,171,78,5.7),(2020,341,148,88,6.8),(2021,336,111,102,7.9),
 (2022,329,62,122,9.1),(2023,321,0,147,10.8),(2024,310,-84,180,12)]
_WINE_CAST=[
 (2013,356,265,39,1.1),(2016,355,246,46,2.2),(2019,354,224,56,3.1),
 (2020,354,215,60,3.3),(2021,353,205,64,3.8),(2022,353,193,69.2,4.1),
 (2023,352,172,78,4.75),(2024,348,145,89,5.95),(2025,343,108,104,7.5),
 (2026,336,56,125,9.5),(2027,329,-14,151,11.8),(2028,319,-113,190,14)]
_CORAL_CAST=[
 (2018,359,252,44,1.9),(2021,358,233,51,2.3),(2023,357,215,60,3.2),
 (2024,356,200,66,3.5),(2025,355,182,73,4.1),(2026,352,161,82,4.55),
 (2027,349,134,93,5.2),(2028,344,100,106,6.1),(2029,337,53,126,8),
 (2030,329,-10,152,10),(2031,319,-95,189,12)]
_YELLOW_CAST=[
 (2024,356,250,45,1.5),(2026,356,231,52.8,1.8),(2028,355,207,63,3.7),
 (2029,353,188,71,4.6),(2030,350,164,81.6,5.2),(2031,346,139,90.2,6.4),
 (2032,340,105,104.5,7),(2033,334,57,124,8.5),(2034,325,-8,151,10),
 (2035,313,-110,193,14)]
_PEACH_CAST=[
 (2028,354,230,54,2.1),(2030,353,208,63,3.2),(2031,351,197,68,3.9),
 (2032,349,185,73,4.4),(2033,347,167,80,4.8),(2034,345,143,90,5.8),
 (2035,341,115,102,6.8),(2036,335,77,118,8.2),(2037,329,30,138,9.7),
 (2038,319,-33,165,11.8),(2039,303,-124,203,14.2)]
_WHITE_CAST=[
 (2032,352,225,54,2.9),(2034,345,188,68,3.2),(2035,344,184,70,3.7),(2036,343,182,72,4),
 (2037,340,164,80,4.8),(2038,337,140,90.4,5.4),(2039,334,114,102,6.35),
 (2040,327,88,114,6.65),(2041,326,60,126,7.6),(2042,324,41,135,8.7),
 (2043,318,-26,161,9.9),(2044,305,-83,184,11.7),(2045,286,-167,218,13.9)]
_REAR_CAST=[
 (2036,368,216,55,1.5),(2038,369,208,59,1.8),(2040,368,204,62,2.55),
 (2041,368,202,64,2.81),(2042,371,193,65,2.9),(2043,368,190,68,3.1),
 (2044,370,184,69.8,3.4),(2045,372,178,71.3,3.95),(2046,368,168,73.9,4.6)]

def camera(t):
    return float(kf(t,_ROLL)[0])

def spin(q,angle):
    return L.rotate(q,angle,[360,360])

@lru_cache(2)
def lens(s=1):
    p=(np.arange(720*s,dtype='f')+.5)/s-360.
    return cv.add(np.tile((p*p)[None],(720*s,1)),np.tile((p*p)[:,None],(1,720*s)))/(360*360)

def shade(c,delta,curve=1.):
    r=lens()
    if curve!=1.:r=np.power(r,curve)
    def channel(u,v):return np.clip(u-r*v,0.,255.).astype('u1')
    return cv.merge(tuple(channel(float(u),float(v)) for u,v in zip(c,delta)))

def slab(q,b=0,s=1):
    a=frame(s,0,channels=1)
    poly(a,q,255,s)
    return blur(a,s*b)

def square(x,y,w,b,angle,s=1):
    return slab(spin(L.rect(x,y,w,w),angle),b,s)

def strip(mask,angle,rectangles,b=1.3,alpha=1.,s=1):
    """Transparent vertical cuts in a layer of displaced glass."""
    z=np.zeros_like(mask)
    for x,y,u,v in rectangles:
        poly(z,spin([[x,y],[u,y],[u,v],[x,v]],angle),round(alpha*255),s)
    return cv.subtract(mask,blur(z,b*s))

def blade(im,angle,x,y,u,v,c,b=1.,a=1.):
    m=slab(spin([[x,y],[u,y],[u,v],[x,v]],angle),b)
    return over(im,np.full_like(im,c),mul(m,a))

def uvbox(x,y,w,d,dx,dy):
    p=np.array([x,y],float)
    v=np.array([dx,dy],float)
    u=np.array([dy,-dx])*w/max(1.e-5,np.linalg.norm(v))*.5
    p-=v*d
    return [p-u,p+u,p+u+v,p-u+v]

def pale_actor(im,angle,table,t,variant):
    cx,top,u,b=kf(t,table)
    masks=[]
    for side in [0,1]:
        x=cx+side*2.625*u
        a=frame(1,0,channels=1)
        def ink(q):
            poly(a,spin(np.array(q)*u+[x,top],angle),255)
        ink([[-.50,0],[.50,0],[.50,2.51],[-.5,2.51]])
        for j in (-1,1):
            ink(uvbox(.25*j,2.46,.485,.024,j*.18,1.53))
            up=.49 if j<0 else .65
            ink(uvbox(.69*j,1.1,.485,.026,j*up,1.365))
        if variant==0:
            light=[(195,194,192),(193,192,189)][side]
            middle=[(232,232,232),(208,207,205)][side]
            dark=[(211,209,206),(203,202,200)][side]
            if t>=2019:middle=rgb(mix(middle,(245,245,244) if side==0 else (221,216,210),ramp(t,2018,2020)))
            if t<2018:light=(207,206,204)
            bottom=dark
        elif variant==1:
            light,middle,dark,bottom=[
             ((186,177,170),(196,224,227),(203,193,189),(186,195,205)),
             ((202,169,137),(195,174,167),(176,158,152),(144,126,122))
            ][side]
        else:
            light,middle,dark,bottom=[
             ((192,183,178),(220,217,212),(214,207,205),(195,194,197)),
             ((197,168,150),(216,189,180),(210,181,176),(178,156,153))
            ][side]
        # A vertical row of colour stops is projected in the same camera
        # as the silhouette. The second figure catches less front light.
        img=gradient([(top,*light),(top+.86*u,*light),(top+1.15*u,*middle),
                      (top+1.8*u,*middle),(top+2.26*u,*dark),(top+2.59*u,*dark),
                      (top+3.06*u,*bottom),(top+4*u,*bottom)])
        mat=cv.getRotationMatrix2D((359.5,359.5),-float(angle),1.)
        img=cv.warpAffine(img,mat,(720,720),borderMode=cv.BORDER_REPLICATE)
        im=over(im,img,blur(a,b*(1.+side*.14)))
    return im

def back(im,angle,table,t,variant):
    x,y,k,b=kf(t,table)
    hair,skin,shirt,cloth,denim,shoe = [
     ((100,80,69),(177,128,96),(74,198,195),(63,168,184),(71,143,180),(111,134,156)),
     ((78,55,41),(181,128,94),(43,191,186),(31,148,174),(37,101,165),(86,91,118)),
     ((53,31,15),(152,96,61),(0,183,177),(6,141,163),(13,83,158),(65,69,84)),
     ((20,13,7),(79,51,34),(0,126,152),(0,79,100),(26,28,92),(65,65,64)),
     ((240,174,69),(120,86,51),(162,167,136),(143,148,112),(65,45,38),(54,37,29))
    ][variant]
    lay=frame(1,0,channels=4)
    def put(q,c):
        z=np.array(q,float)
        if variant==4:z=L.rotate(z,10.5,[0,.5])
        if variant==2:
            fall=line(t,2035,.002,2037,.015,2038,.027,2039,.029,2040,.027,2041,.027,2042,.025)
            z[:,0]-=np.maximum(0.,z[:,1]-2.23)*fall
            z[:,1]+=np.maximum(0.,z[:,1]-2.25)*line(t,2036,.022,2038,.035,2039,.016,2040,.014,2041,-.003,2042,-.032)
            if t>2036:
                z[:,1]-=np.maximum(z[:,0],0.)*np.maximum(z[:,1]-2.25,0.)*.062
        if variant==1 and t>=2034:
            z[:,0]-=.052*np.maximum(z[:,1]-2.25,0.)
            z[:,1]-=np.maximum(z[:,1]-2.47,0.)*line(t,2034,0.,2036,0.,2037,.046,2038,.14,2039,.19)
            if t>=2036:
                z[:,1]-=np.maximum(0.,z[:,0])*.064
        if variant==3:
            z[:,0]+=np.maximum(z[:,1]-2.1,0.)*.018
        poly(lay,spin(z*k+[x,y],angle),(*rgb(c),255))
    def block(l,u,r,d,c):put([[l,u],[r,u],[r,d],[l,d]],c)
    def limb(px,py,dx,dy,w,lo,hi,c):
        put(uvbox(px+lo*dx,py+lo*dy,w,0,(hi-lo)*dx,(hi-lo)*dy),c)
    for j in [-1,1]:
        dx=.134*j;dy=1.49
        if variant==3:dx=.106*j;dy=1.62
        if variant==4:dx=.219*j;dy=1.42
        if variant==1:
            dx=.151*j;dy=1.48
            if t>=2036:
                # The upper legs are transmitted, while only the shins
                # return a reflection on the opposite side of the glass.
                if j>0:dx=.182
                if j<0:dx=-.157
                dy=1.446
        if variant==0 and t>=2031.5:dx=.166*j;dy=1.51
        for lo,hi,c in [(0,.91,denim),(.885,1,shoe)]:
            limb(j*.243,2.46,dx,dy,.476,lo,hi,c)
        if variant==3:
            limb(j*.243,2.46,dx,dy,.476,.01,.163,(51,56,164))
            limb(j*.243,2.46,dx,dy,.476,.636,.855,(43,45,140))
            limb(j*.243,2.46,dx,dy,.476,.842,.889,(32,33,92))
    block(-.5,.995,.5,2.5,shirt)
    block(-.5,2.10,.5,2.51,cloth)
    block(-.05,2.06,.36,2.59,shirt)
    block(-.44,1.09,-.21,2.30,mix(shirt,cloth,.17))
    block(-.1,1.33,.12,2.13,mix(shirt,cloth,.24))
    for j in [-1,1]:
        dx=j*(.47 if j<0 else .656);dy=1.33
        if variant==2:dx,dy=j*(.49 if j<0 else .621),1.36
        if variant==4:dx,dy=j*(.57 if j<0 else .76),1.22
        if variant==3:dx,dy=j*(.422 if j<0 else .596),1.31
        limb(.691*j,1.085,dx,dy,.472,-.03,1,skin)
        limb(.691*j,1.085,dx,dy,.486,-.04,.342,shirt)
        limb(.691*j,1.085,dx,dy,.489,.331,.493,mix(skin,(191,123,86),.44))
        if variant==3:
            limb(.691*j,1.085,dx,dy,.457,.95,1.01,(42,31,24))
    block(-.5,0,.5,1.013,hair)
    block(-.506,.825,-.281,1.009,mix(skin,hair,.42))
    block(.292,.825,.506,1.009,mix(skin,hair,.42))
    block(-.313,.938,.282,1.058,mix(shirt,hair,.7))
    if variant==2:
        for j in (-1,1):
            block(j*.29,.882,j*.495,1.023,mix(skin,hair,.19))
            block(j*.411,.808,j*.495,.905,mix(skin,hair,.4))
    block(-.113,-.015,.147,.119,mix(hair,(13,10,8),.11))
    p=blur(lay,b)
    return cv.add(cv.multiply(im,alpha3(255-p[:,:,3]),scale=1/255.),p[:,:,:3].copy())

def grid(im,t,ang,brightness,period,xp=0.,yp=0.,sigma=1.1):
    a=frame(1,0,channels=1)
    for i in range(-11,12):
        x=xp+i*period;y=yp+i*period
        path(a,spin([[x,-180],[x,900]],ang),255,2)
        path(a,spin([[-180,y],[900,y]],ang),255,2)
    a=blur(a,sigma)
    a=cv.multiply(a,np.float32(1./(1.+lens())),dtype=cv.CV_8U)
    if brightness>0:return cv.add(im,tint(a,(brightness*.75,brightness,brightness*.42)))
    return cv.subtract(im,tint(a,(-brightness*.85,-brightness,-brightness*.7)))

def glint(im,angle,x,y,k=1.,power=1.):
    m=frame(1,0,channels=1)
    for a,b in [(17*k,0),(0,17*k)]:
        path(m,spin([[x-a,y-b],[x+a,y+b]],angle),245,2)
    v=cv.add(blur(m,.73),mul(blur(m,4),1.8))
    im=cv.add(im,tint(v,np.float32([56,87,71])*power))
    return cv.add(im,tint(shift(blur(m,2.1),-1.6,3.4),np.float32([54,0,93])*power))

def lens_ink(alpha,edge):
    """Variable focus, drifting out towards the rim of the field."""
    if edge<=.4:return blur(alpha,.58)
    sharp=blur(alpha,.58)
    middle=blur(alpha,max(.66,edge*.45))
    wide=blur(alpha,edge)
    r=lens()
    return over(over(sharp,middle,np.minimum(1.,r*3.8)),wide,np.clip((r-.17)*1.36,0.,1.))

def first(t,ang,s):
    # Earlier shot owns the large yellow wall up to the physical gate.
    if t<2020:
        from scenes import rush, rush_portal
        under,ap=rush.portal(t,s)
        firstalpha=rush_portal.aperture_alpha(t,s)
        # The inside is its own plate. Use the exact four entrance corners.
        ang=np.degrees(np.arctan2(*(ap[1]-ap[0])[::-1]))-90
        im=shade(kf(t,[(2013,237,127,25),(2016,251,126,23),(2018,263,134,22),(2019,266,134,22)]),(46,36,5))
    else:
        im=shade((265,127,22),(64,44,7),.84)
    im=pale_actor(im,ang,_SUN_CAST,t,0)
    if t>2016:
        per,dx,dy,h=kf(t,[(2016,87.3,30,357,4),(2017,83.1,329.5,357,7.5),
              (2018,80.4,356.5,356.5,12),(2019,70.7,359.5,358.5,22.),
              (2020,68.2,357,359,22),(2021,66.1,356,359,27),(2022,64.2,355,358,26),
              (2023,62.2,353,359,24)])
        im=grid(im,t,ang,h*1.13,per,dx,dy,1.01)
    if t<2020:im=over(under,size(im,720*s),firstalpha)
    return im

def wine(t,ang):
    power=line(t,2019,1.,2023,1.,2024,.94,2025,.95,2026,.923,2027,.96)
    im=shade(np.float32([193,53,42])*power,(54,17,11),1.03)
    actors=pale_actor(im,ang,_WINE_CAST,t,1)
    im=over(im,actors,line(t,2025,1.,2026,.62,2027,.035,2028,0.0))
    if t>2021:
        d=71+3.5*(t-2021)
        im=grid(im,t,ang,line(t,2021,13,2023,22,2025,21,2026,25),d,355,353,1.13)
        x,y=kf(t,[(2022,150,464),(2023,117,474),(2024,68,486),(2025,0,500)])
        q=spin(L.rect(x,y,37,34),ang)
        a=frame(1,0,channels=1);path(a,q,255,1,closed=True)
        im=cv.add(im,tint(blur(a,1.1),(106,44,84)))
    return im

def coral(t,ang):
    lum=line(t,2021,1,2026,1.,2027,1.,2028,.94,2029,.963,2030,.956)
    im=shade(np.float32([263,144,93])*lum,(69,64,27),.78)
    actors=pale_actor(im,ang,_CORAL_CAST,t,2)
    # A warm centre spot illuminates the second panel. Both distant walkers
    # are seen through successive layers of increasingly tinted glass.
    glow=mul(blur(actors,20.0),(.102,.015,.004))
    im=cv.add(over(im,actors,line(t,2021,1.,2025,1.,2026,.93,2027,.82,2028,.94,2030,.79)),glow)
    x,y,k=kf(t,[(2023,311,435,.45),(2024,284,450,.91),(2025,276,463,1.02),
                       (2026,264,475,1.13),(2027,252,491,1.24),(2028,236,507,1.43),
                       (2029,215,528,1.51),(2030,193,548,1.7)])
    if t>=2024:im=glint(im,ang,x,y,k)
    if 2025<=t<2029:
        mask=slab(spin(L.rect(x-27,y+10,7,990),ang),1.5)
        im=cv.subtract(im,tint(mask,(4,7,7)))
    return im

def keymask(plane,t,ang):
    if plane is _PEACH:ang+=line(t,2031,0,2033,1.,2035,1.45,2036,1.75)
    if plane is _MILK:ang+=line(t,2034,0,2036,.16,2037,.91,2038,.36,2039,-.025,2040,.21)
    x,y,w,b=kf(t,plane)
    m=square(x,y,w,b,ang)
    if plane is _CORAL and 2024<=t<2029:
        l,k,z,g,h,off=kf(t,[(2024,272,344,227,364,480,.31),
            (2025,256,319,283,349,453,1),(2026,232,306,280,344,441,1),
            (2027,189,282,267,325,438,.9),(2028,134,254,249,311,428,.43),(2029,70,220,234,290,418,0)])
        m=strip(m,ang,[(l,0,k,z),(g,h,g+70,660)],2.6,off)
        l=line(t,2024,455,2025,493,2026,522,2027,563,2028,633)
        m=strip(m,ang,[(l,0,782,350),(l+5,438,790,800)],6,off)
    if plane is _BUTTER and 2026<=t<2034:
        l,r,top,z,k,g,f=kf(t,[(2026,312,331,322,395,296,326,.74),
          (2027,277,313,283,386,268,311,1.),(2028,257,299,277,400,223,297,1),
          (2029,239,290,253,404,208,258,1),(2030,211,271,247,411,159,234,1),
          (2031,174,247,205,421,106,201,1),(2032,118,208,166,441,37,156,.96),
          (2033,39,161,116,467,-69,92,.18),(2034,-57,91,60,501,-148,0,0)])
        m=strip(m,ang,[(l,top,r,z),(k,-150,g,top+9)],2.1,f)
        if 2030<=t<2033:
            p=99-64*(t-2030)
            m=strip(m,ang,[(p,412,p+53+16*(t-2030),461+24*(t-2030))],4.3,f*ramp(t,2032,2031))
            xk,uk,yk,vk,lk,rk=kf(t,[(2030,299,358,572,614,65,187),(2031,288,359,591,616,51,177),(2032,274,363,667,673,34,131)])
            m=strip(m,ang,[(xk,yk,uk,802),(lk,vk,rk,777)],5.1,f)
        if t>=2032:
            m=strip(m,ang,[(661,-120,840,317),(646,531,842,816)],8.5,ramp(t,2033,2032))
    if plane is _PEACH and 2031<=t<2038:
        l,r,y0,z,x0,x1,g,h,o=kf(t,[(2031,289,322,296,228,478,502,514,571,.49),
            (2032,278,309,293,228,493,526,537,594,.75),
            (2033,259,298,282,296,501,533,517,515,.83),
            (2034,233,278,248,278,517,562,561,548,.95),
            (2035,207,254,233,271,550,594,588,556,.91),
            (2036,167,218,199,182,598,652,588,693,.17),
            (2037,106,171,164,158,663,720,615,730,0.),
            (2038,46,120,138,132,730,782,646,758,0)])
        if 2033<t<2037:
            q,k,y,w,f=kf(t,[(2033,562,300,429,57,.21),(2034,598,309,470,84,.68),
                (2035,648,261,464,112,.76),(2036,723,236,478,137,.92),(2037,799,185,509,159,0.)])
            m=strip(m,ang,[(q,-128,q+w,k),(q,y,q+w,919)],6.8,f)
        u=line(t,2031,361,2034,371,2035,373)
        high=line(t,2032,638,2034,612,2035,642)
        m=strip(m,ang,[(l,-122,r,y0),(r,y0,r+30,388),(x0,z,x1,high),
                         (l-9,g,r,810),(u,h,u+30,800)],2.8,o)
    if plane is _MILK and 2035<=t<2042:
        # The achromatic suite is divided by two travelling combs.
        # Their heights track different reflected floors.
        l,r,y0,k,h,l2,r2,gr,o=kf(t,[(2035,268,284,316,383,455,288,318,450,.77),
            (2036,260,281,305,368,455,275,306,467,.91),
            (2037,250,275,287,352,513,253,286,522,.98),
            (2038,226,253,254,347,521,234,271,535,1.),
            (2039,198,230,241,341,535,208,253,561,.87),
            (2040,151,197,201,334,570,180,220,619,.17),
            (2041,99,154,167,312,594,113,171,651,.035),
            (2042,45,112,117,296,644,66,124,664,0)])
        m=strip(m,ang,[(l,-55,r,y0),(l2,gr,r2,851),(k,h,k+17,801)],3.2,o)
        upper=line(t,2035,390,2036,378,2037,359,2038,352,2039,333)
        if t<2039:
            m=strip(m,ang,[(upper,156,upper+22,411)],2.25,o*ramp(t,2039,2038))
        # The sliver under each heel catches a milky reflection.
        if 2036<=t<=2040:
            beam=line(t,2036,.23,2037,.43,2038,.12,2039,.35,2040,.45)
            z=slab(spin([[l2-7,gr-10],[r2+138,gr-10],[r2+138,gr+11],[l2-7,gr+11]],ang),5.9)
            m=cv.add(m,mul(z,beam))
        xx,yy,zz,ww,right,span,o2=kf(t,[
            (2035,435,246,427,18,484,23,.8),
            (2036,451,294,491,20,494,25,.79),
            (2037,461,310,669,23,519,27,.96),
            (2038,474,313,582,30,544,29,.96),
            (2039,490,282,624,36,571,34,.85),
            (2040,511,261,677,42,614,41,.49),
            (2041,536,259,740,49,672,54,.15),
            (2042,589,237,801,53,739,59,0.)])
        if t>=2039:
            split=line(t,2039,296,2040,532)
            upper=line(t,2039,286,2040,204)
            m=strip(m,ang,[(xx,split,xx+ww,zz),(right,-70,right+span,upper),
                           (right,split,right+span,845)],line(t,2039,7.,2040,14.),o2)
        else:
            m=strip(m,ang,[(xx,yy,xx+ww,zz),(right,18,right+span,766)],4.2,o2)
    return m

def companion(im,t,ang):
    if t<2030:return im
    # Side walker is projected on the next sheet of glass. The lean
    # belongs to the walker and carries through the rolling camera.
    places=[(2030,559,171,86,7),(2031,586,139,94,7),(2032,646,106,105,7.1),
            (2033,687,95,114,8),(2034,592,131,96,7.4),(2035,619,107,108,8.4),
            (2036,637,76,121,10.),(2037,685,18,143,11.),(2038,736,-29,169,13.)]
    ghost=back(im,ang,places,t,4)
    strength=line(t,2030,0.,2031,.16,2032,.355,2033,.31,2034,.34,2035,.295,2036,.28,2037,.26,2038,.20)
    return over(im,ghost,strength)

def sunny(t,ang):
    im=shade((255,244,192),(51,53,57),.91)
    if t>=2034:
        im=shade((255,250,193),(48,54,60),.915)
    elif t>=2031:
        im=back(im,ang,_YELLOW_CAST,t,0)
        if t<2031.5:
            q=kf(t,_YELLOW_CAST)
            second=back(im,ang,[(t,q[0]+q[2]*2.61,q[1],q[2],q[3])],t,0)
            im=over(im,second,.23)
        else:im=companion(im,t,ang)
    else:im=back(im,ang,_YELLOW_CAST,t,0)
    if t>=2031:
        im=grid(im,t,ang,-13.,114.,397.,390.,1.4)
        im=blade(im,ang,398.,-150.,399.,886.,(96,72,48),1.,line(t,2031,.01,2032,.4,2033,.5))
        im=blade(im,ang,285.,380.,288.,787.,(247,250,250),1.4,.44)
        if 2031.5<t<2034:
            im=blade(im,ang,282.,532.,288.,830.,(244,234,226),3.4,.43)
    xx,yy=kf(t,[(2026,316,364),(2027,299,381),(2028,257,388),(2029,229,391),
              (2030,207,397),(2031,173,405),(2032,121,417),(2033,44,431)])
    if t<2030:
        im=blur(im,line(t,2024,1.4,2026,1.4,2027,2.4,2028,2.2,2029,2.5))
    im=blade(im,ang,xx,yy,xx+44,yy+2,(221,19,79),1.6,.84)
    if t>2030:
        im=blade(im,ang,467+30*(t-2030),394,676,398,(204,131,193),1.9,.68)
    return im

def blush(t,ang):
    im=shade((231,183,164),(76,86,87),.83) if t<2031.5 else shade((233,185,158),(69,71,76),.88)
    col=line(t,2031,1.,2032,1.018,2033,1.024,2034,1.053,2035,1.021,2036,1.014,2038,.954)
    im=mul(im,(col,col-(.016 if t<2032 else .003),1.))
    if t>2033:
        im=grid(im,t,ang,10,87.,393.,409.,1.1)
    im=back(im,ang,_PEACH_CAST,t,1)
    if t>=2033:im=companion(im,t,ang)
    if t>=2031:
        x,y,d=kf(t,[(2031,299,352,17),(2032,277,336,20),(2033,267,328,22),
                    (2034,246,326,18.5),(2035,218,325,22),(2036,166,324,29),
                    (2037,101,320,46),(2038,3,308,60)])
        v=frame(1,0,channels=1)
        for i in range(-9,14):
            yy=y+i*d
            w=d*.281
            path(v,spin([[x-w,yy+1],[x+w,yy-1]],ang),255,round(d*.183))
        v=blur(v,line(t,2031,.7,2035,1.4,2038,7.))
        im=cv.add(im,tint(v,(80,91,97)))
        im=cv.subtract(im,tint(shift(v,-1.,-2.7),(31,73,10)))
        im=blade(im,ang,x-.6,157,x+.7,737,(220,251,255),2.1,.51)
        for u in [281.,348.,410.]:
            im=blade(im,ang,u-.2,-130,u+.5,851,(242,222,178),1.2,.22*ramp(t,2034,2036))
    return im

def bright(t,ang):
    lum=line(t,2033,1.,2036,.975,2037,.982,2038,.977,2039,1.,2040,.977,2041,.962,2042,.945,2043,1.,2045,.971)
    im=shade(np.float32((264,264,258))*lum,(35,35,39),1.12)
    im=back(im,ang,_WHITE_CAST,t,2)
    if t>=2038:
        strength=line(t,2038,.09,2039,.29,2040,.28,2041,.04,2042,0.)
        im=blade(im,ang,558,-55,761,847,(147,185,173),29.,strength*.66)
        im=blade(im,ang,534,244,728,566,(197,218,205),23.,strength*.46)
    return im

def heart(im,x,y,u,angle,power=1.,focus=3.):
    q=np.float32([[-4,-2],[-3,-2],[-3,-3],[-1,-3],[-1,-2],[1,-2],[1,-3],[3,-3],
           [3,-2],[4,-2],[4,0],[3,0],[3,1],[2,1],[2,2],[1,2],[1,3],[-1,3],
           [-1,2],[-2,2],[-2,1],[-3,1],[-3,0],[-4,0]])
    a=frame(1,0,channels=1)
    poly(a,spin(q*u+[x,y],angle),255)
    inside=cv.erode(a,np.ones((max(2,round(u*.74)),)*2,np.uint8))
    b=frame(1,0,channels=1)
    disk(b,*spin([x-2.2*u,y-1.7*u],angle),u*.66,255)
    g=cv.add(tint(a,(71,9,9)),tint(inside,(0,50,50)))
    g=cv.add(g,tint(b,(152,164,163)))
    return cv.add(im,mul(blur(g,focus),power))

def dark(t,angle):
    im=frame(1,(2,2,3))
    im=grid(im,t,angle,13.,72.,381.,358.,3.)
    xc,yc=kf(t,[(2038,342,392),(2040,337,393),(2041,334,395),(2042,325,394),(2043,294,394),
                   (2044,289,393),(2045,285,397),(2046,281,395)])
    im=heart(im,xc,yc,12.3,angle,line(t,2041,.65,2043,1.08),4.6)
    if t>2043:
        a=heart(im,506,222,10.4,angle,1.31*ramp(t,2043,2044),4.2)
        sliver=slab(spin([[479,109],[509,84],[517,340],[478,328]],angle),3.)
        im=over(im,a,sliver)
    im=heart(im,128,165,6.3,angle,.45*ramp(t,2043,2046),6.)
    a=frame(1,0,channels=1)
    path(a,spin([[-140,358],[860,358]],angle),134,1)
    path(a,spin([[381,-140],[381,860]],angle),70,1)
    im=cv.add(im,tint(a,(170,171,171)))
    actor=back(im,angle,_REAR_CAST,t,3)
    if t<2043:
        w,h=kf(t,[(2038,14,17),(2039,41,37),(2040,59,69),(2041,96,111),(2042,109,134),(2043,205,281)])
        cx,cy=kf(t,[(2038,357,351),(2039,360,354),(2040,361,355),(2041,361,354),(2042,359,354),(2043,362,348)])
        halo=slab(spin(L.rect(cx,cy,w,h),angle),1.25)
        actor=over(im,actor,halo)
    if t>=2043:
        actor=blade(actor,angle,501,358,982,358.8,(198,206,211),.6,.34)
        actor=blade(actor,angle,596,381,982,382,(240,246,248),1.,.53)
    return blur(actor,line(t,2035,1.42,2040,.95,2043,1.6,2046,2.35))

def window_night(t,ang):
    p=kf(t,_NIGHT)
    a=square(*p,ang)
    if t<2040:return a
    if t>=2043:
        # The gate frame keystones as the camera starts to pan left.
        qa=kf(t,[(2043,145,129,592,129,592,578,144,580),
                 (2044,84,53,667,52,665,658,81,657),
                 (2045,-7,-35,726,-34,732,755,-2,757),
                 (2046,-278,-230,969,-231,982,950,-280,951)]).reshape(4,2)
        a=slab(spin(qa,ang),line(t,2043,12.5,2044,15.8,2045,22.2,2046,26.))
    if t>=2043:
        x,y,k=kf(t,[(2043,543,291,594),(2044,580,278,629),(2045,622,270,680),(2046,713,252,789)])
        b=line(t,2043,8.,2044,11.,2045,14.)
        z=slab(spin([[x,y+12],[k,y],[k,656],[x,642]],ang),b)
        a=cv.subtract(a,z)
    return a

def door_exit(t,ang):
    """The last vertical of the o moves past on the far right. The white
    ascender and hair pass overhead, each entering a different slit."""
    im=shade((270,270,268),(37,37,40))
    x,y,h,r,b=kf(t,[(2043,256,-46,163,592,203),(2044,270,-101,184,634,129),
                    (2045,294,-175,204,674,62),(2046,318,-263,223,735,8)])
    hair=L.rect(x+h*.5,y+h*.5,h,h)
    a=slab(spin(hair,ang),9.)
    im=over(im,np.full_like(im,(60,38,26)),a)
    if t<2044:
        q=L.rect(374,148,182,152,11.)
        im=over(im,np.full_like(im,(252,252,250)),slab(spin(q,ang),5.9))
    if t<2044:
        q=np.float32([[640,222],[874,251],[826,637],[564,575]])
        im=over(im,np.full_like(im,(2,2,3)),slab(spin(q,ang),20))
        q=np.float32([[677,510],[851,512],[807,782],[612,750]])
        im=over(im,np.full_like(im,(2,2,3)),slab(spin(q,ang),20))
    elif t<2046:
        # The right edge reveals dark type through a narrow seam.
        z=line(t,2044,628,2045,669,2046,722)
        p=slab(spin([[z+4,282],[z+31,274],[z+42,476],[z+36,662],[z-1,634],
                     [z-3,476],[z-18,454],[z+6,425]],ang),8.9)
        im=over(im,np.full_like(im,(9,10,11)),p)
        if t>2044:
            im=over(im,np.full_like(im,(73,78,63)),mul(slab(spin([[719,-201],[904,-201],[904,306],[719,306]],ang),14),.47))
    return im

def glass_exit(im,t,ang,s):
    """Thin projections of the preceding bright character through the
    opening. They move independently of the six dark-room surfaces."""
    def flash(x,y,r,d,stops,b=1.45,power=1.):
        nonlocal im
        m=slab(spin([[x,y],[r,y],[r,d],[x,d]],ang),b,s)
        # Variable colour along each shard in its own projected space.
        col=gradient(stops)
        mat=cv.getRotationMatrix2D((359.5,359.5),-float(ang),float(s))
        mat[:,2]+=360.*(s-1)
        col=cv.warpAffine(col,mat,(720*s,720*s),borderMode=cv.BORDER_REPLICATE)
        im=over(im,col,mul(m,power))
    white=(244,251,250); mint=(42,178,174); blue=(18,89,160)
    x1,x2,y1,x3,x4,y3,k,u,z,f,b,g=kf(t,[
     (2040,307,321,296,377,395,303,309,293,324,371,1.5,.97),
     (2041,265,294,268,371,393,319,305,289,320,402,1.4,.94),
     (2042,258,291,267,374,409,319,302,273,323,389,1.2,1.),
     (2043,264,298,248,409,439,316,310,258,335,392,1.3,1.),
     (2044,270,307,237,431,460,304,321,246,347,393,1.3,1.),
     (2045,284,324,229,459,496,301,342,239,370,397,1.75,1.),
     (2046,297,342,219,503,549,295,372,218,405,403,3.,0.)])
    tops=line(t,2040,289,2041,256,2042,240,2043,121,2044,30,2045,-60)
    flash(x1,tops,x2,y1,[(0,*white)],b*1.6,g)
    yy=line(t,2040,291,2041,246,2042,224,2043,110,2044,98,2045,78)
    yy2=line(t,2040,286,2041,251,2042,215,2043,197,2044,132,2045,81)
    end=line(t,2040,300,2041,291,2042,268,2043,275,2044,258,2045,290)
    pale=line(t,2040,.3,2042,0.,2043,.31,2044,.08,2045,.97)
    if t<2043:
        flash(x3,yy,x4,y3,[(yy,*mint),(end-7,*mint),(end,*white),(y3,*white)],b,g)
        flash(x3,yy,x4-9,y3-36,[(yy,0,164,173),(end,7,176,184),(y3-36,*white)],b,.79*g)
    else:
        flash(x3,yy,x4,y3,[(0,*white),(yy2,*white),(yy2+11,*mix(mint,white,pale)),
                (end,*mix(mint,white,pale)),(y3,*mix(white,mint,.21))],b*2.6,g)
        flash(x4-10,yy+5,x4,y3,[(yy+5,*white),(end-19,*white),(y3,*white)],b*1.8,.67*g)
    ww=line(t,2040,.04,2044,.02,2045,1.)
    if t<2041:
        flash(k,u,z,f,[(u,*mint),(f-46,*mix(mint,white,.1)),(f-31,*white),(f,*white)],b,g)
    else:
        flash(k,u,z,f,[(u,*mix(white,mint,ramp(t,2043,2042))),(u+15,*mix(mint,white,ww)),
                      (f-32,*mix(mint,white,ww)),(f,*mix(blue,white,ww))],b,g)
    if t>=2043:
        x,y,r,d,A,B=kf(t,[(2043,281,511,310,599,403,551),
                          (2044,275,511,315,621,423,557),(2045,283,527,324,643,448,564),
                          (2046,296,551,345,675,469,581)])
        strength=ramp(t,2042,2043)*ramp(t,2046,2045)
        tone=mix((85,82,79),white,ramp(t,2043,2044))
        flash(x,y,r,d+36,[(y,0,0,0),(y+35,14,24,34),(d-14,48,63,84),(d+20,*tone)],
              5.,strength)
        flash(x,d+33,r,882,[(d+33,*tone),(d+58,*white)],5.,strength*ramp(t,2043,2044))
        bluefoot=line(t,2043,538,2044,596,2045,620)
        flash(A,B,A+26,871,[(B,24,40,69),(bluefoot,37,52,80),(bluefoot+19,*white)],3.5,strength)
        if t<2045:
            dx=spin(np.array([219,431]),ang)
            a=frame(s,0,channels=1)
            poly(a,spin([[207,427],[226,416],[228,436],[207,448]],ang),255,s)
            im=cv.add(im,tint(blur(a,3.6*s),(151,183,177)))
            im=cv.add(im,tint(shift(blur(a,4.*s),-6*s,-4*s),(46,1,0)))
            im=cv.add(im,tint(shift(blur(a,3.*s),5*s,3*s),(0,35,42)))
    return im

def gate(t,s):
    ang=camera(t)
    if t<2024:
        im=first(t,ang,s)
        if t>2013:
            art=wine(t,ang); mask=keymask(_WINE,t,ang)
            if t<2020 and s>1:art,mask=size(art,720*s),size(mask,720*s)
            im=over(im,art,mask)
    elif t<2029:im=wine(t,ang)
    if 2017<t<2031:
        z=coral(t,ang)
        if t<2029:
            a=keymask(_CORAL,t,ang)
            if t<2020 and s>1:z,a=size(z,720*s),size(a,720*s)
            im=over(im,z,a)
        else:im=z
    elif t>=2031:im=shade((88,56,46),(50,26,20))
    if t<2031:
        q=L.quad(t,'with')
        # The first title is visible only through the smaller red panel.
        m=L.mask('With',L.reflow(q,"With"),s,.0)
        if t<2021:
            m=cv.multiply(m,square(*kf(t,_WINE),ang,s=s),scale=1/255.)
        b=line(t,2013,.24,2018,.47,2021,1.15,2024,1.85,2026,3.1,2027,5.2,2028,7.1,2029,9.3,2030,14.5)
        if s>1 and t>=2020:im=size(im,s*720)
        m=lens_ink(m,b*s) if s==1 else lens_ink2(m,b,s)
        im=over(im,np.full_like(im,round(line(t,2013,10,2023,8,2026,5,2029,1))),m)
    elif s>1:im=size(im,720*s)
    if t<2024:return finish(im,t,s)
    def put(im,p,a):
        if s>1:p,a=size(p,720*s),size(a,720*s)
        return over(im,p,a)
    if t<2038:
        if t>=2032:
            im=shade((252,132,84),(54,59,38))
            x,y,amp=kf(t,[(2032,115,417,1.),(2033,41,433,.76),(2034,-55,449,.2)])
            for j in [0,-54]:
                im=blade(im,ang,x,y+j,x+90,y+j+4,(232,9,66),2.,amp)
            im=blade(im,ang,x,174,x+93,185,(83,112,80),3.3,amp)
            if s>1:im=size(im,720*s)
        im=put(im,sunny(t,ang),keymask(_BUTTER,t,ang))
    if 2027<t<2041.5:
        m=keymask(_PEACH,t,ang)
        im=put(im,blush(t,ang),m)
    if 2031<t<2043:
        im=put(im,bright(t,ang),keymask(_MILK,t,ang))
    if 2032<=t<2034:
        im=mul(im,1.+line(t,2032,.001,2033,.031,2034,0.))
    if 2028<t<2043:
        q=L.quad(t,'without')
        w=L.mask('Without',L.reflow(q,'Without'),s,0,channel=(0,17))
        k=L.mask('Without',L.reflow(q,'Without'),s,0,channel=(18,34))
        if t<2036:
            m=keymask(_PEACH,t,ang)
            if s!=1:m=size(m,720*s)
            w=cv.multiply(w,m,scale=1/255.)
            k=cv.multiply(k,m,scale=1/255.)
        b=line(t,2028,.4,2031,1.0,2032,1.9,2034,4.8,2036,7.3,2038,10.,2040,11.,2042,14.,2045,17.)
        # The left character crosses a pale pane. Darken only its rim.
        light=lens_ink2(w,b*.62,s)
        black=lens_ink2(k,b*.62,s)
        rim=cv.dilate(light,np.ones((6*s+1,6*s+1),'u1'))
        im=over(im,np.full_like(im,(52,23,28)),mul(blur(rim,2.2*s),.58))
        im=over(im,np.full_like(im,251),light)
        im=over(im,np.full_like(im,3),black)
        if 2033<=t<2039:im=glass(im,t,ang,s)
        if 2034<=t<2041:
            # Thin white edge and chromatic fringe of the right pane.
            a=frame(s,0,channels=1)
            x,y,u,v=kf(t,[(2034,529,344,632,342),(2035,559,359,682,359),
                (2036,601,390,722,390),(2037,532,358,719,360),
                (2038,523,310,586,310),(2039,558,296,611,296),(2040,623,238,687,239)])
            path(a,spin([[x,y],[u,v]],ang),255,2.4,s)
            im=cv.add(im,tint(blur(a,1.6*s),(62,55,64)))
            im=cv.subtract(im,tint(shift(blur(a,2.1*s),-1.*s,-4.*s),(6,67,23)))
    if t>2035:
        if t>=2043:im=size(door_exit(t,ang),720*s)
        im=put(im,dark(t,ang),window_night(t,ang))
        if t>=2040:im=glass_exit(im,t,ang,s)
        elif t>2038:
            g=ramp(t,2038.5,2039.)
            v=slab(spin([[319,319],[330,317],[335,381],[318,379]],ang),1.15,s)
            im=over(im,np.full_like(im,(247,244,248)),mul(v,g))
            v=slab(spin([[377,304],[389,304],[388,342],[379,341]],ang),1.,s)
            im=over(im,np.full_like(im,(6,166,158)),mul(v,g))
    return finish(im,t,s)

def lens_ink2(alpha,edge,s):
    if s==1:return lens_ink(alpha,edge)
    sharp=blur(alpha,.58*s)
    if edge<.62:return sharp
    mid=blur(alpha,max(.68,edge*.42)*s)
    wide=blur(alpha,s*edge)
    r=lens(s)
    return over(over(sharp,mid,np.minimum(1.,r*3.8)),wide,np.clip((r-.17)*1.36,0.,1.))

def glass(im,t,ang,s):
    """Narrow overhead neon glints and reflected glass in the title layer."""
    def streak(x,y,z,w,c,b=2.,a=.8):
        p=slab(spin([[x,y],[x+w,y],[x+w,z],[x,z]],ang+.38),b,s)
        im[:]=over(im,np.full_like(im,c),mul(p,a))
    x,y,r,w,base,alpha=kf(t,[(2033,273,241,493,25,307,.36),
        (2034,241,238,518,37,298,1.),(2035,213,217,549,44,280,1.),
        (2036,169,196,593,47,252,.84),(2037,107,157,650,58,187,.54),
        (2038,50,123,718,78,170,.08),(2039,4,100,777,111,113,0.)])
    streak(r,base-20,line(t,2034,608,2035,640,2036,690),w,(245,235,174),5.5,
           line(t,2034,.48,2035,.48,2036,.23,2037,.11)*alpha)
    streak(r+12,base+24,base+26,182,(127,62,75),1.5,.41*alpha)
    streak(r,base+21,base+23,151,(234,225,203),1.1,.49*alpha)
    streak(r,base-4,base+1,w,(82,220,144),2.,alpha)
    if 2034<=t<2037:
        u,v,o=kf(t,[(2034,596,432,.49),(2035,645,449,.87),(2036,665,502,.72),(2037,754,535,.12)])
        streak(u-6,v,v+12,68,(248,246,182),5.,o)
        streak(u-6,v+9,v+15,66,(90,185,113),3.,o)
        streak(r+3,base-41,base-5,w+1,(255,248,179),5.3,o*.47)
        streak(r+8,base+10,374,w,(237,232,177),5.,o*.43)
        streak(r+4,base+132,base+136,121,(243,249,243),1.75,.75)
    streak(r,base+22,base+24,w,(112,72,44),1.4,.46*alpha)
    streak(r+w+5,base+9,base+14,54,(86,42,29),1.45,.35*alpha)
    if t<2036:
        streak(x,-82,y,w,(252,237,187),3.,.32*alpha)
        z=x+w
        streak(z+4,y+17,y+158,29,(255,250,186),2.,line(t,2034,.83,2035,.31)*alpha)
        streak(x-4,559,868,4,(110,90,77),1.4,.41*alpha)
        streak(396,554,846,2,(105,79,73),1.6,.5*alpha)
        streak(371,559,568,24,(99,201,171),3.5,.55*alpha)
        streak(z,y+19,y+24,29,(131,239,169),2.,.75*alpha)
        streak(z,y+117,y+120,29,(188,45,100),1.,.59*alpha)
        streak(x-16,460,468,21,(255,232,165),3.,.62*alpha)
    return im

@lru_cache(10)
def texture(seed):
    z=noise2d((720,720),4.6,seed)+noise2d((720,720),13.,seed+124)*.68
    z+=noise2d((720,720),1.72,seed+600)*.51
    return z

def finish(im,t,s):
    # A mild radial shutter and fine moving dither unify foreground titles
    # with the defocused layers. All swatches are generated, never sampled.
    c=kf(t,[(2013,.025,.16,.51,.0),(2018,.050,.49,1.04,.0),
            (2020,.050,.86,1.9,.18),(2024,.048,.93,2.1,.20),(2026,.063,.93,2.2,.24),
            (2027,.104,1.1,2.,.18),(2028,.120,1.2,2.,.22),(2029,.127,1.36,2.,.25),
            (2030,.161,1.48,2.15,.14),(2031,.2,1.32,2.1,.16),(2032,.12,.98,1.93,.24),
            (2033,.11,1.,1.77,.34),(2034,.13,1.2,2.1,.38),(2036,.14,1.18,2.,.36),
            (2038,.142,1.33,1.85,.38),(2039,.113,1.27,1.44,.3),(2041,.104,1.57,1.45,.25),
            (2043,.12,1.63,1.5,.15),(2045,.086,1.91,1.2,.1),(2046,0.,2.1,1.1,.12)])
    dr,b,amount,glow=c
    if glow>.01:
        x=blur(im,10*s)
        lifted=cv.subtract(x,(119,119,119,0))
        im=cv.add(im,mul(lifted,glow*line(t,2024,.19,2031,.19,2034,.132,2036,.11,2039,.044,2043,.08)))
    if 2031.5<=t<2046:
        # Sample the pan and forward travel at four shutter positions.
        # The centre retains its hard edges. The rotation increases the
        # spread tangentially at the sides of the title.
        radius=line(t,2031,.027,2032,.044,2033,.044,2035,.041,
                       2037,.038,2039,.043,2041,.044,2043,.055,2044,.061,2045,.050,2046,.006)
        mid=(359.5*s,359.5*s)
        def position(u):
            M=cv.getRotationMatrix2D(mid,-.73*u,1.+radius*u)
            return transform(im,M,im.shape[1::-1],edge=cv.BORDER_REPLICATE)
        def pair(p):return over(position(p),position(-p),.5)
        f=line(t,2032,.47,2035,.46,2038,.42,2040,.395,2042,.34,2043,.385,2045,.28)
        im=over(im,over(pair(.47),pair(1.02),.39),f)
    elif dr>.01 and t>2016:
        d=dr*.21
        def mag(d):
            return transform(im,[[1+d,0,-d*360*s],[0,1+d,-d*360*s]],im.shape[1::-1],edge=cv.BORDER_REPLICATE)
        im=over(im,over(mag(-d),mag(d),.5),.32)
    if 2032<=t<2046:
        # Grazing radiance through the overlapping glasses. Subpixel
        # dispersion is most visible on highlighted shard edges.
        low=blur(im,6.*s)
        high=cv.subtract(im,low)
        fringe=aberrate(high,2.6*s,1.1*s)
        im=cv.add(im,mul(fringe,.142))
        im=cv.subtract(im,mul(high,.12))
        im=over(im,low,.059)
    im=blur(im,s*b)
    # Small chromatic blooms on the brightest angular edges.
    if 2023<=t<2044:
        y=cv.cvtColor(im,cv.COLOR_RGB2GRAY)
        c=cv.cvtColor(im,cv.COLOR_RGB2YCrCb)
        cb=blur(c,1.32*s);cb[:,:,0]=y
        im=cv.cvtColor(cb,cv.COLOR_YCrCb2RGB)
    k=int(t//2)
    f=(t/2)%1.
    amp=(texture(k%9)*(1.-f)+texture((k+1)%9)*f)*amount
    if s>1:amp=size(amp,720*s)
    return cv.add(im,alpha3(np.rint(amp*(.93 if 2031<=t<=2045 else .72)).astype('i2')),dtype=cv.CV_8U)
