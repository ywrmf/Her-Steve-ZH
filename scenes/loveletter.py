from gfx import *
import zh
@lru_cache(None)
def textshape():
    m=frame(1,0,(800,800),1)
    big=m.copy()
    when=np.full(m.shape,9999.,np.float32)
    for txt,x,y,w,h,t,d in [('坠',189,84,252,230,1245,11),('入',445,108,198,202,1256,8),('爱',132,334,256,248,1265,11),('河',405,333,250,236,1276,11)]:
        m[y:y+h,x:x+w]=zh.fit(txt,w,h)
        yy,xx=np.ogrid[:h,:w]
        when[y:y+h,x:x+w]=t+d*(.65*yy/h+.35*xx/w)
    zh.center(big,'爱',395,330,350,330)
    return m,when,big
def design(t):
    # Premultiplied; perspective and camera are applied by the caller.
    m,when,big=textshape()
    fade=line(t,1244,0,1246,.085,1249,.29,1255,.405,1263,.58,1269,.707,1275,.86,1284,.95,1295,.969,1302,.89,1309,.65,1317,.35,1324,.10,1330,0)
    if t<1289:
        a=mul(m,fade)
        a=cv.multiply(a,np.uint8(np.clip(1.+(t-when)*1.4,0,1)*255),scale=1./255)
    else:a=mul(m,fade)
    txt=tint(a,[251,157,165])
    v=mul(big,.56)
    v[:,:302]=mul(v[:,:302],line(t,1256,0,1258,.23,1266,.32,1284,.23,1296,.47,1305,.35,1316,.1,1321,0))
    v[:,302:]=mul(v[:,302:],line(t,1267,0,1269,.28,1271,.36,1282,.22,1296,.464,1305,.34,1316,.1,1321,0))
    # The thin white IN catches some of the light in the pink lettering.
    txt=cv.multiply(txt,alpha3(255-mul(v,.78)),scale=1./255)
    a=cv.multiply(a,255-mul(v,.78),scale=1./255)
    low=cv.multiply(v,255-mul(a,.33),scale=1./255)
    a=cv.add(a,low)
    return cv.merge((*cv.split(cv.add(txt,tint(low,[245,227,226]))),a))
