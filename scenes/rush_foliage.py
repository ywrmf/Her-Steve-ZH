"""The small crowns in the middle distance, drawn in tree space.
The darker left tree, overlapping oaks and front shrub rise independently.
"""
from scenes.rush_paint import *

# Leaf positions are local to the tree's 336 by 426 shade map.
# Each lobe has a centre, two radii, a light bias, and a cut-off
# for the superellipse forming the stepped silhouette.
_LOBES={
 1:((177,92,112,89,.087,3.45),(91,175,87,81,-.087,3.3),
    (250,132,81,88,.119,3.6),(181,191,97,76,-.013,3.7),
    (287,186,48,59,.091,3.2),(125,222,82,71,-.084,3.7),
    (73,230,65,61,-.171,3.51)),
 2:((158,65,98,60,.02,4.65),(88,133,75,50,-.052,4.3),
    (260,137,76,69,.048,4.5),(174,160,119,88,-.013,4.7),
    (86,177,72,46,-.15,3.97),(223,202,69,44,-.087,3.8)),
 3:((139,93,120,88,-.034,3.84),(95,168,91,81,-.104,3.31),
    (239,161,94,94,-.107,3.93),(161,216,125,58,-.131,3.12),
    (261,243,78,61,-.201,3.58),(226,261,66,52,-.191,3.47)),
 4:((194,67,89,66,.049,3.17),(125,101,86,69,-.006,3.32),
    (60,176,57,65,-.134,3.12),(233,156,94,92,.076,3.72),
    (294,182,39,50,.176,3.81),(176,223,105,64,-.051,3.32),
    (102,219,71,56,-.063,3.58))}

@lru_cache(4)
def crown(seed):
    Y,X=np.mgrid[:426,:336].astype('f')
    cell=[0.,12.9,13.87,13.15,12.64][seed]
    sway=hashgrid(X,Y,cell*1.55,cell,seed=342+seed)
    qx=(np.floor((X+1.24*sway+Y*.027)/cell)+.5)*cell
    qy=(np.floor((Y+.81*sway-X*.009)/cell)+.5)*cell
    mask=np.zeros_like(X,dtype='u1')
    diffuse=np.zeros_like(X)
    for j,(cx,cy,rw,rh,shadow,power) in enumerate(_LOBES[seed]):
        u=(qx-cx)/rw
        v=(qy-cy)/rh
        inside=(abs(u)**power+abs(v)**power)<1.
        mask[inside]=255
        light=.476+.229*(u-.472*v)+shadow
        light+=.326*(qx/336.-.35)
        light-=.151*fade(qy,54.,221.)
        light+=.14*spot(qx,qy,cx-.32*rw,cy-.52*rh,rw*.49,rh*.42)
        diffuse[inside]=light[inside]
    # The near shrub obscures the bottom of several more distant lobes.
    diffuse-=.13*fade(qy,172.,266.)
    if seed in (1,2,3):
        diffuse-=.201*spot(qx,qy,72.,127.,79.,113.)
        diffuse+=.116*spot(qx,qy,229.,127.,58.,157.)
    if seed==4:
        diffuse+=.161*spot(qx,qy,266.,86.,107.,97.)
    diffuse+=.127*hashgrid(qx,qy,cell,seed=2725+seed)
    diffuse+=.069*hashgrid(X,Y,cell*1.73,cell*1.38,seed=2468+seed)
    diffuse+=.039*hashgrid(X,Y,cell*.56,cell*.72,seed=1528+seed)
    return mask,np.clip(diffuse,0.,1.)

def sunlight(t,l,m,h):
    # Warm colours arrive from the upper right. The near face loses
    # skylight as the camera looks back across the tree in silhouette.
    dusk=fade(t,1868.,1873.)
    shade=fade(t,1869.,1873.5)*(1.-fade(t,1876.,1881.))
    dawn=line(t,1852.,.73,1856.,.61,1860.,.91,1862.,1.,1864.,.32,1866.,.76,1868.,.81,1870.,0.)
    l=l+np.float32([2.,3.,2.])*dawn+np.float32([-10.,-9.,-.4])*dusk
    m=m+np.float32([5.,18.,3.])*dawn+np.float32([-44.,-28.,-.5])*shade
    h=h+np.float32([-9.,4.,7.])*dawn+np.float32([-23.,-13.,-1.3])*shade
    h+=np.float32([-20.,-12.,5.])*spot(np.float32(t),0.,1870.,0.,1.41)
    m+=np.float32([-8.,-3.,3.])*spot(np.float32(t),0.,1870.,0.,1.12)
    h+=np.float32([7.,10.,2.])*dawn
    m+=np.float32([3.,7.,-.55])*dawn
    h+=np.float32([16.,7.,0.])*shade
    return l,m,h

# Horizontal centre, top, full crown width and height of the low shrub.
# Its bottom edge catches up to the trunk just before the hands rise.
_SHRUB=[
 [1859.5,304.,777.,152.,142.],[1860.,296.,687.,162.,137.],
 [1861.,285.,621.,168.,123.],[1862.,278.,569.,173.,119.],
 [1863.,271.,526.,175.,121.],[1864.,255.,499.,188.,122.],
 [1865.,242.,455.,202.,139.],[1866.,227.,423.,212.,149.],
 [1867.,209.,397.,224.,157.],[1868.,195.,371.,234.,171.],
 [1869.,177.,351.,240.,178.],[1870.,149.,347.,243.,181.],
 [1871.,117.,339.,247.,189.],[1872.,69.,333.,254.,193.],
 [1873.,19.,325.,259.,197.],[1874.,-36.,314.,261.,207.],
 [1875.,-109.,301.,267.,218.],[1876.,-181.,284.,271.,233.]]

def project(seed,t,cx,y0,w,h):
    if seed==1:
        w*=line(t,1854,1.039,1860,1.006,1864,1.073,1868,1.31,1871,1.38)
        cx+=line(t,1854,0.,1860,0.,1864,6.,1868,2.,1871,-4.)
    if seed==2:
        w*=line(t,1854,1.03,1860,.948,1862,.912,1864,.97,1868,.96,1871,.974)
        h*=line(t,1854,1.,1861,.98,1863,.971,1865,.989,1868,1.,1871,1.)
    if seed==3:
        w*=line(t,1857,1.026,1860,.99,1864,1.023,1868,1.183,1870,1.38)
        cx+=line(t,1857,0.,1862,-2.,1864,-14.,1866,-6.,1868,6.,1870,23.)
    if seed==4:
        cx,y0,w,h0=kf(t,_SHRUB)
        h=h0*(426./285.)/1.045*(1.-.024*fade(t,1866.,1869.))
        cx+=line(t,1862.,0.,1864.,-6.,1866.,-19.,1868.,-9.,1870.,9.,1872.,0.,1875.,0.)
        w*=line(t,1862.,.99,1864.,1.038,1866.,1.157,1868.,1.091,1870.,1.05,1873.,1.)
        h*=line(t,1862.,1.,1864.,1.026,1866.,1.064,1868.,1.037,1871.,1.)
    return cx,y0,w,h

@lru_cache(1)
def leaf_tiles():
    y,x=np.mgrid[:426,:336].astype('f')
    x-=167.
    # Two slightly different viewpoints meet in the dark seam. Both
    # sides have chunky squares with a few small chips out of the edge.
    twist=.96*np.sin((y+5.)*.091)
    cell=16.3
    u=np.floor((x-4.3-y*.061+twist)/cell)
    v=np.floor((y-3.1+x*.021-.63*np.sin(x*.1))/cell)
    a=u*cell+cell*.5+4.3
    b=v*cell+cell*.5+3.1
    chess=(u+v)%2.-.5
    speck=hashgrid(u,v,1.,seed=5187)
    height=.679+.175*fade(a,-46.,31.)
    height-=.302*spot(a,b,-49.,115.,26.,121.)
    height-=.16*spot(a,b,-89.,21.,31.,71.)
    height+=.084*spot(a,b,-112.,121.,59.,39.)
    height+=.104*spot(a,b,146.,157.,41.,44.)
    height-=.082*spot(a,b,78.,135.,44.,72.)
    height-=.716*fade(b,147.,248.)
    height+=.104*spot(a,b,-6.,204.,39.,28.)
    height-=.113*spot(a,b,61.,212.,26.,26.)
    # Alternating fronts and shadowed squares in the bottom fringe.
    jump=fade(b,143.,204.)
    height+=chess*(.192+.148*jump)*(.981-.573*fade(a,57.,157.))
    height+=speck*(.092+.084*jump)
    height+=hashgrid(x,y,5.1,7.2,seed=733)*.023
    change=.18*fade(a,-41.,66.)+.143*spot(a,b,136.,129.,52.,76.)
    change-=.063*spot(a,b,-46.,104.,29.,136.)
    change-=.082*spot(a,b,39.,72.,92.,106.)
    change+=.077*spot(a,b,-132.,141.,42.,71.)
    return np.float32(height),np.float32(change),np.float32(a),np.float32(b)

def light_tiles(v,t):
    h,turn,x,y=leaf_tiles()
    h=lerp(v,h,line(t,1853.,.476,1856.,.511,1861.,.622,1866.,.713,1871.,.769,1876.,.681))
    h-=.084*spot(x,y,-13.,11.,93.,48.)*fade(t,1861.,1865.)
    h-=.065*spot(x,y,-48.,123.,21.,88.)
    h+=.037*spot(x,y,-11.,149.,89.,69.)
    h-=.119*spot(x,y,55.,226.,41.,33.)
    h+=.104*spot(x,y,0.,219.,26.,31.)
    h+=turn*line(t,1853.,0.,1867.,.04,1869.,.23,1871.,.82,1874.,1.,1877.,.91)
    # Milky sky on the highest squares, a deeper shadow at the left
    # shoulder, reflected light just above the split trunk.
    sunset=fade(t,1868.,1873.)
    h+=.227*spot(x,y,-32.,21.,27.,43.)
    h-=(.038+.118*sunset)*spot(x,y,45.,23.,60.,66.)
    h-=.185*spot(x,y,-119.,114.,31.,44.)
    h-=.124*spot(x,y,-53.,102.,17.,81.)
    h-=.066*spot(x,y,27.,36.,93.,41.)*(1.-sunset)
    h+=.094*spot(x,y,-12.,128.,29.,53.)
    h+=.122*spot(x,y,6.,119.,45.,39.)
    h+=.192*spot(x,y,-21.,198.,36.,23.)
    h-=(.011+.091*sunset)*spot(x,y,63.,159.,49.,49.)
    h+=.082*hashgrid(x,y,20.2,16.7,seed=459)*fade(x,-132.,-32.)
    return np.clip(h,0.,1.)

def small_lights(im,seed,t):
    """The crowns just beyond the front tree catch the light a little earlier."""
    n=seed
    if n==4 or t>=1877.:return im
    h,w=im.shape[:2]
    step=3
    y,x=np.mgrid[:h:step,:w:step].astype('f')
    under=spot(x,y,127.,164.,119.,62.)
    crest=spot(x,y,168.,53.,174.,86.)
    if n==1:
        sun=line(t,1854.,.11,1857.,.69,1860.,1.,1862.,1.,1864.,.68,1866.,.77,1867.,.4,1868.,.17,1869.,0.)
        dusk=line(t,1866.,0.,1868.,.72,1870.,.91,1873.,1.,1877.,0.)
        tint=color(under*sun,(29.,61.,-4.8))+color(crest*sun,(7.,15.,8.))
        tint-=color((crest+.43*under)*dusk,(19.,18.,3.5))
        tint-=color(spot(x,y,238.,111.,99.,107.)*sun,(12.,17.,.8))
        tint+=color(spot(x,y,145.,216.,118.,51.)*sun,(9.,13.,2.))
        tint+=color(spot(x,y,116.,176.,66.,85.)*spot(np.float32(t),0.,1868.,0.,.84),(11.,19.,-2.))
    elif n==2:
        sun=line(t,1854.,.21,1857.,.63,1859.,1.,1862.,1.,1864.,.21,1865.,0.)
        dusk=line(t,1863.,0.,1866.,.56,1868.,.76,1870.,1.,1872.,1.,1877.,0.)
        tint=color(under*sun,(25.,47.,-6.))+color(crest*sun,(11.,24.,2.))
        tint-=color(crest*dusk,(27.,30.,10.))
        tint+=color(spot(x,y,96.,137.,76.,67.)*dusk,(6.,12.,-3.))
    else:
        sun=line(t,1859.,0.,1860.,.53,1862.,1.,1865.,.91,1869.,.1,1872.,0.)
        tint=color((.96*under+crest)*sun,(14.,12.,-4.))
    tint=size(tint,w,h)
    a=im[:,:,3:4].astype('f')*(1./255.)
    im[:,:,:3]=byte(im[:,:,:3]+a*tint)
    return im
