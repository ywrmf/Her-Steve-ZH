"""Square sun, concentric moving panels and the aperture into the type room.

All geometry is in 720-space. The inner aperture is shared with typeworld.
The curves use the film's 30 Hz clock; half frames interpolate the camera,
reflection, focus and colors separately.
"""
from scenes.rush_paint import *
from scipy.special import erf

# Gate centre, side, clockwise rotation, edge defocus.
_GATE=[
 [2006,359.6,360.8,.11,3.81,.26],
 [2007,359.5,362.3,.42,4.61,.32],
 [2008,359.4,363.5,1.2,5.19,.45],
 [2009,359.2,364.3,2.4,6.89,.59],
 [2010,358.8,365.2,5.9,8.31,.75],
 [2011,358.3,366.2,15.5,10.10,.91],
 [2012,357.7,366.9,31.1,11.80,1.01],
 [2013,357.1,367.4,53.,13.55,1.18],
 [2014,356.4,367.6,85.,15.48,1.91],
 [2015,355.5,367.6,131.,17.67,3.45],
 [2016,354.7,367.3,198.,19.66,6.04],
 [2017,353.8,367.3,296.,21.85,10.2],
 [2018,352.8,367.,440.,24.14,15.],
 [2019,351.3,365.2,659.,26.18,19.1],
 [2020,350.,363.,976.,28.3,25.],
 [2021,349.,361.,1451.,30.5,33.]]

# Yellow panel centre and side, soft edge, apparent size of the previous
# white panel, offset of the white centre in the rotating frame.
_WALL=[
 [2006,359.5,359.,18.6,.81,550.,-.25,-34.],
 [2007,359.5,359.,32.1,.95,574.,-.15,-36.2],
 [2008,359.7,359.,50.8,1.22,596.,-.5,-37.],
 [2009,359.7,358.8,77.7,1.57,625.,-.5,-39.5],
 [2010,359.5,358.9,113.3,2.06,659.,-.8,-41.5],
 [2011,358.9,358.6,163.6,3.21,702.5,-1.2,-44.],
 [2012,359.1,358.,232.7,7.43,757.,-1.75,-47.5],
 [2013,358.7,357.4,325.3,10.5,830.,-2.34,-52.3],
 [2014,358.6,356.9,443.6,19.1,928.,-2.87,-58.1],
 [2015,358.1,355.8,606.,24.2,1058.,-3.3,-66.3],
 [2016,356.3,356.,822.,32.1,1231.,-3.8,-77.5],
 [2017,355.8,355.5,1104.,43.,1417.,-4.1,-87.1],
 [2018,355.4,355.,1447.,55.,1631.,-4.4,-98.3],
 [2020,355.,354.,2427.,61.,1661.,-4.,-79.]]

# Apparent grid pitch, first vertical and horizontal offset. Use unwrapped
# coordinates so the lines keep moving in the same direction at half frames.
_GRID=[
 [2006,90.5,.2,17.4,0.4],
 [2007,84.7,.1,13.2,1.6],
 [2008,78.7,0.,5.4,3.6],
 [2009,72.9,-.47,-8.7,5.7],
 [2010,67.3,-1.1,-19.4,6.5],
 [2011,61.75,-1.95,-30.8,8.2],
 [2012,56.48,-2.49,-43.24,26.2],
 [2013,51.93,-2.91,-57.6,28.8],
 [2014,48.39,-3.83,-74.6,31.4],
 [2015,46.06,-4.23,-95.35,29.5],
 [2016,43.65,-2.58,-119.9,10.4],
 [2017,41.55,-3.02,-135.65,12.2],
 [2018,40.2,-3.55,-157.35,17.6],
 [2019,35.35,-1.45,-140.9,18.3],
 [2020,32.,-.6,-127.,20.]]
def grid(t):
    """Pitch and phase of the outer lines, relative to (360,360)."""
    p,x,y,a=kf(t,_GRID)
    if t>=2016:p*=2.
    return p,x,y,a

def aperture(t):
    return kf(t,_GATE)
def corners(t):
    cx,cy,w,angle,_=aperture(t)
    q=np.radians(angle)
    cs,sn=np.cos(q),np.sin(q)
    xy=np.float32([[-1,-1],[1,-1],[1,1],[-1,1]])*(w*.5)
    return np.float32(xy@np.array([[cs,sn],[-sn,cs]])+[cx,cy])

def rotate(x,y,degrees):
    q=np.deg2rad(degrees)
    cs,sn=np.cos(q),np.sin(q)
    return x*cs+y*sn,-x*sn+y*cs

def panel(u,v,side,b):
    # Convolution of a rotated square aperture with a soft optical kernel.
    a=1./max(.02,b*1.41421356)
    return (.5+.5*erf((.5*side-np.abs(u))*a))*(.5+.5*erf((.5*side-np.abs(v))*a))
def aperture_alpha(t,s):
    cx,cy,w,angle,b=aperture(t)
    x,y=coords(720*s,720*s)
    u,v=rotate(x-cx,y-cy,angle)
    return byte(panel(u,v,w,b)*255.)

# Vignette curves: centre and outer falloff in linear screen radius squared.
_COL=[
 [2006,247.,19.,244.,243.,155.,31.],
 [2007,259.,24.,256.,255.,164.,33.],
 [2008,244.,17.,245.,244.,153.,35.],
 [2009,244.,20.,246.,245.,157.,38.],
 [2010,261.,21.,257.,255.,173.,35.],
 [2011,260.,22.,257.,255.,173.,35.],
 [2012,260.,41.,257.,256.,169.,46.],
 [2013,260.,40.,257.,256.,168.,46.],
 [2014,244.,33.,243.,243.,159.,42.],
 [2015,248.,37.,249.,248.,163.,45.],
 [2016,254.,42.,256.,255.,163.,54.],
 [2017,259.,43.,263.,261.,169.,56.],
 [2018,255.,44.,255.,254.,165.,55.],
 [2019,258.,43.,258.,257.,168.,56.],
 [2020,251.,44.,251.,251.,158.,56.]]
def sun_wall(t,s):
    cx,cy,w,angle,b=aperture(t)
    qx,qy,j,h,prev,dx,dy=kf(t,_WALL)
    a0,ac,r,g,z,fall=kf(t,_COL)
    x,y=coords()
    # Position of the optical centre drifts a little to the right.
    vx=line(t,2006,365.,2012,381.,2013,385.,2015,370.,2019,365.)
    vy=line(t,2006,346.,2012,356.,2013,363.,2015,339.,2019,340.)
    v0=((x-vx)/496.)**2+((y-vy)/490.)**2
    falloff=v0*(.62+.39*v0)
    white=a0-ac*falloff
    rgbwhite=np.stack([white,white,white],axis=2)
    yel=np.float32([r,g,z])-color(falloff,(fall,fall*.951,fall*(1.083+.127*smooth(t,2014.,2018.))))
    yel+=color(spot(x,y,355.,378.,174.,173.),(0.,0.,3.))
    # Exposed sun behind the yellow panel. A second pale square had moved
    # up slightly as the camera began rotating.
    u,v=rotate(x-360.,y-360.,angle)
    if t<2015.5:
        back=panel(u-dx,v-dy,prev,line(t,2006,1.,2010,1.3,2013,3.05,2015,4.))
        bg=lerp(yel,rgbwhite,back[...,None])
    else:bg=rgbwhite
    if t<2017.8:
        m=panel(*rotate(x-qx,y-qy,angle),j,h)
        bg=lerp(bg,yel,m[...,None])
    else:
        m=np.ones_like(white);bg=yel
    # Thin cyan reflection through the top edge of the lens.
    streak=spot(x,y,297.5,11.,2.05,48.)*line(t,2006,.5,2008,.8,2011,.815,2016,1.,2018,1.,2019,.19)
    bg+=color(streak,(-19.,3.,-5.))
    # Fine grid, with the shutter stretching only the more distant lines.
    # Render this at full resolution so the crossing points stay stable.
    bg=byte(bg)
    base=grow(bg,s)
    q=720*s
    x,y=coords(q,q)
    u,v=rotate(x-360.,y-360.,angle)
    pitch,sx,sy,amount=grid(t)
    def stripe(a,p,offset,sigma):
        f=(a-offset)/p
        d=(f-np.rint(f))*p/sigma
        return np.exp(-.5*d*d)
    radial=((x-360.)/365.)**2+((y-360.)/365.)**2
    sharp=.81+1.33*radial
    strength=1./(1.+1.15*radial)
    ink=stripe(u,pitch,sx,sharp)+stripe(v,pitch,sy,sharp)
    if t<2016.5:
        fadefront=grow(m,s)
        strength*=1.-fadefront*.96
    op=ink*amount*strength
    if 2015.15<=t<2016.5:
        fadein=smooth(t,2015.15,2016.5)
        coarse=(stripe(u,pitch*2.,sx,sharp)+stripe(v,pitch*2.,sy,sharp))
        op+=coarse*fadein*5.
    base=cv.subtract(base,alpha3(byte(op)))
    return base

def amber(t,s,base):
    """Aperture's orange backing. The white type is composited by typeworld."""
    cx,cy,w,angle,b=aperture(t)
    x,y=coords()
    rad=((x-365.)/352.)**2+((y-361.)/351.)**2
    emit=np.float32(kf(t,[[2012,232.,134.,34.],[2013,244.,135.,34.],
         [2014,239.,127.,26.],[2015,246.,123.,21.],[2016,253.,126.,20.],
         [2017,255.,120.,19.],[2018,260.,126.,23.],[2019,263.,130.,26.],
         [2020,259.,131.,28.]]))
    heat=spot(x,y,390.,374.,152.,128.)
    board=emit+color(heat,(5.,9.,1.))-color(rad,(38.,36.,4.))
    board+=color(spot(x,y,310.,317.,131.,164.),(-3.,-6.,-1.))
    return over(base,grow(byte(board),s),aperture_alpha(t,s))

def portal(t,s):
    base=amber(t,s,sun_wall(t,s))
    if 2012.95<=t<2014:
        last_tip(base,t,s)
    return base,corners(t)

def last_tip(im,t,s):
    """Trailing upper corner of the raised red block prop."""
    if t>=2014:return
    # At the tail of the move its top edge has a long vertical streak,
    # while the short face to the right remains relatively sharp.
    dx,dy=kf(t,[[2013,0.,0.],[2013.5,-73.,100.],[2014,-163.,221.]])
    x,y=coords()
    u=x-dx;v=y-dy
    rim=fade(127.-u-.612*(v-564.),-5.,4.)
    body=fade(v,471.+u*.369,630.+u*.37)
    body*=.73+.27*fade(u,-147.,9.)
    body*=rim
    body*=1.-smooth(t,2013.64,2014.)
    col=[132.,37.,5.]+color(spot(u,v,35.,618.,119.,59.),(35.,16.,6.))
    col+=color(spot(u,v,21.,561.,53.,23.),(18.,9.,1.))
    im[:]=over(im,grow(byte(col),s),grow(byte(body*255.),s))
