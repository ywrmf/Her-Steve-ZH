"""The receding visitor. Each face is projected separately, including rolled
forearms and the trouser seam. Body texture stays attached to its local facets.
"""
from gfx import *
# Appearance of hair, cloth, skin and trousers as the light shifts behind him.
SWATCHES=[
 (1348,10,7,3, 6,42,42, 99,64,33, 14,19,33),
 (1359,10,7,3, 6,42,42, 72,46,32, 14,19,33),
 (1365,14,11,5, 7,49,45, 78,57,33, 15,22,30),
 (1369,14,9,4, 9,52,46, 68,52,29, 12,19,25),
 (1374,12,8,4, 10,39,30, 44,39,22, 8,15,19),
 (1378,10,8,4, 7,29,21, 31,30,17, 5,13,14),
 (1382,5,7,2, 5,21,15, 20,22,11, 3,12,8),
 (1387,6,8,3, 4,15,10, 14,16,8, 4,10,9),
 (1393,6,8,3, 3,13,8, 8,13,4, 4,10,6),
 (1399,5,10,4, 3,13,7, 7,13,6, 4,10,6),
 (1408,5,12,6, 4,14,6, 6,14,5, 5,11,5),
 (1417,6,12,6, 8,14,6, 10,14,5, 8,13,5),
 (1425,7,12,6, 10,12,5, 11,12,4, 11,12,5),
 (1430,11,11,4,12,10,4,14,10,3,13,10,4),
 (1435,15,8,5, 15,8,4, 16,8,4, 16,8,4),
 (1444,11,4,1,15,6,3,15,6,3,15,5,2),
 (1454,15,6,4,17,7,5,17,7,5,17,7,5),
 (1464,17,7,5,18,9,7,18,9,7,18,9,7),
 (1475,20,12,10,23,14,12,23,14,12,23,14,12),
 (1490,29,24,23,34,27,23,34,27,23,34,27,23)]
@lru_cache(16)
def fabric(part):
    r=rng(277+part)
    dw=4 if part in (1,2) else 8
    dh=8 if part==0 else 12
    p=np.array(r.normal(1.,.06,(dh,dw)),np.float32)
    if part==0:
        p[:1]-=.1;p[6:7,:2]+=.14;p[6:7,-2:]+=.14
    if part==3:
        p[3:9,2]-=.18;p[5:9,5]-=.16
        p[7:9,1]-=.09;p[8:9,6]-=.12;p[10]-=.10
    if part==4:p[:,3:5]-=.09
    return size(p,dw*12,dh*12,cv.INTER_NEAREST)
def skin(part,swatches,detail):
    hair,cloth,skin,pants=swatches
    col=[hair,skin,skin,cloth,pants][part]
    H=fabric(part)
    z=H[:,:,None]*col[None,None,:]
    if part==0:
        z[72:86,:23]=mix(hair,skin,.54*detail)
        z[72:86,-18:]=mix(hair,skin,.49*detail)
    if part in (1,2):z[:47]=H[:47,:,None]*cloth*.955
    if part==4:
        z[:12,35:71]=cloth*.9
        z[12:24,46:59]=cloth*.84
    return np.uint8(np.clip(z,0,255))
def draw(t,s,im,erosion=None):
    if t<=1349. or t>=1513:return im
    a=line(t,1349,0.,1351,.033,1354,.108,1357,.21,1360,.343,1362,.43,1366,.56,
            1368,.62,1370,.726,1372,.843,1374,.925,1376,.966,1378,.992,1380,1.)
    x,y,r,l,ly,u,uy,e1,e2=at(t,'burn/man')
    h=r-x
    # Draw in a local buffer, including the defocused rim.
    dx=int(max(0,l-45));dy=int(max(0,y-28))
    ww=int(min(720,u+48))-dx;hh=int(min(720,e1+h*1.35))-dy
    base=frame(s,0,(ww,hh)); alpha=frame(s,0,(ww,hh),1)
    color=kf(t,SWATCHES).reshape(4,3)
    detail=smooth(t,1391,1374)
    def facet(part,corners):
        p=np.array(corners)-[dx,dy]
        p=p+np.float64([[1,1],[-1,1],[-1,-1],[1,-1]])*(.53/s)
        tex=skin(part,color,detail)
        # Draw the UV texture under an independently antialiased silhouette.
        x1,y1=np.maximum(np.floor(p.min(0)-2).astype(int),0)
        x2,y2=np.minimum(np.ceil(p.max(0)+2).astype(int),[ww,hh])
        if x2<=x1 or y2<=y1:return
        w=x2-x1;v=y2-y1
        p-=np.array([x1,y1])
        m=frame(s,0,(w,v),1)
        poly(m,p,255,s)
        area=np.s_[y1*s:y2*s,x1*s:x2*s]
        if part==0:
            # A clipped corner under the chin exposes the receding side of the cube.
            src=warp(tex,p[:4],s,(w,v),edge=cv.BORDER_REPLICATE)
        else:src=warp(tex,p,s,(w,v),edge=cv.BORDER_REPLICATE)
        base[area]=over(base[area],src,m)
        alpha[area]=cv.max(alpha[area],m)
    body_l=x-h*line(t,1353,.053,1378,.04,1399,.047,1430,.049,1477,.041)
    body_r=r-h*.045
    hip=ly+h*1.286
    lean=line(t,1354,-.032,1380,-.022,1406,-.013,1432,-.009,1476,-.003)
    facet(4,[(body_l+lean*h,hip-3),(body_r,hip-3),(body_r+.014*h,hip+h*1.63),(body_l+lean*h*2-.02*h,hip+h*1.63)])
    facet(3,[(body_l,ly-1),(body_r,uy-1),(body_r+.002*h,hip),(body_l+lean*h,hip)])
    # Arms diverge slightly at the ends. The small slit opens below the armpit.
    drift=line(t,1354,.1,1378,.091,1400,.087,1440,.079,1475,.070)
    outward=(e1-ly)*drift
    inner=body_l+h*.043
    facet(1,[(l,ly),(inner,ly-.6),(inner-outward*1.16,e1+1.3),(l-outward,e1-3.2)])
    spread=(e2-uy)*line(t,1368,.086,1381,.075,1400,.071,1442,.078,1476,.065)
    inward=body_r-h*.033
    facet(2,[(inward,uy-.4),(u,uy),(u+spread-.84,e2-3.6),(inward+spread*1.115,e2+1.75)])
    # Short side planes between the sleeves and ribcage.
    for x0,x1,sy in [(body_l-h*.054,body_l+.02*h,ly),(body_r-.02*h,body_r+.055*h,uy)]:
        q=np.array([[x0,sy],[x1,sy],[x1,sy+.886*h],[x0,sy+.886*h]])-[dx,dy]
        m=frame(s,0,(ww,hh),1);poly(m,q,255,s)
        missing=cv.subtract(m,alpha)
        base[:]=cv.add(base,tint(missing,color[1]*.8));alpha[:]=cv.max(alpha,m)
    # Top and lower faces.
    slope=line(t,1356, .020,1374,.016,1392,.009,1423,0.,1470,-.008)
    xshift=line(t,1359,-.025,1386,-.015,1411,-.010,1444,-.004,1466,0.)
    tilt=h*slope
    sy=(ly+uy)*.5+.2
    k=h*xshift
    facet(0,[(x,y-tilt*.5),(r,y+tilt*.5),(r+k,sy-h*.072),(x+k,sy-h*.088)])
    q=np.array([[x+k,sy-h*.101],[r+k,sy-h*.08],[r+k-h*.043,sy+1],[x+k+h*.022,sy+1]])-[dx,dy]
    poly(base,q,rgb(color[0]*.84),s);poly(alpha,q,255,s)
    defocus=line(t,1350,10.,1358,8.,1365,5.25,1369,3.1,1372,2.1,1375,1.41,1378,.64,1380,.42,
                       1422,.4,1444,.56,1456,.88,1465,1.56,1474,2.7,1484,3.9,1493,4.1,1506,6.)
    # The outside corners of the cuboid hands fall away into the palms.
    for px,yy,direction in [(l-outward,e1-2,1),(u+spread-.84,e2-2,-1)]:
        q=np.array([[px-4*direction,yy-11],[px+2*direction,yy-5],[px+10*direction,yy+1],[px-5*direction,yy+4]])-[dx,dy]
        poly(alpha,q,0,s)
        poly(base,q,(0,0,0),s)
    if a<1:
        alpha=mul(alpha,a);base=mul(base,a)
    src=blur(base,defocus*s)
    mask=blur(alpha,defocus*s)
    if erosion is not None and t>=1380:
        mask,src=erosion(t,s,mask,src,dx,dy)
    region=im[dy*s:(dy+hh)*s,dx*s:(dx+ww)*s]
    region[:]=cv.add(cv.multiply(region,alpha3(255-mask),scale=1./255),src)
    return im
