"""Dissolve fronts, the updraft and a separate low-frequency dust trail."""
from gfx import *
# front position in coordinates relative to the crown
FRONT=[[910,-59],[913,-38],[916,-18],[919,6],[922,29],[925,41],[928,54],
       [932,70],[936,91],[939,118],[942,140],[945,160],[948,179],[951,202],
       [954,229],[957,255],[960,283],[963,313],[968,361],[976,441]]
# Crack seeds are on local faces of the moving model. The last pair gives two propagation
# speeds in pixels / source frame. The voids open before the advancing dissolution band.
CRACKS=[
 (912.8,19,2,1.5,1.8),(913.1,62,6,2.4,1.1),(914.7,47,4,1.42,1.6),
 (913.5,24,27,2.54,2.08),(914.,80,30,1.83,1.77),(915.,98,38,1.64,1.71),
 (915.2,0,24,1.71,2.64),(917.7,1,41,1.9,1.65),(914.5,103,6,1.9,1.7),
 (918.4,51,48,1.43,2.04),(919.7,64,56,1.55,2.6),(921,46,67,1.4,1.81),
 (921.6,52,105,1.50,1.12),(922.9,100,104,1.27,1.6),(924,93,97,1.9,1.1),
 (924.9,28,77,1.27,1.53),(926.8,19,107,2.4,1.17),(923.2,-7,72,1.91,.82),
 (925,75,99,1.66,1.25),(925,103,59,1.4,2.4),(925,11,65,1.6,2.1),
 (929.3,21,140,1.56,1.13),(929.5,34,141,1.13,1.26),(930.2,88,142,1.72,1.08),
 (931.5,75,142,2.21,1.11),(930.5,121,151,1.73,1.27),(931,-46,114,1.82,1.31),
 (933,-39,115,2.31,1.92),(934,-24,135,1.51,1.4),(935.3,-41,152,1.51,1.21),
 (935,-59,149,1.29,1.68),(938,-10,172,2.01,1.96),(936.,-4,187,2.38,1.99),
 (940,12,191,1.43,1.22),(937,99,158,2.18,2.21),(940,121,178,1.7,1.22),
 (941,102,181,1.43,1.90),(938,128,205,1.25,1.53),(941,129,218,1.64,1.31),
 (942,141,222,2.05,1.55),(943,156,219,1.45,1.87),(941,113,189,1.41,1.45),
 (943,-50,191,1.18,1.1),(949,-63,196,1.37,1.43),(947,-50,211,1.7,1.6),(945,-48,229,1.38,1.15),(945.2,6,229,1.27,1.5),
 (945,53,243,1.06,1.93),(945,-16,249,1.38,1.81),(946,83,264,1.45,1.68),(949,39,238,1.11,1.67),(951,11,253,1.46,1.06),(951,111,253,1.56,1.48),
 (948,108,262,1.68,1.26),(951,126,259,1.87,1.34),(947,-62,303,1.21,1.45),
 (950,16,242,2.,1.2),(952,22,216,1.2,1.91),(951,4,265,1.81,2.1),(951,-32,264,1.7,1.32),
 (953,-4,241,1.99,1.22),(951,38,229,1.6,1.94),(950,122,258,1.22,1.11),
 (933,-8,117,1.89,1.41),(937,-38,139,1.1,1.84),(931,-39,121,1.46,1.4),(934,-30,110,1.33,1.46),
 (938,-25,123,1.93,1.7),(935,-27,143,1.75,1.81),(935,-53,124,1.73,1.9),(935,-66,128,1.73,1.9),
 (952,-45,302,1.17,1.38),(951,-26,293,1.4,1.07),(951,9,298,1.37,1.55)]
# Last points to let go (tips of the cubes, elbow, collar and wrist)
REMAINS=[
 (938.,23,47,2.35,2.24),(943.6,4,86,3.24,2.3),(951.,75,110,1.9,2.06),(947.,75,84,1.65,2.22),
 (950.7,119,104,1.43,1.44),(946,-24,115,1.26,1.79),(947,58,133,1.61,1.25),
 (952.,-33,166,3.23,2.13),(953.,-51,183,2.62,2.),(958.,-46,215,1.32,2.31),(954,42,198,1.47,1.1),(957,143,187,1.9,1.44),
 (960.,10,210,1.47,1.9),(959.,37,205,2.39,2.09),(959.,17,269,2.1,2.5),(962.,-2,271,1.7,1.41),(963.8,127,265,2.64,1.54),(955.,113,153,1.86,2.32),(953.,105,179,1.8,2.52),(955.,84,189,2.41,2.23),(963,56,218,1.6,1.37)]
def spots(data,x,y,birth,side,s):
    for n,u,v,rx,ry in data:
        l=max(0,int((144+u-32)*s));r=int((144+u+32)*s)
        a=max(0,int((58+v-32)*s));b=int((58+v+32)*s)
        window=np.s_[a:b,l:r]
        dist=np.hypot((x[window]-u)/rx,(y[window]-v)/ry)
        if side==1:dist*=1.76+.063*dist
        else:dist+=np.maximum(0.,dist-5.7)*.47
        region=birth[window]
        if side<0:np.minimum(region,n+dist,out=region)
        else:np.maximum(region,n-dist,out=region)
@lru_cache(None)
def fracture(s):
    # Fracture density changes with depth. Large fissures and the chipped outline have
    # separate frequencies. All displacement fields live on the object, never in screen space.
    wh=(390*s,540*s)
    yy,xx=np.mgrid[:wh[1],:wh[0]].astype('f')/s
    xx-=144; yy-=58
    def fnoise(seed):
        return sum(noise2d(wh,v*s,i+seed)*w for i,(v,w) in enumerate(((9.7,1.75),(5.4,1.21),(2.3,1.19),(1.35,.77))))
    x=xx+fnoise(442);y=yy+fnoise(519)
    dated=np.interp(y,[-59,0,28,64,81,105,130,161,190,221,263,315,385,490],
                      [903,922.7,926,930,934,938,942,946,952,957,962,969,977,984]).astype('f')
    dated+=np.clip((x-55)*.013,-.6,1.9)
    # Mid-plane of the face is slow to break apart. The silhouette chips first.
    dated+=np.where((x>9)&(x<116),np.exp(-((y-121)/34)**2)*2.06,0.)
    dated-=np.where(x<-46,np.exp(-((y-143)/34)**2)*1.85,0.)
    dated+=np.where(x>95,np.exp(-((y-175)/59)**2)*2.2,0.)
    dated-=np.clip((y-225)/73,0.,1.)*2.3
    dated+=np.clip((-x-23)/32.,0.,1.)*3.42*np.exp(-((y-205)/62.)**2)
    dated+=sum(noise2d(wh,v*s,i+608)*w for i,(v,w) in enumerate(((28,1.42),(12,1.33),(6.1,.91))))
    spots(CRACKS,x,y,dated,-1,s)
    spots(REMAINS,x,y,dated,1,s)
    dated+=sum(noise2d(wh,v*s,i+763)*w for i,(v,w) in enumerate(((5.2,.81),(3.3,.82),(1.56,.76),(.9,.57))))
    return dated
def dissolve(idx,back,t,s,pivot):
    if t<911:return idx
    if t>971:return back
    x0,y0=np.round((pivot+at(t,"embrace",True)+[-144,-58])*s).astype(int)
    u=fracture(s)
    col=max(-x0,0);row=max(-y0,0);x0+=col;y0+=row
    h=min(u.shape[0]-row,idx.shape[0]-y0)
    w=min(u.shape[1]-col,idx.shape[1]-x0)
    if w<=0 or h<=0:return idx
    front=u[row:row+h,col:col+w]
    region=idx[y0:y0+h,x0:x0+w]
    rear=back[y0:y0+h,x0:x0+w]
    # Complete the hidden far faces as the arms uncover them.
    remove=(region<=6)&(front<t)
    if t>943:
        transition=front<t+np.clip(.48*(t-942),1.,8.)
        transition|=(np.arange(h)[:,None]/s-58)<(t-945)*20.-26
        remove|=(region>=7)&transition
    region[remove]=rear[remove]
    return idx
@lru_cache(None)
def cloud():
    # Each grain keeps a consistent identity over time
    count=7900
    r=rng(501)
    u=r.random(count)
    times=np.interp(u,[0,.015,.134,.25,.41,.59,.74,.89,1],[916,921,929,936,943,950,957,964,970])
    col=r.uniform(-1,1,count)
    base=np.interp(times,[913,930,940,952,958,970],[242,238,208,201,190,160])
    width=np.interp(times,[913,928,938,952,958,970],[47,69,96,113,91,104])
    py=np.interp(times,[913,921,927,933,939,945,951,958,965,970],[228,276,311,360,420,483,544,638,752,819])
    arc=np.sin((times-932)*.58+col*5.4)
    col+=.10*arc
    # Twinned dust plumes lift free of the two forearms.
    bias=np.interp(times,[927,936,947,952,970],[0.,.06,.10,.17,.18])
    col=(1.-bias)*col+bias*np.sign(col)*.97
    px=base+col*width+r.normal(0,3,count)
    px+=np.interp(times,[920,929,938,945,952,960,966],[0,1,3,1,-3,-8,-11])
    py+=r.normal(0,18,count)+8.1*arc
    speed=r.normal(1,.32,count)
    end=r.uniform(12.,33,count)+r.normal(0,3.2,count)
    rad=np.clip(r.lognormal(-.32,.35,count),.45,2.1)
    return (times,px,py,speed,end,rad,r.normal(0,1,count),r.normal(0,1,count),r.random(count),r.uniform(0,7,count))
def grains(t,s):
    born,x,y,speed,life,rad,h,v,tintid,phase=cloud()
    age=t-born; f=(age>=0)&(age<life)&(t<1004)
    age=age[f];k=born[f];life=life[f]
    # observed velocity is the sum of camera descent and relative lift
    h=h[f];v=v[f];speed=speed[f];phase=phase[f]
    fall=np.clip((k-929)/23,0,1)
    u=age*(.60+.066*np.minimum(32,age))
    px=x[f]+age*(-1.65+1.85*fall)+u*speed+(1.2*h+.32*np.sin(x[f]*.023))*age
    py=y[f]+age*(3.49-.62*fall)-u*1.62*speed+v*age*1.18
    px+=np.interp(t,[913,928,938,946,956,969,982],[0,-6,-9,-17,-19,-20,-15])
    py+=np.interp(t,[913,927,938,946,955,964,971,984],[0,11,17,10,1,-18,-37,-55])
    px-=.015*(px-194.)
    px+=np.interp(t,[915,930,939,951,960,969,980],[3,0,2,1,1,7,6])
    py+=np.interp(t,[915,930,940,950,960,970,984],[8,3,4,1,2,3,1])
    py-=np.minimum(26,.55*age**1.3)*np.clip((t-929)*.082,0.,1.)*.67
    py+=6.*np.sin(.78*phase+.08*t)*np.clip(age/10,0,1)
    px+=np.interp(t,[921,927,936,944,954,966,977],[0,2,3,2,3,7,4])
    px+=np.clip((t-935)*.14,0.,1.)*np.clip((t-965)*-.06,0,1)*np.sin(phase*1.7+age*.07)*3.4
    py+=np.minimum(.10*age**1.34,15.)*np.clip((965-t)/12,0.,1.)
    px+=.043*age**1.34*np.sin(phase+.35*age)
    py+=.066*age**1.36*np.sin(phase+.26*age)
    strength=(.79+.215*np.sin(phase+.22*age))*np.clip(1.65*(life-age)/life,0,1)
    strength*=np.interp(t,[912,917,930,937,944,952,962,970,979,990,1002],[0,.20,.88,.89,.85,.82,.79,.72,.55,.33,0])
    strength*=1.-.30*smooth(t,936,943)*smooth(t,957,948)*np.clip((py-308-4.*(t-941))/112,0.,1.)
    px-=np.clip(age/12,0,1)*np.interp(t,[933,944,952,964,976],[0,1,1,7,11])
    py+=np.interp(t,[943,951,960,967,973,988],[0,3,11,18,22,20])
    rad=rad[f]*(1.+.12*np.clip((t-940)/22,0,1))
    active=(px>0)&(px<440)&(py>0)&(py<720)&(strength>.024)
    return px[active],py[active],rad[active],strength[active],tintid[f][active]
@lru_cache(None)
def smoke_map():
    return np.clip(1.+sum(noise2d((540,780),r,287+i)*m for i,(r,m) in enumerate(((45,.19),(24,.16),(11,.11),(6,.063)))),.16,2.2)
def haze(t):
    y,x=np.mgrid[0:720:4,0:440:4].astype('f')+1.5
    haze=np.zeros_like(y)
    for i,(start,ox,oy,vx,vy,sx,sy,power,life) in enumerate([
        (921,252,269,2.83,2.4,44,39,16,38),(927,234,305,2.25,1.67,43,44,19,39),
        (930,172,353,1.62,1.43,42,45,19,38),(934,240,372,1.56,1.46,44,48,20,55),
        (939,183,426,1.93,1.84,40,54,31,49),(944,224,474,1.35,.93,29,43,29,43),
        (943,197,439,1.15,1.55,33,65,24,41),(947,245,499,1.18,1.,31,35,26,41),
        (950,93,558,.47,1.40,38,43,30,53),(953,135,540,1.24,1.87,49,43,14,40),
        (954,94,652,.56,.34,50,70,29,49),(956,154,633,.62,.63,54,68,29,52),
        (957,183,536,1.31,1.12,53,62,15,45),(963,83,708,.59,.85,46,54,26,53),(968,58,798,.92,.56,53,70,26,44),
        (972,185,830,.52,.25,62,80,31,46)]):
        a=t-start
        if not 0<a<life:continue
        b=a/life
        gain=power*min(1,a/13)*np.clip((1.-b)*1.9,0.,1.)
        dx=x-ox-vx*a-14*np.sin(.15*a+i)
        dy=y-oy-vy*a-8*np.cos(.18*a+i)
        haze+=gain*np.exp(-.5*((dx/sx)**2+(dy/sy)**2))
    cloud=cv.remap(smoke_map(),(x-1.52*(t-965)+50).astype('f'),(y-.91*(t-965)+27).astype('f'),cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
    return haze*cloud*line(t,925,.30,937,.5,945,.84,957,.86,966,.93,979,.96,995,.84,1015,1)
def mist(dst,t,s):
    if t<916 or t>=1016:return
    dust=frame(s,0,(440,720),1)
    x,y,r,a,hue=grains(t,s)
    xx=np.int32(x*s*16);yy=np.int32(y*s*16)
    rr=np.int32(r*s*16)
    v=np.uint8(np.clip(a*(170+73*hue),0,255))
    for j in np.argsort(v):
        cv.circle(dust,(int(xx[j]),int(yy[j])),int(rr[j]),int(v[j]),-1,cv.LINE_AA,4)
    dust=blur(dust,s*line(t,916,.30,935,.41,947,.39,960,.49,970,.56,988,.77))
    # Dust behind the model is hidden by solid faces.
    dust=cv.multiply(dust,np.maximum(37,255-cv.cvtColor(dst[:,:440*s],cv.COLOR_RGB2GRAY)),scale=1./255)
    fog=size(np.uint8(np.clip(haze(t),0,255)),440*s,720*s)
    lower=(1.-.50*smooth(t,938,949)*np.clip((np.arange(720*s)[:,None]/s-(497+4.7*(t-952)))*.014,0.,1.))
    dust=np.uint8(dust*lower)
    # Out-of-focus near particles around the dark sleeve, in front of the smaller figure.
    xx=np.arange(440*s,dtype='f')[None,:]/s
    yy=np.arange(720*s,dtype='f')[:,None]/s
    near=np.uint8(np.clip(1.29-(xx-.206*yy+3)*.014,0.,1.)*np.clip((yy-440)*.008,0.,1.)*255*ramp(t,944,958))
    dust=over(dust,mul(blur(dust,s*.98),1.09),near)
    fog=blur(fog,2.3*s)
    both=cv.add(tint(dust,[251,253,255]),tint(fog,[240,244,250]))
    ca=line(t,918,.22,944,.17,963,.28,980,.67,1000,.71)
    fg=aberrate(both,s*ca)
    sub=dst[:,:440*s]
    sub[:]=cv.add(sub,cv.multiply(fg,255-sub,scale=1/255))


@lru_cache(None)
def motes():
    # Secondary glints from the sleeve. Near motes face a stronger lateral dispersion.
    seq=rng(7183)
    q=seq.standard_normal((9,2250)).astype('f')
    j=seq.uniform(0,1,q.shape[1])
    start=np.interp(j,[0,.13,.54,.84,1.],[939,949,957,969,983])
    group=seq.uniform(0,1,q.shape[1])
    y=np.interp(start,[939,945,953,960,971,983],[455,520,563,645,713,775])
    x=np.where(group<.39,(104.-2.5*(start-941))+q[0]*33,(195.-1.95*(start-941))+q[0]*42.)
    y+=np.where(group<.39,57,14)
    y+=q[1]*34.
    life=seq.uniform(9.,26.,q.shape[1])
    drift=.64+1.3*q[3]
    lay=1.15+1.65*q[4]
    radius=np.clip(.78+.17*q[5],.43,1.33)
    lum=np.clip(189.+37.*q[6],114,255)
    return start,x,y,life,drift,lay,radius,lum,q[7],q[8],group

def specks(out,t,s):
    if t<939 or t>1007:return
    born,x,y,life,vx,vy,r,lum,p1,p2,group=motes()
    age=t-born
    u=age/life
    active=(u>=0)&(u<1)
    q=np.clip(u[active],0,1)
    a=age[active]
    x=x[active]+vx[active]*a+1.7*np.sin(a*.38+p1[active]*2.6)+.038*a**2
    y=y[active]+vy[active]*a+1.4*np.sin(a*.52+p2[active]*1.8)-.094*a**2
    near=group[active]<.39
    l=lum[active]*np.clip(4.*q,0,1)*np.minimum(1.,1.85*(1.-q))
    l*=line(t,939,.14,945,.46,950,.71,957,.93,964,.93,974,.76,982,.60,996,.36,1007,0)
    l*=np.where(near,.77,1.19)
    r=r[active]*np.where(near,1.62,1.)
    # Constrain the dispersion to the image border; the small central motes stay white.
    plates=[np.zeros((362*s,382*s),np.uint8)for _ in range(2)]
    for k in np.where((x>-3)&(x<376)&(y>362)&(y<724)&(l>6))[0]:
        cv.circle(plates[int(near[k])],(int(x[k]*s*16),int((y[k]-358)*s*16)),int(r[k]*s*16),int(l[k]),-1,cv.LINE_AA,4)
    fg=tint(blur(plates[0],s*line(t,944,.31,960,.43,977,.62,990,.73)),[255,250,251])
    edge=blur(plates[1],s*line(t,944,.68,957,1.2,970,1.54,988,1.91))
    delta=line(t,940,.52,953,.95,964,1.42,975,1.6,990,1.1)
    chroma=cv.merge([shift(edge,s*delta),shift(edge,-s*delta),shift(edge,-s*delta*.72)])
    fg=cv.add(fg,cv.addWeighted(chroma,.68,alpha3(edge),.32,0))
    sub=out[358*s:,:382*s]
    sub[:]=cv.add(sub,cv.multiply(255-sub,fg,scale=1./255))
