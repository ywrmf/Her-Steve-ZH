"""Progressive typesetting of I didn’t know what I was looking for."""
from gfx import *
from curves import contours
from scenes.burn_pen import ALPHABET

# Optical placement on the film plane at the neutral camera setting.
# Each letter gets its own x, y, width, height and optional slant.
WORDS = (
 (1475,'I',((154.86,95.58,3.92,85.54,.0082),)),
 (1482,'didn’t',(
    (199.89,93.76,55.24,88.6,.0039),(271.41,101.24,8.68,80.02,.0037),
    (292.04,94.31,54.24,88.58,.0036),(363.58,122.91,44.29,58.65,.0033),
    (416.02,95.09,10.63,22.19,.0),(432.1,105.,33.86,78.23,.0009))),
 (1501,'know',(
    (278.,208.22,42.56,83.62,.0046),(331.79,233.82,44.28,58.11,.0024),
    (388.49,233.9,54.06,59.1,.002),(448.51,234.08,74.71,58.17,-.0008))),
 (1513,'what',(
    (167.45,341.93,75.77,58.82,.005),(253.59,314.87,45.04,85.25,.0038),
    (311.42,341.65,42.15,59.33,.0027),(362.33,323.89,34.05,77.16,.0035))),
 (1518,'I',((278.71,426.21,4.14,80.65,.0036),)),
 (1524,'was',(
    (319.17,448.78,74.5,57.65,.0026),(399.52,447.83,41.63,59.33,.003),
    (452.37,447.61,38.8,59.38,.001))),
 (1532,'looking',(
    (142.73,531.78,3.84,83.62,.0073),(158.34,557.87,54.31,58.19,.004),
    (222.31,557.25,53.82,58.25,.003),(288.51,531.26,39.77,83.09,.0044),
    (340.08,535.97,8.42,77.82,.0027),(362.29,555.74,43.98,57.79,.0012),
    (418.96,555.6,51.55,80.51,.0014))),
 (1546,'for',(
    (503.75,528.56,31.36,83.54,-.001),(538.39,554.73,52.85,57.35,-.0024),
    (603.79,553.37,22.55,56.74,-.0048)))
)
# Optical bridge from the near door to the focused lettering. Scale in parts per thousand.
CAMERA = [(1475,-.81,1.06,2.1),(1479,-.44,.86,.4),(1482,-.17,.60,-.77),
          (1485,-.037,.45,-1.74),(1490,.144,.14,-3.41),(1495,.23,.052,-3.83),
          (1501,.232,.072,-3.72),(1510,.228,.072,-3.63),(1519,.20,.061,-3.35),
          (1529,.168,.045,-2.83),(1541,.113,.03,-1.8),(1550,.05,.017,-.93),
          (1557,0,0,0),(1565,-.066,-.021,1.09),(1572,-.135,-.047,2.18),
          (1577,-.181,-.061,3.14)]
# Lens/camera response. Apparent softness and ink density change independently.
FOCUS = [(1475,.80,.975),(1482,.79,1.),(1485,.722,1.),(1488,.79,.978),
         (1490,.93,.93),(1493,.92,.938),(1497,.8,.968),(1501,.70,.99),
         (1507,.72,.993),(1513,.735,1.),(1517,.686,1.),(1520,.77,.991),
         (1526,.814,.979),(1532,.963,.939),(1534,.914,.952),(1538,.821,.979),
         (1541,.755,.998),(1545,.724,1.),(1546,.998,.94),(1549,.982,.943),
         (1552,.917,.964),(1556,.757,1.),(1563,.748,1.),(1576,.723,1.)]
K=6
@lru_cache(None)
def word_mask(index):
    import zh
    layout=[('我',212,90),('不',298,90),('知道',384,90),('自己',264,204),('究竟',190,317),('在',362,317),('寻找',305,430),('什么',228,540)]
    txt,x,y=layout[index]
    return x-4,y-4,cv.copyMakeBorder(zh.fit(txt,82*len(txt)*K,78*K),4*K,4*K,4*K,4*K,cv.BORDER_CONSTANT)
def draw(t,s,im):
    if t<1475 or t>=1577:return
    dx,dy,zoom=kf(t,CAMERA)
    sigma,density=kf(t,FOCUS)
    q=1.+zoom*.001
    color=kf(t,[(1475,26,19,26),(1482,21,22,35),(1491,20,25,39),
                (1498,14,20,36),(1514,14,20,34),(1547,17,22,34),(1562,17,21,35)])
    for j,(start,_,_) in enumerate(WORDS):
        if start>t:break
        xx,yy,a=word_mask(j)
        ox=(xx-360.)*q+360.+dx
        oy=(yy-360.)*q+360.+dy
        x0=math.floor(ox*s);y0=math.floor(oy*s)
        h=math.ceil(a.shape[0]*s*q/K)+1;w=math.ceil(a.shape[1]*s*q/K)+1
        k=s*q/K
        A=np.float32([[k,0,ox*s-x0+(k-1)*.5],[0,k,oy*s-y0+(k-1)*.5]])
        # Resample a narrow low-pass version of the pen. Additional blur follows
        # the movement of the optical axis, without blurring the plate below it.
        m=cv.warpAffine(blur(a,K*.52),A,(w,h),flags=cv.INTER_LINEAR)
        sharp=blur(m,math.sqrt(max(.02,sigma**2-.52**2))*s)
        # A restrained high-frequency contrast rolloff cuts the diagonals.
        sharp=cv.addWeighted(sharp,1.096,blur(sharp,1.44*s),-.096,0)
        z=(np.arange(w,dtype='f')+x0+.5)/s-360.
        top=(y0+.5*h)/s
        radial=(z**2+(top-360.)**2)**.5
        c=np.clip((radial-190.)/154.,0,1.)**2
        # Lateral chromatic aberration grows towards the corners.
        soft=blur(sharp,1.06*s)
        m=over(sharp,soft,np.repeat(c[None,:],h,axis=0))
        halo=blur(m,1.04*s)
        edge=cv.subtract(shift(halo,1.27*s),shift(halo,-1.27*s),dtype=cv.CV_16S)
        bias=edge.astype('f')*c[None,:]
        # Small contrast variations follow the ink. Never texture the whitespace.
        r=noise2d((w,h),max(1.,1.6*s),3412+j)
        m=cv.add(m,np.int16(np.round(r*(m.astype('f')*(255.-m))*.00056)),dtype=cv.CV_8U)
        expo=.925 if j==7 else .973
        ink=np.uint8(np.clip((m[:,:,None]+bias[:,:,None]*np.float32([.407,-.19,.118]))*density*expo+.5,0,255))
        region=im[y0:y0+h,x0:x0+w]
        region[:]=over(region,frame(1,rgb(color),(w,h)),ink)
