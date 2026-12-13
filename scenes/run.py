"""Source frames 2232 to 2399.5. Rendering is independent of the source movie."""
from .run_land import *
from .run_grove import grove,mist
from .run_sunset import cabin_scene
from .run_wind import wind_scene
from .run_alps import mountain_scene
from .run_avenue import forest,city,near_reeds
from .run_cast import runners,actors
from .run_letter import letter
from .run_player import paint,paper

def background(t,s):
    if t<2258:
        from .typeworld import rain
        return mist(rain(t,s),t,s)
    if t<2267:bg=grove(t,s);b=1.58
    elif t<2280:bg=cabin_scene(t,s);b=1.42
    elif t<2304:bg=wind_scene(t,s);b=1.73 if t<2292 else 1.45
    elif t<2328:bg=mountain_scene(t,s);b=1.77 if t<2315 else 1.63
    elif t<2352:bg=forest(t,s);b=1.56
    elif t<2389:bg=city(t,s);b=1.45
    else:return paper(t,s)
    return surface_blur(bg,s,b,.43)

# Contact patches and the moving, detached shadows from each shoe.
# Four lift distances are relative to the toe. They turn independently from
# the bright blue old-lawn reflection on the pavement.
_PLAZA_LIFT=[
 [2352,15,45,13,0],[2353,29,34,10,0],[2354,40,17,11,0],
 [2355,42,5,17,0],[2356,29,1,21,0],[2357,20,0,35,4],
 [2358,17,0,45,14],[2359,13,0,43,23],[2360,21,0,30,17],
 [2361,29,0,17,11],[2362,36,13,4,10],[2363,44,31,0,12],
 [2364,31,19,0,18],[2366,15,11,0,24],[2368,3,14,0,35],
 [2370,0,21,0,36],[2372,0,38,1,33],[2374,0,51,4,27],
 [2376,4,52,17,10],[2377,15,46,19,4],[2379,32,32,14,0],
 [2381,43,12,22,0],[2384,15,1,44,8],[2388,38,1,27,16]]

def shadows(dst,t,s):
    if t<2255 or t>=2388:return
    # The broad shadows on the grass point away from the sun. Only the
    # planted foot creates a dense, short contact shadow underneath the heel.
    mask=frame(s,0,(720,155),1);contacts=mask.copy()
    weight=(.64 if t<2328 else .57) if t<2352 else .74 if t<2377 else .36
    weight*=ramp(t,2255,2260)*ramp(t,2388,2382)
    for actor in actors(t):
        for side in [-1,1]:
            x,y=actor.foot(side)
            p=actor.gait[(2 if side<0 else 5)]
            contact=smooth(p,72 if not actor.boy else 79,111 if not actor.boy else 128)
            toe=y+min(34.,max(0.,659-y))*(1-contact)
            toe=min(727.,max(toe,636.))
            if t<2315:v=(x-358.)*.128
            elif t<2328:v=(x-363.)*.079
            elif t<2352:v=-35.-(420.-x)*.13
            elif t<2364:v=19.+(x-329.)*.37
            else:v=43.+(x-329.)*.29
            if t>=2352:
                j=int(actor.boy)*2+int(side>0)
                lift=max(0.,kf(t,_PLAZA_LIFT)[j])
                toe=min(734.,y+lift+2.)
                x+=lift*.35
                v=(18. if not actor.boy else 31.)+(x-327)*.09
                if t>=2364:v=44.+(x-346.)*.19
                contact=smooth(lift,23.,1.)
            x1=x+v
            y0=toe-569
            z=weight*(.70+.26*contact)
            if 2352<=t<2364:z*=.98
            poly(mask,[x-20,y0,x+20,y0,x1+33,169,x1-29,169],round(255*z),s)
            cv.ellipse(mask,(round(x*s),round((toe-563)*s)),(26*s,13*s),0,0,360,round(236*z),-1)
            cv.ellipse(contacts,(round(x*s),round((toe-565)*s)),(24*s,8*s),0,0,360,
                       round(255*weight*(.45+.47*contact)),-1)
    a=blur(mask,7.1*s if t<2352 else 5.1*s)
    a=cv.add(a,blur(contacts,s*2.9))
    bg=dst[565*s:]
    dark=grade(bg,(.08,.16,.36),(1,2,8))
    if 2352<=t<2364:dark=grade(bg,(.09,.36,.43),(7,22,12))
    bg[:]=over(bg,dark,a)

def finish(im,t,s):
    if t<2246 or t>=2388:return im
    # Blur and mild highlight diffusion from the same optical pass are
    # applied to silhouettes, lettering and the surrounding landscape.
    b=line(t,2246,.43,2256,.84,2267,.91,2281,.94,2318,1.04,2331,.97,2350,1.11,
           2352,1.25,2376,1.19,2377,1.04,2385,.68,2388,.31)
    im=blur(im,b*s)
    lo=size(im,360,360,cv.INTER_AREA)
    high=cv.subtract(lo,125)
    hi=blur(high,4.5)
    gain=line(t,2246,.03,2255,.17,2259,.13,2263,.07,2327,.046,2328,.09,2351,.13,
              2352,.23,2376,.19,2377,.18,2387,.015)
    im=cv.add(im,mul(size(hi,720*s),gain))
    im=grain(im,t,1.36 if t<2352 else 1.73,403)
    return im

def render(n,s):
    b=background(n,s)
    shadows(b,n,s)
    letter(b,n,s)
    runners(b,n,s)
    b=near_reeds(b,n,s)
    return paint(finish(b,n,s),n,s)
