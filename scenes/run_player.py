"""Keyed fall of the detached music-player panel.

The panel's local origin is at its lower left. All type, icons and the track
indicator are painted independently at the current projected pixel size.
"""
from gfx import *
from dataclasses import dataclass

@lru_cache(None)
def white_card(s):
    # Natural falloff at the outside of the page.
    y,x=np.mgrid[:720*s,:720*s].astype('f')/s
    v=7*((x-360)/360)**2+7*((y-315)/405)**2
    return alpha3(np.uint8(np.maximum(235,255.-v)))

def paper(n,s):
    glow=line(n,2385,0,2387,0,2389,.04,2391,.23,2393,.58,2395,.79,2397,.9,2399,.97)
    return over(white_card(s).copy(),frame(s,(254,254,254)),glow)

def page_edges(dst,n,s):
    if n<2387.5:return
    edge=(1,1,1)
    x0=line(n,2387,720,2388,718,2389,717,2391,715,2392,715,2395,717,2397,720)
    poly(dst,[(x0,0),(720,0),(720,360),(x0+6,360)],edge,s)
    y0,y1=kf(n,[[2388,740,730],[2390,735,718],[2391,730,717.5],
              [2392,727,715.5],[2394,724,713.5],[2396,720,713],
              [2397,717.8,713.5],[2398,715.6,714.5],[2399,713.9,716.3],[2399.5,713.1,717.2]])
    poly(dst,[(0,y0),(720,y1),(720,720),(0,720)],edge,s)
    x1,x2=kf(n,[[2395,-4,-2],[2396,-1,.9],[2397,.4,2.4],[2398,3.2,3.4],[2399,6.1,2.8],[2399.5,7.4,2.5]])
    if n>=2395:poly(dst,[(0,0),(x1,0),(x2,720),(0,720)],edge,s)

# Five-step display glyphs. The colons and the narrow "1" have their own advances.
_DIGITS={
    '0':('0110','1001','1001','1001','0110'),
    ':':('0','1','0','1','0'),
    '5':('1111','1000','1110','0001','1110'),
    '9':('0110','1001','0111','0001','0110'),
    '2':('0110','1001','0010','0100','1111'),
    '1':('01','11','01','01','01')}

class Panel:
    def __init__(self,t,s):
        x0,x1,y0,b,sy,a,*cols=at(t,'run/player')
        self.s=s
        self.x0=x0;self.sx=(x1-x0)/687.
        self.y0=y0;self.sy=sy;self.a=a;self.b=b
        self.col=np.asarray(cols[:3]);self.blue=np.asarray(cols[3:])
        self.white=mix([230,227,225],[244,240,237],ramp(t,2388,2397))
        self.image=frame(s,0,(720,min(720,np.ceil(y0+37))),4)
    def xy(self,points):
        x,y=np.asarray(points).T
        # The two vertical edges have a small independent perspective shear.
        xp=self.x0+x*self.sx+y*self.sy*(self.a-.0047*x/687.)
        yp=self.y0+(xp-360)*self.b+y*self.sy
        return np.column_stack([xp,yp])
    def poly(self,c,*points):
        poly(self.image,self.xy(points),rgb(c)+(255,),self.s)
    def rect(self,c,x,y,w,h):
        if y+h<0 and self.y0+30+self.sy*(y+h)<0:return
        self.poly(c,(x,y),(x+w,y),(x+w,y+h),(x,y+h))
    def digits(self):
        for glyphs,xs in [('0:59',[60,96,110,143]),('2:51',[519,555,570,603])]:
            for x,ch in zip(xs,glyphs):
                # Slightly wider verticals and square-pixel corners.
                dx=7.15 if ch!=':' else 7.35
                for j,row in enumerate(_DIGITS[ch]):
                    for i,d in enumerate(row):
                        if d=='1':
                            self.rect(self.white,x+i*dx,-215.5+j*8.04,dx+.04,7.99)
    def icons(self):
        c=self.white
        for x in [191.5,479.5]:self.rect(c,x,-103,9.9,53.4)
        # Five stepped columns in the central play triangle.
        for i,w in enumerate([11,10,10,10,10]):
            self.rect(c,314+(i*10.25),-111.8+i*7.04,w,70.4-i*14.08)
        for i in range(4):
            self.rect(c,435.4+i*9.45,-103+i*7.7,9.9,53.7-i*15.4)
            self.rect(c,235.9-i*9.3,-103+i*7.7,9.9,53.7-i*15.4)
    def display(self):
        c=self.col;d=c*.35
        # Blank display is a raised inset with a narrower edge at the top.
        self.rect(d,169,-529,342,297)
        self.rect(c*.58,166,-519,347,276)
        self.rect(d,168,-520,343,280)
        self.rect((255,254,254),176,-520.8,327,279.7)
        self.rect(c*.42,67,-161,545,30)
        self.rect(c*.41,60,-154,559,17)
        self.rect(c*.74,69,-154,541,16)
        self.rect(self.blue,69,-154,279.5,16)
        self.digits()
    def body(self):
        c=self.col
        # Stair-stepped casing and a narrow catch-light on the left.
        self.poly(c*.72,(0,-700),(687,-700),(687,-25),(679,-25),(679,-16),
                  (671,-16),(671,-9),(662,-9),(662,0),(30,0),
                  (30,-8),(17,-8),(17,-15),(8,-15),(8,-26),(0,-26))
        self.rect(c*.45,1,-700,6,673)
        self.rect(c*1.36,7,-700,7,676)
        self.rect(c*.51,674,-700,7,674)
        self.rect(c*.82,15,-700,656,677)
        self.rect(c*.92,15,-700,650,673)
        self.rect(c,17,-700,641,670)
        self.rect(c*.49,18,-20,645,10)
        self.rect(c*.57,28,-9,636,5)
        if self.y0>74:self.display()
        self.icons()

def paint(dst,n,s):
    if n<2386.5:return dst
    page_edges(dst,n,s)
    p=Panel(n,s)
    p.body()
    # At the last shutter a narrow strip of static shows outside the casing.
    if n>=2399:
        a=frame(s,0,channels=1)
        poly(a,p.xy([(-22,-700),(707,-700),(707,0),(-22,0)]),255,s)
        e=alpha3(np.uint8(np.clip(177+noise2d((720*s,720*s),1.45*s,621)*38,0,255)))
        dst[:]=over(dst,e,a)
        page_edges(dst,n,s)
    im=blur(p.image,.88*s)
    h=im.shape[0]
    dst[:h]=cv.add(im[:,:,:3],cv.multiply(dst[:h],alpha3(255-im[:,:,3]),scale=1./255))
    return dst
