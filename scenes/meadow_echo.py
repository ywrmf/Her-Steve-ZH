"""The last traces of the flower garden. Reused by the following shot.

All colors in this small underpainting are mixed independently. The pale sky,
blue delphiniums and low green leaves persist at different rates.
"""
from gfx import *
from curves import inkpath
from .meadow_brush import glow,daub,tooth
_s=.5

@lru_cache(1)
def _wash():
    sky,west,east,leaves=[frame(_s) for _ in range(4)]
    def paint(a,c,txt):
        inkpath(a,txt,tuple(bytes.fromhex(c)),_s)
    paint(sky,'164954','M0 0 H720 V235 L690 185 L666 220 L606 199 L585 144 L553 116 L532 50 Q512 36 491 51 L415 54 L384 74 L332 81 L302 64 Q281 11 195 39 L135 80 L110 119 L55 103 L0 166 Z')
    paint(sky,'154050','M0 0 H188 L130 19 L97 86 L61 65 L12 81 L0 104 Z')
    glow(sky,_s,330,7,144,70,'08606c',.87,.9)
    glow(sky,_s,488,17,119,39,'114652',.92)
    glow(sky,_s,652,49,77,44,'38303b',.49)
    glow(sky,_s,624,100,103,46,'175262',.85)
    glow(sky,_s,700,119,46,89,'653f3b',.42)
    for x,y,r in [(58,167,14),(92,176,13),(65,184,18),(610,148,8),
                  (687,152,16),(493,212,8),(24,35,9),(640,57,8)]:
        glow(sky,_s,x,y,r,r*.86,'553638',.7)
    # Receding left spire and a few intermittent strokes up its left edge.
    paint(west,'263c42','M0 155 Q29 198 50 207 L56 246 L34 282 L37 321 L57 350 L49 398 L21 416 L0 461 Z')
    paint(west,'1f4c54','M0 204 L43 202 L49 262 L15 283 L31 352 L0 372 Z')
    paint(west,'214554','M0 438 L43 465 L93 473 L72 523 L91 550 L71 586 L56 632 L50 678 L98 711 L0 718 Z')
    paint(west,'1c4266','M0 437 Q17 454 47 469 L70 484 L76 491 L58 494 L82 530 L60 539 L89 580 L30 573 L3 599 Z')
    glow(west,_s,55,549,37,36,'104a74',.96)
    glow(west,_s,7,238,42,33,'253964',.73)
    glow(west,_s,36,622,31,60,'174354',.67)
    # A tall floret at the east edge remains legible through the next cut.
    paint(east,'283a44','M720 83 L691 211 L669 177 L661 248 L624 276 L595 333 L559 339 L605 387 L630 446 L720 456 Z')
    paint(east,'193655','M579 345 L603 295 L636 232 L652 177 L666 189 L677 241 L689 232 L701 191 L720 244 L720 288 L689 323 L699 358 L665 378 L627 418 L591 413 Z')
    paint(east,'173763','M592 340 L633 277 L653 199 L669 215 L668 257 L685 292 L689 316 L694 364 L675 376 L643 368 L628 402 L595 397 L609 369 Z')
    glow(east,_s,654,278,32,75,'1b3d71',.9)
    glow(east,_s,664,343,37,43,'103877',.7)
    glow(east,_s,626,311,35,50,'154174',.94)
    glow(east,_s,622,368,46,39,'14376c',.82)
    glow(east,_s,700,241,18,23,'1d5070',.82)
    # Cooler, green underpainting below the dying red pigment.
    paint(leaves,'2e3e38','M0 443 L47 447 Q112 438 141 478 L189 500 L236 524 L301 532 L371 621 L464 515 L484 415 L550 446 Q551 413 602 400 L694 375 L720 369 L720 720 L0 720 Z')
    paint(leaves,'233130','M71 456 L145 453 L172 436 L204 463 L286 475 L290 528 L352 554 L441 546 L466 485 L501 442 L521 449 L559 419 L618 443 Q590 472 610 485 L592 529 L466 555 L449 666 L334 696 L274 616 L221 560 L161 496 L142 528 L112 482 L69 514 Z')
    paint(leaves,'214245','M509 470 L696 409 L720 445 V720 H424 Q461 596 529 537 L579 514 Z')
    paint(leaves,'184653','M720 472 L690 511 L675 544 L644 600 L645 669 L571 720 H720 Z')
    paint(leaves,'203938','M10 572 L33 626 L112 616 Q75 693 156 720 H0 V615 Z')
    glow(leaves,_s,138,631,96,98,'344633',.66)
    glow(leaves,_s,88,671,44,71,'284232',.68)
    glow(leaves,_s,210,603,102,158,'344133',.8)
    glow(leaves,_s,290,601,39,65,'243161',.77)
    # Broken pigment at the sites of a few vanished flowers. These marks
    # remain well after the flowers themselves are no longer visible.
    for x,y,w,h,c in [
        (130,613,41,29,'543737'),(239,669,30,21,'543837'),
        (509,684,27,16,'4e3834'),(598,643,38,25,'493739'),
        (665,555,34,32,'543536'),(180,486,36,22,'483533'),
        (695,444,28,16,'483536'),(285,615,36,38,'143a60')]:
        glow(leaves,_s,x,y,w,h,c,.77,.61)
    g=rng(921)
    for _ in range(510):
        x=g.uniform(0,720)
        y=g.uniform(402,752)
        col=leaves[min(359,int(y*_s)),int(x*_s)]
        if not any(col):continue
        ratio=g.uniform(.66,1.24)
        daub(leaves,_s,x,y,g.uniform(2,16),g.uniform(2,8),g.uniform(-120,101),rgb(col*ratio))
    for x,y,w,h,ang in [
        (83,660,11,7,16),(147,630,29,8,-27),(161,644,19,6,-11),
        (126,625,10,6,18),(241,660,16,9,14),(511,674,18,9,2),
        (632,656,21,10,-17),(598,667,20,11,-13),(574,657,8,5,-15),
        (669,565,32,11,-30),(682,544,20,11,18),(650,548,10,19,-5),
        (669,429,17,8,9),(640,456,34,10,8),(628,477,16,8,-11),
        (111,466,47,15,-22),(221,553,15,10,15),(523,549,53,26,-5),
        (548,520,47,33,17),(550,451,27,15,-37),(507,701,22,8,16),
        (331,702,30,28,0),(319,681,15,11,0),(317,661,14,29,27)]:
        daub(leaves,_s,x,y,w,h,ang,'050306')
    y,x=np.mgrid[:360,:360].astype('f')
    dx=noise2d((360,360),7.7,87)*2.9+noise2d((360,360),2.1,769)*1.55
    dy=noise2d((360,360),7.2,425)*2.2+noise2d((360,360),3.1,422)*1.49
    out=[]
    for i,im in enumerate((sky,west,east,leaves)):
        b=cv.remap(im,x+dx,y+dy,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
        out.append(blur(b,[2.6,2.4,3.2,1.95][i]))
    # The dark comes in from the center. Create independent falloffs for
    # each direction, so a dim sky can coexist with a deep blue flower.
    u,v=x*2+dx*1.6,y*2+dy*1.4
    band=np.interp(u,[0,60,120,160,220,310,374,451,532,600,679,720],
                    [83,51,19,4,-3,2,15,0,18,22,46,105]).astype('f')
    top=np.clip(.4+(band-v)/55.,0.,1.)*.87+.13
    bottom=np.clip((v-540)/95,0,1)*np.clip((73-u)/42,0,1)
    left=np.clip((v-382.)/91,0.,1.)*.81+.19
    right=np.clip(1.31-((u-648+(v-330)*.23)/73)**2-((v-329)/143)**2,0.,1.)*.77+.23
    grain=noise2d((360,360),9.3,204)*.053+noise2d((360,360),2.3,13)*.054
    for i in range(len(out)):
        out[i]=np.uint8(np.clip(out[i]*(1.+grain[:,:,None]),0,255))
    out[3]=cv.transform(out[3],np.float32([[1.08,.03,.014],[.02,.92,.02],[.03,.11,.88]]))
    return out+[top,left,right,bottom]

def echo(n,s=1):
    """RGB undercoat at source-frame time. The sky and right floret do
    not vanish at the same speed. Keep the slight black lift in the cut.
    """
    sky,west,east,leaves,top,left,side,bottom=_wash()
    above=line(n,1790,1.12,1812,1.,1816,.89,1818,.77,1820,.62,1822,.48,
               1824,.328,1826,.197,1827,.138,1828,.082,1829,.042,1830,.02,1832,0.)
    right=line(n,1790,1.14,1812,1.,1816,.97,1818,.945,1820,.834,1822,.693,
               1824,.512,1826,.36,1827,.298,1828,.215,1829,.17,1830,.111,1831,.064,1832,.016,1833,0.)
    low=line(n,1790,1.34,1805,1.16,1812,.89,1816,.68,1818,.535,1820,.413,1822,.306,
             1824,.20,1826,.132,1827,.093,1828,.054,1829,.037,1830,.023,1831,.016,1833,0.)
    base=line(n,1810,.1,1816,.86,1823,1.,1827,.8,1828,.55,1829,1.,1833,1.)
    dusk=smooth(n,1810.,1829.)
    def local(im,mix,k):
        return np.uint8(np.clip(im*(mix[:,:,None]*k),0,255))
    a=local(sky,1-(1-top)*dusk,above)
    b=local(west,1-(1-left)*dusk+bottom*.28,above*1.04)
    transient=line(n,1806,0.,1811,.8,1815,1.,1819,.33,1822,0.)
    c=local(east,1.-(1.-side)*(.22+.78*dusk+.27*transient),right*(1.-.035*transient))
    c=cv.transform(c,np.float32([[1.,.02,.065],[.05,.92,.02],[.02,.03,.92]]))
    d=mul(leaves,low*(1.+smooth(n,1812,1828)*.26))
    if n>1810:
        flat=cv.cvtColor(d,cv.COLOR_RGB2GRAY)
        d=over(d,alpha3(flat),smooth(n,1810,1828)*.65)
    a=cv.max(cv.max(a,b),cv.max(c,d))
    a=blur(a,line(n,1805,.32,1813,.98,1818,1.21,1822,1.64,1827,1.85))
    if base>.45:a=cv.add(a,(round(base),)*3)
    return size(a,720*s,mode=cv.INTER_CUBIC)
