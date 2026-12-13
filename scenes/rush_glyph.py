"""The fading I and the five separate expanding types. Units are printer's squares, not pixels."""
from gfx import *

# Top, stem and baseline illumination are animated independently. The highlight
# near the middle of the vertical remains visible as the other two dim.
_I_LIGHT = [
 [1828,246,244,241,245,243,241,234,229,225],
 [1829,227,222,219,230,225,222,209,202,200],
 [1830,190,185,184,194,189,188,177,170,168],
 [1831,171,164,163,174,169,168,150,145,140],
 [1832,149,142,139,154,150,149,117,110,108],
 [1833,110,108,104,126,121,117,100,94,95],
 [1834,92,90,91,103,101,102,83,78,79],
 [1835,77,75,76,88,86,87,70,65,67],
 [1836,62,60,61,72,70,71,54,52,53],
 [1837,52,50,51,62,60,61,45,43,44],
 [1838,41,40,41,51,49,50,36,34,35],
 [1839,35,34,35,45,43,44,30,28,29],
 [1840,28,28,28,37,37,37,23,23,23],
 [1841,21,21,21,31,31,31,19,19,19],
 [1842,18,18,18,27,27,27,15,15,15],
 [1843,14,14,14,22,22,22,12,12,12],
 [1844,10,10,10,17,17,17,8,8,8],
 [1845,9,9,9,16,16,16,7,7,7],
 [1846,6,6,6,14,14,14,5,5,5],
 [1849,2,2,2,4,4,4,2,2,2]]
def last_i(im,t,s):
    if t>=1849:return
    # The verticals lean to screen right by about a pixel from top to bottom.
    top,bottom=kf(t,[[1828,151.05,679.25],[1832,148,683],[1836,145.3,687.9],
                      [1839,141.7,692.9],[1842,137.3,698],[1846,130.6,706],[1849,122,716]])
    h=(bottom-top)/528.
    l=376.-99.62*h;r=376.+99.62*h
    midl=376.3-33.36*h;midr=376.3+33.36*h
    a=frame(s,0,channels=1)
    import zh
    zh.center(a,'我',376*s,402*s,396*h*s,417*h*s)
    c,d,e=kf(t,_I_LIGHT).reshape(3,3)
    m=gradient([(top,*c),(top+73*h,*c),(top+139*h,*mix(c,d,.56)),
                (top+276*h,*d),(top+361*h,*mix(d,e,.52)),(bottom-36*h,*e),(bottom+7,*(e*.983))],s)
    im[:]=over(im,m,blur(a,line(t,1828,.62,1831,.87,1839,1.3)*s))

# Transforms of the same slanted plane. Perspective is slight, yet noticeable
# at the ends of the line, especially along the cap of the D.
def found_camera(t):
    vx,vy,u=kf(t,[[1828,4.837,-1.36,7.518],[1829,4.739,-1.244,7.538],
             [1832,4.465,-.896,7.609],[1834,4.314,-.617,7.665],
             [1835,4.252,-.533,7.681],[1836,4.202,-.312,7.717],
             [1837,4.163,-.108,7.756],[1838,4.032,.221,7.816],
             [1840,3.98,.778,7.911],[1842,3.995,1.41,8.018],
             [1844,3.784,2.145,8.139],[1846,3.682,3.11,8.291],
             [1848,3.60,4.10,8.451],[1850,3.76,5.34,8.64],
             [1851,3.85,5.42,8.8],[1854,3.95,3.8,9.4],[1859,4,0,10.6]])
    def project(x,y):
        dx=(x-37)*u;dy=(y-8)*u*1.002
        k=1.-.000025*dx
        return 360.+vx+dx*k+.00165*(50.+dy),410.+vy+dy*k-.00422*dx
    return project

def type_alpha(t,s):
    import zh
    proj=found_camera(t)
    z=1.+.85*smooth(t,1840,1856)
    r=22*z
    return warp(zh.mask('找到'),[proj(37+x*r,8+y*r*.5) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]],s)
