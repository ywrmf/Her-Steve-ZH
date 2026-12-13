"""The two walkers. Projected cube bases and independent shoulder/elbow tracks.

The head and torso use separate foreshortenings. All coordinates and the two
lighting ramps are editable. Limb poses are sampled at the original shutter
and interpolated in local space for the 60 Hz export.
"""
from scenes.rush_paint import *

def V(x,y):
    return np.float32([x,y])

class Facets:
    def __init__(self,im,s):
        self.im=im
        self.s=s
        self.faces=[]
    def face(self,c,p,q,r,d):
        self.faces.append((np.float32((p,q,r,d)),pix(c)))
    def quad(self,c,p,u,v):
        self.face(c,p,p+u,p+u+v,p+v)
    def plane(self,p,u,v):
        def span(col,l,t,r,b):
            self.quad(col,p+l*u+t*v,(r-l)*u,(b-t)*v)
        return span

    def photograph(self,t,female):
        """Focus each walker independently of the passing trees.

        Render into a local premultiplied layer. The moving edge picks up
        coloured sky light while the centre of each cube remains opaque.
        """
        if not self.faces:return
        z=np.asarray([corners for corners,_ in self.faces]).reshape(-1,2)
        s=self.s
        x0,y0=np.maximum(0,np.floor(z.min(0)-36.)).astype(int)
        x1,y1=np.minimum(720,np.ceil(z.max(0)+36.)).astype(int)
        if x1<=x0 or y1<=y0:return
        bg=self.im[y0*s:y1*s,x0*s:x1*s]
        lay=frame(s,0,(x1-x0,y1-y0),4)
        corner=V(x0,y0)
        for pts,c in self.faces:poly(lay,pts-corner,c,s)
        if female:
            dx=line(t,1853.,1.8,1856.,1.1,1859.,1.7,1863.,2.8,1866.,3.2,
                    1868.,3.9,1870.,6.,1871.,7.9,1872.,10.4,1873.,12.8,1875.,15.4,1877.,12.6)
            dy=line(t,1854.,0.,1855.,1.,1856.,-2.8,1858.,-4.4,1860.,-.8,1861.,1.1,
                    1863.,2.7,1865.,4.6,1866.,2.6,1867.,0.)
            gain=line(t,1853.,.72,1855.,.861,1857.,.952,1859.,.983,1864.,.997,1868.,1.,1873.,.988,1877.,.981)
        else:
            dx=line(t,1850.,.76,1857.,1.35,1860.,2.,1863.,2.15,1866.,2.1,1868.,3.8,1870.,6.3,
                    1871.,8.1,1872.,10.4,1873.,12.6,1875.,16.)
            dy=line(t,1850.,-1.5,1853.,-2.9,1855.,1.2,1857.,2.,1859.,4.5,1860.,4.,
                    1861.,.5,1862.,-1.3,1864.,0.)
            gain=line(t,1850.,.7,1851.,.812,1852.,.88,1853.,.938,1855.,.983,1858.,.994,1866.,1.,1870.,.998,1874.,.977)
        # Additional soft shutter tail on the passing shoulder.
        drift=fade(t,1866.,1874.)
        trace=motion_blur(lay,-dx*s,dy*s)
        if t>1863.:
            long=motion_blur(lay,-(dx*1.8+2.7)*s,0.)
            trace=over(trace,long,.112+.145*drift)
        lay=over(lay,trace,.714+.214*drift)
        # The reflected colour softens edges over bright lettering. A tiny
        # warm component returns as the walkers pass into the sunset.
        coverage=lay[:,:,3]
        skirt=blur(coverage,4.6*s)
        seam=cv.multiply(coverage,cv.bitwise_not(skirt),scale=1./255.)
        ambient=blur(bg,5.6*s)
        if t<1866.:
            alcove=(.79 if female else .44)*line(t,1850.,1.,1853.,.93,1856.,.63,1860.,.41,1864.,.28,1866.,.16)
        else:
            alcove=(.16 if female else .08)+drift*.26
        rim=cv.multiply(ambient,alpha3(seam),scale=alcove/255.)
        lay[:,:,:3]=cv.add(lay[:,:,:3],rim)
        if gain<.999:lay=mul(lay,gain)
        layer_over(bg,lay)

# x and y at the rear top of the head, width vector, down vector,
# and receding vector of the face. The chin is allowed to move independently.
_M_HEAD=[
 [1850.5,297,402,3,0,0,3,1,0],
 [1851,300,384,11,1,-.4,10,2,2],
 [1852,303,354,18.5,1,-.7,18,3,2.5],
 [1853,305,323,27,1.7,-1.2,27,4,3.2],
 [1854,308,298,37,2.2,-1.8,37,6,4.5],
 [1855,296,310,46,3.1,-3.2,46,6.2,6.2],
 [1856,295,306,55,5,-5.5,54,8,7.6],
 [1857,291,309,62,6,-6,61,9,8.5],
 [1858,290,321,69,8,-7.5,68,10,10.5],
 [1859,285,349,73,8,-8,74,11,10.5],
 [1860,268,372,79,7,-7,79,12.5,10.6],
 [1861,266,374,82,6,-6,81,13.5,12.8],
 [1862,256,363,85,5,-4,85,15.8,14.6],
 [1863,239,360,89,5,-4,88,15,14.3],
 [1864,224,358,92,5,-4,88,15,12],
 [1865,208,359,93,4,-3,89,15.5,12.6],
 [1866,192,357,96,5,-2,94,16.5,14.2],
 [1867,172,356,97,6,-4,96,16.5,15.5],
 [1868,150,355,98,6,-5,98,17,16],
 [1869,121,352,101,7,-6,100,18,16],
 [1870,88,349,104,8,-7,101,18,17],
 [1871,49,345,105,9,-7,103,19,17],
 [1872,0,341,107,10,-8,104,19,18],
 [1873,-59,337,110,10,-9,106,20,18],
 [1874,-126,332,114,10,-10,109,20,18],
 [1875,-201,326,118,11,-11,113,21,19]]
# Pelvis and soles. The small overstep at 1855 is a camera change.
_M_BODY=[
# n  x-back shoulder y  side depth, face width, hip, sole, sole-to-toe rise
 [1850.5,298,405,2,.55,409,414,.2],
 [1851,303,395,5.5,2,412,428,1],
 [1852,307,373,9.2,3.5,400,430,2],
 [1853,311,350,14.2,5,394,440,4],
 [1854,316,335,19.5,6.5,394,455,6.5],
 [1855,305,355,23.5,8,428,502,9],
 [1856,304,359,27,10,441,532,14],
 [1857,300,369,31,12,462,563,15],
 [1858,300,389,34,13.6,478,602,17],
 [1859,295,423,37,14,524,652,17],
 [1860,281,450,40,15,557,696,18],
 [1861,279,454,42,17,564,710,19],
 [1862,274,448,44,16,565,716,18],
 [1863,255,447,46,19,571,727,20],
 [1864,241,446,49,18,575,734,20],
 [1865,224,446,49,20,578,738,20],
 [1866,210,448,50,19,578,740,20],
 [1867,195,448,51,16,580,744,21],
 [1868,177,448,53,10,581,746,22],
 [1869,151,449,54,8,584,750,22],
 [1870,105,447,54,21,586,751,22],
 [1871,64,446,55,23,588,753,22],
 [1872,13,445,56,25,590,755,22],
 [1873,-45,443,58,24,592,758,23],
 [1874,-112,442,59,24,596,765,24],
 [1875,-189,441,61,25,600,773,25]]
# Origin, length, projected width and forearm depth. The neutral hand in
# between two raises belongs to frame 1870.
_M_REACH=[
 [1864,279,448,-4,145,-50,-1,9,-3],
 [1864.5,255,436,54,126,-43,18,21,1],
 [1865,207,445,106,75,-16,45,31,-5],
 [1866,193,455,154,22,-3,49,7,-8],
 [1867,195,456,138,26,-8,49,4,-8],
 [1868,191,454,122,43,-20,48,-13,-10],
 [1869,175,454,114,66,-25,43,-21,-12],
 [1869.5,151,448,68,131,-43,21,-10,-3],
 [1870,136,448,0,169,-52,-1,21,-2],
 [1870.5,100,439,72,141,-43,15,23,2],
 [1871,43,447,127,65,-10,52,32,-5],
 [1872,-2,455,158,28,-4,53,16,-7],
 [1873,-66,456,165,32,-5,54,17,-8],
 [1874,-135,455,167,35,-6,55,15,-8],
 [1875,-212,455,171,39,-7,58,19,-9]]
def male_head(g,t):
    x,y,w,b,dx,dy,z,r=kf(t,_M_HEAD)
    p=V(x,y);u=V(w,b);v=V(dx,dy);f=V(z,r)
    dark=line(t,1851,1.07,1855,1.13,1858,1.02,1863,1.,1866,.96,1869,.95,1871,.865,1874,.75)
    hair=np.float32([39,25,13])*dark
    skin=np.float32([97,54,31])*dark
    dusk=smooth(t,1869.,1874.)
    base=np.float32([151,82,49])*dark
    # Side of head. Two deliberate notches above the ear.
    side=g.plane(p,u,v)
    side(skin,0,0,1,1)
    side(hair,0,0,1,.54)
    side(hair,.865,.5,1,.645)
    side(hair*.96,0,.48,.605,.785)
    side(hair*1.05,0,.73,.336,.915)
    side(skin*.766,0,.922,.335,1)
    side(hair*.86,.117,.461,.366,.813)
    side(hair*1.121,.412,.242,.763,.417)
    side(hair*.874,.762,.381,.994,.495)
    side(hair*1.135,.001,.046,.119,.385)
    side(hair*.941,.13,.008,.42,.207)
    side(skin*.857,.354,.781,.479,.925)
    side(skin*1.071,.512,.793,.684,.921)
    side(skin*.921,.667,.884,.783,.997)
    side(skin*1.045,.625,.544,.835,.7)
    side(skin*.95,.8,.705,.99,.984)
    # Warm reflected light from the face.
    side(skin*1.2,.958,.66,1.,1.)
    g.face([51,32,19],p+v+.6*u,p+v+u,p+v+u+f,p+v+u+f*.9)
    q=p+u
    face=g.plane(q,f,v)
    face(base,0,0,1,1)
    face(hair*1.29,0,0,1,.25)
    face(hair*1.27,.89,.25,1,.39)
    face(base*np.float32([1.113,1.21,1.33]),.03,.31,.88,.5)
    face(base*1.21,.18,.45,.52,.73)
    face([218,183,154],.068,.519,.313,.624)
    face([104,76,99],.29,.526,.403,.616)
    face([232,202,178],.681,.518,.9,.617)
    face([107,84,106],.588,.523,.695,.617)
    face([169,102,68],.272,.637,.712,.765)
    face(base*1.36,.016,.512,.086,.876)
    face(base*.87,.74,.651,.925,.884)
    face(skin*.841,.294,.785,.779,.976)
    face(base*.855,.415,.775,.611,.874)
    face(hair*.92,.0,.962,1.,1.)
    face([246,182,119],.031,.623,.083,.879)

def male_body(g,t):
    x,y,w,z,hem,foot,rise=kf(t,_M_BODY)
    q=V(x,y)
    height=hem-y
    k=height/131.
    shirt=np.float32([0.,67.,66.])*line(t,1851,1.23,1857,1.08,1862,1.,1868,1.07,1870,.967,1872,.853)
    linen=np.float32([12.,152.,145.])*line(t,1851,1.11,1858,1.1,1862,1.,1868,.92,1871,.85,1874,.72)
    jeans=np.float32([21,26,56])*line(t,1851,1.39,1856,1.18,1862,1.,1868,.92,1870,.86,1874,.66)
    pants=np.float32([10,66,108])*line(t,1851,1.23,1856,1.13,1862,1.,1868,.87,1872,.667,1874,.6)
    # A narrow lit edge on the turquoise shirt travels toward the lens.
    linen+=np.float32([8.,11.,12.])*line(t,1851.,.97,1857.,.78,1862.,1.,1864.,.74,1866.,-.27,1868.,.07,1870.,.51,1872.,-.17)
    jeans+=np.float32([1.3,1.,-6.3])*fade(t,1857.,1862.)
    hand=np.float32([97,57,31])*line(t,1851,1.18,1857,1.,1864,.9,1870,.89,1873,.72)
    # Far arm swings a little inward as the near arm lifts.
    ray=kf(t,[[1851,0.,0.],[1864,0.,0.],[1866,1.,0.],[1867,7.,2.],
          [1868,17.,4.],[1869,20.,4.],[1870,0.,0.],[1871,-7.,0.],[1875,-7.,0.]])
    p=q+V(w+.84*z,2.*k)
    u_extra=line(t,1851,0.,1863,0.,1866,2.,1867,6.,1868,11.,1869,17.,1870,0.)
    p=p-V(1.14*u_extra,0)
    swing=spot(np.float32(t),0.,1870.,0.,.61)
    hidden=fade(t,1869.15,1869.89)*(1.-fade(t,1871.15,1871.89))
    # The far wrist momentarily clears the silhouette on the return.
    reach=line(t,1864.,0.,1867.,-.25,1868.,4.7,1869.,3.,1870.,0.)
    far=g.plane(p,V((z*.58+1.26*u_extra)*(1.-.72*hidden),1.9*k),V(ray[0]-1.*k+reach,height*1.04+ray[1]))
    far([6,126,115],0,0,1,.35)
    far(hand*1.28,0,.328,1,1)
    if hidden>.005:
        palm=V(x+4.,y+6.)
        far_back=g.plane(palm,V(-(28.+6.*swing)*hidden,1.2),V(-5.*hidden,height*1.089))
        far_back(shirt*.82,0.,0.,1.,.378)
        far_back(hand*.796,0.,.36,1.,1.)
    # Two overlaid legs in profile.
    p=V(x,hem-3*k)
    u=V(w,.25)
    v=V(-.9*k,foot-p[1]);f=V(z,-rise)
    g.quad(jeans,p,u,v)
    cloth=g.plane(p,u,v)
    cloth(jeans*1.094,.041,.066,.333,.304)
    cloth(jeans*.874,.013,.317,.182,.892)
    cloth(jeans*1.076,.618,.165,.764,.617)
    cloth(jeans*.945,.391,.48,.615,.89)
    g.quad(pants,p+u,f,v)
    cuff=g.plane(p+u,f,v)
    cuff(pants*.87,.5,.01,.715,.332)
    cuff(pants*1.086,.765,.069,.985,.499)
    cuff(pants*.905,.011,.431,.292,.851)
    g.quad(jeans*.82,p+u-f*.14,f*.15,v)
    g.quad([16,16,19],p+v,u,-v*.094)
    g.quad([37,40,38],p+v+u,f,-v*.087)
    # Shirt with a tiny two-step collar.
    g.quad(shirt,q,u,V(0,height))
    weave=g.plane(q,u,V(0,height))
    weave(shirt*1.086,.267,.23,.407,.806)
    weave(shirt*.874,.006,.68,.138,.996)
    weave(shirt*.937,.486,.431,.632,.99)
    weave(shirt*1.088,.87,.273,.993,.98)
    front=g.plane(q+u,V(z,2*k),V(0,height-1*k))
    front(linen,0.,0.,1.,1.)
    front(linen*.942,.51,.41,.67,.945)
    front(linen*.916,.34,.26,.5,.646)
    front(linen*1.068,.768,.17,.962,.86)
    front(linen*1.082,.188,.466,.244,.82)
    front(hand,0,.03,.72,.107)
    front(hand,.22,.09,.54,.185)
    front(hand*1.065,.11,.053,.642,.133)
    front(hand*.83,.054,.051,.189,.098)
    front(linen*.934,.58,.958,1.,1.082)
    if t<=1864:
        delta=line(t,1851.,-1.,1852.,0.,1854.,-2.,1855.,-7.,1856.,-2.,1857.,-1.,1858.,9.,1859.,7.,1860.,7.,1861.,11.,1862.,7.,1863.,3.,1864.,2.)
        p=V(x-w*.24,y-.47*k);d=V(-4.*k,height*1.14+delta)
        u=V(1.02*w,.9*k);f=V(z*.51,-3*k)
    else:
        x,y,a,b,c,e,z,r=kf(t,_M_REACH)
        p=V(x,y);d=V(a,b);u=V(c,e);f=V(z,r)
    return p,d,u,f

def male_arm(g,t,pose):
    p,d,u,f=pose
    gain=line(t,1851,1.3,1854,1.21,1858,1.09,1861,1.,1864,.9,1869,.91,1870,.67,1872,.64,1874,.6)
    raised=line(t,1864,0.,1865,1.,1869,1.,1870,0.,1871,1.)
    sleeve=np.float32([0,58,56])*gain*(1.-.23*raised)
    hand=np.float32([93,53,31])*gain*(1.-.11*raised)
    hot=np.float32([232,169,99])*line(t,1864,1.,1866,.95,1869,.904,1871,.961,1873,.87)
    # Keep the surface basis right-handed throughout both raises.
    # The outer forearm widens in the first turn, then snaps back.
    if t<=1864.:p=p+u;u=-u
    turn=line(t,1866.,0.,1867.,.286,1868.,1.,1869.,.16,1870.,0.)
    swatch=line(t,1866.,0.,1867.,.77,1868.,1.,1869.,.26,1870.,0.)
    hot*=line(t,1866.,1.05,1868.,1.04,1869.,.42,1870.,.66,1871.,.94,1873.,.84)
    hand*=line(t,1864.,1.,1865.,.973,1867.,.957,1868.,1.178,1869.,1.18,1870.,.96,1871.,1.086,1872.,1.031)
    sleeve+=line(t,1863.,0.,1866.,.22,1867.,.37,1868.,1.,1869.,1.,1870.,0.,1871.,.29,1872.,0.)*np.float32([2.,11.,13.])
    darkskin=hand*line(t,1864.,.85,1866.,.82,1868.,.68,1871.,.92,1873.,.84)
    cuff=.336+.054*swatch
    cuff+=line(t,1851.,-.074,1853.,.017,1855.,.008,1857.,.004,1859.,-.009,1861.,.002,1864.,0.)
    wrist=u+turn*V(17.,1.)
    q=p+cuff*d
    end=p+d
    # Side, top edge, and the hand's end plane are separate faces.
    g.face(sleeve,p,q,q+u,p+u)
    g.quad(sleeve*1.088,p+.141*u,.917*cuff*d,.28*u)
    g.quad(sleeve*.925,p+.61*cuff*d+.592*u,.39*cuff*d,.372*u)
    g.face(hand,q,end,end+wrist,q+u)
    g.face(hand*.948,end-.13*d,end,end+wrist,end+wrist-.13*d)
    g.face(hand*.966,q+.18*d,q+.19*d+.40*u,q+.36*d+.40*u,q+.36*d)
    edge=g.plane(p,d,f)
    bias=fade(raised,.27,.85)
    edge(mix(sleeve*1.45,[4,195,184],bias),0.,0.,cuff+.008,1.)
    edge(mix(hand*1.61,hot,bias),cuff,0.,1.,1.)
    if f[0]<0:g.quad([3,148,139],p,u,f)
    elif f[0]>0:g.quad(darkskin,end,wrist,f)
    if t>1864. and raised>.75:
        g.quad(hand*1.05,end-.084*d,.084*d,.11*wrist)

def draw_male(im,t,s):
    if t<1850.5 or t>=1875:return
    g=Facets(im,s)
    pose=male_body(g,t)
    male_head(g,t)
    male_arm(g,t,pose)
    g.photograph(t,False)

# The orange-haired walker arrives five beats later. There is a brief pause
# near the screen center before the first hand catches up.
_F_HEAD=[
# joint at the top of the closest ear, side, down and face vectors.
 [1853,608,416,2,0,0,2,-.3,.2],
 [1854,603,408,5,0,0,5,-1,1],
 [1855,586,406,10,0,0,11,-2,2],
 [1856,582,373,19,-1,0,20,-3,3],
 [1857,574,333,30,-1,0,30,-5,4],
 [1858,573,299,40,-1,1,40,-7,6],
 [1859,569,281,50,.2,-1,51,-9,7],
 [1860,557,261,58,3,-3,57,-11,9],
 [1861,556,264,66,3,-3,66,-11,10],
 [1862,552,266,73,3,-2,72,-12,11],
 [1863,534,281,79,3,-2,80,-13,11],
 [1864,524,305,84,.4,-1,83,-14,11],
 [1865,514,337,86,.3,0,85,-15,11],
 [1866,503,373,89,-1,.6,87,-16,12],
 [1867,487,369,92,-1,1,90,-16,12],
 [1868,470,366,94,-1,1,93,-17,13],
 [1869,447,364,96,-2,1,94,-17,13],
 [1870,420,362,99,-2,1.3,97,-17,12],
 [1871,387,358,100,-1,1.5,98,-18,12],
 [1872,347,355,103,-1,1,100,-19,13],
 [1873,298,352,105,-1,1,102,-19,13],
 [1874,231,347,107,-1,1,106,-20,14],
 [1875,156,344,111,-2,1,108,-21,15],
 [1876,63,341,115,-2,2,111,-21,15],
 [1877,-41,337,120,-2,1,115,-22,15],
 [1878,-153,335,122,-2,2,119,-23,15]]
_F_BODY=[
# x at far side of torso, shoulders, torso depth, width of side, belt and sole y
 [1853,608,418,1,1,421,424],
 [1854,603,413,1.3,2.5,422,430],
 [1855,586,417,3.6,5.2,434,454],
 [1856,584,392,5,9,421,452],
 [1857,577,361,6,15,403,452],
 [1858,576,337,8.8,19,396,460],
 [1859,570,330,11,24.4,405,483],
 [1860,556,317,11,29.5,400,497],
 [1861,556,328,12,34.5,420,524],
 [1862,552,337,13,37.5,440,559],
 [1863,537,357,14,40.5,470,596],
 [1864,528,384,15,43,503,635],
 [1865,518,419,15.5,45,535,685],
 [1866,506,455,17,47,581,742],
 [1867,492,455,17,48,585,747],
 [1868,474,455,17,49,587,749],
 [1869,453,454,18,49,590,751],
 [1870,425,451,18,51,592,755],
 [1871,392,450,18,52,593,760],
 [1872,352,450,19,54,596,764],
 [1873,302,448,19,55,599,768],
 [1874,238,446,19,56,602,774],
 [1875,164,444,20,57,604,780],
 [1876,71,441,20,59,605,786],
 [1877,-30,437,20,62,605,790],
 [1878,-140,436,22,62,607,798]]
_F_REACH=[
# shoulder anchor, wrist position, thickness in projection, front-face extent
 [1868,473,461,474,595,41,1,-7,-4],
 [1868.5,460,467,411,569,37,20,-3,1],
 [1869,454,472,373,505,13,38,-1,1],
 [1870,429,467,336,482,7,43,-2,2],
 [1871,393,464,306,479,11,44,-9,4],
 [1872,355,468,290,490,18,43,-23,11],
 [1873,303,469,248,503,23,43,-25,9],
 [1874,236,472,195,529,25,38,-34,9],
 [1875,161,479,124,561,36,30,-30,6],
 [1876,70,486,43,588,41,17,-18,6],
 [1877,-31,480,-38,603,45,7,-14,2]]
def female_head(g,t):
    x,y,w,b,dx,dy,z,r=kf(t,_F_HEAD)
    p=V(x,y);u=V(w,b);v=V(dx,dy);f=V(z,r)
    hair=kf(t,[[1853,143,100,32],[1858,128,73,9],[1862,124,67,5],
              [1865,128,67,1],[1868,138,71,1],[1871,158,74,1],
              [1874,159,64,2],[1877,138,56,2]])
    skin=kf(t,[[1853,213,167,110],[1860,210,164,121],[1866,207,164,120],
              [1870,214,172,127],[1873,232,164,103],[1877,209,112,56]])
    g.face([87,48,23],p+v,p+v+u*.38,p+v+f*.91,p+v+f)
    side=g.plane(p,u,v)
    side(hair,0,0,1,1)
    side(hair*1.058,.02,.03,.43,.65)
    side(hair*.96,.72,.01,.99,.972)
    side(hair*1.031,.288,.177,.596,.332)
    side(hair*.961,.128,.481,.508,.649)
    side(hair*1.051,.713,.56,.892,.715)
    side(hair*1.076,.194,.734,.34,.982)
    side(hair*1.042,.36,.944,.684,1.)
    side(skin*.67,0,.536,.1,.924)
    ear=skin*np.float32([.692,.651,.789])
    side(ear,.1,.659,.235,.802)
    side(ear*1.055,.02,.658,.112,.844)
    side(ear*.993,.008,.826,.148,.929)
    face=g.plane(p,f,v)
    face(skin,0,0,1,1)
    face([235,136,7],0,0,1,.24)
    face([225,137,7],.02,.215,.613,.386)
    face([232,136,12],.052,.297,.29,.481)
    face([226,131,8],.001,.299,.105,.539)
    face([242,173,24],.61,.195,1,.366)
    face([228,209,164],.125,.5,.359,.638)
    face([213,210,178],.61,.5,.89,.638)
    face([113,104,61],.219,.51,.334,.612)
    face([116,107,63],.625,.506,.744,.612)
    face(skin*1.061,.04,.633,.55,.786)
    face(skin*.931,.375,.79,.588,.886)
    face(skin*.68,0,.96,1,1.)
def female_far_arm(g,t):
    if t<1868.25 or t>=1877:return
    x,y,ex,ey,a,b,z,j=kf(t,_F_REACH)
    p=V(x,y);d=V(ex-x,ey-y);u=V(a,b);f=V(z,j)
    pale=kf(t,[[1868,151,107,77],[1869,163,108,83],[1870,187,145,96],
               [1871,212,174,111],[1872,233,187,133],[1873,219,178,114],
               [1874,216,165,102],[1877,181,94,47]])
    cap=kf(t,[[1868.,76,51,37],[1869.,108,76,62],[1870.,152,112,74],
              [1871.,166,125,76],[1872.,93,62,46],[1873.,78,51,36],
              [1874.,67,43,32],[1875.,81,47,29],[1877.,64,39,26]])
    # The wrist turns towards us. Its end plane is on the lower left
    # of the long face, and briefly catches the amber edge light.
    turn=fade(t,1870.6,1872.8)
    q=p+d
    g.quad(pale*.52,p,d,u)
    g.quad(pale,p+.025*d,.975*d,(.88+.092*turn)*u)
    g.quad(pale*1.026,p+.55*d,.45*d,.093*u)
    cap*=line(t,1868.,.9,1871.,1.,1872.,1.108,1874.,1.21,1875.,1.06,1877.,1.)
    g.quad(cap,q,u,f)
    g.quad(cap*.814,q+.64*f,u,.36*f)
    g.quad(cap*1.216,q+.086*u,.87*u,.13*f)
    g.quad(pale*(.47+.16*turn),p+u,d,V(0.,2.6*(1.-.62*turn)))

def female_body(g,t):
    x,y,z,w,hem,foot=kf(t,_F_BODY)
    k=w/49.
    u=V(w,0);f=V(-z,-18*k)
    collar=V(x+z,y)
    d=V(-1*k,hem-y)
    teal=kf(t,[[1855,133,154,87],[1863,126,155,81],[1868,128,149,76],
               [1870,104,151,83],[1873,141,143,74],[1877,122,90,61]])
    brown=kf(t,[[1855,50,34,27],[1861,43,30,20],[1866,38,27,18],
                [1870,38,26,15],[1874,35,17,9],[1877,28,14,9]])
    boot=kf(t,[[1855,37,34,29],[1868,30,28,25],[1873,29,23,21],[1877,26,20,18]])
    # Legs are easiest to see just before the second landing.
    p=collar+d-V(0,3*k)
    v=V(0,foot-p[1])
    leg=g.plane(p,u,v);turn=g.plane(p,v,f)
    leg(brown,0,0,1,.56);leg(boot,0,.53,1,1)
    turn(brown*1.11,0.,0.,.6,1.);turn(boot*1.37,.565,0.,1.,1.)
    g.quad(teal*.53,collar,u,d)
    bodice=g.plane(collar,V(-z,-3*k),d)
    bodice(teal,0,0,1,1)
    bodice(teal*.83,.54,0,1,.935)
    bodice(teal*.54,0,.923,1,.986)
    bodice([212,152,94],.2,0.,.92,.152)
    bodice([213,124,17],-.235,-.031,.24,.278)
    bodice([229,148,15],-.03,.16,.4,.36)
    tress=fade(t,1862.,1868.)
    g.quad([202,122,16],collar+V(2*k,-6*k),V((4.+4.*tress)*k,0.),V(-3*k,47*k))
    g.quad([222,142,29],collar+V(-2*k,-4*k),V(5.5*k,0.),V(-3*k,52*k))
    g.quad([232,169,64],collar+V(-3*k,30*k),V(5*k,0.),V(-3*k,19*k))
    g.quad(teal*1.1,collar+V(-z,-1.*k),V(z*.38,0),V(0.,.956*d[1]))

def female_near_arm(g,t):
    x,y,z,w,hem,foot=kf(t,_F_BODY)
    k=w/49.
    collar=V(x+z,y)
    # Arm fades from side light into sunset light as its pitch changes.
    ox,angle=kf(t,[[1854,1.,.07],[1864,1.,.057],[1867,1.,.048],[1868,1.,.061],
              [1869,1.,-.1],[1870,1.,-.006],[1871,1.,.126],[1872,1.,.204],
              [1873,1.,.234],[1874,1.,.26],[1875,1.,.148],[1876,1.,.067],[1877,1.,0.]])
    dx=line(t,1854.,0.,1860.,-.7,1866.,1.,1869.,.4,1871.,5.,1872.,9.,1873.,11.,1874.,13.,1875.,7.,1876.,5.,1877.,3.)
    dy=line(t,1854.,0.,1862.,-.8,1866.,-.6,1869.,.9,1871.,-2.,1872.,-4.,1874.,-5.,1875.,-3.,1877.,0.)
    p=collar+V(w*.18*ox+angle*32.*k+dx,dy-1.*k)
    length=line(t,1854.,0.,1856.,-2.,1857.,0.,1859.,-4.,1861.,0.,1862.,-2.,1864.,-6.,1865.,5.,1866.,2.,1868.,1.,1869.,0.,1871.,-2.,1873.,-5.,1874.,-6.,1876.,-1.,1877.,0.)
    v=V(-angle*(hem-y)*1.076,(hem-y)*1.146+length)
    u=V(w*1.027,w*angle*1.045)
    f=V(-z*.55,-1.5*k)
    sleeve=kf(t,[[1854,70,83,43],[1861,63,81,50],[1867,60,78,51],
                [1869,52,69,49],[1871,68,97,56],[1874,82,86,45],[1877,58,48,27]])
    hand=kf(t,[[1854,142,108,82],[1861,134,94,68],[1865,122,83,62],
               [1867,117,83,63],[1869,96,73,57],[1870,119,83,60],
               [1871,147,89,66],[1873,165,89,66],[1875,153,76,49],[1877,137,70,41]])
    sleeve+=np.float32([2.,6.,5.])
    hand+=np.float32([1.,4.,3.])*line(t,1854.,.4,1859.,1.,1866.,.62,1868.,.1,1869.,-.91,1871.,.43,1874.,.72)
    rim=mix(hand*1.46,[241,187,133.],smooth(t,1869.,1872.)*(1-smooth(t,1874.,1877.)))
    for vec,L in [(u,1.),(f,1.4)]:
        edge=g.plane(p,vec,v)
        edge(sleeve*L,0.,0.,1.,.27)
        band=.317+.017*fade(t,1862.,1866.)
        edge(sleeve*.633*L,0.,band-.067,1.,band)
        edge(hand if L==1 else rim,0.,band,1.,1.)
        if L==1:
            edge(sleeve*1.163,.01,.006,.246,band-.071)
            edge(sleeve*.96,.727,.031,.892,band-.068)
            edge(hand*1.055,.06,band+.051,.305,.807)
            edge(hand*.956,.438,.421,.69,.66)
            edge(hand*.943,.741,.828,.916,.993)
def draw_female(im,t,s):
    if t<1853.5 or t>=1878:return
    g=Facets(im,s)
    female_far_arm(g,t)
    female_body(g,t)
    female_head(g,t)
    female_near_arm(g,t)
    if t>1875.:
        offset=V(line(t,1875.,0.,1876.,1.,1877.,8.,1878.,6.),0.)
        g.faces=[(a+offset,c) for a,c in g.faces]
    g.photograph(t,True)

def walkers(im,t,s):
    draw_male(im,t,s)
    draw_female(im,t,s)
