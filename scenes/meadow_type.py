from gfx import *
import zh
from PIL import Image, ImageFont, ImageDraw
FACES=['mashanzheng','longcang','zhimangxing','liujianmaocao',None,'NotoSansCJK-Light','NotoSansCJK-Medium','NotoSansCJK-Black','NotoSerifCJK-Light','NotoSerifCJK-Medium','NotoSerifCJK-Black']

@lru_cache(None)
def glyph(i):
    path=ROOT/'fonts'/(FACES[i]+('.ttf' if i<4 else '.ttc'))
    font=ImageFont.truetype(str(path),768,index=0 if i<4 else 2)
    board=Image.new('L',(1280,1408))
    ImageDraw.Draw(board).text((200,100),'她',fill=255,font=font)
    return np.array(board.crop(board.getbbox()))

STARTS=[1628, 1651, 1655, 1659, 1664, 1668, 1672, 1676, 1680, 1684, 1689, 1693, 1697, 1701, 1705, 1711, 1715, 1719, 1728, 1732, 1736, 1740, 1744, 1748, 1752, 1756, 1760, 1765, 1769, 1773, 1777, 1781, 1785, 1789, 1793, 1797, 1802, 1806, 1810, 1814, 1818, 1822, 1826]
STYLES=(8,2,6,0,7,10,5,1,9,3,7,2,9,0,5,10,1)
def outlines(key,n,s):
    a=frame(s,0,channels=1)
    if key==1628:
        z=1+.0015*(n-key)
        for txt,cx in [('找',194),('到',536)]:
            zh.center(a,txt,cx*s,364*s,192*z*s,197*z*s)
    else:
        i=STARTS.index(key)
        face=glyph(STYLES[(i-1)%len(STYLES)])
        side=2*round((196+40*smooth(n,1651,1790))*s)
        place(a,size(face,side,side,cv.INTER_LINEAR),360*s-side//2,360*s-side//2,method='max')
    return a
def letter_mask(n,s=1):
    key=STARTS[np.searchsorted(STARTS,n,side='right')-1]
    if 1709<=n<1711:
        a=cv.max(outlines(1711,n,s),mul(outlines(1705,n,s),.33))
    elif 1714<=n<1715:
        a=cv.addWeighted(outlines(1711,n,s),.63,outlines(1715,n,s),.385,0)
    else:
        a=outlines(key,n,s)
        if 1718<=n<1719:a=cv.addWeighted(a,.86,outlines(1719,n,s),.14,0)
    # Finish fading before the next word occupies the same plane.
    opacity=1.-smooth(n,1799,1808)
    if opacity<1:a=mul(a,opacity)
    b=line(n,1628,.77,1633,.57,1645,.73,1651,.92,1661,.96,1681,.975,1697,.99,1715,1.10,
          1750,1.06,1786,1.12,1806,1.17,1827,1.49)
    return blur(a,b*s)
